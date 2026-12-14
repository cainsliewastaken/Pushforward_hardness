# E6S.u1.u1: active role audit (job 20261214-105359_E6S.u1.u1_audit_7321, 2026-12-14)

CONTRACT: bs_optimizer/theory/inbox/E6S.u1.u1.md, md5 9cc15bd8af9fe83eecfab8633674a3be (checked on disk).
Job HEAD b40a27e7; checked at HEAD 3ed6ae0a. Login node, read only; this fork wrote only this note.

QUOTE: bs_optimizer/theory/inbox/E6S.u1.u1.md | No task and no run. The why is **held**: E6S rule 1 already reads r with G on both losses, and E6S.u1 §4 reads r_M directly, so no decision reads the answer.

## Checks
Identity (§1): with b_j = q_j^T Sigma_y q_j = a_j rho_j, h_s = E mu and h_n = E[mu rho]/E rho, so h_s/h_n = 1 - Cov(mu,rho)/E[mu rho] as written (a_j > 0 is stated as a condition). Unweighted: W = I gives H = M as written. W = G^+: H is the projector on range(G) and y, Sigma_y lie in it, so r_W = r_M.
Table (§2): r0 and rm ratios of P and I to M and f recomputed from bso_E6S/mse/e6s_mse.json (md5 1620e52c) and ce/e6s_ce.json (md5 5fdb8046) at all seven states; all match to the printed digits.
Claims: every S resolved; r0_M - r0_P is negative by 9.8 to 35 SE. 1.92 x 1.63 = 3.12. Reading 1 is labelled as point estimates and no SE of f is claimed; x alone already reads 1.9 to 4.2 times M with no prior.
Open (§3): the saved per_tensor rows hold the P metric only; M is one number per state.
Cites: THEORY.md:537, :410, :234 and DF94.md:34, DF89.md:31 say what is claimed. closed/INDEX.md has no E6S entry; OH4 (on hold) is about choosing a step from a diagonal model, which this does not do.

## R rows
R-H00: PASS. The decision (measure the why, or hold it) is named; factor 2 on r is THEORY section 5's; no run, small effort.
R-H0a-c: PASS. Needed? present; partly / partly / not tried are correct.
R-H5: PASS (Lookups present; adds the MSE states, the k 100 to 300 split and the prior factor to E6S.u1). R-H6: PASS (no constant in a design). R-H8: N/A (no run, no prediction).
R-H10, R-H13: N/A. R-H14: PASS (new item). R-S3: PASS (arithmetic on saved output).

## Non-blocking
1. Revive T3: the factor-2 half of its condition is already true numerically on MSE arm 1 (r_P/r_M 3.517 at k 100, 1.127 at k 300, factor 3.12, the document's own §2). T3 stays unmet only because it asks for "more states or seeds" and a schedule that would use them. A later reader should not take the 3.12 as a new firing of T3. It matters only if a design reads r through P, which is T1.

## VERDICT (active): pass
