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

## Exact edits (follow-up job 20261214-032000_P5_followup_7b2d, checked at HEAD 2bb25f0; unaudited)
This job may write only this note, so the two canonical files are routed as follow-ups. State read: q1.r1 RUNNING, q1.r1.m1 RUNNING, q1.r1.u1 and q1.r1.u2 DRAFTED, q1.r1.u3 AUDITING; q1r1_s6_gpu exit=124 in `done.txt`, recorded in DF68. If a state has moved when the edit is made, write the state read then.

`closed/INDEX.md`, replace the line beginning `| P5 |` with:

| P5 | revived as q1.r1 (closed review of q1r1_s6_gpu; hold was the owner's) | P2's information/operator split of SOAP's one-step decrease, re-measured on MSE | Nothing ran under P5. q1.r1 takes up the split with its why question; its seed 6 run did not establish information against operator (corner c unsolved, DF68) | Only through q1.r1 and its follow-ups; no separate P5 task while they are open | `active/inbox/2026-12-13_q1.r1.md`, `closed/inbox/q1r1-s6-gpu_P5.md`, `active/ON_HOLD_2026-11-28.md#p5` |

`closed/INDEX.md`, replace the line beginning `| A2:q1 |` with:

| A2:q1 | reopened (closed review, 2026-12-13) as task q1.r1 | Why published SOAP's MSE failures above rate 0.02 are abrupt and seed-dependent (knowledge R1); A2 itself stays done | A2 ended without an explanation (branch C, preliminary, one seed per pair, contract v3 unaudited) and the question was sent to no task. q1.r1 asks it per step (scale, gradient estimate, operator); its seed 6 GPU run stopped part way (exit=124, DF68); the question is open | — (open: the task is in active/) | `records/closed/A2-q1.json`, `closed/inbox/A2_q1.md`, `active/inbox/2026-12-13_q1.r1.md` |

`closed/SUMMARY.md`, replace the bullet beginning `- **A2:q1, reopened as task q1.r1` with:

- **A2:q1, reopened as task q1.r1 (seed 6 run stopped part way, open):** why published SOAP's MSE failures above rate 0.02 are abrupt and seed-dependent; A2 ended with one seed per pair and no explanation [F14, F1c, DF68].

`closed/SUMMARY.md`, replace the bullet beginning `- **P5, P2's information/operator split on MSE:**` with:

- **P5, P2's information/operator split on MSE:** revived as q1.r1 (the owner's hold was not a closure); the split is not established on seed 6, and no separate P5 task is opened while q1.r1 and its follow-ups are open. P4 was merged into P7, neither held nor closed [P5, DF68].

After the SUMMARY edit, run `bench/check_summaries.py`. The header of `closed/SUMMARY.md` and its `On hold` section title need no change.
