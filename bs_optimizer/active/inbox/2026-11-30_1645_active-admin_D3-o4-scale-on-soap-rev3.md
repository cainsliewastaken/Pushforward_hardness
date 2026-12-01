# D3 (rev 3): does O4's computable order-1 scale recover SOAP's own-direction headroom, and which estimate loses it? (child of DSCOUT rev 2, md5 9f78d681… via CARRY; author active_admin:am2-proposer (fork), 2026-11-30; continued after the charter §6 step-back on the owner's "Continue", relayed by the coordinator, 2026-11-30)
**Why question:** along published SOAP's own step u (fixed-β memory M-a; SOAP's own scale c = 1), how much of the gap between SOAP's decrease at s = 1 and the real-loss line optimum s_A (F3, F16, F20 corner a) does O4's closed-form η* = −ḡ·u/(uᵀGu) (DESIGN O4, exact for Φ₁, R dropped) recover, early and late — and is a shortfall the order-1 truncation, the gradient estimate (m vs g_D) or the batch operator (G_B vs G_D)? **Single-problem** (synthetic teacher-sequence bench, CE). One step only; end loss not predicted (BEST_STEP §8 L191; F17).

## Decision (R-H00)
- **Next decision:** whether the next design derives its scale by O4 (+0.48–0.72× SOAP per step, DSCOUT rev 2) and gets a training-stage contract; or the gap routes to memory (D4, D6) or to an operator item; or the fixed rate is kept.
- **Measurements per state (printed by code):** η*_B = −m·u/(uᵀG_B u) [estimate: batch of step k]; η*_m = −m·u/(uᵀG_D u) [mixed]; η*_D = −g_D·u/(uᵀG_D u) [set-D Φ₁ reference, a stand-in]; s_A [real-loss line optimum on set A, capped]; ρ̂₃₂(u) [labelled estimate of the edge of R]; each η and s_A with a **cap-set flag** (at ρ̂₃₂); SE of η*_m, η*_D from set D's per-sequence terms (delta method; η*_B is the design's own value, no sampling SE); ΔL_F at s = 1, each η and s_A.
- **Readout:** R(η) = N/Dn with N = ΔL_F(η) − ΔL_F(1), Dn = ΔL_F(s_A) − ΔL_F(1), all on the same F. **Error:** SE_R from the paired per-sequence differences on F (delta method: SE_R² ≈ (SE_N² + R² SE_Dn² − 2R Cov)/Dn²), plus the η's set-D SE propagated through ΔL_F's slope. A state is **resolvable** if Dn ≥ 2 SE_Dn and Dn ≥ 1e-4 nats (KG1). At that edge SE_Dn/Dn reaches 0.5, so R's interval can span 0.5; therefore a state **counts on a side** of 0.5 only if R ± 2 SE_R lies wholly on that side, and is otherwise **indeterminate**.
- **Cap-set states:** where η and s_A are both cap-set, R = 1 by construction; such a state counts for (a) labelled "cap-set (at ρ̂₃₂)" (CHARTER L395) and does not count for (b-mem), (b-op) or (c), which then compare caps, not scales.
- **Rule, applied in this order; the first that holds is the decision (late states k ∈ {500, 545, 585}; "≥ 2" counts resolvable late states that count on the stated side):**
  1. **(u) undecided** if fewer than 2 late states are resolvable.
  2. **(a) training-stage contract** if R(η*_B) > 0.5 at ≥ 2, and ΔL_F(η*_B) ≥ ΔL_F(1) at ≥ 5 of all 6 states (all states, resolvable or not, deliberately: a scale that loses at s = 1-relative early states is not adopted). Carried condition: that contract states how it avoids F17's result.
  3. **(b-mem) route to D4, D6** if R(η*_D) > 0.5 and R(η*_m) < 0.5 at ≥ 2 (the gradient estimate loses it).
  4. **(b-op) route to an operator item** if R(η*_m) > 0.5 and R(η*_B) < 0.5 at ≥ 2 (the batch operator loses it).
  5. **(c) keep the fixed rate** if R(η*_D) < 0.5 at ≥ 2 (order 1 does not carry the headroom along u). 1 seed, preliminary; not a closure of the O4-scale line.
  6. **Otherwise (u).**
- **Precision:** factor 2 in R (0.5 the line, read only outside 2 SE_R); η to ±10%. **Effort: small.** **Stop:** the table per state and the branch printed by code.

## Needed? (R-H0)
- **R-H0a: PARTLY_ANSWERED.** Theory gives η* exactly for Φ₁ (O4), the order-k limit inside ρ(u) (O5), the cap = edge of R (BEST_STEP §0, §4; E10), the excess at O4's scale (E11), and E2 (a scale read on the next batch breaks M1–M3's setting; η*_B is read on step k's own batch, inside 𝓘_k, and shares it with m, so the ratio is biased). Not decided: where η* sits against the real optimum here, and the m/G split.
- **R-H0b: PARTLY_MEASURED.** F3 (CE 0.02: s_line 1.9–8 at k ≥ 505); F16 (0.025, 3 seeds: s_A > 1 after k_x = 495); A5 stage 1 seed 5 (`bso_A5_line_r2/ce_s5.json`, rows k = 105, 305, 545, 585: s_A 0.789, 0.493, 2.368, 13.316, uncapped, A5's set A; LA1 − LA_sA 1.86e-4, 7.23e-4, 2.39e-4, 1.84e-3) — D3 re-reads these because they are uncapped and scored on A5's sets, not capped at ρ̂₃₂ and scored on the common F; F20 corner a (s_A 0.527, ΔL_F 0.001883 at θ_150; 1.894, 0.000984 at θ_500; s = 1: 3.24e-4, 8.72e-4); F19 (order 1 misses the real loss at SOAP's step by 3.21e-4 at θ_150, order 2 within 3.2e-6); F10 (ρ̂ ≈ 2.5); F21 (estimate-relative, 1 seed: r_lin "(excluded)", CE median 1.158, max 2.036 vs order 32; k32 within factor 2 at 40/40 CE points); KG1, KG2. η* along SOAP's step: not measured.
- **R-H0c: NOT_DONE_BEFORE.** A5 (F16, F17); OH1 v2 / r3 / v4 `jvp` (O4 along OH1's own direction, 600 steps; ON_HOLD L13, L26, L42–50) and P1's origin; OH4, OH6 on hold. D3: SOAP's own step, one step, CE, against capped s_A on common F, with the m/G split. **So:** a measurement of what the theory leaves open.

## Method (one step at saved states; no training run)
- **States (seed 5, published SOAP, CE 0.025, F1c run):** θ_150 (`bso_A1s1a_pilot/tensors/theta_150.pt` 9fd7c960…, d_soap 6c6fbf1a…), θ_500 (`bso_A1s3_r1/state500/tensors/theta_500.pt` abecb63c…, d_soap 76869d38…); θ_105/305/545/585 replayed by `bench/a1late_state.py` (c823921c…), held-out at k equal to F1c's json exactly.
- G_B, G_D with the softmax Hessian H_ℓ [truncation: CE G to order 2 in the loss, DESIGN L78]. Set D: 1024 sequences, seed 31001 (as F20); A: 1024, seed 31021; F: 2048, seed 31002; all drawn TF32 off, flag logged (KG2).
- **Cap:** one ρ̂₃₂(u) per state on u normalised to unit norm before the root test, then rescaled (batch k32, F21/P1's choice; labelled estimate). Every η and the s_A grid capped at it; s_A labelled "membership in R by estimate only". r_lin reported, never a cap (closed/SUMMARY L24–L26). R is not the focus (CHARTER L401).

## Predictions (proposer, facts-based)
- η*_B 0.3–0.9 at θ_150; 1.1–3.0 at θ_500 (60%). θ_500 not resolvable (70%); θ_585 resolvable (A5 gap 1.84e-3) (75%); s_A cap-set at θ_585 (65%, A5's uncapped 13.3 vs ρ̂ ≈ 2.5). Branch: (u) 30%, (a) 30%, (b-mem) 15%, (b-op) 5%, (c) 20%.

## Cost (1 F = 1.51e8 flops, bso.py:53–54)
- Replays ≈ 6.3e3 F; s_A grids at 4 new states ≈ 5.9e3 F; ρ̂₃₂ 6 × 106 F; per state 2 JVPs + D products + 5 scores on F. Total ≈ 1.5e4 F + D terms ≈ 2.5e12 flops; ≈ 10–15 min on one GPU.

## Compute and RUN PLAN
- CHARTER L412 (owner, 2026-11-30): "Signed runs small enough for a shared login GPU run there through `node/login_run.sh`-style wrapping (the lane's check_repro, then runq with a lane lock), on whichever login node has a free GPU; a node is requested only for work that needs it." D3: one login-GPU lane, no node; scheduled by the coordinator (L411). `bench/d3_scale.py` does not exist yet: **RUN lines come from the code note**, in this order with these markers (code rule, no mid-plan decisions): `d3_smoke_cpu` (login CPU, `env CUDA_VISIBLE_DEVICES= YDEV=cpu`, θ_150; pass `D3 SMOKE OK`) → `d3_repro` (lane check_repro `REPRO OK`; F20 corner a at θ_150 to 1e-6 rel, TF32 off; pass `D3 REPRO OK`) → `d3_states` (pass `STATE <k> OK` per state) → `d3_onestep` (pass `D3 ONESTEP OK` with the table and the branch).
- **Stop markers:** a non-finite loss at a scored step → class (i) "left R or unclassified" (E10 item 5); if that step's η or s_A ≤ ρ̂₃₂/2 also `INVESTIGATE` (a check of the code, not a reading of R; CHARTER L390). A non-finite **diagnostic** (e.g. ρ̂ or rho_of overflow, a non-finite uᵀGu) is a code defect → `INVESTIGATE`, not class (i). Never "inside R".
- **Code conditions (theory R-H1b trace):** η*_B, η*_m, η*_D against O4 with H_ℓ; u normalised before the root test; cap-set flags printed per arm and for s_A; precedence applied in code as listed; SE_R printed; TF32 off. Provenance: d3_scale.py md5, commit, clean tree, `PROVENANCE UNCHANGED`, output md5s. OUT: `$SCRATCH/hn_logs/bso_D3/<label>/`.

## Problem set and labels
- First the synthetic bench (CE); then CIFAR-100 and 1-D KS once BENCH2's harness and tuned published SOAP exist (KS memory readings wait on MSEgap). Labels: 1 seed, 6 states, CE, single-problem, preliminary; seeds 6, 7 at the late states only if (a), (b-mem) or (b-op) is reached (+≈1.6e4 F, same lane).

## Lookups
- Theory: DESIGN O4, O5, L78; BEST_STEP §0, §4, §8 L191; ESTIMATORS E2, E7, E10, E11. New mathematics: none (the delta-method SE is standard, stated above). Facts: F3, F10, F16, F17, F19, F20, F21, KG1, KG2, A5 stage 1 seed-5 rows. Tried before: A5, OH1 jvp arms, P1, OH4, OH6. Movement: new item (child of DSCOUT). Stuck loop: no.

## CHANGES (rev 3)
1. STRUCTURAL (am2 S1, tm3 W3): measurements listed per state with labels, cap-set flags and errors; explicit precedence (u), (a), (b-mem), (b-op), (c), otherwise (u).
2. STRUCTURAL (am2 S2): SE_R by paired delta method on F plus the η's set-D SE; a state counts only when R ± 2 SE_R lies on one side of 0.5, else indeterminate.
3. WORDING: owner's "Continue" cited; tm3 W1 (non-finite diagnostic = code defect), W2 (cap-set flags; R = 1 when both cap-set); tm3 code conditions; km2 N1 (F21 "estimate-relative"), N2 (set D seed 31001); cm W5 (A5 stage-1 seed-5 s_A and why re-read); am2 W1 (which η triggers INVESTIGATE; code check), W2 ("≥ 5 of 6" counts all states, deliberately).
