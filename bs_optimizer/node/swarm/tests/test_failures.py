"""Dispatcher failure cases left untested in item 3: kill mid-commit, stale index.lock, login05 unreachable, disk full,
tmux (dispatcher) killed."""
import json, os, signal, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _env
import test_swarmd_setup as TS
T = _env.Tally("failures")
C, Q, D, O = TS.C, TS.Q, TS.D, TS.owner
import sources
sources.SOURCES = []
os.makedirs(os.path.join(os.environ["SWARM_REPO"], "bs_optimizer/knowledge"), exist_ok=True)
R = os.environ["SWARM_REPO"]; PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def running_job(item, content, committed=False):
    j = Q.make("knowledge", "housekeeping", source="tasks:x", fields={"item": item, "target": "bs_optimizer/knowledge/%s.md" % item},
               write=["bs_optimizer/knowledge/%s.md" % item])
    Q.enqueue(j); Q.move(j, "pending", "running", "t")
    C.write_json(C.p("out", j["id"] + ".snapidx"), {"snap": {}, "t0": C.now() - 5})
    open(os.path.join(R, "bs_optimizer/knowledge/%s.md" % item), "w").write(content)
    if committed:
        subprocess.check_call(["git", "-C", R, "add", "bs_optimizer/knowledge/%s.md" % item])
        subprocess.check_call(["git", "-C", R, "commit", "-qm", "c", "-m", "Swarm-Job: %s\nSwarm-Role: knowledge" % j["id"]])
    open(C.p("out", j["id"] + ".json"), "w").write(json.dumps({"result": "done", "is_error": False}))
    open(C.p("out", j["id"] + ".rc"), "w").write("0\n")
    C.write_json(C.p("out", j["id"] + ".pid"), {"host": "testhost", "pid": 999999, "start_time": 1, "job": j["id"], "t0": C.now() - 5})
    return j


def trailer_count(jid):
    return subprocess.check_output(["git", "-C", R, "log", "--format=%B"]).decode().count("Swarm-Job: %s" % jid)


# A. killed after the git commit, before the job was moved: restart finishes it, no second commit
a = running_job("ka", "x\n", committed=True)
D.adopt(); D.cycle(0)
T.ok(Q.find(a["id"])[1] == "done" and trailer_count(a["id"]) == 1, "kill after commit: job done on restart, one commit")
# B. killed before the commit: restart commits once
b = running_job("kb", "y\n")
D.adopt(); D.cycle(1)
T.ok(Q.find(b["id"])[1] == "done" and trailer_count(b["id"]) == 1, "kill before commit: committed once on restart")
# C. a stale index.lock left by a killed git: the job is retried (not lost), alarm, bounded wait
c = running_job("kc", "z\n")
lock = os.path.join(R, ".git", "index.lock"); open(lock, "w").close(); os.utime(lock, (time.time() - 900, time.time() - 900))
os.environ["COMMIT_OWN_TRIES"] = "1"
t0 = time.time(); TS.reap_only(); dt = time.time() - t0
T.ok(Q.find(c["id"])[1] == "pending" and Q.find(c["id"])[2]["attempts"] == 1 and dt < 30, "stale index.lock: job retried, not lost (%.0f s)" % dt)
T.ok("stale .git/index.lock" in open(C.p("alarms.log")).read(), "stale index.lock alarmed")
T.ok(not os.path.exists(os.path.join(R, "bs_optimizer/knowledge/kc.md")) or not subprocess.check_output(["git", "-C", R, "status", "--porcelain", "bs_optimizer/knowledge/kc.md"]).strip() == b"", "write set restored before the retry")
os.unlink(lock); os.environ.pop("COMMIT_OWN_TRIES")
Q.move(Q.find(c["id"])[2], "pending", "failed", "cleanup", result={"state": "x"})
# D. login05 unreachable: stop / dispatcher-start refuse loudly, no crash
O.register_token("tk"); st = O.sessions(); st["tokens"]["tk"]["sessions"] = ["s1"]; C.write_json(C.p("sessions.json"), st)
for n in (1, 2):
    C.append_jsonl(C.p("owner", "OWNER_LOG.jsonl"), {"n": n, "time": C.now(), "session": "s1", "text": "stop it"})
bad = os.path.join(os.path.dirname(C.sw()), "ssh_down.sh"); open(bad, "w").write("#!/bin/bash\necho 'ssh: connect to host login05: No route to host' >&2; exit 255\n"); os.chmod(bad, 0o755)
env = dict(os.environ, SWARM_OWNER_TOKEN="tk", SWARM_SSH=bad)
for n, cmd in ((1, "stop"), (2, "dispatcher-start")):
    r = subprocess.run([sys.executable, os.path.join(PKG, "swarm.py"), cmd, "--prompt", str(n)], env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    T.ok(r.returncode == 3 and b"unreachable" in r.stderr and b"Traceback" not in r.stderr, "login05 unreachable: %s refused loudly (rc %d)" % (cmd, r.returncode))
# E. disk full (fake ENOSPC on queue writes): the cycle fails loud, the job file stays valid, the next cycle recovers
e = running_job("ke", "w\n")
real = C.write_json
def full(path, obj):
    if "/queue/" in path:
        raise OSError(28, "No space left on device")
    return real(path, obj)
C.write_json = full
rc = None
try:
    D.cycle(5)
except OSError as ex:
    rc = ex.errno
C.write_json = real
_, st, jj = Q.find(e["id"])
T.ok(rc == 28 and st in ("running", "done") and jj is not None, "disk full: cycle raises, job file intact (%s)" % st)
D.cycle(6)
T.ok(Q.find(e["id"])[1] == "done" and trailer_count(e["id"]) == 1, "disk full: next cycle finishes the job, one commit")
C.write_json = full
lockfile = C.p("swarmd.lock")
r = D.main(["--once"]); C.write_json = real
T.ok(r in (0, 4), "main --once under disk full returns (%s), no hang" % r)
C.write_json(C.p("heartbeat"), {"time": C.now(), "cycle": 1, "host": "otherhost"})
T.ok(D.acquire_identity() is False, "fresh heartbeat from another host: second dispatcher refused")
os.unlink(C.p("heartbeat"))
if D._lockfd:
    D._lockfd.close(); D._lockfd = None          # this test process held the flock from main(); release it
# F. dispatcher (tmux) killed while a fork runs: the fork finishes, the restarted dispatcher reaps it
TS.plan([{"match": "Housekeeping kf", "write": {"bs_optimizer/knowledge/kf.md": "f\n"}, "sleep": 3}])
f = Q.make("knowledge", "housekeeping", source="tasks:x", fields={"item": "kf", "target": "bs_optimizer/knowledge/kf.md"}, write=["bs_optimizer/knowledge/kf.md"]); Q.enqueue(f)
p = subprocess.Popen([sys.executable, os.path.join(PKG, "swarmd.py"), "--loop"], env=dict(os.environ))
for _ in range(240):                   # up to 60 s: a busy login node slows the first cycle
    if Q.find(f["id"])[1] == "running" and os.path.exists(C.p("out", f["id"] + ".pid")):
        break                          # the fork has launched (claimed-only jobs are requeued at restart, test G)
    time.sleep(0.25)
was_running = Q.find(f["id"])[1] == "running"
p.send_signal(signal.SIGKILL); p.wait()
time.sleep(4.5)
r = subprocess.run([sys.executable, os.path.join(PKG, "swarmd.py"), "--once"], env=dict(os.environ), stderr=subprocess.PIPE)
T.ok(was_running and r.returncode == 0, "restart after SIGKILL: flock released, second start ok (rc %d)" % r.returncode)
T.ok(Q.find(f["id"])[1] == "done" and trailer_count(f["id"]) == 1, "fork outlived the killed dispatcher and was reaped once (%s)" % Q.find(f["id"])[1])
# G. 2026-12-14: at restart a batch member is left to its leader; a claimed but never launched batch goes back to pending
_ids = []
for _i in range(3):
    _j = Q.make("knowledge", "index_row", source="inbox:g%d" % _i, fields={"item": "bs_optimizer/knowledge/inbox/g%d.md" % _i}, write=[])
    Q.enqueue(_j); _ids.append(_j)
for _j in _ids:
    Q.move(_j, "pending", "running", "test: claimed")
C.write_json(C.p("batches", _ids[0]["id"] + ".json"), {"leader": _ids[0]["id"], "members": [j["id"] for j in _ids]})
D.adopt()
T.ok(all(Q.find(j["id"])[1] == "pending" for j in _ids) and not os.path.exists(C.p("batches", _ids[0]["id"] + ".json")),
     "a never-launched batch returns to pending whole (%s)" % [Q.find(j["id"])[1] for j in _ids])
for _j in _ids:
    Q.move(Q.find(_j["id"])[2], "pending", "running", "test: claimed")
C.write_json(C.p("batches", _ids[0]["id"] + ".json"), {"leader": _ids[0]["id"], "members": [j["id"] for j in _ids]})
open(C.p("out", _ids[0]["id"] + ".json"), "w").write(json.dumps({"result": "### x"}))
D.adopt()
T.ok(all(Q.find(j["id"])[1] == "running" for j in _ids), "a launched batch's members are not failed at restart (%s)" % [Q.find(j["id"])[1] for j in _ids])
sys.exit(T.done())
