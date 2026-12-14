# D4MSE.m1.u1: closed audit (dispatcher fork of the closed expert, job 20261214-060100_D4MSE.m1.u1_audit_2fab, HEAD 023ae250)
Contract: bs_optimizer/theory/inbox/D4MSE.m1.u1.md, contract_md5 f5c52cb0dd19dbc8b36eb3513b91bb9d (md5sum checked). Verdict in the job's record.

## RULINGS (best_step/BEST_STEP.md, the ones the contract touches)
- §1: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
- §8: "Anything about more than one step or about the final loss."
- Obeyed: Φ₁ is labelled a truncation (order 1, R dropped, kernel at θ) and one step; gains are oracle stand-ins; no claim about R, the best step or training.

## First item, R-H0c: not tried (PASS)
No closed or held item splits the loss-weighted over pooled target ratio or compares it between losses; OH4 and OH5 (closed/INDEX.md, on hold) ask other questions. Not flawed by design: theory gives the objects, not their size at a state.

## Row
- R-H5 FAIL (M1): a completed run that holds the cross-entropy half of the split is not cited.
- R-H1 FAIL (M2): c* is not the line scale of a preconditioned gradient step.
- R-H0p: the comparison of the two losses and the labels are allowed; the reading that rests on M2 takes another object for the gradient's line scale, so FAIL through M2 only.
- R-H3 PASS. R-H4 N/A (no optimizer compared). R-H11 PASS (1 seed, single problem, 4 states, preliminary, labelled). R-H9 N/A (nothing moves to closed/). R-H14 PASS (new item from records/facts/d4mse_onestep_s5.json difference 1; no directory move).

## Findings
- M1 (must), L14, L49, L62 to L64, L71, L80: run d4m1u1_split ($SCRATCH/hn_logs/node/d4m1u1_split.log, 2026-12-14T05:56, before this draft; records/scores/d4m1u1_split.json) already splits the gap on the cross-entropy states. It prints F_len = 11.49, 20.03, 64.52, 128.1, F_cross = 0.245, 0.268, 0.260, 0.261 and h/n at scale c. The contract's cross-entropy Λ column is F_len·F_cross·c/c* of that run (1.41, 4.17, 10.5, 8.50), item 3's cross-entropy F_len·c/c* is the same column rescaled, and Σh/Σn and the one-block ratio R at c* are already in DF63 L30, L28 and DF80 (both losses). The contract says the factors are not split, cites only that run's dump and factor names, and lists no fact or run for the split. Fix: cite the run and its log; say the cross-entropy columns restate it; state what is new (the squared-error side, F_in and F_acr, h1 against h2); and state how the Decision stands beside that run's outcome A (F_cross or F_h in every smallest set; F_batch in every one).
- M2 (must), L27, L43, L56, L57, L8: bench/d4_onestep.py forms c* = -x·u / u^T G_D u with u the batch-mean of the pooled-gain memory direction (-mean_b G~+(m- + g_I(-b) nu_b)), capped at 0.999 rho^_32. It is the memory step's line scale, not the gradient's, so "Λ is the line scale of the preconditioned innovation step over that of the preconditioned gradient step", "lower Gauss-Newton curvature" than the gradient and "4-10 times the gradient's" do not follow from the saved arrays. At squared error k = 150 the cap binds (c*/c 0.521 against eta*/c 0.648), so Λ and W there are cap-set and unlabelled. Fix: name c* as the memory step's line scale, label the k = 150 row "cap-set (at 0.999·rho^_32)", and drop the gradient-direction claims from the text and the Decision, or form that quotient from arrays that hold it. Same finding as the active role's first must; confirmed here from the code and results.json.
- Checked: Λ, F_cross, R and h/n recomputed on CPU from dump_m1u1 (cross-entropy) and onestep_mse_r1 (squared error) agree with the table to rounding, except F_cross, where the raw Gram here gives 0.222, 0.207, 0.194, 0.222 on squared error against the contract's noise-corrected 0.219, 0.205, 0.193, 0.224 (1 seed, preliminary). No change to any reading.
- W1 (wording), L43: F_cross is 0.19 to 0.27 on both losses. It cancels between losses but is a factor of 4 to 5 inside each ratio, outside the factor-of-2 precision; "across tensors nothing differs" should say it is a difference between losses that is absent, not that cross-tensor blocks can be dropped.

DECISION: what the next derived loss-weighted memory-gain design reads at a state, and whether it takes a form per loss
QUOTE: bs_optimizer/theory/inbox/D4MSE.m1.u1.md | The factors are not split there.
VERDICT: BLOCK (M1, M2; W1 wording)
R-H0c: not_tried
ROW: FAIL (R-H5, R-H1)
