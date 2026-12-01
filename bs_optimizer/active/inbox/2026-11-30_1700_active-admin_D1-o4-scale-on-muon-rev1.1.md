# D1 (rev 1.1): along published Muon's own step, does O4's order-1 scale recover the line-optimum headroom, and how much of the order-1 decrease does Muon's direction keep? (child of DSCOUT rev 2, md5 03174fa2…; AUTHOR active_admin:am3-proposer (fork), 2026-11-30)
**Why question:** MF3: Muon − SOAP CE end/floor −0.1462 (se 0.0097, 3/3; per step, not equal-flop) motivates the question; D1 asks where Muon's one-step decrease differs (direction or scale): the **direction** (the fraction cos²_G of the order-1 decrease its direction keeps, ESTIMATORS E11) or the **scale** (how far s = 1 sits from the line optimum, and whether O4's η* recovers it, as D3 asks for SOAP); no reading attributes the end-loss gap (L191; at most a facts-based account). **Single-problem** (synthetic teacher-sequence bench, CE). One step only; nothing about the end loss (BEST_STEP §8 L191; F17). RULES_AT: 1708912 HEAD: 6faf59b FRAME_DIFF: read (one login node; login-GPU runs as a class; D6 rev 4 / never drop for drafting; theory pre-check extract).
Theory extract for the tm4 pre-check: `active/inbox/2026-11-30_1700_active-admin_D1-rev1.1-theory-extract.md`.

## Decision (R-H00)
- **Next decisions:** (1) whether a Muon-direction design derives its scale by O4 (+0.48–0.72× SOAP/step; DSCOUT L16) and gets a training-stage contract; (2) whether the polar operator is where Muon's step-level gain sits, which decides if D2's missing theory statement (polar map linearised about m; DSCOUT L27) is drafted next. (2) is also the step-level part of R9 (`active/inbox/2026-11-30_1449_active-admin-am2_R9-answer.md`): MF3 meets R9's first revive condition; D1 answers its step-level part in part (direction and scale), does not supersede it.
- **Named objects (per state, printed by code):**
  - u = d_k/|d_k|, d_k = θ_{k+1} − θ_k, Muon's composite step (Muon group + auxiliary Adam group) from saved state θ_k with batch k+1, replayed by the published code; s = 1 is Muon's own scale (lr_M, aux and schedule at k).
  - **m^Mu, Muon's memory [stand-in for Theorem 10's conditional-mean gradient ḡ; M-a fixed-β, not the theory's prior]:** for the Muon group the Nesterov input n = g.lerp(buf, 0.95) after buf.lerp_(g, 0.05) (muon.py L36–37); for the auxiliary group Adam's bias-corrected exp_avg/(1 − 0.8^t) (betas (0.8, 0.95), MF3). Concatenated over parameters. It is the step-(k+1) input: the saved state holds buf and exp_avg after step k, and the code applies batch k+1's gradient g_{k+1} (buf.lerp_(g_{k+1}, 0.05); exp_avg with t = k+1 in 1 − 0.8^t) before reading it.
  - G_B (batch k+1), G_D (set D) with H_ℓ [truncation: CE loss to order 2, DESIGN L78]; g_D (set D gradient).
  - η*_B = −m^Mu·u/(uᵀG_B u); η*_m = −m^Mu·u/(uᵀG_D u); η*_D = −g_D·u/(uᵀG_D u) [set-D Φ₁ reference, a stand-in] (DESIGN O4 L102–103); s_A, the real-loss line optimum on set A; ρ̂₃₂(u), the edge of R by a labelled estimate; each η and s_A with a cap-set flag.
  - d_ref = −G_D⁺g_D by CG (`stepgap.cg`, right-hand side projected onto range(G_D), E9) at 64, 250, 1000 iterations; **ĉ² := cos²_{G_D}(u, d_ref) = 1 − ê_c** (E11 items 2, 4; ê_c ≤ ê, so each ĉ² overstates the kept fraction, erring toward accepting the direction). (H1) holds exactly for g_D on CE (the per-point g sums to 0 over classes, so it lies in range(H_ℓ)); the E9 projection is a numerical safeguard. The m^Mu pairs need only (H3), checked.
- **Readout (1), as D3 rev 3 L7–L8:** R(η) = N/Dn, N = ΔL_F(η) − ΔL_F(1), Dn = ΔL_F(s_A) − ΔL_F(1), on the same F. SE_R by the paired per-sequence delta method on F plus the η's set-D SE. A state is resolvable if Dn ≥ 2 SE_Dn and Dn ≥ 1e-4 nats (KG1). It counts on a side of 0.5 only if R ± 2 SE_R is wholly on that side. Cap-set on both η and s_A: R = 1 by construction, counts for (a) labelled "cap-set (at ρ̂₃₂)", not for (b)/(c).
- **Rule (1), in this order (late k ∈ {500, 540, 580}; "≥ 2" counts resolvable late states that count on the stated side):** 1. (u) undecided if < 2 late states resolvable. 2. (a) training-stage contract if R(η*_B) > 0.5 at ≥ 2, and ΔL_F(η*_B) ≥ ΔL_F(1) at ≥ 5 of all 6 states. 3. (b-mem) route to memory if R(η*_D) > 0.5 and R(η*_m) < 0.5 at ≥ 2. 4. (b-op) if R(η*_m) > 0.5 and R(η*_B) < 0.5 at ≥ 2. 5. (c) keep Muon's scale if R(η*_D) < 0.5 at ≥ 2. 6. Otherwise (u).
- **Readout (2):** Q_k = ĉ²(u_Muon, θ^Mu_k) / ĉ²(u_SOAP, θ^SOAP_k) at k ∈ {150, 500}. Same step index, **different trajectories**, labelled so (not shared states). SE of each ĉ² from 4 disjoint 256-sequence quarters of D (spread/2), SE_Q by the delta method. A k counts only if its CG relative residual is ≤ 0.1 at 1000 iterations for both directions and Φ₁(d_ref) changes by ≤ 10% from 250 to 1000 iterations. That change is a self-consistency spread, not an error bound. Each ĉ² overstates cos²_G, but Q's bias has unknown sign: E11.4 gives ê − ê_c = δ₀(1 − ê)/(D − δ₀) per direction, and δ₀ is not printed, so the residual gate limits the bias without signing it.
- **Rule (2), in this order:** 1. (u2) undecided if either k does not count. 2. (op-Mu) Q − 2 SE_Q ≥ 2 at both k: Muon's direction keeps ≥ 2× SOAP's order-1 fraction. D2's statement is drafted next (theory/inbox). 3. (op-SOAP) Q + 2 SE_Q ≤ 0.5 at both k. 4. (same) 0.5 < Q − 2 SE_Q and Q + 2 SE_Q < 2 at both k: direction quality does not separate them at factor 2, so it points to scale at the step level only (readout 1 beside D3's). 5. Otherwise (u2).
- **Precision:** factor 2 in R and in Q, read only outside 2 SE; η to ±10%. **Effort: small.** **Stop:** both tables and both branches printed by code.

## Needed? (R-H0)
- **R-H0a: PARTLY_ANSWERED.** Given: O4's η* exactly for Φ₁; E11's ê = 1 − cos²_G and the inexact-reference bias direction; E9's projection; the cap = edge of R (E10, BEST_STEP L9, L19); end loss not theory (§8 L191). No statement covers the polar map (DSCOUT L27), so nothing predicts Muon's ĉ². Not decided: η* against s_A along Muon, the m/G split, ĉ²'s value.
- **R-H0b: PARTLY_MEASURED.** MF3 (pairs, 3 seeds), MF2 (preliminary); F20 (SOAP's split at θ_150/θ_500; corner d residual 0.053/0.072; cos(m, g_D) 0.049/0.075); F16/F3 (SOAP's own-step headroom); F21 (estimate-relative; **Muon's direction unmeasured**). Not measured: any η*, s_A, ê along Muon's step. RUNS.md has no D1 row; no held/ or dbg_* run reads these (searched `muon`, `cos`, `E11`).
- **R-H0c: NOT_DONE_BEFORE.** Tb (signed, not run) splits Muon's s = 1 decrease by parameter group at the same pair and states. It shares states, not quantities: D1 reads scale and E11 direction quality for the whole step. R9 and R11 are answered "not needed now". D3 is the SOAP twin. C6, C8–C11 are untouched.

## Method (one step at saved states; no training run)
- **States:** CE, MF3 pair lr_M 0.04, aux 0.16, seed 5, the P6 lrgrid run `$SCRATCH/hn_logs/bso_P6_muon/lrgrid_ce/states/ce_s5_l0.04/lr0.04_aux0.16/state_00{100,150,300,500,540,580}.pt` (md5 f6ff4d45…, 4e756b89…, d96052fb…, ee55b7be…, 8347bc1c…, 45cbe4f5…). They hold the parameters, Muon buffers and aux moments; one step k → k+1 is taken by `bso.muon_build`/`muon_set_lr` as `bench/muon_replay.py` (26b90140…) does. **Reproduction check:** replay k → k+10 matches the saved state_{k+10} and the logged held-out values (as muon_replay).
- **SOAP side of (2):** F20's θ_150/θ_500 (D3 rev 3 L24 paths, d_soap 6c6fbf1a…/76869d38…) and g_D from `bso_A1s3_r1/s{150,500}/tensors/`. d_ref is redone there with the same 64/250/1000-iteration CG and projection (F20 L30), so both directions use one reference procedure.
- Sets D (1024 sequences, seed 31001), A (1024, seed 31021), F (2048, seed 31002); TF32 off, flag logged (KG2). Cap: one ρ̂₃₂(u) per state on unit-norm u (batch k32, F21/P1's choice; labelled estimate, not checked along Muon's direction); every η and the s_A grid capped at it; never "inside R" (CHARTER L390, L401). r_lin is reported, never a cap.
- New code: `bench/d1_scale.py` (reuses `a1s3_split.py` dd0ce4ed… G-products and `stepgap.cg`; D3's `d3_scale.py` when signed).

## Predictions (proposer, facts-based; the theory admin's in its note)
- η*_B 0.5–2 at k ≤ 300, 1–4 late (55%). ≥ 2 late states resolvable (60%). Branch (1): (u) 35%, (a) 25%, (b-mem) 15%, (b-op) 5%, (c) 20%.
- ĉ²(Muon) 0.05–0.3, ĉ²(SOAP) 0.03–0.2 (50%). Branch (2): (u2) 30%, (same) 40%, (op-Mu) 20%, (op-SOAP) 10%.

## Cost (1 F = 1.51e8 flops, bso.py:53–54)
- (1): six states as D3 without its replays: ≈ 9e3 F (s_A grids, ρ̂₃₂ 6 × 106 F, products on D, scores on F), plus reproduction steps 6 × 10 × 3.4 F ≈ 2e2 F → ≈ 1.4e12 flops.
- (2): four CG solves at 1000 iterations ≈ 4 × 9.5e4 F ≈ 5.8e13 flops (Tb's 3.6e12 per 250-iteration solve, ×4).
- **Total ≈ 6e13 flops, ≈ 6 min at 5.6e-12 s/flop; ≈ 20 min wall.** Login-GPU lane (CHARTER "Login-GPU runs as a class"), coordinator-scheduled.

## RUN PLAN (RUN lines come from the code note; order fixed in code)
`d1_smoke_cpu` (login CPU, `env CUDA_VISIBLE_DEVICES= YDEV=cpu`, θ_150, pass `D1 SMOKE OK`) → `d1_repro` (lane check_repro `REPRO OK`; replay 150 → 160 equals state_00160 to 1e-6 rel; pass `D1 REPRO OK`) → `d1_scale` (pass `D1 SCALE OK` with table (1) and its branch) → `d1_ehat` (pass `D1 EHAT OK` with table (2) and its branch). **Stop:** a non-finite loss at a scored step → "left R or unclassified" (E10 item 5); if that step's η or s_A ≤ ρ̂₃₂/2, also `INVESTIGATE` (code check, CHARTER L390). A non-finite diagnostic (ρ̂, uᵀGu, CG) → `INVESTIGATE`. Replay mismatch → `REPLAY DOES NOT REPRODUCE`, halt. OUT `$SCRATCH/hn_logs/bso_D1/<label>/`.

## Code-audit items (R-H1, R-H1b)
- m^Mu read from the optimizer state as named above, not recomputed. u from the published step. η*s against O4 with H_ℓ. (H3) uᵀGu > 0 checked and printed. ĉ² against E11 item 2 with d_ref projected (E9). Residuals at 64/250/1000. Precedence of both rules in code. SE_R, SE_Q printed. Provenance: md5s, commit, clean tree, `PROVENANCE UNCHANGED`.

## Lookups
- Theory: DESIGN O4 (L102), O5, L78; ESTIMATORS E2, E9, E10, E11 (L122–143); BEST_STEP L9, L19, §8 L191. New mathematics: none (the delta-method SE is standard).
- Facts: MF3, MF2 (preliminary), F3, F16, F17, F20, F21, KG1, KG2.
- Tried before: Tb, D3, R9/R11 answers, A5, P6.
- Labels: 1 seed, CE, single-problem, preliminary. Seeds 6–7 only if (a) or (op-Mu) is reached.
- Movement: new item (child of DSCOUT). Stuck loop: no.

## CHANGES (rev 1.1, all WORDING; tm4 theory pre-check)
1. WORDING: the Why line no longer implies a one-step split locates the 600-step gap (L191); rule (2) "(same)" now says it points to scale at the step level only.
2. WORDING: m^Mu named as the step-(k+1) input (batch k+1's gradient; t = k+1).
3. WORDING: Q's bias has unknown sign (E11.4, δ₀ not printed), stated beside the residual gate.
4. WORDING: (H1) holds exactly for g_D on CE (range(H_ℓ)); E9 projection a safeguard; m^Mu pairs need (H3) only.
