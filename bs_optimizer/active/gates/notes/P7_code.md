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

## Code audit of the staged rev 5.1 code (code_auditor:cam, fork of the code master, 2026-11-30)
RULES_AT: 1919c28 HEAD: 5ed134c FRAME_DIFF: read
Frame diff 1919c28..5ed134c read: CHARTER appendix, the node-approval rules (62316800, future allocations, OH1v4_MSE node); SWARM_SETUP §0c, standing jobs by housekeeping forks, debt_check.py, ASSIGNMENTS.json, "signed work moves at once". No change to BEST_STEP, AUDIT_RUBRIC or WORKER_GUIDE, and none to what a code audit checks.
Scope: covers staged a1late.py b4d53f1f9131366477d7b2d454050f2f and run_a1late.sh 5e833f980ebae6e46a59b44aa76a2ee0 (mode 100755 confirmed with ls -l) in $SCRATCH/hn_logs/held/P7/code_rev5/bs_optimizer/bench/, against the installed a1late.py 138bbc03… and run_a1late.sh b3af7bea… (copies in installed/ have the same md5s). Contract: bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev5.1.md, md5 eb711c5321869b3ab7f76327a2af0af6, which I checked. MD5SUMS checked: every staged and derived file matches, and its five inputs are unchanged (contract, P7_theory.md, stepgap.py 8d397113…, the item-2 and item-3 results.json).
Unchanged code: I compared the ASTs myself. Of 49 function and class definitions (nested ones included; the 41 top-level definitions in the TRACE), all but corner and main are AST-identical, and 8 functions are new: line_refined, cg_r5, h1_check, r_of, ehat_of, item2_rev3_ref, l_rule, item2r5. Module level: the docstring, Y2REV/R5/S2 at L68–72, and the rev 5.1 constants and guard at L112–149 (no side effects; the guard exits only when R5 is set). corner gains `refine=False`; its new lines L580–581 and L597–602 run only under `if refine:`, which only item2r5 passes. So items 1 and 3 and rev 3's item 2 keep their earlier arithmetic; the CPU smokes of items 1 and 3 show the same result keys as the installed code.

R-H1 / R-H1b, the nine items of P7_theory.md, checked against the contract:
1. Solve (contract L24): cg_r5 at a1late.py L1251–1300 solves G u = −b with b = ḡ projected for that G (L1462–1467, make_project, E9), starting from u = 0, so the residual starts at −b. It stops when the recursive relative residual falls below CG_TOL 0.05 (L1279) or at CG_MAX 2000. "Converged" also requires the true residual ‖Gu + b‖/‖b‖ < 0.05 at the final iterate (L1295), which is the contract's own definition (N1). It keeps iterates 64/250/1000 and the final one, and logs the residual every 100 iterations. LAB_SOLVE names it "CG on the normal-equations operator G_{k−L} (= CGLS in exact arithmetic)", as the theory note asked. Same object; PASS.
2. (H1) check: at each kept iterate, Φ₁ = b·u + ½uᵀGu with the solve's own G and b, and |u| (L1287–1293); h1_check is at L1303–1325. On "steady rate" (N3, H1_RATE 0.5, a disclosed constant): the contract already counts every solve that hits 2000 iterations as not resolved (L14), and cg_r5's `converged` is false at the cap. The flag can only fire at the cap, so it never changes whether a (k, L) is resolved, and the decision does not depend on 0.5 (R-H6 PASS). With f1 ≤ 0 the code flags rather than skips, which only adds "not resolved" reasons. PASS.
3. Scoring at the last kept iterate before the final one and at the final iterate; stability 0.04 (L1477–1490, L1529–1535). Each solve uses its own last kept iterate (N7). "Not applicable" when a solve kept none (N4): the move cannot exceed 0.04, so this is the literal reading. PASS.
4. r and the rule: r_of (L1328–1334) gives r = 1 − mean(num)/mean(den), q95(r) = 1 − q05(ratio), and half-width = (q95 − q05)/2. boot_ratio (unchanged; "paired per-sequence bootstrap of mean(num)/mean(den) on the same F rows") resamples num and den with one index set. boot_idx caches one index set per F size (seed SEED_BOOT + n), so every L and both iterates at a k share the same 1000 resamples, as contract L12 requires. Not resolved (L1522–1545) when: the half-width is above 0.10; r moves more than 0.04; u_L's solve is unconverged or flagged; or u_0's solve is (N2). l_rule (L1366–1390): L = the largest resolved lag with q95(r) < 0.2 at cap 32, final iterate; L = 0 qualifies (r ≡ 0); not readable → L = 10; k = 400 has used_for_L False. Each matches contract L11, L14, L25.
   - N2: counting u_0's unconverged solve against every lag is the reading that fits the contract: r(L) is defined against u_0, R-H0b's new label is "residual < 0.05, paired", and CHANGES 2 lists "the solve converged". It can only push a k to the contract's own fallback, L = 10. Disclosed; PASS. The theory admin may confirm the reading in R-H1b.
   - N5 (no resolved L > 0 below 0.2 gives L = 0) follows from "largest grid lag whose q95 is below 0.2", since L = 0 has r ≡ 0. PASS.
5. Line scale: line_refined (L1212–1248) refines the 25-point grid optimum on A with 10 golden-section evaluations in log s between its grid neighbours. The upper end stays ≤ smax = 0.999·ρ̂_cap, and it is not applied at a grid end ("hi" is cap-set and read at the guard). The best of the grid and evaluated points is kept, and the bracket width is logged. corner then rescales into {ρ̂_cap > 1} as before. LAB_SCALE says "[stand-in for the design's scale rule]", as contract L11 does. PASS.
6. ê (ehat_of, L1337–1351): η* = −gb0·u/(uᵀG_k u) and Φ₁(η*u) = η·gb0·u + ½η²·uᵀG_k u. Φ₁(u_0) comes from the L = 0 solve, whose G is G_k and whose b is gb0 = proj_k(ḡ), so gb0 enters both η* and Φ₁, as contract L26 requires. Also: e = ½‖u_L − u_0‖²_{G_k}/(−Φ₁(u_0)); the spread and δ₀ (L1514–1518); (H3) uᵀG_k u > 0 checked; LAB_EHAT labels it "[O3 + O4; Φ₁, R dropped …] diagnostic only, does not set L". ê does not enter l_rule. PASS.
7. Grid: default states "500 550 400" (L72) and lags 0, 5, 10, 30, 100. A non-smoke run exits unless the states, lags, CG constants, NBOOT 1000 and NGS 10 are the contract's, or if θ_150 is in the grid (L138–149). The worker's guards.log shows five refusals, each exiting 1. PASS.
8. Flops: every product goes through Av, which counts rows, so iterations are counted as run; the golden-section rows are added to line_rows. PASS.
9. Labels: LAB_SCALE, LAB_COND (on every rule record and on L_design), LAB_CAPEST (from l_rule, when the chosen L's or L = 0's final cap-32 reading is cap-set), LAB_O "[stand-in: kernel lag L] … never the theory's kernel", and LABEL "1 seed (5), CE only, preliminary and interim". PASS.
Replay check (contract L23): L1414–1427 aborts if |L_D/L_D^item2 − 1| > 1e-6 at item 2's set sizes. The tolerance is relative (L_D ≈ 2.5, so about 2.5e-6 absolute); the contract's "to 1e-6" does not say which, and a GPU replay is bit-exact (the θ_500 pin), so the reading makes no difference. item 2's results.json (md5 3c2cd0b7…, pinned by the wrapper for the full run) holds L0 for k = 400, 500 and 550, so the check is applied at every state of the full run. In the N = 64 smoke it is logged as "not applied (sizes differ)" and the θ_500 pin check stands in; acceptable for a path smoke.
ḡ (N6): rev 3's own e_item / mT_filter / I_K code, unrefined cap-32 corners, compared with item 2's choice (m-K at every k), with a flag if it differs. Stays signed in rev 3. PASS.
N10: the rev 3 readouts not in rev 5.1 are not run; the per-flop figure can be rebuilt from the stored dec_F and iteration counts. PASS.

Timeout and wall time (R-H10 point for the active master am2): run_a1late.sh sets TMIN=60 for item 2 (contract L34, "Timeout 60 min") and runs `timeout --signal=TERM --kill-after=60 60m`; on exit 124 it logs "partial results in out/results.json". A.dump() is called after every (k, L) and every k, so results up to the cut are kept, but the wrapper ends with exit 6 and no A1LATE OK.
- Rate: item 2's own log (bso_P7_item2/item2.log, k = 150) has about 31.6 s between lag corners for 250 CG iterations plus two caps' corners (about 2 s each), so about 0.11 s per G product. The contract's 0.08 s is low.
- Wall: about 26 min at 800 iterations per solve. If all 15 solves hit 2000 iterations: 30,000 products × 0.11 s ≈ 55 min, plus scoring, replay and ḡ ≈ 59 min, against 60 min.
- Verdict: adequate for the decision, not for the full stop condition in the worst case. With the order 500, 550, 400 (N9), the two decision states end within about 41 min even at the cap (19 min margin). A timeout can only cut k = 400, which is reported and not used for L.
- So a worst-case run ends at exit 124/6 with L at 500 and 550 intact and k = 400 partial or missing. It is still a run: it needs its SCORED line and RUNS.md row, and the stop condition's k = 400 report would be incomplete.
- If am2 wants k = 400 guaranteed, the contract's Cost line has to change (e.g. a 75-min timeout and the corrected 0.11 s rate); the code takes TMIN from the wrapper's case line and implements the contract as written. Not a code fault.

Provenance (SWARM_SETUP §2c, charter §9): the wrapper checks the YCONMD5 contract md5 (item 2 is now pinned to rev 5.1, rev 3's md5 is refused, and Y2REV=3 is refused). It also runs:
- the runq lock-owner check;
- the clean scoped tree (bench plus the pinned contract and errata);
- `RO=$(./repro_ok.sh "${REPRO_LOG:-}")`;
- md5s of FILES and INPUTS (now with YI2JSON);
- for the full run, the smoke-tag and YCONMD5 checks, and the YK3JSON (c34ff5b5…) and YI2JSON (3c2cd0b7…) md5 pins.
It pins YDEV=cuda for the full run, and a1late.py L49–50 exits if the device differs. It then runs the import-subset check and the END block with PROVENANCE UNCHANGED, prints A1LATE OK only when the exit codes are 0, and kills nothing by pattern. The worker's CPU smokes ran with `CUDA_VISIBLE_DEVICES= YDEV=cpu` and 2 threads (about 130 s each). PASS.
Gate compatibility: I checked the proposed RUN lines (TRACE §7) with gate_check's own functions at HEAD (parse_cmd, strip_env, cmd_shape, import_state):
- cmd_shape finds no problems;
- the entry is run_a1late.sh;
- import_state finds no problems;
- the only environment variable a bench sys.path line reads is YBENCH, which neither line sets.
`Y2LAGS=0,10` parses (ints splits on commas). The smoke differs from the contract grid only under SMOKE (YN ≤ 64), which the guard allows. PASS. For the record (I don't write RUN lines in this pass), the proposed lines are:
    RUN: p7r5_item2_smoke | YITEM=2 YN=64 Y2STATES=500 Y2LAGS=0,10 YK3JSON=$SCRATCH/hn_logs/bso_P7_item3/out/results.json YI2JSON=$SCRATCH/hn_logs/bso_P7_item2/out/results.json YOUT=$SCRATCH/hn_logs/bso_P7r5_item2_smoke YCONMD5=eb711c5321869b3ab7f76327a2af0af6 ./run_a1late.sh
    RUN: p7r5_item2 | YITEM=2 YK3JSON=$SCRATCH/hn_logs/bso_P7_item3/out/results.json YI2JSON=$SCRATCH/hn_logs/bso_P7_item2/out/results.json YOUT=$SCRATCH/hn_logs/bso_P7r5_item2 YSMOKE=$SCRATCH/hn_logs/bso_P7r5_item2_smoke YCONMD5=eb711c5321869b3ab7f76327a2af0af6 ./run_a1late.sh
R-H0p, the contract as implemented: G_k is "the CE GN stand-in", never the theory's kernel; u_L is labelled a kernel-lag stand-in; the cap is the edge estimate with the 0.999 guard labelled "cap-set (at 0.999 rho_hat_32)"; ACC7 says the 24→32 change is a self-consistency spread, not an error bound; ê is labelled outside ρ̂₃₂ and not used for L; everything is one step, one seed, preliminary. Nothing about more than one step is called theory. PASS.
Observations, not faults:
(a) If Δ_F(u_0) on F is near 0, the ratio and r blow up. Item 2 has dec_F(u_0) > 0 at every late k, and check_finite runs at the end.
(b) At full size, (H1) for ḡ ∈ range(G_D) is the theory admin's R-H1b point. The worker's N = 16 smokes violate it by construction, so they test the code paths, not the readings.
QUOTE: bs_optimizer/bench/a1late.py | paired per-sequence bootstrap of mean(num)/mean(den) on the same F rows
After install, this note gets BENCH_TREE and a SIGN with runs=, once the active note holds the rev 5.1 RUN lines. Install: copy both files, keep run_a1late.sh at 100755 (`git ls-files -s`), commit, then check_repro.
CODE: PASS

## Code auditor (cam fork), 2026-11-30: rev 5.1 installed (4a2bc98), RUN lines and CODE SIGN at bench tree f15cb84c
RULES_AT: 1919c28 HEAD: bb21a57 FRAME_DIFF: read
Frame diff 1919c28..bb21a57 read: CHARTER appendix (node approvals: every new allocation needs the owner's yes; signed work moves at once; the OH1v4_MSE node) and SWARM_SETUP §0c (standing jobs by housekeeping forks, debt_check.py, ASSIGNMENTS.json). No change to BEST_STEP, AUDIT_RUBRIC or WORKER_GUIDE, and none to what a code audit checks.

Install check. bs_optimizer/bench/a1late.py (md5 b4d53f1f9131366477d7b2d454050f2f) and bs_optimizer/bench/run_a1late.sh (md5 5e833f980ebae6e46a59b44aa76a2ee0) are byte-identical (cmp) to the staged files this role passed above ($SCRATCH/hn_logs/held/P7/code_rev5/bs_optimizer/bench/, MD5SUMS there); run_a1late.sh is 100755 in the index (git ls-files -s) and 755 on disk; HEAD:bs_optimizer/bench = f15cb84c54181d4f809527de8357b095662128cf. The rev 5.1 audit above therefore covers the installed code.

Value trace of the two RUN lines (TRACE §7, taken exactly). Contract bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev5.1.md, md5 eb711c5321869b3ab7f76327a2af0af6 (verified), equal to P7_active.md's last CONTRACT (L368) and its R-H00/ROW/CONSOLIDATED SIGNs (L360-L364).
- YCONMD5=eb711c53…: run_a1late.sh L23-L25 forces CONMD5=eb711c53… for YITEM=2 and aborts otherwise; L20 forces Y2REV=5.1.
- Smoke (p7r5_item2_smoke): contract L38 "a smoke of the exact command at k = 500, L = 10" -> Y2STATES=500, Y2LAGS=0,10 (L = 0 is required for r: a1late.py L75); YN=64 sets SMOKE (run_a1late.sh L40), which keeps the contract's CG constants (tolerance 0.05, cap 2000, checkpoints 64/250/1000, residual every 100) and reduces only N, NA, NF, NBOOT (TRACE §7). Comma lists parse (a1late.py L54 ints replaces "," by " ").
- Full run (p7r5_item2): no grid or constant overrides; a1late.py L72-L73 default to states "500 550 400" (decision states first) and lags 0 5 10 30 100, and L144-L148 exit unless the full run has exactly the contract grid and constants (states 400/500/550, lags 0/5/10/30/100, CG 0.05/2000/(64,250,1000)/100, NBOOT 1000, NGS 10), so a full run with any other grid cannot start.
- YK3JSON / YI2JSON: $SCRATCH/hn_logs/bso_P7_item3/out/results.json md5 c34ff5b53204abf645236a63cc4ec135 and $SCRATCH/hn_logs/bso_P7_item2/out/results.json md5 3c2cd0b7536d76dcc74e6ca4fa82f8d4, equal to the wrapper's pins K3MD5/I2MD5 (run_a1late.sh L24, checked again at L94-L95) and to item 2/3 as cited by the contract (R-H0b, RUNS.md L382).
- YSMOKE: the full run requires the smoke dir to end with A1LATE OK, be item 2 (rev 5.1) and carry YCONMD5=eb711c53… (run_a1late.sh L89-L93).
- YOUT: both $SCRATCH/hn_logs/bso_P7r5_item2_smoke and $SCRATCH/hn_logs/bso_P7r5_item2 do not exist now (the wrapper aborts on an existing YOUT, L32).
- Timeout: item 2 runs under timeout 60m (run_a1late.sh L19 TMIN=60, L105), the contract's 60 min (Cost L34). Measured 0.11 s per G product (TRACE §6, item 2's log) gives ≈ 26 min typical and ≈ 59 min if every solve hits the 2000 cap; the decision states 500 and 550 finish within ≈ 41 min even at the cap; a timeout can only cut k = 400 (reported, not used by the rule), with partial results dumped per (k, L) and exit 124 recorded. Adequate for the decision (as the rev 5.1 audit above and am2's R-H10 point say).
- YDEV: the wrapper exports YDEV=cuda for a full run (L102), and a1late.py exits if the device differs.

gate_check --cmdstr on both lines (see the result line below): command shape, metacharacters, env words, imports and pins pass; the remaining refusals are the active-note parts only (the active note holds only the six old rev-3 RUN lines, so these two labels are not among its RUN lines, and its R-H00 runs= is the empty-set md5 d41d8cd9…).

RUN-line set. run_lines() counts every column-0 RUN line in the whole note: the six old rev-3 lines above (p7_item1_smoke, p7_item3_smoke, p7_item2_smoke, p7_item1, p7_item3, p7_item2, contract ecec34f6) plus the two below, 8 unique lines; runs= below is gate_check.runs_md5 over all 8. The active note must hold exactly this set of 8 and re-sign R-H00 with this runs=. The six old lines stay gate-openable by label, but none can do work: all six YOUT dirs exist ($SCRATCH/hn_logs/bso_P7_item{1,2,3}{,_smoke}), so run_a1late.sh L32 aborts before any compute, and the two old item-2 lines also abort at L25 (YCONMD5 ecec34f6 is not the forced eb711c53). An attempted old line would still leave a done.txt exit=3 line needing a SCORED line and RUNS row, so the coordinator must never queue them.

QUOTE: bs_optimizer/bench/run_a1late.sh | if [ -e "$YOUT" ]; then echo "ABORT: $YOUT exists; use a new YOUT"; exit 3; fi

RUN: p7r5_item2_smoke | YITEM=2 YN=64 Y2STATES=500 Y2LAGS=0,10 YK3JSON=$SCRATCH/hn_logs/bso_P7_item3/out/results.json YI2JSON=$SCRATCH/hn_logs/bso_P7_item2/out/results.json YOUT=$SCRATCH/hn_logs/bso_P7r5_item2_smoke YCONMD5=eb711c5321869b3ab7f76327a2af0af6 ./run_a1late.sh
RUN: p7r5_item2 | YITEM=2 YK3JSON=$SCRATCH/hn_logs/bso_P7_item3/out/results.json YI2JSON=$SCRATCH/hn_logs/bso_P7_item2/out/results.json YOUT=$SCRATCH/hn_logs/bso_P7r5_item2 YSMOKE=$SCRATCH/hn_logs/bso_P7r5_item2_smoke YCONMD5=eb711c5321869b3ab7f76327a2af0af6 ./run_a1late.sh
BENCH_TREE: f15cb84c54181d4f809527de8357b095662128cf
CODE: PASS
SIGN gate=P7 role=code rule=CODE verdict=PASS by=code_auditor:cam contract_md5=eb711c5321869b3ab7f76327a2af0af6 bench_tree=f15cb84c54181d4f809527de8357b095662128cf runs=ed5c1505b05f0f14a3af02df28ca6286 items=R-H1,R-H1b
gate_check result (cam fork, before commit): gate_check.py P7 <label> --cmdstr refused both labels only with "P7_active.md differs from HEAD" and "P7_code.md differs from HEAD" (uncommitted notes, so it stops before the per-run checks). Run directly with gate_check's own functions: bench_state(f15cb84c…) OK, external_state() OK, and for p7r5_item2_smoke and p7r5_item2: parse_cmd/cmd_shape OK (entry ./run_a1late.sh, a committed bench script), import_state OK, no command word sets an env var a bench sys.path line reads. After commit, the remaining expected refusal is the active note's RUN-line set and R-H00 runs= until the active master holds the same 8 lines (runs=ed5c1505b05f0f14a3af02df28ca6286).

## 2026-11-30 — code auditor (cam fork): DECISION line added, CODE re-stated (no code change)
RULES_AT: 1919c28 HEAD: 5ecb991 FRAME_DIFF: read
Frame diff since 1919c28 read: SWARM_SETUP §0c (admins' standing jobs done by forks) and four CHARTER lines; neither bears on this code note. gate_check refused P7 because every role's note must name the task's decision text (the active note's last DECISION line, ≥ 40 characters of the contract's own text), and this note did not. The text below is the active note's DECISION line, found verbatim in the rev 5.1 contract (bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev5.1.md, md5 eb711c5321869b3ab7f76327a2af0af6). Nothing else changes: the bench tree is still f15cb84c54181d4f809527de8357b095662128cf (last bench commit 4a2bc98, the P7 rev 5.1 install this note's previous CODE PASS was signed at), P7's closure (run_a1late.sh 5e833f98, a1late.py b4d53f1f and their imports) is unchanged, and the RUN-line set of this note (8 lines) equals the active note's, runs_md5 ed5c1505b05f0f14a3af02df28ca6286 for both. The verdict and the signature are re-stated so that the last CODE line and the last SIGN follow the DECISION line.
DECISION: paired-bootstrap q95 (the upper end of the two-sided 90% interval, a one-sided 95% bound)
QUOTE: bs_optimizer/bench/run_a1late.sh | timeout --signal=TERM --kill-after=60 ${TMIN}m shifter --image=$IMG python -u a1late.py
BENCH_TREE: f15cb84c54181d4f809527de8357b095662128cf
CODE: PASS
SIGN gate=P7 role=code rule=CODE verdict=PASS by=code_auditor:cam contract_md5=eb711c5321869b3ab7f76327a2af0af6 bench_tree=f15cb84c54181d4f809527de8357b095662128cf runs=ed5c1505b05f0f14a3af02df28ca6286 items=R-H1,R-H1b

## Re-sign at bench tree a8d76970 after the MSEgap install (code_auditor:cam fork, 2026-11-30)
RULES_AT: 1919c28 HEAD: 6e70ddf FRAME_DIFF: read
Frame diff since 1919c28 read (CHARTER appendix 2026-11-30 node, staging, R-not-the-focus, structural/wording/code, approval-before-node, smokes-on-login, GPU-fill, masters, do-not-optimize-for-one-problem entries; SWARM_SETUP 0c housekeeping and the run-plan rules); none changes what a code signature binds under the installed gate v5.1. Commit 7195553 installed MSEgap's code; the tree diff f15cb84c..a8d76970 touches only oh1.py, run_oh1.sh, mse_gap_onestep.py, mse_gap_sched.py, mse_gap_sched_s5.json and mse_gap_sched_s6.json. The file closure of this task's RUN commands (entry run_a1late.sh, computed with gate_check's import/name-reference rule over the installed bench) contains none of these files; the textual mentions of oh1.py in a1late.py, tb_split.py and p1_rough.py are comments (flop-convention citations), not imports. Contract md5 and RUN lines are unchanged since the last CODE SIGN, so this sign carries that audit to the new tree with only bench_tree changed. Open item not changed by this install: the rho_of overflow/NaN finding (a1s1b_red.py L171/L178, active/inbox/2026-11-30_1614_code-auditor-cam_rho_of-overflow-NaN.md) is on this task's path; its fix will need a delta audit.
QUOTE: bs_optimizer/bench/run_a1late.sh | #   ./check_repro.sh                         (once, this node, after the last bs_optimizer/bench commit; must print REPRO OK)
BENCH_TREE: a8d7697095071958036aa54d894c582c66a1a51c
CODE: PASS
SIGN gate=P7 role=code rule=CODE verdict=PASS by=code_auditor:cam contract_md5=eb711c5321869b3ab7f76327a2af0af6 bench_tree=a8d7697095071958036aa54d894c582c66a1a51c runs=ed5c1505b05f0f14a3af02df28ca6286 items=R-H1,R-H1b
