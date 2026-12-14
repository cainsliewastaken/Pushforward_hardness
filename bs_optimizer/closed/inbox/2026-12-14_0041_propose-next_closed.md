# Closed propose_next: BGKSTEP's current contract has no recorded closed verdict (job 20261214-004122_NONE_propose_next_6246, HEAD c10efe6)

Unaudited. No run, no GPU. Nothing reopened or closed by this file.

## Why (decision value)
Next decision: whether BGKSTEP leaves AUDITING (to a revision that answers theory's BLOCK, or to signatures). Precision: exact (task record and job records). Effort: small (retire one held job, run one closed delta audit).

## Observed
- `$SCRATCH/hn_logs/swarm/tasks/BGKSTEP.json`: state AUDITING, contract md5 9755552db1c69cc1094e5f73c7f4039a; verdicts knowledge PASS and theory BLOCK; no closed verdict.
- The closed audit for that md5, `20261214-003340_BGKSTEP_audit_ff25`, is in `queue/closed/held`: "note_lint bs_optimizer/active/gates/notes/BGKSTEP_closed.md: LINT FAIL (1)". Its one retry is used.
- The note at HEAD is still the audit of the earlier md5 625a40c1 (`active/gates/notes/BGKSTEP_closed.md` L5; L54 VERDICT: BLOCK).
- No other closed job for BGKSTEP is pending, running or held. `closed/INDEX.md` MSEgap:q2 rests on BGKSTEP carrying the k = 60 reading.

## Likely cause (inferred, not verified)
The job's reply says it wrote the note "replacing the rev 2 note". `node/note_lint.py` refuses changed earlier lines (gate notes are append-only). The rejected note was not kept, so the lint line itself was not seen.

## The follow-up
1. Ask the coordinator to retire `20261214-003340_BGKSTEP_audit_ff25` and queue the closed audit of md5 9755552d again, or release it.
2. That audit appends its rev 3 section below the rev 2 text in `BGKSTEP_closed.md` and changes no earlier line.
3. The verdict in ff25's rejected reply was never counted; the new audit reaches its own.

## Follow-up filed (job 20261214-004323_BGKSTEP_followup_9bf3, HEAD 90348af)
Re-checked: ff25 is still held; no other closed job for BGKSTEP is pending, running or held; the contract file's md5 is still 9755552db1c69cc1094e5f73c7f4039a; the note has no uncommitted change; BGKSTEP.json has no closed, active or code verdict.
- `node/note_lint.py` refuses changed earlier lines of a gate note. That this is what failed ff25 is still inferred.
- `swarm release` moves a held job back to pending with its text unchanged (`node/swarm/swarm.py`, release). ff25's text carries only its first retry reason, so a plain release does not tell the rerun to append. A requeued job with that instruction is preferred.
- Sent as an outbound request to the coordinator. Not closed, not reopened, no job touched by this fork.
