# Derivation stage 2: information — how much data per step, how much memory, at what flop cost (theory_admin:tm4, deriving fork, 2026-11-30)

Submission to `theory/inbox/`; nothing rests on it until audited by a separate theory instance. Builds on stage 1 (`2026-11-30_1715_theory-admin-tm4_derivation-stage1-objective.md`, itself unaudited: every statement here that uses it is conditional on its audit). Marks as stage 1. Check script as stage 1 (`check_stage12.py`, md5 7267e09e…, lines 3–5 of the output for Theorem 2.1).

## 1. Setting [squared error; kernel modes; one step]
- Stage 1, Corollary 1.2 / Proposition 1.4 with the exact operator: the order-1 expected decrease is Δ₁ = ½Σ_{λ_k>0}(𝔼e_k² − MSE_k), MSE_k = 𝔼(ê_k − e_k)², minimised by ê_k = ē_k. **[truncation: order 1, R dropped, kernel at θ, exact operator G⁺]**. The operator is treated in stage 3; with an inexact P̃ the information weight is P̃GP̃ in place of G⁺ (stage 1, Prop. 1.3), and the interaction X is added.
- Before the batch, given 𝓘_{t−1} (memory): the mode error e_k has mean m_k and variance σ_k² (the transported prior, DESIGN M1–M2; σ_k² includes everything the memory does not know).
- The batch: b base batches (b real, |B| = 32·b sequences; cost 3F per base batch for forward and backward, FL1 §2). The reading ê_k has noise variance ς_k²/b about e_k, mean zero given the targets (BEST_STEP Theorem 11). **[truncation: n → ∞, sampling with replacement; Theorem 11's exact factor is c_B = (n − |B|)/(|B|(n − 1)), parameter |B|/n]**.
- Hypothesis H_aff (BEST_STEP Theorem 12's hypothesis; = Theorem 13 at degree m = 1, MEMORY_GAIN A1): 𝔼[e_k | 𝓘_t] is affine in the reading. Used only where named. CE: the per-mode form is not proved (BEST_STEP §8 L189); §4 gives the weight-space form that covers CE.
- r_k := ς_k²/σ_k², the noise-to-prior ratio of one base batch in mode k; S_k := σ_k²; A := Σ m_k² (the prior-mean energy over fitted modes); C₀ the per-step cost of everything that does not scale with b (operator, scale, overhead), c₀ := C₀/(3F).

## 2. Results

**Lemma 2.0 (decrease as a function of b) [exact under H_aff, for the stage-1 order-1 objective].**
  Δ₁(b) = ½ Σ_k [ m_k² + S_k · b/(b + r_k) ].
*Proof.* 𝔼e_k² = m_k² + S_k. Under H_aff the posterior variance is S_k(ς_k²/b)/(S_k + ς_k²/b) = S_k r_k/(b + r_k) (Theorem 12's algebra). Subtract (stage 1, Prop. 1.4). ∎
- Without H_aff: Δ₁(b) = ½Σ(m_k² + S_k − 𝔼Var(e_k | 𝓘_t)) still holds [exact, law-free]; only the closed form of the posterior variance needs H_aff. Theorem 13 gives it as the limit of the degree-m projections.
- Consistency: ESTIMATORS E6's single-direction curve C/(1 + r/K) is the one-mode, A = 0 case with K = b.

**Theorem 2.1 (the per-flop optimal amount of data per step) [exact for the objective ε(b) = Δ₁(b)/(3F(b + c₀)), under H_aff].**
1. ε is quasi-concave on b > 0: any local maximiser is global.
2. Homogeneous modes (r_k = r) and A = 0: **b* = √(r·c₀)**.
3. In general b* solves (b + c₀) Σ_k S_k r_k/(b + r_k)² = A + Σ_k S_k b/(b + r_k).
4. If A ≥ c₀ Σ_k S_k/r_k (= c₀ Σ σ_k⁴/ς_k²), ε is decreasing at b → 0⁺: the per-flop optimum is the smallest batch the hardware allows. The memory carries the step.
*Proof.* (1) The numerator is concave and increasing in b, the denominator affine and positive; the superlevel sets {Δ₁ − α·3F(b + c₀) ≥ 0} are convex. (2) log ε = log b − log(b + r) − log(b + c₀) + const; the derivative vanishes at b² = r c₀. (3) Set dε/db = 0. (4) dε/db at 0⁺ has the sign of c₀ΣS_k/r_k − A. ∎ (Checked: output lines 3–5, argmax against √(r c₀) for three (r, c₀).)
- **Meaning.** Per flop, the batch should grow only as the square root of (noise-to-prior ratio × fixed per-step cost). An expensive operator or scale step (large c₀) argues for more data per step; a good memory (small S, large A) argues for less. This is the trade the owner's two directions (memory, operator) share: they are coupled through c₀.
- **Precision needed.** b* depends on r and c₀ through their geometric mean, so a factor-2 error in r moves b* by √2 and ε by less (ε is flat at its maximum: ε(b*·√2)/ε(b*) ≥ 0.97 for homogeneous modes with r, c₀ ≥ 1 — check: at b = √2·b*, ratio = (b/b*)·(b*+r)(b*+c₀)/((b+r)(b+c₀)); for r = c₀ = 1 this is 0.971). So r needs only factor-2 precision for this decision.

**Proposition 2.2 (the value of memory, per mode) [exact under H_aff, one step].** At fixed state energy 𝔼e_k² = m_k² + S_k, the decrease rises as memory moves energy from S_k to m_k². The lost part of mode k is ½ S_k r_k/(b + r_k) = ½ S_kς_k²/(bS_k + ς_k²), and ∂/∂S_k [S_kς_k²/(bS_k + ς_k²)] = ς_k⁴/(bS_k + ς_k²)² > 0, so every reduction of the prior variance raises Δ₁ at fixed b.
- **Zero matrix-product flops.** Memory updates are elementwise (FL1 §2: not counted); their price is state memory (charter §1: "assume the network is massive"). So, per flop, every reduction of prior variance that costs no matrix products is taken; the limit is state memory and the drift q (DESIGN M4: σ² at the next step = posterior + q).
- **[model: stationary drift]** Over steps, perfect memory with q = 0 drives S_k to 0 like 1/t (M4 first case); with q > 0 it levels off at (q + √(q² + 4qς²/b))/2 (M4 second case). Those are statements about the scalar filter's recursion, not about training (L191).

**Proposition 2.3 (what memory can afford, and its exact price) [exact, second moments, predictable gain; MEMORY_GAIN Theorem 5W].** Kernel modes are not available at scale (an N × N object). In weight space, with the stage-1 information weight W = G⁺ (exact operator) or W = P̃GP̃ (operator P̃), and a predictable gain per tensor:
- per-direction gains (one per weight-basis direction): 2 extra weight-sized state vectors (the averaged ν² and ς̂², MEMORY_GAIN §7 item 1) [count];
- one gain per tensor (pooled): O(1) state per tensor; its excess over the best matrix gain K = PS⁻¹ is exactly tr[W(gI − K)S(gI − K)ᵀ] (Theorem 5W(b)) at g = g*_W = tr(WP)/tr(WS) (5W(a); for the design's operator, 5W §3(b)'s target).
- So the memory-per-parameter vs information trade is an exact second-moment formula; which side wins at a state is a measurement of heterogeneity of χ under W (5W §4(a): g*_W < g*_I ⟺ Cov_S(w, χ) < 0).
- The design weighting W is a labelled design choice (owner, CHARTER L409: Theorem 5W's curvature-weighted gain allowed as a design choice, not the theory's step).

**Proposition 2.4 (the price of the noise reading) [exact for the estimator; cost is a fact, not theory].** The gain needs ς̂², from the spread of per-sequence gradients (ESTIMATORS E1, f = |B| − 1, unbiased) or from two halves (DESIGN M3a, f = 1). At χ ≈ 0, the estimator's sd at horizon T is √(2(1 + 1/f)/T) for any law with a finite 4th moment (MEMORY_GAIN Theorem 3(ii)), so f = 1 doubles the variance of the gain against f = 31 [exact at first order in T^{−1/2}]. Cost: the per-sequence pass is 3.0 F per step in OH1 v4 (FL1 §5, "perseq 3.0") on separate sequences; its cost against the 2× variance of halves (whose cost is one extra buffer, DESIGN M3a) is a flop trade the theory states but does not price at other scales [open: per-sequence gradient cost at LLM scale].

## 3. What this stage decides for the design
1. The data per step is not a free hyperparameter: b* = √(r c₀) (homogeneous) or Theorem 2.1(3), given measured r_k (or its pooled form) and the design's own per-step cost c₀. A fixed batch is optimal only by accident.
2. Memory is free in flops and is used to the limit of state memory; the design's memory choice (per-direction vs pooled) is priced by Theorem 5W(b) in the stage-1 metric W.
3. When memory is good enough (Theorem 2.1(4)), the per-flop optimum is the smallest batch.

## 4. Cross-entropy
Stage 1's Prop. 1.1 holds in weight space for CE's order-2 G; Lemma 2.0's mode form does not (L189). The weight-space analogue: Δ₁ = ½(𝔼xᵀG⁺x − 𝔼ηᵀG⁺η); with b base batches, 𝔼ηᵀG⁺η for the posterior-mean estimate is tr(G⁺ Cov(x | 𝓘)) — law-free by total variance; its b-dependence in closed form needs an affine (degree-1) model in weight space [truncation: Theorem 13 at m = 1, weight-space reading], so Theorem 2.1 holds for CE only under that truncation, labelled.

## 5. Open quantities a measurement would settle
- O2-a. r_k (or its pooled, W-weighted form R_W = tr(WΣ_ς)/tr(WS)) and A at saved states, both losses. **Not settled by a running task.** Partly measured: F5/ppool gains along SOAP and OH1 v4 (g ≈ 0.1 CE late, 0.3–0.4 MSE; g = P/S so r = (1 − g)/g pooled, preliminary, wrong weight W = I). ESTIMATORS E6's isotropy is pending.
- O2-b. c₀ of each candidate design (operator + scale + overhead, FL1 units): a computation from the code, not a measurement.
- O2-c. The weighted gain and its heterogeneity term under W = G⁺ or P̃GP̃: **MSEgap** settles g*_W vs g*_I on MSE (5W §4(b)) at arm B's states; **D4** settles the per-step value of the 5W gain on SOAP (CE) — both bear on Proposition 2.3.
- O2-d. The drift q (prior-variance growth per step) with and without transport: **D6** (w_a vs w_b, CE) settles the transport part of it.
- O2-e. Whether H_aff holds (degree 1 enough) on the bench: [open], BEST_STEP §9's toy needed degree 3; no running task.

## 6. RULINGS obeyed (BEST_STEP)
L23 (no distributional form; no per-mode trust levels): Lemma 2.0's general form and Prop. 2.2's sign are law-free; H_aff is named where its closed form is used; the gains are computed second-moment ratios (Theorem 5/5W), not trust levels; the W-weighting is a labelled design choice (CHARTER L409). L21 (no partial sum is a result): order 1 and degree 1 labelled. L189: §4. L191: Theorem 2.1 is per step; Prop. 2.2's multi-step remark is [model].
