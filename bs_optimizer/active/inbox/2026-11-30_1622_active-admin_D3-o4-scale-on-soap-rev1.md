# D3 (rev 1): does O4's computable order-1 scale recover SOAP's own-direction headroom? (child of DSCOUT rev 2, md5 9f78d681… via CARRY; author active_admin:am2-proposer (fork), 2026-11-30)
**Why question:** along published SOAP's own step u (fixed-β memory, DESIGN M-a), how much of the gap between SOAP's decrease at s = 1 and the real-loss line optimum s_A (F3, F16, F20 corner a) does O4's closed-form scale η* = −ḡ·u/(uᵀGu) (one Jacobian–vector product) recover, early and late — and is any shortfall the order-1 truncation or the batch estimate of ḡ and G? **Single-problem** (synthetic teacher-sequence bench, CE); one step only; end loss not predicted (BEST_STEP §8 L191; F17).

## Decision (R-H00)
- **Next decision:** whether the next design derives its scale by O4 (cost +0.48–0.72× SOAP/step, DSCOUT rev 2 cost line) and gets a training-stage contract (D3 stage 2), or keeps SOAP's fixed rate schedule, or (if only the full-data η*_D recovers) routes the gap to the memory candidates (D4, D6).
- **Rule (one step, CE, seed 5, 5 states):** R = (ΔL_F(η) − ΔL_F(1))/(ΔL_F(s_A) − ΔL_F(1)), the recovered share of the s = 1 → s_A gap, read on F. (a) **stage-2 contract** if R(η*_B) ≥ 0.5 at ≥ 2 of the 3 late states (k ≥ 500) and ΔL_F(η*_B) ≥ ΔL_F(1) at ≥ 4 of 5 states; (b) **route to memory** if R(η*_D) ≥ 0.5 there but R(η*_B) < 0.5 (the batch estimate, not the order, loses it); (c) **keep the fixed rate** otherwise (order-1 scale does not carry the headroom along u). Where s_A ≈ 1 (|ΔL_F(s_A) − ΔL_F(1)| < 2 × its F-sampling SE) R is "not resolvable" at that state and does not count.
- **Precision:** factor 2 in R (0.5 is the line); η to ±10%. **Effort: small** (one script on 5 states; seconds–minutes per state). **Stop:** the table per state and the branch (a)/(b)/(c).

## Needed? (R-H0)
- **R-H0a: PARTLY_ANSWERED.** Theory gives η* exactly for the unconstrained order-1 objective Φ₁ (DESIGN O4 [exact for Φ₁; R dropped]), its order-k extension converging to the line minimiser inside ρ(u) (O5), the cap = edge of R (BEST_STEP §0, §4; E10), the excess at O4's scale and the bias of an inexact reference (E11), and that a scale is read on unseen sequences (theory admin's DSCOUT prediction, submitted, not merged). Not decided: how far η* (order 1) sits from the real-loss optimum at these states, and the batch estimate's share — measured here.
- **R-H0b: PARTLY_MEASURED.** F3 (CE 0.02: s_line 1.9–8 at k ≥ 505), F16 (tuned 0.025, 3 seeds: s_A > 1 throughout after k_x = 495), F20 corner a (seed 5: s_A 0.527, ΔL_F 0.001883 at θ_150; s_A 1.894, 0.000984 at θ_500; SOAP s = 1: 3.24e-4, 8.72e-4), F18 (order 1 misses the real loss at SOAP's step by 3.21e-4 at θ_150, order 2 within 3.2e-6), F10 (ρ̂ ≈ 2.5 along SOAP's step), F21 (r_lin rough R, CE median 1.158 vs order 32). η* along SOAP's step: not measured (no O4 fact in knowledge/soap/FACTS.md; OH1 logs eta_star along OH1's own direction; observations and RUNS searched for "eta_star", "O4").
- **R-H0c: NOT_DONE_BEFORE.** A5 (done; F16, F17) measured the real-loss line optimum by an oracle on 1024 fresh sequences and, applied in the tail, raised the end loss (F17); D3 tests a scale the step can compute (one JVP, batch quantities), early and late, one step only. OH6 (on hold) solves SOAP's settings by T1, not a per-step scale. OH4 (on hold) is a diagonal order-1 model of SOAP; D3 uses the full batch GN product along u, no diagonal. **So the task is:** a measurement of what the theory leaves open (order-1 vs real optimum; batch vs full data).

## Method (first measurement only; one step at saved states; no training run)
- **States (seed 5, published SOAP, CE 0.025, F1c run):** θ_150 (`bso_A1s1a_pilot/tensors/theta_150.pt` 9fd7c960…, d_soap 6c6fbf1a…), θ_500 (`bso_A1s3_r1/state500/tensors/theta_500.pt` abecb63c…, d_soap 76869d38…); θ_105, θ_305, θ_545 replayed by `bench/a1late_state.py` (c823921c…) from F1c seed 5, each checked: held-out at k equals F1c's json exactly.
- **u:** SOAP's actual step d_soap at the state (its m, v, basis; rate schedule as F1c). **η*_B** = −m·u/(uᵀG_B u) on the training batch of step k (m = SOAP's bias-corrected first moment: fixed-β memory M-a; G_B the batch Gauss–Newton with the softmax Hessian H_ℓ, DESIGN L78 [truncation: loss to order 2 in the output change]); **η*_D** = −g_D·u/(uᵀG_D u) on set D (as F20) — the full-data Φ₁ reference, a stand-in, never d*. One JVP each (+2–3 F).
- **s_A:** F20's values at θ_150/θ_500; at new states by `a5_line.py`'s grid on set A (1024 sequences, seed 31021). Scores ΔL_F on F (2048 sequences, seed 31002) at s = 1, η*_B, η*_D, s_A.
- **Cap:** every η is compared with r_lin(u) (F21, rough labelled estimate of the edge of R; R is not the focus, CHARTER L401); an η above it is reported "may have left R (estimate)" and scored, never called inside R. No fraction of R is a design option.
- **Truncations:** order 1 (O4); batch for η*_B; CE only; one seed.

## Predictions (proposer, facts-based where stated; theory admin's in its note)
- θ_150: η*_B 0.3–0.9 (s_A 0.527); θ_500: η*_B 1.1–3.0 (s_A 1.894) (60%). Late states k ≥ 500: R(η*_B) ≥ 0.5 at ≥ 2 of 3 (50%); branch (a) 45%, (b) 20%, (c) 35%. η*_D closer to s_A than η*_B at ≥ 3 of 5 states (65%). At θ_150 the order-1 miss of F18 makes R(η*) < 0.5 likely there (60%).

## Cost (1 F = 1.51e8 flops, bso.py:53–54)
- Replays: 105 + 305 + 545 steps × 4.14 F ≈ 3.9e3 F. Line grids at 3 new states: 3 × 46 × 32 F ≈ 4.4e3 F. Per state: 2 JVPs (≈ 6 F) + g_D/G_D·u on D (≈ 3 × |D|/32 F; |D| as F20) + 4 scores on F (4 × 64 F). Total ≈ 1.0e4 F + D terms ≈ 2e12 flops. Wall ≈ 5–10 min on one GPU.

## Lane fit and RUN PLAN (CHARTER L404–L406; SWARM_SETUP L49–52)
- No node: login05's GPU through `bench/runq.sh` with the gate (one lane, ~10 min); smokes on the login node CPU (`env CUDA_VISIBLE_DEVICES= YDEV=cpu`, thread-capped) first, scored before the GPU lines. If a node is held for other signed work, D3 may fill an idle lane only if signed by then.
- RUN PLAN, in order; each step starts only when the previous printed its pass marker and no stop marker (code rule; no values signed mid-plan):
  1. `d3_smoke_cpu` (CPU, θ_150, u = d_soap): prints η*_B, η*_D, ΔL_F(1); pass `D3 SMOKE OK`; stop: non-finite, `INVESTIGATE`.
  2. `d3_repro` (CPU then GPU): `bench/check_repro.sh` → `REPRO OK`; reproduces F20 corner a at θ_150 (ΔL_F 0.001883 at s_A 0.527) to 1e-6 rel → `D3 REPRO OK`; stop otherwise.
  3. `d3_states` (GPU): replays θ_105, θ_305, θ_545; pass `STATE <k> OK` (held-out equal to F1c json); stop on mismatch.
  4. `d3_onestep` (GPU): 5 states; reads states by manifest md5s; pass `D3 ONESTEP OK` with the table; stop: non-finite (classify: η above r_lin → "may have left R"; else a software bug, owner ruling CHARTER L390).
- New code: `bench/d3_scale.py` (code audit; theory R-H1b trace of η*_B/η*_D against O4, H_ℓ in G). OUT_V: `$SCRATCH/hn_logs/bso_D3/<label>/`.

## Problem set and labels
- First: the synthetic bench (CE). Then, after BENCH2's harness and tuned published SOAP exist (BENCH2 deliverables 1–2): CIFAR-100 (classification) and 1-D KS (MSE; MSE results here wait on MSEgap for any memory reading). Every result: 1 seed, 5 states, CE, single-problem, preliminary; seeds 6, 7 at the late states only if branch (a) or (b) is reached (+≈1.2e4 F, same lane).

## Lookups
- Theory: DESIGN O4, O5, L78; BEST_STEP §0, §4, §8 L191; ESTIMATORS E7, E10, E11; theory admin's DSCOUT prediction (submitted, not merged). New mathematics: none.
- Facts: F3, F10, F16, F17, F18, F20, F21 (all preliminary/1 seed except F16: 3 seeds). Tried before: A5 (F16, F17), OH4, OH6 (on hold) — differences above. Movement history: new item (child of DSCOUT). Stuck loop: no.
