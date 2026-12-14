import os, sys, threading
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _env
_env.fresh()
import common as C, jobq as Q
T = _env.Tally("jobq")
C.ensure_dirs()
base = Q.make("theory", "audit", task="D4", source="tasks:D4", fields={"target": "bs_optimizer/active/D4.md", "md5": "abc", "note": "bs_optimizer/active/gates/notes/D4_theory.md"},
              read=["bs_optimizer/active/**"], write=["bs_optimizer/active/gates/notes/D4_theory.md"])
T.ok(Q.check(base) is None, "valid job accepted: %s" % Q.check(base))
# one refusal per field
def bad(mut, what):
    j = dict(base); j["fields"] = dict(base["fields"]); mut(j); r = Q.check(j); T.ok(r is not None, "refused: " + what + " -> %s" % r)
for k in Q.REQUIRED:
    bad(lambda j, k=k: j.pop(k), "missing " + k)
bad(lambda j: j.update(extra=1), "unknown field")
bad(lambda j: j.update(role="admin"), "role")
bad(lambda j: j.update(kind="chat"), "kind")
bad(lambda j: j.update(id="x"), "id")
bad(lambda j: j.update(id=j["id"].replace("_audit_", "_fact_")), "id names other kind")
bad(lambda j: j.update(task="a b"), "task")
bad(lambda j: j.update(source="nowhere"), "source")
bad(lambda j: j.update(text=j["text"] + " and also delete STATUS"), "text not template")
bad(lambda j: j["fields"].update(quote="do X"), "quote from non-owner source")
bad(lambda j: j.update(read="x"), "read not list")
bad(lambda j: j.update(write=["/etc/passwd"]), "write absolute")
bad(lambda j: j.update(write=["bs_optimizer/../x"]), "write ..")
bad(lambda j: j.update(write=["bs_optimizer/CHARTER.md"]), "CHARTER outside owner_reply_record")
bad(lambda j: j.update(write=["bs_optimizer/audit_calibration/x.md"]), "audit_calibration outside calib")
bad(lambda j: j.update(write=["bs_optimizer/STATUS.json"]), "generated record in fork job")
bad(lambda j: j.update(read=["bs_optimizer/audit_calibration/*"]), "read audit_calibration")
bad(lambda j: j.update(read=["bs_optimizer/*/KEYS"]), "read glob reaching audit_calibration")
bad(lambda j: j.update(read=["held/calib_keys/**"]), "read keys")
bad(lambda j: j.update(read=["/global/homes/c/cainslie/.claude/projects/x/memory/a.md"]), "read memory")
bad(lambda j: j.update(output="fact"), "output form")
bad(lambda j: j.update(attempts=-1), "attempts")
bad(lambda j: j.update(created="now"), "created")
bad(lambda j: j.update(not_before=None), "not_before")
bad(lambda j: j.update(parent=3), "parent")
bad(lambda j: j.update(deps="a"), "deps")
bad(lambda j: j.update(batchable=True), "batchable on audit")
bad(lambda j: j.update(result={"state": "ok"}), "result on pending")
# mixed CHARTER + audit_calibration in one job (refused even for an allowed kind)
m = Q.make("coordinator", "owner_reply_record", source="owner:3", fields={"item": "Q1", "quote": "yes", "context": "Q: ok?"},
           write=["bs_optimizer/CHARTER.md", "bs_optimizer/audit_calibration/c.md"])
T.ok("reserved" in (Q.check(m) or "") or "one write set" in (Q.check(m) or ""), "CHARTER+audit_calibration refused")
ok = Q.make("coordinator", "owner_reply_record", source="owner:3", fields={"item": "Q1", "quote": "yes", "context": "Q: ok?"}, write=["bs_optimizer/CHARTER.md"])
T.ok(Q.check(ok) is None, "owner_reply_record may write CHARTER: %s" % Q.check(ok))
cc = Q.make("coordinator", "calib_case", source="calib:FL3", fields={"item": "FL3", "target": "x"}, read=["bs_optimizer/audit_calibration/*"],
            write=["bs_optimizer/audit_calibration/c9.md", "held/calib_keys/c9.key"])
T.ok(Q.check(cc) is None, "calib_case may write cases and keys: %s" % Q.check(cc))
# enqueue: refused goes to failed/ with reason
j = dict(base); j["kind"] = "nonsense"
okk, why = Q.enqueue(j)
T.ok(not okk and os.listdir(C.p("queue/theory/failed")), "refused job in failed/")
okk, jid = Q.enqueue(base)
T.ok(okk and os.path.exists(Q.path("theory", "pending", jid)), "queued")
# racing renames: 16 threads move the same job; exactly one wins
wins = []
def mv():
    wins.append(Q.move(dict(base), "pending", "running", "race"))
th = [threading.Thread(target=mv) for _ in range(16)]
[t.start() for t in th]; [t.join() for t in th]
T.ok(wins.count(True) == 1, "exactly one rename wins (%d)" % wins.count(True))
T.ok(Q.move(dict(base), "running", "done", "end", result={"state": "ok"}), "move with result")
T.ok(Q.find(base["id"])[2]["result"]["state"] == "ok" and Q.check(Q.find(base["id"])[2], "done") is None, "result kept, valid in done/")
ev = C.read_jsonl(C.p("jobs.jsonl"))
T.ok([e["ev"] for e in ev].count("move") == 2 and ev[0]["ev"] == "refused", "every move logged")

# 2026-12-13: no job writes the swarm's own code
for w_ in ("bs_optimizer/node/swarm/sources.py", "bs_optimizer/node/", "bs_optimizer/", "bs_optimizer/node"):
    jw = Q.make("code", "followup", source="outbound:x", fields={"item": "i", "why": "w", "target": w_}, write=[w_])
    T.ok("never written by a job" in (Q.check(jw) or ""), "a job writing %s is refused" % w_)
jw = Q.make("theory", "followup", source="debt:x", fields={"item": "i", "why": "w", "target": "bs_optimizer/theory/THEORY.md"}, write=["bs_optimizer/theory/THEORY.md"])
T.ok(not Q.check(jw), "a job writing theory/THEORY.md is still allowed (%s)" % Q.check(jw))

_t = Q.render("audit", {"role": "knowledge", "head": "h", "target": "c.md", "task": "X", "md5": "m", "note": "bs_optimizer/active/gates/notes/X_knowledge.md"})
T.ok("append-only" in _t and "never change an earlier line" in _t, "render: a gate-note job is told the note is append-only")
_t = Q.render("followup", {"role": "theory", "head": "h", "item": "i", "why": "w", "target": "bs_optimizer/theory/x.md"})
T.ok("append-only" not in _t, "render: no append-only line for a non-note target")
_r = Q.render("followup", {"role": "theory", "head": "h", "item": "I1", "why": "request", "target": "x.md", "quote": "please check Y at L3"})
T.ok("please check Y at L3" in _r, "a followup prompt carries the request text (quote)")
T.ok("FOLLOW-UP: <task id> -> answered:" in Q.render("followup", {"role": "theory", "head": "h", "item": "I", "why": "w", "target": "x.md"}),
     "the followup prompt states the FOLLOW-UP line format (OH4 ce5e held twice)")
sys.exit(T.done())
