# D3 (rev 2): does O4's computable order-1 scale recover SOAP's own-direction headroom, and which estimate loses it? (child of DSCOUT rev 2, md5 9f78d681… via CARRY; author active_admin:am2-proposer (fork), 2026-11-30)
**Why question:** along published SOAP's own step u (fixed-β memory M-a; SOAP's own scale is c = 1), how much of the gap between SOAP's decrease at s = 1 and the real-loss line optimum s_A (F3, F16, F20 corner a) does O4's closed-form η* = −ḡ·u/(uᵀGu) (DESIGN O4, exact for Φ₁, R dropped) recover, early and late — and is a shortfall the order-1 truncation, the gradient estimate (m vs g_D) or the batch operator (G_B vs G_D)? **Single-problem** (synthetic teacher-sequence bench, CE). One step only; end loss not predicted (BEST_STEP §8 L191; F17).

## Decision (R-H00)
- **Next decision:** whether the next design derives its scale by O4 (+0.48–0.72× SOAP per step, DSCOUT rev 2) and gets a training-stage contract; or the gap routes to memory (D4, D6) or to an operator item; or the fixed rate is kept.
- **Readout:** R(η) = (ΔL_F(η) − ΔL_F(1))/(ΔL_F(s_A) − ΔL_F(1)), the recovered share of the s = 1 → s_A gap along u, scored on F. A state is **resolvable** if |ΔL_F(s_A) − ΔL_F(1)| ≥ 2 × its F-sampling SE and ≥ 1e-4 nats (KG1 floor). Three scales: η*_B = −m·u/(uᵀG_B u); η*_m = −m·u/(uᵀG_D u); η*_D = −g_D·u/(uᵀG_D u). B → m isolates the batch operator; m → D isolates the gradient estimate (memory).
- **Rule (late states k ∈ {500, 545, 585}; "≥ 2" counts resolvable late states only):**
  - **(u) undecided** if fewer than 2 late states are resolvable (θ_500's gap ≈ 1.1e-4, KG1: likely not resolvable). Nothing is routed.
  - **(a) training-stage contract** if R(η*_B) ≥ 0.5 at ≥ 2 resolvable late states and ΔL_F(η*_B) ≥ ΔL_F(1) at ≥ 5 of 6 states. Carried condition: that contract states how it avoids F17's result (one-step optimum, higher end loss).
  - **(b-mem) route to D4, D6** if R(η*_D) ≥ 0.5 but R(η*_m) < 0.5 at ≥ 2 resolvable late states (the gradient estimate loses it).
  - **(b-op) route to an operator item** (batch kernel estimate; DSCOUT's operator rows) if R(η*_m) ≥ 0.5 but R(η*_B) < 0.5 there.
  - **(c) keep the fixed rate** if R(η*_D) < 0.5 at ≥ 2 resolvable late states (the order-1 scale does not carry the headroom along u). 1 seed, preliminary; not a closure of the O4-scale line.
- **Precision:** factor 2 in R (0.5 the line); η to ±10%. **Effort: small.** **Stop:** the table per state and the branch.

## Needed? (R-H0)
- **R-H0a: PARTLY_ANSWERED.** Theory gives η* exactly for Φ₁ (O4), the order-k limit inside ρ(u) (O5), the cap = edge of R (BEST_STEP §0, §4; E10), the excess at O4's scale and an inexact reference's bias (E11), and that a scale read on the next batch breaks M1–M3's setting (ESTIMATORS E2; here η*_B is read on step k's own batch, inside 𝓘_k, so E2's setting holds; m includes step k's batch, so η*_B's numerator and G_B share it and the ratio is biased, tm3 R-H1). Not decided: where η* sits against the real optimum at these states, and the m/G split — measured.
- **R-H0b: PARTLY_MEASURED.** F3 (CE 0.02: s_line 1.9–8 at k ≥ 505), F16 (tuned 0.025, 3 seeds: s_A > 1 after k_x = 495), F20 corner a (seed 5: s_A 0.527, ΔL_F 0.001883 at θ_150; 1.894, 0.000984 at θ_500; s = 1: 3.24e-4, 8.72e-4), F19 (order 1 misses the real loss at SOAP's step by 3.21e-4 at θ_150, order 2 within 3.2e-6), F10 (ρ̂ ≈ 2.5 along SOAP's step), F21 (rough R: r_lin "(excluded)", CE median 1.158, max 2.036 against order 32; k32 batch root test within factor 2 at all 40 CE points), KG1 (1e-4 reading floor), KG2 (TF32 off for D/A/F draws). η* along SOAP's step: not measured (RUNS, observations, FACTS searched).
- **R-H0c: NOT_DONE_BEFORE.** A5 (F16, F17: real-loss line optimum by an oracle; in the tail it raised the end loss); OH1 v2 / OH1-r3 / OH1 v4 ran O4's η* (`jvp`) along OH1's own direction over 600 steps (ON_HOLD L13, L26, L42–50), and P1 began from v2's "line > jvp" MSE gap; OH4, OH6 on hold. D3 differs: SOAP's own step, one step, CE, against s_A, with the m/G split. **So:** a measurement of what the theory leaves open.

## Method (one step at saved states; no training run)
- **States (seed 5, published SOAP, CE 0.025, F1c run):** θ_150 (`bso_A1s1a_pilot/tensors/theta_150.pt` 9fd7c960…, d_soap 6c6fbf1a…), θ_500 (`bso_A1s3_r1/state500/tensors/theta_500.pt` abecb63c…, d_soap 76869d38…); θ_105, θ_305, θ_545, θ_585 replayed by `bench/a1late_state.py` (c823921c…), each with held-out at k equal to F1c's json exactly.
- **u:** SOAP's actual step at the state (its m, v, basis, scheduled rate; c = 1). G_B: batch Gauss–Newton with the softmax Hessian H_ℓ [truncation: CE G to order 2 in the loss, DESIGN L78]. η*_D, η*_m: on set D (1024 sequences as F20): the **set-D Φ₁ reference**, a stand-in, never d*, never "full-data". η*_m reuses uᵀG_D u (no extra cost).
- **Cap and s_A:** one ρ̂₃₂(u) per state (batch k32 root test, F21/P1's choice; a labelled estimate). Every η and the s_A grid (`a5_line.py`'s grid on set A, seed 31021) are capped at ρ̂₃₂(u); s_A is labelled "real-loss line optimum along u, capped at the k32 estimate (membership in R by estimate only)". r_lin is reported, never used as a cap (closed/SUMMARY L24–L26; F21 "(excluded)"). R is not the focus (CHARTER L401). D, A, F drawn with TF32 off, flag logged (KG2).
- **Truncations:** order 1 (O4); batch for η*_B; CE only; one seed.

## Predictions (proposer, facts-based)
- η*_B 0.3–0.9 at θ_150 (s_A 0.527); 1.1–3.0 at θ_500 (s_A 1.894) (60%). θ_500 not resolvable (70%). Branch: (a) 35%, (b-mem) 15%, (b-op) 10%, (c) 20%, (u) 20%. η*_D closer to s_A than η*_B at ≥ 4 of 6 states (60%).

## Cost (1 F = 1.51e8 flops, bso.py:53–54)
- Replays 105 + 305 + 545 + 585 steps × 4.14 F ≈ 6.3e3 F; s_A grids at 4 new states 4 × 46 × 32 F ≈ 5.9e3 F; ρ̂₃₂ 6 × 106 F ≈ 640 F; per state 2 JVPs + D products + 5 scores on F (5 × 64 F). Total ≈ 1.5e4 F + D terms ≈ 2.5e12 flops; ≈ 10–15 min on one GPU.

## Compute and RUN PLAN (CHARTER L404–L406, L412; SWARM_SETUP L49–52)
- CHARTER L412 (owner, 2026-11-30): "Signed runs small enough for a shared login GPU run there through `node/login_run.sh`-style wrapping (the lane's check_repro, then runq with a lane lock), on whichever login node has a free GPU; a node is requested only for work that needs it." D3 is such a run: one login-node GPU lane via the lane's check_repro and runq; no node. The coordinator schedules it (compute stays the coordinator's, L411).
- In order; each step starts only after the previous printed its pass marker and no stop marker (code rule):
  1. `d3_smoke_cpu` (login CPU, `env CUDA_VISIBLE_DEVICES= YDEV=cpu`, thread-capped; θ_150): prints η*_B, η*_m, η*_D, ρ̂₃₂, ΔL_F(1); pass `D3 SMOKE OK`; stop: non-finite, `INVESTIGATE`.
  2. `d3_repro`: lane check_repro → `REPRO OK`; F20 corner a at θ_150 (ΔL_F 0.001883 at s_A 0.527) to 1e-6 rel with TF32 off → `D3 REPRO OK`.
  3. `d3_states`: replays θ_105/305/545/585; pass `STATE <k> OK` per state; stop on mismatch.
  4. `d3_onestep`: 6 states; reads states by manifest md5s; pass `D3 ONESTEP OK` with the table and the branch printed by code. Stop: any non-finite → class (i) "left R or unclassified" (E10 item 5); if η ≤ ρ̂₃₂/2 (inside F21's factor-2 band) also `INVESTIGATE` (bug search before any result of this code is used, CHARTER L390); never "inside R".
- New code `bench/d3_scale.py` (code audit; theory R-H1b trace of η*_B, η*_m, η*_D against O4 with H_ℓ). Provenance as the other wrappers: d3_scale.py md5, commit, clean tree, `PROVENANCE UNCHANGED`, output md5s. OUT: `$SCRATCH/hn_logs/bso_D3/<label>/`.

## Problem set and labels
- First the synthetic bench (CE). Then, once BENCH2's harness and tuned published SOAP exist: CIFAR-100 and 1-D KS (MSE; any memory reading there waits on MSEgap). Labels: 1 seed, 6 states, CE, single-problem, preliminary; seeds 6, 7 at the late states only if (a), (b-mem) or (b-op) is reached (+≈1.6e4 F, same lane).

## Lookups
- Theory: DESIGN O4, O5, L78; BEST_STEP §0, §4, §8 L191; ESTIMATORS E2, E7, E10, E11. New mathematics: none.
- Facts: F3, F10, F16, F17, F19, F20, F21, KG1, KG2 (1 seed except F16). Tried before: A5, OH1 v2/r3/v4 `jvp`, P1, OH4, OH6 — differences above. Movement: new item (child of DSCOUT). Stuck loop: no.

## CHANGES (rev 2)
1. STRUCTURAL (am2 S1, tm3 S1): mixed scale η*_m added; branch (b) split into (b-mem) and (b-op).
2. STRUCTURAL (tm3 S2, km2 fix 2): third late state θ_585; counts over resolvable late states; new outcome (u) undecided; (c) requires η*_D to fail at resolvable states.
3. STRUCTURAL (tm3 S3): s_A grid capped at the same labelled ρ̂₃₂ estimate as the η's.
4. STRUCTURAL (cm S1, km2 fix 1): divergence rule: class (i) "left R or unclassified" by default; bug search only inside F21's band of the k32 estimate; r_lin reported, never a cap; closed/SUMMARY L24–L26 cited.
5. WORDING: set-D reference (am2 W2); F17 carried condition (am2 W3); login-GPU rule quoted (am2 W1); E2 cite and shared-batch bias (tm3); CE G order 2 in truncations (tm3); OH1 jvp arms and P1 cited (cm W1); F18 → F19 (cm W2, km2 W1); (c) not a closure (cm W3); s_A label (cm W4); KG1, KG2, F21 "(excluded)" (km2 W2, W3); provenance plan (km2 W4).
