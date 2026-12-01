# The per-flop derivation (stages 1–2 merged; stages 3–5 held in inbox)

Merged by theory_admin:tm4 (audit fork, separate from the deriving fork; charter §9 "derivations ... get an independent audit"; precedent ESTIMATORS E11, MEMORY_GAIN 5W), 2026-11-30. Owner directive: CHARTER L422 "The theory is the novel part: derive, don't recombine".

**This header outranks the text below.** Admin corrections A1–A8 were written by the audit fork; the substantive statements are unchanged except where a correction narrows a hypothesis.

**Sources (md5):**
- Stage 1: `inbox/merged/2026-11-30_1715_theory-admin-tm4_derivation-stage1-objective.md` (624d41c960d43c8d1f6d7c88333d6250).
- Stage 2: `inbox/merged/2026-11-30_1725_theory-admin-tm4_derivation-stage2-information.md` (f935655094940159ec3af3971ae74a5f).
- Deriver's checks: `$SCRATCH/hn_logs/held/masters/theory4/derivation/check_stage12.py` (7267e09e…).
- Audit's independent checks: `$SCRATCH/hn_logs/held/masters/theory4/derivation_audit/audit_checks.py` (md5 5198fb361c3c6d2ab6166791c2dfa798), output `audit_checks_output.txt` (md5 70bdd1f1701266a2f502f9280f9ab876): Props 1.1/1.3 identities to 1e-13 on sparse, Student-t3 and skewed laws; 𝔼X ≈ 0 (−0.003) for a predictable P̃ and 3.09 ± 0.02 when P̃ is read on the same batch; Theorem 2.1's b* = √(r c₀) on 25 (r, c₀) points, and the ±√2 flatness ≥ 0.9706 on all of them.

**Held, not merged:** stages 3 (`inbox/2026-11-30_1735_…stage3-operator.md`, 9f7a5cb9…), 4 (`…1745…stage4-scale-region.md`, 5fe11b8c…), 5 (`…1755…stage5-synthesis.md`, 240769b0…). Stage 3 FAILS substantively (its operator test is the full-information value, used as the design rule under noise; audit check: noisy δΔ 186.3 vs full-information D₁δcos²_G 8.9 on a toy); 4 and 5 depend on stage 3 and on Prop. 1.5. Fixes are listed for the deriver in the audit relay.

## Status of each item
| Item | Status |
|---|---|
| Definition 1 (per-step efficiency ε = Δ/c), §0 | merged [definition]; the training reading is [model: stationary per-step decrease] (BEST_STEP L191) |
| Prop. 1.1, Cor. 1.2 | merged [exact for Φ₁; pointwise]. **A1:** Cor. 1.2 needs the estimate in the form ĝ = ΨᵀÊ/n (squared error); for other ĝ, ê_k := v_kᵀ(Ψ-preimage) is defined on range(Ψᵀ) only. |
| Prop. 1.3 | merged [exact for Φ₁; pointwise; (H1) for x]. **A2:** "𝔼X = 0 when 𝔼[η | x] = 0" is replaced by "𝔼X = 0 when 𝔼[η | x, P̃] = 0, i.e. the operator P̃ (and any scale) is fixed before the reading (predictable) and the reading is conditionally unbiased". If P̃ or the scale is read on the same batch, 𝔼X ≠ 0 (audit check: 3.09 ± 0.02). The information term is in the step's own metric P̃GP̃ (with a predictable scale s: s²P̃GP̃), and the operator term is at the true x, so no information enters O. |
| Prop. 1.4 | merged [exact for Φ₁ with P̃ = G⁺; squared error; any law with 𝔼|E|² < ∞]. **A3:** the closing remark's Theorem-12 form 𝔼Var = σ²ς²/(σ² + ς²) needs Theorem 12's full hypothesis (𝔼[e_k | 𝓘] depends on 𝓘 only through ê_k and is affine in it), not only affinity. |
| Prop. 1.5 (telescoped shortfall) | **NOT MERGED.** J̄ (Theorem 9, a function of a step chosen from 𝓘) is evaluated at target-dependent steps (d_op = −P̃x, d_GN = −G⁺x), where it is not the expected objective of those steps; and the term named "region at order 1", J̄(d_GN) − J̄(d_(1)), mixes information (x against ḡ) with region. Fix for the deriver: write the chain in J with full-data d_(1), d_(k), d_B (Theorem 10.4; the bench reference d*, charter §2), or insert −G⁺ḡ between −G⁺x and d_(1) and name each term accordingly. |
| §3 items 1–3, §4 O1-a, O1-c | merged; item 1's "every information source" is under A2's predictable-operator hypothesis |
| Lemma 2.0, Prop. 2.2 | merged [exact under H_aff]. **A3** applies: H_aff = Theorem 12's full hypothesis per mode (only through the mode's own reading, affine). Without it Lemma 2.0's general form is law-free as stated. |
| Theorem 2.1 | merged [exact for ε(b) = Δ₁(b)/(3F(b + c₀)) under H_aff and the exact operator; cost 3F per base batch, FL1 §2]. Proofs re-derived: pseudo-concavity (concave increasing over positive affine), b² = r c₀, the general equation, the b → 0⁺ sign. |
| Props. 2.3, 2.4 | merged. **A4:** Theorem 5W(b)'s excess formula needs S invertible (else K on range(S)). **A5:** the memory price is state memory per parameter: per-direction gains +2 weight-sized vectors (plus the transported prior's state, DESIGN M2, if used); pooled O(1) per tensor. |
| §4 (CE) | merged as stated (weight-space form; affine model labelled [truncation: Theorem 13 at m = 1]) |
| §5 O2-a | merged. **A6:** the MSE gains cited (OH1 v4, 0.3–0.4) are the object of the open MSEgap miss (OH1v4MSE_theory.md; MSEgap_theory.md) and are not to be used as a reading of r on MSE until MSEgap is scored with its R-H2b diagnosis. |

**Reading rule for every stage-1/2 quantity (A7, from ESTIMATORS E10 "For contracts").** Δ₁, I, O, X, b* and Lemma 2.0 drop R (R dropped, order 1, kernel at θ, L22). They are read as one-step decreases only at steps where the order-1 step is inside R and the cap does not bind; where it binds (OH1 v4 MSE: 77–93 of the first 99 steps; CE: 27 of 600, all k ≤ 100; facts, 1–2 seeds, preliminary) the step is the minimiser on [0, ρ(u)) (E10 item 2) and these formulas are properties of the model, not of the loss.

**A8 (scope).** Every result here is one step at one state (BEST_STEP L191); none ranks optimizers over training. Squared-error mode forms do not carry to cross-entropy (L189).

**RULINGS obeyed:** L9/L19 (cap = edge of R; R dropped is labelled, A7); L21 (order 1, degree 1 labelled; no damping or fraction input); L22 (kernel at θ labelled); L23 (law-free, H_aff named; gains are second-moment ratios); L189; L191.

---

# Stage 1 (verbatim source; Prop. 1.5 not merged, see header)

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

---

# Stage 2 (verbatim source; corrections in the header)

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
