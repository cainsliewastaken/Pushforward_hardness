# P12141142ac: theory audit of the draft (dispatcher fork of the theory expert, job 20261214-115709_P12141142ac_audit_f82b)

CONTRACT: bs_optimizer/active/inbox/2026-12-14_1133_propose-next_active.md md5 79e05d0f10b66fda9998ff539bcb5d4c (md5sum checked). No signature line: the verdict goes in the job's record.

VERDICT: PASS (no must finding)

QUOTE: bs_optimizer/active/inbox/2026-12-14_1133_propose-next_active.md | An identity of the definitions; Δ = ln(θ_b,fail/θ_b,fine) = Δ_R + Δ_K + Δ_U. The use of the median for S is a choice.
QUOTE: bs_optimizer/bench/stepgap.py | """Gauss-Newton product (1/N) Psi^T H Psi v over the large batch (N = points)."""

## Premise (R-H0p, whole contract)
The claims are about the order-1 Gauss-Newton operator G_D at one state (Theorem 2.3) and its top eigenpair. No option or reading rule claims anything about R or its edge, the best step, Φ_k, a gain, or a later step. "Positions near a singularity" is read as small s at the last LayerNorm (a sensitivity quantity, derivative of LN ∝ 1/s), not as a radius. PASS.

## Code trace (R-H1, R-H1b)
- bench/yardstick_seq.py `ln`: (h - mean)/sqrt(mean + 1e-6). So |c|² < 48, and e = s·dc = dỹ - c(c·dỹ)/D holds with ε included. Agrees.
- `fwd` ends in ln(h) @ head.T + hb, so dz = head·dc exactly for a body-block direction. Agrees.
- `loss_fn` (mse) is 0.5·sum over outputs, mean over positions; stepgap.Gv divides Psi^T Psi v by the number of positions. So v^T G_D v = mean|dz|², and the head/hb block is at most mean(|c|²+1) ≤ 49. Agrees.
- θ_b ≤ θ_max ≤ θ_b + 49: principal block, and λmax of a PSD block matrix is at most the sum of the diagonal blocks' λmax. Exact.
- R·K·U = θ_b cancels termwise; K is the |e|²-weighted mean of (S/s_p)². Exact.
- D: q1r1u2_cg.py draws with seed 43000+SEED on DEV; the contract says the same. The new script is not written; verification 2 and 3 test it.

## Answerability, decision, method (R-H0a, R-H00, R-H2, R-H2a, R-H3, R-H6, R-H7, R-H8, R-H11, R-H14)
- R-H0a PASS: theory gives no size for θ_max or for any of the three factors; the one exact bound is used.
- R-H00 PASS: three outcomes send the next why to different places; effort small.
- R-H2 N/A (no R estimate). R-H2a PASS: exact identity, Lanczos to 1e-6; the median is disclosed. R-H3 PASS, finding 4. R-H6, R-H7 PASS (nothing built). R-H8 PASS: numbers, labelled judgement; wall time given, flops not. R-H11 PASS. R-H14 N/A.

## Theory prediction, written before the run
Exact from θ_b ∈ [θ_max - 49, θ_max] and the saved θ_max: Δ_R + Δ_K + Δ_U lies in [8.38, 10.37] at call 22, [7.08, 7.97] at call 52, [6.53, 7.03] at call 97. How it splits is not decided by the theory. The contract's three ranges at call 52 are compatible with that total. A sum outside these intervals is a code fault, not a result.

## Findings (all non-must)
1. S is each state's median s, so a fall of s at all positions of the last LayerNorm goes into U, not K. U carrying then does not by itself say that the blocks upstream moved their output more. Print Δ ln mean|e|² and -2 Δ ln S beside Δ_U (both are already computed).
2. K reads the last LayerNorm only. Single positions near a singularity at an inner LayerNorm appear inside U. If U carries, the design half of the decision (treat such positions on their own) is not answered; the per-source s quantiles are records only.
3. R is the gain along the dc of v, not the size of the head; it can change by alignment with head unchanged (σ_max(head) is recorded). Each run is split at its own maximiser, so the split describes θ_b and is not a cause or a one-factor counterfactual. The fact should say both.
4. Labels should carry [truncation: order 1 Gauss-Newton G_D on D, 1024 sequences].
