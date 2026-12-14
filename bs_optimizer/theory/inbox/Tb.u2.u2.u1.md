# Tb.u2.u2.u1: why is the CE pair's largest Ritz value larger, and why does H lower the aux group's θ50?

Drafted by the theory expert's dispatcher fork (job 20261214-125328_Tb.u2.u2.u1_draft_f331). Opened by `bs_optimizer/records/facts/tb_u2_mse1024.json`, difference 2. Decided by derivation, saved output and one seconds-long CPU read of two saved weight files: no run, no code. Unaudited. Muon is a reference point; no ranking. HEAD fd184577.

RULINGS (BEST_STEP, verbatim, the ones this task touches):
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)

Everything here is about Φ₁ (order 1, R dropped, kernel at θ) at one state per loss (150, seed 5): a stand-in. A Ritz value at degree k is a truncation. Symbols are those of `theory/inbox/Tb.u2.u2.md`: H the CE output weighting, C the centring matrix, `Hc` the CE operator with C in place of H, M the MSE solve (output metric I); μ and a the Muon and aux groups.

## Restatement
Goal: the highest accuracy per flop, no bar. Tb.u2.u2 split q = F1 × F2 × F3; DF114 repeats it at N = 1024. Two parts are open: (A) why F3⁻¹ = θ_max(Hc)/θ_max(M) is large (107 and 11 at N = 64; 127 and 12 at N = 1024), trained weights or CE's inputs; (B) why F1 < 1 in the aux group (0.12 at N = 64, k = 250; 0.050 at N = 1024).

## Decision (R-H00)
Next decision: whether this cause gets a crossed run (each saved state on each input law, unit output metric, largest Ritz value) or a further why-task, or neither.
Precision: yes or no; for (A), which side carries the factor, to Tb.u2's own factor of about 3.
Effort: small (arithmetic on saved logs, two exact statements, one CPU read of two weight files).
Result: **neither.** No decision reads either part: Tb is done at (c) on both losses (`closed/INDEX.md`, row Tb), and no design takes a CG or Krylov iterate as its step or has chosen CE's output metric (`theory/THEORY.md` §2.8b).

## Needed? (R-H0a–c)
R-H0a theory: partly. H ⪯ C/2, so every eigenvalue of the H block is at most half that of `Hc` (`bs_optimizer/theory/THEORY.md:229`); an iterate's Ritz values belong to (operator, right-hand side, count) (`bs_optimizer/theory/THEORY.md:216`). No statement places a network Jacobian's spectrum at a state.
R-H0b knowledge: partly. DF114 has the split at N = 1024 and says loss against trajectory is not separated (`bs_optimizer/knowledge/facts/DF114.md:17`); DF90 says q isolates no property (`bs_optimizer/knowledge/facts/DF90.md:16`). No fact reads the output heads' singular values.
R-H0c closed: not_tried. No row of closed/ asks either part. Fourth why-task on one chain (Tb.u2.u1, Tb.u2.u2, this); new here: items 2–4 below.

## The premise (R-H0p)
- "H lowers the aux group's θ50" is half of it. H lowers θ50 AND θ_max in both groups; F1 is the ratio of the two lowerings (table).
- The two θ50 halve different totals (item 3), so they are not one spectrum read twice.
- "Loss against trajectory": θ_150 of each loss was produced by its own loss on its own inputs. Why the two states differ is a several-step question (BS §8). The one-step part is narrower: at these two states, is θ_max set by the weights or by the inputs it is read on.

## Derivation
**1. The lowering by H [readings; post hoc; `$SCRATCH/hn_logs/node/tb_u2_ce64.log`, `tb_u2_ce1024.log`; 1 seed, preliminary].** θ50 = ρ50·θ_max at k = 250.

| group, N | θ50 `Hc` / θ50 H | θ_max `Hc` / θ_max H | F1 (second over first) |
|---|---|---|---|
| μ, 64 | 343 | 328 | 0.96 |
| μ, 1024 | 335 | 329 | 0.98 |
| a, 64 | 616 | 71 | 0.12 |
| a, 1024 | 1536 | 76 | 0.049 |

The aux group differs from the Muon group in both columns: H lowers its largest value 4.3–4.6 times less and its θ50 1.8 (N = 64) to 4.6 (N = 1024) times more. At N = 64, k = 1000 the aux θ50 column reads 1459 with the H solve unconverged, so the column is count-dependent.

**2. What the two exact bounds on H allow [exact].** H ⪯ C/2 gives λ_j(`Hc`)/λ_j(H) ≥ 2; H ⪰ (min_c p_c) C gives λ_j(`Hc`)/λ_j(H) ≤ 1/min_c p_c, which is at least 256 (V = 256). These bound eigenvalues, not θ50. Where the θ_max lowering sits between them (71 to 329) is set by Var_p of the top direction's output changes, which needs that vector; none was saved.

**3. The two arms halve different totals [exact].** With g = J^⊤r, G_H = J^⊤HJ and G_C = J^⊤CJ (means over positions; r = p − e_y lies in range(H) since p > 0): range(G_H) = range(G_C), and H ⪯ C/2 with operator monotonicity of the inverse on that range gives Δ*_H = ½g^⊤G_H^+g ≥ g^⊤G_C^+g = 2Δ*_C. So the H solve's converged value is at least twice the `Hc` solve's: it is a weighted fit of the target H^+r, not of r. The iterates at k = 250 differ by far more (H over `Hc`: 317 and 272 at N = 64; 246 and 145 at N = 1024, μ and a; iterate readings, not the ratio of converged values). So the two θ50 belong to different fits, and the H arm has a larger total to halve. How much of its lower θ50 is due to that is not derived.

**4. The output head in (A).** For the Muon group, the outputs depend on its weights only through ℓ = ln(h_final), so with J_ℓ = ∂ℓ/∂w and output metric Mo (C or I): G_μ = E[J_ℓ^⊤ (head^⊤ Mo head) J_ℓ], and therefore **[exact]** σ_min² λ_J ≤ λ_max(G_μ) ≤ σ_max² λ_J, λ_J = λ_max(E J_ℓ^⊤J_ℓ), σ the singular values of Mo^{1/2}·head on the 47 centred features.
Reading (post hoc; 1 seed; `bso_Tb/smoke_{ce,mse}/replay/tensors/theta_150.pt`, md5 c449b7d70721ae0075fcdccb7429f9ae and cf21362422d7c14bc7496dcbe29b954f; head row-centred over features, then `torch.linalg.svdvals`, column-centred too for C):

| state | metric | σ_max | σ_min (47th) |
|---|---|---|---|
| CE | C | 26.12 | 1.785 |
| MSE | I | 3.894 | 0.409 |

The ratio of σ_max² is 45, against F3⁻¹ = 107 (N = 64) and 127 (N = 1024). So the trained head's scale, a weight-side quantity, differs by a factor of the size the question is about. It does not give its share of θ_max: the bounds leave λ_J(CE)/λ_J(MSE) anywhere in 0.026 to 508 (θ_max 2170 and 20.33, N = 64), and the top direction of J_ℓ need not meet the head's top singular direction. MSE's metric I is not C; since I ⪰ C this does not reverse the direction of F3.

## What stays open
[open]: the share of F3 due to the head's scale, to the rest of the weights and to the inputs; which output changes H suppresses less on the aux group's top direction; the part of F1 due to the larger total. No proof or saved output decides them.

## Reading rule
- Exact: items 2, 3 and item 4's inequality. Preliminary readings (1 seed, one state per loss, post hoc): items 1 and 4's table.
- The factor 45 is not read as "the head explains F3". DF86, DF90, DF114 are unchanged; no C1 or C2 row of Tb.u2 is re-read.
- Revive: Tb.u2.u1's triggers, unchanged: (T1) a design contract uses an iterative or preconditioned solve on a block operator on CE and needs what limits its convergence; (T2) a design contract chooses the output metric of its operator on CE. The first measurement then: the largest Ritz value and its vector for that design's block on each state with each input law (four short solves), with ‖Mo^{1/2}·head·J_ℓ v‖/‖J_ℓ v‖ on the vector, which separates head, body and inputs.

## Done means
This note is signed; Tb.u2.u2.u1 closes from the saved output. THEORY §2.8b's Tb.u2.u1 bullet takes item 3's inequality; the knowledge record takes items 1 and 4 beside DF114; the closed record takes one line for the Tb.u2 why-chain with T1 and T2, so a later difference record on the same cause is checked against them and opens no further why-task by itself. No run, no code.

## Predictions
None: no run; every number above is post hoc.

## Lookups
Theory relied on: §2.8b and the Tb.u2.u1 bullet (H ⪯ C/2); operator monotonicity of the inverse and Rayleigh–Ritz (quoted); items 3–4 proved here. Facts: DF86, DF90, DF114 (1 seed, preliminary). Saved output: the two CE logs and the two replay states named above. Tried before: Tb.u2 (measured), Tb.u2.u1 (split h), Tb.u2.u2 (split q); none read the head or compared the totals. Movement history: a new exact inequality and a new reading; the cause stays open, no stuck loop.
