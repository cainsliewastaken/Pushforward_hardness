# Theory audit: A1 stage 1 contract v2 (2026-11-28)

Auditor: theory (charter §7). Item: `proj/A1_stage1_contract_v2.md`. Read: CHARTER (§2–3, §7), AUDIT_RUBRIC, BEST_STEP (all), USER_RULES (A, B, D), the previous theory audit `active/audits/audit_theory_A1s1.md`, `knowledge/` (soap FACTS, SUMMARY), `theory/DESIGN.md` (§7–8), `STATUS.json`, `tf_check.py` (`radius`, `tsLN`, `taylor`), `bench/series.py`, `bench/stepgap.py` (`ceiling`, `cg`). No runs, no edits outside this file. No sub-agents were used.

```
VERDICT: BLOCK  (hard items failing: R-H1, R-H3, R-H8)
R-H1:  FAIL — "d* only if its check passes" is necessary, not sufficient: KKT is necessary only (BEST_STEP §8, "That Theorem 6 or 7 is sufficient" not proved), so a passing candidate with higher L_D than another feasible candidate would be labelled d*; branch (b) then reads "SOAP is near the best step" from it (finding 1)
R-H2:  PASS — root-test R on D, on F and on D' (item 6, 8); SOAP's step root-tested (item 7, branch c); R never questioned (item 6 last line). Wording: line 235 equates the estimate 1/rho_hat with max_u r_u (improvement 1)
R-H3:  FAIL — the aggregate constraint is a stated truncation (good), but the claim that justifies it (l.237, "grad g of the smooth envelope is the corresponding convex combination of the grad r_u") is false at finite K_rt and unvalidated; the check that names d* is run at the solve order only (finding 2)
R-H4:  N/A (not scored by this auditor)
R-H5:  N/A (not scored by this auditor; repeat statement vs F8 lbmin present)
R-H6:  PASS — measurement contract, no design; all tolerances listed for the owner (l.323–331)
R-H7:  PASS — stage-1 reference measurement that bears on the open F2/F3/A2 results; MALA removed; no new method
R-H8:  FAIL — predictions are numbers (carried over + worker's), but the wall-time cost contradicts the contract's own per-evaluation figure by about 10x (finding 3); the over-budget rule acts without the owner
R-H9:  N/A
R-H10: N/A (not scored by this auditor)
R-H11: PASS — "1 seed (5), 1 state, preliminary" on every number; knowledge/inbox as preliminary only; no stage-3 use before seeds 6, 7 (l.264)
R-H12: N/A (not scored by this auditor)
R-H13: N/A (not scored by this auditor)
R-H14: PASS — A1 has no movement history in STATUS.json; v2 is a new content version
R-S1:  PASS — "mode", "weight-basis mode" not misused; Gauss–Newton not called curvature
R-S2:  PASS — worker prediction 1 withdrawn; branch readings labelled preliminary
R-S3:  PASS — one state, one node, no agents beyond the roles
Required fixes (for BLOCK):
1. Naming (R-H1): d* is the lowest-L_D candidate over all starts (interior and edge, inside rho_hat_D > 1), and only if that candidate passes its check. A passing candidate with higher L_D than another feasible candidate is "a KKT point (not d*)". If rho_hat_D(d_SOAP) > 1 and L_D(theta+d*) > L_D(theta+d_SOAP), d* is relabelled "lowest found (stand-in)" (d_SOAP is then itself a better feasible point).
2. Branch (b) (R-H1): state that "beats" is measured on F, and read (b) as "SOAP is near the best step" only when the sufficiency verdict is "sufficient"; otherwise (b) reads "D insufficient" and the work stops as in item 8.
3. Aggregate check (R-H3): replace l.237 by: "grad g_hat equals sum_u w_u grad r_u (w_u >= 0, sum 1) only as K_rt -> infinity; at finite K_rt it carries zero-sum amplitude terms and jumps where the window maximum switches index." Require the residual to pass with grad g_hat at K_rt = 24 and at K_rt = 32 at the same point, and report the cosine between the two gradients; otherwise the candidate is a stand-in.
4. Cost (R-H8): recompute wall time from the contract's own figure (15–30 s per rho_hat, x3 with the gradient): about 11–22 h for the 4 edge starts at N=1024 and 30–65 h with the N=2048 rerun. If the smoke test projects more than 6 h, the pilot does not start; the projection goes to the owner (no unilateral reduction to 2 starts).
```

## Previous required fixes T1–T7

| Fix | Met? | Evidence |
|---|---|---|
| T1 gradient through the radius | Met | l.233: L-BFGS on f(d)=L_D(θ+ret(d)) with autograd through the series and the envelope fit. The stationary-point argument is right for an exactly homogeneous ρ̂; the estimate is only approximately so (l.219), which is handled by T7. |
| T2 full Theorem 8.1 residual | Met in substance, with fix 3 | The aggregate residual tests the tangential part, which is what T2 was for. A radial fixed point (∇L=−κd) gives res = sin∠(d, ∇ĝ); since ∇ĝ has no `head`/`hb` part and is not parallel to d in 82 144 dimensions, res ≈ 1 there: caught. Using ν from Euler instead of the least-squares multiplier can only raise res (res_Euler ≥ min_ν res), so the substitution is fail-safe. The per-source NNLS is replaced by a **stated** truncation (l.240), which is acceptable, but the justifying sentence is wrong at finite K (finding 2). |
| T3 naming | Partly met | l.242–244 make the check necessary. Fix 1 makes the label also require "lowest". |
| T4 R against the data | Met | items 6 and 8 (ρ̂_F within 5% of ρ̂_D is in the sufficiency verdict). |
| T5 SOAP's own root test, third branch | Met | item 7, branch (c). |
| T6 one-seed label | Met | l.264. |
| T7 homogeneity of degree −1 | Met | l.219 (recompute and retract once). l.236 then asserts the exact Euler identity for ĝ, which contradicts l.219 (improvement 2). |

## Findings

**1. A KKT point is not the best step (R-H1).** BEST_STEP §8 lists "That Theorem 6 or 7 is sufficient" as not proved, and L_D on the edge of R is non-convex. With 4 starts, distinct KKT points with different losses are expected (tied symmetry images have equal loss and are harmless; these are not). The contract names d* by "its check passes" (l.242) and does not say what happens when the lowest-loss candidate fails its check while a higher one passes. That higher one is not J*'s minimiser among the points found, so calling it d* is the R-H1 calibration failure type ("a stand-in labelled best"). Branch (b) compounds it. If ρ̂_D(d_SOAP)>1, d_SOAP is feasible, and it is itself a start. A monotone L-BFGS from it ends at L_D ≤ L_D(θ+d_SOAP). So "d* does not beat d_SOAP" can happen on D only for a non-minimal d*, and on F only through over-fitting of D. Neither means "SOAP is near the best step" unless D is sufficient. Fixes 1–2.

**2. The aggregate constraint gradient (R-H3).** `radius` (tf_check l.172–180) fits a line to log env_k, with env_k = max_{j∈[k−7,k]} |P_j| over k ∈ [K/2, K), and |P_j| the norm over all outputs.
- **One dominant source:** |P_k| ≈ b r^k. The slope fit removes the intercept log b, so ∇ log ρ̂ = −∇ log r exactly. The claim holds.
- **Several near-tied sources:** F_k = ½ log Σ_u b_u² r_u^{2k}. The slope's gradient is
  Σ_u (Σ_k c_k k w_{u,k}) ∇log r_u + Σ_u a_u ∇log b_u, with a_u = Σ_k c_k w_{u,k} and Σ_u a_u = 0
  (c_k the least-squares slope weights, w_{u,k} the share of source u at order k).
  - The second term is not a combination of the ∇r_u. It vanishes only when the shares are constant over the window.
  - At an exact tie the first term has weights fixed by the amplitudes b_u², not by ∇L. So a true Theorem 8.1 point with two active sources fails the aggregate test unless μ_1/μ_2 = b_1²/b_2². The smoothed-max picture says the surrogate optimum sits O(1/K) off the tie, where its own test passes. Both statements are K→∞ limits, not finite-K facts.
- **Window maximum:** ĝ is not differentiable wherever the maximising index changes. There the a.e. gradient that L-BFGS and the residual use is one element of a Clarke set. This makes false fails likely and false passes unlikely.
- **Euler:** b_u is of degree 0, so Euler is unaffected by the amplitude terms. It is affected by the window maximum (T7).

So the check certifies stationarity of the K_rt=24 surrogate problem. That is legitimate as a stated truncation only if (i) the sentence claiming the exact convex combination is corrected, and (ii) the truncation is validated at the verify order, as ρ̂ itself is (24 against 32). Fix 3. §9 verified the (S) edge gradient and Euler to 1e-9 on the 196-weight transformer, but not the envelope-fit gradient. That is the missing measurement.

**3. Wall time is about 10× low (R-H8).** The contract's own numbers:
- one ρ̂ takes 15–30 s, and 3× that with the gradient;
- each edge start takes 150 iterations × 1.5 evaluations, i.e. 225 × (45–90 s) = 2.8–5.6 h;
- 4 starts take 11–22 h;
- the N=2048 rerun about doubles the per-evaluation cost, giving 22–45 h more, so the pilot totals about 33–67 h, plus the repeat retraction (T7) and the ρ̂ checks of the interior runs.

The stated "3–5 h" is consistent only with ~1e12 flop/s float64 throughput, while 1.3e12 flops in 15–30 s is ~5e10 flop/s (Python-loop Cauchy products, `series.py` `cmul`). The fallback (l.302) still runs ≥10 h and only informs the owner. A run of a day or more on a login node is not the "short login-node run" class. Fix 4. The 7-state estimate (l.308, "25–40 h") needs the same correction (about 10×).

## Improvements (non-blocking)

1. l.235: write g = 1/ρ̂_D ≈ max_u r_u (estimate, under G′ and K_rt→∞), not "=".
2. l.236: on a retracted point ĝ = 1−ε_R, not 1. Report the Euler defect |∇ĝ·d̄ − ĝ|/ĝ and the least-squares multiplier ν_LS = −∇L·∇ĝ/|∇ĝ|² alongside ν (the defect measures T7's approximation).
3. Branch (d): the spread in loss over the starts does not distinguish "no best step exists" from solver failure. Use item 5's run-off diagnostic (growth of |δ head|, |δ hb| and the falling loss along the solve). For CE at 1.3–1.6× floor with 32 768 targets and 12 544 head weights, the data are not separable in the features, so run-off is not expected (prediction 9).
4. State the estimator's fixed choices as parameters: window [K/2, K), max-window width 8, the 1e-300 floor (`radius`), the LN ε = 1e-6 (`series.py`; tf_check uses 1e-5).
5. Interior runs: say how often ρ̂ is evaluated along them (every iterate costs a root test). Discarding the iterates that leave R̂ only at the end wastes the run.
6. Autograd memory through K=24 Cauchy products (stanh/spow recurrences keep every partial series). Measure it in the smoke test. The 0.6 GB is for the outputs only. The backward needs two passes per chunk, since the slope depends on the norm over all chunks.
7. `lbmin` (`ceiling`) is 3 rates × 1500 Adam iterations, with the radial clipping to the linearised edge. As a start this is fine, but say so (it is the radial projection of finding 1 of the v1 audit).

## Theory auditor's prediction for the pilot (CE, step 150, seed 5, tuned rate 0.025)

Basis: **[T]** BEST_STEP / theory; **[F]** knowledge facts (one seed, rate 0.02 not 0.025, other harness, so indicative); **[C]** classical estimate outside BEST_STEP. This replaces the CE-150 column of the v1 prediction; changes are marked.

1. **No interior candidate** (~90%). All 4 interior L-BFGS runs leave R̂_D (ρ̂_D<1) or stop with |∇L_D| far above 1e-4 relative. *[T: Thm 6.1 needs a stationary point of L_D within one R-step. Thm 6.3 does not apply (8.4e6 outputs > P, kernel not invertible), so this is not forced. F: lbmin ≈ gn_L CG peak at CE 150 (107 vs 108, F8), consistent with the cap binding; loss far above floor (F1c).]*
2. **Edge check: fails more likely than not** (pass ~35%; *changed: v1 did not predict the check*). res at the lowest candidate is 0.15–0.5, with ν>0. So the most likely outcome is branch (d), "lowest found (stand-in)". *[T: window-max kinks and many near-active sources (2 LN-attn + 2 LN-mlp + final LN, ~1.6e5 sources on D; tanh ~1.3e7) make ĝ piecewise smooth (finding 2). F: §9 could not converge a capped optimum in 196 weights. Here it is 82 144 weights and 150 iterations.]*
3. **ν/ΔL_D(stand-in) = 0.5–0.9** *[T: Thm 8.2 sign; magnitude from the quadratic along the ray, ν/Δ = 2(s_m−1)/(2s_m−1) with s_m 2–5; F6: quadratic adequate only near SOAP-sized steps, so wide]*.
4. **Root-test stability: branch (e) is not triggered.**
   - If a LayerNorm variance binds (~60%, *[F: §9 transformer]*), ρ̂_32/ρ̂_24 ≈ 0.993. *[C: branch point gives |P_k| ~ k^{−1/2}ρ^{−k}, so the slope over [K/2,K) overestimates ρ by 1/(2k̄): 2.9% at K=24 (k̄=17.5), 2.1% at K=32 (k̄=23.5).]*
     - At the K=24 edge point (ρ̂_24 = 1.001), ρ̂_32 ≈ 0.994, i.e. just outside the K=32 estimate.
     - The true ρ is ≈0.973, so the point is ~2.7% outside R.
     - L_D at the two edges differs by ≈ ν·0.007, i.e. under 1% of the decrease.
   - If a tanh pole or softmax denominator binds, ρ̂_32/ρ̂_24 = 1.000 ± 0.005.
5. **SOAP's step: 1/ρ̂_D(d_SOAP) = 0.25–0.40** (central 0.31; v1 0.25–0.4, unchanged) **and 1/ρ̂_F(d_SOAP) = 1.0–1.1× that**. So d_SOAP is well inside R, and branch (c) is excluded (~95%). *[F: F2 edge_lin ≈0.25 interpolated at step 150, rate 0.02 → ×1.25 for rate 0.025; ×0.8 root-test/linearised (F2); ×1.1–1.3 for D (1024 seqs) against the batch (32); ×1.06 because F2's order-8 root test carries ~9% LN bias against ~3% at K=24 (C). T: homogeneity, r_u(sd)=s r_u(d).]*
6. **ρ̂_F(d*) or of the stand-in = 0.88–0.98 (central 0.95), below 1 at ~90%** *[T for the sign (more sources: Thm 3, max over sources); magnitude C, extreme-value guess. Slightly lower than v1 because the converged solve equalises many D-sources at the edge]*. At D' (N=2048), ρ̂_F = 0.92–0.99.
7. **One-step decrease on F, candidate ÷ SOAP = 60–160 (central ~100)** (*changed from 80–200*).
   - Absolute: SOAP ≈ 4–6e-3 nats, candidate ≈ 0.3–0.8 nats.
   - *[F: F8 lbmin 107 at rate 0.02. Divide by ~1.2 because SOAP's own decrease is larger at the tuned rate 0.025 (F3: frac 0.5–1.0 mid-run). F6: SOAP decrease 5.95e-3 at step 105.]*
   - *[T: on D the candidate is ≥ lbmin's retraction, since root-test R ⊇ linearised R along lbmin (F2: edge_rt < edge_lin).]*
   - *[C: on F, over-fitting of D removes 0–30%.]*
   - So branch (a) holds by value for the stand-in. Named d* only if prediction 2's check passes.
8. **Sufficiency at N=1024: not sufficient (~75%)**.
   - (i) decrease on F differs 5–15% between N=1024 and 2048;
   - (ii) L_D against L_F decrease differs 6–16% *[C: CE optimism ≈ df/(2·32 768) nats with df ~2e3–5e3, against a 0.5-nat decrease]*;
   - (iii) ρ̂_F within 5% of ρ̂_D fails at ~60% (prediction 6).
   - At N=2048, still not sufficient at ~55%, so the work stops and goes to the owner (item 8).
9. **No run-off** *[T: §4 existence logic; C: not separable, since 32 768 one-hot targets from a teacher at 1.3–1.6× floor, with a 48-dim feature and 256 outputs]*: |δ head| stays bounded, and "no best step found" is not used.
10. **Spread of L_D over the 4 starts: 10–30% of the decrease**. The 0 start is the worst; the lbmin and pcg2 starts are the best *[T: finding 2; a converged solve would give ≤10%, as v1 prediction 8]*.
11. **Cost: the smoke test projects more than 6 h for the pilot** (central ~40 h including N=2048) *[C: finding 3]*.

After the run, the auditor records which of 1–11 held. Any miss becomes an `active/` task "why the theory missed". A miss on 1 (an interior optimum), on 4 (instability or no LN bias) or on 6 (ρ̂_F ≥ 1 at an edge point) would change how the reference is read.
