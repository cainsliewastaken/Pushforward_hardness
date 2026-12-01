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

## Code audit of P6 rev 7.1's AUXGRID code, staged (code_auditor:cam, fork of the calibrated code master, 2026-11-30)
RULES_AT: 1919c28 HEAD: aa6a2bb FRAME_DIFF: read
Frame diff 1919c28..HEAD read: CHARTER appendix (node 62316800, "signed work moves at once", the OH1v4_MSE node approval: "T-c or P6 may use idle GPUs within the same node time if signed by then"), SWARM_SETUP §0c (standing jobs, debt). None changes a code-audit item.
Brief: COORD term 2 (sender socket and term checked against the committed ROSTER.json). Contract bs_optimizer/active/inbox/2026-11-30_P6-muon-rev7.1.md, md5 d4ff631f83d03ab74f47189bc7ed56d9 (checked), CONSOLIDATED ALL_FOUR_PASS (P6_active.md L365). DECISION: the rate pair per loss at which stage 3 places Muon's step (fact MF3, superseding MF1), and MF2's side-by-side equal-flop numbers at that pair.
Staged at $SCRATCH/hn_logs/held/P6/code_auxgrid/: sweepM.sh 4e068d3607c28efc0784809ed22d4e15, sweepM_summary.py 1964268891f3492caffb8ea5d244efa0 (both mode 755). MD5SUMS (6eeb551b…): all 15 entries verified by md5sum -c. base/ copies equal the installed bench files byte for byte (sweepM.sh 7f108fa9…, sweepM_summary.py 3d29d51b…), and the two .diff files equal a fresh diff -u of staged against base. bash -n and a Python parse pass. No pkill/killall.

### R-H1 / R-H1b: each quantity and rule against the contract (staged line numbers)
- Fixed lr_M, swept aux rate (contract L18 "Step A ... at lr_M 0.02"): sweepM.sh:82 requires M_LRM; every cell is runset "$LRM" <aux>; auxedge reads only cells at near(lr0, LRM) (summary.py:304 cells_at). Same object. PASS.
- Aux-Adam rate (charter §4; contract L12 "the two rates are tuned"): the arm's lr_aux is passed as the aux group's own lr by the installed, unchanged bso.py (muon_build: lr=arm["lr_aux"], betas=AUX_BETAS, eps=AUX_EPS), so muon.py's 3e-4 default (L243) is never used. Betas (0.8, 0.95) and eps 1e-10 are passed explicitly (bso.py AUX_BETAS line), as the contract says. Muon group: 2-D tensors except emb, pos, head (AUX_BY_NAME), per the published guidance. muon.py is imported from the pinned path, md5 94073fa1… checked at import (bso.py import_muon) and in the wrapper (sweepM.sh MUON_MD5, abort on mismatch). PASS.
- Reuse rule (contract L16): sweepM.sh:170–174 → summary.py:336 reuse. It checks the md5 of summary.txt against the stated md5 and against the md5 provenance recorded for it, and every result json's md5 against its RESULTS block. Each cell is checked for loss, seed ∈ {5,6,7}, K = 600 and muon md5, and a cell found twice fails. I reran it read-only on the real directories: CE "REUSE OK 12 cells (4 aux rates with all 3 seeds)", CITED_AUX 0.01 0.02 0.04 0.08; MSE "REUSE OK 12 cells", CITED_AUX 0.005 0.01 0.02 0.04. These are the contract's reuse lists. "Never rerun": an M_A rate already cited aborts (sweepM.sh:176), and so does a cited extension rate. PASS.
- Reproduction check (contract L17): the cells are pinned in the script, CE "0.02 0.08 5 1.2187" and MSE "0.02 0.04 5 3.5741" (sweepM.sh:94, :96), the contract's values. The cited cells read 1.2187110137761483 (auxcheck_ce/ce_s5_a1_2.json) and 3.57410597304503 (auxcheck_mse/mse_s5_a1_2.json). A rerun of any other cell aborts (:184). The rerun goes through the grid's own runset with seed 5 only (one process, one arm, as auxcheck). It passes iff rerun, cited and contract are equal as %.4f strings and K is equal (summary.py:434). This is the contract's "equal to 4 decimals". A fail writes the END block and RESULTS md5s, then exits 9 (sweepM.sh:258, :312): "the task stops" (R-H7). Step A refuses to start without a "REPRODUCTION PASS" completion for its loss made by the same sweepM.sh, sweepM_summary.py and bso.py md5s (:185–193). PASS.
- Edge rule (contract L18, "as rev 6.1 (L44–45)"): auxedge (summary.py:389) is the installed edge() on the aux axis, line for line: the same best_of, the same tie handling, the same count of rates beyond the first grid. NOT_LOCATED comes after M_MAXEXT = 3 extensions on a side (:411). Both sides are implemented; rev 7.1 states only the top, rev 6.1 states both, and both cited grids put the best at the top. "Not located" prints "stop and report (no step B, no MF2)", as the contract requires. PASS.
- Best and "preliminary" (contract L21): best = lowest seed-mean end/floor (best_of, unchanged). Paired differences use se = sd/√3 (paired(), unchanged). PRELIMINARY when a neighbour's paired mean difference is ≤ its se (summary.py:468). PASS.
- End/floor and flops: endv() and the logged flops (with Newton–Schulz) come from bso.py, unchanged and audited under rev 6.1. agreport prints them "numbers per flop, not a ranking". PASS.
- R-H0p as implemented: labels are "published Muon (composite: Muon group + auxiliary Adam group), unmodified" and "not a ranking". No bar, no theory quantity is computed (no R, ρ̂, d*, χ), and no claim reaches past one run's end loss as theory. PASS.

### Existing modes unchanged
The sweepM.sh diff removes 7 lines, all replaced by equivalents: the usage text and two case lines gain auxgrid; OUT's default goes through DEFTAG, which equals ${MODE}_$L outside auxgrid; runset's seed loop becomes ${4:-5 6 7}, and no existing call passes a 4th argument. Everything else is inside auxgrid branches. The sweepM_summary.py diff removes 0 lines and adds new functions and dispatch. The worker's CPU dry runs used a stub bso.py: 120 files per version, 88 result files byte-identical without normalisation, and 1 normalised difference, the invalid-mode usage line (dryrun/cmp_result.txt, cmp_bytes.txt; md5s verified). That evidence is conclusive, so I did not rerun it. PASS.

### Provenance (SWARM_SETUP §2c, charter §9)
The check_repro gate is ./repro_ok.sh (sweepM.sh:165), the current v5.1 verifier. YDEV defaults to cuda on the lanes, and debug requires YDEV (sweepM.sh YDEV line). The clean scoped tree is checked at start, the START/END prov() blocks run, provcmp gives PROVENANCE UNCHANGED or exit 4 (:309), and the RESULTS md5 block now includes reuse.txt and repro_check.txt. Processes are bounded by timeout; nothing kills by pattern. PASS. For the record: the worker's real-code CPU smoke ran without a thread cap, about 25 CPU-minutes over 100 s on login05 (TRACE §9). It was a debug run, not admissible, and it is the coordinator's to note under the login-node rules.

### Gate compatibility
The five proposed RUN lines of TRACE §10 were checked with gate_check's own parse_cmd, strip_env, cmd_shape and entry_of against the installed bench file list. All give no refusal, entry sweepM.sh, and no forbidden variable (SMOKE, M_* are allowed). external_state() reports nothing; import_state('sweepM.sh') reports nothing; the only env var a sys.path line reads is YBENCH, which no RUN line sets.

### Scope of this verdict
It covers the staged files sweepM.sh 4e068d3607c28efc0784809ed22d4e15 and sweepM_summary.py 1964268891f3492caffb8ea5d244efa0.
- Covered: the AUXGRID smoke, the reproduction checks (CE, MSE) and step A with its edge extensions and report, for both losses.
- Not covered: step B (lr_M re-sweep reusing step A's cell), step C (consistency at B's lr_M) and MF2. TRACE §11.1 is right that sweep and auxcheck as installed cannot reuse md5-verified cited cells. Steps B and C need a further code round and their own code audit; MF2 needs new eqflop RUN lines audited at the settled pair.

### Non-blocking items
1. Provenance header: in auxgrid mode the old line prints "aux Adam rate: <first M_A>". The auxgrid line right after it gives the full grid. It is left as it is so the other modes stay byte-identical.
2. Ordering: "scored before step A" is enforced in the script (a PASS completion is required) and by the gate's SCORED rule only once the reproduction run is in done.txt. The coordinator queues step A with after=<repro label> and only after its SCORED line is committed.
3. M_REUSE may be overridden outside debug. No proposed RUN line uses it; any later line that does needs its own code check.
4. The note's RUN-line set (for the gate at sign time): P6_code.md and P6_active.md already hold column-0 RUN lines from rev 6.1, including P6_eq_ce and P6_eq_mse, which rev 7.1 withdraws. Notes are append-only and gate_check's run_lines counts every column-0 RUN line, so the gate would still open for those labels once re-signed. The coordinator never queues P6_eq_*. Whether the gate needs a withdrawal mechanism goes to the coordinator.

QUOTE: bs_optimizer/bench/bso.py | published example (muon.py:159), passed explicitly: overrides the class default betas (:244)
No BENCH_TREE line and no CODE SIGN line are written here. The bench tree changes when the two files are installed. After install, and once the active note carries the AUXGRID RUN lines, a code fork re-signs at the new tree with runs= over the note's RUN lines (R-H1, R-H1b discussed above).
CODE: PASS

## Code audit of P6 rev 7.1 steps B and C (`lrgrid`, `settle`), staged (code_auditor:cam, fork of the calibrated code master, 2026-11-30)
RULES_AT: 1919c28 HEAD: 6e32d0e FRAME_DIFF: read

Frame diff 1919c28..HEAD read: CHARTER (node approvals; "signed work moves at once") and SWARM_SETUP §0c (standing jobs, debt). Nothing in them changes a code-audit criterion.

**What is audited.** Contract `bs_optimizer/active/inbox/2026-11-30_P6-muon-rev7.1.md`, md5 d4ff631f83d03ab74f47189bc7ed56d9 (checked), Decision L16–L22. Staged at `$SCRATCH/hn_logs/held/P6/code_bc/`: `bs_optimizer/bench/sweepM.sh` a941ccfc665bb1030b1c6bf70f58e7ff and `bs_optimizer/bench/sweepM_summary.py` 5040c920ef043ea93157b78830303abb. `md5sum -c MD5SUMS` gives all 19 OK (MD5SUMS 6eb383ac…, TRACE.md d836418d…). The `base/` copies equal the AUXGRID pair I passed above (4e068d36…, 19642688…, identical to `code_auxgrid/`) and the installed pair (7f108fa9…, 3d29d51b…, `cmp` equal to the repo files). The pair supersedes the AUXGRID pair, so there is one install and one reproduction check, and that check runs on these md5s.

**R-H1 / R-H1b: each rule against its contract line.**
- Step B grid (L19, "lr_M ∈ {0.005, 0.01, 0.02, 0.04, 0.08}, 3 seeds"): pinned at sweepM.sh:139, with M_R and M_A refused at :130 and seeds 5 6 7 in `runset` (:306, unchanged). PASS.
- Step B at step A's aux rate (L19): `stepok` (:264–271) requires M_STEPA to be a non-DEBUG auxgrid run of this loss whose completion starts `BEST AUX RATE <M_AUX> INSIDE`. B therefore cannot run after "not located" (L18) or at another aux rate. PASS.
- Reuse (L16; L19 "lr_M 0.02 reused from A"; L20 "cells reused where measured"):
  - `reuseaux` (summary.py:544–593) uses the verification of `reuse()` line for line: summary.txt md5 equals the stated md5 equals its provenance record, and every json equals its RESULTS md5. It then checks loss, seed ∈ {5,6,7}, K 600 and muon md5 94073fa1 per cell, and fails on a partly cited lr_M (:583–586).
  - Before each cell, `ncited` gives 3 → reused, 0 → run, 1–2 → abort (sweepM.sh:377–384, :402–410). An extension that is already cited aborts (:392–393). A cell found twice raises (`cells_aux` :527, `cells_at`).
  - After step C, each of the three cells must exist exactly once at 3 seeds (:411–415).
  - The worker's unit checks U1–U4 ran read-only against the real P6 directories: CE aux 0.02 has 15 cells, aux 0.08 has 3, aux 0.16 has 0; MSE 0.01 has 15, 0.04 has 3. PASS.
- Edge rule on the lr_M axis (L19 "same edge rule" = rev 6.1 L44–45: while the best mean is at an end, add ×2 or ×½ at 3 seeds, at most 3 per side, then "not located" and stop):
  - `_edge_decide` (summary.py:595–617) is auxedge's text, which is the installed `edge` (:160–182) on the other axis. U6 gives 0 mismatches on 60 transposed grids.
  - First grid = contract grid ∪ cited lr_M (:385). MAXEXT 3 (:89). NOT_LOCATED gives "no step C, no MF2" (:390, L22).
  - The rule is the mean-based end rule of rev 6.1, not a "neighbour worse at ≥ 2 of 3 seeds" rule; neither rev 6.1 nor rev 7.1 states the latter. PASS.
- Settle (L20, "Settled if neither is lower by more than 2 paired SE"):
  - The decision is the installed, unchanged `auxcheck` (summary.py:185–206). It moves only if the paired mean is below 0 and |mean| > 2·se (:201), with `paired` = per-seed differences and sd/√3 over seeds 5, 6, 7 (:117–124, unchanged).
  - Called on new + cited cells at lr_M = M_LRM (sweepM.sh:416). U5 checks the decision at 0.5, 1.5 and 3 SE and at −0.8 SE. PASS.
- M_ROUND (L20, "repeat once ... if still not settled, report 'rates interact; pair not settled' with the full grids"):
  - Round 1 must cite no settle run; round 2 exactly one, whose completion starts `PAIR NOT SETTLED (round 1` (:276–283).
  - Statuses: PAIR SETTLED; NOT SETTLED → repeat; round 2 → `RATES INTERACT; PAIR NOT SETTLED ... no MF2` (:418–420). The summary carries `fullgrid` (summary.py:684–713). The cap is one repeat, and there is no third round. PASS.
- Best and preliminary (L21): `best_of` (unchanged) is used. `lrreport` :673 and `setreport` :737/:750 flag PRELIMINARY when a neighbour is within 1 paired SE. PASS.
- MF2 (L22): no eqflop call in the new modes; a settled pair prints that its eqflop RUN lines are separate. PASS.
- Published Muon unmodified: muon.py md5 pin enforced (sweepM.sh:217). Arms carry only lr0 and lr_aux (`arms` :302, unchanged), so the betas (0.8, 0.95) and eps 1e-10 stay as bso.py L447/L488. PASS.

**Earlier modes unchanged.**
- The diff against AUXGRID removes 4 lines, each replaced by an equivalent: the usage text and two `case` lines gain `|lrgrid|settle`, and `if [ $MODE != auxgrid ]` becomes the last `elif` after three branches that match only lrgrid/settle (:441–446). Every other change is an addition in new branches. sweepM_summary.py has 0 lines removed.
- Dry runs (`dryrun/cmp_result.txt`), installed vs this pair and AUXGRID vs this pair:
  - 120 files each; the only difference is the invalid-mode usage line; 88 result files byte-identical.
  - auxgrid phase (16 tests): 133 files, 0 differences, 91 result files byte-identical.
- I did not rerun them: the evidence is conclusive and agrees with my reading of the diff. PASS.

**TRACE §12, the two open choices.**
- **(a) Round-2 step A's M_A** (TRACE §12 item 2). The contract says "A–C repeat once from the new pair" (L20), and step A is defined as one new rate beyond the cited end plus the edge rule with at most 3 extensions (L18: "new cells CE aux 0.16 ... add ×2 at 3 seeds, at most 3 extensions").
  - The template's M_A, the next ×2 (or ×½) beyond the new pair's aux, repeats that form exactly. It is consistent with the contract's "repeat".
  - The contract does not state A''s new rate explicitly. The value sits in the round-2 RUN line, not in code, so it is signed with that line by the active admin and this role. Not a FAIL.
- **(b) A step-C neighbour lower within 2 paired SE** (TRACE §12 item 3). **The contract decides it.**
  - L20: "Settled if neither is lower by more than 2 paired SE". L22: MF2 "aux at the settled rate". The tuned pair (MF3) is the settled pair. L21's "Best: lowest seed-mean" governs the grids of steps A and B, and its 1-SE preliminary label applies.
  - The code's decision and status follow the contract: `PAIR SETTLED (lr_M …, aux …)` at the pair (:418).
  - The NOTE's last clause (summary.py:755–756, "which point is named the tuned pair is the coordinator's (not decided by this script)") is wrong about who decides. It is information only (no decision reads it), so it does not fail the code. The coordinator must not name another point: the tuned pair is the settled pair. Neighbour lower by 1–2 SE: settled and not preliminary, literally as L20/L21 say.

**Provenance and gate.**
- repro_ok.sh gate (:225, unchanged); clean scoped tree `bs_optimizer/bench` (:182, :220); START/END provenance with provcmp; reuse.txt in the RESULTS md5 block (:458).
- Reproduction-check guard for B and C (:284–291): `REPRODUCTION PASS` made by these sweepM.sh, sweepM_summary.py and bso.py md5s.
- YDEV pinned (:178–179; bso.py and muon_replay.py exit on a mismatch); no pkill or pattern kill; timeouts via `timeout` per process.
- The proposed RUN lines (TRACE §13) pass gate_check f892bad1's parse_cmd / cmd_shape / entry_of with no refusal (`dryrun/gate_parse.txt`, 7 lines). They set only M_*, SMOKE and SCRATCH-expanded paths; none is in BAD_VAR.
- The worker's runs: CPU, login05, `dbg_p6_bc/` (DEBUG, not admissible); no GPU, no Slurm.

**R-H0p as implemented.** Every report prints "numbers per flop, not a ranking" next to F1c. Muon is labelled "published Muon (composite ...), unmodified". No theory quantity (R, ρ̂, d*, χ) is computed or named. PASS.

QUOTE: bs_optimizer/bench/sweepM_summary.py | if pr and pr[0] < 0 and abs(pr[0]) > 2 * pr[1]:

**Scope.** Covers the staged pair sweepM.sh a941ccfc665bb1030b1c6bf70f58e7ff and sweepM_summary.py 5040c920ef043ea93157b78830303abb, superseding the AUXGRID pair 4e068d36/19642688; its auxgrid modes are byte-identical.
- Steps covered: AUXGRID smoke, the reproduction checks (CE, MSE), step A with edge extensions, step B (`lrgrid`, smoke and grid), step C (`settle`, rounds 1 and 2), and the round-2 A' through auxgrid with M_LRM/M_A/M_OUT/M_REUSE, for both losses.
- Not covered: MF2 (eqflop RUN lines at a settled pair, a separate check).
- Install order (TRACE §12 item 1): install this pair before the reproduction check. That check then runs on these md5s, which steps B and C require (:284–291). If step A ran first on the AUXGRID-only pair, B and C refuse until the 2 reproduction cells are rerun (6.2e11 flops, outside the contract's cost; the active admin's OK).
- No BENCH_TREE and no SIGN line here: the bench tree changes at install. The sign (bench_tree, runs=) is written after install, when the active note holds the RUN lines. Each placeholder RUN line (M_AUX, M_LRM, step md5s, round-2 M_A) is signed once its values are known.

CODE: PASS

## 2026-11-30 — first CODE SIGN for the installed steps A–C pair (code auditor master cam, fork; COORD term 2)
RULES_AT: 1919c28 HEAD: 7bf0179 FRAME_DIFF: read
Frame diff 1919c28..HEAD read: CHARTER appendix (node 62316800 approval; "signed work moves at once"; the OH1v4_MSE node approval) and SWARM_SETUP §0c (standing jobs by forks, debt_check). None changes the code items below.

Install check. Commits e22c34b and 9c61951 installed bs_optimizer/bench/sweepM.sh (md5 a941ccfc665bb1030b1c6bf70f58e7ff) and bs_optimizer/bench/sweepM_summary.py (md5 5040c920ef043ea93157b78830303abb). Both are byte-identical (cmp) to the staged pair at $SCRATCH/hn_logs/held/P6/code_bc/bs_optimizer/bench/, which the two preceding sections of this note passed (AUXGRID pair superseded by this superset; auxgrid behaviour byte-identical, code_bc TRACE §10). HEAD:bs_optimizer/bench is 257b823929b26e54ed81652b124f3aa139475a1e. gate_check's own bench_state() at that tree and external_state() (pinned muon.py 94073fa1…, soap.py) return no problem.

RUN lines that can be filled now (code_auxgrid TRACE §10; every value traced to the contract bs_optimizer/active/inbox/2026-11-30_P6-muon-rev7.1.md, md5 d4ff631f83d03ab74f47189bc7ed56d9):
- P6_agsmoke_ce: SMOKE=1, the existing smoke branch (first grid rate, K = 20, run twice); lr_M 0.02 and the new CE aux rate 0.16 from contract L18 ("Step A (aux grid) at lr_M 0.02: new cells CE aux 0.16"). The TRACE wrote M_A="0.16"; the quotes are dropped here (shlex gives the same argv, and an unquoted line is safer to copy into the queue).
- P6_agrepro_ce / P6_agrepro_mse: M_REPRO=1 with the cell of contract L17 (CE lr_M 0.02 aux 0.08 seed 5 → 1.2187; MSE lr_M 0.02 aux 0.04 seed 5 → 3.5741). sweepM.sh L119/L121 pin exactly these cells and values (PIN_REPRO), and L107–L110 refuse a different cell, SMOKE with M_REPRO, or M_REPRO_OUT outside debug.
- P6_auxgrid_ce / P6_auxgrid_mse: step A at lr_M 0.02, new cells CE aux 0.16 and MSE aux 0.08 (L18); the reuse list of L16 is the code's default (no M_REUSE override); the edge rule (×2 at 3 seeds, at most 3 extensions, "best aux rate not located") is the passed auxgrid code; step A refuses without its loss's passed reproduction record made by these md5s.
Order (R-H2b0, code_auxgrid TRACE §10, code_bc TRACE §12 item 1): smoke, then both reproduction checks, each scored before either step-A line is queued (queue step A with after=<its repro label>). Steps B and C (lrgrid, settle) and round 2 are not signed here: their arguments (step A's aux rate, the summary md5s) are known only after step A; the gate refuses the placeholders.

Shape, imports and pins (gate_check's own parse_cmd, strip_env, cmd_shape, entry_of, import_state, run on these five commands): every command is "VAR=x ... ./sweepM.sh <mode> <loss>" with sweepM.sh a committed bench script; no forbidden variable (SMOKE, M_REPRO, M_LRM, M_A are not in BAD_VAR); no sys.path problem; no command variable is one a bench sys.path line reads. The command-line gate_check refuses today only on other roles' notes (see below), not on any code item.

Findings outside the code role, for the coordinator (not code items; the gate refuses on them now): (1) the active note's author is active_admin:am and its signer is active_admin:am, so the gate refuses every active SIGN ("the author never signs"); (2) the theory note's ROW SIGN lists items=...R-H1b-precondition..., not a rubric id; (3) the closed, theory and knowledge notes do not contain the active note's last DECISION text; (4) the active R-H00 SIGN carries runs=d41d8cd9 while the active note's run_lines() gives d60e5b9b (its 7 old lines).

Withdrawn lines still counted. run_lines() counts every column-0 RUN line of the whole note, so this note's set after this section is the 7 older lines (P6_smoke_ce, P6_sweep_ce, P6_sweep_mse, P6_aux_ce, P6_aux_mse, P6_eq_ce, P6_eq_mse; earlier sections, not edited) plus the 5 below: 12 lines. The active note must hold exactly the same 12 for the gate to open; once both carry them and are signed, the withdrawn P6_eq_ce and P6_eq_mse lines (rev 6.1 equal-flop runs at an untuned pair; rev 7.1 runs MF2 only at a settled pair, contract L22) would be gate-openable, and P6_smoke_ce/P6_sweep_*/P6_aux_* would be openable as reruns of finished runs. The gate cannot refuse them; they must never be queued. That is a coordinator decision (a gate change, or a note-format rule for withdrawn lines); this note does not edit earlier lines.

QUOTE: bs_optimizer/bench/sweepM.sh | PIN_REPRO="0.02 0.08 5 1.2187"        # contract rev 7.1, Decision "Reproduction check" (RUNS.md P6_aux_ce, seed 5)

RUN: P6_agsmoke_ce | SMOKE=1 M_LRM=0.02 M_A=0.16 ./sweepM.sh auxgrid ce
RUN: P6_agrepro_ce | M_REPRO=1 M_LRM=0.02 M_A=0.08 ./sweepM.sh auxgrid ce
RUN: P6_agrepro_mse | M_REPRO=1 M_LRM=0.02 M_A=0.04 ./sweepM.sh auxgrid mse
RUN: P6_auxgrid_ce | M_LRM=0.02 M_A=0.16 ./sweepM.sh auxgrid ce
RUN: P6_auxgrid_mse | M_LRM=0.02 M_A=0.08 ./sweepM.sh auxgrid mse

The active master must hold exactly the same RUN-line set (all 12 lines counted by run_lines) in P6_active.md and re-sign R-H00 with the runs= value below; any change to either set needs a new code SIGN.
BENCH_TREE: 257b823929b26e54ed81652b124f3aa139475a1e
CODE: PASS
SIGN gate=P6 role=code rule=CODE verdict=PASS by=code_auditor:cam contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 bench_tree=257b823929b26e54ed81652b124f3aa139475a1e runs=cc43f3d78ff3a22201224ef1a4d638f0 items=R-H1,R-H1b

## Code re-sign at bench tree f15cb84c (code_auditor:cam fork, 2026-11-30, after the P7 rev 5.1 install 4a2bc98)

RULES_AT: 1919c28 HEAD: 82a51eb FRAME_DIFF: read

Frame diff 1919c28..HEAD read: CHARTER appendix (node approvals per allocation; signed work moves at once; node for OH1v4_MSE) and SWARM_SETUP §0c (standing jobs by forks, debt_check). None changes what a code audit checks. Tree diff 257b823929b26e54ed81652b124f3aa139475a1e..f15cb84c54181d4f809527de8357b095662128cf touches only bench/a1late.py and bench/run_a1late.sh (P7 rev 5.1). The file closure of this task's RUN commands, computed with gate_check's own import_state rules (entries plus the bench files they import or name, comments excluded), contains neither file, so every file this task runs is byte-identical to the one signed at 257b8239. Contract md5 and the RUN-line set are unchanged; this section only moves the binding to the new tree.

QUOTE: bs_optimizer/bench/sweepM.sh | PIN_REPRO="0.02 0.08 5 1.2187"        # contract rev 7.1, Decision "Reproduction check" (RUNS.md P6_aux_ce, seed 5)

RUN: P6_smoke_ce | SMOKE=1 M_OUT=$SCRATCH/hn_logs/bso_P6_muon/smoke_ce ./sweepM.sh sweep ce
RUN: P6_sweep_ce | ./sweepM.sh sweep ce
RUN: P6_sweep_mse | ./sweepM.sh sweep mse
RUN: P6_aux_ce | M_LRM=0.02 M_BASE=$SCRATCH/hn_logs/bso_P6_muon/sweep_ce ./sweepM.sh auxcheck ce
RUN: P6_aux_mse | M_LRM=0.02 M_BASE=$SCRATCH/hn_logs/bso_P6_muon/sweep_mse ./sweepM.sh auxcheck mse
RUN: P6_eq_ce | M_R="0.01 0.02 0.04" M_AUX=0.02 ./sweepM.sh eqflop ce
RUN: P6_eq_mse | M_R="0.01 0.02 0.04" M_AUX=0.01 ./sweepM.sh eqflop mse

BENCH_TREE: f15cb84c54181d4f809527de8357b095662128cf
CODE: PASS
SIGN gate=P6 role=code rule=CODE verdict=PASS by=code_auditor:cam contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 bench_tree=f15cb84c54181d4f809527de8357b095662128cf runs=cc43f3d78ff3a22201224ef1a4d638f0 items=R-H1,R-H1b

## Step B RUN lines (code auditor cam fork, 2026-11-30, COORD term 2, owner-approved urgent brief)
RULES_AT: 1919c28 HEAD: c8865f0 FRAME_DIFF: read
Frame diff since 1919c28 read (CHARTER appendix node approvals, "Structural vs wording vs code", "Approval before the node", "Smokes on the login node"; SWARM_SETUP §0c and the matching sections). Nothing in it changes this code or these lines.

Step A evidence (read from the runs' own outputs, not from the brief). Both reproduction checks passed: `$SCRATCH/hn_logs/node/P6_agrepro_ce.log` L62 "REPRODUCTION PASS: ce lr_M 0.02 aux 0.08 seed 5 K 600: rerun 1.2187, cited 1.2187 ... contract 1.2187" and `P6_agrepro_mse.log` L62 "REPRODUCTION PASS: mse lr_M 0.02 aux 0.04 seed 5 K 600: rerun 3.5741 ... contract 3.5741". Step A: `P6_auxgrid_ce.log` L62 and `$SCRATCH/hn_logs/bso_P6_muon/auxgrid_ce/completion.txt` L1 "BEST AUX RATE 0.16 INSIDE the range (lr_M 0.02): next is step B, the lr_M re-sweep at aux 0.16"; `P6_auxgrid_mse.log` L62 and `auxgrid_mse/completion.txt` L1 "BEST AUX RATE 0.08 INSIDE the range (lr_M 0.02): next is step B, the lr_M re-sweep at aux 0.08". Neither summary.txt contains INVESTIGATE; both print "best aux not preliminary (no neighbour within 1 paired SE)". md5 of `auxgrid_ce/summary.txt` = 9022ff19f91a35e9468c624cf9cf10ba, of `auxgrid_mse/summary.txt` = 1b011cad81d6451e9e3053288c1403dd (computed now; the lrgrid mode re-verifies each against the md5 the run's own provenance recorded, via sweepM_summary.py reuseaux, and stepok checks the completion prefix "BEST AUX RATE <M_AUX> INSIDE the range", sweepM.sh:264).

Values traced. Contract rev 7.1 (md5 d4ff631f83d03ab74f47189bc7ed56d9 = P6_active CONTRACT) step B: "Step B (lr_M re-sweep) at step A's aux rate: lr_M ∈ {0.005, 0.01, 0.02, 0.04, 0.08}, 3 seeds (lr_M 0.02 reused from A), same edge rule." In the installed sweepM.sh (a941ccfc): the grid is fixed in code (sweepM.sh:139, `R=$(normr 0.005 0.01 0.02 0.04 0.08)`; M_R refused at :130), seeds 5, 6, 7 and K = 600 fixed (:153, :160), the reuse list defaults to the contract's directories with their md5s (:147–148, the sweep and auxcheck runs named in the contract's reuse rule) plus M_STEPA, so lr_M 0.02 at the step-A aux rate is cited at 3 seeds and not rerun; the edge rule is the code's (:375–398). So each RUN line carries only M_AUX (step A's best aux rate: CE 0.16, MSE 0.08, from the completion lines above) and M_STEPA (step A's directory @ md5 of its summary.txt), the template of the worker's TRACE §13 (code_bc/TRACE.md L136–137) with the placeholders filled. Gate shape: `cmd_shape` returns no problem for either; the only refusals are listed below.

Step C (P6_settle_ce, P6_settle_mse) NOT written: the settle mode needs M_LRM = step B's best lr_M and M_STEPB = step B's directory @ md5 of its summary.txt (sweepM.sh:141–144). Both are values of step B's output, not a rule the code applies, so per the owner's "Approval before the node" ("a dependency is a rule the code applies, never values signed mid-session") they cannot be signed before step B ends. Making step C rule-driven (settle reading M_STEPB's own completion line for lr_M) is a code change for a later round.

Gate check now (`gate_check.py P6 <label> --cmdstr`, 2026-11-30): refusals only (a) the active note lacks these two lines (the active master must hold the same 14-line RUN set and re-sign R-H00 with the runs= below); (b) no `SCORED: P6_auxgrid_mse | ...` line in P6_theory.md (theory master, before any P6 run); (c) bs_optimizer/knowledge/RUNS.md has uncommitted edits in the working tree (rows for every finished P6 run, including P6_auxgrid_mse, are present at HEAD); and this note uncommitted. No shape, environment, import, tree or pin refusal. Recommended (active master's R-H10): a login-node CPU smoke of lrgrid (TRACE §13's P6_lrsmoke_ce shape) is not in this set, since the brief named only the two real lines.
QUOTE: bs_optimizer/bench/sweepM.sh | R=$(normr 0.005 0.01 0.02 0.04 0.08); STEPS=$STEPA         # the contract's lr_M grid (rev 7.1 step B)
RUN: P6_lrgrid_ce | M_AUX=0.16 M_STEPA=$SCRATCH/hn_logs/bso_P6_muon/auxgrid_ce@9022ff19f91a35e9468c624cf9cf10ba ./sweepM.sh lrgrid ce
RUN: P6_lrgrid_mse | M_AUX=0.08 M_STEPA=$SCRATCH/hn_logs/bso_P6_muon/auxgrid_mse@1b011cad81d6451e9e3053288c1403dd ./sweepM.sh lrgrid mse
The RUN set of this note is now 14 lines (the 12 above, still counted, plus these 2); runs= below is over all 14. The withdrawn P6_eq_* lines are among them and are never queued (coordinator's record).
BENCH_TREE: f15cb84c54181d4f809527de8357b095662128cf
CODE: PASS
SIGN gate=P6 role=code rule=CODE verdict=PASS by=code_auditor:cam contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 bench_tree=f15cb84c54181d4f809527de8357b095662128cf runs=2e275a96cfff5f4b86f8fb201a2723db items=R-H1,R-H1b

## Code auditor (code_auditor:cam, fork of the calibrated code master), 2026-11-30: P6 step C RUN lines (settle, round 1)
RULES_AT: 1919c28 HEAD: 24f6348 FRAME_DIFF: read

Brief (COORD term 2): step B ended; write the step C lines. Frame diff 1919c28..HEAD read (CHARTER appendix "Structural vs wording vs code", "Approval before the node"; SWARM_SETUP §0c and the lane-plan rule); nothing in it changes these lines.

Step-B evidence, read from the outputs themselves (not from the brief):
- done.txt L147–L150: P6_lrgrid_mse and P6_lrgrid_ce exit=0, gate=P6 (via=runq and the lane lines), host nid001989. They are the signed RUN lines P6_lrgrid_ce / P6_lrgrid_mse (this note, the previous section; P6_active L424–L425).
- node/P6_lrgrid_ce.log L62: "SWEEPM OK (lrgrid ce, K=600): BEST LR_M 0.04 INSIDE the range (aux 0.16): next is step C, the check at the pair (lr_M 0.04, aux 0.16)"; node/P6_lrgrid_mse.log L62: the same with aux 0.08. Both logs: REPRO OK (1.3642 on nid001989); "replays: 0 of 0 diverged runs replayed".
- bso_P6_muon/lrgrid_ce/completion.txt and lrgrid_mse/completion.txt start "BEST LR_M 0.04 INSIDE the range (aux 0.16)" / "(aux 0.08)", which is exactly the prefix stepok requires for M_STEPB (sweepM.sh:274). Provenance first lines: "mode lrgrid loss ce K 600" / "mode lrgrid loss mse K 600"; no "DEBUG RUN" line (stepok, :266).
- summary.txt: lr_M 0.04 cell at 3 seeds, CE mean 1.1957 (1.2038, 1.1899, 1.1934), MSE mean 2.5458 (2.6551, 2.4973, 2.4851), both "[new]"; "best lr_M not preliminary (no neighbour within 1 paired SE)"; no nan, inf, INVESTIGATE, FAIL or divergence in either summary. So the base cell (0.04, aux) is cited at 3 seeds through M_STEPB, as settle requires (:400–401).
- md5s computed here: lrgrid_ce/summary.txt 776b643ddcbbe90d99138156248dfab1; lrgrid_mse/summary.txt 3aae2725a133285ab22d6e5e99ac9aa0; auxgrid_ce/summary.txt 9022ff19f91a35e9468c624cf9cf10ba and auxgrid_mse/summary.txt 1b011cad81d6451e9e3053288c1403dd (equal to the M_STEPA values already signed in the step-B lines).

Each value of the two lines, traced:
- mode settle, loss ce / mse: contract rev 7.1 (d4ff631f…) L20, step C "aux x0.5 and x2 at the pair"; sweepM.sh:49–58.
- M_ROUND=1: round 1 cites no settle run (sweepM.sh:279; there is no bso_P6_muon/settle_* directory); round 2 only after a "PAIR NOT SETTLED (round 1" result (:280–281).
- M_LRM=0.04: step B's best lr_M (completion lines above), checked again by stepok against M_STEPB's completion prefix (:274).
- M_AUX=0.16 (CE) / 0.08 (MSE): step A's best aux rates, already signed in the step-B lines; checked by stepok on M_STEPA (:271) and by step B's completion "(aux 0.16)" / "(aux 0.08)".
- M_STEPA / M_STEPB = DIR@md5 of DIR/summary.txt: the md5s above; sweepM_summary.py reuse verifies every cited directory's summary.txt md5 against the stated one and every result json against its own provenance record (sweepM.sh:25–27, :258), and aborts on a mismatch (:259, exit 3).
- No M_REUSE and no M_OUT: the defaults (the contract's reuse list as auxgrid; OUT bso_P6_muon/settle_<L>), exactly as the worker's template (TRACE §10 L139–L140, code_bc/TRACE.md); the settle decision is the installed auxcheck rule (sweepM_summary.py aux; TRACE L59, L83), not a value in the line.
- Shape: the template's exact shape with the placeholders <lB>, <aA>, <mA>, <mB> filled. No smoke line was asked for (P6_stsmoke_ce, TRACE L138, is not written).
gate_check P6 <label> --cmdstr on both lines: command shape, env words, imports, bench tree f15cb84c and pins pass; the only refusals are the expected ones: the active note lacks these two lines, P6_lrgrid_ce and P6_lrgrid_mse have no SCORED line (theory) and no RUNS.md row (knowledge), and knowledge/RUNS.md differs from HEAD (uncommitted edits).
The active master must hold the same RUN-line set in P6_active.md (these two added) and re-sign R-H00 with the runs= below.

QUOTE: bs_optimizer/bench/sweepM.sh | aux (the auxcheck rule): settled iff neither is lower by more than 2 paired SE.
DECISION: the rate pair per loss at which stage 3 places Muon's step (fact MF3, superseding MF1), and MF2's side-by-side equal-flop numbers at that pair.
RUN: P6_settle_ce | M_ROUND=1 M_LRM=0.04 M_AUX=0.16 M_STEPA=$SCRATCH/hn_logs/bso_P6_muon/auxgrid_ce@9022ff19f91a35e9468c624cf9cf10ba M_STEPB=$SCRATCH/hn_logs/bso_P6_muon/lrgrid_ce@776b643ddcbbe90d99138156248dfab1 ./sweepM.sh settle ce
RUN: P6_settle_mse | M_ROUND=1 M_LRM=0.04 M_AUX=0.08 M_STEPA=$SCRATCH/hn_logs/bso_P6_muon/auxgrid_mse@1b011cad81d6451e9e3053288c1403dd M_STEPB=$SCRATCH/hn_logs/bso_P6_muon/lrgrid_mse@3aae2725a133285ab22d6e5e99ac9aa0 ./sweepM.sh settle mse
BENCH_TREE: f15cb84c54181d4f809527de8357b095662128cf
CODE: PASS
SIGN gate=P6 role=code rule=CODE verdict=PASS by=code_auditor:cam contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 bench_tree=f15cb84c54181d4f809527de8357b095662128cf runs=c871c570b14f25b545a733351d084010 items=R-H1,R-H1b

## 2026-11-30 ~16:0x — code auditor (cam fork): P6 MF2 eqflop RUN lines at the settled pairs (COORD term 2 brief, owner-approved node use)
RULES_AT: 1919c28 HEAD: 914c5f6 FRAME_DIFF: read
Frame diff 1919c28..HEAD read: CHARTER appendix additions (node approvals 62316800 / OH1v4_MSE / P6+P7, R is not the focus, Structural vs wording vs code, Approval before the node, smokes on the login node, GPU time only for work that fills it, the coordinator creates the masters) and SWARM_SETUP §0c and its bullets; none changes what a code note must check for an eqflop RUN line.
Step C evidence (read from the outputs, not from the brief): node/done.txt has P6_settle_ce exit=0 (runq pid 1658849, gate=P6, 23:35:58-23:37:38Z) and P6_settle_mse exit=0 (runq pid 1659591, gate=P6); bso_P6_muon/settle_ce/completion.txt line 1 "PAIR SETTLED (lr_M 0.04, aux 0.16; round 1): neither aux x0.5 nor x2 is lower by more than 2 paired SE; MF2 at this pair needs its own eqflop RUN lines" (summary.txt md5 5ce0f6fa6b4e1085ae48a6e9484b3560), settle_mse "PAIR SETTLED (lr_M 0.04, aux 0.08; round 1)" (summary.txt md5 26d08e90213c7f7373a5f48e071c8fec); no nan/inf/INVESTIGATE/FAIL in either summary. Step B behind them: lrgrid_ce summary 776b643d... "BEST LR_M 0.04 INSIDE the range (aux 0.16)", lr_M rows 0.005, 0.01, 0.02 (cited), 0.04, 0.08 (lines 9-13); lrgrid_mse summary 3aae2725... "BEST LR_M 0.04 INSIDE the range (aux 0.08)". Both pairs settled in round 1, so the contract's MF2 branch applies (rev 7.1 Decision, "MF2: only at a settled pair").
Values traced:
- Mode eqflop: contract rev 7.1 (d4ff631f...) Decision "MF2: only at a settled pair: equal-flop runs as rev 6.1 (tuned lr_M and both neighbours × 3 seeds × 2 losses, K_M 723, aux at the settled rate)". Installed sweepM.sh (a941ccfc) mode eqflop, header lines 21-22 and case branch lines 94-106.
- M_R="0.02 0.04 0.08": the tuned lr_M 0.04 (step B, both losses) and its two neighbours on the contract's lr_M grid {0.005, 0.01, 0.02, 0.04, 0.08} (Decision "Step B"); 0.08 was run in step B (not an extension), so both neighbours are grid points. Seeds 5, 6, 7 are fixed inside runset (as every other mode), not a RUN-line value.
- M_AUX: CE 0.16, MSE 0.08, the settled aux rates (settle completion lines above).
- K_M 723: not a RUN-line value. The code computes K_M by rule, round(F1c SOAP's logged 600-step flops / Muon's step flops), from $REF/ce_s5.json with an assert on F (sweepM.sh lines 95-104), and aborts unless the result is 723 outside M_DEBUG (line 106: "ABORT: K_M computed ... the contract's computation gives 723"). So the line cannot contradict the contract's K_M.
- Output: default M_OUT $SCRATCH/hn_logs/bso_P6_muon/eqflop_<L> (line 63: must be new or empty); neither eqflop_ce nor eqflop_mse exists (directory listing 2026-11-30), so no earlier run is overwritten. The withdrawn P6_eq_ce/P6_eq_mse lines (aux 0.02/0.01, lr_M 0.01-0.04) are NOT reused; the new labels are P6_mf2_ce / P6_mf2_mse. If the coordinator ever queued a P6_eq_* line it would write into the same default eqflop_<L> directory and make the MF2 line abort (new-or-empty rule): one more reason never to queue them.
- Gate checks (gate_check's own functions, bench tree f15cb84c...): bench_state [] , external_state [], parse_cmd/strip_env -> ['M_R=0.02 0.04 0.08', 'M_AUX=0.16', './sweepM.sh', 'eqflop', 'ce'] and the mse analogue, cmd_shape [] , import_state [] for both. The command-line gate_check refused only because P6_theory.md has uncommitted edits (returns before the run checks); also knowledge/RUNS.md is uncommitted. SCORED lines and RUNS rows exist at HEAD for every finished P6 run up to P6_settle_ce/mse.
- Wall (for the lane plan): step B ran 12 new 600-step cells in about 3 min per loss (done.txt 23:29:25-23:32:28Z), about 15 s per cell; MF2 is 9 cells of 723 steps per loss, about 9 x 18 s, so about 3 min per line plus check overhead; allow 5 min.
QUOTE: bs_optimizer/bench/sweepM.sh | if [ -z "${M_DEBUG:-}" ] && [ "$K" != 723 ]; then echo "ABORT: K_M computed '$K', the contract's computation gives 723"; exit 2; fi ;;
DECISION: the rate pair per loss at which stage 3 places Muon's step (fact MF3, superseding MF1), and MF2's side-by-side equal-flop numbers at that pair.
RUN: P6_mf2_ce | M_R="0.02 0.04 0.08" M_AUX=0.16 ./sweepM.sh eqflop ce
RUN: P6_mf2_mse | M_R="0.02 0.04 0.08" M_AUX=0.08 ./sweepM.sh eqflop mse
The active note (P6_active.md) must hold exactly this RUN-line set (18 lines) and its R-H00 SIGN must carry the same runs= as below.
BENCH_TREE: f15cb84c54181d4f809527de8357b095662128cf
CODE: PASS
SIGN gate=P6 role=code rule=CODE verdict=PASS by=code_auditor:cam contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 bench_tree=f15cb84c54181d4f809527de8357b095662128cf runs=34f56a7c73729960fbae7a01891a9d82 items=R-H1,R-H1b

## Re-sign at bench tree a8d76970 after the MSEgap install (code_auditor:cam fork, 2026-11-30)
RULES_AT: 1919c28 HEAD: 6e70ddf FRAME_DIFF: read
Frame diff since 1919c28 read (CHARTER appendix 2026-11-30 node, staging, R-not-the-focus, structural/wording/code, approval-before-node, smokes-on-login, GPU-fill, masters, do-not-optimize-for-one-problem entries; SWARM_SETUP 0c housekeeping and the run-plan rules); none changes what a code signature binds under the installed gate v5.1. Commit 7195553 installed MSEgap's code; the tree diff f15cb84c..a8d76970 touches only oh1.py, run_oh1.sh, mse_gap_onestep.py, mse_gap_sched.py, mse_gap_sched_s5.json and mse_gap_sched_s6.json. The file closure of this task's RUN commands (entry sweepM.sh, computed with gate_check's import/name-reference rule over the installed bench) contains none of these files; the textual mentions of oh1.py in a1late.py, tb_split.py and p1_rough.py are comments (flop-convention citations), not imports. Contract md5 and RUN lines are unchanged since the last CODE SIGN, so this sign carries that audit to the new tree with only bench_tree changed.
QUOTE: bs_optimizer/bench/sweepM.sh | # same harness (bso.py), seeds 5 6 7, pool, held-out set, end/floor, repro gate, clean-tree check, per-process timeout and
BENCH_TREE: a8d7697095071958036aa54d894c582c66a1a51c
CODE: PASS
SIGN gate=P6 role=code rule=CODE verdict=PASS by=code_auditor:cam contract_md5=d4ff631f83d03ab74f47189bc7ed56d9 bench_tree=a8d7697095071958036aa54d894c582c66a1a51c runs=34f56a7c73729960fbae7a01891a9d82 items=R-H1,R-H1b
