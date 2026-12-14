# BENCH2 — code audit of the staged harness (code auditor cam, fork; 2026-11-30)
RULES_AT: 1919c28 HEAD: 59a10df FRAME_DIFF: read (CHARTER appendix 2026-11-30 additions incl. L402 code needs only the code auditor, L404 approval before the node, L415 login-GPU class, L421 mechanical lines, "Where code runs"; SWARM_SETUP §0c; none changes this audit's items)

Scope: staged at $SCRATCH/hn_logs/held/BENCH2/code/ — bench/bench2.py 1fad8c5264af6b3a2469ba64dcc2fb2b, bench/sweepB2.sh 8533845775290932674173fff81e4733, bench/sweepB2_pool.py bcf756b09e20d4e0896223b10af8ae7d, bench/check_repro_b2.sh bc7dff1cdabc5565698640420cb1a764 (MD5SUMS verified; TRACE.md 5a418d48…). Smokes read: smoke_final/ (run_smokes.out, selftest.txt, pool_dyn*, nonfinite_dyn, stoptest_dyn, timing_dyn); smoke/ ignored (superseded md5s). Contract: active/inbox/2026-11-30_1614_active-admin_BENCH2-multi-problem-rev2.md (file md5 518fcac2…, signed 638d3571 with the coordinator's CARRY lines in BENCH2_active.md L75–76); spec 57a2c52c…; rulings rev 2 c86f462b… (active ROW PASS, BENCH2_active.md L118). Owner rule CHARTER L402: code implementing a signed method needs only the code auditor; R-H1b (theory-to-code trace) is done here.
Decision text of the task: the tuned reference settings (SOAP, Adam, Muon with its aux rate) each problem's later comparisons use

## (1) TRACE §6 open choices
- END = held-out at K (TRACE §6.2): decided by the contract for P-cls (rev2 L13 "held-out CE at K and accuracy"); L14/L15 name the same metric for P-lm/P-dyn with K = 1000 fixed (L16). bench2.py L443 `end = hend` at k = K. PASS. (Not F1c's last-3 mean; the contract does not ask for it; disclosed in TRACE.)
- Tied embedding init 1/√D (§6.4; bench2.py L193): contract and rulings silent; disclosed in the docstring and TRACE; identical for every optimizer (init(SEED) has no optimizer input, L380); a problem-definition constant held equal across arms, so decision (c)'s comparison does not depend on it (R-H6 interim, disclosed). PASS; the facts filed from it must carry the label "P-lm init: tied table N(0,1/D), pos 0.5·N(0,1/D)".
- ≥2-of-3 neighbour rule as a label (§6.7; sweepB2_pool.py L134–157): contract L6 states it as the *precision* decision (c) needs ("tuned rate to one grid step (each neighbour worse at ≥2 of 3 seeds, paired …) … may be labelled preliminary under the same rule and get more seeds where the spread is large"); L29's *rule* is the edge rule ("if the paired-best rate is at an edge, run the next rate out"). The code runs the edge rule (best by mean = best by paired mean difference) and prints `precision MET / NOT MET`; that is L6's labelling route. PASS. Wording for the facts: NOT MET → "preliminary (precision not met)".
- Muon round-2 aux grid (§6.8; sweepB2_pool.py L163–203): contract L29 "P6's signed step rules A→B→C … each step reading the last one's summary file by code rule". P6's round 2 chose its new aux rates by hand (sweepM.sh header: "The repeat of step A in round 2 is auxgrid with M_LRM = the new pair's lr_M"), which L404 forbids on a node; the code fixes it as a rule: step A at lr_M = step B's best over the same aux grid {1.6e-2…2.56e-1} plus every cited cell at that lr_M (cited cells never rerun, L165–166, L125). Disclosed; the decision's outcome (an interior aux at the new lr_M) does not depend on which grid points are added beyond the edge rule. PASS.
- A non-finite run halts the problem's sweep (§6.9): contract L29 "halt on stop markers (INVESTIGATE, FAIL, non-finite)" decides it. Code: bench2.py L414–438 skips the step, prints `NONFINITE 1 : …`, END `heldout=nan`, exit 3; sweepB2_pool.py L288–289 → stop() writes STOP and completion.txt `FAILED: …` (L258–265), every lane exits 4 on STOP (L310–312), load() also refuses any record with non-finite end (L242–243). A non-finite cell is never read as a tuning result (edge_decide never sees it: the pool halts first). Tested: smoke_final/nonfinite_dyn (rc 3), stoptest_dyn (rc 4, FAILED). PASS. Note for am3 (not a code item): with the reach of #6/#7 (SOAP to 0.192, Adam to 0.128, aux to 2.05) an edge extension that diverges halts the whole problem, as the contract says; P-cls is entire (R = ℝ^P), so a non-finite value there is an overflow/software fault to classify before rerun (CHARTER, divergence rulings); if am3 prefers "a non-finite cell above the paired best counts as worse", that is a STRUCTURAL change of L29's stop rule.

## (2) Shared-pool lane scheduler
- Gate path: each lane is one gated RUN (`./sweepB2.sh <p> <lane>`) started by the runner/login_run through runq with its lane lock and env -i; the cells are subprocesses of that one gated run (sweepB2_pool.py L284), the same pattern as sweepM.sh/sweepA3.sh. No cell is started outside a gated lane; no runq bypass; no pkill (grep: none). PASS.
- Claims: atomic `os.mkdir(<cell>.claim)` (L329–332), owner line "host pid lane time" (L333–334); one cell at a time per lane (L335); records written atomically by bench2 (tmp + os.replace, bench2.py L449–452); a lane label runs once per pool (`set -C` lane file, sweepB2.sh L51–52); a finished or stopped pool is never rerun into (L49–50; tested rejoin rc 2). PASS.
- Dead claimers: a claimed cell with no record and a dead owner on the same host stops the problem (L344–350); a dead owner on another host is not detected and the lanes wait until B2_TALL (110 min) then stop FAIL (L313–315). Fail closed, bounded. PASS (one node per problem session, so all lanes share a host).
- SHOULD (pre-existing in every bash wrapper; noted, not blocking): if runq kills a lane (TERM to its child, runq.sh L138), bash exits but its foreground `timeout … shifter python sweepB2_pool.py` (sweepB2.sh L116) is not signalled and keeps claiming and running cells on that GPU after runq has released the lane lock. Run the pool in its own process group and forward TERM/INT to it (`trap 'kill -TERM -- -$PGID' TERM INT`), so a killed lane leaves no running work.
- Two smoke lanes concurrently shared 66 cells with no duplicate (smoke_final/pool_dyn, selftest "no duplicate requests"). PASS.

## (3) Per-GPU-name repro pins (check_repro_b2.sh)
- Not the gate's check_repro exemption (that is only `check_repro` with check_repro.sh's exact argv, runq.sh L52–63): `./check_repro_b2.sh <p>` runs as an ordinary gated label (b2_<p>_repro), and the sweep lanes keep the installed yardstick gate: sweepB2.sh L94 `./repro_ok.sh "$REPRO_LOG"` (log integrity, host, GPU, md5s, runq START/END) before any lane work. Not weakened. PASS.
- Exactness: the END value is compared as the printed string (`%.6f`, L39, L52): exact to 6 decimals. PASS.
- **FAIL (fix 1): an unpinned device class self-pins and passes, also inside a sweep lane.** L42–48: the first run on a class writes the pin and prints `B2 REPRO PASS`; sweepB2.sh L111–118 then runs the sweep. The classes are per GPU name, so the login A100-PCIE pin (made by the scored b2_<p>_repro RUN) does not cover the node's A100-SXM4: the first node session's lanes pin their own value and proceed, so that session's sweep rests on no prior, scored reproduction value (the lanes only agree with each other). Contract rev2 L28: the check is part of deliverable 1, "all before any node", "pinned after its first run on the device class the runs use (A100)" (rulings #9 and am2 N2: "the A100 device class"). Fix: (a) in a non-debug sweep lane, a missing pin is `REPRO NOT OK: no pin for <problem> on <class>` (exit 1), never PINNED; pinning only in the standalone b2_<p>_repro run, which is scored; and (b) map the class to the device family the contract names (e.g. strip the `-PCIE-*`/`-SXM4-*` suffix so "NVIDIA A100" is one class, and the node lanes compare to the scored login pin; a mismatch stops the lane for INVESTIGATE), or, if am3 keeps per-name classes (W3's first option), state how the A100-SXM4 pin is made and scored before the node session that uses it. The class rule is am3's call; (a) is required either way.
- SHOULD: check_repro_b2.sh accepts YDEV=cpu outside B2_DEBUG and would write a `cpu` pin into the real pin directory (L27, L23); restrict CLASS=cpu to B2_DEBUG.
- Pin files are created once by an atomic hard link and never overwritten (L43–49); the pin line records md5_bench2 and the log. PASS.

## (4) R-H1b: held-out metric and flop count
- Metric (contract L13–15, rulings #3–#5): cls mean CE over the 2000 fixed test images (seed 31002) and accuracy (bench2.py L130–133, L162–169); lm mean next-token CE (nats/token) over 256 fixed windows × 128 targets of test.bin (seed 31021; L183–186, L229–235); dyn mean over 512 held-out pairs (128 per test trajectory, t without replacement from 0…848, seed 31003; L257–262) of per-pair MSE ÷ Var(u_{t+1} − u_t) over the same pairs (L263, L301–304), SE over the 512 pairs printed (rulings #4); s_u = std of u over all train trajectories and frames (L248), lam ↦ (lam − 1)/0.5 (L251), metric s_u-free. Same set every arm and eval. PASS.
- Flops: bso.py's convention (matrix products, 2 per MAC, F = one forward). F_FWD: cls 128 × 20 669 440 = 2.646e9 (L152; recounted: conv MACs 32·3·9·1024 + 64·32·9·256 + 128·64·9·64 + 128·100), lm (NB(24D² + 4TD) + 2DV)·B·T = bso.F_TOK form with O = V (L219; bso.py L53–54), dyn B·1024·2·5·Σc_in·c_out (L290). Per step: Adam 3F; Muon 3F + Σ 5(4m²n + 2m³) on the orthogonalised matrix (= bso.ns_flops, L324–327, L371); SOAP 3F + 4·Σ rot + refresh (10 d³ at k = 1, 4 d³ every 10 steps) per preconditioned side, equal to bso.rot_flops/refresh for 2-D shapes and generalised per soap.py (1-D not preconditioned, sides > 10000 not, 4-D on all sides) (L308–321, L345–352). One method for every arm (R-H4). Schedule `rate·(1 − (k−1)/K)` on every group = bso.py L401/L427. PASS.
- **Fix 2 (R-H1, stand-in named): the omitted SOAP factor update is not labelled in the outputs.** bench2.py's docstring L35–37 and SETTINGS (L385–388) say "elementwise optimizer arithmetic and evaluations are not counted" but not that SOAP's per-step factor update (one tensordot per preconditioned side, soap.py update_preconditioner, ≈ +25% of the rotation term) and the first-step basis initialisation are omitted. bso.py does not label it either (bso.py L419, L525 say only "elementwise … and evaluation not counted"), so "as bso.py does" gives no label to copy. Print it in SETTINGS for SOAP and on the summary F/step line, e.g. "[convention as bso.py: SOAP factor-update flops (≈2·d·N per side per step) not counted; first step counted as a full step]", with its size per problem (TRACE §5 gives it). Required because these F/step numbers feed later per-flop comparisons (rev2 L28 (iii)).

## (5) Root-test ρ̂_K check — for the active master (am3)
Contract rev2 L23 calls it a "harness check" (P-cls: ρ̂_K should grow with K, R = ℝ^P by Theorem 1.3; P-lm/P-dyn root-test estimate, labelled); spec §2 L18 lists it; deliverables 1–2 (L28–29) do not, and no decision of BENCH2 reads it (decision (c) is tuned rates; CHARTER L401). It is not implemented (TRACE §6.1). Not a code FAIL. am3 to keep or drop: keep → bench2 needs a Taylor-series forward of each new model (nested jvp of bench2's fwd along a direction, as bench/series.py does for the yardstick) and bench/rootR.py's estimator at one saved state (YSAVE), printing ρ̂_K at K = 8/16/24 labelled "[truncation: finite K] root-test estimate"; it fits deliverable 3's code. Drop → a CARRIED/wording line in the contract (L23).

## Also checked
- Published optimizers unmodified from pinned paths: soap.py and muon.py md5-checked before import (bench2.py L330–335, L342–345, L360–364; muon's import path asserted L364); sweepB2.sh also checks both md5s (L89–91); torch Adam in-image, adam.py md5 printed (L356–359). SOAP constructed with F1c's betas (0.9, 0.95), wd 0, pf 10, asserted from opt.defaults (L345–348) and printed (active CARRY (1) / W1 code-audit item: PASS); Adam (0.9, 0.999), eps 1e-8, wd 0; Muon momentum 0.95, wd 0, aux betas (0.8, 0.95), eps 1e-10 (L74, L368–375) as MF3. Split per problem as rev2 L19 (P-cls c2, c3 → Muon, flattened by muon.py L37; P-lm the 24 block matrices → Muon, tied emb, pos, biases → aux; P-dyn k2–k4 stored 2-D → Muon), asserted L367. PASS.
- YDEV pin: bench2.py L57–59 exits unless YDEV equals the device in use; pool refuses without YDEV (L471–473). PASS.
- Provenance: START/END prov blocks with commit, `git status --porcelain` of bench (non-debug abort if dirty, L93), md5s of all four files, soap/muon/adam, data files (train.bin size + mtime), PROVENANCE UNCHANGED/CHANGED (L55–79, L121–124); cell records carry code_md5 and are refused if bench2.py changed (pool L239). PASS.
- Step chain: the pass markers `B2 SWEEP DONE <p> L<n>`, `B2 TIMING DONE <p>` are printed only after rc = 0 and PROVENANCE UNCHANGED (sweepB2.sh L121–127); `B2 REPRO PASS` only after OK/PINNED (check_repro_b2.sh L46–54; see fix 1). No advance on a pass marker from a failed step. PASS.
- Gate compatibility (scratch clone with the four files committed, installed gate_check.py functions): bench_state clean, external pins clean, cmd_shape and import_state empty for `./check_repro_b2.sh cls`, `./sweepB2.sh cls timing`, `./sweepB2.sh lm 3`, `./sweepB2.sh dyn 1`; bench2.py's sys.path lines (L343, L362 via MUON_DIR L70) resolve to the pinned EXTERNAL.json dirs. Under the installed v5.1, PLAN/PASSMARK lines are not read (queue with `after=`); RUN lines with fixed values only. PASS.
- Not to install: smoke/, stopmark_check.py, bench/__pycache__/ in the staging dir.
- WORDING (TRACE, not code): TRACE's "spec L<n>" numbers (L66–L98) do not match the 37-line spec 57a2c52c (e.g. the ρ̂_K check is spec L18); fix the citations in the RUN note.

USES: bench2.py sweepB2.sh sweepB2_pool.py check_repro_b2.sh repro_ok.sh

RUN lines: not written as column-0 RUN lines yet (fix 1 changes check_repro_b2.sh, hence its md5 and the tree). Proposed set (TRACE §8), to be written after the fixed files are re-staged and delta-checked: b2_cls_repro, b2_cls_timing, b2_lm_repro, b2_lm_timing, b2_dyn_repro, b2_dyn_timing (login GPU), b2_<cls|lm|dyn>_L1…L4 (node lanes).

QUOTE: bs_optimizer/bench/repro_ok.sh | # Exit 0 and print "REPRO OK (1.3642 on <host>, newer than the last bench commit; log <LOG>)" only if ALL hold

## Required fixes
1. check_repro_b2.sh: in a non-debug sweep lane, a missing pin for the device class is REPRO NOT OK (no self-pin); pins are made only by the scored standalone b2_<p>_repro run. Class mapping (one A100 family class vs per-name with a scored SXM4 pin before its node session) to be ruled by am3 (W3).
2. bench2.py (and the pool's summary F/step line): label the omitted SOAP factor-update flops and the first-step convention, with their size.
Should (not blocking): forward TERM to the pool's process group in sweepB2.sh; restrict the `cpu` pin class to B2_DEBUG; TRACE spec-line citations.

CODE: FAIL
Sign after install (with the USES line, RUN lines and bench_tree), once fixes 1–2 are re-staged and delta-checked.

## Delta audit, code_v2 (code_auditor:cam fork, 2026-11-30)
RULES_AT: 1919c28 HEAD: 80b8546 FRAME_DIFF: read (CHARTER appendix 2026-11-30 additions and SWARM_SETUP §0a–§0c; none changes this delta's items)
Scope: $SCRATCH/hn_logs/held/BENCH2/code_v2/bench/ bench2.py 9a05203152e9ff2c5d3581e470522708, sweepB2.sh c1214aee8e51b5900d33f0710dff715d, sweepB2_pool.py 18abf0b8682c91deb8d1df12eb039202, check_repro_b2.sh 6dbb203fc6551f25c315912e3d67898b (MD5SUMS verified; diffs read against held/BENCH2/code/). Check, not hunt: fixes 1–2 and the TERM should.

Fix 1 (pins), verdict: the refusal is fixed; the pin step needs one more fix (P1 below).
- No pin → refuse: check mode tests the pin file before running anything (check_repro_b2.sh L58–60: "REPRO NOT OK: no pin …", exit 1); every sweep lane runs check mode first (sweepB2.sh L130–131, "check mode: no pin -> REPRO NOT OK") and stops on it (smoke lane_nopin.out: "REPRO NOT OK: no pin for dyn on cpu …", then "B2 FAIL: lane 1 reproduction check did not pass", rc 3). This holds in every lane type (login or node: the class comes from nvidia-smi for the visible GPU, L52–53), under either map (the class, hence the pin file name, depends on the map, L57), for an unknown GPU name (classof sanitises it; no pin file under that name → refuse) and when nvidia-smi gives no name (L54, refuse). The cpu class exists only under B2_DEBUG (L48–49). PASS.
- Pin step (a) never overwrites: refused if the pin exists (L61–63); the write is a hard link of a temp file (L87–94: ln is atomic), and a pin that appears during the run is not overwritten (exit 2). Two lanes racing: the second gets exit 2. PASS (smoke repro_dyn (d)).
- (b) The pin step runs only the fixed 30-step repro line (L81–83: YOPT=soap YLR=0.003 YSEED=5 YK=30), then writes the pin and exits (L86–95); no sweep path is reachable in pin mode, and sweepB2.sh never calls pin mode (only check mode, L130–131). The coordinator's reading is right. PASS.
- (c) Gated: the pin steps are their own RUN lines (TRACE §8: b2_<p>_pin, b2_<p>_pinnode), so runq writes their done.txt rows and the gate requires their SCORED line and RUNS row before BENCH2's next run. PASS. Labelling: the pin step prints "B2 REPRO PIN SET <p> <class> <value> (pin step: the END value of this run …)" but not that it is a self-made first measurement. No independent value exists for these problems (new problems; no knowledge fact). For the knowledge admin: each pin step's RUNS row must say "self-pinned first measurement, <date> <host>/<GPU class>", record the pinned value, and must not be read as a reproduction of anything.
- (d) Storage and tamper: the pin lives at $SCRATCH/hn_logs/bso_B2_repro_pins/<p>_<class>.pin, uncommitted. Its line holds value, class, map, host, date, md5_bench2 and log path, but no GPU UUID. Check mode reads only the first word (L96) and compares; nothing verifies the pin file against the pin step's own run. A later edit to the pin file (value changed to match a drifted run) is undetected, and the check prints only the pin path. This weakens the reproduction check relative to check_repro.sh, whose target is a committed constant ("The comparison is an exact 4-decimal match ON PURPOSE"). Required fix P1 below.
- (e) B2_CLASSMAP: not forbidden by the gate, so a RUN line may set it, visibly; the signers bind it with the line. It cannot merge classes to dodge the refusal, because the class (hence the pin file) is computed under the map in force, and a pin made under one map is never read under the other (L57). A family map with no family pin still refuses. PASS. Should S1: check_repro_b2.sh and sweepB2.sh accept B2_DEBUG (with B2_BENCH = another code directory, and in sweepB2.sh the repro_ok/clean-tree skip) from any caller; refuse B2_DEBUG when GATE or RUNQ_LOCK is set, so no gated run can be a debug run. The signers would see it in a RUN line; it is defence in depth.

Fix 2 (SOAP factor-update flops), verdict: PASS. bench2.py adds factor_update_flops_not_counted (L356–361: one tensordot per preconditioned side, 2dN, stated as 25% of the counted rotation term) and the first-step convention. A SOAP run prints a "SETTINGS flops" line with both, and the label "(SOAP factor update not counted, as bso.py: +x F/step)" is on every flop line: EVAL k=0, every EVAL, END, the pool's CELL END (sweepB2_pool.py L293–295), the pool summary F/step (L379–382) and the TIMING line (sweepB2.sh L126). Cosmetic (TRACE): the TIMING label drops the "+" sign. No change to the counted flops themselves (the diff only adds labels).

Process groups (the should), verdict: PASS. Every child of sweepB2.sh runs under grun (setsid, waited for; L100–115); the TERM/INT trap sends TERM to that group, then KILL after 15 s, and logs it. The pool's cells are subprocess.run without start_new_session (sweepB2_pool.py L284), so they stay in the pool's group. check_repro_b2.sh does the same for its repro run (L70–83). No pkill, no pattern kills; the recorded group only. Smoke term_dyn: the group held 3 processes (timeout, pool, cell), the lane exited rc 143, and 0 processes were left 2 s later. Limit: a SIGKILL to sweepB2.sh itself cannot be trapped and leaves the setsid group running. runq sends TERM (runq.sh L138) and a node srun step is killed by cgroup, so this is an observation, not a fix.

Regressions: the diffs touch only the pin logic, the TERM handling and flop labels; points (1), (2) and (4) of the first audit are otherwise unchanged. Proposed RUN lines (TRACE §8) pass gate_check's parse_cmd/cmd_shape, with the four files counted as bench files, including the B2_CLASSMAP=family variant. Under v5.1 the PLAN/PASSMARK lines are ignored, so queue with after= until v6.

USES: bench2.py sweepB2.sh sweepB2_pool.py check_repro_b2.sh repro_ok.sh check_repro.sh (plus the pinned out-of-repo soap.py d90c23e2 and muon.py 94073fa1 via EXTERNAL.json)
RUN lines: as TRACE §8 (b2_<p>_pin, b2_<p>_repro, b2_<p>_timing, then the lane lines); written as column-0 RUN lines once P1 is staged and the active admin rules on B2_CLASSMAP.
QUOTE: bs_optimizer/bench/check_repro.sh | The comparison is an exact 4-decimal match ON PURPOSE: a last-digit change (another GPU type, nondeterministic kernels)

Required fix:
P1. Tie every check to the pin step's own run. In check mode, read the pin line's log= path and verify that the pin step's repro.log exists, that its END held-out value equals the pin value, and that the provenance.txt next to it holds "B2 REPRO PIN SET <p> <class> <value>"; refuse ("REPRO NOT OK: pin does not match its pin-step log") otherwise. Print the full pin line and the pin file's md5 in every REPRO OK line and provenance, so each check's RUNS row can be compared with the pin step's. Add the GPU UUID to the pin line, and label the pin-step output "self-pinned first measurement".
Should: S1 above (refuse B2_DEBUG under GATE/RUNQ_LOCK); the TIMING "+" sign.

CODE: FAIL
Sign after install (USES line, RUN lines, bench_tree), once P1 is staged and delta-checked.

## Delta audit, code_v3 (code fork, job 20261213-210718_BENCH2_followup_cd14, HEAD e36690b)
Copied from bs_optimizer/active/inbox/2026-12-13_2106_propose-next_code.md, section "Follow-up: delta review done", by job 20261213-210936_BENCH2_followup_a986. md5sum -c MD5SUMS rerun at HEAD 2bcb7f7 (all OK); the review itself was not redone.

This fork did not write code_v3. No GPU, no install, no staged file changed; no SIGN. Folder:
$SCRATCH/hn_logs/held/BENCH2/code_v3/.

Delta verdict on code_v2 -> code_v3: PASS (P1, S1 and the TIMING "+" are fixed; no required fix).

Checked: `md5sum -c MD5SUMS` all OK; check_repro_b2.sh 8b4c934591e17cc3eba6504dd8213d09, sweepB2.sh
8084c13957e8ec94f6329bc32e5a22a1; bench2.py and sweepB2_pool.py identical to code_v2; `bash -n` on both scripts OK;
both diffs read in full; smoke2/run_smokes.sh and run_smokes.out read.

- P1: fixed. Check mode, before any run or directory creation (check_repro_b2.sh L73-L86), requires a one-line pin,
  matching class and classmap, the label, a regular non-link log at log=, its md5 = log_md5=, exactly one END line equal
  to the pin value, and the exact PIN SET line in the pin step's provenance.txt. The pin line and pin md5 are printed
  (L75) and written to provenance (L96); REPRO OK carries the UUID and pin md5 (L125). The pin line has gpu_uuid (L115)
  and the pin step is labelled self-pinned (L118). Smokes 6g, 6h, 6i, 6j refuse as intended (6g: 0 runs made); 6k passes.
- S1: fixed. B2_DEBUG under GATE or RUNQ_LOCK aborts in both scripts before any write (check_repro_b2.sh L46, sweepB2.sh
  debug branch); smokes 6l, 6m rc 2.
- TIMING "+": fixed (smoke2/timing_dyn.out: "+0.0028 F/step").
- Pool: the first smoke attempt ended rc 4 (run_smokes.out 8c, 8d; TRACE §7.8: bench commits during the run); the rerun
  pool_rerun_L1.out and L3.out show REPRO OK and SWEEP DONE, and stopmark_check.py on those, the rerun pin log and the
  timing log finds 0 stop-marker lines.

Non-blocking:
- N1: the check binds value, log md5, class and classmap, not host, date, md5_bench2 or gpu_uuid (smoke 6g2). An edit of
  pin, pin-step log and provenance together passes the script. The pin step's RUNS row should record the pin md5 so a
  later check's printed md5 can be compared with it.
- N2: gpu_uuid is recorded, not compared; with a non-numeric CUDA_VISIBLE_DEVICES it is the first GPU listed (L65).

Not checked: a real GPU UUID or A100 pin, repro_ok.sh and the clean-tree refusal (no GPU); the fit with the bench and
gate at HEAD (the four scripts are not installed in bs_optimizer/bench/; repro_ok.sh is). BENCH2 stays blocked on the
rate grids and B2_CLASSMAP (ASSIGNMENTS E4). The signature is due after install, as the earlier audits say.

CODE: PASS

## Review of held/BENCH2/code_r01 (code fork, job 20261214-025439_BENCH2_code_review_1d30, HEAD 0ab91a8, 2026-12-14)
RULINGS: BEST_STEP §8 (L191) "Anything about more than one step or about the final loss." Obeyed: no code here states a theory result; rates, grids and schedule are design choices.
Scope: held/BENCH2/code_r01/ (MD5SUMS 66d81368c894865d99d4c524966858fa; md5sum -c all OK) against contract active/inbox/2026-12-14_BENCH2.md (md5 05fd625b); no GPU run, nothing installed, no staged file changed.

Changes since code_v3 (CODE: PASS above): bench2.py (9a052031) and sweepB2_pool.py (18abf0b8) are byte-identical; sweepB2.sh (b82345bb) and check_repro_b2.sh (ab552604) add only parent-death signals (re-exec under setpriv --pdeathsig TERM, and the same on every setsid child). Read and correct: the re-exec keeps the PID, so it happens once per script; a child script inherits a different B2_PDEATH and re-execs; the signal is set on the `timeout` process, not on the setuid shifter. It is needed: run_task.py kills with SIGKILL, which runs no trap; smoke_r01/parentkill_v3.out leaves 2-4 processes with the v3 scripts, parentkill.out and parentkill_pin.out leave 0 with r01.

Fit with bench/ and run_task.py at HEAD: PASS. setpriv, setsid, shifter, shifterimg, nvidia-smi, timeout and git resolve under env -i PATH=/usr/bin:/bin; GATE is set and B2_DEBUG is not; REPRO_LOG from check_repro.sh is what sweepB2.sh hands repro_ok.sh, with the same CUDA_VISIBLE_DEVICES=0; the three run commands parse to usages the scripts accept; install targets are new files under bs_optimizer/bench/, none protected, and copy2 keeps the executable bits; bench/__pycache__ is git-ignored. Stated limits (8, 8, 15 min, times 1.5) cover the command only.

R-H1 / R-H1b: no theory object in this stage. bench2.py is the file traced above (metric and flop count); the pool's grids are contract L27's (sweepB2_pool.py L46-L50).

Smokes: smoke_r01 reruns dyn only (cls and lm rest on the earlier smokes of the same bench2.py). Both pool attempts ended rc 4, "PROVENANCE CHANGED", after installs of other tasks into bench/ during the run: the guard working, but no r01 lane ended with its pass marker; lanes are not run specs of this contract. run_smokes.sh step 12 pointed at a missing path; rerun here with code/stopmark_check.py on the pool and timing logs: the only stop-marker lines are those three provenance lines. Not exercised by anyone: any GPU path, an A100 pin, repro_ok.sh acceptance.

Notes (non-blocking):
- N1: b2_timing calls sweepB2.sh three times in about 15 min, and each call checks repro_ok.sh (log newer than the last bench commit) and whole-bench/ provenance. An install of any other task in that window ends the run "B2 FAIL". The scope matches CHARTER's wrapper rule and the other wrappers; the cause is that pipeline.install does not wait for live runs. Coordinator or launcher: hold installs while b2_timing runs.
- N2: check_repro_b2.sh writes md5s of bench2.py and itself but no commit; the b2_pin and b2_repro facts take the commit from the install commit (R-H12).
- N3: the first GPU use of torch.use_deterministic_algorithms(True) with these models is b2_pin; an op without a deterministic kernel would raise there and no pin would be written.

QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH2.md | needs_code: the four files of held/BENCH2/code_v3/bench/ are installed into bs_optimizer/bench/ with their executable bits

CODE: PASS
