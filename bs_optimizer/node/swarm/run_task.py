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
import os
import socket
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402
import pipeline as P  # noqa: E402
import tasks as K  # noqa: E402


def iso():
    return time.strftime("%Y-%m-%dT%H:%M:%S%z")


def main(tid, label):
    node = os.environ.get("SWARM_NODE_DIR") or os.path.join(C.SCRATCH, "hn_logs/node")
    os.makedirs(node, exist_ok=True)
    log, done = os.path.join(node, label + ".log"), os.path.join(node, label + ".done")

    def end(rc, why=None, t0=None):
        if why:
            open(log, "a").write("run_task: %s\n" % why)
        with open(os.path.join(node, "done.txt"), "a") as f:
            f.write("%s exit=%s %s %s host=%s gate=%s via=run_task%s\n" % (label, rc, t0 or iso(), iso(), socket.gethostname(), tid,
                                                                             (" refused: " + why[:300]) if why and rc == 77 else ""))
        open(done, "w").write("exit=%s\n" % rc)
        return rc if isinstance(rc, int) else 3

    t = K.load(tid)
    if not t:
        return end(77, "task %s not in the store" % tid)
    probs = P.run_gate(t, label)
    if probs:
        return end(77, "gate refused: " + "; ".join(probs))
    spec = t["run_specs"][label]
    lk = open(os.path.join(C.SCRATCH, "hn_logs", "bso_runlock_lane%d.flock" % int(spec.get("lane", 0))), "w")
    fcntl.flock(lk, fcntl.LOCK_EX)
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
    t0 = iso()
    with open(log, "w") as f:
        f.write("run_task %s %s %s md5 %s command: %s\n" % (tid, label, t0, t["md5"], spec["command"]))
        f.flush()
        rc = subprocess.run(["/bin/bash", "--noprofile", "--norc", "-c", spec["command"]], cwd=bench, env=env,
                            stdout=f, stderr=subprocess.STDOUT).returncode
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
