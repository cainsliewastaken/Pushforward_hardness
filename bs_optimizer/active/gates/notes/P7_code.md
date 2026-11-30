# code audit of P7 (late-phase readout) — code_auditor:code3, 2026-11-30
DECISION: T_avg, K and L for the late-phase design, each by its own rule
Contract: bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev3.md (md5 ecec34f603af61446a84ef417b4a3f8d) and 2026-11-30_P7-ERRATA.md (d94292499c86f2f11e8ac0753d93ba5f).
Staged code: held/P7/code/bs_optimizer/bench/a1late.py 61d646c422d2345a29411984be3eb1c2 and run_a1late.sh c4d2afab36ae153eca3a3cf33870e74b (both new; no existing file modified). I read TRACE.md (N1–N17), run_a1late.sh and the a1late.py parts cited below. The theory admin traces the estimators in parallel; this note covers the machinery and the named items.

## Checked
- **Against G1's staged gate (my clone, G1 stage plus these two files committed in the clone only): PASS.**
  - import_state on run_a1late.sh → a1late.py reports no problem. The soap path line uses `os.environ["SCRATCH"]` and is pinned.
  - `sys.path.insert(1, os.environ.get("YBENCH", HERE))` resolves to the bench, and the gate then forbids `YBENCH=` in a RUN command (correct: a staged-copy override must not reach a gated run).
  - `gate_check.py --repro` is GATE OK with this code present.
  - The RUN shape `YITEM=1 YN=64 YOUT=$SCRATCH/hn_logs/… YCONMD5=ecec34f6… ./run_a1late.sh` passes cmd_shape.
- **GATE in the environment (P1's C1): not present.** run_a1late.sh only records `GATE=${GATE:-unset}`. PASS.
  - Its usage line (line 5) shows `GATE=P7 RUNQ_LOCK=…` before runq. That is fine for a hand runq call, but the signed RUN lines must not contain GATE= or RUNQ_LOCK=.
- **Timeouts vs the 90-min contract: PASS.** Item 1 and item 3 get 30 min each, in parallel on two lanes, then item 2 gets 45 min: 75 min worst case ≤ 90. Each process is killed with TERM then KILL, keeping partial results (exit 124). The contract's estimate is about 55 min.
- **N16, the CPU-only relaxation of the a1s3 P(m) check: acceptable.**
  - On GPU both checks abort as in a1s3_split.py (step rel 1e-4, P(m) rel 1e-3), and so does the pin check.
  - On CPU only the P(m) part becomes a logged flag. That is a smoke-only path, since the pins are GPU/TF32 and the CPU trajectory differs anyway.
  - Condition: a full run must never be on CPU. See the device item below (required with the YDEV pin).
- **N1b, CG on G u = −Pḡ with G applied as Aᵀ(Av): PASS.** In exact arithmetic this gives the CGLS iterates. A CGLS on A u = b would need a b with Aᵀb = ḡ, which a memory gradient does not provide, so CG on the PSD G with the right-hand side cleared of the known null directions (E9) is the meaningful reading.
  - The residuals at 64 and 250 and the removed null share are logged.
  - The projection removes only the known exact null directions, not all of null(G_{k−L}). The residual floor this leaves is logged, not hidden.
- **N1:** a1s3_split.py is not modified; its parts are copied verbatim, so its md5 stays dd0ce4ed. PASS.
- **N3–N13 (choices the contract leaves open):** each is disclosed with a parameter or a label. None makes an estimate the theory's quantity, and none conflicts with BEST_STEP §0–§1 as a design choice.
  - N8 (item 1's cost about 6e13 against the contract's 3.7e13; total about 4.3e14 against 4e14) is within the contract's order but should be stated to the active admin with the node request.
- **N5, a flag for the knowledge admin:** diag.py:79 (F5's code) bias-corrects SOAP's exp_avg with step − 1. a1late.py uses SOAP's own step count. If diag.py is off by one, F5's prior is one correction step off. Only the comparison with F5 is affected.

## Blocking (CODE: FAIL)
- **P7-1. run_a1late.sh keeps the inline repro check** (lines 33–34 and 70–74: newest log by name, a host check on the file name, a grep of the ARM line, an mtime test). It is built on the repo's run_a1s3.sh, and G1's staged run_a1s3.sh replaces exactly that block with the one verifier.
  - Fix: `RO=$(./repro_ok.sh "${REPRO_LOG:-}") || abort "${RO#REPRO NOT OK: }"; echo "$RO" | tee -a "$P"`, as G1's run_a1s3.sh.
  - Keep REPRO_LOG in the provenance inputs.

## Device (N17; same as P1, OH1v4, P6)
- The first smoke ran with login05's GPU visible: yardstick_seq picks cuda when torch sees one.
- **Required here (not only recommended), because N16 relaxes a check on CPU:**
  - a1late.py exits right after `import yardstick_seq` if `YDEV` is set and differs from ys.DEV;
  - run_a1late.sh sets `YDEV=cuda` for every non-smoke run, so a full run can never silently fall back to CPU with relaxed checks;
  - CPU smokes use `env CUDA_VISIBLE_DEVICES= YDEV=cpu shifter …`.
- Include this in the same revision as P7-1.

## md5s covered
61d646c422d2345a29411984be3eb1c2  bs_optimizer/bench/a1late.py (held/P7/code)
c4d2afab36ae153eca3a3cf33870e74b  bs_optimizer/bench/run_a1late.sh (held/P7/code)
Bench tree: not signable until G1 and P7 (fixed) are committed.
CODE: FAIL

## Re-check (code_auditor:code3, 2026-11-30): my findings P7-1, the device item and the diff only
Files: held/P7/code/bs_optimizer/bench/a1late.py 138bbc03fa8ab6357ea661d35fecbcfc, run_a1late.sh b3af7bea90ce6382d48d77b514c04c34.
- **P7-1 fixed.** run_a1late.sh:69 is `RO=$(./repro_ok.sh "${REPRO_LOG:-}") || abort …`. The inline grep and mtime test are gone. repro_ok.sh, gate_check.py, check_repro.sh and runq.sh are in the provenance FILES list.
- **Device fixed (required here because of N16).**
  - a1late.py requires YDEV (line 30) and exits if YDEV ≠ the device picked (lines 42–43; the worker reports rc 1 on CPU with YDEV=cuda).
  - run_a1late.sh:89 forces `YDEV=cuda` for every non-smoke run, and records it. A full run therefore cannot fall back to CPU with the relaxed P(m) check.
  - P1_code.md's import-time limit applies.
- GATE is still only recorded (`${GATE:-unset}`), with no requirement. runq v5.1 now exports it.
- **Install step (required, not a code change):** both staged files are mode 660. The RUN shape `./run_a1late.sh` needs the executable bit. Run `chmod 755 bs_optimizer/bench/run_a1late.sh` before the commit, and check `git ls-files -s` shows 100755. A missed chmod fails closed: runq cannot exec it.
- The theory labels and smoke reruns are the theory admin's and the worker's; not re-audited here.
CODE: PASS

## Signing at the installed tree (code_auditor:code3, 2026-11-30)
Installed at 2dead95: a1late.py 138bbc03…, run_a1late.sh b3af7bea… (100755), on G1's machinery (repro_ok.sh df722110…, runq.sh 94194ea1…, gate_check.py f892bad1…), with --repro OK at this tree. My R-H1 and R-H1b items (the estimators against their definitions and the theory-to-code trace, beside the theory admin's trace) stand as passed above. RUN lines: three smokes at YN=64 (the wrapper sets SMOKE=1 when YN ≤ 64), with the TRACE §5 settings written with commas (a1late.py's ints() accepts commas, so no quoted spaces reach the runner); item 2's smoke reads item 3's smoke results; then items 1 and 3 on two lanes, then item 2 on item 3's results. Each full item checks its own smoke ended with A1LATE OK. YDEV=cuda is forced by run_a1late.sh for non-smoke runs. These lines must be copied verbatim into P7_active.md and the active R-H00 SIGN re-signed with the same runs= value.
BENCH_TREE: c317fda5cf74a287bd9eaab513ca6cb02e1a92d5
RUN: p7_item1_smoke | YITEM=1 YN=64 Y1STATES=500 Y1DELTAS=1 Y1PROBES=5 YOUT=$SCRATCH/hn_logs/bso_P7_item1_smoke YCONMD5=ecec34f603af61446a84ef417b4a3f8d ./run_a1late.sh
RUN: p7_item3_smoke | YITEM=3 YN=64 Y3KS=1,2,4 YOUT=$SCRATCH/hn_logs/bso_P7_item3_smoke YCONMD5=ecec34f603af61446a84ef417b4a3f8d ./run_a1late.sh
RUN: p7_item2_smoke | YITEM=2 YN=64 Y2LAGS=0,10 YK3JSON=$SCRATCH/hn_logs/bso_P7_item3_smoke/out/results.json YOUT=$SCRATCH/hn_logs/bso_P7_item2_smoke YCONMD5=ecec34f603af61446a84ef417b4a3f8d ./run_a1late.sh
RUN: p7_item1 | YITEM=1 YOUT=$SCRATCH/hn_logs/bso_P7_item1 YSMOKE=$SCRATCH/hn_logs/bso_P7_item1_smoke YCONMD5=ecec34f603af61446a84ef417b4a3f8d ./run_a1late.sh
RUN: p7_item3 | YITEM=3 YOUT=$SCRATCH/hn_logs/bso_P7_item3 YSMOKE=$SCRATCH/hn_logs/bso_P7_item3_smoke YCONMD5=ecec34f603af61446a84ef417b4a3f8d ./run_a1late.sh
RUN: p7_item2 | YITEM=2 YK3JSON=$SCRATCH/hn_logs/bso_P7_item3/out/results.json YOUT=$SCRATCH/hn_logs/bso_P7_item2 YSMOKE=$SCRATCH/hn_logs/bso_P7_item2_smoke YCONMD5=ecec34f603af61446a84ef417b4a3f8d ./run_a1late.sh
QUOTE: bs_optimizer/bench/run_a1late.sh | if [ $SMOKE = 0 ]; then export YDEV=cuda; else export YDEV=${YDEV:-cuda}; fi
CODE: PASS
SIGN gate=P7 role=code rule=CODE verdict=PASS by=code_auditor:code3 contract_md5=ecec34f603af61446a84ef417b4a3f8d bench_tree=c317fda5cf74a287bd9eaab513ca6cb02e1a92d5 runs=2e7a39d45061c8e55f921171914bef2f items=R-H1,R-H1b

## Re-sign at the final bench tree (code_auditor:code3, 2026-11-30)
The bench tree moved from c317fda5… to 7b758b789dc514994eb3968d535895816c350ad2 at 58dc4c3, only by P6's install: bso.py (run_muon added; the SOAP, Adam and bso paths and main's arithmetic are unchanged, as audited in P6_code.md), muon_replay.py, sweepM.sh and sweepM_summary.py. No file this task runs or imports changed its behaviour for this task. Its own files are at the md5s I passed, and gate_check.py --repro is OK at 7b758b789dc514994eb3968d535895816c350ad2. The RUN lines above are unchanged, so runs= is unchanged. The R-H1 and R-H1b items stand. bso.py is now 6e264a04… in this task's provenance where it is imported.
BENCH_TREE: 7b758b789dc514994eb3968d535895816c350ad2
CODE: PASS
SIGN gate=P7 role=code rule=CODE verdict=PASS by=code_auditor:code3 contract_md5=ecec34f603af61446a84ef417b4a3f8d bench_tree=7b758b789dc514994eb3968d535895816c350ad2 runs=2e7a39d45061c8e55f921171914bef2f items=R-H1,R-H1b

## Re-sign after the OH1v4_MSE install (code_auditor:cam, fork of the code master, 2026-11-30)
RULES_AT: 1919c28 HEAD: ffc3f65 FRAME_DIFF: read
Frame diff 1919c28..ffc3f65 read: CHARTER appendix adds the node-approval rule for 62316800 and future allocations; SWARM_SETUP adds §0c (standing jobs by housekeeping forks, debt_check.py, ASSIGNMENTS.json). Neither changes this task's code items (R-H1, R-H1b) or its RUN lines.
Install commit 9d2e525 changed exactly two bench files, bench/oh1.py (now e45a02ca) and bench/run_oh1.sh (now 2777ac4c); the gate machinery (gate_check.py, runq.sh, node/runner_v4.sh), repro_ok.sh and check_repro.sh are untouched. Every RUN line of this task enters ./run_a1late.sh. Its bench closure, computed with gate_check.import_state's own rule (python imports plus file names in shell code), is a1late.py, a1late_state.py, a1s1b_red.py, a1s3_split.py, bso.py, check_repro.sh, diag.py, gate_check.py, repro_ok.sh, rootR.py, run_a1late.sh, runq.sh, series.py, stepgap.py, yardstick_seq.py. It contains neither oh1.py nor run_oh1.sh; the only mentions of oh1 in it are two comments in a1late.py (L94 "attention share (oh1.py:57)", L129 "FLOP_RULING ... oh1.py:103-105"), which execute nothing. run_a1late.sh's own provenance list (L35) does not name either changed file. So every file this task runs or imports is byte-identical to the tree 7b758b78 that code_auditor:code3 signed, and the R-H1 and R-H1b items of the earlier sign stand unchanged. The RUN lines are unchanged (runs= recomputed with gate_check.runs_md5 on the active note: 2e7a39d45061c8e55f921171914bef2f); the contract is bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev3.md, md5 ecec34f603af61446a84ef417b4a3f8d (recomputed now). HEAD:bs_optimizer/bench is c5dd2e7ae1cfdddbce01ae0481f64d0255c25aff.
QUOTE: bs_optimizer/bench/run_a1late.sh | FILES="run_a1late.sh repro_ok.sh gate_check.py check_repro.sh a1late.py a1s3_split.py a1late_state.py a1s1b_red.py rootR.py series.py stepgap.py diag.py bso.py yardstick_seq.py runq.sh"
RUN: p7_item1_smoke | YITEM=1 YN=64 Y1STATES=500 Y1DELTAS=1 Y1PROBES=5 YOUT=$SCRATCH/hn_logs/bso_P7_item1_smoke YCONMD5=ecec34f603af61446a84ef417b4a3f8d ./run_a1late.sh
RUN: p7_item3_smoke | YITEM=3 YN=64 Y3KS=1,2,4 YOUT=$SCRATCH/hn_logs/bso_P7_item3_smoke YCONMD5=ecec34f603af61446a84ef417b4a3f8d ./run_a1late.sh
RUN: p7_item2_smoke | YITEM=2 YN=64 Y2LAGS=0,10 YK3JSON=$SCRATCH/hn_logs/bso_P7_item3_smoke/out/results.json YOUT=$SCRATCH/hn_logs/bso_P7_item2_smoke YCONMD5=ecec34f603af61446a84ef417b4a3f8d ./run_a1late.sh
RUN: p7_item1 | YITEM=1 YOUT=$SCRATCH/hn_logs/bso_P7_item1 YSMOKE=$SCRATCH/hn_logs/bso_P7_item1_smoke YCONMD5=ecec34f603af61446a84ef417b4a3f8d ./run_a1late.sh
RUN: p7_item3 | YITEM=3 YOUT=$SCRATCH/hn_logs/bso_P7_item3 YSMOKE=$SCRATCH/hn_logs/bso_P7_item3_smoke YCONMD5=ecec34f603af61446a84ef417b4a3f8d ./run_a1late.sh
RUN: p7_item2 | YITEM=2 YK3JSON=$SCRATCH/hn_logs/bso_P7_item3/out/results.json YOUT=$SCRATCH/hn_logs/bso_P7_item2 YSMOKE=$SCRATCH/hn_logs/bso_P7_item2_smoke YCONMD5=ecec34f603af61446a84ef417b4a3f8d ./run_a1late.sh
BENCH_TREE: c5dd2e7ae1cfdddbce01ae0481f64d0255c25aff
CODE: PASS
SIGN gate=P7 role=code rule=CODE verdict=PASS by=code_auditor:cam contract_md5=ecec34f603af61446a84ef417b4a3f8d bench_tree=c5dd2e7ae1cfdddbce01ae0481f64d0255c25aff runs=2e7a39d45061c8e55f921171914bef2f items=R-H1,R-H1b
