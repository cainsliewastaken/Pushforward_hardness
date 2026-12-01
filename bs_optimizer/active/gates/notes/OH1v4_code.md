# code audit of OH1v4 — code_auditor:code3, 2026-11-30
DECISION: which memory task opens next, and with what the derived gain is carried into it.
Contract: bs_optimizer/active/inbox/2026-11-30_OH1-v4-rev3.1.md (md5 8a2fa97a622da0dda1487d7a9c71fba9) and 2026-11-30_OH1-v4-ERRATA.md (T1–T3).
Staged code, held/OH1v4/code/bs_optimizer/bench/:
- oh1.py c42358b65f52e157038d297bfc50fddf (base 14479047…)
- run_oh1.sh a4f089c249869032f396e8273f3c9b10 (base 7dfd0455…, the repo's)
- oh1v4_summary.py e3b7abef15ad5fe1004d3096e18ad181 (new)

I read TRACE.md, both diffs and the smoke folder. The theory admin's R-H1b trace runs in parallel; this note covers the code items. My earlier findings (INVENTORY_bso_oh1.md) were checked against the new code.

## Checked
- **GATE in the environment (P1's C1): PASS.** run_oh1.sh does not require GATE. Under the staged runq.sh v5.1 it runs inside the outer lock (INSIDE=1), where RQ runs commands directly.
  - Outside a lock, its inner `$BENCH/runq.sh LABEL env … timeout … shifter …` call would be refused by gate v5.1 (not the RUN-line shape). That fails closed.
- **Unchanged v1/v2/v3 paths: PASS (worker's test, not rerun by me; my rerun was not permitted in this session).** Every new key defaults off. All 14 removed lines in oh1.py.diff are either replaced by an equivalent under `if v4` / `if a["cap2"]`, or extended (key lists, imports, the ARM0 dict).
  - The xsep draw moved before `opt.direction`. It uses the same gsep stream, and direction() does not draw from it.
  - run_same.sh (CPU, tiny model, 12 steps, committed vs staged oh1.py): identical hl, diag, end, mem and capped on 5 old arm dicts, including the T3c v2 dict. UNCHANGED PATHS PASS (smoke/same.out).
  - Not covered by that test: an old arm with xsep=1 and edge=R (r3's real configuration). The two r3 dicts used edge=none.
- **v4 arms are confined to the contract's configuration: PASS.** oh1.py:600–608 refuses a v4 arm unless eta=jvp, edge=R, beyond=cap, rint=1, rsub≥B, xsep=1, cap2=1, plog=1, 0<kR2<kR, decay=0, c=1. So no uncapped or beyond-R v4 arm exists (closes INVENTORY E for v4).
- **Two-sided cap at 0.999·ρ̂₃₂, with ρ̂₂₄/ρ̂₃₂ from one series, the estimate never called R: PASS.**
  - η = sign·min(|η*|, top) (oh1.py:782–785).
  - The diag key is `rho_hat_rt` for v4 (INVENTORY E label).
- **Per-step logging and divergence classes: PASS.** steps_log holds every step's η*, η, top, ρ̂₂₄, ρ̂₃₂, binds, `left`, cls (L/U, never "inside R") and Lb.
  - A non-finite gradient, scale, parameter or held-out loss stops the run and names the first non-finite tensor (nf_report).
  - This closes INVENTORY F for v4. The training loss after the step is not logged (named in the TRACE); the class is still decidable from `left`/`cls`.
- **ppool against the contract: PASS.**
  - The window holds steps < t only; the worker's smoke reproduces g_t from the logged readings on 120/120 tensor-steps, and including step t changes it.
  - ς̂² is the per-sequence sample variance over 32 xsep sequences × c_B=1/32, f=31.
  - b is the plug-in b_T; b_alt is logged and unused; the ε-bounds are reported, not used.
  - v̂ uses the ERRATA T2 xsep form; arm 3's offset uses no coupling term (ERRATA T1).
  - Choices 1–13 in the TRACE are disclosed interpretations. None conflicts with the contract or BEST_STEP §0–§1 as a design choice.
- **MSE guard: PASS as a guard, recommended to harden.** `LOSS=mse` exits unless `P1_RESULT=1` (run_oh1.sh:71).
  - P1_RESULT is a free env word, so any RUN line can set it. The binding control is that MSE RUN lines are not in the signed notes until P1's result is in.
  - Recommended: instead require a committed file naming P1's result (e.g. the P1 fact in active/inbox/ or knowledge/), checked by path and md5.
- **Timeout from T6's SPS: PASS, with one recommendation.** tmo = ceil(1.5·steps·SPS) (+120 s for runs under 100 steps, disclosed). SPS is required for v4. T6=1 uses SPS=3.1.
  - The TRACE itself expects s/step "well above r3's 2.0–3.1" (an order-32 instead of order-24 series, plus the 256-pool series and late readout every 10 steps). So T6's own 100-step runs (465 s limit) may time out before they measure anything.
  - Recommended: either set T6's SPS from the 20-step GPU smoke's measured s/step × 2, or use SPS=8 for T6. The limit only caps waste, so it is safe to be generous for T6.
- **Flops:** one counter for all v4 arms by series_flops parts, plus SOAP's row at 4.1427 F. T3c keeps the old counter for comparison with v2. PASS.

## Blocking (CODE: FAIL)
- **O1. run_oh1.sh is built on the repo's version (7dfd0455), not on G1's staged version (861585b4).**
  - It keeps the old inline repro() (lines 120–129): REPRO_LOG checked by one grep, and the inline bso.py run under a held lock writes a log with no trailer.
  - G1 replaces exactly this with `repro_ok.sh`. Installed after G1, this file would revert G1's change to run_oh1.sh. Installed before, it conflicts with G1's commit.
  - Fix: rebase the v4 diff onto held/G1/stage/bs_optimizer/bench/run_oh1.sh, so that repro() goes through `$BENCH/repro_ok.sh` and the inline run is removed. Re-pin its md5.

## Device (owner-facing recommendation; same issue as P1)
- yardstick_seq.py:32 picks cuda whenever torch sees one, and shifter exposes login05's GPU. A hand-run "CPU" smoke therefore used the login GPU, twice now (P1, OH1v4). The GPU gate only sees runs through runq.
- Recommended rule for all bench scripts and wrappers:
  1. Every entry script reads `YDEV` (cpu or cuda, required), and right after `import yardstick_seq` exits if `YDEV != ys.DEV`, before any tensor is made.
  2. Wrappers set it: runner lanes `YDEV=cuda`; a CPU smoke `env CUDA_VISIBLE_DEVICES= YDEV=cpu shifter …`. CUDA_VISIBLE_DEVICES is set outside shifter, as the worker's rerun did. The assert then catches a GPU that is still visible.
  3. Smokes that need a GPU go through runq and the gate like any run.
- A one-line change to yardstick_seq (`DEV = E("YDEV", default)`) would do the same in one place. It changes yardstick_seq's md5, pinned by every past fact's provenance, so the per-script assert is the lower-impact fix.

## md5s covered
c42358b65f52e157038d297bfc50fddf  bs_optimizer/bench/oh1.py (held/OH1v4/code)
a4f089c249869032f396e8273f3c9b10  bs_optimizer/bench/run_oh1.sh (held/OH1v4/code)
e3b7abef15ad5fe1004d3096e18ad181  bs_optimizer/bench/oh1v4_summary.py (held/OH1v4/code)
Bench tree: not signable yet. G1 is not installed, and run_oh1.sh must be rebased on it. Re-sign with BENCH_TREE, RUN lines and SIGN once G1 and OH1v4 are committed.
CODE: FAIL

## Re-check, rev 2 (code_auditor:code3, 2026-11-30): my findings and the diff only
Files: held/OH1v4/code/bs_optimizer/bench/oh1.py da34adee8bac561fd47f4bec35676057, run_oh1.sh 7e84bd1bd82b3a7b9cb185dfd396f1d3, oh1v4_summary.py e3b7abef15ad5fe1004d3096e18ad181 (unchanged).
- **O1 fixed.** run_oh1.sh is rebased on G1's staged run_oh1.sh (861585b4). Diffed against it, the only changes are the v4 block, tmo(), run()'s `YDEV=cuda` and the v4 summary. repro() is G1's: every path goes through `repro_ok.sh`, the inline run is gone, and the caller stops unless the output starts with "REPRO OK".
- **MSE guard hardened.** LOSS=mse needs P1_FILE committed, clean and with md5 P1_MD5 (git ls-files, status --porcelain, md5). PASS.
- **T6 timeout.** T6=1 uses SPS=8 (1800 s per 100-step T6 run); other v4 runs require the measured SPS. PASS.
- **Device.** oh1.py:45–47 exits unless YDEV equals ys.DEV. run_oh1.sh's run() passes YDEV=cuda for every armset, so the v1/v2/v3 paths still run through the wrapper. PASS.
  - The same limit as in P1_code.md: yardstick_seq allocates on DEV at import, before the check. A mis-launched CPU smoke must also use `CUDA_VISIBLE_DEVICES=` at launch (§2c).
- **χ̂ shadow every xchi = 10 steps.** It applies to v4 arms only. The κ̂_u directions still run every step; sig2_bas and dq2 are nan off the χ̂ steps, and v̂_pool,unc averages over max(T, xchi). The estimator g_t is untouched. PASS (the theory admin judges the estimator).
- **Unchanged paths.** The worker reran run_same.sh against rev 2 (smoke/same.out, 11:50): UNCHANGED PATHS PASS on the same 5 old dicts. The xsep+edge=R old-arm gap is unchanged.
- **The coordinator's question: test_oh1.py, check_t6.sh and check_t3c.sh were NOT updated or staged.** The staged folder holds only oh1.py, run_oh1.sh and oh1v4_summary.py.
  - **test_oh1.py:** its `summary` and `same` modes exit before `import oh1` (test_oh1.py lines 13–48), so run_oh1.sh's v1/v2/v3 summaries are unaffected. Only its debug checks import oh1, and they would exit without YDEV.
  - **check_t6.sh and check_t3c.sh** are OH1-r3's checks. They call `python -u $CODE/oh1.py` with no YDEV, so they would exit at once with oh1.py's YDEV message. That fails closed, but uselessly.
  - **OH1 v4 does not need them:** T6 is `ARMSET=v4 T6=1` through run_oh1.sh, and T3c is `ARMI=4` through run_oh1.sh, both under YDEV=cuda.
  - Required for the install commit (non-blocking for OH1 v4's runs): either add `YDEV=cuda` to their oh1.py calls (`env YDEV=cuda … shifter … python -u …oh1.py` in check_t6.sh:18 and check_t3c.sh:18; check_t3c runs the 1d697ef oh1.py too, which ignores YDEV), or delete them with G1's ungated wrappers. Add YDEV to test_oh1.py's debug usage line.
  - The signed RUN lines must name run_oh1.sh for T6 and T3c, not these scripts.
- Bench tree: re-sign with BENCH_TREE, RUN lines and SIGN after G1 and OH1v4 are committed.
CODE: PASS

## Signing at the installed tree (code_auditor:code3, 2026-11-30)
Installed at 2dead95: oh1.py da34adee…, run_oh1.sh 7e84bd1b… (100755), oh1v4_summary.py e3b7abef…, on G1's machinery, with --repro OK at this tree. My R-H1 and R-H1b items stand as passed above. The RUN lines cover what can be fixed now: the 20-step smoke of the exact command (arm 1, CE, SMOKE=20, T6=1 so SPS=8 bounds it); T6 = arms 1, 2 and 3 at 100 steps with T6=1 (SPS=8) into their own OUT_V4 (run_oh1.sh refuses stale files, and every invocation runs its own 20-step smoke first); T3c = ARMI=4 (the v2 arm-1 dict unchanged) at 600 steps with an explicit SPS=8 as a generous guard (not a measured value; T3c is a reproduction against v2's logs, and its timeout only caps waste). The CE design runs (arms 1 and 2 at seeds 5, 6, 7; arm 3 at seed 5) need SPS measured by T6, so their RUN lines are added after T6 with a re-sign of this note and the active note (new runs=). The MSE leg waits for P1's committed result (P1_FILE, P1_MD5). These lines must be copied verbatim into OH1v4_active.md and the active R-H00 SIGN re-signed with the same runs= value.
BENCH_TREE: c317fda5cf74a287bd9eaab513ca6cb02e1a92d5
RUN: oh1v4_smoke | SMOKE=20 ARMSET=v4 ARMI=1 T6=1 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh
RUN: oh1v4_T6_a1 | ARMSET=v4 ARMI=1 T6=1 YLOSS=ce OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_T6 YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 100
RUN: oh1v4_T6_a2 | ARMSET=v4 ARMI=2 T6=1 YLOSS=ce OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_T6 YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 100
RUN: oh1v4_T6_a3 | ARMSET=v4 ARMI=3 T6=1 YLOSS=ce OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_T6 YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 100
RUN: oh1v4_T3c | ARMSET=v4 ARMI=4 SPS=8 YLOSS=ce OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_T3c YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
QUOTE: bs_optimizer/bench/oh1.py | oh1.py: YDEV=%r but yardstick_seq picked %r; set YDEV
CODE: PASS
SIGN gate=OH1v4 role=code rule=CODE verdict=PASS by=code_auditor:code3 contract_md5=8a2fa97a622da0dda1487d7a9c71fba9 bench_tree=c317fda5cf74a287bd9eaab513ca6cb02e1a92d5 runs=dde5b3b3f439e5f8351fd00a9999492e items=R-H1,R-H1b

## Re-sign at the final bench tree (code_auditor:code3, 2026-11-30)
The bench tree moved from c317fda5… to 7b758b789dc514994eb3968d535895816c350ad2 at 58dc4c3, only by P6's install: bso.py (run_muon added; the SOAP, Adam and bso paths and main's arithmetic are unchanged, as audited in P6_code.md), muon_replay.py, sweepM.sh and sweepM_summary.py. No file this task runs or imports changed its behaviour for this task. Its own files are at the md5s I passed, and gate_check.py --repro is OK at 7b758b789dc514994eb3968d535895816c350ad2. The RUN lines above are unchanged, so runs= is unchanged. The R-H1 and R-H1b items stand. bso.py is now 6e264a04… in this task's provenance where it is imported.
BENCH_TREE: 7b758b789dc514994eb3968d535895816c350ad2
CODE: PASS
SIGN gate=OH1v4 role=code rule=CODE verdict=PASS by=code_auditor:code3 contract_md5=8a2fa97a622da0dda1487d7a9c71fba9 bench_tree=7b758b789dc514994eb3968d535895816c350ad2 runs=dde5b3b3f439e5f8351fd00a9999492e items=R-H1,R-H1b

## CE design runs after T6 (code_auditor:code3, 2026-11-30)
T6 measured 100 steps in 68–75 s per arm ($SCRATCH/hn_logs/bso_OH1_v4_T6/ce_s5_a{1,2,3}.log, DONE 68s/68s/75s), about 0.7 s/step including start-up. That is far below the TRACE's expectation and below the T6 guard of SPS=8.
SPS=1.5, about 2× the measured value, gives each 600-step run a timeout of 1350 s. The contract's rule is 1.5 × 600 × s/step; 1.5 × 600 × 0.75 = 675 s, so 1350 s is the contract's figure with a factor-2 margin on s/step. It is disclosed; it only bounds waste and does not affect any result.
The new RUN lines are the contract's CE arms for this session:
- arm 1 (ppool, the design) at seeds 5, 6, 7;
- arm 2 (const, β₁ 0.9, the paired control) at seeds 5, 6, 7;
- arm 3 (per-step pool) at seed 5 only, which run_oh1.sh enforces.
Each is one run_oh1.sh call (ARMI, YSEEDS) into the default $SCRATCH/hn_logs/bso_OH1_v4_ce. Its per-arm files are tagged, and stale files are refused (F8).
The smoke, T6 and T3c lines stay (T3c is still wanted by the contract). MSE still waits for P1's committed result (P1_FILE, P1_MD5); no MSE line is signed.
The R-H1 and R-H1b items stand. The bench tree is unchanged. The new runs= covers all 12 lines; the active note must carry the same 12 RUN lines and re-sign R-H00 with that runs= value.
BENCH_TREE: 7b758b789dc514994eb3968d535895816c350ad2
RUN: oh1v4_ce_a1_s5 | ARMSET=v4 ARMI=1 YSEEDS=5 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a1_s6 | ARMSET=v4 ARMI=1 YSEEDS=6 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a1_s7 | ARMSET=v4 ARMI=1 YSEEDS=7 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a2_s5 | ARMSET=v4 ARMI=2 YSEEDS=5 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a2_s6 | ARMSET=v4 ARMI=2 YSEEDS=6 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a2_s7 | ARMSET=v4 ARMI=2 YSEEDS=7 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a3_s5 | ARMSET=v4 ARMI=3 YSEEDS=5 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
CODE: PASS
SIGN gate=OH1v4 role=code rule=CODE verdict=PASS by=code_auditor:code3 contract_md5=8a2fa97a622da0dda1487d7a9c71fba9 bench_tree=7b758b789dc514994eb3968d535895816c350ad2 runs=35e05f4f3d599965f58b6e142d28fcf8 items=R-H1,R-H1b

## Post-install re-sign at bench tree c5dd2e7a (code_auditor:cam, fork of the code master, 2026-11-30)
Brief: COORD term 2 (sender and term checked against the committed ROSTER.json). Commit 9d2e525 installed the OH1v4_MSE code: bench/oh1.py da34adee… → e45a02ca8ce7dd9e3ea1c383ad80ead7, bench/run_oh1.sh 7e84bd1b… → 2777ac4cdb21b7dc9ef1fd684fd0a31d; HEAD:bs_optimizer/bench 7b758b78… → c5dd2e7a…. No other bench file changed (git show --stat 9d2e525: only these two).
RULES_AT: 1919c28 HEAD: a5300f5 FRAME_DIFF: read
(Frame diff 1919c28..a5300f5: CHARTER appendix line on node 62316800 and owner permission for future nodes; SWARM_SETUP §0c, standing housekeeping jobs. Neither touches the code audit of a task.)

Question: does the install change the behaviour of OH1v4's CE code path, i.e. of the 12 RUN lines below (ARMSET=v4, YLOSS=ce, ARMI 1–4, smoke/T6/T3c/600-step arms)? Every hunk of `git diff 9d2e525^ 9d2e525 -- bs_optimizer/bench`, read in full:
- oh1.py:35 `import hashlib` — no effect.
- oh1.py:68 new ARM0 defaults `capset="batch", p1k=0, n1k=1024`; oh1.py:128–143 comment ("Default capset='batch' is the installed v4 path, unchanged"). The CE arm strings in run_oh1.sh (C at line 61, C2) carry no capset key; CM (run_oh1.sh:63) is added only inside `if [ "$LOSS" = mse ]` (run_oh1.sh:72–88). So for every CE RUN line `cps` (oh1.py:740) is False.
- oh1.py:164–235 new constants and functions (CAP_F, K1_F, REDRAW_MAX, _rat, seq_hashes, draw_disjoint, pool_norms): called only under cps (oh1.py:744, 881, 997).
- oh1.py:631–661 pool_check gains `ns2pre=None`; with None (oh1.py:1023 passes `ns2P if cps else None`, and the conditional never evaluates ns2P when cps is False) the series loop (643) and the flop count (661) are the old ones.
- oh1.py:740–770 capset validation and the pool draws: only the check `capset in ("batch","pool")` runs on CE; no generator is drawn, so the RNG streams are unchanged.
- oh1.py:881–896, 997–1021, 1082–1088, 1135–1155, 1193–1211: all inside `if cps` / `if "capset" in info`.
- oh1.py:1060 the `left` list gains left24_b/left32_b/left24_1k/left32_1k: these keys exist only under cps, so `rec.get` is None on CE and the cls label is unchanged.
- run_oh1.sh:3 usage comment; 63 CM (MSE only); 72–88 MSE block (P1_FILE/P1_MD5 fixed, F21 check, arm-4 refusal, CM arms, CONTRACT0) — not entered for YLOSS=ce; 96 `CONTRACT0=${CONTRACT0:-}` (empty under runq's env -i), so SCOPE (111), prov (128–129, P1_FILE unset) and the base-contract check (151–154) are the old ones; 172–174 run() keeps the RQ command's exit code in rc and returns it (same status as before) and appends POOLS lines, which oh1.py prints only under cps (none on CE).
Evidence (staged, not stale: held/OH1v4MSE/code/MD5SUMS lists bs_optimizer/bench/oh1.py e45a02ca… and run_oh1.sh 2777ac4c…, equal to the installed files; the "old" side was da34adee…, = 9d2e525^):
- $SCRATCH/hn_logs/held/OH1v4MSE/code/smoke/run_same.sh (6618d90d…), output smoke/same.out lines 35–46: "UNCHANGED PATHS PASS" — the whole result JSON (every field, steps_log included, seconds excluded) identical between old and new oh1.py for (A) OH1v4's five old arm dicts incl. T3c's v2 arm-1 dict, CE, 12 steps, and (B) the three v4 arms (ppool, const, pool) without capset, CE and MSE, 8 steps (CPU, tiny model, same code paths as the RUN lines; jsub/pchk/npool scaled down).
- smoke/wrapper_tests.out test 3: "CE ARMS / SCOPE, staged vs installed": identical md5 d999990c… for both.
Not rerun: the evidence is on the installed md5s and conclusive. Under the CE settings the installed code computes exactly what was signed at 7b758b78; the R-H1 and R-H1b items of the earlier sections stand unchanged (no estimator on the CE path changed). contract_md5 8a2fa97a… rechecked (2026-11-30_OH1-v4-rev3.1.md, as the active note's CONTRACT line); runs= recomputed with gate_check.runs_md5 over the active note's RUN lines: 35e05f4f3d599965f58b6e142d28fcf8, and the code note's RUN-line set equals the active note's (True).
The decision text stands as in the active note's DECISION line (unchanged by this install).
QUOTE: bs_optimizer/bench/run_oh1.sh | CM='"capset":"pool","p1k":50,"n1k":1024'   # OH1v4_MSE: added to arms 1-3 for YLOSS=mse only (below)
RUN: oh1v4_smoke | SMOKE=20 ARMSET=v4 ARMI=1 T6=1 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh
RUN: oh1v4_T6_a1 | ARMSET=v4 ARMI=1 T6=1 YLOSS=ce OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_T6 YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 100
RUN: oh1v4_T6_a2 | ARMSET=v4 ARMI=2 T6=1 YLOSS=ce OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_T6 YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 100
RUN: oh1v4_T6_a3 | ARMSET=v4 ARMI=3 T6=1 YLOSS=ce OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_T6 YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 100
RUN: oh1v4_T3c | ARMSET=v4 ARMI=4 SPS=8 YLOSS=ce OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_T3c YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a1_s5 | ARMSET=v4 ARMI=1 YSEEDS=5 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a1_s6 | ARMSET=v4 ARMI=1 YSEEDS=6 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a1_s7 | ARMSET=v4 ARMI=1 YSEEDS=7 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a2_s5 | ARMSET=v4 ARMI=2 YSEEDS=5 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a2_s6 | ARMSET=v4 ARMI=2 YSEEDS=6 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a2_s7 | ARMSET=v4 ARMI=2 YSEEDS=7 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a3_s5 | ARMSET=v4 ARMI=3 YSEEDS=5 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
BENCH_TREE: c5dd2e7ae1cfdddbce01ae0481f64d0255c25aff
CODE: PASS
SIGN gate=OH1v4 role=code rule=CODE verdict=PASS by=code_auditor:cam contract_md5=8a2fa97a622da0dda1487d7a9c71fba9 bench_tree=c5dd2e7ae1cfdddbce01ae0481f64d0255c25aff runs=35e05f4f3d599965f58b6e142d28fcf8 items=R-H1,R-H1b

## Post-install re-sign at bench tree 257b8239 (code_auditor:cam fork, 2026-11-30T14:14:58-08:00)
RULES_AT: 1919c28 HEAD: 5ed134c FRAME_DIFF: read
Frame diff 1919c28..HEAD read: CHARTER appendix (node 62316800 approval scope; signed work moves at once; OH1v4_MSE node approval) and SWARM_SETUP §0c (standing jobs by forks, debt_check.py). None changes what this code audit checks (R-H1, R-H1b) or the CE path.
Evidence: commits e22c34b and 9c61951 changed the bench from tree c5dd2e7ae1cfdddbce01ae0481f64d0255c25aff to 257b823929b26e54ed81652b124f3aa139475a1e; git diff --stat between the two trees lists only run_tb.sh, sweepM.sh, sweepM_summary.py and tb_split.py (P6 and Tb code). The file closure of OH1v4's RUN commands, computed the way gate_check.import_state walks it, is run_oh1.sh -> bso.py, check_repro.sh, gate_check.py, oh1.py, oh1v4_summary.py, repro_ok.sh, rootR.py, runq.sh, series.py, test_oh1.py, yardstick_seq.py; oh1.py -> bso.py, rootR.py, series.py, yardstick_seq.py. None of the four changed files is in it, so every code path the OH1v4 CE RUN lines use is byte-identical to the one signed at c5dd2e7a (which itself carried the code3 audit at 7b758b78 through the OH1v4_MSE install, capset default 'batch'). Contract unchanged (bs_optimizer/active/inbox/2026-11-30_OH1-v4-rev3.1.md, md5 8a2fa97a622da0dda1487d7a9c71fba9); the active note's 12 distinct RUN lines are unchanged and equal the code note's (runs_md5 35e05f4f3d599965f58b6e142d28fcf8 for both).
QUOTE: bs_optimizer/bench/oh1.py | # capset='batch' is the installed v4 path, unchanged (TRACE "unchanged paths").
RUN lines (repeated verbatim from OH1v4_active.md):
RUN: oh1v4_smoke | SMOKE=20 ARMSET=v4 ARMI=1 T6=1 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh
RUN: oh1v4_T6_a1 | ARMSET=v4 ARMI=1 T6=1 YLOSS=ce OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_T6 YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 100
RUN: oh1v4_T6_a2 | ARMSET=v4 ARMI=2 T6=1 YLOSS=ce OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_T6 YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 100
RUN: oh1v4_T6_a3 | ARMSET=v4 ARMI=3 T6=1 YLOSS=ce OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_T6 YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 100
RUN: oh1v4_T3c | ARMSET=v4 ARMI=4 SPS=8 YLOSS=ce OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_T3c YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a1_s5 | ARMSET=v4 ARMI=1 YSEEDS=5 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a1_s6 | ARMSET=v4 ARMI=1 YSEEDS=6 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a1_s7 | ARMSET=v4 ARMI=1 YSEEDS=7 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a2_s5 | ARMSET=v4 ARMI=2 YSEEDS=5 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a2_s6 | ARMSET=v4 ARMI=2 YSEEDS=6 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a2_s7 | ARMSET=v4 ARMI=2 YSEEDS=7 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a3_s5 | ARMSET=v4 ARMI=3 YSEEDS=5 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
BENCH_TREE: 257b823929b26e54ed81652b124f3aa139475a1e
CODE: PASS
SIGN gate=OH1v4 role=code rule=CODE verdict=PASS by=code_auditor:cam contract_md5=8a2fa97a622da0dda1487d7a9c71fba9 bench_tree=257b823929b26e54ed81652b124f3aa139475a1e runs=35e05f4f3d599965f58b6e142d28fcf8 items=R-H1,R-H1b

## Code re-sign at bench tree f15cb84c (code_auditor:cam fork, 2026-11-30, after the P7 rev 5.1 install 4a2bc98)

RULES_AT: 1919c28 HEAD: 82a51eb FRAME_DIFF: read

Frame diff 1919c28..HEAD read: CHARTER appendix (node approvals per allocation; signed work moves at once; node for OH1v4_MSE) and SWARM_SETUP §0c (standing jobs by forks, debt_check). None changes what a code audit checks. Tree diff 257b823929b26e54ed81652b124f3aa139475a1e..f15cb84c54181d4f809527de8357b095662128cf touches only bench/a1late.py and bench/run_a1late.sh (P7 rev 5.1). The file closure of this task's RUN commands, computed with gate_check's own import_state rules (entries plus the bench files they import or name, comments excluded), contains neither file, so every file this task runs is byte-identical to the one signed at 257b8239. Contract md5 and the RUN-line set are unchanged; this section only moves the binding to the new tree.

QUOTE: bs_optimizer/bench/oh1.py | # capset='batch' is the installed v4 path, unchanged (TRACE "unchanged paths").

RUN: oh1v4_smoke | SMOKE=20 ARMSET=v4 ARMI=1 T6=1 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh
RUN: oh1v4_T6_a1 | ARMSET=v4 ARMI=1 T6=1 YLOSS=ce OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_T6 YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 100
RUN: oh1v4_T6_a2 | ARMSET=v4 ARMI=2 T6=1 YLOSS=ce OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_T6 YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 100
RUN: oh1v4_T6_a3 | ARMSET=v4 ARMI=3 T6=1 YLOSS=ce OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_T6 YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 100
RUN: oh1v4_T3c | ARMSET=v4 ARMI=4 SPS=8 YLOSS=ce OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_T3c YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a1_s5 | ARMSET=v4 ARMI=1 YSEEDS=5 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a1_s6 | ARMSET=v4 ARMI=1 YSEEDS=6 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a1_s7 | ARMSET=v4 ARMI=1 YSEEDS=7 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a2_s5 | ARMSET=v4 ARMI=2 YSEEDS=5 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a2_s6 | ARMSET=v4 ARMI=2 YSEEDS=6 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a2_s7 | ARMSET=v4 ARMI=2 YSEEDS=7 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a3_s5 | ARMSET=v4 ARMI=3 YSEEDS=5 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600

BENCH_TREE: f15cb84c54181d4f809527de8357b095662128cf
CODE: PASS
SIGN gate=OH1v4 role=code rule=CODE verdict=PASS by=code_auditor:cam contract_md5=8a2fa97a622da0dda1487d7a9c71fba9 bench_tree=f15cb84c54181d4f809527de8357b095662128cf runs=35e05f4f3d599965f58b6e142d28fcf8 items=R-H1,R-H1b

## Re-sign at bench tree a8d76970 after the MSEgap install (code auditor cam fork, 2026-11-30T16:17:29-08:00)
RULES_AT: 1919c28 HEAD: 6e70ddf FRAME_DIFF: read
Frame diff 1919c28..HEAD read: CHARTER appendix (nodes, signed work moves at once, R not the focus, structural vs wording vs code, approval before the node, smokes on the login node, GPU time only for filling work, coordinator creates masters, do not optimize for one problem, design-scout answers) and SWARM_SETUP §0c and related rules; none changes what a code signature on an existing task must check.
What changed: commit 7195553 installed MSEgap rev 5.2's code. Tree diff f15cb84c..a8d76970: oh1.py (e45a02ca -> 7a18b61a), run_oh1.sh (2777ac4c -> 395275e6, mode 100755), and four new files (mse_gap_sched.py, mse_gap_onestep.py, mse_gap_sched_s5.json, mse_gap_sched_s6.json); nothing else. The installed oh1.py, run_oh1.sh and the four new files are byte-identical (md5) to the staged files the MSEgap code audit passed ($SCRATCH/hn_logs/held/MSEgap/code/bs_optimizer/bench/; MSEgap_code.md).
Why this task's RUN lines take the old path: every oh1.py hunk is gated on a new key whose default is off (ARM0: sched="", shadowc=0, save="", kstop=0): gain=='sched' branch (L509 ff.), the update_preconditioner override returns super() unchanged unless shadowc, save_now is False when save is empty, kstop=0 never breaks, ew_/GF_SCHED only for gain=sched, info['msegap'] only when an MSEgap key is set, and run_oh1 raises unless the MSEgap configuration is complete. The opt.k_now/save_now assignments are inert for other gains. Every run_oh1.sh hunk is under ARMSET=gap except: tmo() (the v4 branch is unchanged, gap added by ||), prov() (gap-only md5 lines), run() (YSAVEDIR only under gap), an() (returns a$i outside gap, so file names are unchanged), SMARMS (= SARMS outside gap), and the gap summary branch placed before the unchanged v4 summary branch.
Dry-run evidence (MSEgap worker, re-compared in my MSEgap audit): $SCRATCH/hn_logs/held/MSEgap/code/smoke/same.out: old vs new oh1.py on OH1v4 (CE): v1 default arm, the v2/r3 arm dicts, v4 arms 1–4 at CE (ARMSET=v4, ARMI 1–4, SPS, T6, SMOKE) — whole result JSON identical (seconds excluded) for every arm, 'UNCHANGED PATHS PASS'; wrapper_same.out: run_oh1.sh old vs new under ARMSET=v1/v2/v3, v4 CE ARMI 1–4 and v4 MSE ARMI 1–3 print identical command/arm lines, 'WRAPPER SAME: PASS'. The RUN lines' remaining settings (T6=1 sets SPS=8 by the unchanged line; SMOKE=20; YSTEPPRINT, read by unchanged oh1.py code; YSEEDS; OUT_V4; YCONMD5 pin) reach only lines the diff leaves unchanged. No new dry run was needed.
QUOTE: bs_optimizer/bench/oh1.py | so every earlier arm takes exactly the old path (checked: identical result JSON
RUN: oh1v4_smoke | SMOKE=20 ARMSET=v4 ARMI=1 T6=1 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh
RUN: oh1v4_T6_a1 | ARMSET=v4 ARMI=1 T6=1 YLOSS=ce OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_T6 YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 100
RUN: oh1v4_T6_a2 | ARMSET=v4 ARMI=2 T6=1 YLOSS=ce OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_T6 YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 100
RUN: oh1v4_T6_a3 | ARMSET=v4 ARMI=3 T6=1 YLOSS=ce OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_T6 YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 100
RUN: oh1v4_T3c | ARMSET=v4 ARMI=4 SPS=8 YLOSS=ce OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_T3c YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_smoke | SMOKE=20 ARMSET=v4 ARMI=1 T6=1 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh
RUN: oh1v4_T6_a1 | ARMSET=v4 ARMI=1 T6=1 YLOSS=ce OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_T6 YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 100
RUN: oh1v4_T6_a2 | ARMSET=v4 ARMI=2 T6=1 YLOSS=ce OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_T6 YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 100
RUN: oh1v4_T6_a3 | ARMSET=v4 ARMI=3 T6=1 YLOSS=ce OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_T6 YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 100
RUN: oh1v4_T3c | ARMSET=v4 ARMI=4 SPS=8 YLOSS=ce OUT_V4=$SCRATCH/hn_logs/bso_OH1_v4_T3c YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a1_s5 | ARMSET=v4 ARMI=1 YSEEDS=5 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a1_s6 | ARMSET=v4 ARMI=1 YSEEDS=6 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a1_s7 | ARMSET=v4 ARMI=1 YSEEDS=7 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a2_s5 | ARMSET=v4 ARMI=2 YSEEDS=5 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a2_s6 | ARMSET=v4 ARMI=2 YSEEDS=6 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a2_s7 | ARMSET=v4 ARMI=2 YSEEDS=7 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
RUN: oh1v4_ce_a3_s5 | ARMSET=v4 ARMI=3 YSEEDS=5 SPS=1.5 YLOSS=ce YCONMD5=8a2fa97a622da0dda1487d7a9c71fba9 ./run_oh1.sh 600
BENCH_TREE: a8d7697095071958036aa54d894c582c66a1a51c
CODE: PASS
SIGN gate=OH1v4 role=code rule=CODE verdict=PASS by=code_auditor:cam contract_md5=8a2fa97a622da0dda1487d7a9c71fba9 bench_tree=a8d7697095071958036aa54d894c582c66a1a51c runs=35e05f4f3d599965f58b6e142d28fcf8 items=R-H1,R-H1b
