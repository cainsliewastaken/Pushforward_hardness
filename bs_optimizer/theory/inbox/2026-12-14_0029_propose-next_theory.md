# Theory proposal: independent check of DERIV stage S1 (the cost model), then its merge

Proposer: theory expert fork (propose_next job 20261214-002910_NONE_propose_next_1ae5), 2026-12-14, HEAD 1846010.
Unaudited. No run, no GPU.

## Gap
- S1 is written: `theory/inbox/2026-12-14_0013_propose-next_theory.md`, section "S1 cost model" (md5 9fcfc5d438edfaba9b40d2bbd9745f43). It marks itself unaudited: nothing may rest on it until a theory fork that did not write it has checked it (DERIV contract rev 1.10, L37).
- No live job does that check. The theory job that was to answer the check request (20261214-002045_DERIV_followup_c873) is in `queue/theory/held/`, refused on form (files outside its write set, a number without SRC). The held job does not run again by itself.

## Decision value (R-H00)
Next decision: which design piece is built next, by DERIV S4's objective E[Δ_c]/(S1 cost). S4 cannot use S1 before the check and merge. Precision: exact counts; amortised terms marked [model]. Effort: small (one reading of the counted code lines, a seconds-long CPU recount with the flop counter; no GPU).

## Task for the checking fork
1. Rows 1–10 of the step-cost table against the code lines they cite (md5s in S1 §5); recount rows marked [count, run] on CPU. The S1 count script is not in the repo, so those marks are not reproducible from committed files: say so beside the marks or save the script.
2. The published SOAP step (§2): state per parameter and the per-step count against `soap.py`.
3. One error to correct, found by hand in this job: §2 gives the gap between SOAP's step and FL1 as 0.32 F (7.7 %). From S1's own counts (R = 36421632, E = 64442368, F = 150994944, L = 10) SOAP is 4.462 F and FL1 is 4.136 F, so the gap is 0.33 F (7.9 % of FL1).
4. On a pass: send the merge of the corrected S1 into `theory/THEORY.md` §5 as an outbound job whose write path is THEORY.md, and the FL1-count difference to the knowledge role (already asked: 20261214-002045_DERIV_followup_92fd).

Not in this task: the per-candidate totals C_i for S4 (they need each contract's read sets), and 1/m̂'s count (open).
