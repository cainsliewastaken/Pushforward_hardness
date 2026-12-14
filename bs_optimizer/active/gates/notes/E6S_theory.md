# Gate note: E6S rev 1 (r and s' in the step's own metric at saved states), theory fork, not the author, job 20261214-014539_E6S_audit_41df, 2026-12-14
- **Audited:** `bs_optimizer/active/inbox/2026-12-14_E6S.md`, md5 21bc4a493a23891e2fa4fa5b3bc25ada (82 lines). First round. HEAD 073c4c1.

DECISION: which r the data-per-step choice reads (diagonal form or with G), and whether C/(1+r/K) may be cited at the oracle scale without the s' factor.
QUOTE: bs_optimizer/active/inbox/2026-12-14_E6S.md | **Next decision it changes:** which r DERIV's data-per-step (and refresh) choice reads

RULINGS (BEST_STEP, verbatim):
- L191 "Anything about more than one step or about the final loss.": obeyed (one-step, order-1 readout).
- L9 "The only cap is the edge of $R$.": not touched (no step is taken).
- L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels.": obeyed in the protocol; "under isotropy" appears only as the basis of the proposer's guess.
OWNER QUESTION: none.

## Verdict: BLOCK (two must findings)

### M1. The integrity check reads the wrong sequences (R-H1)
QUOTE: bs_optimizer/active/inbox/2026-12-14_E6S.md | **Integrity check per state:** P(grad on the saved xe, ye) − m⁻ reproduces the saved ν
- The saved `xe, ye` are not the training batch. `bench/bestgain_save.py` saves the last `ys.draw` before `OH1.direction` (`HK["last"]`), and its docstring says "the step's xsep sequences". `bench/oh1.py` L956 draws them from `gsep`.
- ν = P(g) − m⁻ with g the gradient of the training batch, `pool[0][(k-1)*B:k*B]` of `bso.make_pool(600)` (`oh1.py` L915). No draw is made for it, and no state key holds it.
- So the check as written fails at all seven states and the run stops with `NU CHECK FAIL`.
- Fix: redraw `make_pool(600)` (seed of the state) under the save run's TF32 flags (the CE pool depends on them, `bso.py` L70) and take rows (k−1)·32 to k·32. Compute g as `oh1.py` does (two-halves mean where `need_h`). The CPU smoke cannot reproduce this (a CPU CE pool is a different stream), so it skips the check, labelled, as `bestgain_save.py` does for its replay.

### M2. The s' reading rule tests the wrong quantity (R-H0p, R-H2)
QUOTE: bs_optimizer/active/inbox/2026-12-14_E6S.md | **s' term:** s'/r0_M below 0.1 by 2 SE at every resolved state of a loss: C/(1+r/K) is cited for the oracle scale on that loss.
- The oracle-scale form is C(1+s'/K)/(1+r/K). The factor that C/(1+r/K) leaves out is (1+s'/K). It is near 1 iff s' ≪ K, whatever r is.
- s'/r0_M < 0.1 does not give that: at r = 100, s' = 10 passes the rule and the left-out factor is 11 at K = 1.
- The source of the error is theory/THEORY.md L489 ("$C/(1+r/K)$ is its case $s'\ll r$"), a theory-side error, not the proposer's.
- At P̃ = G⁺, s' ≤ r (Cauchy–Schwarz with y = G^{+1/2}x), so a small s'/r only says the noise along the signal is a small share of the total noise.
- Fix: read s' itself, per one 32-sequence batch (K = 1 batch units): s' below 0.1 by 2 SE at every resolved state → the factor is within 10 % for every K ≥ 1. Above 0.1 by 2 SE at any state → DERIV keeps (1+s'/K). Print s'/r0_M as a record. Restate the Why question, Precision ("s'/r only whether it is below 0.1") and the predictions to match.

### Non-blocking
- Rule 1 reads "agree" from point estimates while "disagree" needs 2 SE. Require the ratio ± 2 SE inside [1/2, 2] for "agree".
- b* = √(rm_M·c₀) sets A = 0. Here the prior mean is m⁻, so A_M = m⁻ᵀMm⁻ is computable at no cost, and Theorem 5.7(3)/(4) with A = A_M can give b* far below √(rc₀). Print A_M/Sm_M and b* from 5.7(3) beside the A = 0 record.
- Fix the printed keys in the RUN-line note so the PREDICT lines below score: `RW_P k100`, `RW_P k300`, `sprime_max`, `sprime_over_r0_max`.

## Rubric
- R-H00: PASS. The decision is named, precision factor 2, effort small.
- R-H0 / R-H0a: PASS. Proposition 5.10 defines r and s'; the theory gives no values.
- R-H0p: FAIL (M2).
- R-H1: FAIL (M1). The estimators themselves match Proposition 5.10: N_W is unbiased for tr(WΣ) of a 32-sequence mean; independent pool halves give unbiased xᵀWx, x̃ᵀWx̃ and xᵀP̃ΣP̃x for a W independent of the halves; M's G set is disjoint from them.
- R-H1b: N/A until code (the code audit traces P̃, G and m⁻).
- R-H2: FAIL (M2). R-H2a: PASS (jvp on 256 sequences; the simpler diagonal form is what is under test). R-H3: PASS (order 1 labelled). R-H6: PASS. R-H7: PASS. R-H8: PASS with the predictions below. R-H11: PASS (1 seed, preliminary). R-H14: PASS (first contract).

## Theory prediction (before the run)
- The theory does not give these values. The ranges rest on facts and one reading: DF23 (MSE R_W with W = G̃⁺, other estimator and states), DF42 (N̂_eff), and s' ≈ r0/N_eff, which assumes noise spread evenly over the effective directions (a reading, not a theorem).
- At P̃ = G⁺, s' ≤ r0 exactly. With the diagonal P̃ used here it need not hold; I expect s'/r0_M < 0.3 at every state.
- R_W against rm/(1+rm) agrees within 2 SE at every resolved state (identity in expectation).
- With the corrected rule, s' < 0.1 at every CE state: about one chance in two; at every MSE state: less than one in two (early states, short N_eff).

PREDICT: e6s_mse | RW_P k100 | 0.25 0.70 | E6S_theory.md (DF23, facts-based)
PREDICT: e6s_mse | RW_P k300 | 0.55 0.92 | E6S_theory.md (DF23, facts-based)
PREDICT: e6s_mse | sprime_max | 0.005 1.5 | E6S_theory.md (s' = r0/N_eff reading)
PREDICT: e6s_ce | sprime_max | 0.003 0.6 | E6S_theory.md (s' = r0/N_eff reading)
PREDICT: e6s_mse | sprime_over_r0_max | 0.005 0.3 | E6S_theory.md (s' = r0/N_eff reading)
PREDICT: e6s_ce | sprime_over_r0_max | 0.003 0.3 | E6S_theory.md (s' = r0/N_eff reading)

OWED: correct THEORY.md Proposition 5.10 (K readings): C/(1+r/K) at the oracle scale needs s' ≪ K, not s' ≪ r | theory | none
