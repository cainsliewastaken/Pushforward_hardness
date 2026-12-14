# D4MSE.m1.u2: active audit

## First audit (dispatcher fork of the active expert, job 20261214-055035_D4MSE.m1.u2_audit_c84b)
Submission: bs_optimizer/theory/inbox/D4MSE.m1.u2.md, contract_md5 46e2153b63715e2a172d012ace9a6d10 (md5sum checked), HEAD f47409a4 to c46e8854. No signature line: the verdict goes in the job's record.
QUOTE: bs_optimizer/theory/inbox/D4MSE.m1.u2.md | The sign of the Φ₁ contrast equals the sign of the real-loss contrast at 4 of 4 states.

VERDICT: PASS (no must finding).

Checked: recomputed on the login node from results.json (python -I; md5 c0e3bd460338d0a559290c92407219ec): r, V, s_b/c, c/s_b, c*/s_b, c_u = eta_star at all four states, A1 and A2 sharing Q and L, the midpoints, the thresholds 0.033 and 0.353, the Phi_1 contrast (equal to the identity) and A2 - A1 all agree with the table. The question is difference 3 of records/facts/d4mse_onestep_s5.json (cover partial: D4MSE.m1 does not contract c* against c, nor k = 150). The cited THEORY L518 is the corollary at the drafting HEAD 5c8514b6 (now L530).

R-H00: PASS. The difference is explained at order 1, so no new task is owed for its sign; see W1 on how the Decision is worded.
R-H0a: PASS (theory gives the identity, no value on MSE). R-H0b: PASS (DF80 L38 open (2); DF64 is CE). R-H0c: PASS (no closed entry).
R-H5: PASS. The V and s_b/c numbers are shared with D4MSE.u1 (W2); the c* against c contrast is only here.
R-H6: PASS (no constant). R-H8, R-H10, R-H13: N/A (no run, no code change). R-H14: PASS (opened from a fact difference). R-S1, R-S3: PASS.

Findings (wording; none blocks).
W1. The Decision asks whether a scale estimator targets s_b or c*. THEORY's corollary bullets already fix this (the target of a noisy step's scale is s*, which is s_b; a gain comparison states each arm's scale). The run of arithmetic does not decide it. What it settles is that difference 3 is read at order 1: c against c* relative to s_b. The fact should say that.
W2. "Tried before" omits theory/inbox/D4MSE.u1.md, which holds V and s_b/c of arm A1 from the same file. Record those numbers once.
W3. "At k = 150 the cap breaks that bound": s_b <= c* still holds there (0.383 c against 0.521 c). Only the form s_b = c*/(1 + V) fails; c_u/c = 0.648 is below the midpoint 0.760 c, so the sign statement stands for every V >= 0.
W4. "c/s_b > 2 ... (corollary item 4)": this is item 3 with the second scale 0; item 4 is stated for c_u.
W5. At k = 300 the r_lin counts are 56 (A1) and 63 (A2) of 64, so steps there are also "left R or unclassified" outside the estimate; the text says so only for k = 150. The midpoint ratio 2.39 is 2.38.
