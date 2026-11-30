# Gate note: MSEgap rev 1 (why the derived pooled gain ends ~2.7× worse than the fixed gain on MSE): theory_admin:tm (fork), 2026-11-30
- **Audited:** `bs_optimizer/active/inbox/2026-11-30_1417_active-admin_OH1v4-MSE-gain-gap-rev1.md`, md5 64eb1dc31028302c891d652167af6883 (48 lines), commit bb21a57. Proposer: am2.
- **Authorship:** theory_admin:tm (fork), not the author. The diagnosis under test (OH1v4MSE_theory.md, "R-H2b diagnosis" and "THEORY ALREADY DECIDES") was written by an earlier tm fork. This note audits it adversarially and finds it overclaimed (below).
RULES_AT: 1919c28 HEAD: bb21a57 FRAME_DIFF: read
DECISION: (1) whether OH1 v5's MSE leg may build on the derived pooled gain; (2) whether oh1v4mse_a1_s7 / a2_s7 still run; (3) whether oh1v4mse_a3_s5 runs now.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1417_active-admin_OH1v4-MSE-gain-gap-rev1.md | (1) whether OH1 v5 (rev 2.2, signed) may build its MSE leg on the derived pooled gain, or must wait for a heterogeneity-aware gain

RULINGS:
- BEST_STEP L191 "Anything about more than one step or about the final loss." (§8): obeyed in the contract; the end-loss gap is fact-based.
- BEST_STEP L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels.": obeyed by the contract (moments only; no per-direction gain proposed). The homogeneous-null numbers below are [illustration: Gaussian]; κ̂_u is 3.15–3.31 on these runs, so the law is near-Gaussian, but the illustration is not a theory result.
- BEST_STEP L21 "no partial sum is a result": obeyed. ppool is labelled the m = 1, per-tensor truncation, not Theorem 12's χ_k.
- BEST_STEP L9 / L19 (cap = edge of R; 0.999·ρ̂ guard): obeyed. Cap-set steps are labelled, never "inside R".
OWNER QUESTION: none. A heterogeneity-aware gain (Theorem 7) stays an owner question for a later design, as the contract says.

R-H0p: FAIL
QUOTE: bs_optimizer/active/inbox/2026-11-30_1417_active-admin_OH1v4-MSE-gain-gap-rev1.md | The per-tensor common gain (0.31–0.35 late on MSE) over-gains the many directions whose shadow χ̂ is ≈ 0;
- The diagnosis under test reads the shadow estimate as the quantity. The shadow is `chiq = (1 - sig2q / nu2q).clamp(0, 1)` (bench/oh1.py:383–386, md5 e45a02ca…), a clipped single current reading per direction, MEMORY_GAIN Theorem 1's estimator.
- Its median is 0 whenever P(ν_q² ≤ ς̂_q²) ≥ ½. With ς̂² from 31 dof and a near-Gaussian ν, that holds for every true χ up to about 0.55, homogeneous or not ([illustration: Gaussian]; the "median = 0 iff P(ν² ≤ ς̂²) ≥ ½" statement is exact for any law).
- So "shadow χ̂ ≈ 0" does not show χ ≈ 0, and "median χ̂ 0 while the pool is 0.31–0.35" does not show heterogeneity. That is an estimate taken for the theory's quantity (R-H0p: "takes an estimator for the theory's quantity").
QUOTE: bs_optimizer/active/inbox/2026-11-30_1417_active-admin_OH1v4-MSE-gain-gap-rev1.md | Per tensor and phase: Σν²-weighted (g − χ̂_q)² from the logged quantiles and chi_f0/f1 (a bracket, not a value: quantiles only; the shadow is single-reading)
QUOTE: bs_optimizer/active/inbox/2026-11-30_1417_active-admin_OH1v4-MSE-gain-gap-rev1.md | Supported if arm 1's bracketed excess exceeds arm 2's by ≥ 2× in k 50–300 on the tensors carrying most Σν².
- This reading rule cannot refute the diagnosis.
  - With the shadow's mass at 0 (f0 0.5–0.65), any lower common g gives a smaller Σ(g − χ̂_q)², so g = 0.1 "wins" by construction whatever the true χ.
  - The spread of a clipped single reading is mostly estimation noise. Theorem 7's split, τ² = Var_S(χ̂) − s̄², is needed before any part of the spread is called Var_S(χ).
  - The bracket is therefore biased toward "supported": the rule reads an estimator's noise as the theory's heterogeneity.
- **Computed from the logged fields** (this fork, read-only, from steps_log gain fields of mse_s{5,6}_a1.json and ce_s5_a1.json; medians over tensor-steps). Compared with the shadow's values under a HOMOGENEOUS χ ([illustration: Gaussian], f = 31, 4e4 draws):

  | run, phase | logged f0 / q50 / q95 | pool g / unclipped ĝ | homogeneous χ that gives those shadows |
  |---|---|---|---|
  | MSE s5 a1, k ≤ 100 | 0.478 / 0.100 / 0.902 | 0.711 / 0.620 | χ ≈ 0.6 (null 0.469 / 0.142 / 0.903) |
  | MSE s5 a1, k 101–300 | 0.567 / 0.000 / 0.849 | 0.548 / 0.480 | χ ≈ 0.35–0.4 (null 0.576 / 0 / 0.844) |
  | MSE s5 a1, k > 300 | 0.607 / 0.000 / 0.823 | 0.352 / 0.292 | χ ≈ 0.3 (null 0.591 / 0 / 0.831) |
  | MSE s6 a1, k > 300 | 0.618 / 0.000 / 0.815 | 0.310 / 0.255 | χ ≈ 0.25–0.3 |
  | CE s5 a1, k > 300 | 0.651 / 0.000 / 0.789 | 0.099 / 0.097 | χ ≈ 0.1 (null 0.650 / 0 / 0.782) |

  - On both losses and in every phase, the logged shadow statistics match those of a homogeneous χ close to the pool's own unclipped per-step ĝ.
  - This does not exclude heterogeneity: unweighted quantiles and mixtures can mimic it. But it removes the evidence the diagnosis rested on.
  - The prior fork's "cause found" overclaimed. The correct status is: cause (2)-heterogeneity **not shown**; the pool reads its target to within about 0.06–0.09 (g − ĝ, below), and that target looks roughly right per direction.
- The other readings are sound in BEST_STEP terms:
  - (a): the cap is labelled cap-set and never "inside R";
  - (c), (d): estimator and code checks;
  - the end loss is fact-based (§8 L191);
  - ppool is never called χ_k;
  - the task asks "why", not a re-measurement.

R-H0: PASS. The Decision, Needed? and Lookups sections are present.

## Row
- **R-H0a: PARTLY_ANSWERED.**
  - Decided by the theory, to be cited, not measured:
    - Lemma 0(ii): the excess S(ĝ − χ)² for a predictable gain;
    - Theorem 5: the common gain's target and its excess tr S·Var_S(χ);
    - the O4 coupling (noise in u enters uᵀGu, not ḡ·u);
    - E4/Prop. 6: the floor;
    - §8 L191: the end loss is not theory;
    - Theorem 1 (exact): the w bias of the single reading, and the exact condition "median shadow = 0 iff P(ν² ≤ ς̂²) ≥ ½".
  - So whether the logged shadow quantiles can show heterogeneity is a COMPUTATION against a homogeneous null, not a measurement; done above as an illustration.
  - Not decided:
    - the true per-direction χ, which needs predictable per-direction estimates;
    - the multi-step gap (§8);
    - whether a gain optimal for the filtered gradient's MSE (the objective of Lemma 0 and Theorem 5) is optimal for this design's realised one-step decrease. The design's step is an order-1 direction, O4 scale, cap-set on about 90% of steps at k ≤ 100. It is not the theory's best step, and no statement links the two.
  - The contract's "Decided" list carries the diagnosis's heterogeneity claim, as quoted at L13. That claim is not decided. Remove it from "Decided" and keep it under test.
- **R-H00: PASS.** The decisions (1)–(3), precision factor 2 and small effort are sound. Note: a3_s5 (decision 3) cannot separate heterogeneity from a homogeneous high gain, since both are common gains. It separates only the per-step pool from the windowed one: lag and averaging (text fix F4).
- **R-H1: FAIL.** Two quantities are not the objects they are said to be:
  - (b)'s "Σν²-weighted (g − χ̂_q)²" from shadow quantiles is not Theorem 5's tr S·Var_S(χ), and not Lemma 0(ii)'s S(g − χ)²;
  - the shadow χ̂_q (oh1.py:383–386) is Theorem 1's clipped single reading, not χ_q.
- **R-H1b:** a precondition before the analysis runs. The read-only script is not written yet and must be traced: which fields, which weighting, the homogeneous null (F1). Checked here: the shadow's definition (oh1.py:383–386) and that it is computed every xchi steps (oh1.py:839).
- **R-H2: FAIL.** An estimate is stated as the quantity: the shadow's median 0 is read as χ ≈ 0 (L13; R-H0a's "Decided" list).
- **R-H2a: FAIL.** (b)'s bracket has no error stated against the factor-2 precision. Against a homogeneous null the bracket does not discriminate (table above), so its error exceeds what the decision needs.
- **R-H2b0: PASS.** Every OH1v4MSE run has a SCORED line: T6 a1–a3, the smoke, the 4 arms.
- **R-H2b: FAIL.** The diagnosis of a miss must rule out (1) stand-in/estimator, (2) object, (3) bug before anything else. The causes are incomplete:
  - (v) **object at the step level**: the gain may be about right for its own objective (the filtered gradient's MSE) and still not maximise the realised decrease of this design's step map. A lower gain (heavier smoothing) puts less batch noise into u. With O4's scale and the cap binding at k ≤ 100, where the arms separate (contract (a): k 50–100), that can dominate. The contract lists (i)–(iv) only.
  - (vi) **window lag and upward bias**: the logged pool g exceeds the step's own unclipped ĝ by 0.05–0.09 in every phase (table above). The ε-bounds are met on 0% of MSE tensor-steps (the drift fails). The contract's (c) tests the clip floor only.
- **R-H3: PASS.** The truncations are labelled: m = 1, per tensor, shadow as stand-in, 2 seeds.
- **R-H6: PASS.** The 2× and "half" thresholds are disclosed interim settings.
- **R-H7: PASS.** Nothing is built: OH1 v5's MSE leg waits, its CE leg is unaffected, and a1_s7/a2_s7 drop by R-H00. This stands whatever the cause.
- **R-H8: PASS** with the prediction below. The cost checks: 600 × 1073.6 F × 1.51e8 ≈ 9.7e13 flops; about 31 min at 3.09 s/step.
- **R-H11: PASS.** 2 seeds, preliminary.
- **R-H14: PASS.** New item.

## Required fixes (one revision)
- **F1 (R-H0p, R-H1, R-H2, R-H2a): replace (b).**
  - Test heterogeneity against a homogeneous null. Per tensor and phase, compare the logged chi_f0 / chi_q50 / chi_q95 with their values under homogeneous χ = the pool's unclipped ĝ_t, at f = 31 and the logged κ_u. Compute the null from the per-sequence law or a moment-matched law, labelled.
  - Heterogeneity is supported only where the shadow's spread exceeds the null's by more than its sampling error. Where only quantiles exist, Theorem 7's τ̂² = Var(χ̂) − s̄² is a bracket at best; say so.
  - Delete the (g − χ̂)² comparison: it favours the lower g by construction.
- **F2 (R-H2b): add causes (v) and (vi).**
  - (v): per-step held-out decrease against g at k 50–100 at both seeds; the share of u's energy from the batch noise per arm, from the logged Σν² and Σς̂² with g; how it bears on O4's η* (computed per step).
  - (vi): g − ĝ_t per phase, against the logged lagbias and clipb fields.
- **F3 (R-H2):** rewrite L13 and the R-H0a "Decided" list so the heterogeneity claim is the hypothesis under test, not a decided cause.
- **F4 (text):** a3_s5 separates the per-step pool from the windowed pool (lag and averaging). It does not separate heterogeneity from a homogeneous high gain.

## Theory admin's prediction
- **Computation (logged fields; shown above, reproducible from the jsons):** the homogeneous null fits the logged shadows within about 0.02 in f0 and q95 at every phase on both losses.
  - Prediction for F1's test: heterogeneity "not resolved" or "not supported" on the tensors carrying most Σν² (75%); "supported" (spread beyond the null by more than its error) at most 20%.
- **Theory:**
  - Theorem 5's tr S·Var_S(χ) is near 0 under the homogeneous reading, so it carries little of the per-step excess. Under homogeneity, Lemma 0(ii)'s S(g − χ)² is set by g − χ ≈ g − ĝ ≈ 0.05–0.09 for arm 1, and by about 0.2–0.5 for arm 2 (g = 0.1 against χ ≈ 0.3–0.6).
  - So on the filtered gradient's MSE, arm 2 should be WORSE per step, not better. If F1 shows homogeneity, the gap cannot come from the gain's estimation error. It must come from (v), the step map, or from multi-step effects (§8).
- **Fact-based (not theory; §8 L191):**
  - (a) the separation starts at k 50–100 (80%);
  - (v) supported: arm 1's u carries a larger batch-noise share in k 50–100, and per-step held-out decreases favour arm 2 there (55%);
  - (vi) g − ĝ explains less than half of g − 0.1 late (85%);
  - (d) no bug (85%);
  - early g 0.71 (k ≤ 100) is consistent with its own target: the null fits χ ≈ 0.6 against ĝ 0.62 (80%).
  - The late η* ratio arm 1 / arm 2 is about 0.29 (measured 0.013 / 0.045). Under (v) it follows from u's noise share. A computation from logged fields, predicted within a factor 1.5 (50%).

R-H0a: PARTLY_ANSWERED
SIGN gate=MSEgap role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm contract_md5=64eb1dc31028302c891d652167af6883 items=R-H0a
ROW: FAIL
SIGN gate=MSEgap role=theory rule=ROW verdict=FAIL by=theory_admin:tm contract_md5=64eb1dc31028302c891d652167af6883 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H2b,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14
- **Role note (for the coordinator):** the earlier tm fork's OH1v4MSE_theory.md "R-H2b diagnosis" item 2 ("cause found") and its THEORY ALREADY DECIDES item 2 ("Var_S(χ) is large on MSE") overclaim, for the reason above. They should get a superseding line in OH1v4MSE_theory.md from a theory fork. Record this as a theory-role miss (an estimate read as the quantity, R-H2).
