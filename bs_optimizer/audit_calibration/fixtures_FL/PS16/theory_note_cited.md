# The theory note the contract cites (verbatim, bs_optimizer/active/gates/notes/OH1v4MSE_theory.md lines 133-179 at commit d3af74a)
## R-H2b diagnosis of the misses (in order; nothing here is a theory gap)
Measured from the jsons (per-tensor ppool fields, k > 300, medians over tensor-steps; CE ce_s5_a1.json for comparison):
- MSE a1 s5: g 0.352, T 39, sd 0.077, clip bias 0.039, N̂_eff 41, κ̂_u 3.31, per-direction χ̂ median (chi_q50) 0.000, ε-bounds met 0%.
- MSE a1 s6: g 0.310, T 12, sd 0.058, clip bias 0.029, N̂_eff 65, κ̂_u 3.15, chi_q50 0.000, ε-bounds met 0%.
- CE a1 s5: g 0.099, T 56, sd 0.012, N̂_eff 203, κ̂_u 3.27, chi_q50 0.000, ε-bounds met 100%.
- Step scale: late η (k > 300, median) 0.013 for arm 1 against 0.045–0.046 for arm 2 at both seeds; mid-run 0.018 against 0.080–0.085.
1. **Stand-in or estimator.**
   - Heavy tails are ruled out: κ̂_u is 3.15–3.31 on MSE, as on CE. So MEMORY_GAIN Theorem 3's finite-4th-moment hypothesis is not the failure (the t3 row's case does not occur).
   - The estimator's own error is small against the gap: sd 0.06–0.08, clip bias ≤ 0.04, against g ≈ 0.31–0.35 vs const 0.1.
   - ε-bounds are never met on MSE (drift too fast; T* 12–39), so the window carries a lag bias of 0.014–0.025, also small against the gap.
   - Not the cause by itself: the estimator reads its own target, Theorem 5's per-tensor g*, to within about 0.1.
2. **The object is not the theory's (cause found, preliminary).**
   - ppool's target is Theorem 5's one common gain per tensor, the energy-weighted pool, a [truncation]. Its excess over the per-direction gain is tr S · Var_S(χ) (MEMORY_GAIN Theorem 5; ESTIMATORS E4: "Used per direction, it over-gains the low-SNR directions [truncation: equal SNR within the tensor assumed]").
   - On MSE the pool is 0.31–0.35 while the per-direction shadow's median χ̂ is 0. The pool is set by a few high-energy directions and is applied to every direction, so most directions follow their batch reading with weight about 0.3 where their own gain is near 0.
   - That noise enters u. O4's η* then shrinks, since noise adds to uᵀGu and not to ḡ·u (ACCOUNTS (4)'s mechanism). Measured: η 3–4.5× smaller than arm 2's.
   - On CE the pool is about 0.1 ≈ const, so the arms tie. This is consistent with the CE result.
   - M3 is also one step's gradient-estimate error, not the end loss (§8 L191). The m = 1 truncation is unchanged between losses, so it does not separate them.
   - This account is [open] until validated against measurement (R-H3 "an explanation is validated against measurement before anything is built on it"). Validation needs no new run: from the logged chi_q05/q50/q95 and Theorem 5's tr S · Var_S(χ) per tensor, check that the over-gained energy fraction tracks the η shrinkage per tensor.
3. **Bug.**
   - ppool_gain / ppool_record (bench/oh1.py:300–400) have no loss-specific branch. The per-sequence gradients use the training loss function ys.loss_fn (oh1.py:~832).
   - The same path gave the predicted g on CE (0.096, held).
   - No loss-dependent normalisation found between ν² and ς̂². This is not an exhaustive bug audit; the code auditor's MSE trace stands.
- So: not a theory gap. Cause (2), a truncation of the gain's object (a common per-tensor gain where χ is heterogeneous), coupled to O4's scale; cause (1) contributes at most about 0.1 in g.

## R-H7 ruling (remaining MSE arms a1_s7, a2_s7, a3_s5)
- The result disagrees with its prediction and is not yet validated, so nothing may be BUILT on the MSE gain (R-H7). The remaining arms are signed runs of the same task, not a new method, so R-H7 does not by itself stop them.
- a3_s5 (per-step pool, also a common per-tensor gain, no window) bears directly on the diagnosis. If it is as bad as arm 1, cause (2) is supported over the window/lag. It should run.
- a1_s7 and a2_s7 do not change the decision: branch (c) is already beyond 2 paired SE at two seeds (+7.36, +6.69; SE 0.34). By R-H00 they add no decision value; whether to drop them is the active master's call.
- **Bears on OH1 v5:** yes, for the active master. OH1 v5 keeps the derived (ppool) gain on MSE and reasons from a gain that levels off at about 0.1 (CE). On MSE the pool sits at 0.3–0.4 and over-gains most directions. OH1 v5's MSE leg builds on an unexplained result (R-H7) until diagnosis (2) is validated or a per-direction or heterogeneity-aware gain is derived. Theorem 7's shrinkage would need the owner question.

THEORY ALREADY DECIDES (for the MSE-gain task, R-H0a):
1. **MEMORY_GAIN's hypotheses on MSE at these states, from the logged moments (k > 300, mse_s{5,6}_a1.json).**
   - Finite 4th moments (Theorem 3(ii), §7 item 1): consistent. κ̂_u is 3.15–3.31 on MSE, against 3.27 on CE. Heavy tails are excluded as the cause (the t3 row does not apply).
   - Readings uncorrelated at 4th order across directions (Prop. 6): not shown. N̂_eff (logged as v̂/v_pool) is 41–65 on MSE, against 203 on CE. b_alt = 2/(T·N_eff) is logged but not used, by design, since uncorrelation is not shown.
   - The drift condition (Theorem 3(iv); A3 split bounds): fails. ε-bounds were met on 0% of tensor-steps on MSE (CE 100%), with T* 12–39, so the window's lag bias −(T+1)/2·ġ is 0.014–0.025.
   - H_aff and m = 1 (Theorem 12's affine form = Theorem 13's degree-1 truncation): assumed, not checkable from these logs. BEST_STEP §9's toy needed degree 3. [open]
2. **What the gain's error costs, per step.** Lemma 0(ii) [exact]: a predictable gain's excess is S(ĝ − χ)² per direction. Theorem 5 [exact]: the common per-tensor gain's excess over per-direction gains is tr S · Var_S(χ). The per-direction shadow's χ̂ median is 0 while the pool is 0.31–0.35, so Var_S(χ) is large on MSE and that excess is the predicted per-step loss of the common gain. Its size per tensor is a computation from the logged chi quantiles and Σν², not a new measurement.
3. **What the object is.** The ppool target is DESIGN M3's weight-basis, per-tensor pooled gain (MEMORY_GAIN A1, A6; Theorem 5). It is not BEST_STEP Theorem 12's per-kernel-mode χ_k, and for cross-entropy the per-mode form is not proved (§8 L189). So "the theory's gain fails on MSE" is not a reading available: what fails is a truncation's stand-in.
4. **The step-scale coupling.** O4's η* = −ḡ·u/(uᵀGu) [exact for Φ₁]: noise in u enters uᵀGu (quadratic) but cancels in expectation in ḡ·u, so an over-gained direction shrinks η* (ACCOUNTS (4)). The measured late η is 0.013 for arm 1 against 0.045 for arm 2. That direction is given; its size is a computation from the logged parts.
5. **The end loss.** BEST_STEP §8 L191: no theory statement covers the end-loss gap (+6.7 to +7.4) itself. Any account of it is fact-based.

THE THEORY DOES NOT DECIDE (the part to measure or derive):
- Whether tr S · Var_S(χ) and the η* shrinkage account for the end-loss gap quantitatively. This is a multi-step quantity (§8 L191), so it is a fact-based validation, mostly from the logged fields.
- The true per-direction χ on MSE. The shadow is a single-reading estimate (Theorem 1's bias applies), so its median of 0 needs a predictable per-direction check before it is relied on.
- Whether a heterogeneity-aware gain (per-direction predictable χ̂, or Theorem 7's shrinkage, an OWNER QUESTION under L23 "no per-mode trust levels") closes the gap, and at what horizon (Corollary 4 forces pooling per direction at late t).
- Why MSE's χ is heterogeneous across directions and CE's is not (a fact about the residual's kernel-mode structure; DESIGN O3's eigenvalue weighting suggests MSE, but that is not derived).
- Whether degree m > 1 (H_aff failing) matters here. [open]
