# Derivation stage 5: the per-flop optimal update, as a function of measured quantities, and what is still open (theory_admin:tm4, deriving fork, 2026-11-30)

Submission to `theory/inbox/`; unaudited; conditional on stages 1–4 (`2026-11-30_1715…stage1`, `1725…stage2`, `1735…stage3`, `1745…stage4`). Marks as stage 1. This is the synthesis the owner asked for (CHARTER L422): what to estimate, to what precision, at what cost, and the step that follows. It is per step at one state (BEST_STEP L191); a training reading is [model: stationary per-step decrease] (stage 1 §0).

## 1. The problem, posed
Maximise ε = Δ/c over computable step rules (stage 1, Definition 1), Δ the expected one-step decrease of the true objective, c its matrix-product cost (FL1). The target the rules approach is the batch best step d_B (Theorem 10). At order 1 with R dropped (stage 1 §1):
  Δ = D₁ − I − O − X  (stage 1, Prop. 1.3), plus the order and region terms of Prop. 1.5 along the chosen direction.

## 2. The structure of the optimum [each item's mark is its source's]
1. **Separation.** Among linear rules the optimum is the exact operator after the best linear estimate (stage 3, Theorem 3.1) [exact, second moments]. So the design has two independent jobs: estimate x well per flop (information), and apply something close to G⁺ per flop (operator). Damping belongs to the first job, never to the second.
2. **Information is measured in one currency.** Its loss is ½𝔼ηᵀG⁺η = ½Σ_k MSE_k over fitted kernel modes (squared error), whatever λ_k (stage 1, Prop. 1.1, Cor. 1.2) [exact, Φ₁]. With an inexact operator P̃ the weight is P̃GP̃ (Prop. 1.3), plus the interaction X when the estimate is conditionally biased.
3. **Data per step.** b* = √(r c₀) for homogeneous modes with no prior-mean energy, Theorem 2.1(3) in general; the smallest batch when A ≥ c₀Σσ_k⁴/ς_k² (Theorem 2.1(4)) [exact under H_aff for the order-1 objective]. c₀ is the design's own per-step cost outside the gradient (operator + scale + overhead, in units of 3F): the information and operator jobs are coupled only through c₀.
4. **Memory.** Free in matrix-product flops; reduces prior variance, which raises Δ at fixed b (Prop. 2.2) [exact under H_aff]. Its price is state memory: per-direction gains cost 2 extra vectors; one gain per tensor costs O(1) and loses exactly tr[W(gI − K)S(gI − K)ᵀ] with W the stage-1 weight (Prop. 2.3; MEMORY_GAIN 5W) [exact, second moments]. The current reading is excluded from every gain (MEMORY_GAIN §4).
5. **Operator.** Every structure class is bought by the marginal test D₁·δcos²_G/δc > ε (stage 3, Prop. 3.3 with Prop. 3.2) [exact for the ratio]; the cost table (Prop. 3.4) prices classes; cos²_G is measured.
6. **Scale.** O4's order-1 scale (3F) by default; the order is raised by the same marginal test (stage 4, Prop. 4.2); with exact operator and full information the order-1 scale is already 1 (Prop. 4.3).
7. **Region.** The cap is the edge of R, always part of the step; R's precision is spent only where the step can reach it (Prop. 4.4) [exact]; a root-test estimate at K = k is free with an order-k scale.

**The single rule.** Every piece (more data, a memory statistic, a richer operator class, a higher scale order, an R estimate) is added while its marginal expected decrease per flop exceeds the design's current ε (Prop. 3.3). This is the per-flop analogue of BEST_STEP Theorem 10's "lowest expected objective given what the step sees": the theory supplies δΔ for each piece as an exact one-step expression (stages 1–4); a measurement supplies the moments in it.

## 3. The update this implies (a template, every constant a measured or computed quantity)
At step t, given memory (m⁻, the averaged ν² and ς̂² sums) and the state:
1. Read b* base batches (Theorem 2.1, with r from the memory's sums and c₀ from the code's cost count).
2. Form ĝ = m⁻ + g(ν), g a predictable gain from the memory's sums, current reading excluded (MEMORY_GAIN Thm 3/5/5W; per-direction or per-tensor by Prop. 2.3's test). m⁻ is the transported prior (DESIGN M2, order k_T a parameter; its value measured by D6).
3. Apply P̃ ≈ G⁺ in the cheapest structure class that passes Prop. 3.3 (stage 3 table); no damping constant.
4. Scale by O4's η* (predictable form, E2), raising the order only by Prop. 4.2.
5. Cap at the edge of R where the step can reach it (Prop. 4.4), with a labelled estimate of the needed precision.
Every truncation: order 1 direction (DESIGN Q4), order k scale (parameter), kernel at θ (L22), degree-1 gain (H_aff; Theorem 13 m = 1), block or structured G, per-tensor pooling, n → ∞ in c_B. None is "the result" (L21).
- **Not a recombination.** No step above is chosen because a published optimizer uses it; published SOAP, Muon and Adam are points on stage 3's table and stage 2's memory classes, measured as references (CHARTER L422 (2)).
- **OWNER QUESTIONs this template does not raise:** it has no distributional model, damping, fraction or per-mode trust level. The W-weighted gain is the owner-allowed design choice (L409). A per-direction shrinkage of the gains (MEMORY_GAIN Theorem 7) would be an OWNER QUESTION if a contract proposes it.

## 4. Open quantities, each with what settles it
| id | quantity | settles | running task that settles (part of) it |
|---|---|---|---|
| O1-a | D₁, I, O, X at states, both losses | the split of Δ | D3 (scale split along SOAP's u, CE); D1 rev 2 (operator on block μ); D6 (I for memory, CE) — X by none |
| O1-c / O3-b | whether the estimate is conditionally unbiased (X = 0); second moments near-diagonal in G's eigenbasis | whether information and operator can be tuned separately | none |
| O2-a | r (W-weighted) and A at states | b* | none (F5, OH1 v4 gains give a pooled, W = I reading, preliminary) |
| O2-b | c₀ of a candidate design | b*, every marginal test | a computation from code |
| O2-c | heterogeneity of χ under W = G⁺ / P̃GP̃ | per-direction vs per-tensor memory | MSEgap (MSE), D4 (CE, 5W on SOAP) |
| O2-d | drift q of the prior with/without transport | memory's limit; transport's value | D6 (CE) |
| O2-e | H_aff (degree 1 enough) | closed forms of stage 2 | none |
| O3-a | cos²_G per structure class and refresh lag | which operator class | D1 rev 2 (two reference classes on block μ); P7 (lag, scored) |
| O4-a/b | order-k shortfall of the scale; same-batch scale bias | scale order; predictable scale | D3 (CE, order 1) |
| O4-c | cheap certificate s̃ < ρ(u) on the pre-LN bench | R's cost | none |

## 5. What the independent audit should check hardest
1. Stage 1 Prop. 1.4's claim that the order-1 information loss is λ-free (Cor. 1.2) and the use of the true gradient x (not ḡ) in Prop. 1.1 — pointwise identities; check the algebra and the (H1) remark.
2. Stage 2 Theorem 2.1: quasi-concavity, b* = √(r c₀), the A-threshold; that H_aff is named wherever the closed form is used, and the CE section's truncation.
3. Stage 3 Theorem 3.1: that "P̃ fixed before the reading" and uncentred moments are the right class; that the p_k = χ_k/λ_k reading does not smuggle a per-mode trust level (χ_k is Theorem 12's moment ratio); the cost table's rows.
4. Every place a one-step quantity could be read as a training claim (L191), and every cited fact's label (1 seed, preliminary).

## 6. RULINGS obeyed
L9, L19 (cap = edge of R; limits): §2 item 7. L21 (no damping/radius/fraction input; no partial sum a result): §2 item 1, §3's truncation list. L22 (end kernel): truncation labelled. L23 (no distributional form; no per-mode trust levels): law-free forms; H_aff named; moment ratios only. L189: CE per-mode not claimed. L191: per step; [model] for training.
