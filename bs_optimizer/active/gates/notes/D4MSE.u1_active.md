# D4MSE.u1: active role audit (job 20261214-055230_D4MSE.u1_audit_5972, 2026-12-14)

CONTRACT: bs_optimizer/theory/inbox/D4MSE.u1.md, md5 a15de0343dd772c9561d8e52e1419944 (checked on disk).
HEAD: dbbe9abb. No training or GPU run; saved arrays re-read on CPU (short scripts outside the repo, removed after).

QUOTE: bs_optimizer/theory/inbox/D4MSE.u1.md | A design reads its scale per step and takes no SOAP rate.

## R-H00 (first): PASS
- Decision: whether DF80's rise at SOAP's c counts against the pooled gain target in the next memory-gain design on squared error. A real outcome changes it: a rise with s_b/c >= 1/2 would not be a scale matter and would count. Precision and effort (arithmetic on saved arrays) in proportion.

## Checked
- bso_D4/onestep_mse_r1 (results.json md5 c0e3bd46, the four gain_k*.pt md5 as cited): recomputed Phi_1(c) equals the saved phi1_mean; s_b/c, L, Q, L^2/(2Q) match the table and items 1, 3, 5. c_u/c = eta_star/c matches. L(A1) = eta_star * uGu_D, so c_u belongs to the mean of A1's batch steps and V = c_u/s_b - 1 (0.69, 0.69, 0.91, 0.69) is consistent.
- Cross-entropy (bso_D4/onestep_r26/results.json): A0 and A1 own-scale values of item 5 and s_b/c of item 4 reproduce; V and c_u/c match DF64.
- DF80's real-loss decreases and inside-r_lin counts match the fact; DF80 open item (2) is the question answered. Corollary of Proposition 5.10 gives items 1-2 exactly for Phi_1.

## Row
- R-H0a-c: PASS (Needed? present; theory gives the criterion, not s_b at a state).
- R-H0p: PASS (scale convention stated; SOAP is a reference point; no statement about the best step, R or training).
- R-H1: PASS. R-H2: PASS (no R claimed; wording finding 2). R-H2a, R-H3: PASS (order 1, R dropped, stated). R-H5: PASS (DF64 is the CE analogue; this is the MSE side). R-H6: PASS (no constant). R-H8: N/A (no run). R-H10, R-H13: N/A. R-H11: PASS (labelled preliminary). R-H14: PASS.
- R-S3: PASS.

## Findings (none blocking; to carry into the knowledge fact)
1. D4MSE.u1.md L37-38: at k = 150 both c (0.01125) and c_u (eta_star 0.00729) lie past 0.999 rho_hat_32 = 0.00586 along the mean direction (DF80: cap-set), which the draft does not say. Items 1-2 there are properties of Phi_1, not of the loss ([truncation: R dropped], THEORY reading rule); the sign agreement with the real rise at that state is an observation. The decision stands: a design stops at the edge of R.
2. L43: r_lin is a linearised estimate, so the rise at k = 300 is "left R or unclassified" too, whatever the count inside it (56 of 64).
3. L40-41: name the CE source of item 5 (onestep_r26/results.json, md5 2429893c); the fact also needs the run's commit and script md5 (DF80) and "recompute script outside the repo".
4. L13, L56: the corollary's line numbers are those of the drafting HEAD 5c8514b6; at HEAD it starts near L530.

VERDICT: PASS
