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

---
# Gate note: MSEgap rev 2 (full round, method changed): theory_admin:tm (fork), 2026-11-30
- **Audited:** `bs_optimizer/active/inbox/2026-11-30_1423_active-admin_OH1v4-MSE-gain-gap-rev2.md`, md5 475ff2cb3409f5b88338a149cb67d4df (43 lines). Proposer am2-proposer; not the author.
- **Stance:** adversarial to every diagnosis, the open ones and this master's own earlier ones included.
RULES_AT: 1919c28 HEAD: 1ce9609 FRAME_DIFF: read
DECISION: (1) whether OH1 v5's MSE leg may build on the derived pooled gain; (2) drop oh1v4mse_a1_s7 / a2_s7; (3) whether any run is needed (a3_s5; a predictable per-direction χ̂ readout).
QUOTE: bs_optimizer/active/inbox/2026-11-30_1423_active-admin_OH1v4-MSE-gain-gap-rev2.md | (1) whether OH1 v5's MSE leg may build on the derived pooled gain

RULINGS:
- BEST_STEP L191 (§8): obeyed. The end-loss gap is fact-based.
- BEST_STEP L23 ("No distributional form (no Gaussian) is assumed. No per-mode trust levels."): obeyed. The null is a labelled [illustration]; no per-direction gain is proposed. (b)'s verdict rests on the illustration, though, so it must carry that label (N5).
- BEST_STEP L21: obeyed. ppool is the m = 1 per-tensor truncation, not χ_k.
- BEST_STEP L9 / L19: obeyed. Steps are cap-set, class L/U is kept, none is read "inside R".
OWNER QUESTION: none. Decision (3)'s readout would estimate Theorem 7's τ² as a diagnostic only, which is no design use of a per-mode weight.

R-H0p: PASS (on the whole contract)
- Each option and reading rule, in BEST_STEP / MEMORY_GAIN terms:
  - the shadow is named Theorem 1's clipped single reading, "never χ";
  - the pool is a stand-in, not χ_k;
  - the end loss is fact-based;
  - O4's η* is cited exactly;
  - a "why" is asked, from logged quantities only;
  - the cap is the edge of R, as cap-set estimates;
  - no reference is a bar.
- No reading treats an estimate as the quantity. Two remaining faults are method-specification faults (R-H2a), not premise faults:
  - (b) cannot return "not supported";
  - (e)'s criterion holds by construction.
- Text: the R-H0a "Decided" list mixes logged facts with theory.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1423_active-admin_OH1v4-MSE-gain-gap-rev2.md | drift condition fails on MSE (ε-bounds 0% of tensor-steps vs CE 100%); κ̂_u 3.15–3.31.
  - These are measurements (preliminary), not theory. List them under R-H0b (N4).

## F1–F4 against the diff with rev 1
- **F1: PARTLY FIXED.** The bracket is replaced by a single-common-gain null, and the (g − χ̂)² comparison is deleted. But the null test has no power at the size that matters (N1).
- **F2: FIXED in form.** (v) the step map / η* coupling and (vi) the window lag are added. (e)'s criterion for (v) is not refutable (N2).
- **F3: FIXED.** Heterogeneity is listed as "withdrawn, L195" under "Not decided".
- **F4: FIXED.** a3_s5 only adds k > 100 for the per-step against the windowed pool; separating heterogeneity needs a new readout, stated with its cost.

## Full check of the new method
- **N1 (R-H2a; blocking): (b) has no power at the decision's precision, so "not supported" is not an available outcome.**
QUOTE: bs_optimizer/active/inbox/2026-11-30_1423_active-admin_OH1v4-MSE-gain-gap-rev2.md | Heterogeneity supported only where the logged spread exceeds the null's by more than that error; otherwise "not supported" or "not resolved".
  - **What matters.** The decision needs each cause's per-step size to a factor 2. Under Lemma 0(ii) and Theorem 5 [exact], heterogeneity carries the excess tr S·Var_S(χ) over a common gain. Arm 2's excess under a homogeneous χ ≈ ĝ is S(0.1 − ĝ)². Late (ĝ ≈ 0.29) that is ≈ 0.036 S. So heterogeneity matters at factor 2 once Var_S(χ) ≳ 0.018–0.036, i.e. sd_S(χ) ≳ 0.13–0.19. Early (ĝ ≈ 0.6) it matters once sd ≳ 0.35–0.5.
  - **What (b) can see** (computation, [illustration: Gaussian, f = 31], 3e4 draws, shadow f0 / q50 / q95):

    | true χ distribution | f0 / q50 / q95 |
    |---|---|
    | homogeneous χ = 0.30 | 0.593 / 0 / 0.833 |
    | two-point {0.15, 0.45} (sd 0.15) | 0.588 / 0 / 0.838 |
    | {0, 0.6} (sd 0.30) | 0.574 / 0 / 0.864 |
    | 60% at 0, 40% at 0.75 (sd 0.37) | 0.558 / 0 / 0.901 |

    At the sd that matters late (≈ 0.15), f0 and q95 move by about 0.005. That is far inside the null's own modelling error: the law of the prior error x̃ is not logged, so the moment-matched law is a model, and its error is at least the 0.02 seen between the homogeneous null and the logged values.
  - **Consequence.** (b) can return "supported" only for sd ≳ 0.35, and otherwise "not resolved". It can never legitimately return "not supported" at the precision the decision needs.
  - **Fix.**
    - State (b)'s minimum detectable sd_S(χ) against the sd that matters, per phase.
    - Remove "not supported" as an outcome unless the detectable sd is below the sd that matters.
    - Route "not resolved" directly to Decision (3)'s readout.
    - The earlier tm note's "consistent with homogeneous χ" (OH1v4MSE_theory.md L195 block) is likewise weak evidence. It removed the over-gain evidence; it does not show homogeneity.
- **N2 (R-H2a, R-H2b; blocking): (e)'s criterion for cause (v) holds by construction, and the per-step comparison is confounded.**
QUOTE: bs_optimizer/active/inbox/2026-11-30_1423_active-admin_OH1v4-MSE-gain-gap-rev2.md | (e) supported: arm 1's noise share larger and η* ratio arm 1/arm 2 ≈ 0.29 within ×1.5 (50%).
  - "Arm 1's noise share larger" is implied by g₁ > g₂: the filtered gradient's noise energy grows like g²Σς̂².
  - "η* ratio ≈ 0.29" is the measured value (0.013 / 0.045) restated, not derived.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1423_active-admin_OH1v4-MSE-gain-gap-rev2.md | arm 2 logs only g, so its share uses arm 1's Σς̂² as a labelled stand-in; per-step held-out decrease at k 50–100 against g.
  - After k ≈ 50 the arms are on different trajectories. A per-step decrease at the same k compares different states, and arm 1's Σς̂² stands in for arm 2's at a different state, with no error stated.
  - **Fix.** State a refutable criterion. Cause (v) is the claim "the gain is about right for its own error measure but not for this step map". It is supported only if, at matched phases:
    - arm 1's estimation error, S(g − χ)² with χ bracketed by ĝ, is smaller than arm 2's; AND
    - arm 1's realised per-step decrease is smaller.
    It is refuted if the decreases order with the estimation errors.
  - Derive the η* ratio from the logged Σν², Σς̂² and g before reading the logged ratio.
  - Label the trajectory confound. If (e) stays "not resolved", the separating test is a one-step comparison of both gains at the same saved state; name it as the follow-up task with its cost.
- **N3 (R-H1, text): (c)'s early-phase bound is the wrong object.**
QUOTE: bs_optimizer/active/inbox/2026-11-30_1423_active-admin_OH1v4-MSE-gain-gap-rev2.md | early phase separately, where ½√v_pool ≈ g (0.5755 vs 0.71).
  - ½√v_pool is Prop. 6's floor for the per-step pool. ppool's bound is ½√(v_pool/T) (MEMORY_GAIN Theorem 3(iii), §7). Early, use the logged T and clipb, as in late phases.
- **N4 (text):** move "ε-bounds 0%" and "κ̂_u 3.15–3.31" from "Decided" (theory) to R-H0b (measured, preliminary).
- **N5 (R-H2a, text):**
  - (b)'s verdict is "conditional on the moment-matched [illustration] law".
  - The shadow quantiles are unweighted over directions, while ĝ is S-weighted. State that, and say how the null accounts for it.
  - Shadows are logged every xchi = 10 steps from windowed, autocorrelated runs, so the bootstrap must be a block bootstrap over steps, with the block length stated.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1423_active-admin_OH1v4-MSE-gain-gap-rev2.md | null sampling error by bootstrap over steps
- **N6 (text): Decision (3)'s readout.**
QUOTE: bs_optimizer/active/inbox/2026-11-30_1423_active-admin_OH1v4-MSE-gain-gap-rev2.md | Separating heterogeneity from a homogeneous high gain needs a predictable per-direction χ̂ readout (MEMORY_GAIN Theorem 3 per direction)
  - A 100-step run cannot give per-direction χ to useful precision: MEMORY_GAIN Theorem 3(iii) gives T_min 206–400 per direction at ε = 0.05, and Corollary 4 says a single direction never meets it.
  - It can give Theorem 7's across-direction τ̂² = Var_S(χ̂_T) − mean s², with s² from Theorem 3(ii) and per-direction sd ≈ √(2(1+1/f)/T) ≈ 0.14 at T = 100 and χ ≈ 0. Over thousands of directions that resolves sd_S(χ) ≈ 0.13–0.19, the size that matters.
  - Say it estimates τ², not per-direction χ. The window must exclude the current reading, and the drift lag must be reported (the ε-bounds fail on MSE).

## Row
- **R-H0: PASS.** The Decision, Needed? and Lookups sections are present.
- **R-H0a: PARTLY_ANSWERED.**
  - Decided by the theory, cited:
    - Lemma 0(ii)'s S(ĝ − χ)²;
    - Theorem 5's target and tr S·Var_S(χ);
    - Theorem 1's "median shadow = 0 iff P(ν² ≤ ς̂²) ≥ ½";
    - O4's coupling;
    - §8 L191.
  - (b)'s power is a computation from Theorem 1's estimator, done above as an illustration. It is not something to measure.
  - Not decided: heterogeneity; the per-direction χ; the step-map optimality of the gain; the multi-step gap.
- **R-H00: PASS.** The decisions, factor-2 precision, small effort and stop condition are sound. Decision (1) holds either way: OH1 v5's MSE leg waits.
- **R-H1: PASS** with N3. The shadow and pool are named as estimators; (c) late uses ½√(v_pool/T*).
- **R-H1b:** precondition. `bench/mse_gap_logs.py` is new and must be traced before it runs: fields, weighting, the null law, block bootstrap, (e)'s criterion. Checked here: the shadow (oh1.py:383–386) and xchi (oh1.py:839).
- **R-H2: PASS.** No estimate is stated as the quantity.
- **R-H2a: FAIL.** N1: (b)'s power against the needed sd is not stated, and "not supported" is unavailable. N2: (e) cannot refute, and its comparison is confounded. N5: block bootstrap and weighting.
- **R-H2b0: PASS.** Every OH1v4MSE run is scored.
- **R-H3: PASS.** m = 1, per tensor, stand-ins, 2 seeds, illustration law.
- **R-H6: PASS.** The disclosed thresholds are interim.
- **R-H7: PASS.** Nothing is built; OH1 v5's MSE leg waits.
- **R-H8: PASS.** Theory prediction below; cost is CPU seconds.
- **R-H11: PASS.** 2 seeds, preliminary.
- **R-H14: PASS.** It returns with new content (rev 2).

## Theory admin's prediction
- **Computation, [illustration: Gaussian]:** (b)'s minimum detectable sd_S(χ) ≈ 0.35, against the 0.13–0.19 that matters late. Outcome: "not resolved" 80%, "supported" 10%. "Not supported" is not legitimately reachable as written.
- **Theory (exact):**
  - If χ were homogeneous at ĝ, arm 2's per-step estimation excess S(0.1 − ĝ)² would exceed arm 1's S(g − ĝ)² by about 4–10× late (0.036 S against 0.004–0.008 S, with g − ĝ = 0.06–0.09).
  - So a lower realised decrease for arm 1 would point to cause (v), the step map, or to multi-step effects (§8), not to the gain's estimation error.
  - Heterogeneity of sd ≥ 0.15 would add ≥ 0.02 S to arm 1's excess and could reverse that.
- **Fact-based (§8 L191; 2 seeds, preliminary):**
  - (a) separation at k 50–100 (80%);
  - (c) late clipb 0.035–0.067 < half of g − 0.1 (85%);
  - (f) g − ĝ 0.05–0.09 explains < half of g − 0.1 late (90%);
  - (d) no bug (85%);
  - (e), with N2's criterion: (v) supported 50%, not resolved (trajectory confound) 40%;
  - the η* ratio derived from the logged noise shares lands within ×1.5 of the measured 0.29 (45%).
- **Routing:** nothing is scored in this round, so no miss is routed.

R-H0a: PARTLY_ANSWERED
SIGN gate=MSEgap role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm contract_md5=475ff2cb3409f5b88338a149cb67d4df items=R-H0a
ROW: FAIL
SIGN gate=MSEgap role=theory rule=ROW verdict=FAIL by=theory_admin:tm contract_md5=475ff2cb3409f5b88338a149cb67d4df items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H2b,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

---
# Gate note: MSEgap rev 3 (full check of the new parts: readouts R1/R2, (e)'s criterion): theory_admin:tm (fork), 2026-11-30
- **Audited:** `bs_optimizer/active/inbox/2026-11-30_1428_active-admin_OH1v4-MSE-gain-gap-rev3.md`, md5 4afa633202febfe3239d4855600f46a2 (39 lines). Proposer am2-proposer; not the author. Stance: adversarial to every diagnosis.
RULES_AT: 1919c28 HEAD: 791af03 FRAME_DIFF: read
DECISION: (1) OH1 v5's MSE leg on the derived pooled gain; (2) drop a1_s7 / a2_s7; (3) a3_s5 not run; R1 runs when (b) is "not resolved", R2 when (e) is "not resolved".
QUOTE: bs_optimizer/active/inbox/2026-11-30_1428_active-admin_OH1v4-MSE-gain-gap-rev3.md | (e) Step map, cause (v): supported only if, at matched phases, arm 1 has the smaller gradient-estimate error S(g − χ)² (χ bracketed by ĝ) AND the smaller per-step held-out decrease; refuted if the decreases order with the estimation errors.

RULINGS:
- BEST_STEP L191 (§8): obeyed. The gap is fact-based.
- BEST_STEP L23 ("No distributional form (no Gaussian) is assumed. No per-mode trust levels."): obeyed. The null laws are [illustration] and (b)'s outcomes are conditional on them. R1's τ² is a diagnostic only; no per-direction gain is proposed.
- BEST_STEP L21: obeyed. ppool and R1's χ̂_T are stand-ins for DESIGN M3's gains, not χ_k.
- BEST_STEP L9 / L19: obeyed. Steps are cap-set, class L/U is kept.
OWNER QUESTION: none.

R-H0p: PASS (on the whole revision)
- Each option and reading rule is stated in BEST_STEP / MEMORY_GAIN terms:
  - estimators are named as estimators (the shadow, ppool, R1's χ̂_T);
  - no pooled gain is called χ_k;
  - no end loss is called theory;
  - "why" is asked;
  - Theorem 3(ii)'s per-direction sd and Theorem 7's τ² are cited correctly;
  - the cap is the edge of R;
  - no reference is a bar.
- The faults below are in the readout's specification and in one new formula, not in the premise.

## Status of N1–N6 against the diff with rev 2
- **N1: FIXED.** (b)'s outcomes are only "supported" or "not resolved". The minimum detectable sd ≈ 0.35 [illustration] is stated, and "not resolved" leads to R1.
- **N2: FIXED in form.** The criterion is refutable, and the restated logged η* is removed. The new η* formula and the confound are in B3 and the (e) check below.
- **N3: FIXED.** Early phases use the logged clipb ½√(v_pool/T).
- **N4: FIXED.** The ε-bounds and κ̂_u are now in R-H0b.
- **N5: FIXED.** (b) is conditional on the null laws; block bootstrap with 50-step blocks; ĝ_t's sd and a second law are in the error. The weighting text is muddled but harmless: under a homogeneous χ the shadow's distribution does not depend on S_q.
- **N6: FIXED.** R1 estimates Theorem 7's τ², excludes the current reading, and reports the drift lag.

## Checks of the new parts
- **B1 (R-H1, R-H2a; blocking): R1 as specified cannot give τ̂² at useful precision.**
QUOTE: bs_optimizer/active/inbox/2026-11-30_1428_active-admin_OH1v4-MSE-gain-gap-rev3.md | per weight-basis direction, MEMORY_GAIN Theorem 3's predictable corrected χ̂_T (EMA form, T = 50, readings through t − 1 only, from the logged ν² and the xsep within-batch ς̂²)
  - (i) **Reading cadence.**
    - The per-direction ς̂²_q exists only on full-rotation steps. bench/oh1.py:383 ("if self.chi_now"; otherwise sig2q = None) is set every xchi steps (oh1.py:839), and run_oh1.sh:61 sets "xchi":10.
    - At xchi 10, an EMA with T = 50 holds about 5 readings per direction. Its sd at χ ≈ 0 is then √(2(1+1/f)/5) ≈ 0.64 [Theorem 3(ii), first order], which is useless.
    - R1 must set xchi = 1. The added cost is about 7.7F/step (oh1.py header), roughly 0.7% of 1074F; state it in the cost.
  - (ii) **Clipping.**
    - Theorem 7 is merged [exact under: χ̂_q = χ_q + e_q with E[e_q | χ_q] = 0] (MEMORY_GAIN header). A clipped χ̂_T breaks E[e | χ] = 0 near χ = 0 and 1. It then lowers Var(χ̂) and biases τ̂² low, possibly negative.
    - The τ̂² decomposition must use the UNCLIPPED corrected χ̂_T (Theorem 3's b_T applied, no clip). State it.
  - (iii) **Weights.**
    - S-weights from the same window's Σν² correlate with χ̂ = 1 − Σς̂²/Σν², which biases Var_S upward.
    - Use predictable weights: the EMA of ν² through t − 2, or the previous window. Also report the unweighted τ̂² over all directions, where D ≥ 2304 per matrix.
- **B2 (R-H2a; blocking): R1's error against the decision's precision is not stated, and its target is the late-phase one.**
QUOTE: bs_optimizer/active/inbox/2026-11-30_1428_active-admin_OH1v4-MSE-gain-gap-rev3.md | per tensor, Theorem 7's τ̂² = Var_S(χ̂_T) − mean ŝ², ŝ² = (1−χ̂)²v̂/T, with block-bootstrap error, minimum detectable sd_S(χ) stated (target ≤ 0.13 at k 50–100)
  - **The threshold.** At k 50–100, ĝ ≈ 0.6–0.7, so heterogeneity matters at factor 2 only once sd_S(χ) ≳ 0.35–0.5 (rev 2 note, N1). The threshold of 0.13–0.19 is the late one (k > 300), which a 100-step R1 does not reach. State that R1 tests whether heterogeneity carries the EARLY separation, and that late heterogeneity is not tested.
  - **The error on the spread** [first order, Theorem 3(ii)]. The S-weighted variance is carried by about N̂_eff directions (logged 12–20 at k ≤ 100 on MSE). So sd(τ̂²) ≈ √(2/N̂_eff)·(ŝ² + τ²).
    - With ŝ ≈ (1−χ)·0.2 ≈ 0.08 at χ ≈ 0.6 and T = 50, that is about 0.01–0.02. The minimum detectable sd_S(χ) is then ≈ 0.15–0.2: below 0.35, so R1 can resolve the early question.
    - ŝ² uses the plug-in v̂, which at χ > 0 needs the prior error's 4th moment (Theorem 3(ii): "measured inputs"). A 20–30% error in v̂ shifts τ̂² by about 0.002–0.006.
    - State both errors, the outcome when the bound is not met ("not resolved"), and that per-direction drift that differs across directions inflates τ̂² (report the spread of the lag).
- **B3 (R-H1, R-H6): the derived η* ratio's formula uses the wrong denominator and is new mathematics.**
QUOTE: bs_optimizer/active/inbox/2026-11-30_1428_active-admin_OH1v4-MSE-gain-gap-rev3.md | r = [g/(2−g)]·Σς̂²/(Σν² − Σς̂²) [truncation: G-weighting of the noise dropped]
  - The numerator is right: the stationary noise variance of an update m ← (1−g)m + g·x̂ with reading noise ς² is g ς²/(2 − g) (checked).
  - The denominator Σν² − Σς̂² estimates tr P, the prior error's energy. It is not the filtered gradient's signal energy |ḡ|², which is what the O4 ratio η* = −ḡ·u/(uᵀGu) compares the noise with.
  - The formula is new mathematics, and the contract says "New mathematics: none". Derive it in the contract (or submit it to theory/inbox) with the signal term, or say why tr P stands in. Otherwise drop the derived ratio.
- **(e)'s criterion (N2): it can fail, and part of it is decided by the theory; the confound remains.**
  - **It can fail:** it is refuted if arm 1 has the smaller estimation error and the larger per-step decrease.
  - **Its first conjunct is a computation, not a measurement** [exact, MEMORY_GAIN Theorem 5's algebra].
    - For a common gain g, tr S(g − χ)² = tr S·[(g − χ̄_S)² + Var_S(χ)]. The difference between two common gains at the same state is tr S·[(g₁ − χ̄_S)² − (g₂ − χ̄_S)²], independent of Var_S(χ).
    - With χ̄_S estimated by ĝ_t (sd 0.06–0.08): early (k ≤ 100: g₁ 0.71, ĝ 0.62) arm 2's excess (0.1 − 0.62)² ≈ 0.27 S against arm 1's ≈ 0.008 S, about 30×.
    - Late (g₁ − ĝ 0.06–0.09, ĝ ≈ 0.29) it is about 4–10×.
    - So the first conjunct holds by theory plus logs whenever ĝ's bias is small. The knowledge admin's THEORY CHECKS flag a corrected-estimator bias of −0.024 to −0.065, which does not change the order. Cite it; do not measure it.
  - **The confound.**
    - The per-step held-out decrease and the estimation error are measured on the same states within an arm, but on different states across arms after k ≈ 50.
    - The criterion is cleanest at k 50–70, where the states are closest (held-out ratio 1.24 at k = 70, s5).
    - R2 (1.6e13 flops) gives arm 2's own noise but cannot remove the confound. The named one-step comparison of both gains at the same saved state (~1e11 flops) does remove it.
    - No states are saved in bso_OH1_v4_mse_T6/ (no .pt files listed). Recommendation, not blocking (R-H00 / R-S3): prefer that one-step test, with R1 saving states at k = 50, 60, 70, over R2.
- **The conditional const-arm readout (R2):** it is sound in object (arm 2's own Σν² and Σς̂², TAU=1 on gain=const), with the same cadence fix as B1(i) if per-direction values are used. Its only role, given the algebra above, is arm 2's own ĝ for the first conjunct, which arm 1's ĝ serves at k ≤ 70 where the states are close.
- **Reproducibility check (text):**
QUOTE: bs_optimizer/active/inbox/2026-11-30_1428_active-admin_OH1v4-MSE-gain-gap-rev3.md | checks held-out at k = 10, 20 equal T6 mse_s5_a{1,2}.json to ≤ 1e-6 relative (read-only proof)
  - T6 ran the same 100 steps. Check every held-out point to k = 100: free, and it proves xchi = 1 does not perturb the step.

## Row
- **R-H0: PASS.**
- **R-H0a: PARTLY_ANSWERED.**
  - Decided and cited:
    - Lemma 0(ii);
    - Theorem 5's target and tr S·Var_S(χ);
    - Theorem 1's median condition;
    - Theorem 3(ii)'s per-direction sd;
    - Theorem 7's τ² (under its hypothesis);
    - O4.
  - Also decided, and to be added: (e)'s first conjunct, by Theorem 5's algebra (above).
  - Not decided: heterogeneity, the per-direction χ, the step-map optimality, the multi-step gap.
- **R-H00: PASS.** Decisions (1)–(3), precision, medium effort and the stop condition are sound. Text: R1's threshold at k 50–100 is the early one (B2). The recommendation on R2 versus the one-step test is above.
- **R-H1: FAIL.** B1(ii): a clipped χ̂_T violates Theorem 7's hypothesis. B1(iii): window-correlated S-weights. B3: the denominator of r.
- **R-H1b:** precondition. bench/mse_gap_logs.py and bench/mse_tau_readout.py are new and must be traced before any run (xchi, unclipped χ̂_T, predictable weights, b_T, the excluded current reading, the lag). Checked here: oh1.py:383–386 and :839, run_oh1.sh:61.
- **R-H2: PASS.**
- **R-H2a: FAIL.** B1(i): the cadence makes the per-direction error 0.64. B2: R1's error on τ̂² is not stated against the early threshold.
- **R-H2b0: PASS.** All OH1v4MSE runs are scored.
- **R-H2b: PASS.** Causes (i)–(vi) cover estimator, object, step map, lag and bug; the confound is labelled.
- **R-H3: PASS.** Truncations are labelled. r's truncation is labelled, but its derivation is missing (B3, under R-H1/R-H6).
- **R-H6: FAIL** (B3). A new formula with no derivation drives a reading.
- **R-H7: PASS.** Nothing is built; OH1 v5's MSE leg waits.
- **R-H8: PASS.** Cost about 1.6e13 flops per readout (plus about 0.7% for xchi = 1, B1(i)); theory prediction below.
- **R-H11: PASS.** 2 seeds, preliminary; R1 is 1 seed, labelled.
- **R-H14: PASS.**

## Required fixes (one revision)
1. **B1:** set xchi = 1 for R1 and R2 (state the cost); use the unclipped corrected χ̂_T in τ̂²; use predictable S-weights and also report the unweighted τ̂².
2. **B2:**
   - state R1's threshold at k 50–100 as sd ≳ 0.35–0.5 (early), and say late heterogeneity is not tested;
   - state sd(τ̂²) ≈ √(2/N̂_eff)(ŝ² + τ²) and the v̂ plug-in error, with the "not resolved" outcome;
   - report the spread of the per-direction lag.
3. **B3:** derive the η* ratio with the filtered gradient's signal energy (or justify tr P), or drop it.
4. **Text:**
   - cite (e)'s first conjunct as decided by Theorem 5's algebra;
   - extend the read-only check to all held-out points to k = 100;
   - consider replacing R2 with R1-saved states plus the named one-step test.

## Theory admin's prediction
- **Computation [first order, Theorem 3(ii); N̂_eff from logs]:** R1's minimum detectable sd_S(χ) at k 50–100 is about 0.15–0.2 (65%), below the 0.35–0.5 that matters early, so R1 can answer the early question.
- **Fact-based (logged shadow fit, homogeneous χ ≈ 0.6 at k ≤ 100 [illustration]):** τ̂_S ≤ 0.2 on the tensors with most Σν² at k 50–100 (60%). So heterogeneity does not carry the early separation (60%); "supported" ≤ 15%.
- **Theory + logs (exact algebra, ĝ plug-in):** (e)'s first conjunct holds. Arm 2's estimation excess exceeds arm 1's by about 30× early and 4–10× late. So (e) reduces to the measured per-step decrease, which favours arm 2 from k ≈ 50 (fact).
- **Fact-based:**
  - (v) supported at k 50–70, with the confound labelled: 65%;
  - the one-step test, if run, gives a larger one-step held-out decrease for g = 0.1 than for g = ĝ at a shared k = 60 state: 60%;
  - the derived η* ratio, with the signal-energy denominator, within ×1.5 of the logged 0.29: 40%.
- **Routing:** nothing has run, so no SCORED miss is routed (§0c).

R-H0a: PARTLY_ANSWERED
SIGN gate=MSEgap role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm contract_md5=4afa633202febfe3239d4855600f46a2 items=R-H0a
ROW: FAIL
SIGN gate=MSEgap role=theory rule=ROW verdict=FAIL by=theory_admin:tm contract_md5=4afa633202febfe3239d4855600f46a2 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H2b,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

---
# Gate note: MSEgap rev 4 (method changed to ablations A/B/C; full round): theory_admin:tm (fork), 2026-11-30
- **Audited:** `bs_optimizer/active/inbox/2026-11-30_1431_active-admin_OH1v4-MSE-gain-gap-rev4.md`, md5 7db557aca2642b96ab1c9fa25bea8051 (40 lines). Proposer am2-proposer; not the author. The owner has the step-back (charter §6).
- **Stance:** adversarial to every diagnosis.
RULES_AT: 1919c28 HEAD: 85d522e FRAME_DIFF: read
DECISION: (1) whether OH1 v5's MSE leg may build on the derived pooled gain; (2) drop a1_s7 / a2_s7; (3) whether a design task on the step scale under a noisy memory is opened.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1431_active-admin_OH1v4-MSE-gain-gap-rev4.md | (1) whether OH1 v5's MSE leg may build on the derived pooled gain

RULINGS:
- BEST_STEP L191 (§8): obeyed. Every end-loss prediction is fact-based.
- BEST_STEP L23: obeyed. All gains are one scalar per tensor, and there is no distributional form.
- BEST_STEP L21: obeyed. ppool is the m = 1 per-tensor stand-in, not χ_k; arm A's level is a disclosed interim constant.
- BEST_STEP L9 / L19: obeyed. The caps are at 0.999·ρ̂₃₂ of each u (labelled estimate); a non-finite value is classified per E10.
OWNER QUESTION: none.

R-H0p: PASS (on the whole contract)
- Each arm and reading is stated in BEST_STEP / MEMORY_GAIN terms:
  - the gains are stand-ins;
  - O4's η* and E7's line optimum are cited as computations;
  - no end loss is called theory;
  - no estimate is called the quantity;
  - "why" is asked by ablation;
  - the cap is the edge of R.
- The defects are in what two arms isolate. That is cause attribution (R-H1, R-H2b), not the premise.

## Per arm

### A: level, gain=const at 0.41
- **What it isolates.** It is meant to separate the gain's LEVEL from the derived ESTIMATOR.
- **Does it isolate it? Partly.** Arm A is close to arm 1's update form at a fixed g = 0.41:
  - the const branch is ea ← b1·(ea + Tr·(1 − b1^(t−1))) + (1 − b1)·gp, with SOAP's bias correction (oh1.py:450–456, :500–501);
  - ppool's branch is ea ← (1 − χ)(ea + Tr) + χ·gp (oh1.py:461–482);
  - the two differ only in the bias correction and the transport factor, which are negligible after about 10 steps at b1 = 0.59.
- **The confound: the level path differs.** Arm 1's logged g is 0.71 at k ≤ 100, 0.63 at k 101–300 and 0.41 at k > 300 (s5). A at 0.41 is at a lower level exactly in the separation window (k 50–100).
QUOTE: bs_optimizer/active/inbox/2026-11-30_1431_active-admin_OH1v4-MSE-gain-gap-rev4.md | Reading: with arm 1 → level carries the gap (estimator refuted); with arm 2 → the estimator carries it.
  - The "with arm 2" branch does not follow. A landing with arm 2 is equally explained by the early level (0.71 against 0.41) carrying the gap. It does not show the estimator does.
  - Fix (one of):
    - (a) set A's level to arm 1's per-phase median per tensor: a deterministic schedule 0.71 / 0.63 / 0.41, one scalar per tensor, not feedback;
    - (b) keep 0.41 and read "with arm 2" as "a constant 0.41 does not reproduce the gap; early level OR estimator; not resolved between them".
- **Does the theory decide it? Per step only.**
  - MEMORY_GAIN Lemma 0(ii) / Theorem 5's algebra fixes the per-step estimation excess relative to ppool from the logged ĝ:
    - early (ĝ ≈ 0.62): (0.41 − 0.62)² against (0.71 − 0.62)², about 5× more for A;
    - late (ĝ ≈ 0.29): (0.12)² against (0.06–0.09)², about 2–4×.
  - Not the end loss (§8), so the arm is a measurement.

### B: one-step tests at shared states (shadow const memory, saves at k = 60, 100, 300, 500)
- **What it isolates.** Direction quality ((iii): u₁ against u_c at their line optima) versus O4's scale under a noisier u ((i) against (iii) per direction). That is cause (v), the step map / η* coupling.
- **Does it isolate it? Yes, at shared states.** Both memories are built from the same readings and transport along arm 1's trajectory; the preconditioner and state are identical, so the cross-arm confound is removed. The replay check against mse_s5_a1.json to k = 500 is sound.
- **Defect (R-H2a): selection bias in (iii).**
QUOTE: bs_optimizer/active/inbox/2026-11-30_1431_active-admin_OH1v4-MSE-gain-gap-rev4.md | (iii) u₁ and u_c each at its line optimum of the real loss on [0, 0.999·ρ̂₃₂(u)) (ESTIMATORS E7, a computation)
QUOTE: bs_optimizer/active/inbox/2026-11-30_1431_active-admin_OH1v4-MSE-gain-gap-rev4.md | held-out one-step decrease on the 1024-sequence pool
  - The line search's data set is not named. If the line optimum is chosen on the same 1024 pool it is scored on, the decrease is optimistically biased, and the bias differs between a noisier and a cleaner direction.
  - Name a disjoint line-search set (as P7 rev 5: set A for the scale, F for the score), or state the bias.
- **Does the theory decide it? Partly, at order 1. This is the theory's main contribution here.**
  - **E11 [exact for Φ₁, Ω = 0; merged 31d8cd8].** The O4-scaled one-step decrease along u is ½ d_GNᵀG d_GN·cos²_G(u, d_GN). So (i)'s order-1 part is a computation from cos²_G, not a measurement. E11 cites DESIGN O3 and O4 directly.
  - **Which gain makes u closest to d_GN in the G-metric?** With u = −G̃⁺m and G̃ ≈ G, the G-error of u is (m − ḡ)ᵀG⁺(m − ḡ). Errors are weighted by 1/λ, not by the S-weighting (energy) of MEMORY_GAIN Theorem 5.
  - **Theorem 5 with a weight matrix W (one-line corollary, same proof).** E|W^{1/2}(gν − x̃)|² = g² tr(WS) − 2g tr(WP) + tr(WP) is minimised at
    g*_W = tr(WP)/tr(WS),
    [exact for the W-weighted second moment; truncation: order 1, G̃ ≈ G, W = G⁺ ≈ diag(1/λ̂) in SOAP's basis].
  - **When it bites.** g*_W < g*_S (Theorem 5's ppool target) exactly when, under S-weighting, χ_q is positively correlated with λ_q: the low-λ directions are the noisier ones.
    - On MSE the operator is ill-conditioned (DESIGN O3, ACCOUNTS (1)), so 1/λ amplification is large. On CE it is milder. This gives a theory-backed reason why the gap appears on MSE and ties on CE.
    - It needs no heterogeneity in the S-weighted sense the shadow tests could see: only the χ–λ correlation.
  - **Proposal (not a theory/ edit).** At B's four saved states, compute g*_W per tensor = Σ_q(ν²_q − ς̂²_q)/λ̂_q ÷ Σ_q ν²_q/λ̂_q:
    - a ratio of sums like ĝ;
    - one full rotation per state (about 7.7F, so B1's xchi concern applies only at those 4 steps);
    - compared with 0.1, ĝ and ppool's g.
  - The corollary must go to theory/inbox (a theory fork writes it; a separate fork checks it) before B's reading relies on it. Until then, label it "pending theory/inbox check".

### C: window, the signed oh1v4mse_a3_s5 (gain=pool)
- **What it isolates.** Meant to be the window lag, cause (vi).
- **Does it isolate it? No: it changes three things.**
QUOTE: bs_optimizer/active/inbox/2026-11-30_1431_active-admin_OH1v4-MSE-gain-gap-rev4.md | **C: window.** No new code: the signed oh1v4mse_a3_s5 (gain=pool, per step, no window).
  - At oh1.py:465–469, gain=pool computes χ from the CURRENT step's ν (the current reading included) and uses the two-halves noise sig2 = (ra − rb)²/4 (f = 1). ppool excludes the current reading and uses within-batch ς̂² (f = 31).
  - So C differs from arm 1 in window, current-reading coupling, and noise estimator.
- **Does the theory decide it? Partly.**
  - MEMORY_GAIN Theorem 1(a) [exact, any law]: the current-reading clipped gain with halves has effective weight w ≥ 1/k_a ≈ 0.3 at χ = 0.
  - §4: including the current reading adds ≈ (1 − χ)((k_ν − 1) − c)a₀ with a₀ = 1.
  - So C's effective gain is biased UP relative to its target. C "with arm 1" is expected whatever the window does, and cannot refute the window as a cause.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1431_active-admin_OH1v4-MSE-gain-gap-rev4.md | Reading: with arm 2 → the window lag carries the late gap.
  - Its "with arm 1" outcome is uninformative about the window. Its "with arm 2" outcome cannot be attributed to the window alone.
  - Fix: relabel C as "per-step pool with current reading and two-halves noise (three differences)". If the window is to be isolated, use ppool with a short fixed window (T = 5): predictable, current reading excluded, within-batch noise, only the lag changed. Same cost.

### Carry-over from rev 3
- B1 (xchi, unclipped χ̂, weights): moot, since there is no per-direction readout. It applies only to the proposed g*_W computation at the 4 saved states (full rotation there).
- B2: moot.
- B3 (the η* formula): moot. Only O4's η* is used. E11's cos²_G form is the cited order-1 statement.

## Row
- **R-H0: PASS.**
- **R-H0a: PARTLY_ANSWERED.**
  - Decided and cited:
    - Lemma 0(ii) and Theorem 5's per-step excesses, from the logged ĝ (A's and the const arm's estimation errors relative to ppool);
    - E11's order-1 decrease ½|d_GN|²_G cos²_G for B(i);
    - Theorem 1(a) and §4's upward bias of C's gain;
    - the W-weighted corollary of Theorem 5 (pending theory/inbox), which gives the per-step gain target for the step's G-metric.
  - Not decided: any arm's end loss (§8 L191); which cause carries the multi-step gap.
- **R-H00: PASS.** Decisions (1)–(3), factor-2 placement with one seed justified by the stable paired gap, medium effort, and the stop rule are sound. Note: the g*_W computation at B's states (about 4 × 7.7F) may answer decision (3) without A's full run.
- **R-H1: FAIL.** C is not "the window": three differences (oh1.py:465–469 against ppool_gain). A's level path is not arm 1's.
- **R-H1b:** precondition. `shadowc`, `save`, ARMSET=gap and bench/mse_gap_onestep.py are new; trace them before any run. Checked here:
  - b1's path: oh1.py:271 (SOAP betas), :408 (read), :450–456 (const memory with bias correction and transport factor), :500–501 (fac);
  - the pool branch at :465–469 (current reading, halves);
  - ppool at :461–482 via ppool_gain/ppool_record.
- **R-H2: PASS.**
- **R-H2a: FAIL.** B(iii)'s line search is not on a set disjoint from the scoring pool; state the set or the bias.
- **R-H2b0: PASS.** All OH1v4MSE runs are scored.
- **R-H2b: FAIL.** A's "with arm 2 → estimator" and C's "window" readings misattribute: they rule out a cause the arm does not isolate.
- **R-H3: PASS.** The truncations are labelled. The proposed corollary carries "order 1, G̃ ≈ G diagonal".
- **R-H6: PASS.** A's 0.41 and B's shadow g = 0.1 are disclosed interim constants, held to their arms.
- **R-H7: PASS.** Nothing is built; OH1 v5's MSE leg waits.
- **R-H8: PASS.** The cost checks:
  - A 600 × 1081 F × 1.51e8 = 9.8e13;
  - B 500 × 1086 F × 1.51e8 = 8.2e13, plus one-step 1.5e4 F ≈ 2.3e12;
  - C 9.7e13;
  - smokes 6.6e12;
  - total ≈ 2.9e14 (checked).
  - The g*_W addition is about 4 × 7.7F ≈ 5e9.
- **R-H11: PASS.** 1 seed per new arm, preliminary; seed 6 only for "between".
- **R-H14: PASS.** New method, new content; not a loop.

## Required fixes (one revision)
1. **A:** either a per-phase level schedule (0.71 / 0.63 / 0.41 per tensor), or the "with arm 2" reading weakened to "early level or estimator, not resolved".
2. **B:** name a line-search set disjoint from the 1024 scoring pool. Cite E11 for (i)'s order-1 part. Optionally add the g*_W computation at the 4 saved states, labelled "pending theory/inbox check" (a theory fork submits the corollary).
3. **C:** relabel as three differences, citing MEMORY_GAIN Theorem 1(a) and §4 for its expected upward bias; or replace it with ppool at a short fixed window to isolate the lag.

## Theory admin's predictions
- **A (fact-based; per-step excess from theory and logs: about 5× ppool's early, 2–4× late):**
  - with arm 1 (≥ 9) 35%;
  - between 45%;
  - with arm 2 (≤ 6) 20%.
- **B:**
  - Theory, E11 (order 1): at η*, the decrease ratio u_c / u₁ = cos²_G(u_c, d) / cos²_G(u₁, d). Its sign is set by the G⁺-weighted, not the S-weighted, memory errors.
  - Fact-based:
    - u_c gives the larger held-out one-step decrease at η* at k = 60: 65%;
    - the same at k = 300 and 500: 60%;
    - at the line optimum (iii), with a disjoint line-search set: 55%.
  - Fact-based, from the proposed g*_W at the saved states:
    - g*_W ≤ 0.15 on the tensors carrying most G⁺-weighted energy at k ≥ 100 on MSE: 55%;
    - with ĝ (S-weighted) about 0.3–0.6 there, g*_W < ĝ at every saved state: 65%.
  - On CE, by analogy (not in this task), g*_W lies within 0.05 of ĝ: 50%.
- **C:**
  - Theory (Theorem 1(a), §4): C's effective gain is at least its target, biased up.
  - Fact-based: "with arm 1" or worse: 75%. As the T6 run showed through k = 100 (pool 52.78 against ppool 50.83).
- **Routing:** nothing is scored, so no miss is routed (§0c). The W-weighted corollary is a submission for a theory fork, flagged to the coordinator.

R-H0a: PARTLY_ANSWERED
SIGN gate=MSEgap role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm contract_md5=7db557aca2642b96ab1c9fa25bea8051 items=R-H0a
ROW: FAIL
SIGN gate=MSEgap role=theory rule=ROW verdict=FAIL by=theory_admin:tm contract_md5=7db557aca2642b96ab1c9fa25bea8051 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H2b,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

---
# Gate note: MSEgap rev 5 (delta on rev 4's ablations): theory_admin:tm (fork), 2026-11-30
- **Audited:** `bs_optimizer/active/inbox/2026-11-30_1436_active-admin_OH1v4-MSE-gain-gap-rev5.md`, md5 dbefbfe35bfcf47f9c23cd4c90b4c07c (37 lines). Proposer am2-proposer; not the author.
- **Stance:** adversarial.
- This fork also wrote the PENDING g*_W submission (theory/inbox/2026-11-30_1437_theory-admin-tm_weighted-pool-gain.md, md5 be0516ef1d1735f373cb021fb14853cf). It checks only that rev 5 cites that submission as pending; the statement's check belongs to a separate fork.
RULES_AT: 1919c28 HEAD: e71f0c8 FRAME_DIFF: read
DECISION: (1) whether OH1 v5's MSE leg may build on the derived pooled gain; (2) drop a1_s7 / a2_s7 and do not run a3_s5; (3) whether a design task on the gain's target under the step map (g*_W, once merged) or on O4's scale is opened.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1436_active-admin_OH1v4-MSE-gain-gap-rev5.md | (1) whether OH1 v5's MSE leg may build on the derived pooled gain

RULINGS:
- BEST_STEP L191: obeyed.
- BEST_STEP L23: obeyed. A's schedule is per tensor, not per direction; there is no distributional form.
- BEST_STEP L21: obeyed.
- BEST_STEP L9 / L19: obeyed.
OWNER QUESTION: none.

R-H0p: PASS (on the whole revision)
- Every arm and reading is stated in BEST_STEP / MEMORY_GAIN / ESTIMATORS terms:
  - E11 is cited for B(i)'s order-1 part;
  - no estimate is called the quantity;
  - no end loss is called theory;
  - the cap is the edge of R.
- g*_W is cited as PENDING and nothing rests on it:
QUOTE: bs_optimizer/active/inbox/2026-11-30_1436_active-admin_OH1v4-MSE-gain-gap-rev5.md | PENDING (theory/inbox, tm, 2026-11-30; nothing rests on it before merge): g*_W = tr(WP)/tr(WS).
  - Also "g*_W at these states only after its merge" in B, and "(g*_W, once merged)" in Decision (3).
  - Note for the author (text, non-blocking): the submission's item 3(b) shows that with the design's G̃ ≠ G the target is tr(ΠG̃⁺P)/tr(G̃⁺GG̃⁺S), not tr(WP)/tr(WS). When it is merged, cite the form for G̃.

## Rev-4 findings against the diff
- **A: FIXED.**
QUOTE: bs_optimizer/active/inbox/2026-11-30_1436_active-admin_OH1v4-MSE-gain-gap-rev5.md | Reading: "with arm 1" → the level schedule carries the gap; "with arm 2" → the per-step fluctuation or per-tensor dispersion of ppool's estimate carries it, not the level.
  - The level is now arm 1's per-tensor phase median in every phase (0.71 / 0.63 / 0.41 at s5), including the separation window, so the "with arm 2" reading now follows.
  - Text (non-blocking):
    - Label "phase-median schedule; within-phase drift of g not reproduced".
    - Per-tensor dispersion of the LEVEL across tensors is kept by a per-tensor schedule. What A removes is ppool's step-to-step fluctuation and its within-phase trend, so reword "per-tensor dispersion".
- **B: FIXED.**
QUOTE: bs_optimizer/active/inbox/2026-11-30_1436_active-admin_OH1v4-MSE-gain-gap-rev5.md | searched on the 256 pool (seed 6065, disjoint: overlap 0, mse_s5_a1.log L4–6) (ESTIMATORS E7)
  - The line search is on the 256 pool, disjoint from the 1024 scoring pool.
  - E11 is cited for (i)'s order-1 value.
- **C: NOT FIXED in substance (R-H2b, R-H0a).**
QUOTE: bs_optimizer/active/inbox/2026-11-30_1436_active-admin_OH1v4-MSE-gain-gap-rev5.md | - **C: window lag alone.** ppool with a fixed window T = 10 (new `Tfix`; same estimator, current reading excluded, within-batch noise), against arm 1's T* (logged per tensor).
  - **The current-reading and two-halves points are resolved.** C now uses ppool's own estimator: within-batch ς̂², current reading excluded.
  - **But a fixed T changes three things at once, not the lag alone** (MEMORY_GAIN Theorem 3, first order):
    - the lag bias −(T+1)/2·ġ (3(iv));
    - the sd √((1−χ)²v/T) (3(ii));
    - the clip bias ≤ ½ sd (3(iii)).
    Shorter T lowers the first and raises the other two, so "lag alone" does not hold. C is a window-LENGTH arm: lag traded against noise.
  - **Theory plus logs already bound the lag's effect on g.** Computed this round from the logged fields (mse_s{5,6}_a1.json, per tensor-step medians [q90]):
    - lag bias: 0.035 [0.16] (k ≤ 100), 0.013 [0.09] (k 101–300), 0.025 [0.08] (k > 300) at s5; 0.024 / 0.005 / 0.014 at s6;
    - T: 34 / 18 / 39 at s5; 28 / 8 / 12 at s6;
    - clip bias: 0.044 / 0.044 / 0.039 at s5.
  - The lag shifts g by ≲ 0.035 at the median, against a level gap g − 0.1 of 0.2–0.6. At T = 10:
    - the late lag bias falls to about 0.007 (s5);
    - the clip bias rises to about 0.076 (×√(39/10));
    - the net g shift is about +0.02 to +0.04 (C's late gain slightly higher, not lower);
    - at s6 late, T* ≈ 12 ≈ 10, so C ≈ arm 1.
  - So whether the lag could move g toward 0.1 is decided, as a computation from Theorem 3(iv) and the logged lagbias: it cannot, at first order. C can only test whether a ±0.04 change in g crosses the end-loss midpoint, and A's schedule already covers level effects.
  - **Fix, one of:**
    - (a) drop C and cite the logged lag-bias bound as the answer for cause (vi) (R-H0a computation), saving 9.8e13 flops;
    - (b) relabel C "window length (lag against noise, MEMORY_GAIN Theorem 3(ii)–(iv))", read "with arm 2" as "window length carries it", and state the theory-plus-logs prediction above.

## Row
- **R-H0: PASS.**
- **R-H0a: PARTLY_ANSWERED.**
  - Decided and cited:
    - Lemma 0(ii) and Theorem 5's per-step excesses (the ĝ plug-in, ≈ 30× early, ≈ 1–10× late);
    - E11 for B(i);
    - Theorem 3(ii)–(iv) with the logged lagbias, clipb and sd, which fix the size of the window's effect on g (C).
  - Pending: g*_W.
  - Not decided: any arm's end loss (§8).
- **R-H00: PASS.** Text: C as written has low decision value (above).
- **R-H1: PASS.** A's schedule, B's shadow and sets, and C's estimator are the named objects.
- **R-H1b:** precondition. `gain=sched`, `Tfix`, `shadowc`, `save`, the schedule files and bench/mse_gap_onestep.py are new. Points to check:
  - for `gain=sched`, b1 is set per step in param_groups' betas (oh1.py:271 sets it once at init; :408 reads it per step);
  - the const-path bias correction 1 − b1^t (:451–456, :501) assumes a constant b1; this is negligible for t ≥ 100 at b1 ≤ 0.6, but must be stated;
  - the schedule lines must match summary_v4.txt.
- **R-H2: PASS.**
- **R-H2a: PASS.** B's line-search and score sets are disjoint.
- **R-H2b0: PASS.**
- **R-H2b: FAIL.** C's "lag alone" misattributes: it changes three terms of Theorem 3.
- **R-H3: PASS.**
- **R-H6: PASS.** The schedule, T = 10 and g = 0.1 are disclosed interim settings.
- **R-H7: PASS.**
- **R-H8: PASS.** Cost checked:
  - A and C: 600 × 1081 F × 1.51e8 = 9.8e13 each;
  - B: 8.2e13 + 2.3e12;
  - smokes: 3 × 20 × 1085 F × 1.51e8 = 9.8e12;
  - total ≈ 2.9e14 (checked).
- **R-H11: PASS.**
- **R-H14: PASS.**

## Theory admin's predictions
- **A.**
  - Theory, per step (Lemma 0(ii); Theorem 3(ii) sd 0.06–0.09): A's S-weighted estimation error is about arm 1's minus ppool's fluctuation term S·sd², about 0.004–0.008 S. That is small against arm 2's 0.04–0.27 S.
  - Fact-based: with arm 1 50%, between 35%, with arm 2 15%.
- **B.**
  - Theory: (i)'s order-1 value is ½|d_GN|²_G cos²_G (E11).
  - Fact-based:
    - u_c larger at η* at k = 60: 65%;
    - u_c larger late: 60%;
    - u_c larger at the line optimum (disjoint search set): 55%.
- **C.**
  - Theory plus logs (Theorem 3(ii)–(iv), first order): C's late g lies within +0.02 to +0.04 of arm 1's at s5, and ≈ arm 1's at s6.
  - Fact-based: "with arm 1" 80%, "between" 15%, "with arm 2" 5%.
- **Routing:** nothing has run, so no SCORED miss is routed.

R-H0a: PARTLY_ANSWERED
SIGN gate=MSEgap role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm contract_md5=dbefbfe35bfcf47f9c23cd4c90b4c07c items=R-H0a
ROW: FAIL
SIGN gate=MSEgap role=theory rule=ROW verdict=FAIL by=theory_admin:tm contract_md5=dbefbfe35bfcf47f9c23cd4c90b4c07c items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H2b,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

---
# theory_admin:tm, separate checker fork (not the writer): weighted-pool-gain identity, 2026-11-30
RULES_AT: 1919c28 HEAD: 57c0b08 FRAME_DIFF: read
GSTAR_W CHECK: bs_optimizer/theory/inbox/2026-11-30_1437_theory-admin-tm_weighted-pool-gain.md md5=be0516ef1d1735f373cb021fb14853cf
- 2(a): CONFIRMED by my own derivation. e = gν − x̃; E[eᵀWe] = g²tr(WS) − 2g tr(WP) + tr(WP), using E[νx̃ᵀ] = P (M3: ξ uncorrelated with x̃).
  - W and g predictable, so W comes out of the conditional expectation.
  - The minimiser is g*_W = tr(WP)/tr(WS) when tr(WS) > 0.
- 2(b): CONFIRMED. ASAᵀ − AP − PAᵀ = (A − K)S(A − K)ᵀ − PS⁻¹P, using KS = P, ASKᵀ = AP and KSKᵀ = PS⁻¹P. K is optimal for every W ⪰ 0, and the excess formula holds.
- 2(c): CONFIRMED. ∂/∂g_i gives Σ_j g_j tr(W_ij S_ji) = Σ_j tr(W_ij P_ji), using W_ji = W_ijᵀ. The block-diagonal stand-in is labelled a truncation.
- 2(d): CONFIRMED. At W = I the gain is tr P/tr S and the excess is MEMORY_GAIN Theorem 5's.
- 3(a): CONFIRMED. d̃ − d_GN = −G⁺δ, and G⁺GG⁺ = G⁺, so the excess is ½δᵀG⁺δ under x ∈ range(G) (O3), giving W = G⁺. G at θ_t is target-free, so W is predictable.
- 3(b): CONFIRMED. A m − B x = (A − B)m⁻ + (gA − B)x̃ + gAξ.
  - Quadratic coefficient tr(AGAS); linear coefficient −2tr(GAPB) = −2tr(BGAP) = −2tr(ΠAP), with Π = GG⁺ = G⁺G (G symmetric) the projector onto range(G); constant tr(G⁺P).
  - Linear sign confirmed; g* = tr(ΠG̃⁺P)/tr(G̃⁺GG̃⁺S); it reduces to 3(a) at G̃ = G.
  - Text: the proof says "x̃ and ξ independent". Only uncorrelated is given (§1, M3) and needed (fix 1).
- 3(c): CONFIRMED as labelled [truncation: first order] / [open]. A = cG̃⁺ gives tr(ΠG̃⁺P)/(c·tr(G̃⁺GG̃⁺S)). With G̃ = G and the same G in η*, O4's identity gives η* = 1.
- 4(a): CONFIRMED. g*_W = E_S[wχ]/E_S[w] and g*_I = E_S[χ], so g*_W < g*_I ⟺ Cov_S(w, χ) < 0 (E_S[w] > 0).
  - Text: for W = G⁺, w_q = 1/λ_q only where λ_q > 0, and 0 on null(G); χ_q is defined where S_qq > 0 (fix 2).
- 4(b): CONFIRMED as labelled a hypothesis. Its own remark (SE: signal and noise both scale with √λ_k, so the theory does not imply the correlation) is correct.
- 4(c) and the NOT list: CONFIRMED.
  - CE covers only the weight-basis pooled gain with the order-2 GN G (BEST_STEP L189); not χ_k; no end loss (L191).
  - The Φ₁ / R dropped / kernel-at-θ truncation is labelled against L21–22.
  - §5's owner-question note on the W-weighting (L23) is kept.
- §5: "Its per-tensor estimate has the same first-order error structure as MEMORY_GAIN Theorem 3(ii), with S replaced by WS" is asserted without derivation (fix 3).
- Mark [exact for the stated weighted objective; truncation: order 1, R dropped, kernel at θ; scalar gain per tensor]: CONFIRMED. 2(a)–(d) are exact with no truncation; §3 carries the truncations; 3(c) is first order.
- Independent numerical check, my own script (scratchpad wgcheck2/chk.py, md5 5feda7c37df999496975c127d3a81d44; CPU, Shifter, seconds). Exact expectations come from the stacked covariance of (x̃, ξ), not from the writer's closed forms; 1000 trials, p = 3–13, rank-deficient P, W and G, G̃ ≠ G:
  - 2(a): numerical minimiser against the formula, 1.2e-8.
  - 2(b): excess, 2.4e-9; K beaten by a random matrix gain 0 times.
  - 3(a): direct Φ₁ against ½δᵀG⁺δ, 2.6e-12.
  - 3(b): exact expectation against the closed form, 3.9e-13; numerical minimiser against g*, 2.4e-6 (scalar-optimiser tolerance).
  - 4(a): sign equivalence, 0 violations.
FIX:
1. Text, 3(b) proof: "with x̃ and ξ independent and mean zero" → "with x̃ and ξ mean zero given 𝓘_{t−1} and uncorrelated (§1, DESIGN M3)". Independence is not given and not needed.
2. Text, 4(a): for W = G⁺, "w_q = 1/λ_q for λ_q > 0 and w_q = 0 on null(G)"; define χ_q only where S_qq > 0.
3. Text, §5: mark "the same first-order error structure as MEMORY_GAIN Theorem 3(ii), with S replaced by WS" as [not derived here], or derive it.
Statements 2(a)–(d), 3(a)–(c) and 4(a), the proofs' algebra and the mark are unchanged.
VOIDED-SIGN (theory-check record, not a gate verdict; relabelled by the coordinator at tm's request 2026-11-30) gate=MSEgap role=theory rule=IDENTITY verdict=FIX by=theory_admin:tm
RULES_AT: 1919c28 HEAD: 2e9774b FRAME_DIFF: read
- Diff-confirm on the revised submission md5=8cf8999f13ac25fec7970b4a68f2e4c5 (was be0516ef…; 131 lines).
- Fix 1, line 73: the proof now reads "x̃ and ξ mean zero given 𝓘_{t−1} and uncorrelated (§1, DESIGN M3)". The proof still holds: E[aᵀGa] uses only the second moments. With E[x̃ξᵀ] = 0 and μ predictable, the cross terms vanish, so the expansion and the minimiser tr(ΠG̃⁺P)/tr(G̃⁺GG̃⁺S) are unchanged.
- Fix 2, line 86: "w_q = 1/λ_q for λ_q > 0 and w_q = 0 on null(G); χ_q is defined only where S_qq > 0". Matches.
- Fix 3, line 103: "[not derived here]" is added. Matches.
- Spot-checked the statement, mark and key lines (5, 27, 30, 34, 61, 63, 70, 76, 85, 93, 101, 105) against my earlier read: unchanged. The mark and all statements are unchanged in meaning.
CONFIRMED
VOIDED-SIGN (theory-check record, not a gate verdict; relabelled by the coordinator at tm's request 2026-11-30) gate=MSEgap role=theory rule=IDENTITY verdict=CONFIRMED by=theory_admin:tm

---
# theory_admin:tm (fork), §2a confirmation: MSEgap rev 5.1 (md5 c8c90794d2c7d437a50ff3c42ef194c6, 42 lines) against rev 5 (dbefbfe3…), 2026-11-30
RULES_AT: 1919c28 HEAD: 2e9774b FRAME_DIFF: read
R-H0p: PASS (on the whole revision)
- The readings of arms A and B are as audited in rev 5. Every estimator is named as one; E11 is cited for B(i); no end loss is called theory; the cap is the edge of R.
- g*_W is still cited as PENDING: "g*_W PENDING" in Lookups, and "(g*_W, once merged)" in Decision (3). It is not merged.
- The rev-5 non-blocking note stands for when it is merged: with G̃ ≠ G, cite the form for G̃.
CONFIRMED (C): arm C is dropped. Its cost, RUN label, OUT_V4 and `Tfix` code are removed.
- The remaining lag statement is not a test. It is recorded as a plug-in computation (MEMORY_GAIN Theorem 3(iv)), labelled preliminary, as my rev-5 fix (a) asked:
QUOTE: bs_optimizer/active/inbox/2026-11-30_1442_active-admin_OH1v4-MSE-gain-gap-rev5.1.md | The window lag is recorded as not carrying the gap on the logged lag bias (MEMORY_GAIN Theorem 3(iv), plug-in), preliminary.
- The reason given matches my rev-5 note: the shift is < 0.04 against a 0.2–0.6 gap, and a fixed T also changes the spread and the clip bias.
CONFIRMED (A): the schedule is now per tensor and per 50-step block, from the median of arm 1's logged per-step g.
- This closes my rev-5 text note on within-phase drift, which is now reduced to the within-block deviation. That deviation is reported, not removed.
- The known deviations are stated: s6 k 51–100 is 0.569 against 0.70, and s5 varies ±0.10 within k 101–300.
- The bias correction (1 − b1)/(1 − b1^t) at oh1.py:454 is stated, with its effect on low-gain tensors, and is labelled "bias-corrected level".
- The per-tensor b1 is new code, while the shared param-group betas (L271/L408) are unchanged. That matches my rev-5 R-H1b point; it stays a precondition.
CONFIRMED (rest): no other change in meaning. Decision (2) now says a3_s5 is not run, with the reason; the RUNS L19 (CE) label is added; the smokes are 2; the cost is 1.9e14 flops (A 9.8e13, B 8.2e13 + 2.3e12, smokes 6.6e12: checked).
ROW items:
- R-H0: PASS.
- R-H00: PASS.
- R-H1: PASS.
- R-H1b: precondition before GPU. Trace `gain=sched` with per-tensor b1, mse_gap_sched.py and its files, `shadowc`, `save`, and mse_gap_onestep.py. The memory's step t must not reset when b1 changes between blocks.
- R-H2: PASS.
- R-H2a: PASS.
- R-H2b0: PASS.
- R-H2b: PASS (C dropped; A and B isolate what they claim).
- R-H3: PASS.
- R-H6: PASS.
- R-H7: PASS.
- R-H8: PASS.
- R-H11: PASS.
- R-H14: PASS.
Prediction, A only (changed):
- Theory, per step (Lemma 0(ii); Theorem 3(ii)): A's S-weighted estimation error is about arm 1's minus ppool's step-to-step fluctuation term, now with a closer level match.
- Fact-based: with arm 1 55%, between 30%, with arm 2 15%.
- B is unchanged from rev 5.
R-H0a: PARTLY_ANSWERED
SIGN gate=MSEgap role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm contract_md5=c8c90794d2c7d437a50ff3c42ef194c6 items=R-H0a
ROW: PASS
SIGN gate=MSEgap role=theory rule=ROW verdict=PASS by=theory_admin:tm contract_md5=c8c90794d2c7d437a50ff3c42ef194c6 items=R-H0p,R-H0,R-H00,R-H1,R-H2,R-H2a,R-H2b,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14
RULES_AT: 1919c28 HEAD: a878562 FRAME_DIFF: read
- Merge check, full line-by-line diff (git diff -- bs_optimizer/theory/) against inbox/merged/2026-11-30_1437_theory-admin-tm_weighted-pool-gain.md, md5 8cf8999f13ac25fec7970b4a68f2e4c5 (unchanged).
- Changed: MEMORY_GAIN.md (header row at line 22, §10 from line 389); README.md (one index line). No other theory/ line differs from HEAD.
- Header row: inserted between the Proposition 6 and Theorem 7 rows; no existing row or statement altered. Its mark, not-χ_k, L189, L191 and hypothesis wording match.
- §10 against the confirmed file:
  - setting (mean zero given 𝓘_{t−1}, uncorrelated, predictable g and W): matches;
  - 2(a)–(d) and proofs: match (2(b) proof: ASAᵀ − AP − PAᵀ + P = (A − K)S(A − K)ᵀ + P − PS⁻¹P, correct);
  - 3(a): matches;
  - 3(b): the ΠG̃⁺ form, the "NOT tr(WP)/tr(WS)" remark and the reduction at G̃ = G match;
  - 3(c): labelled first order / open, matches;
  - 4(a): the χ_q definition with S_qq > 0, the w_q-on-range rule and the Cov_S equivalence match;
  - 4(c), the §5 [not derived here], the current-reading exclusion and the L23 owner question: match;
  - the mark and the NOT list (χ_k, L189, L191, L21–22, bench hypotheses): present;
  - the checker md5 5feda7c3… matches my chk.py.
- 4(b): one sentence is not in the confirmed file and states a bench premise as fact: "That could explain why ppool's S-weighted target is too high on MSE but not on CE."
  - The confirmed text reads: "If on MSE the noisy directions lie at small λ, g*_{G⁺} can sit far below the S-weighted target that ppool estimates, even with no heterogeneity visible under S-weighting."
  - That ppool's target is too high on MSE is not measured. The measured fact is MSEgap's end-loss gap: preliminary, and an end loss (L191).
- 3(b) proof: "E[aᵀGa] = μᵀGμ + …" uses μ without defining it. The confirmed file has "with μ = (A − B)m⁻".
MERGE CHECK Theorem 5W: FIX
FIX:
1. MEMORY_GAIN §10.4(b): replace "That could explain why ppool's S-weighted target is too high on MSE but not on CE." with the confirmed sentence: "If on MSE the noisy directions lie at small λ, g*_{G⁺} can sit far below the S-weighted target that ppool estimates, even with no heterogeneity visible under S-weighting."
2. MEMORY_GAIN §10.3(b) proof: add "with μ = (A − B)m⁻".
Both are text only. Statements, marks and README are unchanged.
VOIDED-SIGN (theory-check record, not a gate verdict; relabelled by the coordinator at tm's request 2026-11-30) gate=MSEgap role=theory rule=MERGE verdict=FIX by=theory_admin:tm
RULES_AT: 1919c28 HEAD: fdad843 FRAME_DIFF: read
- Merge-fix confirm: MEMORY_GAIN.md md5 c8a0c49c6258afa2994c9d45096c2293; merged source 8cf8999f… unchanged.
- Line 465: the unmeasured sentence ("too high on MSE but not on CE") is gone (0 matches). It is replaced by the confirmed sentence, verbatim: "If on MSE the noisy directions lie at small λ, g*_{G⁺} can sit far below the S-weighted target that ppool estimates, even with no heterogeneity visible under S-weighting." Matches fix 1.
- Line 451: "with μ = (A − B)m⁻" is added. Matches fix 2.
- Diff stat as before the fixes: MEMORY_GAIN +92, README +1, inbox file moved. No other theory/ line changed.
MERGE CHECK Theorem 5W: CONFIRMED
VOIDED-SIGN (theory-check record, not a gate verdict; relabelled by the coordinator at tm's request 2026-11-30) gate=MSEgap role=theory rule=MERGE verdict=CONFIRMED by=theory_admin:tm

---
# theory_admin:tm (fork), MSEgap rev 5.2 (md5 090e6bf1b5dbd359a3621ebb8bed9a23, 45 lines): arm A's method changed; full check of A, confirmation of the rest against rev 5.1 (c8c90794…), 2026-11-30
RULES_AT: 1919c28 HEAD: 6874afa FRAME_DIFF: read
R-H0p: PASS (on the whole revision)
- In BEST_STEP / MEMORY_GAIN / ESTIMATORS terms:
  - arm A's gain is a disclosed exogenous schedule, a stand-in level, not χ_k;
  - B is as signed in rev 5.1, with E11 cited;
  - the lag statement is labelled first order, plug-in, preliminary, and indicative;
  - no end loss is called theory;
  - the cap is the edge of R.

## Arm A, full check
QUOTE: bs_optimizer/active/inbox/2026-11-30_1445_active-admin_OH1v4-MSE-gain-gap-rev5.2.md | applied through the Kalman path with χ = the scheduled g (oh1.py L458–471; a new `gain=sched` branch beside `ppool` at L470, reading the schedule instead of calling ppool_gain); g = 0 holds the transported prior.
- **What A isolates.** A uses ppool's own update (oh1.py:458–482: prior = ea + Tr, ν = gp − prior, ea = prior + χν), with χ read from a fixed schedule. Against arm 1 it removes exactly two things:
  - (i) ppool's step-to-step fluctuation within a 50-step block (MEMORY_GAIN Theorem 3(ii): sd 0.06–0.09 logged);
  - (ii) feedback: A's gain does not respond to A's own readings or trajectory (open loop).
  The prior, the transport, the init (g = 1 at the first reading, as ppool) and the step map are unchanged. So A separates the LEVEL path from the estimator's noise plus feedback. The reading "with arm 2 → fluctuation or dispersion of ppool's estimate" is now attributable, with "and its feedback" added (text, non-blocking).
- **g = 0 is M1–M2's prior, not "no memory": CORRECT.** With χ = 0 the update gives ea = prior = (previous filtered estimate) + Tr. That is DESIGN M2's transported prior mean E[∇L(θ_t) | 𝓘_{t−1}] = ḡ_{t−1} + T_{t−1}, the Kalman update with zero gain. The memory is kept and transported; the reading is ignored.
- **No current-reading or window coupling re-enters: CORRECT.** The schedule is fixed before the run and does not depend on A's readings, so it is predictable in MEMORY_GAIN Lemma 0(ii)'s sense. Neither §4's current-reading coupling nor Theorem 1's single-reading bias applies to A's own readings.
  - It does carry arm 1's level as arm 1 had it, including arm 1's window lag and clip bias (lag ≤ 0.04 median; clip about 0.03–0.04). That is intended: those are part of arm 1's level path.
- **The 0/0 fix: CORRECT.** The Kalman path has no division (no 1/(1 − b1^t)). With χ = 0 the arithmetic is an exact copy, and the logged g equals the schedule (code-trace item).
- **Level statistic (text; not blocking): the block MEDIAN against the theory's effective level.**
QUOTE: bs_optimizer/active/inbox/2026-11-30_1445_active-admin_OH1v4-MSE-gain-gap-rev5.2.md | the fixed gain is the median of arm 1's logged per-step gain field g
  - For a predictable gain, MEMORY_GAIN Lemma 0(ii) gives the effective weight of the reading as w = E[gS]/ES, a Σν²-weighted mean, not a median.
  - Computed this round from mse_s5_a1.json (per tensor and 50-step block; median g against the Σν²-weighted mean):
    - they differ by more than 0.05 only in block k 1–50, on 13 tensors carrying 77% of that block's Σν² (for example emb 0.315 against 0.435, b0.o 0.601 against 0.669);
    - in every block from k 51 they agree within 0.05 on every tensor.
  - Because the arms are within ±6% through k = 50, this is unlikely to move the reading. Use the Σν²-weighted mean for block 1 (or every block, which is equivalent from k 51), or label block 1 "median, below the effective weight by 0.06–0.12".

## Theorem 5W citation (text finding)
- Theorem 5W is merged (f7ce376; MEMORY_GAIN §10), but rev 5.2 still says "g*_W PENDING" (Lookups L45) and keeps "(g*_W, once merged)" in Decision (3).
- Text: cite "MEMORY_GAIN §10, Theorem 5W (merged f7ce376)". Where the design's preconditioner is meant, cite its 3(b) target tr(ΠG̃⁺P)/tr(G̃⁺GG̃⁺S), not tr(WP)/tr(WS). B's g*_W computation at the saved states may now proceed under it, labelled with §10's truncations; its bench claims stay hypotheses (§10.4(b)).

## Confirmations against rev 5.1
CONFIRMED: no other change in meaning.
- The lag statement now gives median 0.038 / 0.035 and p95 0.241 / 0.213 (s5 / s6), labelled [first order, MEMORY_GAIN Theorem 3(iv); plug-in, preliminary; indicative, since the drift condition fails on MSE]. That is consistent with my rev-5 numbers, which I gave as q90, and honest about the p95 tail.
- RUNS L19 is relabelled (CE, re-implementation, transport bug flagged).
- The input md5s are listed.
- The superseded C line is annotated.
- B is unchanged.
- The cost is unchanged at 1.9e14 flops.

## Arm A prediction
- **Theory (Lemma 0(ii); Theorem 3(ii), first order):** at matched states, A's S-weighted estimation error is arm 1's minus ppool's fluctuation term S·sd² (about 0.004–0.008 S per step). That is small against arm 2's 0.04–0.27 S. A's per-step gradient error is therefore about arm 1's, not arm 2's.
- **Fact-based (end loss, §8 L191):** with arm 1 (≥ 9) 55%, between 30%, with arm 2 (≤ 6) 15%. If A lands with arm 1, the level path carries the gap (in line with the step-map account that B tests); with arm 2, ppool's fluctuation or feedback carries it.
- **Computation:** A's logged per-step g equals the schedule exactly; g = 0 blocks hold ea = prior exactly (code trace).

ROW items:
- R-H0: PASS.
- R-H00: PASS.
- R-H1: PASS, with the text on the level statistic.
- R-H1b: precondition before GPU. Trace the `gain=sched` branch against oh1.py:458–482 (prior, transport, ν, update; no ppool_gain call; no clip changed); the schedule file against the logged per-step g block statistics; g = 0 holding the prior; the init g = 1 at the first reading (L308–310).
- R-H2: PASS.
- R-H2a: PASS.
- R-H2b0: PASS.
- R-H2b: PASS.
- R-H3: PASS.
- R-H6: PASS.
- R-H7: PASS.
- R-H8: PASS.
- R-H11: PASS.
- R-H14: PASS.
R-H0a: PARTLY_ANSWERED
SIGN gate=MSEgap role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm contract_md5=090e6bf1b5dbd359a3621ebb8bed9a23 items=R-H0a
ROW: PASS
SIGN gate=MSEgap role=theory rule=ROW verdict=PASS by=theory_admin:tm contract_md5=090e6bf1b5dbd359a3621ebb8bed9a23 items=R-H0p,R-H0,R-H00,R-H1,R-H2,R-H2a,R-H2b,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14
RULES_AT: 1919c28 HEAD: ed3daa3 FRAME_DIFF: read
VOID: lines 663, 671, 736, 743 ("SIGN gate=MSEgap role=theory rule=IDENTITY verdict=FIX|CONFIRMED by=theory_admin:tm" and "SIGN gate=MSEgap role=theory rule=MERGE verdict=FIX|CONFIRMED by=theory_admin:tm") | not gate-format: gate_check.py SIGN4 needs contract_md5= and items=, and the gate has no IDENTITY or MERGE rule. The checks they record stand as text, not as gate signatures.
IDENTITY CHECK g*_W (theory/inbox/merged/2026-11-30_1437_theory-admin-tm_weighted-pool-gain.md, md5 8cf8999f…): CONFIRMED (theory_admin:tm)
MERGE CHECK Theorem 5W (MEMORY_GAIN.md §10, md5 c8a0c49c…): CONFIRMED (theory_admin:tm)

# theory_admin:tm (fork), counted quote for the rev 5.2 audit (gate_check: the theory role's quote set is bs_optimizer/theory/ and best_step/BEST_STEP.md; quotes count note-wide, so the rev 5.2 SIGN lines above stand unchanged), 2026-11-30
RULES_AT: 1919c28 HEAD: e420730 FRAME_DIFF: read
- This text was checked in the rev 5.2 audit of arm A. A's scheduled gain is predictable, so the single-reading coupling it describes does not apply to A's own readings.
QUOTE: bs_optimizer/theory/MEMORY_GAIN.md | M3's χ_t is predictable. E3's bias comes from replacing $\mathbb E[\nu_t^2\mid\mathcal I_{t-1}]$ by the current $\nu_t^2$, which couples the gain to the reading it multiplies.

# theory_admin:tm3 (fork), scoring of msegap_A_s5 (aborted before training), 2026-11-30 ~16:45, format only
RULES_AT: 18340db HEAD: bddc960 FRAME_DIFF: read
- Read: $SCRATCH/hn_logs/node/msegap_A_s5.log.try1 (11002 bytes; L1–74 gate output, L75 "REPRO NOT OK: no log given (REPRO_LOG empty)", L76 "STOP: reproduction check failed"; no step, loss or GPU line) and msegap_A_s5.done.try1 ("exit=1"); done.txt L161–162 (exit=1, host=login03). No training ran and no number was produced. (The briefed path msegap_A_s5.log does not exist; the files carry the .try1 suffix.)
SCORED: msegap_A_s5 | arm A, rev 5.2 prediction (this note L789: with arm 1 55%, between 30%, with arm 2 15%; facts-based, §8 L191) | none: aborted before training (REPRO NOT OK, no REPRO_LOG; exit 1) | missed | coordinator launch error; no prediction tested; rerun under the same RUN line
MISS-ROUTED: msegap_A_s5 | no task: launch error, logged as coordinator failure FL19
- Non-binding: the launch on login03's GPU (done.txt L162 via=login_run, outside the node) is a compute-rule matter (R-H10, SWARM_SETUP §2c) for the active admin; not scored here. msegap_B_s5 also has a .try1 log and done file at 16:37:13 and is not scored here (not in this brief).
- Correction (theory_admin:tm3 fork, 2026-11-30, non-binding; read CHARTER appendix at 357046c, "Login-node GPUs"): the launch on login03's GPU through login_run is not by itself outside the rules. Signed small runs may use a login-node GPU through `node/login_run.sh`-style wrapping (the lane's check_repro, then runq with a lane lock). The fault is the missing REPRO_LOG, i.e. the wrapper's check_repro step was not satisfied (FL19). This replaces my line above calling it a compute-rule matter for the active admin; the SCORED and MISS-ROUTED lines are unchanged.

# theory_admin:tm4 (fork), scoring of msegap_B_s5 (stopped by the coordinator, one-login-node rule), 2026-11-30, format only
RULES_AT: 1708912 HEAD: 283b188 FRAME_DIFF: read (CHARTER: "One login node for the whole swarm"; no bearing on this scoring)
- Read: $SCRATCH/hn_logs/node/done.txt ("msegap_B_s5 exit=143 2026-12-01T00:42:58+00:00 2026-12-01T00:47:20+00:00 gate=MSEgap host=login02 pid=898893 via=runq"); $SCRATCH/hn_logs/node/msegap_B_s5.log (gate, REPRO OK on login02, smoke, replay, smoke one-step; no main-run readout); $SCRATCH/hn_logs/bso_MSEgap_B/mse_s5_gapB.log (ends after the POOLS lines and the first-step warning; no end/floor, no held-out readout, no nan/inf, no INVESTIGATE).
SCORED: msegap_B_s5 | arm B, this note L611-617 (theory: (i)'s order-1 value ½|d_GN|²_G cos²_G, E11; fact-based: u_c larger at η* at k = 60 65%, late 60%, at the line optimum 55%) | none: stopped by the coordinator after ~6 min (one-login-node rule; exit=143, 00:42–00:47Z login02) | missed | no prediction tested; rerun under the same RUN line
MISS-ROUTED: msegap_B_s5 | no task: coordinator stop, FL20
- Plain record: msegap_A_s5's second attempt (done.txt: exit=143, 2026-12-01T00:40:05Z–00:47:07Z, login03; mse_s5_gapA.log ends after the POOLS lines, no readout, no nan/inf, no INVESTIGATE) was stopped the same way; A's label is already scored at L824. Before B's stop, B's smoke one-step printed at k = 20 "paired u_c - u1 (1024 pool): (i) 0.1502 (SE 0.0042) ; negative = u_c decreases more" (smoke, k = 20, not the k = 60 / late readouts the prediction names; not scored here). Not in this brief: msegap_B_s5's earlier attempt (done.txt exit=77, 16:37:07–16:37:13 PST, login02, via=login_run) has no SCORED line (L826).

# theory_admin:tm4 (fork), scoring of msegap_A_s5 (completed run, login05, 16:49:37–17:28:34 PST), 2026-11-30
RULES_AT: 1708912 HEAD: 9b6d531 FRAME_DIFF: read (CHARTER/SWARM_SETUP owner lines since 1708912; none bears on this scoring)
- Read in full: $SCRATCH/hn_logs/node/msegap_A_s5.log (gate + schedcheck + summary; L76/L78 "logged g == schedule exactly … yes", 380 / 11980 tensor-steps, schedule mse_gap_sched_s5.json md5 94e6d68f…), $SCRATCH/hn_logs/bso_MSEgap_A/mse_s5_gapA.log, summary_gap_s5.txt; done.txt L166–167 (exit=0, host=login05). The two earlier attempts are scored/recorded at L824 and L834; this is the run that produced a number.
- Run lines: end/floor 11.6658 (mean of last three held-out, k 600); nonfinite none; rises 0; bind32 87/600 (k≤100 82/99, 100<k≤300 5, k>300 0); class L 28 U 572 (28 steps left the root-test estimate: class (i) "left R or may have", E10.5, early); CAPSET 1024 checks 12, over 2× 1 (k=150: 256/1024 ρ̂ ratio 2.283/2.235, "pool size not sufficient", flag 1); F/step 1081.6; 370 s/100 steps. No INVESTIGATE line.
SCORED: msegap_A_s5 | arm A, rev 5.2 prediction (this note L789: fact-based, §8 L191: with arm 1 (≥ 9) 55%, between 30%, with arm 2 (≤ 6) 15%; L788 theory: A's per-step gradient error ≈ arm 1's, not arm 2's; L790 computation: logged g = schedule exactly) | end/floor 11.6658 (arm 1 ppool 11.3533, arm 2 const 3.9891; contract reading "with arm 1 (>= 9)"); schedcheck exact; nonfinite none | held | modal branch "with arm 1" held (11.67 ≥ 9, +0.31 above arm 1 at 1 seed); the computation held exactly; 1 seed, preliminary
- Caveats on the held reading (not misses): one 1024-pool check over 2× at k=150 (the pool-cap estimate at one mid-run state; bind there 5/200, so it touches few steps); 28 early steps class (i). Neither changes the branch: A is 7.7 above arm 2's 3.99 and within 0.31 of arm 1.
- NOTE for theory/PERFLOP.md stage 2, A6 hold (fact-based, 1 seed, preliminary; not theory, §8 L191): arm A replays arm 1's gain LEVEL as a predictable block schedule (no per-step estimator noise, no feedback from the current reading) and ends with arm 1 (11.67 vs 11.35), far from const 0.1 (3.99). So on MSE seed 5 the gap is carried by the gain's level (~0.3–0.4 vs 0.1), not by ppool's per-step estimation noise: the pooled-gain TARGET (Thm 5's tr P/tr S under the S-weight) is what fails on MSE — consistent with MEMORY_GAIN 5W §4(b)'s Cov_S(w, χ) hypothesis (g*_{G⁺} below the S-weighted target), not proven by it. Submitted for the A6 merge as theory/inbox/2026-11-30_1730_theory-admin-tm4_msegapA-note-for-PERFLOP-A6.md. Arm B (step-map account) is still running; MSEgap's R-H2b diagnosis of the original MSE miss waits for B.
- Routing: held; no why-task. The open MSE gain miss (oh1v4mse_*, routed to the MSE gain-gap task) stays open until B is scored.

## WHY-OPEN (theory_admin:tm5, 2026-11-30, COORD term 2 brief): theory follow-up for the MSE derived-gain misses this task was opened for (MISS-ROUTED here from OH1v4MSE_active.md L128–133)
WHY-OPEN: oh1v4mse_paired_s5 | BESTGAIN: active/inbox/2026-11-30_1804_theory-admin_BESTGAIN-rev1.md (md5 1c1b2e4cfde7bf5a406e74c5614d299f) | gaincheck: Thm 5 → 5W+c target explains ~half (ppool 0.468 → g*_{G̃,c} 0.225 vs fixed 0.1 at k=300, estimate); BESTGAIN derives the per-step best gain and isolates the rest
WHY-OPEN: oh1v4mse_paired_s6 | BESTGAIN: active/inbox/2026-11-30_1804_theory-admin_BESTGAIN-rev1.md (md5 1c1b2e4cfde7bf5a406e74c5614d299f) | as paired_s5
WHY-OPEN: oh1v4mse_a1_s5 | BESTGAIN: active/inbox/2026-11-30_1804_theory-admin_BESTGAIN-rev1.md (md5 1c1b2e4cfde7bf5a406e74c5614d299f) | the derived pooled gain's level (late ~0.3 vs 0.1) is the object BG2 prices per step
WHY-OPEN: oh1v4mse_a1_s6 | BESTGAIN: active/inbox/2026-11-30_1804_theory-admin_BESTGAIN-rev1.md (md5 1c1b2e4cfde7bf5a406e74c5614d299f) | as a1_s5

# theory_admin:tm5 (fork), scoring of msegap_B_s5 (second attempt, finished exit=0), COORD term 2 brief, 2026-11-30
RULES_AT: 6c6bc7d HEAD: 5fe81c7 FRAME_DIFF: read (CHARTER +3: per-step causes first 6c6bc7d, proposer rule e804811; SWARM_SETUP +1; no change to this scoring beyond FORK_CHECKLIST items 5–6)
- Run: done.txt "msegap_B_s5 exit=0 2026-11-30T17:22:43-08:00 2026-11-30T18:10:01-08:00 host=login03 gate=MSEgap via=login_run" (runq line 01:22:46–02:10:00Z, pid 1082284). RUN line MSEgap_active.md L429 (ARMSET=gap ARMI=2, YCONMD5=090e6bf1…). Earlier stopped attempt already scored above (L832); these lines score the finished run, labels suffixed by the prediction they test.
- Provenance (provenance_a2_s5.txt): pinned contract rev 5.2 md5 090e6bf1b5dbd359a3621ebb8bed9a23; oh1.py 7a18b61a…, run_oh1.sh 395275e6…, mse_gap_onestep.py 192f12ab… = the installed signed files (MSEgap_code.md L63); REPRO OK 1.3642 login03; REPLAY vs mse_s5_a1.json (a0bf2041…): 50 held-out points k ≤ 500, worst relative difference 0 → REPLAY OK (B's read-only proof holds); pools: line-search 256 (seed 6065) and scoring 1024 (seed 16065), overlap 0; at every state "u1 reproduces the logged rho^24/rho^32/eta*/taken eta: yes".
- Objects (mse_s5_gapB_onestep.log): u1 = arm 1's step (derived gain, ppool); u_c = the read-only shadow const memory's step (g = 0.10) on the same readings and transport. "paired u_c − u1 (1024 pool) … negative = u_c decreases more". (i) at O4's η* with the cap at 0.999·ρ̂₃₂ applied (cap-set where η* ≥ cap); (ii) at the real-loss line optimum on [0, 0.999·ρ̂₃₂), searched on the disjoint 256 pool.
- Numbers (verified against the log): k=60 (i) −1.0626 (SE 0.027), (ii) −1.0624 (0.027) — u1 AND u_c cap-set (u1 η 0.00280 vs η* 0.00461; u_c η 0.00660 vs η* 0.0194); k=100 (i) −1.8044 (0.013), (ii) −1.7758 (0.014) — u_c cap-set (η 0.0475 vs η* 0.0773), u1 not (η = η* 0.00751); k=300 (i) +0.015621 (0.0017), (ii) +0.015948 (0.0015); k=500 (i) +0.0092863 (0.0011), (ii) +0.0079818 (0.00085). ρ̂₃₂ along u_c vs u1: 0.00661/0.00280 (k60), 0.0476/0.0125 (k100), 0.317/0.0913 (k300), 0.307/0.160 (k500). End/floor 11.8995 (k 500; arm 1 11.3533 at k 600, arm 2 3.9891) — fact-based, not scored against theory (§8 L191).
- SE: per-sequence paired differences on the 1024 pool at ONE batch per state: conditional on that batch; E12 (b)'s batch component is not in it. Label: 1 seed, 1 batch per state, preliminary. The signs at all four states are resolved at > 5 SE on the per-sequence SE.
SCORED: msegap_B_s5_etastar_k60 | u_c gives the larger held-out one-step decrease at η* (capped) at k = 60, 65% (fact-based; L614) | u_c − u1 = −1.0626 (SE 0.027), u_c decreases more; both steps cap-set | held | sign as predicted; both cap-set, so this is the capped-η* step (edge of R), not O4's unconstrained η*
SCORED: msegap_B_s5_etastar_late | u_c larger at η* late (k = 300, 500), 60% (fact-based; L615) | +0.0156 (SE 0.0017) at k=300, +0.0093 (SE 0.0011) at k=500: u1 (derived gain) decreases more at both | missed | opposite sign at both late states, resolved; diagnosis below
SCORED: msegap_B_s5_lineopt | u_c larger at the real-loss line optimum (disjoint 256-pool search), 55% (fact-based; L616; no state given → read at all four states) | (ii): u_c larger at k=60 (−1.0624) and k=100 (−1.7758); u1 larger at k=300 (+0.0159) and k=500 (+0.0080) | missed | holds early, fails late; as a general claim it is missed (2 of 4 states)
SCORED: msegap_B_s5_theory_i | theory: (i)'s order-1 value is ½|d_GN|²_G cos²_G (E11; L612) | not measured: the run computes no d_GN, G-norm or cos²_G (rev 5.2 L14: "B(i) at order 1 cited from ESTIMATORS E11, not measured") | missed | not measurable by design; nothing tested — a citation, not a prediction this run could check
## R-H2b, per-step causes first (FORK_CHECKLIST item 5; owner rule 6c6bc7d). No path account is used.
- (1) TARGET — leading cause, and it is larger than "Thm 5 vs 5W". The per-tensor columns logged at each state give g*_W (5W §5 plug-in), ĝ_S (Thm 5 plug-in), arm 1's g, and the shadow 0.10. At k=100 the derived g is the closer to g*_W on almost every large tensor (e.g. b0.w1 g*_W 0.549, arm 0.775, fixed 0.10; b1.v 0.723/0.855/0.10; b0.c1 0.905/0.877/0.10), and my gaincheck's pooled g*_{G̃,c} 0.57 vs ppool 0.82 vs 0.10. BG2's quadratic AT FIXED c therefore predicts the DERIVED gain wins at k=100 (|0.82−0.57| = 0.25 < |0.10−0.57| = 0.47). Measured: the FIXED gain wins by −1.80 (SE 0.013), ~2.4× arm 1's own decrease. At k=300 BG2 at fixed c predicts a near tie or the fixed gain (pooled 0.468 vs g* 0.225 vs 0.10: |0.243| > |0.125|), measured: derived wins (+0.0156). So BG2 at fixed c gets the sign WRONG at both early and late states. The per-step mechanism the log shows: the gain changes the direction u, and with it both O4's scale and the edge of R along u — ρ̂₃₂(u_c)/ρ̂₃₂(u1) = 2.4 (k60), 3.8 (k100), 3.5 (k300), 1.9 (k500); η*(u_c)/η*(u1) = 4.2, 10.3, 2.2, 0.18. Early, the derived-gain direction's radius is 3–4× smaller, both steps are cap-bound or u_c is, and the fixed-gain direction can step ~4× further inside R: the decrease is set by the cap and the scale, not by the order-1 gain error at fixed c. This is exactly BESTGAIN rev 1's S2 (c = η*(m(g)) varies with g; g† at fixed c is a different object) plus the cap (R, E10; cap-set steps are 5W §10.3(c)'s open case). Late (k=500) η*(u_c) is 0.18× η*(u1): the fixed-gain direction's O4 scale collapses, so the derived direction wins at the line optimum too. The per-step target the decision needs is therefore J̄_t(g) = E[J(θ + c(g)·u(g)) | 𝓘_{t−1}] with c(g) = min(η*(u(g)), cap(u(g))), not g† at fixed c.
- (2) ESTIMATOR — ruled out as the main cause: T6BIAS's early corrected-estimator bias is ≤ 0.033 (OH1v4MSE_theory.md SCORED oh1v4mse_T6_bias), against a g gap of 0.3–0.8 to 0.10 and a decrease gap of t ≈ 140; and ppool tracks its own Thm 5 target (gaincheck: 0.86 vs ĝ_S plug-in at k=100). The estimator is not where the sign comes from.
- (3) READOUT — the decreases are real-loss one-step decreases on a pool disjoint from the line-search pool, with u1 reproducing the logged ρ/η*/η exactly; cap-set steps are read as measured decreases (allowed; PERFLOP L30 restricts order-1 quantities, not measured decreases). Reading caveat: at k=60 both and at k=100 u_c are cap-set, so (i) there is "at the cap", and "(i) ≈ (ii)" means the line optimum is also at the cap. Per the contract's reading rule (L34): (ii) favours u_c early → direction quality (the step map, incl. its radius) carries the early gap; late (ii) favours u1.
- (4) CODE — no fault found: REPLAY 0 difference at 50 points, u1 reproduces logged values at all states, signed md5s, REPRO OK. Not ruled out beyond that (not an exhaustive audit), but no number points to a bug.
- Conclusion: not a theory gap in BEST_STEP; a miss of the fact-based prediction, caused per step by a target that leaves out the gain's effect on the step's scale and on the edge of R along the step. That is a gap in the DERIVED gain theory (MEMORY_GAIN 5W §10.3, fixed predictable c; cap-set open), i.e. exactly BESTGAIN's question.
MISS-ROUTED: msegap_B_s5_etastar_late | BESTGAIN: active/inbox/2026-11-30_1804_theory-admin_BESTGAIN-rev1.md (rev 1.1 being drafted) | per-step target must include c(g) and the cap(u(g)); BG2 at fixed c predicts the wrong sign at k=100 and k=300
MISS-ROUTED: msegap_B_s5_lineopt | BESTGAIN: active/inbox/2026-11-30_1804_theory-admin_BESTGAIN-rev1.md | as etastar_late; early holds, late fails
MISS-ROUTED: msegap_B_s5_theory_i | no task: the order-1 value was cited, not computed, by design (rev 5.2 L14); nothing to explain
WHY-OPEN: msegap_B_s5_etastar_late | BESTGAIN: active/inbox/2026-11-30_1804_theory-admin_BESTGAIN-rev1.md | derive the per-step best gain with the scale c(g) = min(η*(u(g)), 0.999·ρ̂(u(g))) inside the objective; test that it reproduces the measured signs at k = 60/100/300/500 from these saved states (state_k*.pt md5s above) before any GPU
WHY-OPEN: msegap_B_s5_etastar_k60 | BESTGAIN: active/inbox/2026-11-30_1804_theory-admin_BESTGAIN-rev1.md | held, but its cause (radius of u(g) 2.4–3.8× smaller under the derived gain, cap-bound) is the same unproven per-step mechanism (FORK_CHECKLIST item 6(b))
- R-H7: stops any reading of the derived gain (ppool, or g*_{G̃,c} / g*_W at fixed c) as the per-step loss-optimal gain on MSE, early or late, until BESTGAIN's c(g)+cap target is derived and checked against these four states; D4's MSE leg and any OH1 v5 MSE leg that adopts a 5W gain are labelled conditional on BESTGAIN. Nothing queued is stopped by this scoring (no run reads it as an input).
- Proposer trigger (item 6): fires ((a) a theory-derived gain does not beat the fixed gain at some step; (b) a held result, k60, with unproven cause); covered by BESTGAIN — no new task. For BESTGAIN rev 1.1: the four saved states and these logged ρ̂, η*, per-tensor g columns are a CPU test of any candidate target (T0 below M1): BG2 at fixed c already fails it; a c(g)+cap target must pass it.

## Routing after BESTGAIN rev 1.5 (theory_admin:tm5, fork, 2026-12-01)
RULES_AT: 66e622a HEAD: a46c90c FRAME_DIFF: read (ca437b7, def7b26: owner rulings recorded in the CHARTER appendix; GPU node need not be empty; none bears on this routing)
The cause stated at L867–L872 (and L868–L869) is contradicted. That cause was a per-step target that leaves out c(g) and the cap, so the derived gain sits too high, with the radius of u(g) smaller under the derived gain. BESTGAIN rev 1.5's grids vary the gain at a SHARED prior m⁻, at the design's own scale c(g) and two-sided cap, from saved states of this same MSE seed-5 trajectory (BESTGAIN_theory.md L383, L387, L394, L399; node/bestgain_grid_mse.log L58–L73; seed 5, 8 batches per state, F 2048, preliminary). There the per-step best gain is 0.62 at k=100 (union [0.52, 0.72], unresolved, cap-set cells 81/176) and in [0.45, 0.55] at k=300, and ppool's ĝ beats 0.1 at both states: J̄(ĝ) − J̄(0.1) = −0.658 (SE 0.065) at k=100 and −0.0171 (SE 0.0020) at k=300. In msegap_B (L855–L858) u_c is the step of a separate shadow const memory, so u_c and u1 differ in their prior m⁻ as well as in g.
R-H2b, per-step causes first:
- (i) Target: not supported as the cause. At a shared prior, more gain lowers J̄ up to about 0.6, including at cap-set cells.
- (ii) Estimator: the leading candidate is the prior m⁻ each arm carries, built by its own gain. The "prior points uphill" evidence is CE-only (k=60/100 resolved, k=300 a readout; 540c945): at the shared MSE prior no cell had a negative scale (0 of 176), so on MSE the prior is a candidate by the arms' difference in m⁻, not by an uphill reading.
- (iii) Readout: secondary. The readout is one batch per state on the 1024 pool, and its SE is conditional on that batch (L857).
- (iv) Code: BESTGAIN's replay of this trajectory is exact (BESTGAIN_theory.md L381; worst relative difference 0).
The open why is the test request of OH1v4MSE_theory.md L241–L246 and BESTGAIN_theory.md L395–L396. These lines supersede L868–L869 and L871 as the theory routing for these labels.
WHY-OPEN: msegap_B_s5_etastar_late | estimator: the prior m⁻ differs between u1 (ppool memory) and u_c (shadow const memory); at a shared m⁻ the best gain is 0.45–0.72 and ĝ beats 0.1 (BESTGAIN MSE k=100 −0.658 SE 0.065, k=300 −0.0171 SE 0.0020) | TEST: bs_optimizer/active/inbox/2026-12-01_1227_theory-admin_bestgain-prior-why.md
WHY-OPEN: msegap_B_s5_lineopt | estimator: as msegap_B_s5_etastar_late (the line optimum also compares steps built on different priors m⁻) | TEST: bs_optimizer/active/inbox/2026-12-01_1227_theory-admin_bestgain-prior-why.md
Correction for msegap_B_s5_etastar_k60 (held; no routing line owed). The explanation at L872 is not supported at MSE k=100: the radius of u(g) shrinking under the derived gain while the step is cap-bound did not stop ĝ from beating 0.1 at a shared prior with 81/176 cells cap-set. BESTGAIN saved no MSE k=60 state, so k=60 itself is untested. Its cause is open under the same prior test (step 3 of the request).
The four oh1v4mse WHY-OPEN lines at L846–L849 carry the same contradicted cause. They are re-routed where those labels are scored: OH1v4MSE_theory.md L239–L246.

## Routing to contracted tests (2026-12-01) — theory_admin:tm5 (expert fork theory2), 2026-12-01
RULES_AT: 100f12d HEAD: 6f4cf25 FRAME_DIFF: none
Rule applied: CHARTER appendix "debt_check: tests and outcomes owed" (100f12d). L885–L886 named the request 2026-12-01_1227_theory-admin_bestgain-prior-why.md; the test runs in BGPRIOR, current revision rev 3 (md5 99d99ab2387df3cd878f52ee4ced36fe, 5e1be87, with an INDEX.md row). Causes unchanged (L877–L886). These lines supersede L885–L886 (last line wins); the TEST path is revision-specific (re-append at BGPRIOR rev 4).
msegap_B_s5_etastar_k60: L872's TEST (BESTGAIN rev 1, superseded) no longer runs its test, and the cause it named is contradicted (L877). The follow-up is requested at bs_optimizer/active/inbox/2026-12-01_1301_theory-admin_followup-requests.md item 1. That request has no INDEX.md row naming a contract or an assignment, so the amended rule accepts no TEST line for it and none is written here; the label stays owed until the active administrator assigns or contracts item 1. Note for the code administrator: L872's old line still resolves to a file whose INDEX row names a contract (BESTGAIN rev 1.1), so the staged parser (r3, every WHY-OPEN line counts) does not show this label as debt, although its last routing is stale.
WHY-OPEN: msegap_B_s5_etastar_late | estimator: the prior m⁻ differs between u1 (ppool memory) and u_c (shadow const memory); at a shared m⁻ the best gain is 0.45–0.72 and ĝ beats 0.1 | TEST: bs_optimizer/active/inbox/2026-12-01_1259_active-admin-am4_BGPRIOR-rev3.md
WHY-OPEN: msegap_B_s5_lineopt | estimator: as msegap_B_s5_etastar_late (the line optimum also compares steps built on different priors m⁻) | TEST: bs_optimizer/active/inbox/2026-12-01_1259_active-admin-am4_BGPRIOR-rev3.md

## Follow-up of FU-0c064b12f7 (theory expert fork, job 20261213-160440_MSEgap_followup_57c0, HEAD c3a3c9e)
The contradicted cause (L867–L872: a per-step gain target that leaves out c(g) and the cap) is replaced at L894–L895 by the per-step estimator cause, the prior m⁻ each arm carries. The test of that cause is the BGPRIOR contract: its current revision is rev 5 (committed 796df37, pending audit; STATUS BGPRIOR contract_pending_audit). The k=60 part (L893) stays with follow-up request 2026-12-01_1301 item 1.
FOLLOW-UP: FU-0c064b12f7 -> contract bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md

## Follow-up of a superseded TEST (theory, dispatcher fork of expert theory2, 2026-12-13; job 20261213-160440_MSEgap_followup_6699)
The WHY-OPEN for msegap_B_s5_etastar_late at L894 names BGPRIOR rev 3 as its TEST. rev 3 was superseded by rev 4, and rev 4 by rev 5 (active/inbox/INDEX.md L225–L227). rev 5 is the live contract for the same per-step cause, the prior m⁻: its per-state table includes MSE a1 k = 100 and 300 (rev 5 L23), and condition (iii) re-reads the msegap_B trajectory readout (rev 5 L40). STATUS BGPRIOR is contract_pending_audit.
FOLLOW-UP: RT-a28dbac1e5 -> contract bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md

## Follow-up of FU-6d521e7964 (theory, dispatcher fork of expert theory2; job 20261213-160440_MSEgap_followup_c9f7)
- The correction for msegap_B_s5_etastar_k60 leaves its early-MSE cause open: the cap along u(g) or the prior m⁻ each arm carries. Testing it needs a saved MSE state at k=60 on both arms, and BESTGAIN saved none. SRC: bs_optimizer/active/gates/notes/MSEgap_theory.md:887
- BGKSTEP rev 2 saves θ, m⁻, the SOAP basis, λ̂, the ppool window and ĝ at t = 10…100 on its trajectory labels. SRC: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md:266
- It reads the per-state contrasts at each read arm's own state over the same cadence, which includes the early-MSE state of both arms. SRC: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md:33
- The follow-up file assigned this item to that revision (E14), but E14 is not an item in ASSIGNMENTS.json, so the follow-up is the contract itself (committed, unsigned; STATUS BGKSTEP contract_pending_audit). SRC: bs_optimizer/active/gates/FOLLOWUP_2026-12-01.md:287
FOLLOW-UP: FU-6d521e7964 -> contract bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md

## Follow-up of FU-4411a8f49c (theory, dispatcher fork of expert theory2; job 20261213-160440_MSEgap_followup_61e7, HEAD c3a3c9e)
- L888 says the four oh1v4mse WHY-OPEN lines at L846–L849 (TEST BESTGAIN rev 1, cause: a gain target without c(g) and the cap) carry the contradicted cause and are re-routed in OH1v4MSE_theory.md. SRC: bs_optimizer/active/gates/notes/MSEgap_theory.md:888
- There, the same labels now carry the per-step estimator cause, the prior m⁻ each arm carries, with BGPRIOR rev 5 as their TEST. SRC: bs_optimizer/active/gates/notes/OH1v4MSE_theory.md:265
- BGPRIOR rev 5 is committed (pending audit) and names these labels: "routes the oh1v4mse_{a1,a2,paired}_s{5,6} WHY-OPENs of OH1v4MSE_theory.md". Its per-state table includes MSE a1 k = 100 and 300. SRC: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md:4
FOLLOW-UP: FU-4411a8f49c -> contract bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md

## Follow-up for FU-e11b4cac41 (L892) — theory fork, job 20261213-160440_MSEgap_followup_f269, HEAD c3a3c9e
L892 says the test of the prior-m⁻ cause named by request 2026-12-01_1227_theory-admin_bestgain-prior-why.md runs in BGPRIOR, at rev 3. rev 3 was superseded by rev 4 and rev 4 by rev 5 (active/inbox/INDEX.md L225–L227). rev 5 is the live, committed contract for the same cause (L898, L902). So the follow-up L892 points to is that contract.
FOLLOW-UP: FU-e11b4cac41 -> contract bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md

## Follow-up of FU-2c10c1d340 (theory, dispatcher fork of expert theory2; job 20261213-160440_MSEgap_followup_25fd)
- The WHY-OPEN for msegap_B_s5_etastar_k60 names BESTGAIN rev 1 as its TEST and the cap-bound radius of u(g) as its cause. SRC: bs_optimizer/active/gates/notes/MSEgap_theory.md:872
- BESTGAIN's later scoring contradicts that cause at the next MSE state, and BESTGAIN saved no early MSE state, so the superseded TEST no longer runs this test; the cause left open is the cap along u(g) or the prior m⁻ each arm carries. SRC: bs_optimizer/active/gates/notes/MSEgap_theory.md:887
- BGKSTEP rev 2 saves θ, m⁻, the SOAP basis, λ̂, the ppool window and ĝ over its early cadence on both arms' trajectories. SRC: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md:266
- It reads the per-state contrasts at each read arm's own state over that cadence, which covers this label's early state. SRC: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md:33
FOLLOW-UP: FU-2c10c1d340 -> contract bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md

## Follow-up of FU-e890d0f809 (theory expert fork, job 20261213-180708_MSEgap_followup_2d7d, HEAD 47a6044)
L898 is the record of the earlier follow-up (FU-0c064b12f7); its word "contradicted" names the retired cause, not a new gap. Its follow-up is the same: the replacing per-step estimator cause (the prior m⁻ each arm carries, L894–L895) is tested by the BGPRIOR contract, current revision rev 5 (active/inbox/INDEX.md L227, md5 896046e1…, pending the delta check). The k=60 part stays owed under L893 (follow-up request 2026-12-01_1301 item 1), not under this id.
FOLLOW-UP: FU-e890d0f809 -> contract bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md

## Follow-up of FU-608bd51deb (theory expert fork, job 20261213-182821_MSEgap_followup_ef5b, HEAD e1aaf9f)
L888 says the four oh1v4mse WHY-OPEN lines at L846–L849 (TEST BESTGAIN rev 1; cause: a gain target without c(g) and the cap) carry the contradicted cause. Those labels (oh1v4mse_a1_s5, _a1_s6, _paired_s5, _paired_s6) are now routed where they are scored. In OH1v4MSE_theory.md (L265 onward) the cause is the per-step estimator cause, the prior m⁻ each arm carries, and the TEST is the BGPRIOR contract, current revision rev 5 (2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md, md5 896046e1…, INDEX.md row; STATUS BGPRIOR contract_pending_audit). L846–L849 no longer route these labels (last line wins in their own note).
FOLLOW-UP: FU-608bd51deb -> contract bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md

## Follow-up of FU-5859b07ea2 (theory, dispatcher fork of expert theory2; job 20261213-182821_MSEgap_followup_71df, HEAD e1aaf9f)
- The flagged "pending" is the audit state of the contract the line cites, not an open follow-up: the line already names BGPRIOR rev 5 as the contract that routes the oh1v4mse labels. SRC: bs_optimizer/active/gates/notes/MSEgap_theory.md:915
- That contract is committed and is the live revision in the inbox index (unsigned draft for the delta check), so the follow-up is the contract itself. SRC: bs_optimizer/active/inbox/INDEX.md:227
FOLLOW-UP: FU-5859b07ea2 -> contract bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md

## Follow-up of FU-820aa1b071 (theory, dispatcher fork of expert theory2; job 20261213-183621_MSEgap_followup_eaf7, HEAD 3201d6f)
- The flagged "contradicts" (L924) is a bullet of the FU-2c10c1d340 record (L921–L927). It names the retired cause of msegap_B_s5_etastar_k60 (the cap-bound radius of u(g), WHY-OPEN at L872 with TEST BESTGAIN rev 1) and the missing early MSE state. It is not a new gap. SRC: bs_optimizer/active/gates/notes/MSEgap_theory.md:924
- The two causes left open there are the cap along u(g) and the prior m⁻ each arm carries. Both are read at each arm's own state over t = 10…100, which includes this label's early state k = 60, by BGKSTEP rev 2 (readout table, L33; state saves of θ, m⁻, SOAP basis, λ̂, ppool window and ĝ, L266). SRC: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md:33
- BGPRIOR rev 5 reads the prior m⁻ at the saved MSE states k = 100, 300 only, so it does not cover k = 60. The follow-up is therefore the BGKSTEP contract, as for FU-2c10c1d340 (L927). SRC: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md:60
FOLLOW-UP: FU-820aa1b071 -> contract bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md
