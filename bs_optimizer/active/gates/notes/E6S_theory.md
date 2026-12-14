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

---

# Gate note: E6S rev 2, theory fork, not the author, job 20261214-015159_E6S_audit_b59b, 2026-12-14
- **Audited:** `bs_optimizer/active/inbox/2026-12-14_E6S.md`, md5 ed29e98c258df0f1132a7683829880f4. Second theory round; the whole contract re-read (R-H0p first), not only M1 and M2.

DECISION: which r the data-per-step choice reads (the diagonal form or the form with G), and whether C/(1+r/K) may be cited at the oracle scale without the s' factor.
QUOTE: bs_optimizer/active/inbox/2026-12-14_E6S.md | **Next decision it changes:** which r DERIV's data-per-step (and refresh) choice reads

NEEDED? (R-H0), theory side: partly. Proposition 5.10 defines r and s', Theorem 5.7 takes r_k; neither gives a value. One exact case: at P̃ = G⁺, M = G⁺GG⁺ = G⁺, so rm_M = rm_P̃ identically. The run measures the departure that the diagonal P̃ makes, which the theory does not decide.
QUOTE: bs_optimizer/active/inbox/2026-12-14_E6S.md | **R-H0a theory:** partly.

RULINGS (BEST_STEP): L191 (nothing beyond one step) obeyed; L9 (the only cap is the edge of R) not touched; L23 (no distributional form) obeyed in the protocol.
OWNER QUESTION: none.

## Verdict: PASS (no must finding)

### Round-1 musts
- M1 (integrity check): fixed. The pool is redrawn under TF32 on, step k's rows are used, g is the two-half mean, and the smoke skips the check with a label. Checked against `bench/oh1.py` L915-L932 (pool rows; `need_h` holds for both arms: prec gn with transport gnd) and L505-L508 (ν = P(g) − prior).
  QUOTE: bs_optimizer/active/inbox/2026-12-14_E6S.md | take rows (k−1)·32 to k·32 of x and y (the training batch behind ν, `oh1.py` L915)
- M2 (s' rule): fixed. s' is read per one batch; the why question, precision and predictions match.
  QUOTE: bs_optimizer/active/inbox/2026-12-14_E6S.md | s' below 0.1 by 2 SE at every resolved state of a loss

### Premise and estimators on the whole contract (R-H0p, R-H1)
- rm_W is Theorem 5.7's ratio: Lemma 5.6 splits the error into the prior mean (energy A) and the unknown part (variance S_k); with the memory's prior m⁻ as the mean, the noise-to-prior ratio is noise over (x − m⁻)'s energy. One state gives one realisation of it (labelled).
  QUOTE: bs_optimizer/active/inbox/2026-12-14_E6S.md | the noise-to-prior ratio that Theorem 5.7 uses when the prior mean is m⁻; one-state reading of σ²
- N_W is unbiased for tr(WΣ) of a 32-sequence mean (fresh i.i.d. draws, no finite-pool factor). g_A, g_B independent give unbiased xᵀWx, (x−m⁻)ᵀW(x−m⁻) and xᵀP̃ΣP̃x for W independent of them. The G set is independent of every vector it is applied to, so each M-form is unbiased for the population G form. r, s' and s'/r0 do not change with a common scale of P̃.
- s' divides by (g_AᵀP̃g_B)², whose expectation exceeds (xᵀP̃x)² by its variance: s' is biased low, by about s'/8 relative at 16 batches per half. At the threshold 0.1 this is about 1 %. No change.
- State inputs: P̃, λ, m⁻ and G are formed without the fresh batches (predictable). λ includes step k's training-batch reading, which is not a fresh batch.

### R-H1b
N/A until code. The code audit traces P̃ (`bestgain_grid.py` L162-L171), G (`design`, the jvp form) and m⁻ (`TT[nm]["m_minus"]`, basis Q).

### Non-blocking (no round)
- Rule 1 and rule 2 still read "agree" from point estimates while "disagree" needs 2 SE. The table carries the SEs. Theory's fact line will say so wherever an "agree" has ratio ± 2 SE outside [1/2, 2]; the active admin may state the stricter rule in the RUN-line note before the run.
  QUOTE: bs_optimizer/active/inbox/2026-12-14_E6S.md | Agree: DERIV may read r from the diagonal form on that loss.
- The b* record still sets A = 0. A_M = m⁻ᵀMm⁻ costs one direction; Theorem 5.7(3)/(4) with A = A_M gives a smaller b* than √(r c₀). Print A_M/Sm_M beside it. b* is a record only; no rule reads it.
  QUOTE: bs_optimizer/active/inbox/2026-12-14_E6S.md | **Records:** b* = √(rm_M · c₀) in 32-sequence batches
- The oracle-scale form C(1+s'/K)/(1+r/K) keeps its own label [truncation: ratio of expectations] in any citation, whatever s' reads.
  QUOTE: bs_optimizer/active/inbox/2026-12-14_E6S.md | C/(1+r/K) is cited for the oracle scale on that loss
- For the scorer: print the keys below exactly, with the value as the LAST number on its line (`node/FORMAT.md`: the script takes the last number after the key, so an SE goes before the key or on another line).

### Rubric
- R-H00: PASS (decision named, factor 2, effort small). R-H0 / R-H0a: PASS (above). R-H0p: PASS. R-H1: PASS (estimators above; integrity check fixed). R-H1b: N/A until code.
- R-H2: PASS (split halves, two-sided SE, unresolved outcome allowed). R-H2a: PASS (the simpler diagonal form is the thing tested; 270 jvp directions, minutes). R-H3: PASS (order 1, G set finite, one-state σ² labelled). R-H6: PASS. R-H7: PASS. R-H8: PASS with the predictions here and in round 1. R-H11: PASS. R-H14: PASS.

## Theory prediction (rev 2; the round-1 PREDICT lines above stand, the quantities are unchanged)
- rm_W against R_W is an identity in expectation, rm = R/(1−R). The two lines below are round 1's R_W ranges carried through it (they rest on DF23: another estimator, plug-in, λ̂ for G).
- rm_P̃/rm_M: exactly 1 at P̃ = G⁺. For the diagonal P̃ the theory gives no number, and no fact measures P̃GP̃ against P̃; no numeric prediction.
- CE values of rm: no fact in this estimator; no numeric prediction.

PREDICT: e6s_mse | rm_P k100 | 0.33 2.33 | E6S_theory.md (R/(1-R) of the RW_P k100 range; DF23, facts-based)
PREDICT: e6s_mse | rm_P k300 | 1.2 11.5 | E6S_theory.md (R/(1-R) of the RW_P k300 range; DF23, facts-based)

The OWED line above stands: `theory/THEORY.md` Proposition 5.10 still reads s'≪r.

---

## Run e6s_ce, 2026-12-14T02:29:48 (theory scorer, job 20261214-023109_E6S_score_judgement_9480): not scorable
The audit gate refused the run before it started (`$SCRATCH/hn_logs/node/done.txt` L221, exit=77; `$SCRATCH/hn_logs/runq.log` L1193: `E6S_active.md` is not committed at HEAD). No value was measured, so the e6s_ce PREDICT lines above stay unscored for the next real run of the label. No SCORED line is written on purpose: `bench/gate_check.py` L1003-L1005 refuses a theory note that scores a label which `runq.log` knows and which never ran, and that would block the rerun.

## Run e6s_ce, 2026-12-14T06:38:03 (theory scorer, job 20261214-064109_E6S_score_judgement_b2a1)
exit=0 (`done.txt` L279); log `$SCRATCH/hn_logs/node/e6s_ce.log`, md5 1e94cdff; table `$SCRATCH/hn_logs/bso_E6S/ce/e6s_ce.json`, md5 5fdb8046. NU CHECK OK and no sequence overlap at all 5 states; every signal resolved. 1 seed, one synthetic problem, preliminary. This replaces "not scorable" above, which was the refused 02:29 start.

SCORED: e6s_ce | sprime_max in [0.003, 0.6] (theory) | 0.00967755; L210 | held | s' is far below 0.1 at all 5 states; rule 3 cites C/(1+r/K) at the oracle scale [truncation: ratio of expectations]
SCORED: e6s_ce | sprime_over_r0_max in [0.003, 0.3] (theory; also "below 0.3 at every state") | 0.00309792; L211 | held | at the lower edge of the range
SCORED: e6s_ce | s', maximum over states, 0.005-0.5 (contract L61, proposer's guess) | 0.00967755; L210 | held |
SCORED: e6s_ce | R_W against rm/(1+rm) within 2 SE at every resolved state (rev 1 fork) | a1k60: 0.0421 (SE 0.017) M, 0.0174 (SE 0.0062) P; a2k60 P: 0.0227 (SE 0.0098); L25-L28, L137 | missed | 2.3-2.8 SE at a1k60 (M, P, I, half G) and a2k60 (P); the other states agree. SE from 8 batches, and the states share the fresh batches and pool halves, so the misses are not independent. No rule or decision reads this check; at a1k60 r from R_W and from rm differ by a factor 1.21, inside the contract's factor 2. No new task.

Probabilistic guesses, not scored: s' < 0.1 at every CE state (happened); rule 1 reads "agree" on CE (did not: r is read with G, rm_P/rm_M 1.81 to 3.02, L29, L66).

## Run e6s_mse, 2026-12-14T07:15:08 (theory scorer, job 20261214-071645_E6S_score_judgement_9d74)
exit=0 (`done.txt` L288); log `$SCRATCH/hn_logs/node/e6s_mse.log`, md5 6c26e85c; table `$SCRATCH/hn_logs/bso_E6S/mse/e6s_mse.json`, md5 1620e52c. NU CHECK OK and no sequence overlap at both states (k = 100, 300); every signal resolved. 1 seed, one synthetic problem, preliminary.

SCORED: e6s_mse | RW_P k100 in [0.25, 0.70] (theory) | 0.488161; L52 | held |
SCORED: e6s_mse | RW_P k300 in [0.55, 0.92] (theory) | 0.765246; L89 | held |
SCORED: e6s_mse | rm_P k100 in [0.33, 2.33] (theory) | 0.932378; L53 | held |
SCORED: e6s_mse | rm_P k300 in [1.2, 11.5] (theory) | 3.225; L90 | held |
SCORED: e6s_mse | sprime_max in [0.005, 1.5] (theory) | 0.0126818; L96 | held | rule 3 cites C/(1+r/K) at the oracle scale [truncation: ratio of expectations]
SCORED: e6s_mse | sprime_over_r0_max in [0.005, 0.3] (theory; also "below 0.3 at every state") | 0.0245021; L97 | held |
SCORED: e6s_mse | R_W with W=P-tilde at k=300, 0.55-0.90 (contract L58, proposer's guess) | 0.765246; L89 | held |
SCORED: e6s_mse | R_W with W=P-tilde at k=100, 0.25-0.65 (contract L59, proposer's guess) | 0.488161; L52 | held |
SCORED: e6s_mse | s', maximum over states, 0.005-0.6 (contract L60, proposer's guess) | 0.0126818; L96 | held |
SCORED: e6s_mse | R_W against rm/(1+rm) within 2 SE at every resolved state (rev 1 fork) | largest |difference|/SE 0.56 (0.0112 (SE 0.02), half G); L22-L25, L59-L62 | held |

Probabilistic guesses, not scored: R_M above R_I at every state (happened on MSE); s' < 0.1 at every MSE state (happened); r0_M differs from r0_P by more than 2 SE (happened). Rules on MSE (L93-L95): r is read with G (rm_P/rm_M 3.517 at k100, 1.127 at k300); unweighted noise shares may stand in (0.9596, 0.8842); C/(1+r/K) cited. Rules 1 and 2 read as on CE, so E6S.u1's revive trigger T2 is not met.
