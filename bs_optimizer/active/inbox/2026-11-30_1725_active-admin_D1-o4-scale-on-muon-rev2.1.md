# D1 (rev 2.1): along published Muon's own step, does O4's order-1 scale recover the line-optimum headroom, and does Muon's polar operator keep more of the order-1 decrease than SOAP's, on its own memory and the same parameter block? (child of DSCOUT rev 2, md5 03174fa2…; AUTHOR active_admin:am3-proposer (fork), 2026-11-30)
**Why question:** MF3: Muon − SOAP CE end/floor −0.1462 (se 0.0097, 3/3; per step, not equal-flop) motivates the question. D1 asks where Muon's one-step decrease differs:
- the **scale**: how far s = 1 sits from the line optimum, and whether O4's η* recovers it, as D3 asks for SOAP;
- the **operator**: how much of the order-1 decrease available from each optimizer's own memory its operator keeps, on the hidden 2-D matrices that Muon's polar step acts on.

No reading attributes the end-loss gap (L191; at most a facts-based account). **Single-problem** (synthetic teacher-sequence bench, CE). One step only (BEST_STEP §8 L191; F17). RULES_AT: 1708912 HEAD: 1671edd FRAME_DIFF: read (one login node; login-GPU runs as a class; never drop for drafting; theory pre-check extract). Theory extract (items 1–2 of rev 2.1 for tm4): `active/inbox/2026-11-30_1725_active-admin_D1-rev2.1-theory-extract.md`.

## Decision (R-H00)
- **Next decisions:**
  - (1) whether a Muon-direction design derives its scale by O4 (+0.48–0.72× SOAP per step; DSCOUT L16) and gets a training-stage contract;
  - (2) whether D2's missing theory statement (the polar map linearised about m; DSCOUT L27) is drafted next, i.e. whether Muon's polar operator, against SOAP's on the same block, is where a step-level difference sits. (2) is the operator part of R9's step-level question (`active/inbox/2026-11-30_1449_active-admin-am2_R9-answer.md`); it answers that question in part and does not supersede R9.
- **Units:** u = d_k = θ_{k+1} − θ_k (not normalised). s = 1 is Muon's own step; η and s_A are in units of d_k. ρ̂₃₂ is computed on d_k/|d_k| and rescaled by |d_k|.
- **Named objects (per state, printed by code):**
  - **d_k:** Muon's composite step (Muon group plus auxiliary Adam group), from saved θ_k with batch k+1, taken by the published code.
  - **m^Mu [stand-in for Theorem 10's conditional-mean ḡ; M-a fixed-β, not the theory's prior]:** the step-(k+1) input. For the Muon group, the Nesterov input g_{k+1}.lerp(buf, 0.95) after buf.lerp_(g_{k+1}, 0.05) (muon.py L35–36). For the auxiliary group, exp_avg/(1 − 0.8^{k+1}) after the k+1 update (betas (0.8, 0.95), MF3). The saved state holds buf and exp_avg after step k; g_{k+1} is batch k+1's gradient.
  - **m^SOAP:** SOAP's first moment at F20's states (`m.pt`), the input SOAP preconditions [stand-in, M-a].
  - **G and g:** G_B (batch k+1) and G_D (set D) with H_ℓ [truncation: CE loss to order 2, DESIGN L78]; g_D is set D's gradient.
  - **Scales:** η*_B = −m^Mu·u/(uᵀG_B u), η*_m = −m^Mu·u/(uᵀG_D u), η*_D = −g_D·u/(uᵀG_D u) [set-D Φ₁ reference, a stand-in] (DESIGN O4 L102–103). s_A is the real-loss line optimum on set A. ρ̂₃₂ is a labelled estimate of the edge of R. Each η and s_A carries a cap-set flag.
  - **Block μ:** the hidden 2-D matrices (Muon's group; the same parameters in SOAP's model). P_μ is the mask; G_μ = P_μG_DP_μ, as Tb's group mask.
  - **Memory-matched references (CG, `stepgap.cg` bench/stepgap.py L94; right-hand side projected onto range(G), E9):**
    - d_m^X = −G_μ⁺P_μ m^X, for X = Mu, SOAP;
    - for the record, also the composite d_m^{Mu,full} = −G_D⁺m^Mu and d_ref = −G_D⁺g_D.
  - **Operator readout:** c²_op(X) = cos²_{G_μ}(P_μu_X, d_m^X), with u_SOAP = F20's d_soap. Each optimizer's operator on its own memory, same block, own states (E11 item 2 with ḡ := P_μm^X: the fraction of the order-1 decrease available from that memory that the direction keeps).
  - **Record only, no branch keyed:** composite cos²_{G_D}(u, d_m^{Mu,full}) (operator plus aux share) and cos²_{G_D}(u, d_ref) (information plus operator).
  - **Exactness of the CG references:** each c² is computed against an inexact solve, ĉ² = c²·D/(D − δ₀) (E11.4), so it overstates. f̂ = [Φ₁(d_250) − Φ₁(d_1000)]/(−Φ₁(d_1000)) is printed with Φ₁ at 64, 250 and 1000 iterations. It is a spread, not a bound, on f = δ₀/D.
- **Readout (1), labelled, not used for the count:** R(η) = N/Dn, N = ΔL_F(η) − ΔL_F(1), Dn = ΔL_F(s_A) − ΔL_F(1), on the same F. SE_R by the paired delta method "[truncation: first order in SE_Dn/Dn]" is printed only.
- **Side of 0.5 (the count; exact paired statistic, no ratio; as D3 rev 3.2 L8):**
  - Per arm η and state, Z_i = N_i − 0.5·Dn_i over F's 2048 paired per-sequence terms. SE(Z) is the paired sample SE plus the η's set-D SE propagated through ΔL_F's slope [truncation: first order in SE_η/|η|].
  - A state is resolvable if Dn ≥ 2 SE_Dn and Dn ≥ 1e-4 nats (KG1). For a resolvable state (Dn > 0), R > 0.5 ⟺ mean(Z) > 0.
  - It counts above 0.5 if mean(Z) ≥ 2 SE(Z), below 0.5 if mean(Z) ≤ −2 SE(Z), else it is indeterminate.
- **Range of the SE_η propagation** (arms η*_m, η*_D; η*_B has no sampling SE):
  - Per arm and state the code prints r_η = SE_η/|η|, t₁ = |∂ΔL_F/∂η|·SE_η and t₂ = ½|ΔL_F(η+SE_η) + ΔL_F(η−SE_η) − 2ΔL_F(η)| (two extra F-scores, clipped to [0, ρ̂₃₂], flagged when clipped).
  - The arm's side at that state is **indeterminate (first order in SE_η outside range)** if r_η > 0.3 or t₂ > t₁.
  - Limits are D3 rev 3.2's (L9; not yet signed on that contract, so disclosed here): 0.3 because the neglected relative error O(r_η²) ≈ 0.09 sits inside the ±10% η precision; t₂ > t₁ because the first-order term then no longer dominates.
  - Where the cap binds the η by > 2 SE_η, the propagation is dropped (the step is the cap).
- **Cap-set, per arm:** an arm's R at a state is cap-set when that arm's η and s_A are both cap-set (R = 1 by construction). It counts for (a), labelled "cap-set (at ρ̂₃₂)" (CHARTER L395). (b-mem), (b-op) and (c) count a state only if no R in their condition is cap-set. Printed: each branch's cap-set count.
- **Rule (1), in this order** (late k ∈ {500, 540, 580}; "≥ 2" counts resolvable late states that count on the stated side by the Z rule):
  1. (u) undecided if fewer than 2 late states are resolvable.
  2. (a) training-stage contract if R(η*_B) counts above 0.5 at ≥ 2, and ΔL_F(η*_B) ≥ ΔL_F(1) at ≥ 5 of all 6 states. All states count, resolvable or not, deliberately; the sign is read without 2 SE, with N and SE_N printed per state. That contract states how it avoids F17's result (one-step optimum, higher end loss).
  3. (b-mem) route to memory (D4, D6) if, at ≥ 2 states where both hold (range rule applied), R(η*_D) counts above 0.5 and R(η*_m) counts below 0.5.
  4. (b-op) route to an operator item (the G_B share: G_B against G_D in the scale) if, at ≥ 2 states where both hold (range rule for η*_m), R(η*_m) counts above 0.5 and R(η*_B) counts below 0.5.
  5. (c) keep Muon's scale if R(η*_D) counts below 0.5 at ≥ 2 (range rule). 1 seed, preliminary; not a closure of the O4-scale line.
  6. Otherwise (u). The code prints which (u): step 1, or step 6 (no rule met, indeterminate states included).
- **Readout (2):** Q_op,k = c²_op(Mu at θ^Mu_k)/c²_op(SOAP at θ^SOAP_k), k ∈ {150, 500}. Same step index on **different trajectories** (not shared states), labelled so. SE of each c² is sd/√4 over 4 disjoint 256-sequence quarters of D; SE_Q by the delta method.
  - A k counts only if, for **the two memory-matched solves Q_op uses** (d_m^Mu and d_m^SOAP on block μ), the CG relative residual is ≤ 0.1 at 1000 iterations and f̂ ≤ 0.1. The record-only solves (d_ref, d_m^{Mu,full}) print their residual, Φ₁ per iteration count and f̂, and gate nothing.
  - Then Q's multiplicative bias (1 − f_SOAP)/(1 − f_Mu) lies in [0.9, 1/0.9] if f ≤ f̂. This is a spread-based band, not an error bound.
- **Rule (2), in this order:**
  1. (u2) undecided if either k does not count.
  2. (op-Mu) Q_op − 2 SE_Q ≥ 2 at both k: Muon's polar operator keeps ≥ 2× SOAP's operator's fraction of its own memory's order-1 decrease on block μ. D2's statement is drafted next (theory/inbox).
  3. (op-SOAP) Q_op + 2 SE_Q ≤ 0.5 at both k: D2 is not drafted for operator reasons.
  4. (same) 0.5 < Q_op − 2 SE_Q and Q_op + 2 SE_Q < 2 at both k: the operators do not separate at factor 2 on block μ. The operator part of R9 is not located there, at the step level only.
  5. Otherwise (u2).
- **Printed per state and optimizer (WORDING, DERIV):** c²_op on block μ with its operator flop cost per step by FL1's method (Muon's Newton–Schulz products; SOAP's preconditioner rotations and refresh amortised), labelled "different trajectories".
- **Precision:** factor 2 in R (via Z) and Q_op, read only outside 2 SE; η to ±10%. **Effort: small.** **Stop:** both tables, the record columns and both branches, printed by code.

## Needed? (R-H0)
- **R-H0a: PARTLY_ANSWERED.**
  - Given: O4's η* exactly for Φ₁; E11's ê = 1 − cos²_G for any (ḡ, G) with (H1)–(H3), and the inexact-reference bias; E9; the cap is the edge of R (E10; BEST_STEP L9, L19); the end loss is not theory (§8 L191).
  - (H1) holds exactly for g_D on CE (the per-point g sums to 0 over classes, so it lies in range(H_ℓ)). For m^X the E9 projection makes (H1) hold for the projected memory, and the projected norm is printed. (H3) uᵀGu > 0 is checked.
  - No statement covers the polar map (DSCOUT L27).
  - Not decided: η* against s_A along Muon; the m/G split; c²_op's value.
- **R-H0b: PARTLY_MEASURED.**
  - MF3 (pairs, 3 seeds); MF2 (preliminary); F20 (SOAP's split at θ_150/θ_500; corner d residual 0.053/0.072; cos(m, g_D) 0.049/0.075); F16, F3; F21 (estimate-relative; Muon's direction unmeasured).
  - P7 rev 5.1 item 2 (RUNS L447): L = 0 reference solves at SOAP k = 400/500/550 converged; lagged ones mostly did not. This bears on the residual gate at θ_500.
  - Not measured: any η*, s_A or c² along Muon.
- **R-H0c: NOT_DONE_BEFORE.**
  - Tb (signed, not run) splits Muon's s = 1 decrease by group at the same pair and states. D1's block μ reads the operator's fraction, not the decrease split. Different quantities; both may share states.
  - R9: not needed now (trigger per its answer). R11: covered in part by Tb; rest not needed now.
  - D3 is the SOAP twin. C6 and C8–C11 are untouched.

## Method (one step at saved states; no training run)
- **States:**
  - CE, MF3 pair lr_M 0.04, aux 0.16, seed 5. lr_M 0.04 is barely resolved against 0.02 (MF3 L210: +0.0029, se 0.0024).
  - Files: `$SCRATCH/hn_logs/bso_P6_muon/lrgrid_ce/states/ce_s5_l0.04/lr0.04_aux0.16/state_00{100,150,300,500,540,580}.pt` (f6ff4d45…, 4e756b89…, d96052fb…, ee55b7be…, 8347bc1c…, 45cbe4f5…).
  - One step k → k+1 by `bso.muon_build`/`muon_set_lr` (L482, L492), as `bench/muon_replay.py` (26b90140…).
  - Reproduction: replay 150 → 160 equals state_00160 (3f59d1ef…).
- **SOAP side:** F20's θ_150/θ_500 (D3 rev 3 L24; d_soap 6c6fbf1a…/76869d38…), with m and g_D from `bso_A1s3_r1/s{150,500}/tensors/`. Block μ is the same parameter set; the same CG procedure is used for both optimizers.
- **Sets and flags:** D (1024 sequences, seed 31001), A (1024, seed 31021), F (2048, seed 31002); TF32 off, flag logged (KG2).
- **Cap:** ρ̂₃₂ by batch k32 (F21/P1's choice). It is a labelled estimate, not checked along Muon's direction; never "inside R" (CHARTER L390, L401). r_lin is reported, never used as a cap.
- **New code:** `bench/d1_scale.py`, reusing `a1s3_split.py` (dd0ce4ed…) G-products, `stepgap.cg` and Tb's group mask (`bench/tb_split.py` 196477a5…).

## Predictions
- **Proposer (facts-based):**
  - η*_B 0.5–2 at k ≤ 300 and 1–4 late (55%); ≥ 2 late states resolvable (60%).
  - Rule (1): (u) 35%, (a) 25%, (b-mem) 15%, (b-op) 5%, (c) 20%.
  - c²_op(Mu) 0.1–0.5, c²_op(SOAP) 0.2–0.6 (45%).
  - Rule (2): (u2) 35%, (same) 45%, (op-Mu) 10%, (op-SOAP) 10%.
- **Theory admin tm4 (D1_theory.md L30–31, on rev 1.1; fact-based):**
  - Rule (1): η*_D between 0.5 and 3 late; (u) 35%, (c) 30%, (a) 20%, (b-mem) 10%, (b-op) 5%. Non-finite losses 0.
  - For the ĉ²_op variant: c²_op(SOAP) 0.2–0.6, c²_op(Muon) 0.1–0.5 ("polar flattens the spectrum G weights"); Q_op in (0.5, 2) 55%.
  - Rev 2's readout is that variant, restricted to block μ. This should not change tm4's numbers beyond the block restriction, but tm4 states the final values in its note.

## Cost (1 F = 1.51e8 flops [FL1]; Muon 3.44 F/step [FL1])
- **(1):** ≈ 9e3 F (s_A grids, ρ̂₃₂ 6 × 106 F, products on D, scores on F), 6 × 10 × 3.44 F of reproduction steps and ≈ 1.5e3 F of range-rule scores (2 arms × 6 states × 2 × 64 F) → ≈ 1.6e12 flops.
- **(2):** 12 CG solves at 1000 iterations: per optimizer and k, d_m^X on block μ, d_m^{full} and d_ref. At ≈ 95 F per G product on 1024 sequences (estimate, km2 W1 from FL1's convention), that is 12 × 9.5e4 F ≈ 1.1e6 F ≈ 1.7e14 flops.
- **Total ≈ 1.7e14 flops.** At ≈ 5.6e-12 s/flop (an estimate from Tb's cost line, not a fact) ≈ 16 min compute, ≈ 35 min wall.
- Runs in the login-GPU lane (CHARTER "Login-GPU runs as a class"), scheduled by the coordinator.

## RUN PLAN (RUN lines come from the code note; order fixed in code)
- **Order:**
  1. `d1_smoke_cpu`: login CPU, `env CUDA_VISIBLE_DEVICES= YDEV=cpu`, θ_150; pass `D1 SMOKE OK`.
  2. `d1_repro`: lane check_repro `REPRO OK`, and replay 150 → 160 to 1e-6 rel; pass `D1 REPRO OK`.
  3. `d1_scale`: pass `D1 SCALE OK`, with table (1) and the branch.
  4. `d1_ehat`: pass `D1 EHAT OK`, with table (2), the record columns, Φ₁ per iteration count, f̂, and the branch.
- **Stop markers:**
  - A non-finite loss at a scored step → "left R or unclassified" (E10 item 5). If that step's η or s_A ≤ ρ̂₃₂/2, also `INVESTIGATE` (CHARTER L390).
  - A non-finite diagnostic → `INVESTIGATE`.
  - A replay mismatch → `REPLAY DOES NOT REPRODUCE`, halt.
- OUT: `$SCRATCH/hn_logs/bso_D1/<label>/`.

## Code-audit items (R-H1, R-H1b)
- m^Mu is read after applying g_{k+1}, as named; m^SOAP comes from `m.pt`; u comes from the published step.
- The η*s are checked against O4 with H_ℓ; (H3) is printed.
- c²_op is checked against E11 item 2 on G_μ with the projected P_μm^X. Block μ's mask must equal Muon's parameter group; Tb's mask precondition applies.
- Residuals are printed at 64, 250 and 1000 iterations, with Φ₁ and f̂.
- Both rules' precedence is applied in code. Z_i are paired per sequence on F; mean(Z), SE(Z), r_η, t₁, t₂ and the range flag are printed per arm and state; R and SE_R are a labelled readout; SE_Q is printed; the gate solves are marked.
- Provenance: md5s, commit, clean tree, `PROVENANCE UNCHANGED`.

## Lookups
- **Theory:** DESIGN O4 (L102), O5, L78; ESTIMATORS E2, E9, E10, E11 (L122–143); BEST_STEP L9, L19, §8 L191. New mathematics: none (E11 applied with ḡ := P_μm^X on G_μ; the delta-method SE is standard).
- **Facts:** MF3, MF2 (preliminary), F3, F16, F17, F20, F21, FL1, KG1, KG2; P7 item 2 (RUNS L447).
- **Tried before:** Tb, D3, R9 and R11 answers, A5, P6, P7 item 2.
- **Labels:** 1 seed, CE, single-problem, preliminary. Seeds 6–7 only if (a) or (op-Mu) is reached.
- **Movement:** new item. Stuck loop: no.

## CHANGES (rev 2)
1. STRUCTURAL (tm4 S1, cm S1): readout (2) is now Q_op on block μ, each optimizer's operator against −G_μ⁺P_μm^X from its own memory. This separates operator from information, and the aux-Adam share from the polar group. The D2 trigger is keyed on Q_op. Composite and d_ref readings are kept as a record only. Cost restated (≈ 1.7e14 flops, ≈ 35 min wall).
2. WORDING (tm4 W1): one unit, u = d_k, s = 1 = Muon's step. (tm4 W2): Φ₁ printed per iteration count; multiplicative bias ĉ² = c²·D/(D − δ₀); f̂ band; SE as sd/√4.
3. WORDING (km2 W1–W3): cost sources labelled (FL1; per-product and s/flop as estimates); Muon 3.44 F; MF3's lr_M margin carried.
4. WORDING (cm 1–4): (c) is "1 seed, not a closure"; R11 is "covered in part by Tb"; P7 item 2 (RUNS L447) cited; lr_M 0.04 labelled barely resolved.
5. WORDING (am3 W1–W4): per-state difference with SE for the "≥ 5 of 6" count; (b-op) route stated; F17 condition carried into (a); muon.py L35–36.
6. WORDING: tm4's prediction inserted; the proposer's rule-(2) prediction is restated for Q_op.

## CHANGES (rev 2.1)
1. STRUCTURAL (coordinator from D3 history; tm4 D3 S1/C1): rule (1) counts the side of 0.5 by the paired Z_i = N_i − 0.5·Dn_i (mean ± 2 SE(Z)). R and the delta-method SE_R are a labelled readout. The SE_η propagation is labelled first order, with the range rule (r_η > 0.3 or t₂ > t₁ → indeterminate), limits as D3 rev 3.2 (disclosed, not yet signed there). Per-arm cap-set exclusion. Cost +≈1.5e3 F.
2. STRUCTURAL (tm4 rev 2 note): the readout-(2) gate keys on the two memory-matched solves Q_op uses; d_ref and the composite solve are a record only.
3. WORDING (DERIV): per state and optimizer, c²_op on block μ with operator flop cost (FL1), labelled "different trajectories".
