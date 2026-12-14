# BGPRIOR.m1: why is the best gain 0.21 at the MSE arm-2 state k = 100 and 0.62 at arm 1's? (contract draft, 2026-12-14)

Drafted by a dispatcher fork of the theory expert (job 20261214-125713_BGPRIOR.m1_draft_257d). Opened by `bs_optimizer/records/scores/bgprior_grid_mse_a2.json`, prediction gbest_lo_k100 (predicted [0.5, 1], measured 0.175). Unaudited. A derivation on saved output: no run, no bench code.

## Predictions (written to this file before the fit below was computed, 13:08)
Seen before writing: both grids' J(g) and median scales, arm 1's align rows, knowledge DF88's prior norms.
Arm 1 = ppool state, arm 2 = fixed-gain state; symbols in "Identity".
- P1: the size factor carries more than half of ln(O₁/O₂) = 1.80, i.e. κ₂/κ₁ ≥ 2.46 (75%).
- P2: arm 2's order-1 gain g₁ lies in [0.1, 0.3] (70%).
- P3: the direction factor ρ₂/ρ₁ lies in [0.5, 2] (50%).

RULINGS (BEST_STEP, verbatim, the ones this task touches):
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)

Premise (R-H0p). Both numbers are the best gain of the design's step (its direction, scale and cap) at one saved state each, on 8 batches. The factorisation below is of the order-1 model on each batch's 32 held-out sequences (`xsep`), R dropped and kernel at θ: a truncation, and what it misses is printed as its own term. The cap is an estimate of R's edge. Nothing here is a statement about the best step or about training.

## Decision (R-H00)
DECISION: may a later contract carry a best-gain number (as a setting, a target or a prediction) read under one memory to a state with another memory's prior, or must it state the prior's size relative to the reading at that state (or fit the two coefficients on −G̃⁺m⁻ and −G̃⁺x̂ there)?
- Precision: which of three terms (size, direction, cap and higher orders) carries more than half of ln(O₁/O₂) = 1.80, where O = g/(1−g) at the grid argmin.
- Effort: **small**. A 5-unknown least-squares fit per batch on numbers already saved; done below (seconds, login-node CPU).
- Stop condition: the decomposition table, checked against arm 1's saved rows. One pass, seed 5.

## Needed? (R-H0a–c)
R-H0a theory: partly. Theorem 4.10 item 2 gives the uncapped order-1 best gain as a coefficient ratio (theory/THEORY.md L434) and places it at one prior only, leaving which prior an arm carries as an estimator question (theory/THEORY.md L444). It does not say which property of the prior moves the gain between these two states.
R-H0b knowledge: partly. knowledge/facts/DF88.md L27 has the fixed-gain arm's carried prior shrinking in weight-space norm (1.84 against the other arm's 14.4 at t = 100; the same run line and step, DF108 L8). No fact relates that to the best gain.
R-H0c closed: not_tried. The nearest closed entry is the prior's cause at k = 60 (closed/SUMMARY.md L26), which did not read the gain's dependence on the prior's size.

## Identity [exact for the order-1 model of one batch, uncapped, |φ| < 1]
u(g) = a + g b = (1−g) u_p + g u_r, with u_p = −G̃⁺m⁻ and u_r = −G̃⁺x̂. In the metric Ĝ of the batch's held-out sequences set κ = ‖u_r‖/‖u_p‖, φ = cos(u_p, u_r), and s_p, s_r the downhill slopes of the model per unit norm along u_p, u_r. Minimising −β_p s_p − β_r s_r + ½(β_p² + β_r² + 2φβ_pβ_r) gives β_p ∝ s_p − φ s_r and β_r ∝ s_r − φ s_p, and, when both are positive,
$$\frac{g_1}{1-g_1}=\frac{\rho}{\kappa},\qquad\rho=\frac{s_r-\varphi s_p}{s_p-\varphi s_r}.$$
g₁ is Theorem 4.10 item 2's g_r on these stand-ins. So between two states,
$$\ln\frac{O_1}{O_2}=\underbrace{\ln\frac{\kappa_2}{\kappa_1}}_{\text{size}}+\underbrace{\ln\frac{\rho_1}{\rho_2}}_{\text{direction}}+\underbrace{(d_1-d_2)}_{\text{cap, higher orders}},\qquad d_i=\ln O_i-\ln\frac{g_{1,i}}{1-g_{1,i}}.$$
A prior that is simply smaller against the reading (same φ, s_p, s_r) lowers g by itself: the same mixture of directions needs less weight on the reading.

## Reading the two grids
Each grid json saves the design scale es(g) per batch at every grid point. It is the order-1 optimum along u(g) on that batch: es(g)·(1 + 2gB + g²D) + r_a + g r_b = 0, with A = ‖u_p‖²_Ĝ set to 1 (κ, φ, ρ and g₁ do not depend on the overall scale). Linear least squares in (r_a, r_b, B, D); then κ² = 1 + 2B + D, φ = (1 + B)/κ, s_p = −r_a, s_r = −(r_a + r_b)/κ.

Inputs: `$SCRATCH/hn_logs/bso_BESTGAIN/grid_mse/grid_k100.json` (md5 2bae1e85cc71fa482bb162b95b3ca28a, arm 1, 21 points) and `$SCRATCH/hn_logs/bso_BGPRIOR/grid_mse_a2/grid_k100.json` (md5 5eafc3ab2986a2b6e45a7b905fbd8790, arm 2, 13 points); key `i.info[g].es`, the per-tensor `ghat` point excluded.

```python
for b in range(8):
    e = es[:, b]                                    # one value per scalar grid point g
    M = np.stack([np.ones_like(g), g, 2*g*e, g*g*e], 1)
    ra, rb, B, D = np.linalg.lstsq(M, -e, rcond=None)[0]
    kap = sqrt(1+2*B+D); phi = (1+B)/kap; sp = -ra; sr = -(ra+rb)/kap
    rho = (sr-phi*sp)/(sp-phi*sr); g1 = (rb-B*ra)/(D*ra-B*rb)
```

**Check.** Largest relative residual 5.5e-5 (arm 1) and 1.2e-4 (arm 2). On arm 1 the fit reproduces the saved `bgprior_align_mse` rows: g₁ against c_b/c_a to 2.1e-5 and κ to 2.2e-4 relative, over 8 batches.

**Result** (1 seed, one state per arm, 8 batches, preliminary; both coefficients positive on 16 of 16 batches):

| | arm 1 (ppool) | arm 2 (fixed 0.1) |
|---|---|---|
| grid argmin (capped, real loss) | 0.62 | 0.2125 |
| order-1 g₁ (median) | 0.526 | 0.222 |
| κ (geometric mean; SD of ln κ over batches) | 1.53 (0.20) | 7.67 (0.11) |
| ρ (geometric mean; SD of ln ρ) | 1.80 (0.14) | 2.17 (0.21) |
| φ (median) | −0.23 | −0.40 |
| s_p/s_r (median) | 0.38 | 0.064 |

| term of ln(O₁/O₂) = 1.80 | value |
|---|---|
| size, ln(κ₂/κ₁) | **1.61** (κ₂/κ₁ = 5.0) |
| direction, ln(ρ₁/ρ₂) | −0.19 |
| cap and higher orders, d₁ − d₂ | 0.37 (d₁ = 0.33, d₂ = −0.05) |

**Answer.** The prior arm 2 carries is small against the reading: ‖G̃⁺x̂‖/‖G̃⁺m⁻‖ in Ĝ's norm is 7.7 there and 1.5 at arm 1's state. That ratio alone carries 1.61 of the 1.80 (the batch spread of each geometric mean is under 0.08 in ln). The direction factor is near 1 and slightly the other way: arm 2's prior alone is far less downhill (s_p/s_r 0.064), and its stronger anti-correlation with the reading (φ) offsets that in ρ. The order-1 model places arm 2's gain at its grid argmin; at arm 1 it gives 0.54 where the capped real loss gives 0.62, a term this read does not split between cap and truncation.

P1, P2, P3 all held (κ₂/κ₁ = 5.0; g₁ = 0.22; ρ₂/ρ₁ = 1.20).

**What follows for the decision.** At equal ρ, the best gain's odds are inversely proportional to the reading-to-prior ratio κ, and κ differs fivefold between two memories on the same problem and step count. So a best-gain number does not carry from one memory to another: the missed prediction carried arm 1's 0.62 to a state with κ five times larger. A later contract that names a gain for a state states κ there, or fits the two coefficients there (which the size of the prior does not enter). This also bears on any rule that compares the per-step best g with a fixed level across arms (BGPRIOR's condition (ii), g ≥ 0.5): that level mixes the prior's size into a test meant to be about its direction. No signed contract is changed here.

**Not answered.** Why arm 2's prior is small against its reading is the residual already open under BGKSTEP.u2 (theory/THEORY.md L276), and no design change is taken from this item. The absolute Ĝ-norms at arm 2 are not recoverable from the grid (only ratios), so this read does not say how much of κ is a smaller prior and how much a larger reading.

## Check still to land (parent BGPRIOR's run, not this task's)
`bgprior_align_mse_a2` had written no output when this was drafted. Its rows at this state fit the same order-1 model, so they should give per batch c_b/c_a = 0.250, 0.268, 0.212, 0.214, 0.183, 0.229, 0.288, 0.146 and κ = 7.64, 6.69, 7.34, 7.05, 8.02, 7.59, 7.69, 9.63, each to 1e-3 relative. A larger difference means this read or that run is wrong: INVESTIGATE, and this item reopens.
