# D1 (rev 2.5): along published Muon's own step, does O4's order-1 scale recover the line-optimum headroom, and does Muon's polar operator keep more of the order-1 decrease than SOAP's, on its own memory and the same parameter block? (child of DSCOUT rev 2, md5 03174fa2…; AUTHOR active_admin:am3-proposer (fork), 2026-11-30)
**Why question:** MF3: Muon − SOAP CE end/floor −0.1462 (se 0.0097, 3/3; per step, not equal-flop) motivates the question. D1 asks where Muon's one-step decrease differs:
- the **scale**: how far s = 1 sits from the line optimum, and whether O4's η* recovers it, as D3 asks for SOAP;
- the **operator**: how much of the order-1 decrease available from each optimizer's own memory its operator keeps, on the hidden 2-D matrices that Muon's polar step acts on.

No reading attributes the end-loss gap (L191; at most a facts-based account). **Single-problem** (synthetic teacher-sequence bench, CE). One step only (BEST_STEP §8 L191; F17). RULES_AT: 1708912 HEAD: eaeae91 FRAME_DIFF: read (one login node; login-GPU runs as a class; never drop for drafting; theory pre-check extract). Theory extract (rev 2.2 changes, for tm4): `active/inbox/2026-11-30_1805_active-admin_D1-rev2.5-theory-extract.md`.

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
  - **Memory-matched references (CG, `stepgap.cg` bench/stepgap.py L94; right-hand side projected onto range(G_μ) = the complement of null(G_D) ∩ span(μ), E9 restricted to the block; E9's scale direction θ_S is not in span(μ) and is omitted, and the fraction of |P_μm^X|² the projector removes is printed) [truncation: steps restricted to block μ; cross-block G terms and the aux group dropped]:**
    - d_m^X = −G_μ⁺P_μ m^X, for X = Mu, SOAP;
    - for the record, also the composite d_m^{Mu,full} = −G_D⁺m^Mu and d_ref = −G_D⁺g_D.
  - **Operator readout:** c²_op(X) = cos²_{G_μ}(P_μu_X, d_m^X), with u_SOAP = F20's d_soap. Each optimizer's operator on its own memory, same block, own states (E11 item 2 with ḡ := P_μm^X: the fraction of the order-1 decrease available from that memory that the direction keeps).
  - **Record only, no branch keyed:** composite cos²_{G_D}(u, d_m^{Mu,full}) (operator plus aux share) and cos²_{G_D}(u, d_ref) (information plus operator).
  - **Exactness of the CG references:** each c² is computed against an inexact solve, ĉ² = c²·D/(D − δ₀) (E11.4), so it overstates. f̂ = [Φ₁(d_250) − Φ₁(d_1000)]/(−Φ₁(d_1000)) is printed with Φ₁ at 64, 250 and 1000 iterations. It is a spread, not a bound, on f = δ₀/D.
- **Readout (1), labelled, not used for the count:** R(η) = N/Dn, N = ΔL_F(η) − ΔL_F(1), Dn = ΔL_F(s_A) − ΔL_F(1), on the same F. SE_R by the paired delta method "[truncation: first order in SE_Dn/Dn]" is printed only.
- **Side of 0.5 (the count; exact paired statistic, no ratio; as D3 rev 3.3 L8):**
  - Per arm η and state, Z_i = N_i − 0.5·Dn_i over F's 2048 paired per-sequence terms; SE_paired(Z) is the paired sample SE over F.
  - A state is resolvable if Dn ≥ 2 SE_Dn and Dn ≥ 1e-4 nats (KG1); resolvability is checked first. For a resolvable state (Dn > 0), R > 0.5 ⟺ mean(Z) > 0.
  - η*_B (the design's own value, no sampling SE) counts above 0.5 if mean(Z) ≥ 2 SE_paired(Z), below if ≤ −2 SE_paired(Z), else indeterminate.
- **Scale uncertainty, three-point rule** (arms η*_m, η*_D; as D3 rev 3.3 L9, signed by tm4):
  - Score ΔL_F on F at η̂ − 2SE_η and η̂ + 2SE_η, clipped to [0, ρ̂₃₂] and flagged when clipped.
  - An arm-state counts above 0.5 only if mean(Z) ≥ 2 SE_paired(Z) at all three points η̂, η̂ ± 2SE_η; below only by the **five-point rule**: with a, b, c = η̂ − 2SE_η, η̂, η̂ + 2SE_η, all five paired per-sequence quantities Z(a), Z(b), Z(c), 2Z(b) − Z(a), 2Z(b) − Z(c) have mean ≤ −2 SE_paired. When a band point is clipped, use clipped-spacing weights h₁ = b − a, h₂ = c − b: Z(b) + (Z(b) − Z(c))·h₁/h₂ and Z(b) + (Z(b) − Z(a))·h₂/h₁. Otherwise it is indeterminate. s_A is not used for counting. (Rev 2.3's Z(s_A) clause was vacuous: Z(s_A) = ΔL_F(s_A) − ΔL_F(1) − 0.5·Dn = 0.5·Dn > 0 at a resolvable state, so it could never clear −2 SE.) This evaluates N directly: no derivative, and no law of δ beyond the 2-SE band convention.
  - Under "ΔL_F concave or monotone on the band": the three points bound the band's minimum ("above"). For "below", the chords through (b, c) and (a, b) bound a concave function's maximum, max ≤ max(Z(b), 2Z(b) − Z(c), 2Z(b) − Z(a)) [exact under concavity], and a monotone function's maximum is an endpoint, hence all five. These are exact paired SEs of linear combinations on F, with no propagation. The rule is exact for linear ΔL_F and loose by up to the band's curvature step, so conservative. tm4's toy (`$SCRATCH/hn_logs/held/masters/theory4/D3_r34_check/tent.py`, md5 b5e6e706…) gives 0 violations in 200,000 concave cases; in a convex monotone case the tent alone fails and the endpoints cover it. Free check, printed: from the s_A grid on A, whether s_A lies inside [η̂ − 2SE_η, η̂ + 2SE_η], and the grid's ΔL_A shape over the band.
  - Also indeterminate where r_η = SE_η/|η| > 0.3: the validity limit of the ratio estimator's own SE_η, at first order, from the ±10% η precision (r² ≤ 0.1 → r ≤ 0.32). It is not the propagation's range, which fails at SE_η ≈ 2|N'/N''|.
  - Printed readouts per arm and state: the three-point means and SE_paired(Z), r_η, t₁ = |∂ΔL_F/∂η|·SE_η, t₂ = ½|ΔL_F(η+SE_η) + ΔL_F(η−SE_η) − 2ΔL_F(η)| with SE(t₂), clip flags, and the indeterminate reason. When a band point is clipped, t₂ prints "n/a (clipped)". The upper clip is the capped step. The lower clip (r_η ≥ 0.5) cannot bind on a counting arm-state, since r_η > 0.3 is already indeterminate.
  - Statistics are per state, 2 SE; no family-wise error claim.
- **Cap-set, per arm:** an arm's R at a state is cap-set when that arm's η and s_A are both cap-set (R = 1 by construction). It counts for (a), labelled "cap-set (at ρ̂₃₂)" (CHARTER L395). (b-mem), (b-op) and (c) count a state only if no R in their condition is cap-set. Printed: each branch's cap-set count.
- **Citation to come:** the count rule (rule (1)) will cite theory/ESTIMATORS.md E12 by section once MEASERR merges; equivalence is judged by the theory master.
- **Rule (1), in this order** (late k ∈ {500, 540, 580}; "≥ 2" counts resolvable late states that count on the stated side by the Z rule):
  1. (u) undecided if fewer than 2 late states are resolvable.
  2. (a) training-stage contract if R(η*_B) counts above 0.5 at ≥ 2, and ΔL_F(η*_B) ≥ ΔL_F(1) at ≥ 5 of all 6 states. All states count, resolvable or not, deliberately; the sign is read without 2 SE, with N and SE_N printed per state. That contract states how it avoids F17's result (one-step optimum, higher end loss).
  3. (b-mem) route to memory (D4, D6) if, at ≥ 2 states where both hold (three-point rule applied), R(η*_D) counts above 0.5 and R(η*_m) counts below 0.5.
  4. (b-op) route to an operator item (the G_B share: G_B against G_D in the scale) if, at ≥ 2 states where both hold (three-point rule for η*_m), R(η*_m) counts above 0.5 and R(η*_B) counts below 0.5.
  5. (c) keep Muon's scale if R(η*_D) counts below 0.5 at ≥ 2 (three-point rule). 1 seed, preliminary; not a closure of the O4-scale line.
  6. Otherwise (u). The code prints which (u): step 1, or step 6 (no rule met, indeterminate states included).
- **Readout (2):** Q_op,k = c²_op(Mu at θ^Mu_k)/c²_op(SOAP at θ^SOAP_k), k ∈ {150, 500}. Same step index on **different trajectories** (not shared states), labelled so. Q_op is the operator's kept fraction at full information for its own memory, not a per-flop value under noise; it and its delta-method SE_Q are a **labelled readout only**. Per quarter and the paired statistics:
  - D is split into 4 disjoint 256-sequence quarters q. **Per quarter**, G_μ,q is formed and the CG solve d_m,q^X = −G_μ,q⁺P_μm^X is run (projected onto range(G_μ,q), 1000 iterations), giving c²_op,q(X).
  - The point estimate of c²_op(X) is the quarter mean.
  - The rule reads the exact linear statistics **paired per quarter**: V₂,q = c²_Mu,q − 2c²_SOAP,q and V_½,q = 2c²_Mu,q − c²_SOAP,q. Each V is the quarter mean with SE = sd_q/√4 (3 dof; 2 SE is a convention, t₃ ≈ 86% two-sided).
  - Both c² are sampled over the same quarters of D, so their covariance has unknown sign; pairing by quarter carries it exactly, with no propagation.
  - c²_SOAP's resolvability uses the same quarter SE.
  - For c²_SOAP resolved (mean ≥ 2 SE), Q ≥ 2 ⟺ V₂ ≥ 0 and Q ≤ 0.5 ⟺ V_½ ≤ 0.
  - A k counts only if, for **every per-quarter memory-matched solve Q_op uses** (d_m,q^Mu and d_m,q^SOAP on block μ, 8 per k), the CG relative residual is ≤ 0.1 at 1000 iterations and f̂ ≤ 0.1. The record-only solves (d_ref, d_m^{Mu,full}) print their residual, Φ₁ per iteration count and f̂, and gate nothing.
  - CG-inexactness band for V (additive): V̂₂ − V₂ = c²_Mu·f_Mu/(1 − f_Mu) − 2c²_SOAP·f_SOAP/(1 − f_SOAP), of either sign, with |V̂₂ − V₂| ≤ (f/(1 − f))(c²_Mu + 2c²_SOAP). Likewise |V̂_½ − V_½| ≤ (f/(1 − f))(2c²_Mu + c²_SOAP), for f ≤ f̂ (≤ 0.111× at f̂ = 0.1). The band is printed per k. It is spread-based, not an error bound. For Q the corresponding bias (1 − f_SOAP)/(1 − f_Mu) lies in [0.9, 1/0.9] (readout only).
- **Rule (2), in this order:**
  1. (u2) undecided if either k does not count, or c²_SOAP < 2 SE at either k (unresolved).
  2. (op-Mu) V₂ ≥ 2 SE(V₂) at both k: Muon's polar operator keeps ≥ 2× SOAP's operator's fraction of its own memory's order-1 decrease on block μ. D2's statement is drafted next (theory/inbox).
  3. (op-SOAP) V_½ ≤ −2 SE(V_½) at both k: D2 is not drafted for operator reasons.
  4. (same) V₂ ≤ −2 SE(V₂) and V_½ ≥ 2 SE(V_½) at both k: the operators do not separate at factor 2 on block μ. The operator part of R9 is not located there, at the step level only.
  5. Otherwise (u2).
- **Printed per state and optimizer (WORDING, DERIV):** c²_op on block μ with its operator flop cost per step by FL1's method (Muon's Newton–Schulz products; SOAP's preconditioner rotations and refresh amortised), labelled "different trajectories".
- **Precision:** factor 2 in R (via Z) and Q_op, read only outside 2 SE; η to ±10%. **Effort: small.** **Stop:** both tables, the record columns and both branches, printed by code.

## Needed? (R-H0)
- **R-H0a: PARTLY_ANSWERED.**
  - Given: O4's η* exactly for Φ₁; E11's ê = 1 − cos²_G for any (ḡ, G) with (H1)–(H3), and the inexact-reference bias; E9; the cap is the edge of R (E10; BEST_STEP L9, L19); the end loss is not theory (§8 L191).
  - (H1) holds exactly for g_D on CE (the per-point g sums to 0 over classes, so it lies in range(H_ℓ)). For m^X the block projection makes (H1) hold for the projected memory, and the projected norm is printed. (H2) and (H3) are printed for the η*s on G_D and for the block readout per optimizer and k.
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
- **Theory admin tm4 (D1_theory.md, rev 2.1 and 2.2 rounds; fact-based, 1 seed):**
  - [exact] η*_B/η*_m = uᵀG_D u / uᵀG_B u; η*_m/η*_D = m^Mu·u / g_D·u; ĉ²_op = c²_op·D/(D − δ₀).
  - Rule (1) with the S3 fix (rev 2.2 round): (u) 35%, (c) 30%, (a) 20%, (b-mem) 10%, (b-op) 5%. As written in rev 2.2, s_A in a counting "below" band at ≥ 1 late state 20%. r_η > 0.3 for η*_D at ≥ 1 resolvable late state 35%.
  - Rule (2) with the S4 fix: (same) 35%, (u2) 40%, (op-SOAP) 15%, (op-Mu) 10% (more (u2) from c²_SOAP unresolved at 3 dof). Non-finite losses 0. No end-loss prediction (L191).

## Cost (1 F = 1.51e8 flops [FL1]; Muon 3.44 F/step [FL1])
- **(1):** ≈ 9e3 F (s_A grids, ρ̂₃₂ 6 × 106 F, products on D, scores on F), 6 × 10 × 3.44 F of reproduction steps and ≈ 1.5e3 F of range-rule scores (2 arms × 6 states × 2 × 64 F) → ≈ 1.6e12 flops.
- **(2):** per optimizer and k:
  - gate solves: 4 per-quarter block solves d_m,q^X at 1000 iterations on 256 sequences (≈ 24 F per G product), 4 × 2.4e4 F = 9.5e4 F, the same as one full-D solve;
  - record solves: d_m^{full} and d_ref on full D, 2 × 9.5e4 F.
  At ≈ 95 F per G product on 1024 sequences (estimate, km2 W1 from FL1's convention): 2 optimizers × 2 k × 3 × 9.5e4 F ≈ 1.1e6 F ≈ 1.7e14 flops (unchanged).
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
- c²_op is checked against E11 item 2 on G_μ with P_μm^X projected onto range(G_μ), θ_S omitted, the removed fraction printed. Block μ's mask must equal Muon's parameter group; Tb's mask precondition applies.
- Residuals are printed at 64, 250 and 1000 iterations, with Φ₁ and f̂.
- Both rules' precedence is applied in code. Z_i are paired per sequence on F; resolvability is checked before the side; the three-point rule is applied at η̂, η̂ ± 2SE_η, with clipping and flags, plus the five-point "below" test (tent combinations with clipped weights) and its indeterminate reason; V₂, V_½ per quarter (paired) with sd_q/√4 and the additive CG band are computed and read by rule (2); Q_op and SE_Q are only printed; r_η > 0.3 → indeterminate; mean(Z), SE_paired(Z), r_η, t₁, t₂ ("n/a (clipped)"), SE(t₂), the s_A-in-band check and the indeterminate reason are printed per arm and state; R and SE_R are a labelled readout; SE_Q is printed; the gate solves are marked.
- Provenance: md5s, commit, clean tree, `PROVENANCE UNCHANGED`.

## Lookups
- **Theory:** DESIGN O4 (L102), O5, L78; ESTIMATORS E2, E9, E10, E11 (L122–143); BEST_STEP L9, L19, §8 L191. New mathematics: none (E11 applied with ḡ := P_μm^X on G_μ; the delta-method SE is standard).
- **Facts:** MF3, MF2 (preliminary), F3, F16, F17, F20, F21, FL1, KG1, KG2; P7 item 2 (RUNS L447).
- **Tried before:** Tb, D3, R9 and R11 answers, A5, P6, P7 item 2.
- **Labels:** 1 seed, CE, single-problem, preliminary; per state, 2 SE, no family-wise error claim. Seeds 6–7 only if (a) or (op-Mu) is reached.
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

## CHANGES (rev 2.2)
1. STRUCTURAL (tm4 S2, rev 2.1; R-H2a): "t₂ > t₁ → indeterminate" and the first-order SE_η term in SE(Z) are replaced by D3 rev 3.3's three-point rule (η̂, η̂ ± 2SE_η, mean(Z) beyond ±2 SE_paired at all three). Applies to (b-mem), (b-op), (c). The Z count with resolvability first and the gate on the two memory-matched solves are kept. Cost unchanged (the two extra scores move to ±2SE_η).
2. WORDING (tm4 W8): 0.3 relabelled as SE_η's own first-order validity limit from the ±10% η precision (r ≤ 0.32).
3. WORDING (tm4 W10): the three points bound the band only without an interior extremum; free check from the s_A grid on A, printed.
4. WORDING (tm4 W11): t₂ prints "n/a (clipped)"; upper clip = the capped step; lower clip cannot bind on a counting arm-state.
5. WORDING (rev 2 tm4 W3, W4, W5; rev 2.1 W7, W9): block restriction labelled a truncation; block projection onto range(G_μ) without θ_S, removed fraction printed (code-audit item); (H2), (H3) printed for the block readout; "per state, 2 SE; no family-wise error claim"; SE(t₂) printed.
6. WORDING: tm4's rev 2.1 prediction inserted (rule (1) back to rev 2's split with the fix; rule (2) unchanged).

## CHANGES (rev 2.3)
1. STRUCTURAL (tm4 S3, rev 2.2; R-H2a): "below 0.5" counts only if, in addition, s_A ∉ [η̂ ± 2SE_η] or Z(s_A) (clipped into the band) is also ≤ −2 SE_paired; else indeterminate. "Above" unchanged. L34 restated (min bounded for "above"; max for "below" only with the s_A point). Affects (b-mem), (c). Cost unchanged.
2. STRUCTURAL (tm4 S4, rev 2.2; R-H2a): rule (2) reads V₂ = c²_Mu − 2c²_SOAP and V_½ = 2c²_Mu − c²_SOAP against ±2 SE after c²_SOAP is resolved; Q_op and SE_Q are a labelled readout only.
3. WORDING (tm4 W17): Q_op labelled "the operator's kept fraction at full information for its own memory, not a per-flop value under noise".
4. WORDING (tm4 W18): quarter SEs have 3 dof; 2 SE is a convention (t₃ ≈ 86% two-sided).
5. WORDING: tm4's rev 2.2 prediction inserted.

## CHANGES (rev 2.4)
1. STRUCTURAL (tm4, D3_theory.md L348–387: the s_A clause is not a bound on the band maximum; same flaw in D1 rev 2.3): the "below 0.5" count uses the five-point rule, Z(a), Z(b), Z(c), 2Z(b) − Z(a), 2Z(b) − Z(c) all ≤ −2 SE_paired, with clipped-spacing weights. s_A is not used for counting. "Above" unchanged; hypothesis "concave or monotone on the band" stated for both sides; tm4's toy cited (tent.py b5e6e706, 0 violations in 200,000). Affects (b-mem), (c). Cost unchanged (no extra F-score). Rule (2)'s V-contrasts (rev 2.3 S4) unchanged.

## CHANGES (rev 2.5)
1. STRUCTURAL (tm4 S6, rev 2.3 round; R-H2a): V₂ and V_½ are formed per quarter of D (paired) with SE = sd_q/√4 (3 dof), carrying the unknown-sign covariance of the two c² exactly. c²_SOAP's resolvability uses the same quarter SE. (tm4 S5 is rev 2.4's five-point rule, already in.)
2. WORDING (tm4 W19): the old Z(s_A) clause was vacuous (Z(s_A) = 0.5·Dn > 0).
3. WORDING (tm4 W20): point estimate = quarter mean; CG gate solves run per quarter (8 per k); cost restated, unchanged (≈ 1.7e14 flops).
4. WORDING (tm4 W21): the CG-inexactness band restated additively for V₂, V_½.
5. WORDING: rule (1) will cite theory/ESTIMATORS.md E12 by section once MEASERR merges; equivalence judged by the theory master.
