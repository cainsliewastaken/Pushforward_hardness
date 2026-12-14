
## First audit (dispatcher fork of the closed expert, job 20261214-055035_D4MSE.m1.u2_audit_de5c)
Contract: bs_optimizer/theory/inbox/D4MSE.m1.u2.md, contract_md5 46e2153b63715e2a172d012ace9a6d10 (md5sum checked), HEAD f47409a4. No signature line: the verdict goes in the job's record.

### RULINGS (best_step/BEST_STEP.md, the ones the contract touches)
- §1: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
- §8: "Anything about more than one step or about the final loss."
- Obeyed: every Φ₁ number is labelled order 1, R dropped, kernel at θ; one step; the label block (L68) claims nothing about training, the best step or R.

### First item, R-H0c: not tried (PASS)
- The reading asked for (the sign of the Φ₁ contrast c* against c on squared error, four states, beside the real-loss A2 − A1) is in no fact and no closed or held line. DF80 L38 open item (2) records that no scale or spread reading was made; DF64 is cross-entropy; DF74 reads line scales on MSE at other states and for another question. closed/INDEX.md has no D4 line; OH4 and OH5 ask other questions.
- Not flawed by design: the identity is the corollary of Proposition 5.10, and computing it on saved arm records is what R-H0a asks; the real-loss signs are saved (DF80), so no run is needed and none is made.
- Sibling, unaudited: theory/inbox/D4MSE.u1.md (difference 2 of the same fact, drafted at the same HEAD, committed 2 min after this contract) reads s_b/c, c_u/c and V for the pooled gain from the same results.json, and c > 2 s_b at k = 150, 300. It has no Φ₁ or real-loss contrast of c* against c. So the question differs; the shared numbers are one reading (C1).

### Row
- Recomputed on CPU from `$SCRATCH/hn_logs/bso_D4/onestep_mse_r1/results.json` (md5 c0e3bd460338d0a559290c92407219ec): r, V, s_b/c, c/s_b, c*/s_b, both contrast columns, the midpoints 1.99 and 2.39 and the thresholds 0.033 and 0.353 agree with L27–L36 at all four states; A1 and A2 give the same V.
- R-H0p PASS: one step, a labelled truncation, no reading of R, the best step or training; no design option treats a theory object as a choice.
- R-H1 PASS (s_b = L/Q from the arm records; at k = 150 c* is cap-set and the contract uses c_u). R-H3 PASS. R-H4 N/A (no baseline run or compared). R-H5 PASS (Lookups present; differs from D4.u1 by the loss). R-H11 PASS (1 seed, preliminary, labelled). R-H14 PASS (new task, no directory move). R-H9 N/A (nothing moves to closed/).

### Findings (wording; none blocks)
- C1, L64 "Tried before": it lists D4.u1 only. D4MSE.u1 carries the same V and s_b/c for A1. The knowledge fact of these two tasks should hold those numbers once and cite both.
- C2, L40 with L43 "No follow-up is opened": the two gaps (why V stays 0.69–0.90; why r crosses 1) are recorded with no revive condition. The decision reads s_b at the state and needs neither value, so no task is owed now; the fact should keep both as open, revived by a design that needs V or r predicted without reading it.
- C3, L35 "At k = 150 the cap breaks that bound": s_b ≤ c* still holds there (s_b/c = 0.383, c*/c = 0.521), and c_u/c = 0.648 is below the midpoint 0.760 c, so c* is better on Φ₁ for every V ≥ 0 at k = 150 too. Only the form s_b = c*/(1 + V) fails. The answer is unchanged.

DECISION: the scale at which a gain arm is stepped in the next squared-error comparison, and the scale a squared-error step-scale estimator has to target (s_b or c*)
QUOTE: bs_optimizer/theory/inbox/D4MSE.m1.u2.md | R-H0c closed: not_tried (no D4 entry on this reading in closed/INDEX.md).
VERDICT: PASS (no must finding; C1–C3 wording)
R-H0c: not_tried
ROW: PASS
