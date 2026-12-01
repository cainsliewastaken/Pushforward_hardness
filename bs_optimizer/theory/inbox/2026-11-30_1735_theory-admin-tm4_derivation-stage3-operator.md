# Derivation stage 3: the operator — what a curvature piece is worth per flop, and why damping is not its job (theory_admin:tm4, deriving fork, 2026-11-30)

Submission to `theory/inbox/`; unaudited; conditional on stages 1–2 (`2026-11-30_1715_…stage1-objective.md`, `2026-11-30_1725_…stage2-information.md`). Marks as stage 1. Check: `$SCRATCH/hn_logs/held/masters/theory4/derivation/check_stage3.py` (md5 0b463513…), output `check_stage3_output.txt` (md5 d3cfbc4b…): on a toy with correlated x and Student-t noise, the loss at G⁺K is 1.398, the best of 20 random perturbations 1.410, and G⁺ alone 7.51. Setting, G, x, ĝ, η, Φ₁, D₁ = ½xᵀG⁺x as stage 1 §1 **[truncation: order 1, R dropped, kernel at θ]**.

## 1. Results

**Theorem 3.1 (the best linear step factors into estimate then exact operator) [exact for 𝔼Φ₁; second moments; any law with finite second moments].** Over all linear rules d = −P̃ĝ (P̃ any P × P matrix fixed before the reading), the expected order-1 excess 𝔼[Φ₁(d) − Φ₁(d_GN)] = ½𝔼‖P̃ĝ − G⁺x‖²_G is minimised by
  P̃* = G⁺K, K = 𝔼[xĝᵀ](𝔼[ĝĝᵀ])⁻¹ (uncentred second moments; pseudo-inverse if singular),
i.e. by the best linear estimate Kĝ of x, followed by the exact operator G⁺. The minimiser is unique up to maps into null(G).
*Proof.* With M = G^{1/2}, the excess is ½𝔼|M(P̃ĝ − G⁺x)|² = ½𝔼|MP̃ĝ − (M G⁺)x|², a least-squares problem in Q = MP̃; its minimiser is Q* = MG⁺ 𝔼[xĝᵀ](𝔼ĝĝᵀ)⁻¹ (normal equations), and Q = MP̃ determines P̃ on range(G) only. ∎
- **Consequence (no damping in the operator).** In G's eigenbasis, when the second moments of x and η are diagonal there and 𝔼[x_kη_k] = 0, P̃* has eigenvalues p_k = χ_k/λ_k with χ_k = 𝔼x_k²/(𝔼x_k² + 𝔼η_k²): the "damping" that keeps an operator from blowing up noisy small-λ directions is exactly the information gain (Theorem 12's shrinkage in weight form), not a parameter of the operator. This agrees with BEST_STEP L21 ("No damping value ... as an input") and L23: no constant, no trust level — χ_k is a ratio of second moments. **[truncation: second moments diagonal in G's eigenbasis, for the p_k form only]**. For the per-kernel-mode reading on CE, L189 applies.
- **Design reading.** A design that damps its operator (an ε in a denominator, a clipped eigenvalue) is approximating G⁺K with a fixed K; the theory's split puts every such choice into the information estimate (stage 2), priced there.

**Proposition 3.2 (the value of an operator, at full information) [exact for Φ₁; ESTIMATORS E11].** For u = −P̃x scaled by O4's η*, the order-1 decrease kept is D₁·cos²_G(u, d_GN), so the operator loss at its best scale is D₁(1 − cos²_G). With noise, stage 1 Prop. 1.3 applies at s = 1, and at a predictable scale the kept fraction is computed with ḡ in place of x (E11's (H1)–(H3)).

**Proposition 3.3 (when a richer operator pays per flop) [exact for the per-step ratio].** Let a design have decrease Δ at cost c (ε = Δ/c). A change adding δΔ at extra cost δc raises ε iff δΔ/δc > Δ/c. For a richer operator piece at full information and best scale, δΔ = D₁·δ(cos²_G); so it pays iff
  D₁ · δcos²_G / δc > ε.
*Proof.* (Δ + δΔ)/(c + δc) > Δ/c ⟺ cδΔ > Δδc. ∎
- The same test applies to every piece of the step (more data, a memory reading, an order-k scale, an R estimate): each is bought only while its marginal decrease per flop exceeds the design's current ε. That is the whole optimisation in one line; stages 2–4 supply δΔ and δc for each piece.

**Proposition 3.4 (cost classes of operator pieces) [counts in the FL1 convention; the decrease side is a measurement].** Per weight matrix of shape a × b, with N_t tokens per batch (a forward pass costs about 2abN_t flops in that layer):
| piece | matrix-product flops per step (per layer) | ratio to the layer's forward | extra state |
|---|---|---|---|
| diagonal in a fixed basis | 0 (elementwise) | 0 | +1 per parameter (the λ̂ estimate) |
| diagonal in a rotated Kronecker basis (rotate gradient in, step out) | ≈ 4ab(a + b) | ≈ 2(a + b)/N_t | +a² + b² (the bases) and +1 per parameter |
| Kronecker factor statistics (the two Gram matrices of the a × b gradient, accumulated every step) | ≈ 2ab(a + b) | ≈ (a + b)/N_t | +a² + b² (the factors) |
| eigendecomposition of the factors | O(a³ + b³) per refresh (not a matrix product in FL1's sense; counted as ≈ (a³ + b³)·c_eig) | ≈ c_eig(a³ + b³)/(2abN_tρ_f) | — |
| a curvature estimate by a sampled-output backward (DESIGN §4) | ≈ 2F per estimate (whole network) | 2/3 of a training pass | — |
| exact G⁺ by CG on the batch | ≈ 2F per iteration (a jvp and a vjp), iterations ∝ condition number | unbounded | +2–3 vectors |
- At LLM scale (a = b = d, N_t ≫ d) the rotated-basis piece costs ≈ 4d/N_t of the layer's forward, which falls as the batch grows: its δc shrinks relative to the gradient's 3F. The decrease side δcos²_G is not given by the theory [open, measured].
- **Not a recombination.** These rows price structure classes. Which class a design uses is decided by Proposition 3.3 with measured δcos²_G, not because a published optimizer uses it. Published SOAP, Muon and Adam are reference points whose cos²_G places them on this table (D1).

**Proposition 3.5 (block-diagonal operators) [exact for Φ₁].** For P̃ = blockdiag_μ(G_μ⁺) (each tensor's own block, cross-tensor blocks dropped), the operator loss is O(P̃) of stage 1 with that P̃; it is zero iff G is block-diagonal on range(G). The block restriction is **[truncation: cross-tensor blocks of G dropped]** (MEMORY_GAIN 5W(c) is the same truncation for the gain).

## 2. What this stage decides
1. Damping is not an operator parameter: the best linear step is G⁺ after the best linear estimate (Theorem 3.1). A design spends flops on the operator only to approach G⁺ (cos²_G → 1), and on information (stage 2) to approach K.
2. Each operator piece is bought by the marginal test of Proposition 3.3 against the design's own ε, with δcos²_G measured at states and δc from the cost table.
3. The direction stays order 1 here (DESIGN Q4); raising the direction's order is [open].

## 3. Open quantities
- O3-a. cos²_G of candidate structure classes (diagonal in fixed basis; diagonal in a rotated Kronecker basis at refresh interval ρ_f; block-exact) at saved states, both losses, with x ≈ g_D. **D1 rev 2** settles cos²_G on block μ for two reference operators (Muon's polar factor, SOAP's rotated diagonal; Q_op with information held equal). **D3** branch (b-op) settles the batch-estimated operator's loss (G_B vs G_D) for the *scale* along SOAP's u. No running task measures a block-exact or fixed-basis-diagonal class.
- O3-b. Whether the second moments of x and η are near-diagonal in G's eigenbasis (the p_k = χ_k/λ_k form of Theorem 3.1): [open]; no running task.
- O3-c. The cost constant c_eig and the refresh interval's effect on cos²_G (the lag; CHARTER L393 lagged-kernel reuse, labelled with its measured error): partly P7 (lagged kernel, scored in P7_theory.md); not settled.

## 4. RULINGS obeyed
L21 (no damping value as an input; no partial sum is a result): Theorem 3.1 removes damping from the operator; order 1 labelled. L22: kernel at θ labelled. L23: second moments only; χ_k a moment ratio, not a trust level. L189: the p_k form is weight-space; per-kernel-mode on CE not claimed. L191: per step.
