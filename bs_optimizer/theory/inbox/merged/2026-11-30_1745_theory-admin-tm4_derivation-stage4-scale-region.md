# Derivation stage 4: the scale along the step and the edge of R — what order and what R precision are worth per flop (theory_admin:tm4, deriving fork, 2026-11-30)

Submission to `theory/inbox/`; unaudited; conditional on stages 1–3. Marks as stage 1.

## 1. Setting
A direction u fixed by 𝓘 (stages 2–3). Line objective h(s) = J̄(θ + su) − J̄(θ). On [0, ρ(u)) it equals the summed series (BEST_STEP Theorem 1; DESIGN O5); the cap is the edge of R, part of the target, not an option (BEST_STEP L9; ESTIMATORS E10 items 1–2). φ_k(s): the order-k line model (DESIGN O5) **[truncation: order k, a parameter]**. s_k: the minimiser of φ_k on [0, ρ̂(u)) with ρ̂ an estimate of ρ(u) (labelled; owner: rough R suffices, factor 2, CHARTER L397, L401).

## 2. Results

**Proposition 4.1 (cost of an order-k scale) [count, FL1 §4].** series_flops(k) = [(1 + 2k)(1 − a) + (k + 1)(k + 2)/2 · a]·F with a the attention share of a forward pass (0.0833 on the bench). Order 1 (O4's η*, one jvp) costs 3F; each further order costs 2(1 − a) + (k + 2)a ≈ 2F (bench). The order-k Taylor coefficients also give a root-test estimate ρ̂_K at K = k at no extra matrix-product cost [count].

**Proposition 4.2 (when a higher order of the scale pays) [exact for the per-step ratio; Prop. 3.3].** Raise the order from k to k + 1 iff 𝔼[h(s_k) − h(s_{k+1})] > ε·(series_flops(k + 1) − series_flops(k)) ≈ ε·2F. Since order 1 already costs as much as a training pass (3F), an order-k scale is bought only where the order-1 scale's shortfall along u exceeds ε times a training pass per order.
- Fact (not theory): F19, CE θ_150, 1 seed, preliminary: along SOAP's step, order 1 misses the real loss by 3.21e-4 and order 2 is within 3.2e-6. D3 measures, at six CE states, how much of the line-optimum headroom O4's order-1 η* recovers (its branch (c) is the order term).

**Proposition 4.3 (what the scale can and cannot do) [exact for Φ₁].** With the exact operator and full information, O4's η* = 1 (DESIGN O4, the identity after Theorem O4): the scale is already right at order 1, and only the order and region terms (stage 1, Prop. 1.5) remain. A scale correction is worth flops only to repair operator or information mis-scaling (E11: it keeps cos²_G of the order-1 decrease, whatever u's length) or the order term. With a noisy direction, noise enters uᵀGu but not 𝔼[ḡ·u], so a scale read from the same batch is biased low (ACCOUNTS (4); ESTIMATORS E2: a scale read on the next batch breaks the setting; D3's η*_B is read on step k's own batch and is labelled biased).

**Proposition 4.4 (the value of R's precision) [exact].**
1. If the order-k minimiser s̃ along u satisfies s̃ < ρ(u) and the estimate ρ̂ ≥ s̃, the step does not depend on ρ̂: R's estimation error costs nothing at that step.
2. If the cap binds (s̃ ≥ ρ(u)), the step is h's minimiser on [0, ρ(u)) (E10 item 2), and a step at ρ̂ ≠ ρ loses h(ρ̂) − h(ρ⁻) (an underestimate) or leaves R (an overestimate; classified "left R or unclassified", E10 item 5 (i)).
3. So R is computed only to the precision the binding steps need, and only where a cheap certificate cannot show s̃ < ρ(u).
*Proof.* (1) The constraint is inactive. (2) E10 items 2 and 5. ∎
- **Cost.** A root-test estimate at K = 24 or 32 costs series_flops(K) = 72.0 F or 106.3 F (FL1 §4) — 24–35 training passes; at K = k it is free with an order-k scale (Prop. 4.1). A sufficient certificate of s̃ < ρ(u) at the cost of one jvp exists for one hidden layer of tanh (BEST_STEP Theorem 2: r(p) = max_j |c_j·p| from the pre-activations' jvp) and as a linearised bound elsewhere (DESIGN O6, **[truncation: source inputs linearised in η]**); for the pre-LN bench, 1/m̂ (H1_removable_sources.md) is the exact radius where G′ holds; its cost per step is [open].
- **Facts (not theory), for how often the cap binds:** OH1 v4 CE, arm 1, seed 5: 27 of 600 steps capped, all at k ≤ 100 (OH1v4_theory.md, SCORED oh1v4_ce_a1_s5_bind); MSE (arms 1–2, seeds 5–6): 77–93 of the first 99 steps, 0 after k = 300 (OH1v4MSE_theory.md L126–129). P1/F21: on CE the batch root test is within a factor 2 of the order-32 pool reference at all 40 points; on MSE not (up to 75.84×, 13 of 40), all preliminary.
- **Per-flop reading.** Since binding is concentrated early, an R estimate amortised over a refresh interval, or computed only while binding is likely, buys the cap where it matters; a lagged estimate is a labelled stand-in with its measured error (CHARTER L393). Whether an amortised certificate is cheaper than the shortfall it prevents is [open].

## 3. What this stage decides
1. The scale is order 1 (O4, 3F) unless the marginal test of Prop. 4.2 passes at measured shortfalls; order is a parameter, raised by the test, never hard-coded (USER_RULES B2).
2. R is computed only where the step may reach it (Prop. 4.4); its precision is the binding steps' need, rough elsewhere (owner, L401).
3. A root-test estimate comes free at K = k with an order-k scale; at k = 1 it is not available, and a certificate is needed instead.

## 4. Open quantities
- O4-a. 𝔼[h(s_1) − h(s_k)] along candidate directions, both losses: **D3** settles it at order 1 vs the real-loss optimum along SOAP's u (6 CE states, 1 seed); MSE not run.
- O4-b. The bias of a same-batch scale (η*_B vs η*_m vs η*_D): **D3**.
- O4-c. A cheap certificate of s̃ < ρ(u) for the bench architecture (pre-LN transformer), and its cost: [open]; no task.
- O4-d. Cap-binding frequency for a design's own steps: logged by OH1 v4 (facts above); for any new design, a pre-run computation.

## 5. RULINGS obeyed
L9/L19 (only cap = edge of R; the region may be open, take the limit): Prop. 4.4 keeps the cap as the edge; no fraction or radius input (the 0.999 guard is not used here). L21: order k a labelled truncation and a parameter. L191: per step. Owner: R not the focus (L401), factor 2 (L397).
