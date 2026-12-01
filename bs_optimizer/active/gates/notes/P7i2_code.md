# P7i2 — code auditor notes (code_auditor:cam)

## 2026-11-30 — code audit of P7i2 rev 1.4 staged code (fork of the code master; brief COORD term 2, sender verified against ROSTER.json at b5c3100)
RULES_AT: 1919c28 HEAD: 88bf914 FRAME_DIFF: read

Scope: staged at $SCRATCH/hn_logs/held/P7i2/code_r14/ — p7i2.py 7fbe5965, p7i2_cg.py 17cbffb1, p7i2_logtable.py 517b10b2, p7i2_unit.py b82fbce0, run_p7i2.sh d67a2363 (755); md5s verified. Contract bs_optimizer/active/inbox/2026-11-30_1845_active-admin_P7i2-lag-convergence-why-rev1.4.md, md5 76185804e19107e0f14aac2bcd3a6da7 (= P7i2_active.md L57 CONTRACT; CONSOLIDATED ALL_FOUR_PASS L84; CARRIED knowledge, closed L78). Installed bench tree 8ecc4b23 / gate v6 rev4 (gate_check.py ae51ac1b). Frame diff 1919c28..HEAD read (CHARTER/SWARM_SETUP appendix additions; "R is not the focus", "Structural vs wording vs code", login-GPU class, FL29/FL30 wrapper rule).

### Damping (the theory guard, BEST_STEP §1 L21)
Verdict: a labelled numerical device, not the theory's step. Contract L31–32: "δ = τ·λ_max(G_{k−L}) in G-eigenvalue units … [truncation: δ and tol, parameters]"; L48: "u_L a stand-in, CHARTER L393". The code labels it the same way (p7i2.py L26–27, L86–88: "u_L(delta) … is a stand-in (CHARTER L393: never the theory's kernel); delta = tau lambda_max and tol are truncation parameters"). The decision does not rest on one δ: the side of 0.2 is read only when both τ ∈ {1e-6, 1e-4} legs are resolved and agree (contract L35; p7i2.py L404–409), and ê is measured in the G_k-norm against the UNDAMPED reference d (a1late.cg_r5 to 0.05, p7i2.py L214; E11 item 4). λ_max from 30 power iterations is a Rayleigh lower bound (p7i2_cg.py L82–95); contract W4 accepts its error on a decade τ grid. ḡ is E9-projected per θ_{k−L} before the solve (p7i2.py L231–232), so the CG right-hand side is the projected one (ESTIMATORS E9); the damped operator G + δI is SPD, so CG converges for every right-hand side (the p7r5_item2 failure mode is removed by construction).

### cg_damped (p7i2_cg.py L26–79)
- Algorithm: plain CG on (G + δI)u = −b (stepgap.cg arithmetic, product Gv + δv); breakdown guard qᵀ(G + δI)q ≤ 0 → stop "breakdown" (L52–54).
- Stop rule: recursive relative residual √(rᵀr/r₀ᵀr₀) ≤ tol (contract L32: relative residual ≤ 1e-4 against ‖ḡ‖; r₀ = b so it is the same quantity); cap → stop "cap" (caller: unresolved, p7i2.py L277, L383–384); deadline → stop "timeout" (L45–47). True final residual costs one more product and is recorded (L72–74); a recursive stop with true residual > tol is flagged (p7i2.py L280–281). Residual logged every 100 iterations (L61–64).
- Resume = the convergence detector's tol → tol/10 continuation of the same CG state in memory (p7i2.py L274–275, L328), cap 6500 counted on the same iteration counter, as contract L32. The state is saved consistently at a tol stop (L65–69). There is no cross-process resume (none in the contract).
- Test (mine, CPU, login05, pid 308867, seconds): p7i2_unit.py → P7I2 UNIT OK; u(δ) vs direct solve 8.4e-12, f_δ 3.5e-13; resume tol 1e-4 → 1e-5 equals a fresh tol 1e-5 solve with difference 0.0 and the same iteration count; cap → "cap"; past deadline → "timeout"; null-shift identity 1.1e-13; power_lmax 2.2e-16. The unit tests compare against an independent direct solve (torch.linalg.solve), not the same code.
### 60-minute deadline (p7i2.py L67, L97–98, L352–367; run_p7i2.sh L99, L112)
BUDGET 3600 s from the script's start (replay included); each leg's CG stops at the deadline ("timeout, unresolved", L278–279), later plan items are skipped and listed in cut_at_lane_limit (L352–367), F-scoring is skipped after the deadline (L298–310), results are dumped after every plan item (L363). Hard wrapper timeout 65 min (TERM, KILL after 60 s): rc 124 → wrapper exit 6 (non-zero) with partial results. Matches contract L44 (cut legs unresolved; a cut never produces a side). Within the login-GPU class (~1 h).

### ḡ rebuild and the replay checks (p7i2.py L152–207)
ḡ = m-K, the mean of the batch gradients of item 2's recorded batches at θ_k (item2/<k>/dirs/m-K; a1late.py L1450–1451); item 2's choice must be m-K (abort otherwise, L163–164); results.json md5 31fc66ff… required in a full run (L156–157; also pinned by the wrapper L87–89). REPLAY OK: L_D at θ_500 against item 2's logged L0.D, relative 1e-6 (a1late REPLAY_TOL), else REPLAY MISMATCH and exit (L182–188). GBAR OK: ‖P(IK)‖ against item 2's norm_u for m-K, relative 1e-6, else GBAR MISMATCH and exit (L198–205). Both are skipped only at smoke sizes (logged "not applied (smoke)"). PASS. (GBAR compares a norm, not the vector; with the replay check passing at 1e-6 and the same batches, that is adequate for a rebuild check.)

### Smoke-only switches under GATE
W7SMOKE (run_p7i2.sh L22–24) activates only with YDEV=cpu, CUDA_VISIBLE_DEVICES set and empty, and YN ≤ 64; runq never passes an empty CUDA_VISIBLE_DEVICES (runq.sh keeps it only if it is a digit list) and gate_check refuses any RUN line setting a CUDA_ variable, so under GATE it cannot activate: inert. The gated path unsets every Y7*/YN/YNA/YNF/YCG* smoke variable (L96–98), and p7i2.py refuses a full run whose constants differ from the contract's (L78–83: K, lags, τ, tol, caps 5000/6500, re-read L, 30 power its, budget 3600, d tol/cap, N/NA/NF). PASS (should S3 below).

### Other estimators (R-H1)
ê by a1late.ehat_of (E11, G_k-norm; H3 checked; e_hat None when uᵀG_ku ≤ 0 or the reference decrease ≤ 0); r(L, τ) on F by a1late.corner (RHOFIX-installed: ρ̂ via rootR's overflow-safe norms, "rho_fix: NaN = unclassified", cap-set/edge-bound labels); the projection-depth readout and the null-shift f_δ at 20/50 rounds with its null(G) check (p7i2.py L241–256, L288–296); W12 (ê(0, τ) > 0.05 → unresolved) implemented (L400–403). Solver class constants disclosed and non-decision (L72, L434). Labels 1 seed, CE, one state, preliminary (L86–88).
- For tm5 (theory, non-blocking): contract L35's near-null rule ("near-null if [f_δ] rises as τ shrinks") cannot fire: f_δ(τ) = ‖δ(G + δI)⁻¹ḡ‖/‖ḡ‖ is non-decreasing in δ, so it never rises as τ shrinks. The code labels that case "unclassified … open item for the theory admin" (L428–431); the class is not decision-bearing.

### Wrapper end to end (FL30), mine
- Run: CPU, login05, my scratch copy holding only the five P7i2 files (as the staged dir), OUT = a fresh scratch dir, W7SMOKE=1 YDEV=cpu CUDA_VISIBLE_DEVICES= at smoke sizes (RUN.md's smoke line); runq and repro_ok stubbed by the wrapper's own smoke branch only.
- Result: rc 0 in ~2.7 min. RUNQ/REPRO STUBBED, PINS OK, P7I2 LOGTABLE OK, P7I2 UNIT OK, p7i2.py exit 0, import subset check exit 0, NONFINITE 0, PROVENANCE UNCHANGED, P7I2 SMOKE OK. This matches the worker's smoke_wrapper_r14 (P7I2 SMOKE OK, the same 10 imported files).
- Rerun on the same OUT: "ABORT: … exists and is not empty", rc 3.
- Write paths: OUTD (mkdir -p L32), OUTD/provenance.txt, OUTD/logtable/ (+ logtable.log), OUTD/unit.log, OUTD/solve.log, OUTD/out/ (p7i2.py makes out/tensors at import, L47). Every parent is created before its first write, and no step writes into a directory a later step requires empty.
- A first run with my scratch copy of the WHOLE bench failed the import subset check (exit 6), because the modules were imported from outside the bench list. That was my harness, not the code, and it shows the check works.
- **Refusal order (FAIL, fix 2):** a gated invocation refused at the runq check (my test: RUNQ_LOCK pointing to an absent lock) exits 3 after mkdir and writing provenance.txt (L31–33, L63–71, then the checks L73–95). The retry with the same OUT then stops on the exists abort (rc 3, shown). The same holds for the clean-tree, REPRO NOT OK, pins and smoke-dir refusals. The gated RUN line binds the OUT path, so one refusal forces a RUN-line re-sign (the same finding as D3's exit-6 order).

### Gate compatibility (installed gate v6 rev4, functions applied in scratch)
- p7i2_solve_k500 (`YDEV=cuda YLOSS=ce YSEED=5 YLR=0.025 YK=600 YSMOKE=$SCRATCH/hn_logs/bso_P7i2/smoke_cpu ./run_p7i2.sh solve $SCRATCH/hn_logs/bso_P7i2/solve_k500`): parse_cmd/cmd_shape OK.
- **FAIL (fix 1):** p7i2.py L41 `sys.path.insert(1, BENCH)`. The gate's SYSPATH pattern reads it as "1, BENCH", path_target gives "unknown", and import_state refuses the run because p7i2.py is in the run's file set ("sys.path line not recognised"). L40 (HERE) resolves to the bench.
- p7i2_smoke_cpu as drafted in RUN.md sets CUDA_VISIBLE_DEVICES=, which cmd_shape refuses. It is a login-CPU step outside runq, so keep it a PLAN / run-note item as D1's d1_smoke_cpu (for am), not a column-0 RUN line. The real run reads its OUT through YSMOKE.
- v6 literal walk from run_p7i2.sh: 37 bench files. Of these, 13 are executed or read: run_p7i2.sh, p7i2.py, p7i2_cg.py, p7i2_logtable.py, p7i2_unit.py, a1late.py, a1s1b_red.py, series.py, yardstick_seq.py, bso.py, stepgap.py, rootR.py, diag.py. The other 24 are reached only through names in comments, docstrings and the wrapper's provenance md5 list (a1late_state.py, a1s3_split.py and the rest of the A1/D6/MSEgap/Tb/sweep files), so they are declared: a change to any of them forces a re-sign. No machinery in the set.

USES: a1late.py a1late_state.py a1s1a.py a1s1b_red.py a1s2_ladder.py a1s3_split.py a3_summary.py bso.py d6_onestep.py diag.py mse_gap_onestep.py mse_gap_sched.py muon_replay.py oh1.py p7i2.py p7i2_cg.py p7i2_logtable.py p7i2_unit.py rootR.py run_a1late.sh run_a1s1a.sh run_a1s1b_red.sh run_a1s2_ladder.sh run_a1s3.sh run_d6.sh run_p7i2.sh run_tb.sh series.py stepgap.py sweep0b.sh sweepA3.sh sweepM.sh sweepM_summary.py sweep_summary.py tb_split.py validate_rootR.py yardstick_seq.py

RUN lines: not written here. P7i2_active.md has no RUN lines yet (runs=d41d8…), and fix 1 changes the bench file. The draft labels are p7i2_solve_k500 (gated) and p7i2_smoke_cpu (PLAN / run-note, login CPU).

Cost and memory: ≈ 40 min expected and 60 min cut, per the contract. Peak GPU memory is not measured; it is the same operator and replay as p7r5_item2, which ran on a login GPU.

DECISION: what DERIV's refresh L and operator-lag valuation use as the size (E11's ê(L)) and cost of a lagged operator estimator, from u_L(δ) by CG on G_{k−L} + δI at k = 500, L ∈ {0, 5, 10, 30}.
QUOTE: bs_optimizer/bench/a1late.py | rho_fix: NaN = unclassified (was 0.0, read as inside)

CODE: FAIL
Required fixes:
1. p7i2.py L39–L41: replace `sys.path.insert(1, BENCH)` (and the YBENCH variable) by a form the gate resolves. Once installed, HERE is the bench, so drop L39 and L41; or use `sys.path.insert(0, BENCH)` with BENCH assigned from the literal bench path. No RUN line may set YBENCH.
2. run_p7i2.sh: every refusal check (runq owner, clean tree, repro_ok, contract, pins, smoke-dir) must run before `mkdir -p "$OUTD"` and the first write to provenance.txt. Print to stdout until the checks pass, then create OUTD and write the START block, so a refused gated run leaves no OUT dir and can be retried on the same signed path.
Should (non-blocking):
- S1: in the reading (p7i2.py L404–406, L400–403), treat a non-finite ê or ê(0, τ) as unresolved (math.isfinite). Today a NaN would read "below" or pass W12; only the end-of-run INVESTIGATE line catches it.
- S2: the smoke-dir check (run_p7i2.sh L93–94) verifies only p7i2.py's md5. Check all five P7i2 files' md5s from the smoke's solve.log or provenance, and that the smoke ran at the current bench tree.
- S3: refuse W7SMOKE=1 explicitly when GATE is set (it is already inert under runq).
- S4: GPU memory: print peak torch.cuda.max_memory_allocated at the end.
After the two fixes: a delta check of the two hunks, then install, then a sign at the new tree with USES and the RUN lines (after tm5's R-H1b).
Sign after install and tm5's R-H1b.
