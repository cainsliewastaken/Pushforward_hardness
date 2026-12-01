# PERFLOP stages 3–5 and Prop. 1.5, revised (theory_admin:tm5, deriving fork, 2026-11-30)

Submission to `theory/inbox/`. **Nothing may rest on it until a separate theory_admin:tm5 fork has checked it** (charter §9: the deriver does not audit or merge its own work). It replaces, for merging, tm4's held drafts `2026-11-30_1735_theory-admin-tm4_derivation-stage3-operator.md` (md5 9f7a5cb9…), `…1745…stage4-scale-region.md` (5fe11b8c…), `…1755…stage5-synthesis.md` (240769b0…), and PERFLOP.md's unmerged Prop. 1.5 (PERFLOP.md md5 f7da3298…). Built on merged PERFLOP stages 1–2 with corrections A1–A8.

RULES_AT: cb34432 HEAD: 4854205 FRAME_DIFF: none

Marks: **[exact]** under the stated hypotheses only; **[truncation: what, parameter]**; **[model: what]**; **[count]** a flop or state count; **[open]**.
Check (login CPU, seconds): `$SCRATCH/hn_logs/held/masters/theory5/perflop_rev/check_stage3rev.py` (md5 4d1e8c48573acd38ddc7ef59eadbc2b8), output `check_stage3rev_output.txt` (md5 03cf311dee930f120f0d7d0ffdf97f01).

**Scope (BEST_STEP L191, L24).** Everything below is one step at one state. "Accuracy per flop over training" is not a theory object; reading ε = Δ/c as such is [model: stationary per-step decrease] (PERFLOP stage 1 §0). The best step and d_B are references, never computed in training (L24).

## CHANGES (each with the finding it answers)
1. **STRUCTURAL — Prop. 1.5 rewritten** (tm4 audit, PERFLOP header L22: J̄ evaluated at target-dependent steps d_op = −P̃x, d_GN = −G⁺x, where it is not the expected objective; "region at order 1" mixed information with region). Now (a) a two-term split in expectation with both signs fixed, and (b) a pointwise telescoped chain in the full-data objective J, every intermediate step built from full information, so the region term compares two full-information steps.
2. **STRUCTURAL — Prop. 3.2/3.3: an operator is valued under noise, not at full information** (tm4 audit, PERFLOP header L13: "operator test is the full-information value, used as the design rule under noise; noisy δΔ 186.3 vs full-information D₁δcos²_G 8.9"). New Prop. 3.2′: at a predictable scale the exact value is Δ*(P̃) = ½(𝔼xᵀP̃ĝ)²/𝔼ĝᵀP̃GP̃ĝ; the full-information D₁cos²_G is its η = 0 case. Re-derived independently; checked (diag: 12.73 noisy vs 18.32 full-information; G⁺: 42.45 vs 51.62; δΔ 29.72 vs 33.30).
3. **STRUCTURAL — Theorem 3.1's "Theorem 12's shrinkage" reading corrected.** K is built from **uncentred** second moments, so p_k = χ̃_k/λ_k with χ̃_k = 𝔼x_k²/(𝔼x_k² + 𝔼η_k²), which equals Theorem 12's centred σ_k²/(σ_k² + ς_k²) only when the prior mean is zero. Found on re-derivation (checklist item 3). An affine rule (intercept = the prior mean) is outside the class d = −P̃ĝ; stated.
4. **STRUCTURAL — Prop. 4.3: the scale's target under noise.** tm4's text called a same-batch scale "biased low" against the full-information η* = 1. The target under noise is the predictable optimum s* = 𝔼[xᵀP̃ĝ]/𝔼[ĝᵀP̃GP̃ĝ] (< full-information value when 𝔼ηᵀMη > 0): shrinkage, not bias. A same-batch ratio is a different estimator of s*, with the single-reading coupling of MEMORY_GAIN Lemma 0 / Theorem 1.
5. **STRUCTURAL — stage 4 on CE.** DESIGN O5 (the order-k line series) is stated for squared error; on CE the loss softmax adds singularities that the outputs' radius ρ(u) does not see (DESIGN L48 scope note). The cap stays the edge of R (outputs, BEST_STEP §3), but φ_k on CE may diverge before ρ(u). Labelled [open] for CE.
6. **STRUCTURAL — stage 5's "single rule" narrowed.** Prop. 3.3's ratio test is exact for **one** addition; adding pieces greedily is not shown to reach the maximum of ε (pieces interact through M = P̃GP̃, X and c₀) → [open]. "Separation" (stage 5 item 1) holds only at the unconstrained linear optimum P̃ = G⁺K; for a structured (cost-limited) P̃ the information weight is P̃GP̃ and the two jobs couple. "The per-flop analogue of Theorem 10" struck (Theorem 10 is about the objective given 𝓘, not about flops).
7. **STRUCTURAL — first-order breakdowns stated** (FORK_CHECKLIST item 2) for Δ*, s*, cos²_G, Prop. 4.4(2) and Theorem 2.1's use of r.
8. WORDING — cost table (Prop. 3.4) rows re-derived; CG per iteration stated as ≈ 4F (a jvp ≈ 2F and a vjp ≈ 2F in FL1 units) instead of ≈ 2F; Prop. 4.1's formula marked [count, FL1 §4, not re-derived here].
9. WORDING — stage 5 template marked design guidance [not theory]; A6 hold carried into it (MSE pooled gains not a reading of r until MSEgap is scored with its R-H2b diagnosis).
Rejected: none of tm4's findings. Kept from tm4's drafts after re-derivation: Theorem 3.1's minimiser, Prop. 3.3's algebra, Prop. 3.5, Prop. 4.4, the cost-table entries (with 8).

---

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
3. **Data per step.** b* = √(r c₀) (homogeneous modes, A = 0), Th 2.1(3) in general, smallest batch when A ≥ c₀Σσ_k⁴/ς_k² [exact under H_aff, order 1]. First-order note: Th 2.1 is exact for its objective; its use needs r measured — the MSE pooled gains are not a reading of r until MSEgap is scored with its R-H2b diagnosis (A6; tm4 note `inbox/2026-11-30_1730_…A6.md`, 1 seed, preliminary).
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

---
## CHECK (tm5 fork, independent; not the writer) — 2026-11-30
Every statement re-derived by hand; own script `$SCRATCH/hn_logs/held/masters/theory5/perflop_check/check_perflop_tm5.py` (md5 a876ba92927f0b258a6344f4c11a6ac6), output `check_perflop_tm5_output.txt` (md5 2b1f7bf6e1f3be50cd352e35d0e0459a): rank-5 G in P = 8 (null space present), x with non-zero mean, η conditionally mean-zero and non-Gaussian (sparse × Laplace, heteroscedastic in x), 4e5 draws.
- Prop 1.5(a) CONFIRMED (Th 10.2 + pointwise J ≥ J*). 1.5(b) CONFIRMED (telescoping; pointwise information identity to 1.6e-15, s = 1 interaction = Prop 1.3's X to 2.2e-15) with C6, C10.
- Th 3.1 CONFIRMED (G⁺K below all 30 perturbations, 0.656 vs ≥ 0.840; a null-space map added leaves it unchanged); reading: χ̃ uncentred ≠ Th 12's centred χ CONFIRMED (0.669 vs 0.441 at prior mean 1).
- Prop 3.2′ CONFIRMED (formula = empirical at s* to 1e-15 for three operators incl. G⁺ and a non-diagonal one; s* is the grid argmax); η = 0 reduces to D₁cos²_G exactly. C9.
- Prop 3.3 CORRECT-WITH-FIX C1 (counterexample δc < 0: ε rises while the ratio test says no). 3.4 CONFIRMED (rotation 4ab(a+b), Grams 2ab(a+b), ratios) with C5. 3.5 CONFIRMED with C7.
- 4.1 counts CONFIRMED (3.0, 71.99, 106.32 F) with C4 (increment 2.08F at k = 1, 4.00F at k = 24). 4.2 CONFIRMED. CE [open] marked: CONFIRMED.
- 4.3 CORRECT-WITH-FIX C3 (mark "[exact in sign]" unsupported → [open]) and C8 (hypotheses of "below"). 4.4 CORRECT-WITH-FIX C2 (counterexample: h(ρ̂) − h(ρ⁻) = −0.443 while the true loss is +0.022 for non-monotone h).
- Stage 5 CONFIRMED as design guidance, labelled; greedy rule exact for one addition only, [open] beyond: CONFIRMED. First-order breakdowns stated (3.2′ (i)–(iii), 4.4): CONFIRMED.
- BEST_STEP §0–§1/§8: no damping/fraction/trust input, no Gaussian, kernel at θ labelled (L22), per-flop over training [model] (L191), no CE per-mode claim (L189): CONFIRMED. A6 hold carried (checklist item 1): CONFIRMED.
All fixes C1–C10 are text-only narrowings (wording, a hypothesis made explicit, one mark downgraded to [open]); none changes a derived formula. Merged into theory/PERFLOP.md.
