# code audit of OH1v4MSE (the MSE leg, capset=pool) — code_auditor:code3, 2026-11-30
DECISION: the cap the MSE design step uses in OH1 v4, and in later MSE design work.
Contract: bs_optimizer/active/inbox/2026-11-30_OH1v4-MSE-rev2.md (md5 fa272f218e0563c44ea6325b95e44c96), which replaces only the MSE leg of OH1_v4.md (8a2fa97a…).

Staged code in $SCRATCH/hn_logs/held/OH1v4MSE/code/:
- bs_optimizer/bench/oh1.py e45a02ca8ce7dd9e3ea1c383ad80ead7, built on the installed da34adee…;
- bs_optimizer/bench/run_oh1.sh 2777ac4cdb21b7dc9ef1fd684fd0a31d, built on the installed 7e84bd1b…, mode 100755.

I read the TRACE in full and both diffs hunk by hunk (oh1.py: 11 changed or removed lines, all in the ARM0 dict, pool_check's signature and its reuse path, and the class list).

## Checked (R-H1, R-H1b: each estimate against its definition, code line by line)
- **The cap's point set is the pool plus xsep union, using inputs only.** With capset=pool, at every fresh step (rint=1 is enforced for v4 arms), `pool_norms` runs one order-32 series on the 256-pool's token rows `XP[0]` in chunks of B.
  - Per-order squared norms add over chunks and over sets, so `nu2 = ns2P + nx2` is the union's norm, as in p1_rough's `sqP + sq[32]`.
  - ρ̂₂₄ and ρ̂₃₂ come from one series, `Rv2`/`Rv`. They replace the xsep-only values before the installed `top = rcap·Rv` and the two-sided cap2 clip, so the step is capped by the union.
  - The pool's targets are never touched by the cap. They enter only the installed late readout and η*_p, as on CE.
  - BEST_STEP L40/L145: the cap is target-free and its point set is a stand-in for the data's inputs. This is labelled in `schema.labels.capset`.
  - The worker's check: union ρ̂₃₂ / min(batch, pool-alone) = 1.000–1.008, so the union behaves as the minimum over its inputs.
- **The batch-only readouts are never used for the step.**
  - `rho*_b` (OH1 v4's xsep cap), `rho*_bmin` (the per-row minimum, which needs no extra series), `rho*_po`, `r_bp*`, and `eta_b` (the step the batch cap would have taken) are logged only.
  - The batch-only estimates enter only the classification: `left*_b`, `left*_1k` make a step "L". That is conservative, so a step is never counted as inside when any logged estimate is exceeded.
  - Classes stay L/U, never "inside R".
- **The 1024 check every p1k=50 steps.**
  - The 1024-pool series plus the same step's xsep norms gives ρ̂₂₄ and ρ̂₃₂ of that union and of the pool alone.
  - `r_2561k* = ρ̂(256+xsep)/ρ̂(1024+xsep)`. `psize_bad` is set if either order exceeds 2 or is undefined (the conservative reading).
  - The run-level "pool size not sufficient" label and the CAPSET lines report it.
  - Understating (ratio < 1/2) is not flagged. That is correct: only an overstating cap risks leaving R.
- **Content-hash disjointness, deterministic redraw, POOLS STOP.**
  - `seq_hashes` is the md5 of each input-token row (inputs only: for MSE the targets carry fresh noise, so a hash on (x, y) could hide a shared input). This is stricter than a5_tail.
  - The forbidden sets are the K×B training rows of `bso.make_pool(K)` and F1c's `ys.XH`.
  - `draw_disjoint` replaces offending and duplicate rows from the same generator, up to 20 rounds, and re-checks every round. Overlap left after that gives `sys.exit("POOLS STOP …")`.
  - First-draw and final counts, redraws and the hash-list md5 are printed (POOLS lines), stored in `info.capset.pools`, and copied into provenance by run_oh1.sh's `run()`.
  - The 256 pool uses the installed generator (6060+seed), so with no redraw it is bit-identical to OH1 v4's 10-step pool. The 1024 pool is 16060+seed. The 256∩1024 overlap is reported, not removed; nesting does not bias the size check.
  - Worker tests: test_draw DRAW TEST PASS (forced overlaps replaced exactly; a duplicate replaced; no rounds allowed → STOP). check_capset recomputes both hash lists independently and gets equal results.
- **The F21 guard path.** For YLOSS=mse, run_oh1.sh fixes P1_FILE (`knowledge/inbox/merged/2026-11-30_1220_knowledge-admin_P1-rough-fact-draft.md`) and P1_MD5 b8f723be…, with no environment override.
  - The installed ls-files, status and md5 checks are kept, plus a `^## F21` grep.
  - Verified on the repo: the file is committed with md5 b8f723beb654ecd998e06c617aecc2eb, and its line 5 is "## F21 (draft)".
  - Both contracts are pinned: the MSE one by YCONMD5 (fa272f21…) and the base OH1_v4.md by a fixed md5. Both are in SCOPE and in the provenance.
  - For MSE, arm 4 (T3c) is refused, and capset is added only to arms 1–3 and only for MSE.
- **CE and old paths unchanged.**
  - oh1.py refuses capset=pool unless the arm is v4, the loss is MSE, and pchk, p1k and n1k are all > 0. Default `capset="batch"` is the installed path.
  - run_same.sh (worker, CPU, installed against staged oh1.py): the whole result JSON (seconds excluded) is identical for (A) OH1 v4's five old arm dicts, including T3c's v2 dict, and (B) the three v4 arms without capset on CE and on MSE. UNCHANGED PATHS PASS. The union cross-check at k=2 also passes.
  - Wrapper test: the CE ARMS and SCOPE trace lines are identical between the installed and staged run_oh1.sh.
  - Not rerun by me (my earlier rerun request was refused by the session's permission check). I read the diff instead: no line on the CE path changes behaviour. pool_check's `ns2pre=None` default keeps its installed series, and the changed `left` list adds keys that exist only under capset.
- **Device:** the YDEV pin (oh1.py 46–48) is untouched. The worker's smokes ran with `env CUDA_VISIBLE_DEVICES= YDEV=cpu`.
- **Cost:** about 1085F per step against the contract's 1073F (counting differences in the 1024 check and the late readout; the 850F pool series is the same). T6 on MSE measures the wall time; the timeout comes from that via the installed tmo().

## Install condition (not a code fault)
- Installing these two files changes HEAD:bs_optimizer/bench (now 7b758b78…). Every code SIGN that binds the tree (P1, P7, OH1v4 incl. its CE design lines, P6) must then be re-signed at the new tree, with the same RUN lines and runs= values. The CE behaviour itself does not change (above).
- So: install only between node sessions, when no gated run is queued or running. Re-sign all code notes in one pass right after, and run `gate_check.py --repro` again.
- RUN lines for the MSE T6, smoke and arms are not signed here. They need the MSE T6's measured s/step and come with the post-install re-sign.

## Minor (non-blocking)
- oh1v4_summary.py (unchanged) does not tabulate the capset fields. Its "pool checks rho32_p/rho32" line reads pool-alone ÷ union under capset (a different ratio from CE). The CAPSET lines in each run log and the steps_log carry the MSE readings; the knowledge admin should be told.

## md5s covered
e45a02ca8ce7dd9e3ea1c383ad80ead7  bs_optimizer/bench/oh1.py (held/OH1v4MSE/code)
2777ac4cdb21b7dc9ef1fd684fd0a31d  bs_optimizer/bench/run_oh1.sh (held/OH1v4MSE/code)
CODE: PASS

## Post-install re-sign at the installed tree — code_auditor:cam (fork of the calibrated code master), 2026-11-30
RULES_AT: 1919c28 HEAD: ffc3f65 FRAME_DIFF: read
Frame diff 1919c28..ffc3f65 read: CHARTER appendix "Node 62316800 and future nodes" (every new allocation needs the owner's yes; release an idle node) and SWARM_SETUP §0c (standing jobs by forks, debt_check.py, ASSIGNMENTS.json). Neither changes a code check of this note.
DECISION: the cap the MSE design step uses in OH1 v4, and in later MSE design work.
Evidence (R-H1, R-H1b carried from the staged audit above; R-H13 below). Commit 9d2e525 installed exactly the two staged files: `git show --stat 9d2e525` lists only bs_optimizer/bench/oh1.py and bs_optimizer/bench/run_oh1.sh. Both are byte-identical (cmp) to the audited copies in $SCRATCH/hn_logs/held/OH1v4MSE/code/bs_optimizer/bench/, md5 e45a02ca8ce7dd9e3ea1c383ad80ead7 and 2777ac4cdb21b7dc9ef1fd684fd0a31d, matching that folder's MD5SUMS and the "md5s covered" list above; both are mode 100755 at HEAD. git rev-parse HEAD:bs_optimizer/bench = c5dd2e7ae1cfdddbce01ae0481f64d0255c25aff, and the bench working tree equals HEAD (git diff --quiet). The contract in the active note's last CONTRACT line, bs_optimizer/active/inbox/2026-11-30_OH1v4-MSE-rev2.md, still has md5 fa272f218e0563c44ea6325b95e44c96. The capset guard is in place at the installed oh1.py lines 741-748: capset=pool is refused unless the arm is v4, the loss is MSE and pchk, p1k, n1k are > 0, so the CE paths are the installed ones (the staged run_same.sh result, UNCHANGED PATHS PASS, applies unchanged to identical bytes). The active note has no RUN lines yet (runs= is the md5 of the empty list, d41d8cd9...); the MSE T6, smoke and arm RUN lines are not part of this pass and need their own code sign after the MSE T6 measures s/step. The earlier PASS above (by the retired code_auditor:code3) carried no SIGN or BENCH_TREE line; this section supplies them under the active code signer.
QUOTE: bs_optimizer/bench/oh1.py | raise ValueError("capset=pool needs " + ", ".join(bad))
BENCH_TREE: c5dd2e7ae1cfdddbce01ae0481f64d0255c25aff
CODE: PASS
SIGN gate=OH1v4MSE role=code rule=CODE verdict=PASS by=code_auditor:cam contract_md5=fa272f218e0563c44ea6325b95e44c96 bench_tree=c5dd2e7ae1cfdddbce01ae0481f64d0255c25aff runs=d41d8cd98f00b204e9800998ecf8427e items=R-H1,R-H1b,R-H13

## MSE smoke and T6 RUN lines — code_auditor:cam (fork of the calibrated code master), 2026-11-30
RULES_AT: 1919c28 HEAD: 44bab40 FRAME_DIFF: read
Frame diff 1919c28..44bab40 read: CHARTER appendix "Node 62316800 and future nodes" and "Signed work moves at once"; SWARM_SETUP §0c (standing jobs by forks, debt_check.py, ASSIGNMENTS.json, signed work moves at once). None changes a code check here.
DECISION: the cap the MSE design step uses in OH1 v4, and in later MSE design work.
Scope: the RUN lines for the MSE smoke and the MSE T6 only (contract L45 "T6 (MSE, 100 steps, 3 arms)", L52 "the gate, check_repro, T6, the smoke (20 steps, printing the pool and batch rho every step), then the runs"). The arm RUN lines wait for T6's measured s/step (contract L48: the timeout is 1.5 x 600 x s/step).
Contract: bs_optimizer/active/inbox/2026-11-30_OH1v4-MSE-rev2.md, md5 fa272f218e0563c44ea6325b95e44c96 (md5sum today), equal to the CONTRACT line of OH1v4MSE_active.md (L72) and to contract_md5 of its last SIGNs (L77-81) and of this note's last SIGN.
Where each value comes from:
- ARMSET=v4, ARMI=1|2|3: the v4 arm set of run_oh1.sh L54-71; arms 1-3 are the MSE contract's arms (arm 4, T3c, is refused for MSE at L84); one arm per call (L69). Arm 3 runs at seed 5 only (L71); YSEEDS is left at its default 5 for every line, as OH1v4's T6 lines.
- YLOSS=mse: selects the MSE leg (L72-88): the F21 guard (P1_FILE fixed with md5 b8f723be..., committed, unchanged), CONTRACT switched to the MSE contract (L87) and checked against YCONMD5 at L149.
- capset=pool, npool=256, pchk=10, p1k=50, n1k=1024 are NOT environment values: run_oh1.sh writes them into the arm JSON itself (C at L61 has "pchk":10,"npool":256; CM at L63 is '"capset":"pool","p1k":50,"n1k":1024', appended to arms 1-3 only under YLOSS=mse at L85). They match the contract: L14 (a fixed 256-sequence held-out pool with the xsep sequences), L16 ("Every 50 steps a 1024-sequence held-out pool ... checks the 256 pool"). oh1.py L741-748 refuses capset=pool unless the arm is v4, the loss is MSE and pchk, p1k, n1k are all > 0. So no RUN line sets them.
- YCONMD5=fa272f218e0563c44ea6325b95e44c96: the full contract md5, required for v4 (L68) and compared at L149.
- T6=1: SPS=8 s/step for runs made before T6 has measured anything (L89-93), as in OH1v4's T6 and smoke lines. Timeouts by tmo() (L97-101): T6 100 steps -> 1.5 x 100 x 8 = 1200 s against the contract's expected 2-4 s/step (300-400 s); smoke 20 steps -> 1.5 x 20 x 8 + 120 = 360 s.
- OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_mse_T6 for the T6 lines: a NEW folder. The CE T6 folder bso_OH1_v4_T6 must not be reused: the per-arm json/log names carry the loss (${LOSS}_s5_a<i>, L189), but provenance_a<i>_s5.txt, smoke_a<i>_s5.*, completion_a<i>_s5.txt and summary_v4.txt carry no loss tag and would overwrite the CE T6 records cited in RUNS.md. The smoke uses the default OUT (bso_OH1_v4_mse_smoke, L66), which does not exist yet.
- YSTEPPRINT=1 on the smoke only: oh1.py L772 reads it, and with capset each step then prints "capset k=.. rho32 pool+xsep .. batch .. (batch/pool ..) bmin .. pool-only .." (oh1.py L1082-1086), which is the contract's "printing the pool and batch rho every step" (L52). It reaches oh1.py because run_oh1.sh's run() calls "env YDEV=cuda ..." without -i inside runq (RQ at L140, run() at L170), so the variable is inherited. The T6 lines do not set it (per-step values are in the JSON steps log under plog=1 in every case).
- Labels: oh1v4mse_smoke, oh1v4mse_T6_a1..a3, after OH1v4's oh1v4_smoke / oh1v4_T6_a<i>; none appears in node/done.txt or runq.log (grep count 0), so no earlier run owes a SCORED line or RUNS row under these labels.
Checks run (no training, no GPU):
- gate_check's own functions (bench/gate_check.py imported, python3 -I, env -i): bench_state(c5dd2e7a...) OK; external_state() OK; for every line parse_cmd + strip_env + cmd_shape OK (one simple command, './run_oh1.sh' a committed bench script, no metacharacters, no forbidden variable: SMOKE, ARMSET, ARMI, T6, YLOSS, YSTEPPRINT, OUT_V4, YCONMD5 are all outside BAD_VAR); import_state('run_oh1.sh') OK with no sys.path env variable set by the command; WARN empty.
- CLI, each line: gate_check.py OH1v4MSE <label> --cmdstr '<cmd>' -> rc 77, the one reason "active note has no column-0 'RUN: <label> | <command>' line" (expected: the active note has no RUN lines yet). Remaining expected refusals once the active note carries them: until both notes are committed with identical RUN lines and the active R-H00 SIGN carries the runs= below, the gate refuses on note-not-committed / code-vs-active RUN mismatch / runs= mismatch. No other refusal.
For the gate to open: the active master must put these four RUN lines, character for character, in OH1v4MSE_active.md and re-sign R-H00 with the same runs= value; the coordinator then commits both notes. Order on the node (contract L52): check_repro, the three T6 lines, then the smoke; then the arm lines (separate sign, with SPS from T6).
QUOTE: bs_optimizer/bench/run_oh1.sh | CM='"capset":"pool","p1k":50,"n1k":1024'   # OH1v4_MSE: added to arms 1-3 for YLOSS=mse only (below)
RUN: oh1v4mse_smoke | SMOKE=20 ARMSET=v4 ARMI=1 T6=1 YLOSS=mse YSTEPPRINT=1 YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh
RUN: oh1v4mse_T6_a1 | ARMSET=v4 ARMI=1 T6=1 YLOSS=mse OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_mse_T6 YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh 100
RUN: oh1v4mse_T6_a2 | ARMSET=v4 ARMI=2 T6=1 YLOSS=mse OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_mse_T6 YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh 100
RUN: oh1v4mse_T6_a3 | ARMSET=v4 ARMI=3 T6=1 YLOSS=mse OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_mse_T6 YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh 100
BENCH_TREE: c5dd2e7ae1cfdddbce01ae0481f64d0255c25aff
CODE: PASS
SIGN gate=OH1v4MSE role=code rule=CODE verdict=PASS by=code_auditor:cam contract_md5=fa272f218e0563c44ea6325b95e44c96 bench_tree=c5dd2e7ae1cfdddbce01ae0481f64d0255c25aff runs=d96bbfdb718cee1328c50d9b92a637a0 items=R-H1,R-H1b,R-H13

## Arm RUN lines from T6's measured s/step (code_auditor:cam fork, 2026-11-30T13:31:42-08:00)
RULES_AT: 1919c28 HEAD: 4c80307 FRAME_DIFF: read
Frame diff 1919c28..HEAD read: CHARTER appendix (node 62316800 approval; "signed work moves at once"; node for OH1v4_MSE, m5326, 1 node x 4 GPUs, 1.5 h) and SWARM_SETUP §0c (standing jobs by forks). Nothing in it changes this code check.
T6 measurements, from the T6 output files themselves ($SCRATCH/hn_logs/bso_OH1_v4_mse_T6/, line 10 of each log, the ARM line): mse_s5_a1.log "315.6s per 100 steps" (arm 1, gain=ppool); mse_s5_a2.log "308.7s per 100 steps" (arm 2, gain=const); mse_s5_a3.log "309.1s per 100 steps" (arm 3, gain=pool). So s/step = 3.156, 3.087, 3.091, inside the contract's wall estimate "about 3 s/step (2-4)" (contract L46). Scoring T6 against the predictions is the theory master's SCORED line, not this note.
Timeout rule: contract L48 "the timeout is set from T6's measured s/step (1.5 × 600 × s/step)"; run_oh1.sh L89 "SPS = T6's measured seconds per step", L93 requires SPS when T6 is not 1, and tmo() L101 computes ceil(1.5 x STEPS x SPS) seconds (TSTART 0 for runs of 100 steps or more). Each arm takes its own T6 value as SPS (the comment at L89 says "per run"; T6 measured per arm, at seed 5; seeds 6 and 7 are not measured, the same arm's code path is used). Timeouts: arm 1 SPS=3.156 -> 2841 s (47.4 min); arm 2 SPS=3.087 -> 2779 s (46.3 min); arm 3 SPS=3.091 -> 2782 s (46.4 min). Margin is the contract's factor 1.5; a timeout kills the run, which is then a done.txt run needing its own SCORED line and RUNS row.
Lines follow the CE arm lines of OH1v4_code.md (L107-113: ARMSET=v4 ARMI=<arm> YSEEDS=<seed> SPS=<s> YLOSS=<loss> YCONMD5=<contract md5> ./run_oh1.sh 600) with YLOSS=mse, YCONMD5 = the MSE contract md5 fa272f218e0563c44ea6325b95e44c96 (verified by md5sum at HEAD), and the run set of contract L45: arms 1 and 2 x seeds 5, 6, 7, arm 3 at seed 5, 600 steps. capset=pool, pchk, p1k, n1k come from run_oh1.sh's v4 MSE block (as in the smoke/T6 lines above); default OUT (no OUT_V4), so the arm outputs do not mix with the T6 folder. No other setting differs from the signed T6 lines.
Gate check (bench/gate_check.py, run with --cmdstr for each label): command shape, imports, bench tree c5dd2e7a and external pins pass (checked with gate_check's own cmd_shape, import_state, bench_state, external_state). The refusals are only the expected ones: the active note does not yet hold these 7 RUN lines; and the T6 runs oh1v4mse_T6_a1/_a2/_a3 are in done.txt with no SCORED line in OH1v4MSE_theory.md and no RUNS.md row. The coordinator must get those three SCORED lines (theory master) and three RUNS rows (knowledge master) committed, and the active master must copy these 7 lines exactly and re-sign R-H00 with the runs= below, before any arm is queued.
QUOTE: bs_optimizer/bench/run_oh1.sh | Timeout (contract: "set from T6's measured s/step (1.5 x 600 x s/step per run)"): SPS = T6's measured seconds per step.
RUN: oh1v4mse_a1_s5 | ARMSET=v4 ARMI=1 YSEEDS=5 SPS=3.156 YLOSS=mse YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh 600
RUN: oh1v4mse_a1_s6 | ARMSET=v4 ARMI=1 YSEEDS=6 SPS=3.156 YLOSS=mse YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh 600
RUN: oh1v4mse_a1_s7 | ARMSET=v4 ARMI=1 YSEEDS=7 SPS=3.156 YLOSS=mse YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh 600
RUN: oh1v4mse_a2_s5 | ARMSET=v4 ARMI=2 YSEEDS=5 SPS=3.087 YLOSS=mse YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh 600
RUN: oh1v4mse_a2_s6 | ARMSET=v4 ARMI=2 YSEEDS=6 SPS=3.087 YLOSS=mse YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh 600
RUN: oh1v4mse_a2_s7 | ARMSET=v4 ARMI=2 YSEEDS=7 SPS=3.087 YLOSS=mse YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh 600
RUN: oh1v4mse_a3_s5 | ARMSET=v4 ARMI=3 YSEEDS=5 SPS=3.091 YLOSS=mse YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh 600
BENCH_TREE: c5dd2e7ae1cfdddbce01ae0481f64d0255c25aff
CODE: PASS
SIGN gate=OH1v4MSE role=code rule=CODE verdict=PASS by=code_auditor:cam contract_md5=fa272f218e0563c44ea6325b95e44c96 bench_tree=c5dd2e7ae1cfdddbce01ae0481f64d0255c25aff runs=6654129e2dbb9da9e0252b99160ddcbe items=R-H1,R-H1b,R-H13

## Post-install re-sign at bench tree 257b8239 (code_auditor:cam fork, 2026-11-30, after e22c34b + 9c61951)
RULES_AT: 1919c28 HEAD: 5ed134c FRAME_DIFF: read
Frame diff 1919c28..HEAD read: CHARTER appendix (node approvals; "signed work moves at once"; node for OH1v4_MSE) and SWARM_SETUP §0c (standing jobs by forks, debt_check.py). Nothing in it changes this code audit.
Evidence. The install commits e22c34b and 9c61951 changed only bench/run_tb.sh, bench/sweepM.sh, bench/sweepM_summary.py and bench/tb_split.py (git diff c5dd2e7a..257b8239 --stat: 4 files). OH1v4MSE's RUN commands enter bench/run_oh1.sh, whose file closure is oh1.py (imports yardstick_seq, series, rootR, bso, published soap), test_oh1.py, oh1v4_summary.py, runq.sh, check_repro.sh and repro_ok.sh (run_oh1.sh L125-145, L171, L214-229; oh1.py L45-54). None of the four changed files is in that closure, and none of those closure files names tb_split or sweepM (grep). So the code each RUN line executes is byte-identical to the code signed at c5dd2e7a; the earlier CODE PASS carries over unchanged. The RUN lines below are the active note's 11 lines verbatim (run_lines equal; runs_md5 6654129e2dbb9da9e0252b99160ddcbe on both notes). Contract bs_optimizer/active/inbox/2026-11-30_OH1v4-MSE-rev2.md md5 fa272f218e0563c44ea6325b95e44c96, unchanged.
QUOTE: bs_optimizer/bench/run_oh1.sh | : "${YCONMD5:?YCONMD5 (contract md5) must be set for ARMSET=v3}"
RUN: oh1v4mse_smoke | SMOKE=20 ARMSET=v4 ARMI=1 T6=1 YLOSS=mse YSTEPPRINT=1 YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh
RUN: oh1v4mse_T6_a1 | ARMSET=v4 ARMI=1 T6=1 YLOSS=mse OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_mse_T6 YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh 100
RUN: oh1v4mse_T6_a2 | ARMSET=v4 ARMI=2 T6=1 YLOSS=mse OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_mse_T6 YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh 100
RUN: oh1v4mse_T6_a3 | ARMSET=v4 ARMI=3 T6=1 YLOSS=mse OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_mse_T6 YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh 100
RUN: oh1v4mse_a1_s5 | ARMSET=v4 ARMI=1 YSEEDS=5 SPS=3.156 YLOSS=mse YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh 600
RUN: oh1v4mse_a1_s6 | ARMSET=v4 ARMI=1 YSEEDS=6 SPS=3.156 YLOSS=mse YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh 600
RUN: oh1v4mse_a1_s7 | ARMSET=v4 ARMI=1 YSEEDS=7 SPS=3.156 YLOSS=mse YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh 600
RUN: oh1v4mse_a2_s5 | ARMSET=v4 ARMI=2 YSEEDS=5 SPS=3.087 YLOSS=mse YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh 600
RUN: oh1v4mse_a2_s6 | ARMSET=v4 ARMI=2 YSEEDS=6 SPS=3.087 YLOSS=mse YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh 600
RUN: oh1v4mse_a2_s7 | ARMSET=v4 ARMI=2 YSEEDS=7 SPS=3.087 YLOSS=mse YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh 600
RUN: oh1v4mse_a3_s5 | ARMSET=v4 ARMI=3 YSEEDS=5 SPS=3.091 YLOSS=mse YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh 600
BENCH_TREE: 257b823929b26e54ed81652b124f3aa139475a1e
CODE: PASS
SIGN gate=OH1v4MSE role=code rule=CODE verdict=PASS by=code_auditor:cam contract_md5=fa272f218e0563c44ea6325b95e44c96 bench_tree=257b823929b26e54ed81652b124f3aa139475a1e runs=6654129e2dbb9da9e0252b99160ddcbe items=R-H1,R-H1b,R-H13

## Code re-sign at bench tree f15cb84c (code_auditor:cam fork, 2026-11-30, after the P7 rev 5.1 install 4a2bc98)

RULES_AT: 1919c28 HEAD: 82a51eb FRAME_DIFF: read

Frame diff 1919c28..HEAD read: CHARTER appendix (node approvals per allocation; signed work moves at once; node for OH1v4_MSE) and SWARM_SETUP §0c (standing jobs by forks, debt_check). None changes what a code audit checks. Tree diff 257b823929b26e54ed81652b124f3aa139475a1e..f15cb84c54181d4f809527de8357b095662128cf touches only bench/a1late.py and bench/run_a1late.sh (P7 rev 5.1). The file closure of this task's RUN commands, computed with gate_check's own import_state rules (entries plus the bench files they import or name, comments excluded), contains neither file, so every file this task runs is byte-identical to the one signed at 257b8239. Contract md5 and the RUN-line set are unchanged; this section only moves the binding to the new tree.

QUOTE: bs_optimizer/bench/run_oh1.sh | : "${YCONMD5:?YCONMD5 (contract md5) must be set for ARMSET=v3}"

RUN: oh1v4mse_smoke | SMOKE=20 ARMSET=v4 ARMI=1 T6=1 YLOSS=mse YSTEPPRINT=1 YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh
RUN: oh1v4mse_T6_a1 | ARMSET=v4 ARMI=1 T6=1 YLOSS=mse OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_mse_T6 YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh 100
RUN: oh1v4mse_T6_a2 | ARMSET=v4 ARMI=2 T6=1 YLOSS=mse OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_mse_T6 YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh 100
RUN: oh1v4mse_T6_a3 | ARMSET=v4 ARMI=3 T6=1 YLOSS=mse OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_mse_T6 YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh 100
RUN: oh1v4mse_a1_s5 | ARMSET=v4 ARMI=1 YSEEDS=5 SPS=3.156 YLOSS=mse YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh 600
RUN: oh1v4mse_a1_s6 | ARMSET=v4 ARMI=1 YSEEDS=6 SPS=3.156 YLOSS=mse YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh 600
RUN: oh1v4mse_a1_s7 | ARMSET=v4 ARMI=1 YSEEDS=7 SPS=3.156 YLOSS=mse YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh 600
RUN: oh1v4mse_a2_s5 | ARMSET=v4 ARMI=2 YSEEDS=5 SPS=3.087 YLOSS=mse YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh 600
RUN: oh1v4mse_a2_s6 | ARMSET=v4 ARMI=2 YSEEDS=6 SPS=3.087 YLOSS=mse YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh 600
RUN: oh1v4mse_a2_s7 | ARMSET=v4 ARMI=2 YSEEDS=7 SPS=3.087 YLOSS=mse YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh 600
RUN: oh1v4mse_a3_s5 | ARMSET=v4 ARMI=3 YSEEDS=5 SPS=3.091 YLOSS=mse YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh 600

BENCH_TREE: f15cb84c54181d4f809527de8357b095662128cf
CODE: PASS
SIGN gate=OH1v4MSE role=code rule=CODE verdict=PASS by=code_auditor:cam contract_md5=fa272f218e0563c44ea6325b95e44c96 bench_tree=f15cb84c54181d4f809527de8357b095662128cf runs=6654129e2dbb9da9e0252b99160ddcbe items=R-H1,R-H1b,R-H13

## Re-sign at bench tree a8d76970 after the MSEgap install (code auditor cam fork, 2026-11-30T16:17:29-08:00)
RULES_AT: 1919c28 HEAD: 6e70ddf FRAME_DIFF: read
Frame diff 1919c28..HEAD read: CHARTER appendix (nodes, signed work moves at once, R not the focus, structural vs wording vs code, approval before the node, smokes on the login node, GPU time only for filling work, coordinator creates masters, do not optimize for one problem, design-scout answers) and SWARM_SETUP §0c and related rules; none changes what a code signature on an existing task must check.
What changed: commit 7195553 installed MSEgap rev 5.2's code. Tree diff f15cb84c..a8d76970: oh1.py (e45a02ca -> 7a18b61a), run_oh1.sh (2777ac4c -> 395275e6, mode 100755), and four new files (mse_gap_sched.py, mse_gap_onestep.py, mse_gap_sched_s5.json, mse_gap_sched_s6.json); nothing else. The installed oh1.py, run_oh1.sh and the four new files are byte-identical (md5) to the staged files the MSEgap code audit passed ($SCRATCH/hn_logs/held/MSEgap/code/bs_optimizer/bench/; MSEgap_code.md).
Why this task's RUN lines take the old path: every oh1.py hunk is gated on a new key whose default is off (ARM0: sched="", shadowc=0, save="", kstop=0): gain=='sched' branch (L509 ff.), the update_preconditioner override returns super() unchanged unless shadowc, save_now is False when save is empty, kstop=0 never breaks, ew_/GF_SCHED only for gain=sched, info['msegap'] only when an MSEgap key is set, and run_oh1 raises unless the MSEgap configuration is complete. The opt.k_now/save_now assignments are inert for other gains. Every run_oh1.sh hunk is under ARMSET=gap except: tmo() (the v4 branch is unchanged, gap added by ||), prov() (gap-only md5 lines), run() (YSAVEDIR only under gap), an() (returns a$i outside gap, so file names are unchanged), SMARMS (= SARMS outside gap), and the gap summary branch placed before the unchanged v4 summary branch.
Dry-run evidence (MSEgap worker, re-compared in my MSEgap audit): $SCRATCH/hn_logs/held/MSEgap/code/smoke/same.out: old vs new oh1.py on OH1v4MSE (MSE): v4 arms 1–3 with capset=pool, p1k, n1k (ARMSET=v4, YLOSS=mse, ARMI 1–3, SPS, T6, SMOKE, YSTEPPRINT) — whole result JSON identical (seconds excluded) for every arm, 'UNCHANGED PATHS PASS'; wrapper_same.out: run_oh1.sh old vs new under ARMSET=v1/v2/v3, v4 CE ARMI 1–4 and v4 MSE ARMI 1–3 print identical command/arm lines, 'WRAPPER SAME: PASS'. The RUN lines' remaining settings (T6=1 sets SPS=8 by the unchanged line; SMOKE=20; YSTEPPRINT, read by unchanged oh1.py code; YSEEDS; OUT_V4; YCONMD5 pin) reach only lines the diff leaves unchanged. No new dry run was needed.
QUOTE: bs_optimizer/bench/run_oh1.sh | if [ "${ARMSET:-v1}" = v4 ] || [ "${ARMSET:-v1}" = gap ]; then
RUN: oh1v4mse_smoke | SMOKE=20 ARMSET=v4 ARMI=1 T6=1 YLOSS=mse YSTEPPRINT=1 YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh
RUN: oh1v4mse_T6_a1 | ARMSET=v4 ARMI=1 T6=1 YLOSS=mse OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_mse_T6 YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh 100
RUN: oh1v4mse_T6_a2 | ARMSET=v4 ARMI=2 T6=1 YLOSS=mse OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_mse_T6 YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh 100
RUN: oh1v4mse_T6_a3 | ARMSET=v4 ARMI=3 T6=1 YLOSS=mse OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_mse_T6 YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh 100
RUN: oh1v4mse_a1_s5 | ARMSET=v4 ARMI=1 YSEEDS=5 SPS=3.156 YLOSS=mse YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh 600
RUN: oh1v4mse_a1_s6 | ARMSET=v4 ARMI=1 YSEEDS=6 SPS=3.156 YLOSS=mse YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh 600
RUN: oh1v4mse_a1_s7 | ARMSET=v4 ARMI=1 YSEEDS=7 SPS=3.156 YLOSS=mse YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh 600
RUN: oh1v4mse_a2_s5 | ARMSET=v4 ARMI=2 YSEEDS=5 SPS=3.087 YLOSS=mse YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh 600
RUN: oh1v4mse_a2_s6 | ARMSET=v4 ARMI=2 YSEEDS=6 SPS=3.087 YLOSS=mse YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh 600
RUN: oh1v4mse_a2_s7 | ARMSET=v4 ARMI=2 YSEEDS=7 SPS=3.087 YLOSS=mse YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh 600
RUN: oh1v4mse_a3_s5 | ARMSET=v4 ARMI=3 YSEEDS=5 SPS=3.091 YLOSS=mse YCONMD5=fa272f218e0563c44ea6325b95e44c96 ./run_oh1.sh 600
BENCH_TREE: a8d7697095071958036aa54d894c582c66a1a51c
CODE: PASS
SIGN gate=OH1v4MSE role=code rule=CODE verdict=PASS by=code_auditor:cam contract_md5=fa272f218e0563c44ea6325b95e44c96 bench_tree=a8d7697095071958036aa54d894c582c66a1a51c runs=6654129e2dbb9da9e0252b99160ddcbe items=R-H1,R-H1b,R-H13

## Re-sign at bench tree a5021b3c (fork of the code expert, job 20261214-012446_Tb_followup_b7ad)

Checked `git diff a8d76970 HEAD:bs_optimizer/bench` against what run_oh1.sh loads (the gate's walk, listed in USES below; run_oh1.sh itself is unchanged).
rootR.py and oh1.py: the rho_fix overflow-safe norms (per-order 2-norms kept unsquared, combined by ssq_safe), audited in RHOFIX_code.md and intended for these runs; equal to the earlier values to floating-point rounding where those were finite. So oh1v4mse_a1_s7, a2_s7, a3_s5 are not bitwise the code of the earlier s5/s6 runs.
bso.py (D1 install 1d382e4, TF32POOL round 1): oh1.py uses make_pool, run_soap, sampled_vector, pi1_update, kurt; none changed (the change adds pool-hash and TF32 helpers, run_muon meta and main() logging).
CPU import of bso, rootR, oh1 on the login node passed; no training or GPU run. A USES line is added so that bench installs that touch none of these files no longer void this sign.
CODE verdict: PASS. This signs the code only; the knowledge note quotes knowledge/soap/FACTS.md, no longer at HEAD, which still refuses the runs.

BENCH_TREE: a5021b3cf84dd4b74aa27a361efdecc190319507
USES: a1s1a.py a1s1b_red.py a2_steps.py a3_summary.py analyze.py bso.py diag.py mse_gap_onestep.py mse_gap_sched.py mse_gap_sched_s5.json mse_gap_sched_s6.json muon_replay.py oh1.py oh1v4_summary.py rootR.py run_a1s1a.sh run_a1s1b_red.sh run_a2_steps.sh run_oh1.sh series.py stepgap.py sweep0b.sh sweepA3.sh sweepM.sh sweepM_summary.py sweep_summary.py test_oh1.py validate_rootR.py yardstick_seq.py
SIGN gate=OH1v4MSE role=code rule=CODE verdict=PASS by=code_auditor:cam contract_md5=fa272f218e0563c44ea6325b95e44c96 bench_tree=a5021b3cf84dd4b74aa27a361efdecc190319507 runs=6654129e2dbb9da9e0252b99160ddcbe uses=cfff900f46d83de381422e18533199d5 items=R-H1,R-H1b,R-H13
QUOTE: bs_optimizer/bench/bso.py | """M1: md5 of pool[0] (the input tokens), exactly as gpu_replay_test.py L33.
