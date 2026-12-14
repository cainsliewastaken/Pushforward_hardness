import json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _env
import test_swarmd_setup as TS
T = _env.Tally("cost")
C, Q, D, O = TS.C, TS.Q, TS.D, TS.owner
# cost totals shown per role and kind, today and week
for role, kind, c in (("theory", "audit", 2.0), ("theory", "fact", 1.0), ("knowledge", "fact", 0.5)):
    Q.log({"ev": "end", "id": "x", "role": role, "kind": kind, "cost_usd": c, "input_tokens": 10, "output_tokens": 5})
Q.log({"ev": "end", "id": "old", "role": "code", "kind": "code", "cost_usd": 9.0, "time": C.now() - 10 * 86400})
cl = O.cost_lines()
T.ok(cl[0].startswith("COST today: $3.50 in 3 jobs") and "role:theory $3.00/2" in cl[0] and "kind:fact $1.50/2" in cl[0], "today totals per role/kind: %s" % cl[0][:120])
T.ok(cl[1].startswith("COST week: $3.50"), "older than a week excluded")
C.append_jsonl(C.p("expert_size.jsonl"), {"role": "theory", "expert": "abcdef12", "tokens": 812345, "head": "h1"})
T.ok(any("EXPERT theory abcdef12: 812345 tokens" in l for l in O.queue_lines()), "expert size shown in the owner queue")
# batching
json.dump({"BATCH_MAX": 3, "BATCH_WAIT_CYCLES": 2, "CYCLE_S": 30}, open(C.p("limits.json"), "w"))
ids = []
for i in range(2):
    j = Q.make("knowledge", "index_row", source="inbox:x%d" % i, fields={"item": "bs_optimizer/knowledge/inbox/f%d.md" % i}, write=[])
    Q.enqueue(j); ids.append(j["id"])
D.cycle(0)
T.ok(all(Q.find(i)[1] == "pending" for i in ids), "2 batchable jobs < BATCH_MAX and young: wait")
j = Q.make("knowledge", "index_row", source="inbox:x2", fields={"item": "bs_optimizer/knowledge/inbox/f2.md"}, write=[]); Q.enqueue(j); ids.append(j["id"])
TS.plan([{"match": "BATCH of 3", "result": "\n".join("### %s\nrow for %s" % (i, i[-4:]) for i in ids)}])
n0 = TS.ncalls()
D.cycle(1)
for _ in range(100):          # launches no longer wait for the fork to start (2026-12-14): give the fake fork its moment
    if TS.ncalls() > n0:
        break
    time.sleep(0.05)
T.ok(all(Q.find(i)[1] == "running" for i in ids) and TS.ncalls() == n0 + 1, "BATCH_MAX reached: one fork for 3 jobs")
TS.run_until_idle()
T.ok(all(Q.find(i)[1] == "done" for i in ids), "each batch item ends ok separately")
ends = [e for e in C.read_jsonl(C.p("jobs.jsonl")) if e.get("ev") == "end" and e["id"] in ids]
T.ok(len(ends) == 3 and sum(1 for e in ends if e.get("cost_usd") is not None) == 1 and sum(1 for e in ends if e.get("batch")) == 2, "batch cost counted once, members point to the leader")
T.ok(len([e for e in C.read_jsonl(C.p("index_rows.jsonl")) if e["job"] in ids]) == 3, "each item's output reached its handler")
# age trigger: 2 cycles; a missing section -> that item bad_form only
ids2 = []
for i in range(2):
    j = Q.make("knowledge", "index_row", source="inbox:y%d" % i, fields={"item": "bs_optimizer/knowledge/inbox/g%d.md" % i}, write=[])
    Q.enqueue(j); ids2.append(j["id"])
TS.plan([{"match": "BATCH of 2", "result": "### %s\nrow g0" % ids2[0]}])
D.cycle(2)
T.ok(all(Q.find(i)[1] == "pending" for i in ids2), "young pair waits")
os.environ["SWARM_NOW"] = str(time.time() + 61); D.cycle(3); os.environ.pop("SWARM_NOW")
TS.reap_only(); time.sleep(0.5); TS.reap_only()
T.ok(Q.find(ids2[0])[1] == "done" and Q.find(ids2[1])[2]["attempts"] == 1, "oldest waited 2 cycles -> batch; item without a section is bad_form alone")
sys.exit(T.done())
