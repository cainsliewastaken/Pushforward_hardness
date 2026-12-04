import json, os, shutil, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _env
import test_swarmd_setup as TS
T = _env.Tally("cutover")
C, Q, D, O = TS.C, TS.Q, TS.D, TS.owner
R = os.environ["SWARM_REPO"]
os.unlink(C.p("MODE")) if os.path.exists(C.p("MODE")) else None
D.load_scripts()
TS.plan([{"match": "Housekeeping m", "write": {"bs_optimizer/knowledge/m.md": "x\n"}}])
j = Q.make("knowledge", "housekeeping", source="tasks:x", fields={"item": "m", "target": "bs_optimizer/knowledge/m.md"}, write=["bs_optimizer/knowledge/m.md"]); Q.enqueue(j)
r = Q.make("coordinator", "records", source="dispatcher:cycle", fields={"item": "assignments"}); Q.enqueue(r)
n0 = TS.ncalls(); D.cycle(0); D.cycle(1)
T.ok(D.mode() == "M4" and Q.find(j["id"])[1] == "pending" and TS.ncalls() == n0, "M4 (default): no fork launched")
T.ok(Q.find(r["id"])[1] in ("done", "failed", "pending") and Q.find(r["id"])[1] != "running", "M4: scripted job runs")
# cutover via the bound CLI
os.makedirs(os.path.join(R, "bs_optimizer/lean"), exist_ok=True)
open(os.path.join(R, "bs_optimizer/lean/ADMIN_START.md"), "w").write("x"); open(os.path.join(R, "bs_optimizer/node/start_lean_admin.sh"), "w").write("x")
ro = json.load(open(os.path.join(R, "bs_optimizer/active/gates/ROSTER.json")))
ro["roles"]["theory"].update(socket="uds:/x", pid="1", tmux="t:0")
json.dump(ro, open(os.path.join(R, "bs_optimizer/active/gates/ROSTER.json"), "w")); _env.commit("lean files")
os.makedirs(os.path.join(os.environ["SWARM_HELD"], "admins/experts"), exist_ok=True)
open(os.path.join(os.environ["SWARM_HELD"], "admins/experts/DISPATCH_theory.txt"), "w").write("x")
O.register_token("tk"); st = O.sessions(); st["tokens"]["tk"]["sessions"] = ["s1"]; C.write_json(C.p("sessions.json"), st)
C.append_jsonl(C.p("owner", "OWNER_LOG.jsonl"), {"n": 1, "time": C.now(), "session": "s1", "text": "go to M5 now"})
env = dict(os.environ, SWARM_OWNER_TOKEN="tk")
PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
okj = [e for e in C.read_jsonl(C.p("jobs.jsonl")) if e.get("ev") == "end" and e.get("state") == "ok"]
p = subprocess.run([sys.executable, os.path.join(PKG, "swarm.py"), "cutover", "M5", "--prompt", "1"], env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
T.ok((p.returncode == 0) == bool(okj), "M5 only after one job ended ok live (%s, rc %d)" % (bool(okj), p.returncode))
if p.returncode:
    Q.log({"ev": "end", "id": "x", "state": "ok"})
    C.append_jsonl(C.p("owner", "OWNER_LOG.jsonl"), {"n": 2, "time": C.now() + 1, "session": "s1", "text": "go to M5 now"})
    p = subprocess.run([sys.executable, os.path.join(PKG, "swarm.py"), "cutover", "M5", "--prompt", "2"], env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
T.ok(p.returncode == 0 and D.mode() == "M5" and C.read_json(C.p("cutover.json"))["commit"], "cutover M5 bound: MODE M5, cutover.json")
T.ok(not os.path.exists(os.path.join(R, "bs_optimizer/lean/ADMIN_START.md")) and not os.path.exists(os.path.join(R, "bs_optimizer/node/start_lean_admin.sh")), "lean briefs/scripts removed")
ro = json.load(open(os.path.join(R, "bs_optimizer/active/gates/ROSTER.json")))
T.ok("socket" not in ro["roles"]["theory"] and "expert_session" in ro["roles"]["theory"], "ROSTER socket fields removed, expert kept")
T.ok(not os.path.exists(os.path.join(os.environ["SWARM_HELD"], "admins/experts/DISPATCH_theory.txt")), "DISPATCH files retired")
T.ok("Swarm-Job: cutover-M5" in subprocess.check_output(["git", "-C", R, "log", "-1", "--format=%B"]).decode(), "cutover commit carries a trailer")
TS.run_until_idle()
T.ok(Q.find(j["id"])[1] == "done", "M5: the waiting fork job runs end to end")
_env.commit("outside", bs_optimizer__x_md="y\n")
import records as RC
T.ok(len(RC.d28()) == 1, "trailer check on after the cutover")
sys.exit(T.done())
