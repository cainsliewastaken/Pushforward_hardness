import json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _env
t = _env.fresh()
NODE = os.path.join(t, "node"); os.makedirs(os.path.join(NODE, "debt")); os.environ["DEBT_NODE"] = NODE
import common as C, jobq as Q, tasks as K, swdebt as W
T = _env.Tally("swdebt")
C.ensure_dirs(); os.makedirs(C.p("runs"), exist_ok=True)
R = os.environ["SWARM_REPO"]


def ids():
    return set(x[1] for x in W.collect())


# D16
json.dump({"directions": [{"id": "RT", "status": "running"}, {"id": "RN", "status": "running"}]}, open(os.path.join(R, "bs_optimizer/STATUS.json"), "w"))
for tid, lab in (("RT", "rt1"), ("RN", "rn1")):
    open(os.path.join(R, "bs_optimizer/active/gates/notes/%s_active.md" % tid), "w").write("RUN: %s | ./x\n" % lab)
_env.commit("d16")
open(os.path.join(NODE, "rn1.log"), "w").write("live\n")
s = ids(); T.ok("D16-RT" in s and "D16-RN" not in s, "D16 HIT (no log) / NON-HIT (fresh log)")
# D17
C.owner_item("noticed", "NOTICED a", "notice:la"); C.owner_item("noticed", "NOTICED b", "notice:lb")
C.write_json(C.p("runs", "lb.json"), {"launched": C.now()})
os.environ["SWARM_NOW"] = str(time.time() + 700); s = ids(); os.environ.pop("SWARM_NOW")
T.ok("D17-la" in s and "D17-lb" not in s, "D17 HIT / NON-HIT")
# D18
os.makedirs(os.path.join(os.environ["SWARM_HELD"], "admins/theory_lean"), exist_ok=True)
open(os.path.join(os.environ["SWARM_HELD"], "admins/theory_lean/n.md"), "w").write("FOLLOW-UP: FU-9 -> contract X\nFOLLOW-UP: FU-8 -> contract Y\n")
open(os.path.join(R, "bs_optimizer/active/gates/notes/Z_theory.md"), "w").write("FOLLOW-UP: FU-8 -> contract Y\n"); _env.commit("d18")
s = ids(); T.ok("D18-FU-9" in s and "D18-FU-8" not in s, "D18 HIT (held only) / NON-HIT (committed copy)")
# D19
tk = K.new("CP", code=True); tk.update(state="CODE_PASS", code_pass="d", diff_md5="d"); tk["history"].append({"time": C.now() - 100}); K.save(tk)
tk2 = K.new("CI", code=True); tk2.update(state="CODE_PASS"); tk2["history"].append({"time": C.now() - 100}); K.save(tk2)
Q.enqueue(Q.make("coordinator", "install", task="CI", source="tasks:CI", fields={"item": "CI"}))
s = ids(); T.ok("D19-CP" in s and "D19-CI" not in s, "D19 HIT / NON-HIT")
# D21
open(os.path.join(R, "bs_optimizer/knowledge/inbox/2026-12-01_req_R10_x.md") if os.path.isdir(os.path.join(R, "bs_optimizer/knowledge/inbox")) else os.path.join(R, "x"), "w") if False else None
os.makedirs(os.path.join(R, "bs_optimizer/knowledge/inbox"), exist_ok=True)
open(os.path.join(R, "bs_optimizer/knowledge/inbox/2026-12-01_req_R10_x.md"), "w").write("r")
open(os.path.join(R, "bs_optimizer/knowledge/inbox/2026-12-01_req_R11_x.md"), "w").write("r")
open(os.path.join(R, "bs_optimizer/knowledge/inbox/2026-12-01_req_R12_x.md"), "w").write("r")
open(os.path.join(R, "bs_optimizer/knowledge/inbox/2026-12-01_req_R13_x.md"), "w").write("r")
# R11: id before the marker; R12: id after the marker (fix 2f9a946); R13: id on a bullet with no marker, still debt
open(os.path.join(R, "bs_optimizer/knowledge/SUMMARY.md"), "w").write("- R11 cover: COVERED by F3\n- x REQUESTED: a (R12)\n- R13 open, nothing filed yet\n"); _env.commit("d21")
s = ids(); T.ok("D21-R10" in s and "D21-R11" not in s, "D21 HIT / NON-HIT")
T.ok("D21-R12" not in s and "D21-R13" in s, "D21 id after the marker counts (R12); id without a marker is still debt (R13)")
# D23
C.write_json(C.p("out", "j1.json"), {"result": "REQUEST R14 to theory and REQUEST R11 to knowledge"})
s = ids(); T.ok("D23-R14" in s and "D23-R11" not in s, "D23 HIT / NON-HIT")
# D24
open(os.path.join(R, "bs_optimizer/active/gates/notes/H_closed.md"), "w").write("x\nHOLD: waiting for data\nend\n\nHOLD: waiting for b\nTRIGGER: file a exists\nnot needed now; the revision holding it is on hold\n"); _env.commit("d24")
s = ids(); T.ok("D24-H_closed-L2" in s and "D24-H_closed-L5" not in s and "D24-H_closed-L7" not in s,
                "D24: a HOLD: key without TRIGGER is debt; with TRIGGER it is not; prose 'on hold' is not a hold (%s)" % sorted(x for x in s if x.startswith("D24")))
# D26
j = Q.make("theory", "followup", source="debt:z", fields={"item": "z", "why": "w", "target": "-"}); Q.enqueue(j); Q.move(j, "pending", "held", "bad", result={"state": "bad_form", "reason": "form"})
j2 = Q.make("theory", "followup", source="debt:y", fields={"item": "y", "why": "w", "target": "-"}); Q.enqueue(j2); Q.move(j2, "pending", "failed", "cleanup", result={"state": "superseded"})
s = ids(); T.ok("D26-%s" % j["id"] in s and "D26-%s" % j2["id"] not in s, "D26 HIT / NON-HIT")
# D27
C.append_jsonl(C.p("refusals.jsonl"), {"n": 1, "what": "w"}); C.append_jsonl(C.p("refusals.jsonl"), {"n": 2, "what": "w"}); C.append_jsonl(C.p("refusals.jsonl"), {"n": 2, "acked": True})
s = ids(); T.ok("D27-1" in s and "D27-2" not in s, "D27 HIT / NON-HIT")
# D29
u = Q.make("code", "update", source="rulefile:h", fields={"head": "h", "files": "f", "expert": "e"}); Q.enqueue(u)
Q.enqueue(Q.make("code", "code_review", source="tasks:x", fields={"target": "t", "md5": "m", "note": "n"}))
os.environ["SWARM_NOW"] = str(time.time() + 100); s = ids(); os.environ.pop("SWARM_NOW")
T.ok("D29-%s" % u["id"] in s and not any(x.startswith("D29-") and "knowledge" in x for x in s), "D29 HIT")
s = ids(); T.ok("D29-%s" % u["id"] not in s, "D29 NON-HIT within one cycle")
# D30
open(os.path.join(NODE, "debt", "DEBT_theory.txt"), "w").write("DEBT theory: FU-77 | owed | x\n")
for did in ("FU-77", "FU-78"):
    jj = Q.make("theory", "followup", source="debt:%s" % did, fields={"item": did, "why": "w", "target": "-"}); Q.enqueue(jj)
    Q.move(jj, "pending", "done", "ok", result={"state": "ok", "end": C.now() - 200})
s = ids(); T.ok("D30-FU-77" in s and "D30-FU-78" not in s, "D30 HIT / NON-HIT")
# written per role; owner-only rows do not become jobs
W.write()
T.ok("D26-" in open(C.p("debt", "DEBT_coordinator.txt")).read() and "D18-FU-9" in open(C.p("debt", "DEBT_theory.txt")).read(), "written per role")
import sources as S
for st in ("pending",):
    for x in Q.jobs(None, st):
        Q.move(x, st, "done", "t", result={"state": "ok", "end": C.now()})
S.src_debt(S.state(), S.open_sources())
T.ok(not [x for x in Q.jobs(None, "pending") if x["source"].startswith("debt:D26-")] and any("D26-" in i["text"] for i in C.read_jsonl(C.p("owner", "QUEUE.jsonl"))), "D26 goes to the owner queue, not a job")
T.ok(any(x["source"] == "debt:D18-FU-9" for x in Q.jobs("theory", "pending")), "D18 becomes a theory job")
sys.exit(T.done())
