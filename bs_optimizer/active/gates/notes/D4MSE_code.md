## D4MSE: what the code review of held/D4MSE/code_r01 must check (job 20261214-023106_D4MSE_followup_15e7, HEAD 7336727, item BENCH.f1-trQ-print)

This section records the active role's ruling for the review and what was checked against the staged file. It is not a review and carries no SIGN line. Read only; nothing installed or run.
QUOTE: bs_optimizer/active/inbox/2026-12-01_1430_active-admin-am4_D4-5W-gain-on-SOAP-rev2.7.md | per state M's smallest eigenvalue, tr Q_C and tr Q_Σ; the unweighted share

- MUST (R-H1, active role's ruling): `d4_onestep.py` prints, at every state (M with P^_c positive definite or not), M's smallest eigenvalue, tr Q_C and tr Q_Sigma. Basis: D4 contract (the file in the QUOTE line) L22, which D4MSE applies. D4MSE's contract is not edited. Staged code that lacks the print fails review.
- Staged file checked: `$SCRATCH/hn_logs/held/D4MSE/code_r01/d4_onestep.py`, md5 f2ce476f9588438a04fe47c418baf0b3.
  - Smallest eigenvalue: already printed at every state (the `log` call at L1305-L1308, value `mev` from L1304). This narrows the ruling's wording, which says all three are printed only in the INVESTIGATE line.
  - tr Q_C and tr Q_Sigma: printed only in the non-PD INVESTIGATE line (L1437-L1438). The MUST is unmet on these two.
  - Both matrices are in scope where the eigenvalue is printed (`QC` set at L1204, `QS_full` at L1207), so adding `float(torch.trace(QC))` and `float(torch.trace(QS_full))` to the L1308 line meets it, with no method or number change.
- Same code round, not a MUST by itself: save the two traces and the full M, directly after `M_full` (L1214). Because the MUST above is unmet in code_r01, a new round is needed, so the save belongs in it.
- A later round is checked against the same two bullets on its own md5; line numbers above are code_r01's.

FOLLOW-UP: BENCH.f1-trQ-print -> answered: bs_optimizer/active/gates/notes/D4MSE_code.md
