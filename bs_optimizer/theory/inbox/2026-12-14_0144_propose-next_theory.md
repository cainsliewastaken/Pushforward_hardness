# Theory proposal: merge the checked DERIV S4 statement into THEORY.md

Proposer: theory dispatcher fork (propose_next job 20261214-014442_NONE_propose_next_6748, HEAD 72c2d24), 2026-12-14.
Nothing is derived here. No run, no GPU.

## Gap
- The S4 statement and its separate check are both in `theory/inbox/2026-12-14_0106_propose-next_theory.md`
  (md5 8e5141640bc09ff8db9f4e3b4df91709). The check's verdict is PASS with corrections C1–C8, to be applied at merge
  (section "S4 check").
- `theory/THEORY.md` at this HEAD has no section for it. §10.2 "The per-flop template" is still under "Not yet theory"
  (L784) with its OWED line (L801).
- The job that owed the merge, `20261214-012116_DERIV_followup_895b`, is in the swarm queue's `theory/held/`, refused as
  `bad_form` for a write outside its set (`SW/owner/yes.jsonl`). A held job does not run again by itself.

## Decision value (R-H00)
- Next decision: DERIV's close, and which design piece is built next by S4's objective. The contract stops when S4's CE
  update is stated in theory/ with its marks and its inputs labelled; until the merge nothing may rest on the statement.
- Precision: exact transfer of the checked text with C1–C8.
- Effort: small (one merge; no new derivation).

## Needed? (R-H0)
- R-H0a: not a measurement; the theory already answers it and the answer is not yet written in.
- R-H0b: a grep of `theory/THEORY.md` finds no §5.14 and no merged S4 text.
- R-H0c: not a repeat; the held job produced no commit to THEORY.md.

## What the merge has to do
1. Add §5.14 from the "S4 statement" section with C1–C8 applied.
2. Remove §10.2 and its OWED line (old text stays in git; cite the commit, as the check's merge note says), and record
   `DONE: turn §10.2 (the per-flop template) into a theory statement or drop it | <path:line>`.
3. Before writing the input table, read `records/facts/d4_onestep_ce_r26.json` (written after the check): if it measures a
   quantity that a row marks "stand-in only" or "open" (the gain value in C7's second row, the decreases in C8), label the
   row from that record; no other change to the checked statement.

## Not proposed, noted
Other theory jobs are held the same way and will not run again by themselves: the audits of BGKSTEP rev 2
(`20261214-012351_BGKSTEP_audit_1dc0`) and BENCH.f1 (`20261214-012515_BENCH.f1_audit_5eaf`), both refused on note lint,
and `20261214-012506_NONE_followup_6010`. Putting a held job back is code's mechanism, not a theory task.

## Follow-up (job 20261214-014645_DERIV_followup_8283, HEAD bac2b63)
- The proposal stands. `theory/THEORY.md` was last changed by commit 678143c and has no §5.14; the S4 file's md5 is the
  one stated above.
- This job's write set is this file only, so the merge is filed again as an outbound follow-up whose target is
  `theory/THEORY.md`.
- The held job's recorded reason is a write to `SW/owner/yes.jsonl`. `node/swarm/swarmd.py` `_owner_written_by_code`
  now lists that file as code-written, so the same attribution is not expected to hold the new job.
- Also for the merge: the check's "Checked and held" list says §5.11b's D3 total rounds to 161.5 F, not the 161.4
  printed there.
