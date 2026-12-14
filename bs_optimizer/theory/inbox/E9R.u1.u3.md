# E9R.u1.u3: why SOAP's single step on the q,k,v,o weights is 1.36 and 1.51 times Muon's

Drafted by the theory expert's dispatcher fork (job 20261214-114728_E9R.u1.u3_draft_31df, HEAD 84b9b44d). Opened by `bs_optimizer/records/facts/e9ru1_mem.json`, difference 3. A split of saved output: no run, no code change. Post hoc, not a prediction. Unaudited.

RULINGS (BEST_STEP, verbatim, the one this task touches):
- "Anything about more than one step or about the final loss." (§8, not proved)

Labels: 1 seed (5), CE, states θ_150 and θ_500, each arm on its own trajectory (published SOAP at rate 0.025, published Muon at lr_M 0.04), single problem (synthetic teacher-sequence bench), preliminary. The two optimizers are reference points; neither is a bar and nothing is ranked. The replay reproduces both arms' saved θ_150, θ_500 exactly (DF103).

## Decision (R-H00)
Next decision: whether this gap is owed a run or a theory statement tying step length to the preconditioner, or changes a design's scale rule, or neither.
Precision: which factors carry the ratio and which way each acts (about 0.1 in the logarithm).
Effort: small (arithmetic on two saved files; CPU, seconds).
Stop: once the ratio is written as a product of measured factors that reproduces 1.36 and 1.51.
Result: **neither.** A design reads its step's scale from the slope and curvature along its direction (Theorem 2.4), so no published rate or direction size enters it.

## Needed? (R-H0a–c)
R-H0a theory: partly. The one-step scale of a direction is set by slope and curvature, not by the preconditioner's normalization (bs_optimizer/theory/THEORY.md:158); the level of a published optimizer's line-optimal rate is marked not derived (bs_optimizer/theory/THEORY.md:724). Neither gives the length of a published optimizer's applied step.
R-H0b knowledge: partly. Both single-step ratios are measured (bs_optimizer/theory/inbox/E9R.u1.m1.md:50, bs_optimizer/theory/inbox/E9R.u1.m1.md:54); no record splits them (bs_optimizer/theory/inbox/E9R.u1.m1.md:72).
R-H0c closed: not tried.

## The identity
Call k takes Δθ_k = −η_k D_k on the block (q, k, v, o of both layers; 8 tensors of 48×48; N = 18432), with η_k = η_0 (1 − (k−1)/600) and no weight decay, for both arms. With ρ = ‖D_k‖/√N, the root-mean-square entry of the direction,

$$\frac{|\Delta\theta^S|/|\theta^S|}{|\Delta\theta^M|/|\theta^M|}=\underbrace{\frac{\eta_0^S}{\eta_0^M}}_{\text{rate}}\cdot\underbrace{\frac{\rho_S}{\rho_M}}_{\text{direction size}}\cdot\underbrace{\frac{|\theta^M|}{|\theta^S|}}_{\text{block norm}}\qquad\text{[exact]}$$

The schedule factor is the same for both and cancels.

## The numbers
| k | rate | direction size | block norm | product | absolute ratio \|Δθ^S\|/\|Δθ^M\| |
|---|---|---|---|---|---|
| 150 | 0.625 | 1.744 (0.2224 / 0.1275) | 1.249 (24.09 / 19.28) | 1.361 | 1.090 |
| 500 | 0.625 | 2.085 (0.2498 / 0.1198) | 1.157 (29.00 / 25.06) | 1.508 | 1.303 |

Over the 40 calls up to k, ρ_S ranges 0.196–0.234 (150) and 0.226–0.251 (500); ρ_M 0.127–0.129 and 0.119–0.122.

## Answer
1. **The rates do not explain it.** Muon's rate is the larger one (0.04 against 0.025); the rates alone would give 0.625.
2. **The direction sizes carry it** (1.74× and 2.08×). Neither size depends on the gradient's magnitude, and each comes from a different normalization:
   - Muon [exact for a square tensor]: ρ_M = σ/√48, σ the root-mean-square singular value of the five-step Newton–Schulz output (muon.py). Measured σ = 0.88, 0.83. The shape and the iteration set it.
   - SOAP [exact]: ρ_S is the RMS of m̂/(√v̂ + ε) in SOAP's eigenbasis. Rotating back is orthogonal, so it keeps that quotient's norm; the elementwise quotient, and so its norm, depends on the basis it is taken in. It is a ratio of averaged gradient to gradient RMS, so it follows how consistent the gradients are over the two windows.
3. **The rest is the unit.** The step is quoted relative to |θ|, and SOAP's block is smaller (1.25×, 1.16×). In absolute length the ratios are 1.09 and 1.30. The two block norms are the result of two different runs (§8).

So the ratio is the two published normalizations, times two published rates chosen by end loss, over two block norms left by the two paths. SOAP's eigenbasis enters it through ρ_S, as part of SOAP's normalization; how much of ρ_S is due to the basis is not split here.

## A reading, not an explanation
ρ_S (0.22, 0.25) is near √((1−0.9)/(1+0.9)) = 0.229, what gradients independent from call to call with zero mean would give a 0.9 average. On SOAP's own trajectory the pooled |EMA_0.9 g|/√(EMA_0.9 |g|²) on the block is 0.215 and 0.231, against the same 0.229. The pooled ratio is not the elementwise one that SOAP divides, and batch noise was not separated from a changing mean, so why ρ_S sits there is **[open]**. No decision reads it.

## Truncations and limits
- An accounting split on two separate trajectories, not a comparison of the two directions at one state.
- 1 seed, two states, one block, one problem.
- SOAP's rows of E9R.u1 failed its Verification 2 (Σc_t g_t against saved m, about 0.2%). This split does not use m or c_t: only θ per call.

## Merge text for THEORY.md
None. The identity is bookkeeping on published optimizers' steps.

## Done means
This note is signed; E9R.u1.u3 closes as decided from saved output; no run and no prediction is owed. The knowledge record takes the table as a preliminary, post hoc reading added to DF103's open item (3).

Revive: (T1) a signed design contract takes its step length from a published optimizer's direction size or rate; (T2) a design contract uses an elementwise m/√v normalization and needs ρ predicted.

## Recompute (CPU, seconds)
From `$SCRATCH/hn_logs/bso_E9Ru1/mem/replay_soap.pt` (md5 e7be0973c85e082c74ea6b91b8b6b2ec) and `replay_muon.pt` (md5 f6cb7f426e7db503fb4828e22f0f2020), in float64: take the entries of `theta_mu` and `g_mu` of the tensors named q, k, v, o. Row t−1 is θ_{t−1}, so Δθ_k = row k − row k−1, |θ| = |row k|, η_k as above with η_0 = 0.025 / 0.04, and ρ = |Δθ_k|/(η_k √18432). The pooled EMA ratio weights rows 0..k−1 of g by 0.9^(k−1−t), normalised to sum 1.

## Lookups
Theory relied on: Theorem 2.4; Proposition 5.12b (levels not derived). Facts: DF103 (and its split, E9R.u1.m1). Code read: `bs_optimizer/bench/e9ru1_mem.py`, `optimizer/bench/third_party/muon/muon.py`, `bs_optimizer/bench/bso.py` (muon_build, muon_set_lr). Tried before: none found. Assets reused: the two replay files.
