# The per-flop derivation (stages 1–5 merged; Prop. 1.5 revised)

Merged by theory_admin:tm4 (audit fork, separate from the deriving fork; charter §9 "derivations ... get an independent audit"; precedent ESTIMATORS E11, MEMORY_GAIN 5W), 2026-11-30. Owner directive: CHARTER L422 "The theory is the novel part: derive, don't recombine".

**This header outranks the text below.**

**Merged 2026-12-01 (theory_admin:tm5, expert fork theory2; records, not theory):** §R1, the MSEgap arm A fact for A6 (`inbox/merged/2026-11-30_1730_theory-admin-tm4_msegapA-note-for-PERFLOP-A6.md`, md5 c2db848bebb1536121fcd40e500ef8b0), with its interpretation narrowed by BESTGAIN rev 1.5's scoring; §R2, the design-scout candidate predictions (`inbox/merged/2026-11-30_1602_theory-admin_design-scout-predictions.md`, md5 5f19f05f374db4091a91680d78daa9b5) with its cost correction (`inbox/merged/2026-11-30_1620_theory-admin_design-scout-predictions-cost-correction.md`, md5 1b6ec26259ce67431f287a15cbb35e08) applied. Both sections are at the end of this file. Admin corrections A1–A8 were written by the audit fork; the substantive statements are unchanged except where a correction narrows a hypothesis.

**Sources (md5):**
- Stage 1: `inbox/merged/2026-11-30_1715_theory-admin-tm4_derivation-stage1-objective.md` (624d41c960d43c8d1f6d7c88333d6250).
- Stage 2: `inbox/merged/2026-11-30_1725_theory-admin-tm4_derivation-stage2-information.md` (f935655094940159ec3af3971ae74a5f).
- Deriver's checks: `$SCRATCH/hn_logs/held/admins/theory4/derivation/check_stage12.py` (7267e09e…).
- Audit's independent checks: `$SCRATCH/hn_logs/held/admins/theory4/derivation_audit/audit_checks.py` (md5 5198fb361c3c6d2ab6166791c2dfa798), output `audit_checks_output.txt` (md5 70bdd1f1701266a2f502f9280f9ab876): Props 1.1/1.3 identities to 1e-13 on sparse, Student-t3 and skewed laws; 𝔼X ≈ 0 (−0.003) for a predictable P̃ and 3.09 ± 0.02 when P̃ is read on the same batch; Theorem 2.1's b* = √(r c₀) on 25 (r, c₀) points, and the ±√2 flatness ≥ 0.9706 on all of them.

**Stages 3–5 and Prop. 1.5 (merged 2026-11-30 by theory_admin:tm5, check fork, separate from the deriving fork).** Source: `inbox/merged/2026-11-30_1735_theory-admin-tm5_perflop-stages3-5-rev.md` (md5 as deriver's draft 9a710d7cbf2b3866735cd7c9142b222c; after check fixes C1–C10 6458bd1aea84521f155bbfe94f15528a). It supersedes tm4's held drafts (`inbox/merged/2026-11-30_1735…stage3-operator.md` 9f7a5cb9…, `…1745…stage4-scale-region.md` 5fe11b8c…, `…1755…stage5-synthesis.md` 240769b0…) and the unmerged Prop. 1.5 below; it answers tm4's two audit findings (Prop. 1.5 evaluated J̄ at target-dependent steps; stage 3 valued operators at full information: noisy δΔ 186.3 vs D₁δcos²_G 8.9). Deriver's check `$SCRATCH/hn_logs/held/admins/theory5/perflop_rev/check_stage3rev.py` (4d1e8c48…); independent check `$SCRATCH/hn_logs/held/admins/theory5/perflop_check/check_perflop_tm5.py` (md5 a876ba92927f0b258a6344f4c11a6ac6), output md5 2b1f7bf6e1f3be50cd352e35d0e0459a; record `perflop_check/CHECK.md`. Check corrections C1–C10 (text-only narrowings: Prop. 3.3 needs δc > 0 for the ratio form; Prop. 4.4(2)'s loss is min_{[0,ρ̂]} h − inf h; Prop. 4.3's same-batch-scale mark "[exact in sign]" → [open]; Prop. 4.1 per-order increment grows with k; hypotheses made explicit in 1.5(b), 3.2′, 3.5, 4.3; CG primal reuse). The tm4 A6 note (`inbox/merged/2026-11-30_1730_theory-admin-tm4_msegapA-note-for-PERFLOP-A6.md`) is merged as a fact in §R1 below (2026-12-01).

## Status of each item
| Item | Status |
|---|---|
| Definition 1 (per-step efficiency ε = Δ/c), §0 | merged [definition]; the training reading is [model: stationary per-step decrease] (BEST_STEP L191) |
| Prop. 1.1, Cor. 1.2 | merged [exact for Φ₁; pointwise]. **A1:** Cor. 1.2 needs the estimate in the form ĝ = ΨᵀÊ/n (squared error); for other ĝ, ê_k := v_kᵀ(Ψ-preimage) is defined on range(Ψᵀ) only. |
| Prop. 1.3 | merged [exact for Φ₁; pointwise; (H1) for x]. **A2:** "𝔼X = 0 when 𝔼[η | x] = 0" is replaced by "𝔼X = 0 when 𝔼[η | x, P̃] = 0, i.e. the operator P̃ (and any scale) is fixed before the reading (predictable) and the reading is conditionally unbiased". If P̃ or the scale is read on the same batch, 𝔼X ≠ 0 (audit check: 3.09 ± 0.02). The information term is in the step's own metric P̃GP̃ (with a predictable scale s: s²P̃GP̃), and the operator term is at the true x, so no information enters O. |
| Prop. 1.4 | merged [exact for Φ₁ with P̃ = G⁺; squared error; any law with 𝔼|E|² < ∞]. **A3:** the closing remark's Theorem-12 form 𝔼Var = σ²ς²/(σ² + ς²) needs Theorem 12's full hypothesis (𝔼[e_k | 𝓘] depends on 𝓘 only through ê_k and is affine in it), not only affinity. |
| Prop. 1.5 (telescoped shortfall) | **Superseded by Prop. 1.5 (revised), merged in the Stages 3–5 section below** (tm5, 2026-11-30). The finding that kept it out:  J̄ (Theorem 9, a function of a step chosen from 𝓘) is evaluated at target-dependent steps (d_op = −P̃x, d_GN = −G⁺x), where it is not the expected objective of those steps; and the term named "region at order 1", J̄(d_GN) − J̄(d_(1)), mixes information (x against ḡ) with region. Fix for the deriver: write the chain in J with full-data d_(1), d_(k), d_B (Theorem 10.4; the bench reference d*, charter §2), or insert −G⁺ḡ between −G⁺x and d_(1) and name each term accordingly. |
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
Numerical checks: `$SCRATCH/hn_logs/held/admins/theory4/derivation/check_stage12.py` (md5 7267e09e…), output `check_stage12_output.txt` (md5 e3c3b95b…), login node CPU, seconds.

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

**Proposition 1.5** — superseded; see **Prop. 1.5 (revised)** in the Stages 3–5 section below (the earlier text evaluated J̄ at target-dependent steps; header).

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
- O2-a. r_k (or its pooled, W-weighted form R_W = tr(WΣ_ς)/tr(WS)) and A at saved states, both losses. **Not settled by a running task.** Partly measured: F5/ppool gains along SOAP and OH1 v4 (g ≈ 0.1 CE late, 0.3–0.4 MSE; g = P/S so r = (1 − g)/g pooled, preliminary, wrong weight W = I). ESTIMATORS E6's isotropy is pending. [2026-12-01: E6's isotropy (s ≪ r) stays [open], not measured; the different single-ratio hypothesis Σ ∝ S is contradicted by saved data, see E6 (theory_admin:tm5, expert fork theory2, 2026-12-01; §9 check fork corrected "E6's isotropy: contradicted").]
  - Settled from saved data [fact, plug-in, preliminary]: on MSE, R_W with W = G̃⁺ (λ̂, diagonal in SOAP's basis, one step) is above R_I at all three MSEgap-B states (0.341 / 0.431 / 0.775 against 0.173 / 0.144 / 0.611 at k = 60 / 100 / 300; gaincheck, `$SCRATCH/hn_logs/held/masters/theory5/gaincheck/RESULT.md` md5 e0406457…). On CE at W = I, the late per-tensor ratio (1 − g)/g = tr Σ/tr P varies about 3–18 across tensors (OH1 v4 arm 1, seeds 5 and 6, k > 300; per-tensor medians, §9 check fork recomputation). So no single r serves every W; r must be read in the design's own metric.
  - Still open; a test request for the active administrator (saved states, no training run; not run here because it takes more than seconds of CPU): at saved states, compute R_W for W = P̃GP̃ and G̃⁺ with G applied by jvp/vjp (not λ̂), and s = ḡᵀP̃ΣP̃ḡ/(ḡᵀP̃ḡ)² against r (E6). Inputs: CE from the BESTGAIN `states_ce` (per-sequence gradients recomputed at θ; ḡ from a disjoint pool); MSE from the MSEgap-B states. What must be recorded is as gaincheck RESULT.md items 1–3. Prediction (fact-based, 55%): R_W with W = P̃GP̃ is above R_I on both losses. Request file: `../active/inbox/2026-12-01_1345_theory-admin_E6-RW-s-vs-r.md`.
- O2-b. c₀ of each candidate design (operator + scale + overhead, FL1 units): a computation from the code, not a measurement.
- O2-c. The weighted gain and its heterogeneity term under W = G⁺ or P̃GP̃: **MSEgap** settles g*_W vs g*_I on MSE (5W §4(b)) at arm B's states; **D4** settles the per-step value of the 5W gain on SOAP (CE) — both bear on Proposition 2.3.
- O2-d. The drift q (prior-variance growth per step) with and without transport: **D6** (w_a vs w_b, CE) settles the transport part of it.
- O2-e. Whether H_aff holds (degree 1 enough) on the bench: [open], BEST_STEP §9's toy needed degree 3; no running task.

## 6. RULINGS obeyed (BEST_STEP)
L23 (no distributional form; no per-mode trust levels): Lemma 2.0's general form and Prop. 2.2's sign are law-free; H_aff is named where its closed form is used; the gains are computed second-moment ratios (Theorem 5/5W), not trust levels; the W-weighting is a labelled design choice (CHARTER L409). L21 (no partial sum is a result): order 1 and degree 1 labelled. L189: §4. L191: Theorem 2.1 is per step; Prop. 2.2's multi-step remark is [model].

---

# Stages 3–5 and Prop. 1.5 (revised; merged 2026-11-30, theory_admin:tm5; source and check in the header)

**Scope (BEST_STEP L191, L24).** Everything below is one step at one state. "Accuracy per flop over training" is not a theory object; reading ε = Δ/c as such is [model: stationary per-step decrease]. The best step and d_B are references, never computed in training (L24).

## Prop. 1.5 (revised): where the shortfall sits

**Setting.** State θ; full-data objective J (the bench's stand-in set, charter §2); d̂ = d̂(𝓘) the step; d* the full-data best step in R (Theorem 10.4's case; J* = inf_R J, used as a limit when not attained, BEST_STEP §4); d_B the batch best step (§7). d_(k): minimiser of the full-data order-k objective Φ_k on the closure of R (least norm, DESIGN §1; the limit of a minimising sequence where the infimum is not attained [check fix C10]), k a parameter. x = ∇L(θ) (full data); d_op(s) = −sP̃x; d_GN = −G⁺x. Off R, J is the network's own objective (BEST_STEP §5), so every term is defined.

**(a) [exact; d̂ ∈ R; d_B exists for each 𝓘 and is a measurable choice (Theorem 10.2's hypothesis)].**
  𝔼J(θ + d̂) − 𝔼J* = [𝔼J(θ + d̂) − 𝔼J(θ + d_B)] + [𝔼J(θ + d_B) − 𝔼J*],
expectations over the joint law of the targets and 𝓘. Both brackets are ≥ 0: the first by Theorem 10.2, the second because J(θ + d_B) ≥ J* pointwise. The second is the shortfall no rule that sees only 𝓘 can remove (information-limited); the first is what a design can still gain.
*Proof.* Add and subtract; signs as stated. ∎

**(b) [exact identity, pointwise in the targets; signs not fixed except the last].** For a step of the form d̂ = −sP̃ĝ with P̃ and the scale s predictable (fixed before the reading) [check fix C6]:
  J(d̂) − J* = [J(d̂) − J(d_op(s))] + [J(d_op(s)) − J(d_GN)] + [J(d_GN) − J(d_(1))] + [J(d_(1)) − J(d_(k))] + [J(d_(k)) − J*]
(writing J(d) for J(θ + d)), named **information** (estimate against x, same operator and scale), **operator + scale** (full information), **region at order 1** (d_GN against the order-1 minimiser on R, both full information), **order** (1 → k), **order-k to best** (≥ 0 since d_(k) is in the closure of R and J is continuous).
- At order 1 (J → Φ₁, R dropped) and E[η | x, P̃, s] = 0, the expectation of the information term is ½s²𝔼ηᵀP̃GP̃η, and the operator term at s = 1 is O of Prop. 1.3; pointwise, Φ₁(−sP̃ĝ) − Φ₁(−sP̃x) = ½s²ηᵀMη + sηᵀP̃(sGP̃ − I)x, whose second (interaction) term at s = 1 equals Prop. 1.3's X = ηᵀP̃G(P̃ − G⁺)x (since P̃GG⁺x = P̃x for x ∈ range(G)). [exact for Φ₁]
- (b) is the charter §3 stage-3 split made exact, with region and order separated. It is an identity, not a bound. It uses full information in every term except the first, so it is computable only by the theory or on the bench's stand-in set (charter §2), never in training (L24).

---

# Stage 3 (revised): the operator under noise

Setting, G, x, ĝ = x + η, Φ₁, D₁ = ½xᵀG⁺x, M := P̃GP̃ as PERFLOP stage 1 §1 **[truncation: order 1, R dropped, kernel at θ not at the end of the step (L22)]**. All expectations are conditional on 𝓘_{t−1}; "predictable" = fixed by 𝓘_{t−1}, before the reading (A2).

**Theorem 3.1 (best linear rule) [exact for 𝔼Φ₁; second moments finite; any law].** Over d = −P̃ĝ with P̃ predictable (any P × P matrix; the scale is absorbed in P̃), 𝔼[Φ₁(d) − Φ₁(d_GN)] = ½𝔼‖P̃ĝ − G⁺x‖²_G is minimised by P̃* = G⁺K, K = 𝔼[xĝᵀ](𝔼[ĝĝᵀ])⁺ (uncentred moments), unique on range(G) (any map into null(G) may be added; least norm drops it, BEST_STEP Th 5.6).
*Proof.* With R = G^{1/2}: ½𝔼|RP̃ĝ − RG⁺x|², least squares in Q = RP̃; normal equations Q𝔼ĝĝᵀ = RG⁺𝔼xĝᵀ; Q determines P̃ on range(G). ∎ (tm4's toy: G⁺K 7.98 vs best of 30 perturbations 9.85.)
- **Reading (corrected, CHANGES 3).** If the uncentred second moments of x and η are diagonal in G's eigenbasis and 𝔼x_kη_k = 0, then p_k = χ̃_k/λ_k with **χ̃_k = 𝔼x_k²/(𝔼x_k² + 𝔼η_k²)** (uncentred). It equals Theorem 12's σ_k²/(σ_k² + ς_k²) only when the prior mean of x_k is 0; with a known prior mean the better rule is affine (prior mean + gain × innovation, DESIGN M3), which is outside this linear class. **[truncation: diagonal second moments, for the p_k form only]**. Check: 0.559 uncentred vs 0.555 centred on one coordinate (output line 3).
- **No damping in the operator** (stands): the shrinkage that keeps small-λ directions from amplifying noise is a moment ratio of the information, not an operator constant (L21). It is a computed ratio, not a tuned trust level (L23). A *design* that uses a per-direction weight of this kind is a labelled design choice under the owner's 2026-11-30 answer (1) on per-direction weighting (CHARTER appendix); a per-kernel-mode reading on CE is not claimed (L189).

**Proposition 3.2′ (the value of a predictable operator under noise) [exact for 𝔼Φ₁; P̃ symmetric (stage 1 setting, so dᵀGd = s²ĝᵀMĝ) [check fix C9]; P̃ and s predictable; any law with finite second moments; no conditional-unbiasedness needed].** For d = −sP̃ĝ,
  𝔼[−Φ₁(d)] = s𝔼[xᵀP̃ĝ] − ½s²𝔼[ĝᵀMĝ],
maximised over s at **s* = 𝔼[xᵀP̃ĝ]/𝔼[ĝᵀMĝ]** with value
  **Δ*(P̃) = ½(𝔼xᵀP̃ĝ)² / 𝔼ĝᵀMĝ.**
If 𝔼[η | x, P̃] = 0: numerator 𝔼xᵀP̃x, denominator 𝔼xᵀMx + 𝔼ηᵀMη. At η = 0 and fixed x, Δ* = D₁cos²_G(−P̃x, d_GN) (ESTIMATORS E11; x ∈ range(G)), i.e. tm4's Prop. 3.2 is the full-information case only.
*Proof.* Φ₁(d) = xᵀd + ½dᵀGd; substitute; quadratic in s with positive leading coefficient when 𝔼ĝᵀMĝ > 0. For η = 0: xᵀP̃GG⁺x = xᵀP̃x since GG⁺x = x, and (xᵀP̃x)²/(xᵀMx·xᵀG⁺x) = cos²_G. ∎ Check: formula equals the empirical mean at s* to 4 digits for a diagonal P̃ and G⁺ (output lines 1–2); noisy values 12.73 and 42.45 vs full-information 18.32 and 51.62.
- **Where the form breaks (checklist 2).** (i) 𝔼ĝᵀMĝ → 0 (u in or near null(G); for CE, Ψu ≠ 0 does not give uᵀGu > 0, E11 (H3)): s* and Δ* are undefined/unstable; a decision may not be read there. (ii) Δ* is for a **predictable** s; s read on the same batch is not s* and its value is not Δ* (MEMORY_GAIN Lemma 0(ii) vs Theorem 1). (iii) The moments are conditional on 𝓘_{t−1} at one state; a plug-in from a window drifting over steps is [truncation: constant moments over the window] (MEMORY_GAIN Th 3(iv)).

**Proposition 3.3 (marginal test) [exact for the per-step ratio].** A change adding δΔ at cost change δc (c, c + δc > 0) raises ε = Δ/c iff cδΔ > Δδc; for an extra cost δc > 0 this is δΔ/δc > Δ/c (for δc < 0 the ratio inequality reverses) [check fix C1]. *Proof.* (Δ + δΔ)/(c + δc) > Δ/c ⟺ cδΔ > Δδc, multiplying by c(c + δc) > 0. ∎
- **For an operator change, δΔ is the noisy value**: δΔ = Δ*(P̃₂) − Δ*(P̃₁) at each one's own predictable scale (Prop. 3.2′), or at s = 1 by Prop. 1.3: δΔ = −δO − δI − δX. **Not** D₁δcos²_G (full information), which over- or under-states it by the change in the noise terms (tm4 toy: 186.3 vs 8.9 at s = 1; this check: 29.72 vs 33.30 at s*).
- **Scope:** exact for one change against the current design. A sequence of such changes is not shown to reach the maximum of ε, since pieces interact (M, X and c₀ change with each) [open].

**Proposition 3.4 (cost classes) [count, FL1 convention; per weight matrix a × b, N_t tokens per batch; a forward costs ≈ 2abN_t in that layer].**
| piece | matrix-product flops per step (per layer) | ratio to the layer's forward | extra state |
|---|---|---|---|
| diagonal in a fixed basis | 0 | 0 | +1 per parameter |
| diagonal in a rotated Kronecker basis (rotate in, rotate out) | 2 × 2ab(a + b) = 4ab(a + b) | 2(a + b)/N_t | a² + b², +1 per parameter |
| Kronecker factor statistics (two Grams per step) | 2ab(a + b) | (a + b)/N_t | a² + b² |
| factor eigendecomposition, refresh every ρ_f steps | c_eig(a³ + b³)/ρ_f (not a matrix product; c_eig an implementation constant) | c_eig(a³ + b³)/(2abN_tρ_f) | — |
| sampled-output backward (DESIGN §4) | ≈ 2F per estimate (whole network) | 2/3 of a training pass | — |
| CG on the batch | ≈ 4F per iteration (tangent ≈ 2F, backward ≈ 2F, with the primal forward computed once and reused across iterations [check fix C5]); iterations grow with the condition number | unbounded | 2–3 vectors |
- At a = b = d the rotated-basis row is 4d/N_t of the layer's forward. The decrease side (Δ* per class) is not given by the theory [open, measured at states].
- Published SOAP, Muon, Adam are points on this table, measured as references (CHARTER appendix, "derive, don't recombine" (2)); no class is chosen because a published optimizer uses it.

**Proposition 3.5 (block-diagonal operators) [exact for Φ₁].** For P̃ = blockdiag_μ(G_μ⁺), O(P̃) is Prop. 1.3's O; O = 0 for every x ∈ range(G) iff (P̃ − G⁺)x ∈ null(G) for every x ∈ range(G) (P̃ acts as G⁺ on range(G) up to null(G)) [check fix C7], which holds when G is block-diagonal **[truncation: cross-tensor blocks dropped]** (same truncation as MEMORY_GAIN 5W(c)).

**What stage 3 decides.** (1) The operator carries no damping constant; shrinkage is information (Th 3.1). (2) An operator piece is bought by Prop. 3.3 with its **noisy** value Δ* (Prop. 3.2′), measured or computed from moments at states, and δc from Prop. 3.4. (3) The direction stays order 1 (DESIGN Q4); raising it is [open].

**Open.** O3-a: Δ* (not only cos²_G) per structure class at saved states, both losses, with x ≈ g_D (D1 rev 2 measures c²_op on block μ with information held equal — the full-information part only). O3-b: near-diagonality of the second moments in G's eigenbasis; zero-prior-mean condition for χ̃ = χ. O3-c: c_eig and the refresh lag (P7, scored).

---

# Stage 4 (revised): the scale along u and the edge of R

**Setting.** u fixed by 𝓘. h(s) = J̄(θ + su) − J̄(θ) (J̄ given 𝓘; u, s 𝓘-measurable, so Theorem 9 applies). The cap is the edge of R, part of the target (L9, L19; ESTIMATORS E10 items 1–2). φ_k: DESIGN O5's order-k line model **[truncation: order k, a parameter; squared error]**; its computable form uses batch coefficients a_j (j ≥ 2 from the batch residual, no filter, DESIGN O5) **[batch estimate]**. ρ̂: an estimate of ρ(u), labelled, rough where R is not the decision's object (CHARTER appendix "R is not the focus"; factor 2).

**Proposition 4.1 (cost of an order-k scale) [count, FL1 §4, not re-derived here].** series_flops(k) = [(1 + 2k)(1 − a) + (k + 1)(k + 2)a/2]·F, a the attention share (0.0833 on the bench); order 1 (one jvp) ≈ 3F; each further order ≈ [2(1 − a) + (2k + 3)a/2]F, i.e. ≈ 2F at low k and ≈ 4F per order at k = 24 (the attention part grows linearly in k) [check fix C4]. A root-test estimate ρ̂_K at K = k comes with the same coefficients at no extra matrix-product cost.

**Proposition 4.2 (when a higher order pays) [exact for the per-step ratio; Prop. 3.3].** Raise k → k + 1 iff 𝔼[h(s_k) − h(s_{k+1})] > ε·(series_flops(k + 1) − series_flops(k)).
- Fact (not theory; F19, CE θ_150, 1 seed, preliminary): along SOAP's step order 1 misses the real loss by 3.21e-4, order 2 by 3.2e-6.
- **CE (CHANGES 5):** O5 is proved for squared error. On CE the line series of the loss has, besides the outputs' sources, the zeros of each point's loss softmax denominator (DESIGN L48 scope note); φ_k may diverge before ρ(u). The cap is still ρ(u) (R is defined on the outputs, BEST_STEP §3); the order-k scale on CE needs the loss series' own radius **[open]**.

**Proposition 4.3 (the scale's target) [exact for 𝔼Φ₁, predictable P̃; CHANGES 4].** With full information and the exact operator, O4's η* = 1 (DESIGN O4 identity): the scale is right at order 1, and only the region, order and order-k-to-best terms of Prop. 1.5(b) remain. Under noise, the order-1 target for a predictable scale is s* of Prop. 3.2′. If 𝔼[η | x, P̃] = 0 and 𝔼xᵀP̃x > 0, s* = 𝔼xᵀP̃x/(𝔼xᵀMx + 𝔼ηᵀMη) is below the full-information ratio 𝔼xᵀP̃x/𝔼xᵀMx (= 1 for P̃ = G⁺) whenever 𝔼ηᵀMη > 0 [check fix C8] — shrinkage of the step, not a bias. A scale read on the step's own batch is a ratio of single readings: it is not a predictable estimate of s*, and its value is not Δ* (Lemma 0(ii)'s excess S(ŝ − s*)² holds only for a predictable scale); neither the sign nor the size of its bias is derived for this estimator — MEMORY_GAIN Theorem 1 is about the clipped gain, a different estimator [open] [check fix C3: the draft's "[exact in sign]" is not supported]; a scale read on the next training batch breaks the setting (ESTIMATORS E2).

**Proposition 4.4 (the value of R's precision) [exact].**
1. If the minimiser s̃ of the step's objective along u has s̃ < ρ(u) and ρ̂ ≥ s̃, the step does not depend on ρ̂.
2. If the cap binds (s̃ ≥ ρ(u)), the step is the minimiser on [0, ρ(u)) (E10 item 2); a step capped at ρ̂ < ρ loses min_{[0, ρ̂]} h − inf_{[0, ρ)} h ≥ 0 (equal to h(ρ̂) − h(ρ⁻) only when h decreases on [0, ρ)) [check fix C2]; at ρ̂ ≥ ρ the step may leave R and is classified "left R or unclassified" (E10 item 5 (i)), not "inside".
3. So R is computed to the precision the binding steps need, and only where a cheap certificate cannot show s̃ < ρ(u).
*Proof.* (1) inactive constraint; (2) E10 items 2, 5; h is continuous on [0, ρ). ∎
- **Where the first-order form breaks (checklist 2).** The loss in (2) is ≈ h′(ρ⁻)(ρ − ρ̂) only when h′(ρ⁻) is not small; when the unconstrained minimiser sits just beyond ρ, h′(ρ⁻) → 0 and the loss is second order, so a precision requirement derived from the first-order form overstates the need there. An overestimate has no first-order form at all (classification, not a decrease).
- **Cost.** ρ̂ at K = 24 or 32: series_flops(K) = 72.0F or 106.3F (FL1 §4) [count]. Cheap certificates: one hidden layer of tanh, r(p) from a jvp (BEST_STEP Th 2); elsewhere a linearised bound (DESIGN O6) **[truncation: source inputs linearised]**; on the pre-LN bench 1/m̂ (H1_removable_sources.md, exact where G′ holds); its per-step cost [open].
- **Facts (not theory), binding frequency:** OH1 v4 CE arm 1 seed 5: 27 of 600 steps capped, all k ≤ 100; MSE arms 1–2 seeds 5–6: 77–93 of the first 99 steps, 0 after k = 300; F21: CE batch root test within factor 2 of the order-32 pool reference at 40/40 points, MSE not (up to 75.84×, 13/40). All preliminary.

**What stage 4 decides.** Order-1 scale by default, its target s* (predictable); order raised only by Prop. 4.2 with measured shortfalls (USER_RULES B2: k a parameter); R computed where the step can reach it, to the binding steps' precision; on CE an order-k scale waits for the loss series' radius.

**Open.** O4-a: 𝔼[h(s_1) − h(s_k)] (D3 at order 1 vs the real-loss optimum along SOAP's u, 6 CE states; MSE not run). O4-b: same-batch scale vs s* (D3's η*_B / η*_m / η*_D). O4-c: a cheap certificate of s̃ < ρ(u) on the pre-LN bench. O4-d: the CE loss-series radius.

---

# Stage 5 (revised): synthesis — design guidance, not theory

Everything here is one step at one state; the training reading is [model: stationary per-step decrease] (L191). The template in §3 is **design guidance resting on the exact items it cites**, not a theory result.

## 1. Problem
Maximise ε = Δ/c over computable rules (stage 1, Def. 1). Reference: d_B (Theorem 10), the information-limited target; Prop. 1.5(a) splits the shortfall into the part a design can remove (≥ 0) and the part no rule seeing 𝓘 can remove (≥ 0).

## 2. Structure, with each item's mark
1. **Separation, where it holds.** Among linear predictable rules the optimum is G⁺K (Th 3.1) [exact, second moments]: estimate, then exact operator. For a **structured** P̃ (what cost allows) the information is weighted by M = P̃GP̃ and the interaction X ≠ 0 in general, so information and operator choices couple (Prop. 1.3, 3.2′). Damping belongs to the information side.
2. **Information currency.** With the exact operator, ½Σ_k MSE_k over fitted kernel modes, λ-free (Cor. 1.2, Prop. 1.4; squared error) [exact, Φ₁]; with P̃, weight M plus X.
3. **Data per step.** b* = √(r c₀) (homogeneous modes, A = 0), Th 2.1(3) in general, smallest batch when A ≥ c₀Σσ_k⁴/ς_k² [exact under H_aff, order 1]. First-order note: Th 2.1 is exact for its objective; its use needs r measured — the MSE pooled gains are not a reading of r until MSEgap is scored with its R-H2b diagnosis (A6; tm4 note, merged as §R1 below, 1 seed, preliminary).
4. **Memory.** Zero matrix-product flops; lowers prior variance, raising Δ at fixed b (Prop. 2.2) [exact under H_aff]; priced in state memory; per-direction vs per-tensor by Prop. 2.3 [exact, second moments]; current reading excluded (MEMORY_GAIN §4).
5. **Operator.** Each class bought by Prop. 3.3 with its **noisy** value Δ* (Prop. 3.2′), not D₁δcos²_G.
6. **Scale.** Order 1, target s* (Prop. 4.3); order raised by Prop. 4.2; on CE an order-k scale is [open].
7. **Region.** The cap is the edge of R, always (L9); its precision is spent where the step reaches it (Prop. 4.4).

**Marginal rule, scoped.** Each piece is added while its marginal noisy decrease per flop exceeds the current ε (Prop. 3.3). This is exact for one addition at a time; whether greedy addition reaches the maximal ε is [open] (pieces interact through M, X, c₀).

## 3. Template update (design guidance; every constant measured or computed)
1. Read b* base batches (Th 2.1; r from the memory's sums, W-weighted, O2-a; c₀ from the code's count).
2. ĝ = m⁻ + g(ν), predictable gain, current reading excluded (MEMORY_GAIN Th 3/5/5W); m⁻ the transported prior (DESIGN M2, order k_T a parameter; D6 measures its value).
3. Apply P̃ in the cheapest class passing Prop. 3.3 with Δ*; no damping constant.
4. Scale by a predictable estimate of s* (Prop. 4.3; E2), order raised only by Prop. 4.2.
5. Cap at the edge of R where reachable (Prop. 4.4), estimate labelled.
Truncations: order-1 direction (Q4), order-k scale, kernel at θ (L22), degree-1 gain (H_aff, Th 13 m = 1), structured G, per-tensor pooling, n → ∞ in c_B, constant moments over averaging windows. None is "the result" (L21). OWNER QUESTIONs: none raised by the template itself (no distributional model, damping, fraction or per-mode trust level); a per-direction shrinkage of gains (MEMORY_GAIN Th 7) would raise one if a contract proposes it.

## 4. Open quantities
| id | quantity | running task that settles (part of) it |
|---|---|---|
| O1-a | D₁, I, O, X at states | D3 (scale split, CE), D1 rev 2 (operator, full-information part, block μ), D6 (I for memory, CE); X by none |
| O1-c/O3-b | conditional unbiasedness (X = 0); diagonal second moments; zero prior mean (χ̃ = χ) | none |
| O2-a | r (W-weighted), A | none (pooled W = I readings, preliminary; MSE held by A6) |
| O2-b | c₀ per design | computation from code |
| O2-c | heterogeneity of χ under W | MSEgap (MSE), D4 (CE) |
| O2-d | drift q with/without transport | D6 (CE) |
| O2-e | H_aff | none |
| O3-a | Δ* per structure class (noisy), refresh lag | D1 rev 2 (full-information part only), P7 (lag) |
| O4-a/b | order shortfall; same-batch scale vs s* | D3 (CE) |
| O4-c/d | certificate on the pre-LN bench; CE loss-series radius | none |
| O5 | whether greedy marginal addition reaches max ε | none |

## RULINGS obeyed (BEST_STEP, verbatim refs)
L9/L19 "The only cap is the edge of R": Prop. 1.5 (d_(k), d* in the closure of R), Prop. 4.4; no fraction (the 0.999 guard not used). L21 "No damping value, radius or fraction as an input ... no partial sum is a result": Th 3.1 (damping is information), order k a parameter, every truncation labelled. L22 "the kernel is the one at the end of the step": kernel at θ labelled throughout; Prop. 1.5(b)'s J-terms use the real objective. L23 "No distributional form (no Gaussian) ... No per-mode trust levels": second moments only, any law; χ̃_k a moment ratio; per-direction design weighting labelled as the owner-allowed design choice. L24: d*, d_B, Prop. 1.5(b) are references, not computed in training. L189: no CE per-mode claim; CE scale [open]. L191: per step; training reading [model].


# Records merged 2026-12-01 (theory_admin:tm5, expert fork theory2): not theory
Both sections below are records: facts with their labels, and design guidance that cites existing statements. Neither adds a theory statement. End-loss and per-flop-over-training numbers are fact-based (BEST_STEP §8 L191). The inbox files are unchanged (md5s in the header); they moved to `inbox/merged/`. Gate notes that cite their old paths (`../active/gates/notes/DSCOUT_theory.md` L2, `../active/gates/notes/MSEgap_theory.md` L842) refer to the same files by md5.

## §R1. MSEgap arm A, for A6 (fact, 1 seed, MSE, preliminary; fact-based, not theory)
- **Fact (checked against the note's sources).** Arm A replays OH1 v4 arm 1's (ppool) gain level as a predictable block schedule; the logged g equals the schedule over 11980 tensor-steps. End/floor at k = 600: arm A 11.6658; arm 1 (ppool) 11.3533; arm 2 (const 0.1) 3.9891. Sources: `$SCRATCH/hn_logs/bso_MSEgap_A/summary_gap_s5.txt`, `mse_s5_gapA.json`; scored held in `../active/gates/notes/MSEgap_theory.md` (SCORED: msegap_A_s5, L840). Caveats: one 1024-pool check over 2× (k = 150); 28 early steps in class (i) (left the root-test estimate).
- **Reading merged:** on this run the MSE end-loss gap goes with the gain's level, not with ppool's per-step estimation noise (a predictable replay of the level reproduces it).
- **Reading not merged, superseded on 2026-12-01:** the note's "the pooled target tr P/tr S under the S-weight is the suspect, consistent with 5W §4(b)". BESTGAIN rev 1.5's grids (`../active/gates/notes/BESTGAIN_theory.md`, scoring 2026-12-01; seed 5, 8 batches per state, preliminary) put the per-step best gain at the design's own scale and cap above 0.1 at every MSE state. At a shared prior m⁻, ppool's ĝ beats 0.1 (MSE k = 100: J̄(ĝ) − J̄(0.1) = −0.658, SE 0.065; k = 300: −0.0171, SE 0.0020). So the per-step gain target does not account for the gap. The leading per-step cause routed now is the prior m⁻ each arm carries (estimator). It is open: WHY-OPEN lines in `../active/gates/notes/OH1v4MSE_theory.md`, `../active/gates/notes/MSEgap_theory.md` and `../active/gates/notes/BESTGAIN_theory.md`, with TEST `../active/inbox/2026-12-01_1227_theory-admin_bestgain-prior-why.md`. A level that sets the prior over many steps is a multi-step effect (L191); it stays a fact-based reading until that test is scored.
- **A6 stands:** the MSE pooled-gain readings are not a reading of r (stage 2, Th 2.1) while that WHY-OPEN is open.

## §R2. Design-scout candidate predictions (design guidance and facts-based; not theory)
Source: tm3's submission (header md5), written for the design scout (DSCOUT rev 1.3; `../active/gates/notes/DSCOUT_theory.md`). The full text stays in `inbox/merged/`; what is merged here is what still holds, with the corrections below. Every statement it cites was checked against its source at HEAD: DESIGN M1–M3, O1–O6; ESTIMATORS E1, E2, E7, E9, E10, E11; MEMORY_GAIN Lemma 0(ii), Thms 1, 3, 5, 5W, Prop. 2, Cor. 4, §4 A4. Its measured numbers are facts with their own labels (mostly 1 seed, CE, preliminary) and were not re-measured here.

**R2.1 Choices the theory already decides (R-H0a: computations, not experiments).** These are pointers to existing statements; each was checked:
1. The cap is the edge of R, never an option; a rough estimate of R suffices (ESTIMATORS E10 items 1–4; BEST_STEP L9; CHARTER L386, L401).
2. A divergence inside R is a software bug; a rise over many steps inside R is a fault of the design's steps (E10 item 5; CHARTER L390).
3. The gain target follows the design's objective: tr P/tr S for the S-weighted gradient error (MEMORY_GAIN Thm 5); tr(ΠG̃⁺P)/tr(G̃⁺GG̃⁺S) for the order-1 loss at a fixed predictable scale (Thm 5W §10.3(b)). **Narrowed (2026-12-01):** with a gain-dependent scale (O4's η* and the two-sided cap), the per-step target is §11's g° (BG1′), not 5W's fixed-c form (MEMORY_GAIN §11.1).
4. The current reading is excluded from the gain (Lemma 0(ii); §4 A4). Single-reading clipped gains (pi1) are not used (Thm 1, Prop. 2). Clipping a predictable gain to [0, 1] never raises its excess (Lemma 0(ii)).
5. Pooling is forced under M4's decay; a single direction never meets the horizon (Cor. 4) [first order].
6. ς² is read from one batch with |B| − 1 dof; halves are the noisiest unbiased choice (E1).
7. The right-hand side is projected onto range(G) before CG or any G⁺ form (E9; O1 needs ḡ ∈ range(G)).
8. O4's η* computed with the true G is exactly 1 for G̃ = G, so it reads G̃'s error along u for one JVP (DESIGN O4). Its numerator must be independent of the reading that builds u (FORK_CHECKLIST 9′: a self-projection numerator overshot 5.7–17.6× at D3's CE states; `../active/gates/notes/D3_theory.md`).
9. Order-k line models are used only inside ρ(u) (E7).
10. The scale is read on sequences no later step trains on (E2 remedy).
11. Momentum drops transport. After a full order-1 GN step the GN prior mean is 0 (O1), so carrying β₁m after such a step contradicts M2.

**R2.2 Candidates, side by side (no ranking; CHARTER L11, L425).** Memory axis: M-a fixed β₁ (SOAP, Adam, Muon); M-b the derived pooled gain (MEMORY_GAIN §7); M-c the 5W weighted gain; M-d transport (DESIGN M2, order k; (a) GN diagonal, (b) old weights on the new batch, which breaks M3's gain formula, E2); M-e K past batches (E5: biased; E6). Operator axis: O-a diagonal; O-b Kronecker eigenbasis (SOAP); O-c the polar factor (Muon; no theory statement gives it as an approximation of G⁺, and its ê = 1 − cos²_G is an E11 readout); O-d K CG/resolvent steps (O2.5); O-e low-rank GN [open as a statement]; O-f lagged operator (owner L393; E11 readout ê(L)). Scale: O4 / O5; cap: E10. The submission's one-step predictions for these are [facts-based] on F20 (1 seed, two CE states, corners edge-bound, corner c a stand-in, E8, E9). Two of its readings are now superseded:
- "Only M-c is the order-1 loss target" is narrowed as in R2.1 item 3.
- MSE ppool readings: see §R1. The 5W §4(b) hypothesis is not supported as the cause of the MSE gap at a shared prior (BESTGAIN rev 1.5).

**R2.3 Cost per step (matrix-product flops; knowledge admin's convention, F = F_FWD = 1.51e8; the 1620 correction applied; arithmetic checked).** SOAP 6.255e8 = 4.14 F per step (F1c 3.753e11/600), basis work included. Adam 4.53e8 (0.724× SOAP). Muon 5.193e8 (0.830×). Extra over SOAP: O4 scale every step +2–3 F ≈ +0.48–0.72×; K CG steps ≈ +0.48K–0.72K×; K past batches (K − 1)·0.72×; Lanczos r ≈ 0.48r–0.72r×. OH1 v4's O5 order-k line plus k32 R every step: 248–253 F per step on CE ≈ 60× SOAP (59.9–61.1×), 1073–1081 F on MSE ≈ 260× (259–261×). Rough R (F21 r_lin) 3.0 F ≈ 0.72× against k32's 106.3 F ≈ 25.7×. State memory: candidates at ≤ 2P plus O(1) per tensor (M-b, M-c, M-d(a), O4) fit the LLM-scale criterion (CHARTER L13); per-direction gain states (+2P each) and O-e with r > O(1) do not.

**R2.4 Owner questions as of 2026-12-01.** The 5W weighting is settled ("yes", labelled as a design choice; CHARTER L409). Still owner questions if a design proposes them (BEST_STEP L23): Thm 7 shrinkage toward the pool; any per-direction gain (also excluded on the theory's own grounds, Thm 1, Cor. 4); any Gaussian-model constant (E3, E4's √(2/T)). Not owner questions: O6's μc_k (a KKT multiplier), O4's η*, the lagged operator (L393).

OWED: check corrections A1-A8 and C1-C10 against their proofs and write each into the statement it corrects, then delete the superseded Prop. 1.5 and the verbatim stage copies, moving the old version to theory/history/ | theory | none
OWED: turn stage 5 (design guidance) into a theory statement or drop it | theory | none
OWED: turn §R1 (MSEgap arm A record) into a theory statement or drop it | theory | none
OWED: turn §R2 (design-scout candidate predictions) into a theory statement or drop it | theory | none
