# Tb.u2.m1: active audit (dispatcher fork of the active expert, job 20261214-063854_Tb.u2.m1_audit_aed6, HEAD 197422d4)
Contract: bs_optimizer/theory/inbox/Tb.u2.m1.md, contract_md5 f175ac498402c8cbb4a6bf40f291e6e0 (md5sum checked). The verdict goes in the job's record. This note is the active row only, not the consolidated verdict of the four roles.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)
- Obeyed: order-1 statements are labelled a stand-in; nothing about the best step, R or training.

CONTRACT: bs_optimizer/theory/inbox/Tb.u2.m1.md
DECISION: whether Tb.u2's C3 outcome (i), more CG iterations for the CE ray fractions, is carried into a revision of Tb; answer "not carried"

## Checked
- Item 1: with b - G u_K orthogonal to the K-th Krylov space and b.u_k = u_k.G u_k, |u_K - u_k|^2_G = 2(Delta_K - Delta_k) and cos^2_G = Delta_k/Delta_K. Holds in exact arithmetic.
- Item 3: Phi_1(eta u_k) = -Delta_k eta (2 - eta). Holds.
- Item 4: results.json md5 03f44fd9 and afd2ca76; all four CE rays r_cap_set true, s_line_r 0.077, 0.167, 0.110, 0.235; iterate norms grow 3.0 to 4.1 times from k = 64 to 250; log md5 3dbc3164, theta_min falls 4.0 (mu) and 3.5 (a) times from 500 to 1000; B = 116.038.
- Premise: rev 2.2 L12 and DF70: share_a at state 150 [0.4533, 0.6043] contains 0.5, so CE stays (c) whatever the fraction is. Item 5's quoted sentence is rev 2.2 L32. THEORY.md L224 and L798 say what is cited.

## Row
- R-H00 PASS: decision (yes or no), precision (no new number), effort small, result stated.
- R-H0a-c PASS (partly, partly, not_tried). R-H0p PASS (the premise is examined and no longer holds for Tb).
- R-H5 PASS. R-H6 PASS (no threshold introduced). R-H8 PASS (no run). R-H10, R-H13 N/A. R-H14 PASS (one new identity; a bias direction corrected). R-S3 PASS (revive condition stated).
ROW: PASS

## Not blocking
- N1: the section 2.8b item enters THEORY.md with its one-line proof, as that file asks of every statement; item 1's identity is for exact arithmetic, and the saved solves do not reorthogonalise.
- N2: by this note's premise no Tb decision reads the CE fraction, which is what Tb.u2's decision was about. Whether Tb.u2's remaining runs (N = 1024, MSE at N = 64 for C1) still serve a decision, or only the why question of DF86, is for Tb.u2's record; this contract does not change them.

QUOTE: bs_optimizer/theory/inbox/Tb.u2.m1.md | Result: **not carried.** The 20 % rule on Δ_k does not establish that the fraction is readable

DECISION: Tb.u2's C3 outcome (i) is not carried into Tb; audit row PASS
