# code audit of P6 (published Muon) — code_auditor:code3, 2026-11-30
DECISION: the published Muon settings at which stage 3 places Muon's step: its tuned rate per loss, MF1.
Contract: bs_optimizer/active/inbox/2026-11-30_P6-muon-rev6.1.md (md5 eb7b0b3a8ac0f24b181b84647cd3afb4). Staged code: held/P6/code/bench/. I read TRACE.md, bso.py.diff in full, and sweepM.sh, muon_replay.py and sweepM_summary.py where the items below are checked. Gate tests used my scratch clone with G1's staged files installed (held/code_auditor3/g1clone, commits in the clone only).

## Checked
- **Published Muon, unmodified, via SingleDeviceMuonWithAuxAdam: PASS.**
  - `import_muon` checks muon.py's md5 against 94073fa1508c12445c0ffe369281d84b and asserts that the imported module is that file. `MuonWithAuxAdam` is never used.
  - The group keys are exactly the asserted ones (muon.py:240, 247): momentum 0.95, wd 0; aux betas (0.8, 0.95) and eps 1e-10 passed explicitly; wd 0.
  - The split asserts the 12 hidden block matrices; emb, pos and head go to aux Adam by name.
  - The decayed rate is set on both groups every step.
  - Newton–Schulz flops are 5·(4m²n+2m³) with m≤n, matching zeropower_via_newtonschulz5's three products.
- **SOAP, Adam and bso arms untouched: PASS.** The diff only adds code after run_adam, plus one dispatch entry and a `res[-1].update(MUON_EXTRA.pop(label, {}))` that is a no-op for other arms. run_soap, run_adam, run_bso and main's arithmetic are unchanged. bso.py's md5 changes (567a977a → 2375393f), so check_repro must be rerun after the install, as the gate requires.
- **K_M = 723 (round, not floor): PASS, per the contract.** The contract and t6 state K_M = 723 (round(722.67)), and sweepM.sh aborts on any other value. AF4 used floor (828 from 828.5). The difference is one step of decay length; the last evaluation is 720 either way. Disclosed in the TRACE; recommended to note the rounding in MF2's label.
- **End-block "REPRO OK": acceptable.** It restates the start gate and labels itself so ("the gate passed at start, no bench commit since: see provcmp"). It is not a second check_repro run, which the contract's cost does not include. After fix P6-2 it must restate repro_ok.sh's line.
- **Replay window: follows the contract, unbounded; non-blocking.** k0 = the largest saved step ≤ min(k_div−20, k_min), the "start of the rise".
  - For a 3×-rise divergence whose minimum is long before k_div, the window can be hundreds of steps at about 2.7e11 flops each. The contract costs about 5.4e12 per replay, i.e. about 20 steps.
  - The 30-min replay-phase timeout bounds the wall time.
  - Recommended: print the window length and its series_flops before starting. Root-test every step only in the last 20 steps and every 10th step before; the replay itself stays exact.
- **No ranking: PASS.** sweepM_summary prints "numbers per flop, not a ranking", and "RESOLVED DIFFERENCE … to knowledge/ … an open task" or "within 2 paired SE". "Worse" appears only in the rate-tuning edge rule, which is tuning, not a ranking of optimizers.
- **Divergence detection and replay classes:** E10 (i) labels only. (ii) and (iii) are never assigned with root tests alone, per the contract. The arithmetic check runs on copies (muon.py:35–36). PASS.
- **GATE in the environment (P1's C1): not present.** sweepM.sh does not require GATE. PASS.

## Blocking (CODE: FAIL)
- **P6-1. Installing this bso.py makes gate v5.1 refuse every run, check_repro included.**
  - `MUON_DIR = os.path.join(os.environ.get("SCRATCH", ""), "…/muon")` with `sys.path.insert(0, MUON_DIR)` (bso.py:457) is not a pattern the gate can resolve.
  - In the clone, `gate_check.py --repro` (the check_repro exemption; check_repro imports bso.py) says: `GATE REFUSED --repro: bso.py:457 sys.path line not recognised (MUON_DIR)`. Every task whose entry imports bso.py would be refused the same way.
  - Fix: `MUON_DIR = os.path.join(os.environ["SCRATCH"], "swin_long24/code/optimizer/bench/third_party/muon")`. That is the form the gate resolves, and G1's EXTERNAL.json pins the directory. Then rerun `--repro` in the clone; it must print GATE OK.
- **P6-2. sweepM.sh keeps the inline repro check** (lines 78, 117–126: newest log by name, a grep of the ARM line, an mtime test). G1 replaces this in every wrapper (sweepA3.sh included) with the one verifier.
  - Fix: `RO=$(./repro_ok.sh "${REPRO_LOG:-}") || { echo "ABORT: $RO" | tee -a $OUT/provenance.txt; exit 3; }; echo "$RO" | tee -a $OUT/provenance.txt`, as G1's sweepA3.sh.
  - Rebase on G1's sweepA3.sh pattern.

## Required for the RUN lines (procedure, not code)
- The TRACE's commands (`bench/runq.sh P6_sweep_ce bash bench/sweepM.sh sweep ce`) are not the shape gate v5.1 accepts. It needs `./<committed bench script>` started in bench by runq or the runner, with no `bash` and no GATE= or RUNQ_LOCK= words. Use, e.g., `RUN: P6_sweep_ce | ./sweepM.sh sweep ce` and `RUN: P6_smoke_ce | SMOKE=1 M_OUT=$SCRATCH/hn_logs/bso_P6_muon/smoke_ce ./sweepM.sh sweep ce`.
- sweepM.sh is executable (mode 770), so the `./` form works once committed with that mode.
- The TRACE's later stages (`auxcheck`, the re-sweep, `eqflop`) are shown without runq. They are GPU runs, so each one goes through runq and the gate.
- Their arguments (best lr_M, M_AUX, M_R) are known only after the sweep, so each stage needs new RUN lines and a re-sign of the active and code notes (the runs= md5). Plan for that round trip.

## Device (all bench scripts)
- yardstick_seq picks cuda whenever it is visible. bso.py and muon_replay.py use ys.DEV. Same recommendation as in OH1v4_code.md:
  - every entry script requires `YDEV` and exits if `YDEV != ys.DEV` right after import;
  - runner lanes pass YDEV=cuda;
  - CPU smokes use `env CUDA_VISIBLE_DEVICES= YDEV=cpu shifter …`.
- The P6 CPU smoke ran with no GPU (TRACE §5).

## md5s covered
2375393f664f0cd1a05f3c49c6b990a0  bs_optimizer/bench/bso.py (held/P6/code/bench)
8904d33fc6654dda07bf625b5170547a  bs_optimizer/bench/sweepM.sh
3d29d51bfc9fa1801d2adb0dad932c1d  bs_optimizer/bench/sweepM_summary.py
c2ab86761ee53986d3c56ed6b305a394  bs_optimizer/bench/muon_replay.py
643cd5241db983bf93a16b095c8f9dcb  bs_optimizer/bench/smoke_P6_cpu.sh (debug only)
Bench tree: not signable until G1, then P6 (fixed), are committed.
CODE: FAIL

## Re-check (code_auditor:code3, 2026-11-30): my findings P6-1, P6-2, the device item, the replay window and the diff only
Files: held/P6/code/bench/bso.py 6e264a0425cda9a5668c4898c0541e1c, sweepM.sh 7f108fa9a85faf6ca4464c99b9e947a4, muon_replay.py 7d39189ddd1774c3cb4531d4ae1aecf3, sweepM_summary.py 3d29d51bfc9fa1801d2adb0dad932c1d (unchanged).
- **P6-1 fixed.** bso.py:444 is `MUON_DIR = os.path.join(os.environ["SCRATCH"], ".../third_party/muon")`. In my clone (G1 round-2 staged files plus these files, committed in the clone only), `gate_check.py --repro` is GATE OK. sweepM.sh's import closure has no gate problem. `./sweepM.sh sweep ce` passes cmd_shape.
- **P6-2 fixed.** sweepM.sh:121–122 is `RO=$(./repro_ok.sh "${REPRO_LOG:-}") || { … exit 3; }`. The end block restates RO, labelled "repro_ok.sh at start, restated after the replays; no bench commit since: see provcmp" (line 207). PASS.
- **Device.**
  - bso.py exits at import on a stated YDEV that differs from ys.DEV.
  - run_muon requires YDEV (SOAP and Adam arms do not, so check_repro is unaffected).
  - muon_replay.py requires YDEV.
  - sweepM.sh exports YDEV=cuda (M_DEBUG requires it explicitly). runq v5.1 passes no YDEV, so the wrapper must export it, and it does.
  - PASS, with P1_code.md's import-time limit.
- **Replay window, sampled root tests.** Root tests run on every step of the last 20 and every 10th before (YRT_ALL=1 tests all). The window size and the root-test count are printed with an estimate before starting (muon_replay.py:128). This is the active admin's accepted form.
  - **Its condition, that skipped steps are labelled unclassified and never "inside the estimate", is only half met:**
    - Met: skipped steps are never put among the tested steps. Their per-step verdict is "not root-tested (sparse: every 10th step before the last 20)", never "inside both". The class text speaks of "every tested step". The replay json lists them in `sparse_skipped_steps`.
    - **Missing (FAIL item, minimal):**
      - (a) the per-step label does not say "unclassified". Make it `(i) unclassified: not root-tested (sparse: every 10th step before the last 20)`, and keep the `startswith` tests (muon_replay.py:210, 259–260) consistent;
      - (b) the CLASS log line and `cls` name only the `untested` steps, not the sparse ones (muon_replay.py:267–268, 289). Append "; steps <list> not root-tested (sparse): (i) unclassified" whenever `sparse` is non-empty, so the class read from provenance.txt and summary.txt carries it.
CODE: FAIL

## Re-check of the sparse-label item (code_auditor:code3, 2026-11-30): the item and the diff only
Files: muon_replay.py 26b90140bfd77a4a4095b48c215f4e7f (changed). Unchanged: bso.py 6e264a0425cda9a5668c4898c0541e1c, sweepM.sh 7f108fa9a85faf6ca4464c99b9e947a4, sweepM_summary.py 3d29d51bfc9fa1801d2adb0dad932c1d. Modes: sweepM.sh, bso.py, muon_replay.py and sweepM_summary.py are 755.
- (a) fixed. Skipped steps carry the single constant `SPARSE_LABEL = "(i) unclassified: not root-tested (sparse: every 10th step before the last 20)"` (muon_replay.py:59). It is used for the per-step verdict and for the `sparse` list, and is never among the tested verdicts ("past both", "orders disagree", "inside both").
- (b) fixed. Whenever sparse steps exist, the class line gets "; (i) unclassified: not root-tested (sparse …) at steps [...]" (muon_replay.py:272–273). The class for the tested steps now reads "at every root-tested step".
- The worker's sparse-path test (dbg_p6_sparse1/replay2.json, debug): 18 sparse steps are listed, each with the unclassified label, and the class line names them. The active admin's condition is met: skipped steps are labelled unclassified and are never "inside the estimate".
- My earlier P6-1, P6-2 and device findings stand as fixed. Sign the bench tree and RUN lines (sweep stage) once installed.
CODE: PASS

## Signing at the final bench tree (code_auditor:code3, 2026-11-30)
Installed at 58dc4c3 with the md5s I passed: bso.py 6e264a04…, sweepM.sh 7f108fa9… (100755), sweepM_summary.py 3d29d51b…, muon_replay.py 26b90140…. On G1's machinery, gate_check.py --repro is OK at 7b758b789dc514994eb3968d535895816c350ad2, so the sys.path finding is closed at the installed tree.
My R-H1 and R-H1b items (the published Muon object, the split, the flop count, the replay's estimates and labels) stand as passed above.
RUN lines: the sweep stage only. The smoke of the exact command at K=20 (SMOKE=1, one arm, run twice for determinism) and the CE and MSE sweeps, one lane each. Each sweep writes to its default M_OUT, which must be new. sweepM.sh exports YDEV=cuda and verifies the node's check_repro log with ./repro_ok.sh.
The aux-rate check, any re-sweep and the equal-flop runs take arguments that are known only after the sweep (best lr_M, M_AUX, M_R). They get their own RUN lines, a re-sign of this note and of the active note, and a new runs= value.
These lines must be copied verbatim into P6_active.md, and the active R-H00 SIGN re-signed with the same runs= value.
BENCH_TREE: 7b758b789dc514994eb3968d535895816c350ad2
RUN: P6_smoke_ce | SMOKE=1 M_OUT=$SCRATCH/hn_logs/bso_P6_muon/smoke_ce ./sweepM.sh sweep ce
RUN: P6_sweep_ce | ./sweepM.sh sweep ce
RUN: P6_sweep_mse | ./sweepM.sh sweep mse
QUOTE: bs_optimizer/bench/sweepM.sh | RO=$(./repro_ok.sh "${REPRO_LOG:-}") || { echo "ABORT: $RO" | tee -a $OUT/provenance.txt; exit 3; }
CODE: PASS
SIGN gate=P6 role=code rule=CODE verdict=PASS by=code_auditor:code3 contract_md5=eb7b0b3a8ac0f24b181b84647cd3afb4 bench_tree=7b758b789dc514994eb3968d535895816c350ad2 runs=87253489bd5e37c887c2221946a8db20 items=R-H1,R-H1b

## Next stage after the sweeps (code_auditor:code3, 2026-11-30)
The sweeps ended with the best lr_M at 0.02 on CE (aux 0.02) and on MSE (aux 0.01), inside the range on both ($SCRATCH/hn_logs/bso_P6_muon/sweep_{ce,mse}; node/P6_sweep_*.log).
New RUN lines:
- the aux-rate check per loss, at M_LRM=0.02 against the sweep directory (sweepM.sh auxcheck reads the base point from M_BASE);
- the equal-flop runs per loss at the tuned rate and both grid neighbours (M_R="0.01 0.02 0.04"), with the aux rate stated explicitly (CE 0.02, MSE 0.01, the sweep's).
K_M = 723 is computed and checked inside sweepM.sh (it aborts on any other value).
Order: each eqflop line runs only after its loss's auxcheck ends with the aux rate unmoved. If an auxcheck moves the aux rate, that loss's eqflop line is void: the re-sweep and a new eqflop line (with the new M_AUX and M_R) are added with a re-sign, as the contract's rule says.
M_R carries quoted spaces. gate_check's shlex split and runq's argv agree on it, so the checked command and the started command are identical. It parses as one word, M_R=0.01 0.02 0.04.
The R-H1 and R-H1b items stand. The bench tree is unchanged. The new runs= covers the 7 lines (the 3 sweep-stage lines kept, plus these 4). The active note must carry the same 7 RUN lines and re-sign R-H00 with that runs= value.
BENCH_TREE: 7b758b789dc514994eb3968d535895816c350ad2
RUN: P6_aux_ce | M_LRM=0.02 M_BASE=$SCRATCH/hn_logs/bso_P6_muon/sweep_ce ./sweepM.sh auxcheck ce
RUN: P6_aux_mse | M_LRM=0.02 M_BASE=$SCRATCH/hn_logs/bso_P6_muon/sweep_mse ./sweepM.sh auxcheck mse
RUN: P6_eq_ce | M_R="0.01 0.02 0.04" M_AUX=0.02 ./sweepM.sh eqflop ce
RUN: P6_eq_mse | M_R="0.01 0.02 0.04" M_AUX=0.01 ./sweepM.sh eqflop mse
CODE: PASS
SIGN gate=P6 role=code rule=CODE verdict=PASS by=code_auditor:code3 contract_md5=eb7b0b3a8ac0f24b181b84647cd3afb4 bench_tree=7b758b789dc514994eb3968d535895816c350ad2 runs=d60e5b9b598716e75ee4684ea0c2fac5 items=R-H1,R-H1b
