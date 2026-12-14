import json, os, shutil, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _env
t = _env.fresh()
import common as C, jobq as Q, tasks as K, records as RC, swarmd as D
T = _env.Tally("records")
C.ensure_dirs()
R = os.environ["SWARM_REPO"]; NODE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
shutil.copy(os.path.join(NODE, "commit_own.sh"), os.path.join(R, "bs_optimizer/node/"))
open(os.path.join(R, "bs_optimizer/node/debt_run.sh"), "w").write("#!/bin/bash\nexit 0\n"); os.chmod(os.path.join(R, "bs_optimizer/node/debt_run.sh"), 0o755)
os.environ["DEBT_RUN_NODE"] = os.path.join(t, "node")
os.makedirs(os.path.join(R, "bs_optimizer/active/gates"), exist_ok=True)
json.dump({"directions": [{"id": "D4", "file": "f", "title": "t", "stage": "s", "status": "proposed", "next": "n", "updated": "u"}]}, open(os.path.join(R, "bs_optimizer/STATUS.json"), "w"))
json.dump({"roles": {"theory": {"expert_session": "e-theory"}}, "coordinator_expert": {"session": "e-co"}}, open(os.path.join(R, "bs_optimizer/active/gates/ROSTER.json"), "w"))
json.dump({"_rules": "r", "open": [], "done": []}, open(os.path.join(R, "bs_optimizer/active/gates/ASSIGNMENTS.json"), "w"))
open(os.path.join(R, "bs_optimizer/active/inbox/INDEX.md"), "w").write("# idx\n\nfile | task | version (md5) | status | cited by\n---|---|---|---|---\n")
open(os.path.join(R, "bs_optimizer/active/inbox/2026-12-04_1200_x_BGK-req.md"), "w").write("req\n")
_env.commit("setup")
C.write_json(C.p("cutover.json"), {"commit": C.head()})
# STATUS from tasks
tk = K.new("D4"); K.apply(tk, {"ev": "contract", "md5": "e" * 32}); K.save(tk)
nt = K.new("NEWT"); K.save(nt)
T.ok(RC.write_status() == ["bs_optimizer/STATUS.json"], "STATUS written")
st = json.load(open(os.path.join(R, "bs_optimizer/STATUS.json")))["directions"]
d4 = [e for e in st if e["id"] == "D4"][0]
T.ok(d4["status"] == "contract_pending_audit" and d4["stage"].startswith("DRAFTED") and d4["history"][-1]["to"] == "contract_pending_audit" and d4["file"] == "f", "D4 entry: only stage/status/next/updated changed, history appended")
T.ok(any(e["id"] == "NEWT" and e["status"] == "proposed" for e in st), "new task appended")
T.ok(RC.write_status() == [], "no change, no write")
# ROSTER ack/calib
C.write_json(C.p("roster_state.json"), {"e-theory": {"ack": "abc1234", "calib": True}, "e-co": {"ack": "abc1234"}})
T.ok(RC.write_roster() and json.load(open(os.path.join(R, "bs_optimizer/active/gates/ROSTER.json")))["roles"]["theory"]["ack"] == "abc1234", "ROSTER ack from roster_state")
# ASSIGNMENTS
j = Q.make("theory", "followup", task="D4", source="debt:FU-1", fields={"item": "FU-1", "why": "w", "target": "-"}); Q.enqueue(j)
RC.write_assignments()
T.ok(json.load(open(os.path.join(R, "bs_optimizer/active/gates/ASSIGNMENTS.json")))["jobs"][0]["job"] == j["id"], "ASSIGNMENTS one entry per open job")
# INDEX row from an index_row output
C.append_jsonl(C.p("index_rows.jsonl"), {"role": "active", "file": "bs_optimizer/active/inbox/2026-12-04_1200_x_BGK-req.md", "desc": "request | for BGK", "job": "j-ir1"})
T.ok(RC.write_index() == ["bs_optimizer/active/inbox/INDEX.md"], "INDEX row written")
txt = open(os.path.join(R, "bs_optimizer/active/inbox/INDEX.md")).read()
T.ok("2026-12-04_1200_x_BGK-req.md | BGK |" in txt and "request / for BGK" in txt, "INDEX row structure by code, '|' escaped")
T.ok(RC.write_index() == [], "INDEX row not repeated")
T.ok("bs_optimizer/active/inbox/2026-12-04_1200_x_BGK-req.md" in C.read_json(C.p("inbox_indexed.json"), {}), "the row is recorded in the indexed set")
C.append_jsonl(C.p("index_rows.jsonl"), {"role": "active", "file": "bs_optimizer/active/inbox/2026-12-04_1200_x_BGK-req.md", "desc": "again", "job": "j-ir2"})
T.ok(RC.write_index() == [], "a second row for an indexed file is not written (field check)")
# dirty generated record (another chat's edit) is not written over
_env.commit("rows")
open(os.path.join(R, "bs_optimizer/STATUS.json"), "a").write(" ")
K.apply(tk, {"ev": "audit", "role": "closed", "verdict": "PASS", "md5": "e" * 32}); K.save(tk)
T.ok(RC.write_status() == [] and open(os.path.join(R, "bs_optimizer/STATUS.json")).read().endswith(" "), "dirty STATUS not regenerated")
T.ok(any("uncommitted" in i["text"] for i in C.read_jsonl(C.p("owner", "QUEUE.jsonl"))), "owner told about the dirty record")
subprocess.call(["git", "-C", R, "checkout", "-q", "--", "bs_optimizer/STATUS.json"])
# scripted job commits with trailers
rj = Q.make("coordinator", "records", source="dispatcher:cycle", fields={"item": ""}, write=[]); Q.enqueue(rj)
D.load_scripts()
T.ok("records" in D.SCRIPTS and "runs_rows" in D.SCRIPTS, "scripts registered on the dispatcher")
D.run_script(Q.find(rj["id"])[2])
T.ok(Q.find(rj["id"])[1] == "done", "records job ok: %s" % (Q.find(rj["id"])[2].get("result")))
log = subprocess.check_output(["git", "-C", R, "log", "-1", "--format=%B"]).decode()
T.ok("Swarm-Job: %s" % rj["id"] in log, "generated records committed with the trailer")
# D28
out = RC.d28()
T.ok(len(out) == 1 and "rows" in out[0], "D28 flags the commit without a trailer (only that one): %s" % out)
open(os.path.join(R, "bs_optimizer/STATUS.json"), "a").write("\n"); _env.commit("hand edit of STATUS")
out = RC.d28()
T.ok(len(out) == 1 and "generated record" in out[0], "D28 names a generated record changed without the trailer")
T.ok(RC.d28() == [], "D28 flags each commit once")
open(os.path.join(R, "README_x.md"), "w").write("x"); _env.commit("outside bs_optimizer")
T.ok(RC.d28() == [], "commits outside bs_optimizer/ are not flagged")
# incremental: only commits after the last scanned HEAD are read (owner 2026-12-14: 5.5 s per cycle on 3084 commits)
_calls = []
_g0 = C.git
C.git = lambda *a, **k: (_calls.append(a), _g0(*a, **k))[1]
RC.d28()
T.ok(not any(a and a[0] == "log" for a in _calls), "D28: HEAD unchanged since the last scan, no git log")
open(os.path.join(R, "bs_optimizer/STATUS.json"), "a").write("\n"); _env.commit("second hand edit")
_calls.clear(); out = RC.d28()
_lg = [a for a in _calls if a and a[0] == "log"]
T.ok(len(out) == 1 and _lg and not any(str(x).startswith(C.read_json(C.p("cutover.json"))["commit"]) for x in _lg[0]),
     "D28: a new commit is found by scanning from the last HEAD, not the cutover (%s)" % (_lg[0][:4] if _lg else None,))
C.git = _g0
# 2026-12-14: the dispatcher's record commits (Swarm-Role) and a registered chat's commits (Swarm-Chat) are not flagged
open(os.path.join(R, "bs_optimizer/x_role.md"), "w").write("r")
subprocess.check_call(["git", "-C", R, "add", "-A"]); subprocess.check_call(["git", "-C", R, "commit", "-qm", "rec", "-m", "Swarm-Role: dispatcher"])
T.ok(RC.d28() == [], "D28: a commit with Swarm-Role is the dispatcher's, not flagged")
C.write_json(C.p("sessions.json"), {"sessions": ["chat-reg-1"]})
open(os.path.join(R, "bs_optimizer/x_chat.md"), "w").write("c")
subprocess.check_call(["git", "-C", R, "add", "-A"]); subprocess.check_call(["git", "-C", R, "commit", "-qm", "coord", "-m", "Swarm-Chat: chat-reg-1"])
T.ok(RC.d28() == [], "D28: a registered chat's Swarm-Chat commit is not flagged")
open(os.path.join(R, "bs_optimizer/x_chat.md"), "w").write("d")
subprocess.check_call(["git", "-C", R, "add", "-A"]); subprocess.check_call(["git", "-C", R, "commit", "-qm", "stranger", "-m", "Swarm-Chat: not-registered"])
T.ok(len(RC.d28()) == 1, "D28: an unregistered Swarm-Chat commit is flagged")
sys.exit(T.done())
