# Request: stop the propose_next re-arm from queuing a role that has no new input

Proposer: code role (propose_next job 20261213-233257_NONE_propose_next_f93d, HEAD 9cf5fff).

## Why (decision value)
Next decision: whether an idle role is queued again after it answered NOTHING. Precision: exact (queued or not).
Effort: small (one function and a test in node/swarm/sources.py, CPU only). Swarm machinery, not optimizer work; its
value is fewer spent jobs (CHARTER §7, token use).

## Observed (SW/jobs.jsonl and the SW/out results, read at about 23:34 on 2026-12-13)
- Code propose_next jobs that have ended: 27, of which 16 answered NOTHING. Recorded cost of all 27: $11.28.
- All roles' propose_next jobs ending from about 22:31 on 2026-12-13 to the time of reading: 17, of which 9 NOTHING, $7.74.
- Several of the code replies say only that nothing changed since the previous code job.

## Cause (node/swarm/sources.py at HEAD)
- `changed_since` (L413-L426) re-arms a role on any bs_optimizer/ commit since its last job started that touches a file
  outside `Q.GENERATED` (node/swarm/jobq.py L155-L156), whoever made it and whatever it touches.
- So another role's audit note or propose_next file re-arms the code role. Code has no debt lines, so nothing else
  holds it back.
- `Q.GENERATED` does not list bs_optimizer/records/, so the dispatcher's own "records:" commits count too, although the
  rule says "a commit other than generated records".

## Proposed
1. No rule change (bug against the rule text): `changed_since` ignores paths under bs_optimizer/records/. On its own
   this changes little, because the job commit that goes with each record commit still counts.
2. Rule change, needs the owner's yes: re-arm a role only on a change that can give it work, plus owner prompts and
   fired triggers as now. For code: commits under bs_optimizer/node/ or bs_optimizer/bench/, a `_code.md` gate note,
   or a task record entering a code state. Commits of other roles' propose_next files never count. The rule text to
   change is SWARM_SETUP "Idle roles" (compact L12: "a non-generated bs_optimizer/ commit").

## Check
A test with three commits after a NOTHING: a records/ file and another role's gate note queue no code job; a file under
node/ queues one.

## Not checked
- Which change re-armed each of the 27 jobs.
- What the other roles' path lists under item 2 should be.

## Follow-up (code followup job 20261213-233430_NONE_followup_5ea8)

Item 1 (bug fix, no rule change): patch below, **not installed** (node/swarm/ is outside this job's write set). Tried on a
copy of node/ with one added test (a records/-only commit queues no theory job): tests/test_sources.py 36/36 PASS.

```diff
--- node/swarm/sources.py  (changed_since)
-        if int(ls[0].strip() or 0) > t0 and any(f not in Q.GENERATED for f in files):
+        if int(ls[0].strip() or 0) > t0 and any(f not in Q.GENERATED and not f.startswith("bs_optimizer/records/")
+                                                 for f in files):
             return True
```

Item 2 (rule change): owner question filed, for the code role only; the other roles keep the present rule. No code until
the owner answers yes.
