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


# D17
C.owner_item("noticed", "NOTICED a", "notice:la"); C.owner_item("noticed", "NOTICED b", "notice:lb")
C.owner_item("noticed", "NOTICED c", "notice:lc")
_d17 = K.new("DS"); _d17.update(state="RUNNING", plan=["la", "lb", "lc"], runs={"la": "NOTICED", "lb": "NOTICED"}); K.save(_d17)
C.write_json(C.p("runs", "lb.json"), {"launched": C.now()})
os.environ["SWARM_NOW"] = str(time.time() + 700); s = ids(); os.environ.pop("SWARM_NOW")
T.ok("D17-la" in s and "D17-lb" not in s, "D17 HIT / NON-HIT")
T.ok("D17-lc" not in s, "D17: a run put back to unrun (no NOTICED state) is not debt")
_d17["state"] = "CLOSED"; _d17["runs"] = {}; K.save(_d17)
# D19
tk = K.new("CP", code=True); tk.update(state="CODE_PASS", code_pass="d", diff_md5="d"); tk["history"].append({"time": C.now() - 100}); K.save(tk)
tk2 = K.new("CI", code=True); tk2.update(state="CODE_PASS"); tk2["history"].append({"time": C.now() - 100}); K.save(tk2)
Q.enqueue(Q.make("coordinator", "install", task="CI", source="tasks:CI", fields={"item": "CI"}))
s = ids(); T.ok("D19-CP" in s and "D19-CI" not in s, "D19 HIT / NON-HIT")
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
# written per role; owner-only rows do not become jobs
W.write()
T.ok("D26-" in open(C.p("debt", "DEBT_coordinator.txt")).read() and "D19-CP" in open(C.p("debt", "DEBT_code.txt")).read(), "written per role")
T.ok(not any(hasattr(W, f) for f in ("d16", "d18", "d21", "d23", "d24", "d30")), "text/held scans removed from the cycle (owner 2026-12-13)")
import sources as S
for st in ("pending",):
    for x in Q.jobs(None, st):
        Q.move(x, st, "done", "t", result={"state": "ok", "end": C.now()})
S.src_debt(S.state(), S.open_sources())
T.ok(not [x for x in Q.jobs(None, "pending") if x["source"].startswith("debt:D26-")] and any("D26-" in i["text"] for i in C.read_jsonl(C.p("owner", "QUEUE.jsonl"))), "D26 goes to the owner queue, not a job")
T.ok(not any(x["source"] == "debt:D19-CP" for x in Q.jobs(None, "pending")) and any("D19-CP" in i["text"] for i in C.read_jsonl(C.p("owner", "QUEUE.jsonl"))),
     "D19 goes to the owner queue (no install script exists), never a free-text job")
sys.exit(T.done())
