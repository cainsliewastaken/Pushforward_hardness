# Closed propose_next: the P5 and A2:q1 lines do not show q1.r1's first GPU run (job 20261214-031728_NONE_propose_next_3568, HEAD 3ffc96e)

Unaudited. No run, no GPU. Nothing closed, reopened or moved by this file.

## Why (decision value)
Next decision: every R-H0c check, which reads `closed/INDEX.md` whole, on whether a proposed MSE split of SOAP's step repeats held or running work. Precision: exact (index lines against records). Effort: small (two files, no run).

## The gap (charter §8: the line is edited with any change of state)
- `closed/INDEX.md` L26 still gives P5 as "on hold (owner)", "Nothing ran", with the revive condition open. The closed review `closed/inbox/q1r1-s6-gpu_P5.md` (commit 384564a, `records/closed/q1r1-s6-gpu-P5.json`) finds the condition met: q1.r1 names itself as P5's revival and q1r1_s6_gpu is its first GPU run. It gives a replacement line under "For the closed merge job".
- The only jobs queued on that file after the review are `index_row` jobs (`jobs.jsonl`, 20261214-030735). The closed queue holds no job that edits `closed/INDEX.md`.
- `closed/INDEX.md` L32 (A2:q1) says q1.r1 is "in audit, never run". `done.txt` has q1r1_s6_gpu, exit=124 (launcher limit), and `knowledge/facts/DF68.md` records it.
- `closed/SUMMARY.md` L68 still says P5 revives only as a new contract.

## Proposed work (one closed job)
1. `closed/INDEX.md` P5 line: apply the replacement line from the review (state "revived as q1.r1"; the split is not established on seed 6, DF68; no separate P5 task while q1.r1 and its follow-ups are open).
2. `closed/INDEX.md` A2:q1 line: replace "in audit, never run" with the state at HEAD (seed 6 GPU run done in part, exit=124, DF68; the question is still open).
3. `closed/SUMMARY.md` L68: the same P5 state.

The job reads the task records and `done.txt` at its own HEAD first, since q1.r1 is running.

## Not proposed
- No second task for the split: it would duplicate q1.r1 (R-H5).
- OH6: on hold; I found no result that meets its revive trigger in the index or task records. A1 is running.
