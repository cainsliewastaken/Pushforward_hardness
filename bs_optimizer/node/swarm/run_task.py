#!/usr/bin/env python3
"""Runner for field-gated runs (2026-12-13; replaces login_run.sh + gate_check.py's note parsing for swarm tasks).

  run_task.py <task> <label>
1. The field gate again (pipeline.run_gate): contract unchanged since signing, every audit role passed, code installed
   as reviewed and unchanged, the label in the signed plan, earlier runs have facts, run_requires met.  Refusal: exit 77.
2. The lane lock (fcntl on $SCRATCH/hn_logs/bso_runlock_lane<lane>.flock; waits).
3. bench/check_repro.sh must print 'REPRO OK' (as login_run.sh).
4. The task record's command runs in bs_optimizer/bench under env -i with fixed variables; output to node/<label>.log.
5. 'LABEL exit=RC start end host=H gate=TASK via=run_task' is appended to node/done.txt, node/<label>.done is written,
   and node/after_run.sh runs.  A non-finite value or a non-zero exit is never rewritten: the exit code is the record.
"""
import fcntl
import signal
import os
import socket
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402
import pipeline as P  # noqa: E402
import tasks as K  # noqa: E402

CPU_SLOTS = int(os.environ.get("SWARM_CPU_SLOTS") or 3)   # CPU runs at once (2026-12-14)


def iso():
    return time.strftime("%Y-%m-%dT%H:%M:%S%z")


def unstart(tid, label, why):
    """A launched run whose command never started: clear its launch record, its run state and its launch job, so the
    pipeline queues it again (logged in SW/runs_unstarted.jsonl)."""
    import jobq as Q
    rp = C.p("runs", label + ".json")
    rec = C.read_json(rp, {}) or {}
    if os.path.exists(rp):
        os.remove(rp)
    t = K.load(tid)
    if t and t.get("runs", {}).get(label) in ("NOTICED", "RUNNING"):
        t["runs"].pop(label)
        t.setdefault("history", []).append({"ev": "unstarted", "label": label, "why": why, "time": C.now()})
        K.save(t)
    if rec.get("job"):
        r = Q.find(rec["job"])
        if r and r[2]:
            j = r[2]
            j["result"] = dict(j.get("result") or {}, state="superseded", reason="run %s never started: %s" % (label, why))
            C.write_json(Q.path(j["role"], r[1], j["id"]), j)
    C.append_jsonl(C.p("runs_unstarted.jsonl"), {"time": C.now(), "task": tid, "label": label, "why": why, "job": rec.get("job")})


def drained():
    try:
        import pipeline
        return bool(pipeline.draining())
    except Exception:   # noqa: BLE001  never block a run on a broken check
        return False


def _alive(host, pid):
    if not pid.isdigit():
        return None
    if host == socket.gethostname():
        try:
            os.kill(int(pid), 0)
            return True
        except ProcessLookupError:
            return False
        except PermissionError:
            return True
    r = subprocess.run(["ssh", "-q", "-o", "BatchMode=yes", "-o", "ConnectTimeout=5", host, "kill -0 %s" % pid],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return {0: True, 1: False}.get(r.returncode)


def runq_lock(path, label):
    """runq.sh's directory lock for the lane (owner line 'host pid time label'), so a pipeline GPU run and a legacy run
    (login_run.sh -> runq.sh) never share the lane (2026-12-14: oh1v4mse_a1_s7 hit its own time cap while pipeline GPU
    runs, under a different lock, shared login13's GPU).  Waits; removes a lock whose owner is dead, as runq does."""
    me = "%s %d %d %s" % (socket.gethostname(), os.getpid(), int(time.time()), label)
    while True:
        try:
            os.mkdir(path)
            with open(os.path.join(path, "owner.tmp.%d" % os.getpid()), "w") as f:
                f.write(me + "\n")
            os.rename(os.path.join(path, "owner.tmp.%d" % os.getpid()), os.path.join(path, "owner"))
            return me
        except FileExistsError:
            try:
                own = open(os.path.join(path, "owner")).read().split()
            except OSError:
                own = []
            if len(own) >= 2 and _alive(own[0], own[1]) is False:
                tmp = "%s.stale.%d" % (path, os.getpid())
                try:
                    os.rename(path, tmp)
                    subprocess.run(["rm", "-rf", tmp])
                    continue
                except OSError:
                    pass
            time.sleep(30)


def runq_unlock(path, me):
    try:
        if open(os.path.join(path, "owner")).read().strip() == me:
            subprocess.run(["rm", "-rf", path])
    except OSError:
        pass


def main(tid, label):
    node = os.environ.get("SWARM_NODE_DIR") or os.path.join(C.SCRATCH, "hn_logs/node")
    os.makedirs(node, exist_ok=True)
    log, done = os.path.join(node, label + ".log"), os.path.join(node, label + ".done")

    def end(rc, why=None, t0=None):
        if started.get("rq"):
            runq_unlock(*started.pop("rq"))
        if why:
            open(log, "a").write("run_task: %s\n" % why)
        with open(os.path.join(node, "done.txt"), "a") as f:
            f.write("%s exit=%s %s %s host=%s gate=%s via=run_task%s\n" % (label, rc, t0 or iso(), iso(), socket.gethostname(), tid,
                                                                             (" refused: " + why[:300]) if why and rc == 77 else ""))
        open(done, "w").write("exit=%s\n" % rc)
        return rc if isinstance(rc, int) else 3

    started = {"cmd": None}

    def on_term(sig, _frm):
        if started["cmd"] is None:      # never ran: put the run back so the pipeline launches it again
            if started.get("rq"):
                runq_unlock(*started.pop("rq"))
            unstart(tid, label, "signal %d before the command started" % sig)
            sys.exit(143)
        started["cmd"].kill()
        end("KILLED", "signal %d during the command" % sig, started.get("t0"))
        sys.exit(143)
    signal.signal(signal.SIGTERM, on_term)
    signal.signal(signal.SIGHUP, signal.SIG_IGN)   # 2026-12-14: a dispatcher restart hung up its session and killed
                                                   # mop_smoke_cpu; a hang-up is never a reason to stop a run

    t = K.load(tid)
    if not t:
        return end(77, "task %s not in the store" % tid)
    probs = P.run_gate(t, label)
    if probs:
        return end(77, "gate refused: " + "; ".join(probs))
    spec = t["run_specs"][label]
    # next to the node dir: $SCRATCH/hn_logs live; a test's own dir in tests (2026-12-14: the suite waited on a live lock)
    # CPU runs take their own lock: they need no GPU lane (2026-12-14: three 1-5 min CPU smokes on login05 waited behind
    # five GPU runs on login13 for the one lane-0 lock)
    # 2026-12-14 (hindsight check): one CPU lock made 10 smokes wait up to 50 min behind an 18-min smoke; CPU runs take
    # one of CPU_SLOTS locks (slot 0 keeps the old name)
    hl = os.path.dirname(os.path.abspath(node))
    if spec.get("where") == "cpu":
        lk = None
        while lk is None:
            while drained():
                time.sleep(15)
            for k in range(CPU_SLOTS):
                f = open(os.path.join(hl, "bso_runlock_cpu%s.flock" % ("" if k == 0 else k)), "w")
                try:
                    fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
                except OSError:
                    f.close()
                    continue
                if drained():
                    fcntl.flock(f, fcntl.LOCK_UN)
                    f.close()
                    break
                lk = f
                break
            if lk is None:
                time.sleep(5)
    else:
        lk = open(os.path.join(hl, "bso_runlock_lane%d.flock" % int(spec.get("lane", 0))), "w")
        while True:     # 2026-12-14 (3f8c): an install waiting for runs to end gets its window: no command starts meanwhile
            while drained():
                time.sleep(15)
            fcntl.flock(lk, fcntl.LOCK_EX)
            if not drained():
                break
            fcntl.flock(lk, fcntl.LOCK_UN)
    if spec.get("where") != "cpu":
        rq = os.path.join(os.path.dirname(os.path.abspath(node)), "bso_runlock_lane%d" % int(spec.get("lane", 0)))
        started["rq"] = (rq, runq_lock(rq, label))
    bench = os.path.join(C.bso(), "bench")
    env = {"PATH": "/usr/bin:/bin", "HOME": os.path.expanduser("~"), "SCRATCH": C.SCRATCH, "LANG": "C.UTF-8",
           "CUDA_VISIBLE_DEVICES": "0", "GATE": tid}
    if os.environ.get("SWARM_SKIP_REPRO") != "1":
        r = subprocess.run(["/bin/bash", "--noprofile", "--norc", "-p", "./check_repro.sh"], cwd=bench, env=env,
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        out = r.stdout.decode(errors="replace")
        open(os.path.join(node, label + "_repro.log"), "w").write(out)
        ok = [l for l in out.split("\n") if l.startswith("REPRO OK")]
        if not ok:
            return end("REPRO_FAIL", "check_repro did not print REPRO OK (see %s_repro.log)" % label)
        env["REPRO_LOG"] = ok[-1].rsplit("log ", 1)[-1].rstrip(")")
    t2 = K.load(tid)
    if t2 and P.run_gate(t2, label):
        # 2026-12-14: the task changed while this run waited for its lane (a new contract, a stopped plan): the run
        # goes back to unrun under the task's new state rather than starting a command the record no longer signs
        if started.get("rq"):
            runq_unlock(*started.pop("rq"))
        unstart(tid, label, "gate closed while waiting for the lane: " + "; ".join(P.run_gate(t2, label))[:200])
        return 0
    if drained():    # an install began waiting during check_repro: put the run back, its command never started
        if started.get("rq"):
            runq_unlock(*started.pop("rq"))
        unstart(tid, label, "an install is waiting for runs to end (install_drain.json)")
        return 0
    t0 = iso()
    lim = int(os.environ.get("SWARM_RUN_LIMIT_S") or 0) or None
    with open(log, "w") as f:
        f.write("run_task %s %s %s md5 %s command: %s\n" % (tid, label, t0, t["md5"], spec["command"]))
        f.flush()
        pr = subprocess.Popen(["/bin/bash", "--noprofile", "--norc", "-c", spec["command"]], cwd=bench, env=env,
                              stdout=f, stderr=subprocess.STDOUT, start_new_session=True)
        started.update(cmd=pr, t0=t0)
        try:
            rc = pr.wait(timeout=lim)
        except subprocess.TimeoutExpired:
            os.killpg(pr.pid, signal.SIGKILL)
            pr.wait()
            f.write("run_task: killed at the limit of %d s (1.5 x the stated minutes)\n" % lim)
            rc = 124
    end(rc, None, t0)
    ar = os.path.join(C.bso(), "node/after_run.sh")
    if os.path.exists(ar):
        subprocess.run([ar, tid, label], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return rc


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0 if len(sys.argv) == 2 else 2)
    sys.exit(main(sys.argv[1], sys.argv[2]))
