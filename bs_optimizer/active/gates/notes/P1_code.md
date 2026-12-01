# Code audit note: P1 (MSE scale vs cap), revision 2 (arm 2 removed), 2026-11-29
Auditor: code auditor, fresh instance code_auditor2 (not the author). Calibration: CAL33 blind, MATCH (held/code_auditor2/calibration.md).
Full audit: $SCRATCH/hn_logs/held/P1/CODE_AUDIT.md (md5 cac3d610dd840556de69e5638ec73b99).
Code audited: held/P1/run_oh1.sh 3e11c9e78559dacaa256f3fc3de7c4a9, held/P1/check_p1_repro.sh fef0c0735ea4a0a17af79dd351c468b8, bench/oh1.py 14479047485b9a949d81a3a9d996a0f4 (unchanged).
Contract checked: rev 6.2, md5 80e0284b0df8aad376085a1556e1f965. It still lists arm 2; the revision that drops it is pending.
QUOTE FILE: bs_optimizer/active/inbox/2026-11-29_1434_active-admin_P1-mse-scale-vs-cap.md
QUOTE: `lean=1` is claimed exact (E1/E2), and `jsub=32` equals B. So arm 1 differs from v2 arm 1 only in `edge=none` (no root test, no cap).
QUOTE FILE: $SCRATCH/hn_logs/held/P1/run_oh1.sh
QUOTE: X='"eta":"jvp","xfit":1,"lean":1,"jsub":32'
- F1 (blocking, R-H1): the quoted premise fails.
  - lean's E2 transport differs from the full path by 2.4e-4 relative at k=3 (κ(λ)·eps, not float eps).
  - With edge=none and no cap at all, lean=1 vs lean=0 differ by 8.4e-3 in held loss at k=20, and η differs by O(1) from k=13 (CPU, seed 5; held/code_auditor2/{e2check,lean_nocap}.py). TESTED.md's "amplified through the cap" is wrong.
  - So the 1e-6 20-step check (PCHK lean=1) will fail on GPU, and arm 1 carries an unstated perturbation against v2.
  - Fix: lean=0 in arm 1 and PCHK (bitwise v2 on CPU, worker T4), with the contract text and F/step updated; or the admins replace the tolerance with a measured run-noise bound.
- Estimators (13 listed in CODE_AUDIT.md): the λ reading, uᵀGu (MSE), O4 η*, GN transport and published SOAP agree with their definitions or named truncations.
  - Stand-ins held equal across the compared arms: gain=const β₁, the inherited pi1 λ averaging (bias underived), the raw xfit numerator.
  - Non-blocking labels: E2 for arm 1; lamavg=pi1.
- v3 path unchanged: PASS (base = HEAD, label byte-identical, guarded lines, harness IDENTICAL).
- Repro design run_oh1(arm, 20, make_pool(600)): PASS. It is correct and needed, because make_pool(20) changes y.
# Delta: revision 3 (run_oh1.sh 82d40aaef0d6cd06aad3c7aede94caae, check_p1_repro.sh 3342504eea0a18cb639f471d34139061); CODE_AUDIT.md md5 now 600be4dd81a2a571ce322ab9bec2c508
QUOTE FILE: $SCRATCH/hn_logs/held/P1/run_oh1.sh
QUOTE: X='"eta":"jvp","xfit":1,"lean":0,"jsub":32'
- F1 fixed. On CPU, PCHK and arm 1 are BITWISE equal to v2 arm 1's keys (arm 1 with edge none), checked by held/code_auditor2/rev3.py.
- The E2 and lamavg=pi1 labels are in SUMLBL. The v1/v2/v3 paths are unchanged.
- At commit: re-pin YCONMD5 and the "rev 6.2" text to the contract's rev 7.1 (on disk it is still 80e0284b…).
CODE: PASS

# Code audit, P1 rev 12.2 (cheap R estimates) — code_auditor:code3, 2026-11-30 (supersedes everything above; last line counts)
Contract: bs_optimizer/active/inbox/2026-11-30_P1-cheap-R-rev12.2.md, md5 294b7e53884f96d1b11de82705ce623c.
Code: held/P1/code/bs_optimizer/bench/p1_rough.py d9a390ea1abfb4eaaeea23d4458b5608 and run_p1.sh 53fd78b412a96bd679e9674d59f6348e (both new); TRACE.md ba7b66a9…; INPUT_MD5S.txt. Read in full. Bench files it imports are unchanged: rootR 2b5086e0, series 3ee90f93, bso 567a977a, stepgap 8d397113, diag e8510814, yardstick_seq 4e4526aa, a1s1b_red 974d947d, a1s3_split dd0ce4ed. Theory admin's R-H1b trace: P1_theory.md, committed.

## R-H1 / R-H1b: the estimator against its definition. PASS
- Every quantity is an estimate of ρ(u) and labelled so (CAND_LABEL, ref.label); nothing is called R.
- The root test is `rootR.radius_from_norms` on per-order norms summed over the point set. For "order K" it uses K+1 entries, as the rootR docstring says and as `a1s1b_red.rho_of` does.
- r_lin is measured but excluded from the choice (CHOOSABLE omits it; closed/SUMMARY:24). The carry is r·|z₁(u_s)|/|z₁(u_j)|, the formula of oh1.py:419–420 and 457–458.
- u_GN is `stepgap.cg` for G d = −g from 0, with G_B and g_B on the same B_j, so it stays in range(G_B) and is the least-norm solution (E9). Its true residual |Gu+g|/|g| is logged.
- The replay follows `a1s3_split.py`'s loop. d_SOAP is a float32 difference, as a1s3_split.py:124, so the pinned torch.equal checks at CE θ_150/θ_500 are like for like.
- The reference (contract-defined) is the pool plus the batch. Summing norms makes it ≈ min(pool, batch radius). Batch candidates therefore read ≥ ~1 wherever the batch radius is the smaller one; the TRACE states this and logs pool_only_rho32. A property of the contract's reference, not a code fault.
- Divergence logging (E10.5): any non-finite coefficient, radius, ratio or loss is recorded as "(i) left R or unclassified", and the choice is withheld. No step is taken. PASS.
- Flops: series_flops is the oh1.py:103–105 formula. The contract's per-step costs are reproduced (3.0 / 30.5 / 72 / 10.6 / 106.3 F).
- CPU smoke (K=20, smoke labels): 4 points, nonfinite 0, and the choice is printed as "PARTIAL or SMOKE: not a result". Correct.

## Blocking (CODE: FAIL)
- **C1. run_p1.sh line 18 requires `GATE` in its environment. The staged gate v5.1 never gives it.**
  - runq.sh runs the child under `env -i` with KEEP = PATH, HOME, SCRATCH, LANG, LC_ALL, PYTHONPYCACHEPREFIX, CUDA_VISIBLE_DEVICES, NODE_LANE, REPRO_LOG, RUNQ_LOCK, plus the command's own VAR= words (G1 stage runq.sh:114–118).
  - gate_check refuses `GATE=` as a command word (BAD_VAR; checked in my G1 clone: "command sets GATE (not allowed in a gated command)").
  - So after G1 the wrapper aborts on every run.
  - Fix: drop the requirement. Record the gate from runq.log's own line for this run: runq.sh writes `… GATE OK <ID> label=<LABEL> … host=<h> pid=<runq pid>`, and the runq pid is field 2 of the lock owner the wrapper already reads at line 63. Abort if that line is absent.
- **C2. run_p1.sh keeps the old inline repro check** (lines 32–33, 68–72: newest log by name, one grep, mtime). G1 replaces it in every wrapper with the one verifier.
  - Fix: `RO=$(./repro_ok.sh "${REPRO_LOG:-}") || abort "${RO#REPRO NOT OK: }"; echo "$RO" | tee -a "$P"`, as run_a1s3.sh in the G1 stage.
  - With the old check, a log without the trailer, or another node's renamed log, passes.

## Required wording for the RUN lines (not a code change)
- The active and code notes' RUN lines must be the v5.1 shape, started in bench by runq or the runner, for example:
  - `RUN: P1_rough_smoke | YMODE=smoke YOUT=$SCRATCH/hn_logs/bso_P1_rough_smoke YCONMD5=294b7e53884f96d1b11de82705ce623c ./run_p1.sh`
  - `RUN: P1_rough | YOUT=$SCRATCH/hn_logs/bso_P1_rough YSMOKE=$SCRATCH/hn_logs/bso_P1_rough_smoke YCONMD5=294b7e53884f96d1b11de82705ce623c ./run_p1.sh`
- These shapes pass gate v5.1's cmd_shape in the clone. Note: no GATE= or RUNQ_LOCK= words (the runner sets those).
- The contract's "Command" line (`bs_optimizer/bench/runq.sh P1_rough bs_optimizer/bench/run_p1.sh`) is not the runq form v5.1 accepts: runq.sh must run as ./runq.sh in bench.
- In the clone (G1 stage plus these two files committed), gate v5.1 reports no import, pin or bench problem for run_p1.sh.

## Device (worker's flag): recommended, non-blocking
- yardstick_seq picks cuda whenever one is visible (yardstick_seq.py:32). Through runq/runner the lane's CUDA_VISIBLE_DEVICES selects the GPU, which is intended.
- The 7 s ungated use of login05's GPU came from a hand-run smoke outside runq. That is a process issue (smokes that touch a GPU go through runq), not a wrapper bug.
- Recommended: p1_rough.py aborts if `YDEV` is set and differs from ys.DEV. run_p1.sh passes `YDEV=cuda` and records DEV. A CPU smoke sets `CUDA_VISIBLE_DEVICES= YDEV=cpu`.

## Minor
- TRACE cites a1s3_split.py:84–103 for the replay; the loop is at about lines 110–125 of a1s3_split.py (dd0ce4ed). Documentation only.

## md5s covered, and the bench tree
d9a390ea1abfb4eaaeea23d4458b5608  bs_optimizer/bench/p1_rough.py (held/P1/code)
53fd78b412a96bd679e9674d59f6348e  bs_optimizer/bench/run_p1.sh (held/P1/code)
- Bench tree: not yet signable. Real HEAD d2a4ee9 has bench tree be5381fd1790cfccaabd6f89848aeb4f6558959b, which has neither G1 nor P1 installed.
- The run tree exists only after G1 (with its F1/F2 fixes) and P1 (C1, C2 fixed) are committed. The code auditor then re-signs with that BENCH_TREE, the RUN lines and a SIGN line.
- The G1-clone tree faa1de60… is a clone with a patched REPO line, for testing only.
CODE: FAIL

## Re-check (code_auditor:code3, 2026-11-30): my findings C1, C2 and the device item only
Files: held/P1/code/bs_optimizer/bench/p1_rough.py 17d03d052f4663b9e357c35138b0a49c and run_p1.sh 7fb7afd486502a18a9668a04fb7ce43e.
- **C1 fixed.**
  - run_p1.sh:19 requires `GATE` in the environment, and G1's round-2 runq.sh (94194ea1…, audited PASS in G1_code.md) exports exactly that validated id to the gated child, never for check_repro.
  - A command still cannot set GATE (BAD_VAR).
  - run_p1.sh records the id (line 68) and leaves the decision to runq/gate_check.
- **C2 fixed.** run_p1.sh:70 is `RO=$(./repro_ok.sh "${REPRO_LOG:-}") || abort …`. The inline grep and mtime check are gone; repro_ok.sh and runq.sh are added to FILES for provenance.
  - Lines 33–34, choosing the newest log by name and checking the host from the name, remain only as the default for REPRO_LOG. The runner passes the lane's own log. The verification is repro_ok.sh's, which reads the host from the content.
- **Device (SWARM_SETUP §2c):** p1_rough.py:173 exits unless `YDEV` ∈ {cpu, cuda} and equals ys.DEV. run_p1.sh exports YDEV=cuda for both modes. PASS.
  - Limit, non-blocking: yardstick_seq allocates on DEV at import (MASK, the teacher, the held-out draw; yardstick_seq.py:40–98). The check therefore stops a wrong-device run but cannot prevent the seconds of GPU contact on a mis-launched CPU smoke.
  - Fully preventing it needs `CUDA_VISIBLE_DEVICES=` at launch, as §2c says, or a check of `torch.cuda.is_available()` against YDEV *before* importing yardstick_seq. Recommended for all entry scripts.
- **RUN lines:** as in my earlier section (v5.1 shape; no GATE= or RUNQ_LOCK= words).
- Bench tree: re-sign with BENCH_TREE, the RUN lines and a SIGN line once G1 and P1 are committed.
CODE: PASS

### Addendum: run_p1.sh 8d2a3376df7e2d3603f081fa5c0af4d6 (code_auditor:code3, 2026-11-30)
- Diff in effect from 7fb7afd4: repro_ok.sh's output is now captured with 2>&1 and passed into the abort message.
- GATE is still required from the environment (line 19) and recorded (lines 55, 68). repro_ok.sh remains the only repro check (line 70). YDEV=cuda is still exported (line 79).
- p1_rough.py is unchanged at 17d03d052f4663b9e357c35138b0a49c. run_p1.sh is executable (770); G1's repro_ok.sh is now 755.
- The worker reports a clone test up to the first GPU-only step; not rerun by me.
- Files: p1_rough.py 17d03d052f4663b9e357c35138b0a49c, run_p1.sh 8d2a3376df7e2d3603f081fa5c0af4d6.
CODE: PASS

## Signing at the installed tree (code_auditor:code3, 2026-11-30)
DECISION: which estimate of ρ(u) the design's cap uses, on both losses (OH1 v4 and later design steps).
Installed at 2dead95 (after G1 at d0956ae). Every file I passed is at HEAD with the md5 I passed: p1_rough.py 17d03d05…, run_p1.sh 8d2a3376…, plus G1's repro_ok.sh df722110…, runq.sh 94194ea1… and gate_check.py f892bad1…. The wrappers are 100755, and gate_check.py --repro is OK at this tree. The R-H1 and R-H1b items of this note (estimators against their definitions, the theory-to-code trace for every quantity the run computes) stand as passed above. The RUN lines below are the v5.1 shape: started in bench by runq.sh or the runner; GATE and RUNQ_LOCK come from the runner, never from command words; YDEV=cuda is exported by run_p1.sh; the smoke must end with P1 SMOKE OK before the full run, which run_p1.sh checks itself. These RUN lines must be copied verbatim into P1_active.md, and the active R-H00 SIGN re-signed with the same runs= value, or the gate refuses (the code and active RUN lines must be identical).
BENCH_TREE: c317fda5cf74a287bd9eaab513ca6cb02e1a92d5
RUN: P1_rough_smoke | YMODE=smoke YOUT=$SCRATCH/hn_logs/bso_P1_rough_smoke YCONMD5=294b7e53884f96d1b11de82705ce623c ./run_p1.sh
RUN: P1_rough | YOUT=$SCRATCH/hn_logs/bso_P1_rough YSMOKE=$SCRATCH/hn_logs/bso_P1_rough_smoke YCONMD5=294b7e53884f96d1b11de82705ce623c ./run_p1.sh
QUOTE: bs_optimizer/bench/run_p1.sh | export YDEV=cuda YSEED=5 YK=600 YNPOOL=256 YPOOLSEED=31041 YCGIT=64 YCLAG0=6
CODE: PASS
SIGN gate=P1 role=code rule=CODE verdict=PASS by=code_auditor:code3 contract_md5=294b7e53884f96d1b11de82705ce623c bench_tree=c317fda5cf74a287bd9eaab513ca6cb02e1a92d5 runs=c1013a5e5a94bb04a627368a7fd0e413 items=R-H1,R-H1b

## Re-sign at the final bench tree (code_auditor:code3, 2026-11-30)
The bench tree moved from c317fda5… to 7b758b789dc514994eb3968d535895816c350ad2 at 58dc4c3, only by P6's install: bso.py (run_muon added; the SOAP, Adam and bso paths and main's arithmetic are unchanged, as audited in P6_code.md), muon_replay.py, sweepM.sh and sweepM_summary.py. No file this task runs or imports changed its behaviour for this task. Its own files are at the md5s I passed, and gate_check.py --repro is OK at 7b758b789dc514994eb3968d535895816c350ad2. The RUN lines above are unchanged, so runs= is unchanged. The R-H1 and R-H1b items stand. bso.py is now 6e264a04… in this task's provenance where it is imported.
BENCH_TREE: 7b758b789dc514994eb3968d535895816c350ad2
CODE: PASS
SIGN gate=P1 role=code rule=CODE verdict=PASS by=code_auditor:code3 contract_md5=294b7e53884f96d1b11de82705ce623c bench_tree=7b758b789dc514994eb3968d535895816c350ad2 runs=c1013a5e5a94bb04a627368a7fd0e413 items=R-H1,R-H1b

## Re-sign after the OH1v4_MSE install (code_auditor:cam, fork of the code master, 2026-11-30)
RULES_AT: 1919c28 HEAD: ffc3f65 FRAME_DIFF: read
Frame diff 1919c28..ffc3f65 read: CHARTER.md appendix (node 62316800 approval; future nodes need the owner's yes) and SWARM_SETUP.md §0c (housekeeping forks, debt_check.py). Neither changes what a code re-sign checks.
The bench tree moved from 7b758b789dc514994eb3968d535895816c350ad2 to c5dd2e7ae1cfdddbce01ae0481f64d0255c25aff at 9d2e525, which changed only bench/oh1.py (now e45a02ca) and bench/run_oh1.sh (now 2777ac4c); git diff --stat 9d2e525^ 9d2e525 -- bs_optimizer/bench lists those two files and nothing else. The files this task runs or imports, traced from run_p1.sh as gate_check.import_state does, are run_p1.sh, p1_rough.py, a1s1b_red.py, a1s3_split.py, bso.py, diag.py, rootR.py, series.py, stepgap.py, yardstick_seq.py, repro_ok.sh, runq.sh, check_repro.sh and gate_check.py; neither oh1.py nor run_oh1.sh is among them, and none of them imports or calls either. p1_rough.py mentions oh1.py only inside comments and provenance strings (p1_rough.py:26, 237, 242, 256, 541: line citations such as "oh1.py:103-105"); those citations no longer point at the cited code in either the old or the new oh1.py (already stale before this install), which is a documentation fault with no effect on any computed number, noted for the next P1 revision and not blocking. run_p1.sh pins no md5 of oh1.py; its clean-tree check is scoped to bs_optimizer/bench plus the contract and is satisfied at a committed HEAD. The contract bs_optimizer/active/inbox/2026-11-30_P1-cheap-R-rev12.2.md is still md5 294b7e53884f96d1b11de82705ce623c, and the active note's RUN lines are unchanged: md5 of the sorted RUN lines (gate_check.runs_md5) recomputed as c1013a5e5a94bb04a627368a7fd0e413, equal to the runs= value signed before. The R-H1 and R-H1b findings of the earlier passes stand unchanged, since no estimator code on P1's path changed.
QUOTE: bs_optimizer/bench/run_p1.sh | FILES="run_p1.sh p1_rough.py repro_ok.sh runq.sh a1s1b_red.py a1s3_split.py rootR.py series.py stepgap.py bso.py diag.py yardstick_seq.py"
RUN: P1_rough_smoke | YMODE=smoke YOUT=$SCRATCH/hn_logs/bso_P1_rough_smoke YCONMD5=294b7e53884f96d1b11de82705ce623c ./run_p1.sh
RUN: P1_rough | YOUT=$SCRATCH/hn_logs/bso_P1_rough YSMOKE=$SCRATCH/hn_logs/bso_P1_rough_smoke YCONMD5=294b7e53884f96d1b11de82705ce623c ./run_p1.sh
BENCH_TREE: c5dd2e7ae1cfdddbce01ae0481f64d0255c25aff
CODE: PASS
SIGN gate=P1 role=code rule=CODE verdict=PASS by=code_auditor:cam contract_md5=294b7e53884f96d1b11de82705ce623c bench_tree=c5dd2e7ae1cfdddbce01ae0481f64d0255c25aff runs=c1013a5e5a94bb04a627368a7fd0e413 items=R-H1,R-H1b

## Post-install re-sign at bench tree 257b8239 (code_auditor:cam fork, 2026-11-30, after e22c34b + 9c61951)
RULES_AT: 1919c28 HEAD: 5ed134c FRAME_DIFF: read
Frame diff 1919c28..HEAD read: CHARTER appendix (node approvals: every new allocation needs the owner's yes; signed work moves at once; the OH1v4_MSE node) and SWARM_SETUP §0c (standing jobs by housekeeping forks, debt_check.py). Neither changes the code-audit criteria for P1. Evidence: the tree diff c5dd2e7a..257b8239 adds or changes only run_tb.sh, sweepM.sh, sweepM_summary.py and tb_split.py (P6 steps A-C and Tb installs). P1's RUN-command closure, computed as gate_check.import_state walks it from run_p1.sh, is a1s1b_red.py, a1s3_split.py, bso.py, check_repro.sh, diag.py, gate_check.py, p1_rough.py, repro_ok.sh, rootR.py, run_p1.sh, runq.sh, series.py, stepgap.py, yardstick_seq.py: none of the four changed files is in it, and none of its files changed. The contract 2026-11-30_P1-cheap-R-rev12.2.md still has md5 294b7e53884f96d1b11de82705ce623c, and the runs= md5 of the active note's RUN lines equals the code note's (c1013a5e5a94bb04a627368a7fd0e413). The earlier R-H1 and R-H1b findings stand unchanged; this section only rebinds the sign to the new tree.
QUOTE: bs_optimizer/bench/p1_rough.py | Env: YOUT and YDEV (required; YDEV must equal the device yardstick_seq picks)
RUN: P1_rough_smoke | YMODE=smoke YOUT=$SCRATCH/hn_logs/bso_P1_rough_smoke YCONMD5=294b7e53884f96d1b11de82705ce623c ./run_p1.sh
RUN: P1_rough | YOUT=$SCRATCH/hn_logs/bso_P1_rough YSMOKE=$SCRATCH/hn_logs/bso_P1_rough_smoke YCONMD5=294b7e53884f96d1b11de82705ce623c ./run_p1.sh
BENCH_TREE: 257b823929b26e54ed81652b124f3aa139475a1e
CODE: PASS
SIGN gate=P1 role=code rule=CODE verdict=PASS by=code_auditor:cam contract_md5=294b7e53884f96d1b11de82705ce623c bench_tree=257b823929b26e54ed81652b124f3aa139475a1e runs=c1013a5e5a94bb04a627368a7fd0e413 items=R-H1,R-H1b

## Code re-sign at bench tree f15cb84c (code_auditor:cam fork, 2026-11-30, after the P7 rev 5.1 install 4a2bc98)

RULES_AT: 1919c28 HEAD: 82a51eb FRAME_DIFF: read

Frame diff 1919c28..HEAD read: CHARTER appendix (node approvals per allocation; signed work moves at once; node for OH1v4_MSE) and SWARM_SETUP §0c (standing jobs by forks, debt_check). None changes what a code audit checks. Tree diff 257b823929b26e54ed81652b124f3aa139475a1e..f15cb84c54181d4f809527de8357b095662128cf touches only bench/a1late.py and bench/run_a1late.sh (P7 rev 5.1). The file closure of this task's RUN commands, computed with gate_check's own import_state rules (entries plus the bench files they import or name, comments excluded), contains neither file, so every file this task runs is byte-identical to the one signed at 257b8239. Contract md5 and the RUN-line set are unchanged; this section only moves the binding to the new tree.

QUOTE: bs_optimizer/bench/p1_rough.py | Env: YOUT and YDEV (required; YDEV must equal the device yardstick_seq picks)

RUN: P1_rough_smoke | YMODE=smoke YOUT=$SCRATCH/hn_logs/bso_P1_rough_smoke YCONMD5=294b7e53884f96d1b11de82705ce623c ./run_p1.sh
RUN: P1_rough | YOUT=$SCRATCH/hn_logs/bso_P1_rough YSMOKE=$SCRATCH/hn_logs/bso_P1_rough_smoke YCONMD5=294b7e53884f96d1b11de82705ce623c ./run_p1.sh

BENCH_TREE: f15cb84c54181d4f809527de8357b095662128cf
CODE: PASS
SIGN gate=P1 role=code rule=CODE verdict=PASS by=code_auditor:cam contract_md5=294b7e53884f96d1b11de82705ce623c bench_tree=f15cb84c54181d4f809527de8357b095662128cf runs=c1013a5e5a94bb04a627368a7fd0e413 items=R-H1,R-H1b

## Re-sign at bench tree a8d76970 after the MSEgap install (code_auditor:cam fork, 2026-11-30)
RULES_AT: 1919c28 HEAD: 6e70ddf FRAME_DIFF: read
Frame diff since 1919c28 read (CHARTER appendix 2026-11-30 node, staging, R-not-the-focus, structural/wording/code, approval-before-node, smokes-on-login, GPU-fill, masters, do-not-optimize-for-one-problem entries; SWARM_SETUP 0c housekeeping and the run-plan rules); none changes what a code signature binds under the installed gate v5.1. Commit 7195553 installed MSEgap's code; the tree diff f15cb84c..a8d76970 touches only oh1.py, run_oh1.sh, mse_gap_onestep.py, mse_gap_sched.py, mse_gap_sched_s5.json and mse_gap_sched_s6.json. The file closure of this task's RUN commands (entry run_p1.sh, computed with gate_check's import/name-reference rule over the installed bench) contains none of these files; the textual mentions of oh1.py in a1late.py, tb_split.py and p1_rough.py are comments (flop-convention citations), not imports. Contract md5 and RUN lines are unchanged since the last CODE SIGN, so this sign carries that audit to the new tree with only bench_tree changed.
QUOTE: bs_optimizer/bench/run_p1.sh | #   ./check_repro.sh   (once, this node, after the last bs_optimizer/bench commit; verified here by ./repro_ok.sh)
BENCH_TREE: a8d7697095071958036aa54d894c582c66a1a51c
CODE: PASS
SIGN gate=P1 role=code rule=CODE verdict=PASS by=code_auditor:cam contract_md5=294b7e53884f96d1b11de82705ce623c bench_tree=a8d7697095071958036aa54d894c582c66a1a51c runs=c1013a5e5a94bb04a627368a7fd0e413 items=R-H1,R-H1b
