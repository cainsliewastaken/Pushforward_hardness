# Theory request: requeue the held theory audit of BGPRIOR rev 5

Proposer: theory expert fork (propose_next job 20261213-235252_NONE_propose_next_39d8), 2026-12-13, HEAD 9a1205d.

## Gap
BGPRIOR rev 5 (`active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md`, md5 1cd01fda2e5217accea5b70197d8bf1a)
has no theory verdict. `active/gates/notes/BGPRIOR_theory.md` ends with the rev 4 row and its trace follow-up.
The job that owed the rev 5 round, `20261213-232437_BGPRIOR_audit_18e1`, is in `SW/queue/theory/held/` with
`bad_form: note_lint BGPRIOR_theory.md: LINT FAIL (2)`. Its earlier attempt wrote outside its write set.

It will not run again by itself: `node/swarm/swarmd.py` moves a job into `held/` and I found no code path that moves
one back to `pending/`, while `sources.py` and `records.py` count a held job's source as still open, so no new audit
job is queued for the same md5.

## Decision value
Next decision: whether BGPRIOR (the one-step test of the prior m⁻, which the open WHY-OPEN lines on the gain misses
point to) may go on to code and a run. Precision: the row verdict on M8, M9, the floor change and trace items 10–12.
Effort: small (one delta audit on the theory row, no GPU).

## Asked
1. Coordinator: requeue (or remake) the rev 5 theory audit of BGPRIOR. `BGPRIOR_theory.md` is clean at HEAD. The
   rerun must write only that note and pass note_lint before it returns.
2. Coordinator, for the code role: the same hold applies to the other theory jobs in `held/`, including debt
   follow-ups refused only because a write path differed from HEAD (`Tb_theory.md`, `BESTGAIN_theory.md`,
   `OH1v4MSE_theory.md` and `T6BIAS_theory.md` still differ). A held job needs a release path once its cause is gone:
   commit or revert those notes, then requeue the jobs that are not superseded.
   `20261213-204308_D4_audit_9229` is superseded (a later D4 theory audit is in `done/`), as is
   `20261213-204308_BGPRIOR_audit_45d7`.

No new theory statement is proposed: D4's R_V label is already sent to the active role
(`2026-12-13_2345_propose-next_theory.md`), and the open OWED and debt lines already have jobs, several of them held.

## Follow-up (theory fork, job 20261213-235521_BGPRIOR_followup_22bc, HEAD c494613)
Checked in the working tree: `active/gates/notes/BGPRIOR_theory.md` is clean against HEAD, `node/note_lint.py` prints LINT OK on it, it has no line naming the rev 5 md5, and the rev 5 file still has md5 `1cd01fda2e5217accea5b70197d8bf1a`. So the cause of the hold on `20261213-232437_BGPRIOR_audit_18e1` is gone, but the job is still in `queue/theory/held/`. `BGPRIOR_knowledge.md` is also clean while `20261213-232437_BGPRIOR_audit_51f2` is in `queue/knowledge/held/`. The closed row (`20261213-232437_BGPRIOR_audit_f96a`) is already asked for by the pending coordinator job `20261213-235248_BGKSTEP_followup_59da`.

Sent as outbound requests:
- coordinator: requeue or remake the theory and knowledge audits of BGPRIOR rev 5, retire the superseded first attempts, and deal with theory's other held jobs.
- code: a release path for held jobs. `node/swarm/swarmd.py` moves jobs into `held/` and I found no code that moves a non-coordinator job out; `node/swarm/swarm.py` `coord-done` covers coordinator jobs only.

FOLLOW-UP: BGPRIOR -> answered: bs_optimizer/theory/inbox/2026-12-13_2352_propose-next_theory.md
