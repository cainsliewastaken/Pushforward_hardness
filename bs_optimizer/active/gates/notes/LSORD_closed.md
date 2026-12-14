# LSORD — closed audit, rev 1 (closed dispatcher fork, job 20261214-003545_LSORD_audit_623e, 2026-12-14)

HEAD: f0220de
CONTRACT: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md md5 9983828d5ef33f01e2fbda98682e9263 (verified)
VERDICT: BLOCK (M1 CE contrast is not an order contrast; M2 decision rule reads line-search rounding at cap-set states)
Read: the contract whole; closed/INDEX.md and closed/SUMMARY.md; request R23; facts DF24, DF49, DF50, DF54; knowledge/INDEX.md and ASSETS.md by grep; `bench/oh1.py` line_min and, at 8b899a1, the jvp and line branches; `bso_MSEgap_B/mse_s5_gapB_onestep/onestep.json` (CPU read); the v2 run jsons (keys only); theory note LSORD_theory.md. No run, no GPU, no commit.

## RULINGS
BEST_STEP L21, "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: every order is labelled a truncation and a design choice of the scale rule (contract L8).
BEST_STEP §8 L191, "Anything about more than one step or about the final loss." Obeyed: one step only, no end-loss reading (contract L8, L14).

QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | - R-H0c closed: not tried. OH1 is closed (owner, 2026-12-13; closed/INDEX L16)
QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | Two code differences other than order, both counted
QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | "keep": Z ≤ −2 SE, or all batches give identical scales (cap-set) with δ > 0.

## First item: R-H0c, already tried?
Not tried. No closed or held item compares scale orders at one state, direction and cap.
OH1 (closed by the owner, scope "this task only, no research avenue") had order-k arms only as end-loss arms (DF54, confounded; DF49 and DF50 on published SOAP). The v2 line arm computes no jvp scale per step (`oh1.py` at 8b899a1 takes one branch or the other), so no saved log holds the per-step pair.
P1 rev 6.2 never ran; P1 rev 12.2 compared R estimates (F21), not orders.
OH4 (on hold) is a diagonal model of SOAP's step, a different question; its revive condition is not triggered.
DF24 is the nearest measurement. The contract states what it holds correctly: u_c cap-set at k = 60 and 100 with equal (i) and (ii); at k = 300, 500 the stored dh_ii against dh_i are −0.0113 / −0.0108 and −0.0023 / −0.0012; one scale batch per state, pool optimum, no finite k ≥ 2, MSE only. The difference stated can change the answer.

## Row
R-H9 PASS: nothing is closed by this contract. R23 (b) and the unsettled part of R23 (a) stay recorded in knowledge/SUMMARY.md (REQUESTED) and in the contract (L58, L59).
R-H14 PASS: no STATUS.json entry for LSORD or R23; a new item, no move back.
R-H5 PASS: not a repeat; Lookups and Needed? present; DF24 cited with the difference; MSEgap_B and BESTGAIN state files exist and are reused.
R-H1 FAIL (M1): the MSE objects are what the text says; the CE pair is not.
R-H3 PASS: k is a parameter (2, 4, 8).
R-H4 N/A: no published-optimizer baseline in this contract.
R-H11 PASS: seed 5 only, labelled preliminary (L37).

## Findings
M1 (must). On cross-entropy, jvp against line at order k changes two things at once. The jvp arm minimises the Gauss–Newton quadratic (den = Σp·z1² − (Σp·z1)² in the CE branch), while `line_min` minimises the exact softmax cross-entropy of the output series. The contract's list of differences other than order (L29) omits this. So a CE verdict cannot answer the order question of R23 (a) or the decision at L11. Fix: add the arm "line at k = 1" on CE (loss evaluations only) and decide the order against it; report jvp against line k = 1 separately. MSE is unaffected (check E2).

M2 (must). `line_min` does not return `top` when the loss falls to the cap: it returns the golden-section midpoint of [lo, top], about 6e-7 of top below it. The jvp arm is clipped to exactly `top`. At a cap-set state D is then a small negative number whose ratio to its SE is that of the directional derivative (stored at MSE k = 60: dh −2.139, SE 0.026), so D ≤ −2 SE can hold from rounding and veto "raise" (L57) under δ = 0. With exact equality, "raise" (L56: 0 ≥ 2·0) and "keep" (0 ≤ −2·0) both hold at δ = 0. u_c is cap-set at MSE k = 60 and 100 (DF24), so the case occurs. Fix: set η_k = top when the argmin is the end point; treat equal scales as "same step" (D = 0 exactly) with its own reading at δ = 0.

Both findings match theory's M1 and M2 (LSORD_theory.md); checked here against the code, not taken from that note.
