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
Sign after the fixes, the install and the theory admin's R-H1b trace (no SIGN or BENCH_TREE now).

## Code audit, rev 2.2 code (code_r22), code_auditor:cam fork, 2026-11-30
RULES_AT: 1919c28 HEAD: ac1b636 FRAME_DIFF: read
Frame diff read (CHARTER appendix and SWARM_SETUP §0a–§0c additions to ac1b636). Bearing on this audit: "R is not the focus" (a rough R estimate is enough), "Structural vs wording vs code" (code needs only the code auditor; R-H1 includes the trace), "Login-GPU runs as a class", "Mechanical lines by script". Nothing in the frame changes the rev-2 findings' basis.

Scope: contract bs_optimizer/active/inbox/2026-11-30_1810_active-admin_D4-5W-gain-on-SOAP-rev2.2.md, md5 2c432af8d49ce54734ca6cff09a93d19 (verified; equals the last CONTRACT line of D4_active.md; CARRIED line for closed, knowledge present). Staged $SCRATCH/hn_logs/held/D4/code_r22/: bs_optimizer/bench/d4_onestep.py adc9739330e37884f4444b333d5ef034, bs_optimizer/bench/run_d4.sh baabf9bb1a1f424b9e6173d2416ebc9f (mode 755), TRACE.md 01da45da416efefec1bf9c78348709ba, RUN.md 3b2ae74873fd0701acd6ccd306be2034 (all match MD5SUMS). Diffed against the rev-2 staged pair (held/D4/code/, f48984b0 / 981c2466). Installed bench tree a8d7697095071958036aa54d894c582c66a1a51c. CPU smoke held/D4/smoke_r22/run_20261130_175055_895440: SMOKE OK, 43 checks met.

### My three rev-2 fixes
1. **Failed replay accepted — FIXED.** run_d4.sh L92–94: onestep now requires, in the replay's provenance.txt, `D4 repro wrapper complete (<YD4IN>.log)` (printed at L117 only after L115 provcmp returned 0 and L116 RC = 0 and RC3 = 0), `d4_onestep.py repro exit 0` (L104) and `import subset check exit 0` (L112). Verified by reading the order of L104–L117; the CPU smoke cannot reach these lines (the fake-SCRATCH wrapper tests stop at the runq-owner check, L74, which comes first), so there is no negative test of this path; the logic is simple and the grep patterns match the printed lines exactly (-x / -xF).
2. **NaN or ≤ 0 ρ̂₃₂ — FIXED.** d4_onestep.py rho32_on now returns (ρ̂(u), |u|, largest per-order norm on the unit direction); one_state raises Stop(2, "INVESTIGATE: k=… rho^_32 = … (c*'s cap undefined); |u| …, largest per-order norm …") when ρ̂ is NaN or ≤ 0, and stores the values in partial results. Smoke (5b) forced NaN (YD4FORCENANRHO=1): exit 2, the INVESTIGATE line, no pass line, the gate v6 rev2 stop pattern finds it. ρ̂ = +inf gives cap = +inf, not cap-set, label "no cap (rho^ unbounded)", never "inside" (inside-ness is only r_lin's, "inside the r_lin estimate" / "left R or unclassified"). The wrapper refuses YD4FORCENANRHO in a gated run (L19).
3. **cap-set labels — FIXED.** CAPLAB = "cap-set (at 0.999·rho^_32)" on the c* line (cap_label), on the A2/A3 summary lines, on the A3−A2 and A2−A1 effect lines (cap_set_steps; A1−A0 is at c, correctly unlabelled), and on every RULE row (cap_set, cap_label) and RULE line.

### E12 tests (contract L7–L9) — PASS
- Per-unit contrasts on (batch b, sequence s) of A (E12 (a) 3): Dn = L0_s − loss_A2,bs; z′ = (loss_A2 − loss_A3) − 0.2(L0 − loss_A2), the contract's L7 contrast exactly; the reported effects A3−A2, A2−A1, A1−A0 per unit with the same SE (contract L8).
- `e12_crossed`: SE² = Var_b(batch means)/B + Var_s(sequence means)/F with divisors B−1, F−1; MS_e = Σres²/((B−1)(F−1)); corrected SE² − MS_e/(BF) printed (None if ≤ 0); the batch-only paired SE kept as a record. This is E12 (b) term for term (two-term form conservative by exactly σ_e²/(BF); MS_e-corrected unbiased). Same form as D6's crossed SE (Var_i/64 + Var_s/2048), so D4 and D6 compute the same object.
- "Within 2%" is a smoke observation, not a contract tolerance: the synthetic check compares the Monte-Carlo average of the estimator over 4000 draws (non-Gaussian components, B = 8, F = 32) with its known expectation (E[two-term SE²] 0.14333 vs Var(z̄) + σ_e²/(BF) 0.14531, 1.4%; E[corrected] 0.12774 vs 0.12969); the test's tolerance is 5% (8% for the empirical variance). An estimate against its expectation, so a few percent of Monte-Carlo error is expected; the per-table identity is exact algebra and is checked to 1e-10 (paired mean = per-unit mean, z′ recomputed from the saved table).
- `e12_resolve` (E12 (d)): resolved iff mean > 0, ≥ 2 SE, ≥ 1e-4 nat (KG1); a resolved negative is its own outcome and is not counted; `e12_side` (E12 (a) 1, (e)): ±2 SE, else indeterminate. The rule counts only k = 300, 500, 550: "open stage 2" iff ≥ 2 "5W ahead", "5W ≈ pooled…" iff ≥ 2 "not ahead", else "undecided" — the contract's L7 three outcomes exactly. E12 (c)'s band rule is stated as not applied (the question is at the realised c*; contract L8/RULE OUTCOME line); E12 (c) 4's cap kink is covered by the cap-set label.
- c* on set D (contract L8, L22, CHANGES 1c): uᵀG_D u and η* = −x·u/uᵀG_D u with x, G_D from D; ρ̂₃₂ and r_lin(c*u) on 256 rows of D; A only scores. The removed A-gradient lowers the cost by ≈ 96 F/state; the contract's restated cost (L30, ≈ 4.44e5 F ≈ 6.7e13 flops) stands.

### (i) E12 inline — ACCEPTED now
The inline functions (d4_onestep.py L618–650, marked E12-INLINE) equal E12 (a) 1, 3, (b), (d), (e) as merged (80d187e). No shared module exists yet: held/D3/ has code/ and code_r31/ only (no code_r33 or bench_measerr.py), so there is no D3 version to diverge from. The later swap to an import of the shared module (bench/measerr.py or bench_measerr.py) is a code change: it needs my delta audit (that the module computes the same objects, and that D4's results do not change beyond rounding) and a re-sign, and the module itself gets one audit for all its users.

### (ii) rho32_on's chunk combine — safe
Per chunk of 256 rows, installed rootR.norms (L15–17: `pow(2).sum(1).sqrt()`, squares the elements) gives per-order norms on the UNIT direction; chunks are combined by a max-scaled 2-norm (sc = per-order max over chunks, clamp 1e-300; nk = sc·√Σ(P/sc)²), which does not square unscaled norms; ρ̂(u) = rootR.radius_from_norms(nk)/|u| (BEST_STEP Thm 3.1). Float64 limits on the unit direction at order 32 (coefficient norm ~ C·ρ_unit^(−k), C of order 1–30): overflow of a squared element needs ρ_unit ≲ 1.5e-5; full underflow needs ρ_unit ≳ 7e4 (≈ 1e5 with subnormals). Overflow gives inf in that chunk's norm, then inf/inf = NaN in the combine, so ρ̂ = NaN → INVESTIGATE (fix 2): never silent. Full underflow at the high orders gives env < ENV_ZERO → ρ̂ = +inf → "no cap": correct in kind. The only silent case is partial underflow of the trailing orders, which can only overstate ρ̂ at ρ_unit ≳ 1e4–1e5, where a step of size c*·|u| ≈ η*·|u| cannot reach the cap. Smoke ρ_unit = ρ̂·|u| = 0.1131·15.99 ≈ 1.81 and 0.1390·8.731 ≈ 1.21, far inside; the real model's ρ̂·|u| is printed per state (c* line: ρ̂, |u|, largest per-order norm), so any approach to either end is visible. Should (S5): when RHOFIX-B2 is installed, take rootR's overflow-safe norms (ssq_safe) in place of rootR.norms here (one delta audit).

### Step chain, provenance, RUN lines, USES
- Wrapper: required env; refuses smoke-only variables incl. YD4FORCENANRHO (L19); YCONMD5 must equal the pinned contract md5 (L18); YOUT under bso_D4 and new; provenance START; runq owner check (lock owner's child pid = $$, L72–74); clean scoped tree (bench + pinned contract, L76); repro_ok.sh on REPRO_LOG (L77); contract committed, equal to HEAD and md5 (L79–81); pinned inputs by md5 (L82–85); for onestep the replay checks (L87–96); YDEV=cuda exported and checked in python (L88–89, L103–104); `timeout` with pipefail, RC from PIPESTATUS (L100–102); import subset check (L105–112); END, provcmp (exit 5 on change), exit 6 unless RC = RC3 = 0, then the wrapper-complete line. No pkill; nothing backgrounded. Same pattern as run_a1late.sh / run_d3.sh, which passed.
- RUN lines (RUN.md L7–L8) pass the installed gate's parse_cmd and cmd_shape (checked with gate_check's own functions, run_d4.sh added to the bench set; entry ./run_d4.sh); d4_onestep.py's sys.path lines resolve to `bench` (L87) and the EXTERNAL-pinned soap dir (L99). No placeholders. PLAN/PASSMARK/PLANLOG lines are ignored by the installed gate v5.1: queue d4_onestep_ce with after=d4_repro_ce until v6 is installed (the wrapper's L88–94 checks hold the dependency in code either way). With these two RUN lines only, runs_md5 = 83e747137ddf24886d4b3b0572d955b0 (computed with gate_check.runs_md5 over the normalised lines; it changes if the active note holds other RUN lines). RUN.md L15's "runs= is the md5 of the installed code" is wrong: runs= is the md5 of the sorted RUN lines (wording fix for the RUN note).
USES: run_d4.sh d4_onestep.py yardstick_seq.py series.py rootR.py stepgap.py bso.py diag.py repro_ok.sh check_repro.sh
(the wrapper also md5-logs gate_check.py and runq.sh as machinery; soap.py is EXTERNAL-pinned; a1late_state.py is no longer used.)
  QUOTE: bs_optimizer/bench/rootR.py | return c.reshape(c.shape[0], -1).to(F64).pow(2).sum(1).sqrt() (stale since a97b558: the quoted text was replaced; kept for history)
RUN lines for the active note (final values; written as text here until install, per RUN.md):
    d4_repro_ce | YD4STAGE=repro YOUT=$SCRATCH/hn_logs/bso_D4/repro_r22 YCONMD5=2c432af8d49ce54734ca6cff09a93d19 ./run_d4.sh
    d4_onestep_ce | YD4STAGE=onestep YD4IN=$SCRATCH/hn_logs/bso_D4/repro_r22 YOUT=$SCRATCH/hn_logs/bso_D4/onestep_r22 YCONMD5=2c432af8d49ce54734ca6cff09a93d19 YD4A3=coupled ./run_d4.sh

### Should-fixes (non-blocking)
- S1: tm5's W7 (the across-batch part is conservative because the batches also feed the LOO Σ̂ and c*; "conditional on those estimates") is stated in RUN.md as labelled, but the code prints no such label; add it to the E12 lines or the RULE OUTCOME line.
- S2: RUN.md L15 wording on runs= (above).
- S3: the +inf case label could add "edge not estimated (left R or unclassified)" beside "no cap (rho^ unbounded)".
- S4: peak GPU memory is still unmeasured (estimate ≈ 3 GB at YD4ROWS = 8); the coordinator checks free memory on the shared login GPU before the run (an OOM is a non-zero exit, not a silent result).
- S5: rootR's overflow-safe norms after RHOFIX-B2 (above).
- Carried from rev 2: the LOO spread of g*_I is saved per batch (arms[*][b]["g"]), not printed; fine.

CODE: PASS
Covers the staged d4_onestep.py adc9739330e37884f4444b333d5ef034 and run_d4.sh baabf9bb1a1f424b9e6173d2416ebc9f against contract rev 2.2 (2c432af8…). SIGN after install and the theory admin's (tm5) R-H1b trace; BENCH_TREE and SIGN then, with the USES line above.

## 2026-11-30 SIGN at the installed tree (code_auditor:cam fork, after install commit a97b558)
RULES_AT: 1919c28 HEAD: 1787875 FRAME_DIFF: read
Frame diff 1919c28..HEAD read in full (CHARTER appendix and SWARM_SETUP §0c–§0d owner rules of 2026-11-30: one pass per directory, CARRIED lines, MACHINERY workers, mechanical lines by script, login-GPU class, approval before the node, signed work moves at once, workers as forks). None changes what the code audit checks under R-H1, R-H1b, R-H2, R-H2a, R-H3, R-H10 or R-H13.

Install check. HEAD:bs_optimizer/bench = 531247743e81420f19b256587e5993bd40eff5e7 (commit a97b558); bench clean (git status empty). Installed bench/d4_onestep.py and bench/run_d4.sh are byte-identical (cmp) to the passed staged files $SCRATCH/hn_logs/held/D4/code_r22/bs_optimizer/bench/ (adc97393…, baabf9bb…); run_d4.sh mode 755. Contract bs_optimizer/active/inbox/2026-11-30_1810_active-admin_D4-5W-gain-on-SOAP-rev2.2.md md5 2c432af8d49ce54734ca6cff09a93d19 (recomputed; equals the last CONTRACT line of D4_active.md; CARRIED roles=closed,knowledge present; consolidated ALL_FOUR_PASS on it). tm5's R-H1b PASS on adc97393/baabf9bb is in D4_theory.md.

RHOFIX-B2 and D4's radius path (R-H1, R-H2, R-H2a). d4_onestep.py imports rootR (L94) and calls rootR.norms per chunk and rootR.radius_from_norms (rho32_on, L513–533); it imports nothing from a1late_state or a1s1b_red. B2 changed rootR.norms to the overflow-safe ssq_safe per order (rootR.py L15–30): it still returns per-order 2-norms (same quantity; equal to the old sqrt of the sum of squares to rounding wherever that was finite, B2 audit in RHOFIX_code.md), so D4's max-scaled chunk combination nk = sc·sqrt(Σ(P/sc)²) (L528–530) still forms the full per-order 2-norm, now without any unscaled square. radius_from_norms is unchanged. So the RHOFIX install changes D4's ρ̂₃₂ only at rounding where it was finite, and makes the per-chunk norm finite where it used to overflow; the unit-direction safe range of my rev-2.2 audit (about 1.5e-5 ≲ ρ̂·|u| ≲ 7e4) now holds up to the float64 limit on the per-chunk norms. The estimate stays labelled "[truncation: finite K] root-test estimate", 0.999 only as the labelled guard on c*, NaN/≤0 → INVESTIGATE (fix 2), +inf → "no cap", never "inside". Should (unchanged): replace the local chunk combination with a rootR helper when one exists.

RUN lines (R-H10, R-H13): the two lines below equal D4_active.md's RUN lines exactly (run_lines of both notes; runs_md5 = 83e747137ddf24886d4b3b0572d955b0, which the active R-H00 SIGN at D4_active.md L109 carries). The RUN lines in my earlier sections are indented (prose) and do not count. Queue d4_onestep_ce with after=d4_repro_ce until gate v6 (the wrapper's L88–94 checks also hold the dependency); check_repro must have a log newer than a97b558 before the first run (repro_ok rule 7).
RUN: d4_repro_ce | YD4STAGE=repro YOUT=$SCRATCH/hn_logs/bso_D4/repro_r22 YCONMD5=2c432af8d49ce54734ca6cff09a93d19 ./run_d4.sh
RUN: d4_onestep_ce | YD4STAGE=onestep YD4IN=$SCRATCH/hn_logs/bso_D4/repro_r22 YOUT=$SCRATCH/hn_logs/bso_D4/onestep_r22 YCONMD5=2c432af8d49ce54734ca6cff09a93d19 YD4A3=coupled ./run_d4.sh
USES: run_d4.sh d4_onestep.py yardstick_seq.py series.py rootR.py stepgap.py bso.py diag.py repro_ok.sh check_repro.sh

BLOCKER for the gate (needs the coordinator): the QUOTE line at L102 of this note quotes rootR.py's pre-RHOFIX text ("return c.reshape(c.shape[0], -1).to(F64).pow(2).sum(1).sqrt()"), which the B2 install removed. gate_check v5.1 refuses a note whose in-set quote is not found in the committed file, and an appended section cannot cure it; that one line must be turned into prose (e.g. indented) by a ruled edit, or the gate refuses D4 whatever else holds.

DECISION: whether D4 stage 2 is opened (a predictable estimator of g*_{G̃,c} for SOAP-basis memory, then a training run)
QUOTE: bs_optimizer/bench/rootR.py | per-order 2-norms of a (K, ...) coefficient array, float64; overflow-safe per order
BENCH_TREE: 531247743e81420f19b256587e5993bd40eff5e7
CODE: PASS
SIGN gate=D4 role=code rule=CODE verdict=PASS by=code_auditor:cam contract_md5=2c432af8d49ce54734ca6cff09a93d19 bench_tree=531247743e81420f19b256587e5993bd40eff5e7 runs=83e747137ddf24886d4b3b0572d955b0 items=R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H10,R-H13

## v6 re-sign (code_auditor:cam fork, 2026-11-30), gate v6 rev4 installed (gate_check.py ae51ac1b), bench tree 564d49f0
RULES_AT: 1919c28 HEAD: 085d8d7 FRAME_DIFF: read
Frame read since 1919c28: CHARTER appendix and SWARM_SETUP §0a–§0c additions through "Who starts masters" (structural vs wording vs code, CARRIED lines, MACHINERY workers, mechanical lines by script, login-GPU class, approval before the node); none changes what this sign covers.
Tree diff 531247743e81… → 564d49f0…: only gate_check.py (v6 rev4 install). D4's files unchanged: d4_onestep.py adc97393, run_d4.sh baabf9bb (mode 755), and every other file in the USES set below is byte-identical between the two trees. Contract unchanged: the active note's last CONTRACT is rev 2.2, md5 2c432af8d49ce54734ca6cff09a93d19 (file md5 verified now); CARRIED (D4_active.md L70) carries closed and knowledge onto it.
Walk analysis (v6 used_files on run_d4.sh, run with python3 -I read-only; same set for both labels, 30 files besides machinery). The real execution closure is the set I audited: run_d4.sh calls d4_onestep.py (L101, shifter python) and ./repro_ok.sh (machinery); d4_onestep.py imports yardstick_seq, series, rootR, stepgap, diag (L92–96) and published soap (pinned external); stepgap and diag import bso; bso imports yardstick_seq and series (L37–38) and, only in import_muon() (L453–461, not called by D4), the pinned external muon. The other 22 files are flagged only because their names appear in comments or docstrings: run_d4.sh L3/L105 mention run_a1late.sh (built on its pattern); d4_onestep.py docstrings/comments L11, L113, L199, L265, L281, L315, L490, L518 mention a1late.py, a1late_state.py, a1s1a.py, a1s3_split.py, oh1.py (provenance of copied code); bso.py L483 docstring mentions muon_replay.py; those files' own texts then pull in a1s1b_red.py, a1s2_ladder.py, a3_summary.py, mse_gap_onestep.py, mse_gap_sched.py, run_a1s1a.sh, run_a1s1b_red.sh, run_a1s2_ladder.sh, run_a1s3.sh, sweep0b.sh, sweepA3.sh, sweepM.sh, sweepM_summary.py, sweep_summary.py, validate_rootR.py. None of them is imported, called or read by D4 (grep of every import / call in the closure). They are declared below as over-declaration (harmless; it binds them, so a later change to any of them needs a re-sign, not a new audit). repro_ok.sh and check_repro.sh are machinery and are left out of USES (v6 binds them to HEAD and to the signed tree itself).
USES: a1late.py a1late_state.py a1s1a.py a1s1b_red.py a1s2_ladder.py a1s3_split.py a3_summary.py bso.py d4_onestep.py diag.py mse_gap_onestep.py mse_gap_sched.py muon_replay.py oh1.py rootR.py run_a1late.sh run_a1s1a.sh run_a1s1b_red.sh run_a1s2_ladder.sh run_a1s3.sh run_d4.sh series.py stepgap.py sweep0b.sh sweepA3.sh sweepM.sh sweepM_summary.py sweep_summary.py validate_rootR.py yardstick_seq.py
uses md5 (md5 of the sorted set joined by newlines, as gate_check computes it): b75f1f3e8acd739201bdcd8acba2b39a.
RUN and PLAN lines (equal to D4_active.md's, L95–101 and the am3/am4 block): the PASSMARKs are printed by the code as whole lines (d4_onestep.py L434 "D4 REPRO OK", L1163 "D4 ONESTEP DONE"); the PLANLOG paths are run_d4.sh's LOG=$YOUT.log (L28). Under v6 the runs digest includes the active note's PLAN/PASSMARK/PLANLOG lines: runs=4e5b821319044fe1d51f6808cb0a36d0. The active R-H00 SIGNs carry the v5.1 digest 83e74713… and must be re-signed with runs=4e5b821319044fe1d51f6808cb0a36d0 (active master).
RUN: d4_repro_ce | YD4STAGE=repro YOUT=$SCRATCH/hn_logs/bso_D4/repro_r22 YCONMD5=2c432af8d49ce54734ca6cff09a93d19 ./run_d4.sh
RUN: d4_onestep_ce | YD4STAGE=onestep YD4IN=$SCRATCH/hn_logs/bso_D4/repro_r22 YOUT=$SCRATCH/hn_logs/bso_D4/onestep_r22 YCONMD5=2c432af8d49ce54734ca6cff09a93d19 YD4A3=coupled ./run_d4.sh
QUOTE: bs_optimizer/bench/d4_onestep.py | sys.exit("d4_onestep.py: the replay at %s did not end with D4 REPRO OK (repro_ok false)" % sdir)
QUOTE: bs_optimizer/bench/run_d4.sh | grep -qx 'D4 REPRO OK' "$YD4IN.log" 2>/dev/null || abort "the replay log $YD4IN.log has no 'D4 REPRO OK' line"
DECISION: whether D4 stage 2 is opened (a predictable estimator of g*_{G̃,c} for SOAP-basis memory, then a training run)
BENCH_TREE: 564d49f0fada5d63d93d4ed66712156013543f1f
CODE: PASS
SIGN gate=D4 role=code rule=CODE verdict=PASS by=code_auditor:cam contract_md5=2c432af8d49ce54734ca6cff09a93d19 bench_tree=564d49f0fada5d63d93d4ed66712156013543f1f runs=4e5b821319044fe1d51f6808cb0a36d0 uses=b75f1f3e8acd739201bdcd8acba2b39a items=R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H10,R-H13
