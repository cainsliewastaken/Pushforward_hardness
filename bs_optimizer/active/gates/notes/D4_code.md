# D4 code audit (code auditor, fork of the calibrated code master; signer code_auditor:cam), 2026-11-30

RULES_AT: 1919c28 HEAD: b77330c FRAME_DIFF: read
Frame diff 1919c28..HEAD read (CHARTER appendix L402–L424 incl. "Where code runs", "Mechanical lines by script", "Structural changes after a pass"; SWARM_SETUP §0c). None changes this audit's rules.

Task D4 rev 2, contract `bs_optimizer/active/inbox/2026-11-30_1639_active-admin_D4-5W-gain-on-SOAP-rev2.md`, md5 0057e81cf2247db5c0a9e52ea8215b8a (verified; CONSOLIDATED ALL_FOUR_PASS on it, D4_active.md L54–55).
DECISION: whether D4 stage 2 is opened (a predictable estimator of

**Scope.** Staged at `$SCRATCH/hn_logs/held/D4/code/`: `bs_optimizer/bench/d4_onestep.py` f48984b08f39d2f6cbcd8ab76518de41 (new, 644), `bs_optimizer/bench/run_d4.sh` 981c246641c7dfbd6ad975613dcccf62 (new, 755); TRACE.md b5d7b86c, RUN_NOTE.md 40698d1f; MD5SUMS verified (all OK). CPU smoke `held/D4/smoke_cpu/run_20261130_172238_1757621`: SMOKE OK (tiny model; checks code paths, not values). Installed bench tree a8d7697095071958036aa54d894c582c66a1a51c; neither file installed. No commit, no install, no GPU by this audit.

## (a) A3's form — flagged for the theory admin, not decided here
- Contract L2 writes one scalar target g\*_{G̃,c} = tr(ΠG̃⁺P)/(c·tr(G̃⁺GG̃⁺S)); L11 marks it "[truncation: … scalar per tensor]". The code offers three forms via `YD4A3` (d4_onestep.py ~L143–146; refused otherwise):
  - `coupled` (default): per-tensor gain vector solving c·M g = n, M_ij = tr(G̃⁺_i G_ij G̃⁺_j Ŝ_ji) with cross-tensor blocks KEPT (full: L709; per batch with the LOO M_b: L805–807, `solve_gain` L560–568).
  - `decoupled`: n_i/(c·M_ii) [cross-tensor blocks dropped] (L710, L808–809).
  - `oneblock`: Σn/(c·ΣM), contract L2 literally (L711, L810–811).
- Each switch computes exactly what it claims; the smoke's dense check agrees with the closed-form Grams to 1e-15, and the exact Φ₁ check (A3 ≤ A2 at c\*) is enforced for `coupled` only (L851–852, stop L886).
- Which form the contract's "scalar per tensor" means is the theory admin's R-H1b call. The RUN line writes `YD4A3=coupled`, so the sign binds the choice. Smoke note (TRACE choice 1): coupled per-tensor gains were negative on several tensors (P̂ rank one); the contract predicts the ratio in [0.5, 1.5].

## (b) Cost — verified from the code; not a hard cap
- Per state, from the code's own counters: G-products 3·(1024/32)·(250+250+4) ≈ 48.4k F (two MINRES solves); forward-mode (20 + 66·20)·32 ≈ 42.9k F (`per_tensor_grams` L517–557); Gram contractions ≈ 8.8k; scoring 4 arms × 64 × 32 ≈ 8.2k; series (ρ̂₃₂ on 256 rows, r_lin per scored step) ≈ 1.6k; gradients 384. Total ≈ 1.10e5 F per state; 4 states + replay 2.3e3 → **≈ 4.44e5 F ≈ 6.7e13 flops, 2.8× the contract's 1.6e5 F ≈ 2.4e13**.
- The contract's Cost section is an estimate with an effort class ("small"), not a cap. So this is not a code FAIL; the restatement goes to the active admin (am3) for R-H8/R-H10.
- Memory: J and HJ per chunk ≈ 66·20·8·32·256·8 B ≈ 0.69 GB each at YD4ROWS=8, plus vmap intermediates. RUN_NOTE's "≈ 3 GB" is an estimate, not measured on a GPU. The coordinator checks free memory on the shared login GPU (vLLM holds ≈ 36.5 GB on login05).

## (c) Leave-one-out Σ̂ — correct, in every arm
- tr Σ̂_{−b} = (Σ_{j≠b}|r_j|² − 63·|r̄_{−b}|²)/62, with r̄_{−b} = (64·r̄ − r_b)/63 (L686–690). The Gram analogue is Q_Σ,−b = (ΣC − C_b − 63·Gram(J̄_{−b}))/62, Gram(J̄_{−b}) = (64²·C̄ − 64·(X_b + X_bᵀ) + C_b)/63² (L699–705; smoke dense check, LOO b = 0, to 1e-15).
- Batch b's own reading never enters its gain: A1 and A2 use g\*_I,LOO[b], A3 uses M_b = Q_P + Q_Σ,−b (L800–807), and c\*'s direction u uses g\*_I,LOO[b] per batch (L728).
- The predicted Φ₁ excesses use the full Σ̂, as stated in the docstring and RUN_NOTE; they are predictions only.
- g\*_I = tr P̂/(tr P̂ + tr Σ̂) matches Theorem 5 with S = P + Σ (ESTIMATORS E4's energy-weighted form).
- R-H1: Σ̂ is a labelled stand-in on CE (contract L20). Its sampling error is not printed. It enters A2 and A3 alike in the paired rule, so it is not a FAIL. **Should:** print the range or SD of g\*_I,LOO across b per tensor (the values are already saved).

## (d) c\* cap at 0.999·ρ̂₃₂ — labels right; one hole (fix 2)
- The 0.999 guard is applied only to c\* (GUARD L101; L733–737). c\* is labelled "[oracle; truncation: first order, §10.3(c); R dropped]". Steps are counted "inside the r_lin estimate", never "inside R". No result is read from the 0.999 factor itself.
- Hole: a NaN ρ̂₃₂ makes `top = 0.999·NaN`, so `capset` is False and Python's `min(eta, nan)` returns η\*: **c\* goes uncapped with no flag and no stop** (checked: `min(0.5, nan) == 0.5`). A ρ̂₃₂ of 0 gives c\* = 0 and zero A2/A3 steps, with no stop either.
- `rho32_on` (L498–507, a copy of a1late_state.py `rho32` L67–74) squares the per-order output norms in float64. That is the same mechanism as the rho_of bug (RHOFIX_code.md): overflow → NaN once ρ(u) ≲ 1.6e-5. At D4's unit-scale u = −mean G̃⁺m_b (|u| ≈ |d_SOAP|/c, expected O(10–100)), overflow is unlikely, but the NaN path must not pass silently.
- Cap-set label: the owner's ruling lets a decrease at a capped step be read only labelled "cap-set (at 0.999·ρ̂₃₂)". Only the c\* log line says "CAP-SET" (L739–744). The arm summary lines, the paired effects and the RULE rows and lines (L1019–1039) carry no label (fix 3).
- **rho_fix dependency:** none. D4 imports none of the RHOFIX files (a1s1b_red, a1late, a1s3_split, a1s2_ladder, tb_split); it has its own root test. Note for the coordinator: `a1late_state.py` rho32, which D4 copies, has the same squaring and is not in RHOFIX's file set. a1late_state.py is used by run_a1late.sh and run_a1s3.sh.

## Rest of R-H1 (estimators against contract and theory)
- c = lr·√(1 − 0.95^t)/(1 − 0.9^t) (L613; soap.py L178–182), printed beside the contract's values.
- G̃⁺ is predictable (v̂ saved before call k+1's reading; L615–617). Its difference from SOAP's own call is printed (L624–625).
- m⁻ is mapped back, with transport dropped as labelled.
- x is taken on D with a half-split error; G is the CE Gauss–Newton on D [truncation: loss to order 2].
- Πx̃ comes from MINRES least squares (ESTIMATORS E9, not plain CG; L428–473, L642–653), with range and normal-equation residuals and the contract's INVESTIGATE thresholds (L661–672).
- Φ₁ per step comes from the Grams (smoke: 6e-15 against a direct G-product).
- r_lin (F21) is a labelled estimate. A non-finite value stops the run with exit 3 and the E10.5 classification (L827–834).
- Gains are weight-basis per tensor, never called per-kernel-mode χ_k. The run is CE only and refuses MSE (L134–135).
- No Gaussian constant is used. The replay pins θ_150/θ_500, d_SOAP, held_500 and F1c's held-out at every k (L368–398); "D4 REPRO OK" prints only after every check holds and results.json is written (L413–424).

## Wrapper and provenance
- run_d4.sh has: required env; refusal of smoke-only variables; contract md5 = YCONMD5; YOUT under bso_D4; runq lock-owner check; clean scoped tree; repro_ok.sh; contract committed, unchanged and md5; pinned inputs by md5; YDEV=cuda (python exits on mismatch); timeout; import-subset check; START/END provenance with PROVENANCE UNCHANGED. No pkill; no background PIDs.
- **Hole (fix 1; my D3 finding again):** onestep's precondition (L88–90) accepts a replay whose log has `D4 REPRO OK` and whose provenance.txt has `PROVENANCE UNCHANGED`. But provcmp prints PROVENANCE UNCHANGED (L110) before the exit check (L111). A replay that printed D4 REPRO OK and then failed the import-subset check (RC3 = 4, exit 6) is therefore accepted. Python's own `repro_ok` flag (cmd_onestep L908–909) does not cover the wrapper's import check.

## Gate (installed v5.1) and USES
- Both proposed RUN commands pass gate_check.parse_cmd and cmd_shape (checked with the installed functions, the staged entry added to the bench file set). They set no forbidden variable and hold no `<…>` placeholder.
- v5.1 counts only column-0 `RUN:` lines. PLAN/PASSMARK/PLANLOG are ignored there, so queue d4_onestep_ce with `after=d4_repro_ce` until gate v6 is installed (v6 has not passed audit).
- Each RUN line has a fixed YOUT, so a rerun needs new labels and directories.
USES: run_d4.sh d4_onestep.py yardstick_seq.py series.py rootR.py stepgap.py bso.py diag.py repro_ok.sh check_repro.sh
(machinery runq.sh, gate_check.py also md5-logged by the wrapper; external pinned soap.py / soaph / muon via EXTERNAL.json)
Proposed RUN lines (RUN_NOTE.md; not written as column-0 RUN lines here because the code fails; to be repeated verbatim after fixes and install):
    RUN: d4_repro_ce | YD4STAGE=repro YOUT=$SCRATCH/hn_logs/bso_D4/repro YCONMD5=0057e81cf2247db5c0a9e52ea8215b8a ./run_d4.sh
    RUN: d4_onestep_ce | YD4STAGE=onestep YD4IN=$SCRATCH/hn_logs/bso_D4/repro YOUT=$SCRATCH/hn_logs/bso_D4/onestep YCONMD5=0057e81cf2247db5c0a9e52ea8215b8a YD4A3=coupled ./run_d4.sh

QUOTE: bs_optimizer/bench/rootR.py | env = torch.stack([nk[max(0, k - (WIN - 1)):k + 1].max() for k in range(K // 2, K)])

CODE: FAIL
Required fixes (minimal):
1. run_d4.sh L88–90: onestep must also require the replay's provenance.txt to hold `D4 repro wrapper complete`, which L112 prints only after RC = 0, the import check RC3 = 0 and PROVENANCE UNCHANGED (or check `d4_onestep.py repro exit 0` and `import subset check exit 0`).
2. d4_onestep.py L733–737: a NaN ρ̂₃₂, or one ≤ 0, must raise Stop(2, "INVESTIGATE: k=… ρ̂₃₂ = … (c\*'s cap undefined)"). ρ̂ = +inf stays a legitimate "no cap", labelled. Print |u| and the largest per-order norm beside ρ̂. Should: compute the per-order norms without squaring into overflow (scale by the max |z| first, as RHOFIX variant B).
3. Carry `cap_set` into each state's A2/A3 summary lines, the paired-effect lines and every RULE row and line, with the exact label "cap-set (at 0.999·ρ̂₃₂)" (owner ruling on the 0.999 guard).
Non-blocking: (a) the A3 form goes to the theory admin; (b) cost ×2.8 goes to am3 for R-H10, and peak GPU memory should be printed; (c) print the LOO spread of g\*_I.
SIGN after the fixes, the install and the theory admin's R-H1b trace (no SIGN or BENCH_TREE now).
