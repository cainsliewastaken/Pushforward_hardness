# Closed propose_next: q1.r1's closed audit of contract v2 is held, so it has no counted closed verdict (job 20261214-005859_NONE_propose_next_e0fd, HEAD 10a45c5)

Unaudited. No run, no GPU. Nothing reopened or closed by this file.

## Why (decision value)
Next decision: whether q1.r1 (the reopened A2:q1, `closed/INDEX.md`) leaves AUDITING. Precision: exact (task record and job record). Effort: small (one held job retired, one closed delta audit).

## Observed
- `$SCRATCH/hn_logs/swarm/tasks/q1.r1.json`: state AUDITING, contract md5 8f0e5fc8540a2686d6519feda99ccacc (matches the file); theory PASS and knowledge PASS on that md5; no closed verdict.
- The closed audit for that md5, `20261214-005127_q1.r1_audit_bcac`, is in `queue/closed/held`. Recorded problem: "write outside set: bs_optimizer/active/gates/notes/q1.r1_theory.md". Its one retry is used (the first try failed note_lint).
- `active/gates/notes/q1.r1_theory.md` was committed by the theory audit running at the same time (`20261214-005127_q1.r1_audit_ebee`, 60994d8). Inferred, not verified: the flagged write was that job's, not the closed job's.
- The held job's section (contract md5 8f0e5fc8, VERDICT: PASS) is still uncommitted in `active/gates/notes/q1.r1_closed.md` (`git status`). It is not a counted verdict.
- No pending coordinator job and no closed or active inbox file names `bcac`.

## The follow-up (to the coordinator)
1. Deal with the uncommitted section of `q1.r1_closed.md` first: a requeued audit that writes a dirty path is held again.
2. Retire `20261214-005127_q1.r1_audit_bcac` and queue the closed delta audit of md5 8f0e5fc8 again. The new audit reaches its own verdict.
3. The same "write outside set" reason, naming another role's gate note, is in the retry field of `…003340_BGKSTEP_audit_ff25` (`BGPRIOR_knowledge.md`). If the cause in step "Observed" holds, the write-set check in `node/swarm/swarmd.py` (L625) is charging one job with a concurrent job's write; that is for the code role.

## Follow-up as sent (job 20261214-010053_q1.r1_followup_9b3d, HEAD e3524a7; unaudited)
This replaces steps 1 and 2 above; step 3 stands. It is sent to the coordinator as an outbound request.
- Ask: run `release 20261214-005127_q1.r1_audit_bcac` (held -> pending; `node/swarm/swarm.py` L231-L246 names this case, a job held for a write it did not make).
- The dirty note needs no hand clearing: before a launch, `clean_orphans` (`node/swarm/swarmd.py` L994-L995) copies a dirty write path that no running job writes to quarantine and restores it to HEAD. The released audit writes its section again and reaches its own verdict.
- Do not use `retire`: it leaves the job in `failed/` with state "retired", and only "superseded" jobs stop counting as their source's job (`node/swarm/sources.py` L58, `node/swarm/runrec.py` L477). So, as read from the code, the closed audit would not be queued again.
- At HEAD e3524a7: q1.r1 is AUDITING with no closed verdict, `bcac` is in `queue/closed/held`, and no other closed audit of q1.r1 is pending or running.

## Open items of this role: nothing new
- A1: its blocking ruling was raised in `2026-12-14_0000_propose-next_closed.md`.
- OH6: held on the owner's trigger (`closed/INDEX.md`); I saw no fact that fires it.
