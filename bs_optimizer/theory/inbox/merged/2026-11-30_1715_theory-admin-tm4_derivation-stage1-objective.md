# Derivation stage 1: the per-flop objective and the exact split of a step's shortfall (theory_admin:tm4, deriving fork, 2026-11-30)

Submission to `theory/inbox/`. Nothing may rest on it until a separate theory instance has audited it (charter §9: the deriver does not audit or merge its own work). Written under the owner directive "The theory is the novel part: derive, don't recombine" (CHARTER L422, commit 68c9b8f). HEAD at writing: b4ca758.

Marks: **[exact]** proved under the stated hypotheses only; **[truncation: what, parameter]**; **[model: what]** holds only under an assumed model, not a theory result; **[open]**.
Numerical checks: `$SCRATCH/hn_logs/held/masters/theory4/derivation/check_stage12.py` (md5 7267e09e…), output `check_stage12_output.txt` (md5 e3c3b95b…), login node CPU, seconds.

## 0. What can be posed as theory (BEST_STEP §8 L191)
BEST_STEP §8 L191: "Anything about more than one step or about the final loss" is not proved. So "the highest accuracy per flop over training" (charter §1) is **not** a theory object. What the theory can pose is one step at one state θ, given what the step sees 𝓘 (BEST_STEP §7):

**Definition 1 (per-step efficiency) [definition].** For a step rule d̂ = d̂(𝓘) with matrix-product cost c(d̂) flops (FL1 convention, unit F),
  Δ(d̂) = 𝔼[ J(θ) − J(θ + d̂) ],  ε(d̂) = Δ(d̂) / c(d̂),
the expectation over the joint law of the targets and 𝓘 (BEST_STEP Theorem 10.2's average). Equivalently, by Theorem 9, Δ(d̂) = 𝔼[ J̄_𝓘(0) − J̄_𝓘(d̂) ] (the target-free constant cancels).
- Two forms of the problem: (P-ratio) maximise ε over step rules; (P-budget) maximise Δ subject to c ≤ c₀. Both are one-step problems at θ.
- **[model: stationary per-step decrease]** Reading ε as "accuracy per flop over training" needs a model in which the per-step decrease at later states is unchanged by the choice made now. That is a multi-step assumption, outside the theory (L191). Every claim below is per step unless marked [model].
- The reference: the batch best step d_B maximises Δ over steps in R with information 𝓘 (Theorem 10.1–10.2). No per-flop statement exists for d_B: it is "a theoretical object that can't ever be computed" (L24). ε is defined only for computable rules.

## 1. Setting for the order-1 identities
- G = Ψᵀ H_ℓ Ψ / n (squared error: H_ℓ = I; cross-entropy: block-diagonal softmax Hessian, **[truncation: the loss to order 2 in the output change, DESIGN §3 L78]**), symmetric PSD. x = ∇L(θ) the true full-data gradient (Ω = 0; with L2 replace G, x by G + λI, x + λθ).
- Φ₁(d) = x·d + ½dᵀGd, the order-1 model of the change of the true objective. **[truncation: outputs' series at order 1 (DESIGN §1, parameter k = 1); R dropped; kernel at θ, not at the end of the step (BEST_STEP L22)]**.
- Hypothesis (H1): x ∈ range(G). Squared error: x = ΨᵀE/n ∈ range(Ψᵀ) = range(G). CE: x = Ψᵀg/n with each point's g = softmax − label summing to 0 over classes, so g ∈ range(H_ℓ) and x ∈ range(ΨᵀH_ℓΨ). An estimate ĝ need not satisfy (H1) (ESTIMATORS E9); the identities below hold for any ĝ, with G⁺ acting as the least-norm inverse.
- An estimate ĝ = ĝ(𝓘) of x (batch gradient, memory, any rule); its error η = ĝ − x. An operator P̃ (symmetric PSD) and the step d̂ = −P̃ĝ. d_GN = −G⁺x (DESIGN O1 with full information).

## 2. Results

**Proposition 1.1 (exact operator: information separates pointwise) [exact for Φ₁; any law; any estimate; pointwise, no expectation].** For P̃ = G⁺,
  −Φ₁(−G⁺ĝ) = ½ xᵀG⁺x − ½ ηᵀG⁺η.
*Proof.* For symmetric A: xᵀAĝ − ½ĝᵀAĝ = ½xᵀAx − ½(ĝ − x)ᵀA(ĝ − x); put A = G⁺. ∎ (Checked: `check_stage12_output.txt` line 1, difference 4e-14.)

**Corollary 1.2 (in kernel modes; squared error) [exact for Φ₁].** With K's modes v_k (v_kᵀv_l/n = δ_kl), e_k = v_kᵀE/n the true mode error and ê_k the step's estimate of it (ĝ = Ψᵀ Ê/n),
  −Φ₁(−G⁺ĝ) = ½ Σ_{λ_k>0} [ e_k² − (ê_k − e_k)² ].
*Proof.* DESIGN O1: x·φ̂_k = √λ_k e_k, so xᵀG⁺x = Σ e_k² and likewise for η. ∎
- **Reading.** At order 1 with the exact operator, every fitted mode's estimation error costs the same, whatever its eigenvalue; the eigenvalue enters only through the operator. A mode adds to the decrease exactly when its estimate's squared error is below its true error energy. Modes with λ_k = 0 are not moved (least norm; BEST_STEP Theorem 5.6, Theorem 6.1 at order 1).
- For cross-entropy the per-mode form is not proved (BEST_STEP §8 L189); Proposition 1.1 holds in weight space with G the order-2 CE G.

**Proposition 1.3 (general operator: information, operator, interaction) [exact for Φ₁; pointwise].** For any symmetric PSD P̃, with D₁ = ½xᵀG⁺x (the order-1 full-information decrease),
  −Φ₁(−P̃ĝ) = D₁ − I(η) − O(P̃) − X(η, P̃),
  I = ½ηᵀP̃GP̃η (information), O = ½xᵀ(P̃ − G⁺)G(P̃ − G⁺)x (operator), X = ηᵀP̃G(P̃ − G⁺)x (interaction).
*Proof.* DESIGN O3 with x for ḡ: Φ₁(d) − Φ₁(d_GN) = ½‖d − d_GN‖²_G; d̂ − d_GN = −P̃η − (P̃ − G⁺)x; expand. ∎ (Checked: line 2, difference 3e-14.)
- 𝔼X = 0 when 𝔼[η | x] = 0: true for a fresh batch gradient read at weights fixed before the batch (BEST_STEP Theorem 11, "for fixed targets ... unbiased"; ESTIMATORS E1). It is **not** zero for a memory estimate whose error is correlated with x (a biased prior; ESTIMATORS E5, MEMORY_GAIN L60 hypothesis not shown) — then X is a measured quantity.
- With P̃ = G⁺: O = X = 0 and I = ½ηᵀG⁺η (Proposition 1.1).
- With a scalar scale s along u = −P̃ĝ, the best s for Φ₁ is O4's η* and the kept fraction is cos²_G(u, d_GN) (ESTIMATORS E11); Proposition 1.3 is the s = 1 case.

**Proposition 1.4 (the law-free value of information) [exact for Φ₁ with P̃ = G⁺; squared error; any law with 𝔼|E|² < ∞].** Let ê_k = ē_k = 𝔼[e_k | 𝓘] (the batch best step's information, Theorem 9). Then
  Δ₁(G⁺, ē) := 𝔼[−Φ₁] = ½ Σ_{λ_k>0} ( 𝔼e_k² − 𝔼 Var(e_k | 𝓘) ),
and for any other estimate ê_k(𝓘), 𝔼(ê_k − e_k)² = 𝔼(ê_k − ē_k)² + 𝔼 Var(e_k | 𝓘), so ē minimises the information loss among all functions of 𝓘.
*Proof.* Corollary 1.2 and the law of total variance; the cross term 𝔼[(ê − ē)(ē − e)] = 0 because ê − ē is 𝓘-measurable and 𝔼[ē − e | 𝓘] = 0. ∎ (Checked on a skewed law with Student-t reading noise: line 7.)
- This is BEST_STEP Theorem 10 restated at order 1 with the loss of every estimate written as one number: **the information part of a step's shortfall is half the total mean-square error, over fitted kernel modes, of its estimate of the true mode errors.** No distributional form enters (L23). Under Theorem 12's affine hypothesis, 𝔼Var(e_k | 𝓘) = σ_k²ς_k²/(σ_k² + ς_k²) (Theorem 12; that form is Theorem 13's degree-1 truncation, MEMORY_GAIN A1).

**Proposition 1.5 (the full shortfall, telescoped) [exact as an identity; each term a defined quantity, signs not fixed].** With d_B (best in R, summed series, Theorem 5/10), d_(k) (minimiser of Φ_k on R, DESIGN §1), d_GN, d_op = −P̃x, and d̂ = −sP̃ĝ:
  J̄(d̂) − J̄(d_B) = [J̄(d̂) − J̄(d_op·s)] + [J̄(s d_op) − J̄(d_GN)] + [J̄(d_GN) − J̄(d_(1))] + [J̄(d_(1)) − J̄(d_(k))] + [J̄(d_(k)) − J̄(d_B)],
named information, operator(+scale), region at order 1, order, and order-k-to-best. Only the last is ≥ 0 by definition; the others are measured. At order 1 and inside R the first two reduce to Proposition 1.3.
- This is the charter §3 stage-3 split (information / operator / order) made exact, with the region separated. It is an identity, not a bound.

## 3. What this stage decides for the design
1. **The information budget is spent on total mode MSE, not λ-weighted error** (Proposition 1.4, squared error, order 1, exact operator). In weight space the metric is G⁺ (Proposition 1.1) — the same weight as MEMORY_GAIN Theorem 5W §3(a) (W = G⁺), which was derived for the memory gain; here it is the metric for every information source (batch, memory, transport).
2. **With an inexact operator, information and operator losses are not independent** (X), unless the estimate is conditionally unbiased. A biased memory (prior not the conditional mean, D6's arms) carries an interaction term that a split by parts must measure.
3. **Per-step only.** ε is a one-step quantity; its use to rank optimizers over training is [model: stationary per-step decrease].

## 4. Open quantities a measurement would settle
- O1-a. D₁ and the parts I, O, X at saved states for candidate (ĝ, P̃): computable with x ≈ g_D (the 1024-sequence set as "the data", charter §2; KG1 caveat). **D3** settles part of it along SOAP's own u: its η*_B / η*_m / η*_D split separates the batch-operator (G_B vs G_D) and gradient-estimate (m vs g_D) parts of the *scale*, not of the direction. **D1 rev 2** settles the operator part of the direction on block μ (Q_op, information held equal). **D6** settles part of I for memory: the prior error with and without transport (w_a vs w_b). None measures X.
- O1-b. The order and region terms of Proposition 1.5 (Φ₁ vs Φ_k vs real loss along a direction): **D3**'s branch (c) (order 1 vs the real-loss line optimum s_A) settles the order term along SOAP's u at 6 CE states; F19 (order 2 within 3.2e-6 of the real loss at SOAP's step, θ_150, 1 seed, preliminary) is a fact.
- O1-c. Whether 𝔼[η | x] = 0 holds for a given memory estimate (X = 0 or not): not settled by any running task.

## 5. RULINGS this stage obeys (BEST_STEP)
- L9 / L19 "The only cap is the edge of R": d_B and d_(k) are in R; Propositions 1.1–1.4 drop R and are labelled so.
- L21 "No damping value, radius or fraction as an input ... no partial sum is a result": Φ₁ is a labelled truncation; Proposition 1.5 keeps the series terms.
- L22 "the kernel is the one at the end of the step": the order-1 results use the kernel at θ, labelled; the end-kernel enters through the order and order-k-to-best terms.
- L23 "No distributional form (no Gaussian) ... No per-mode trust levels": Proposition 1.4 is law-free; no trust level is introduced (ē is the conditional mean, a function of 𝓘).
- L189 (CE per-mode not proved): Corollary 1.2 and 1.4 are squared error; CE uses the weight-space form.
- L191: Definition 1 is per step; the training reading is [model].
