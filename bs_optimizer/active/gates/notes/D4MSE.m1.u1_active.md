# D4MSE.m1.u1: active audit

## First audit (dispatcher fork of the active expert, job 20261214-060100_D4MSE.m1.u1_audit_4108)
Submission: bs_optimizer/theory/inbox/D4MSE.m1.u1.md, contract_md5 f5c52cb0dd19dbc8b36eb3513b91bb9d (md5sum checked), HEAD 023ae250. No signature line: the verdict goes in the job's record.
QUOTE: bs_optimizer/theory/inbox/D4MSE.m1.u1.md | Next decision: what a loss-weighted gain in the next derived memory-gain design has to read per state, and whether it needs a form per loss.

VERDICT: BLOCK (two must findings).

Checked: the input md5s match; a CPU recompute (python -I, from the saved results.json and gain_k*.pt of both folders) reproduces R, F_in, F_acr, F_cross, Lambda, W, h/n, one-block h/weighting, c*/c, h1/n, h2/n, and g_I and g5 equal the runs' values. h2/h1 at CE k=150 comes out 0.68 against 0.69 printed.

R-H00 FAIL as written (M1: the Decision tells a design to read a ratio that is not the one named). R-H0a-c PASS (cited lines checked). R-H0p PASS on the premise. R-H1 / R-H1b FAIL (M1). R-H2, R-H2a PASS. R-H3 PASS (Phi_1 labelled). R-H5 PASS (no D4MSE or closed item splits these). R-H8, R-H10, R-H13 N/A (no run). R-H11 PASS (1 seed, preliminary labelled). R-H12 PASS (run folders and md5s; arithmetic given). R-H14 PASS (new task from a fact difference). R-S1..R-S3 PASS except the scope point under M1.

M1 (must). c* is not the line scale of a preconditioned gradient step. bench/d4_onestep.py (after the h terms): u = -mean_b [A m- + g_I(-b) A (x^_b - m-)], eta = -x.u / u^T G_D u, capped at 0.999 rho^_32: the line scale of A2's batch-mean pooled-gain memory direction. So Lambda = u/(c* M_f) compares the raw innovation's quotient with that memory step's line scale. L27 (I3), L43 (item 2: "preconditioned innovation and preconditioned gradient have line scales within 1.55", "4-10 times the gradient's", "directions of lower Gauss-Newton curvature"), L56, L57 and the Decision's "innovation-to-gradient" reading are unsupported: no gradient direction's line scale was formed. At MSE k=150 c* is moreover cap-set (cstar 0.005856 against eta* 0.007289), so there it is not a line scale at all. Minimal fix: name c* as A2's (memory step's) line scale, say which state is cap-set, and remove the claims about the gradient direction and lower curvature (or form that direction's quotient from arrays that hold it, if any do).

M2 (must). L25 (I2, marked [exact]): "h decides iff |h/n| >= |1 - 1/R|/2" lacks the sign condition. D(g5) - D(g_I) = (1/2) c*^2 M Delta^2 + c* Delta h; the h term changes the sign only if Delta h < 0 and |h| >= (1/2) c* M |Delta|. With h/n < 0 and R < 1 (MSE k = 150, 300, 500) h has the sign of Delta and cannot change the sign at any size. Fix: add "h Delta < 0".

Not must: W is 0.48 at MSE k=500, so Lambda g_I misses g5 by more than the stated factor 2 there; and reading Lambda needs c* (x on D) and M_f (cross-tensor Gauss-Newton), no less than g5 = n/(c* M) itself, so the Decision should say what a design gains by reading Lambda, or drop that.

## Second audit (dispatcher fork of the active expert, job 20261214-062724_D4MSE.m1.u1_audit_3062)
Submission: bs_optimizer/theory/inbox/D4MSE.m1.u1.md, contract_md5 86794e53d17b622f4ad03438e7a12e9d (md5sum checked), HEAD 33b583c8. No signature line: the verdict goes in the job's record.
QUOTE: bs_optimizer/theory/inbox/D4MSE.m1.u1.md | Next decision: whether a loss-weighted gain in the next derived memory-gain design needs a per-loss form or constant. Result: no.

VERDICT: PASS (no must finding).

Earlier musts: M1 (c* named as A2's memory-step line scale, k = 150 squared error marked cap-set, gradient-direction and curvature claims removed) fixed; M2 (h Delta < 0 in I2) fixed; closed audit's run d4m1u1_split is cited, restated columns marked, and the Decision is set beside its outcome A, which matches the log's tail (smallest set {F_len, F_cross, F_batch}, none within {F_tgt, F_len, F_w}).

Checked: CPU recompute (shifter, python -I, from the saved results.json and gain_k*.pt of both folders) gives R, F_in, F_acr, F_cross, Lambda, W, h/n, one-block h/weighting, c*/c, h1/n, h2/n, h2/h1 as printed; I1, I2 re-derived by hand from Theorem 4.13(1); cross-entropy F_cross and Lambda against the split log's F_len and F_cross.

R-H00 PASS. R-H0a-c PASS. R-H0p PASS. R-H1, R-H1b PASS. R-H2, R-H2a PASS. R-H3 PASS (Phi_1 labelled, cap-set state labelled). R-H5 PASS. R-H6 PASS (no run, no code). R-H8, R-H10, R-H13 N/A. R-H11 PASS. R-H12 PASS. R-H14 PASS. R-S1 to R-S3 PASS.

N1 (not must). Item 4's "h2 cancels a larger share" holds at k = 300, 500, 550, not at k = 150 (h2/h1 0.53 squared error, 0.68 cross-entropy): there the smaller h/n comes from h1/n alone. The knowledge fact should say "from k = 300".
N2 (not must). "F_in, which Lambda follows to within W's factor of 2": what agrees within 2 is the cross-entropy over squared-error quotient of Lambda and of F_in (1.19/1.26, 3.7/3.8, 8.6/10.6, 5.5/5.8); Lambda itself is 0.29-0.39 of F_in at every state. The fact should word it as the loss quotient.
