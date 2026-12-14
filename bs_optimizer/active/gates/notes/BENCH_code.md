# BENCH code review — code expert fork, job 20261214-003545_NONE_bench_review_53ad

Range ee4a833874a5..f0220de0043b under bs_optimizer/bench/ (diff md5 30559fcffc735446bcee3e5b17e8626c, recomputed, matches). One code commit: 1d382e4 (D1 code_r01 install). Files: bso.py 9b09d4b0, d1_scale.py ac3bb8cf, run_d1.sh 069b0dd7, the md5s the code_r01 review signed (D1_code.md). Contract: D1 rev 2.7, md5 44052316d1a90c49f785e0e27568ba36 (on disk matches both pins). Read only: diff, installed source, contract, run_task.py, check_repro.sh, repro_ok.sh. Nothing run on a GPU.

QUOTE: bs_optimizer/active/inbox/2026-12-01_1243_active-admin_D1-o4-scale-on-muon-rev2.7.md | a mismatch stops the run with `POOL MD5 MISMATCH`.

## bso.py
- Additions only: pool_md5, tf32_flags, tf32_set, make_pool_at; pool md5 and flags in the Muon state meta and in the result JSON; one print. make_pool and the ARM line are unchanged and no random draw is added, so check_repro's parse and number are not touched. New JSON keys do not collide with floor, P, F, res.
- make_pool_at restores the matmul precision and both flags, also on an exception. On a mismatch it prints the column-0 INVESTIGATE line and raises before returning the pool. A missing md5 off the CPU raises.

## d1_scale.py against contract rev 2.7
- L80: POOL, replay 150 -> 160 and muon_step (lr set, loss, backward, m, step) run at TF32 on; each phase is logged and the flag restored.
- L81: the pin 718b0b1b... is used in every non-smoke mode. YPOOL_MD5 is refused outside smoke before OUT is created. On a mismatch: no replay, no readout, complete stays False, exit 9.
- L82: the flag is False for the D/A/F draws and all readouts (asserted at the top of run_measure).
- Rules (1), (2), estimators and predictions are untouched by the diff.
- Non-finite: a NaN replay diff, a non-finite loss at a scored step, a bad rho_hat_32, a non-finite eta or cos2 all reach stop(). Two older gaps below; neither is introduced by this diff.

## run_d1.sh
- Pins the rev 2.7 contract and its md5; FILES gains diag.py (stepgap imports it); YPOOL_MD5 is unset on a gated run; the POOL MD5 and TF32 lines reach the provenance file and the run log.
- The runq lock-owner check is gone, as the contract's RUN PLAN "Code needed" (iii) asks. run_task.py holds the lane lock and checks the gate. A hand launch of the wrapper now has neither.
- REPRO_LOG path under run_task.py checked in source: check_repro.sh itself launches through runq.sh, so the runq.log START/END pair and trailer that repro_ok.sh reads exist. Not exercised by a run.

## Findings (none blocking)
1. d1_scale.py:389 (older): dmax is a Python max over per-tensor maxima, which ignores a NaN that is not first. A NaN loss at an earlier step makes every tensor NaN, so reaching this needs one tensor alone to overflow at the last step. A finite check on the replayed parameters closes it.
2. d1_scale.py:537 (older): shapef's three L_A values on set A are not checked for finiteness; record only, no rule reads them. The contract says a non-finite diagnostic gives INVESTIGATE.
3. run_d1.sh:19 (older): an abort after the provenance file is written (dirty tree, repro, pin) leaves it, and the contract's fixed YOUT path then refuses a rerun of that label until the file is moved.

CODE: PASS

## Range f0220de0043b..63dc84f84e2a, code expert fork, job 20261214-004949_NONE_bench_review_4021
Diff md5 cce1d08eac1d0dd2aa53faadb5e2e386 (recomputed, matches). One code commit: da3872d (D4 code_r01 install). Installed d4_onestep.py 29675253, run_d4.sh 61c7257a, smoke_d4.sh d9e77f2d are the files the code_r01 review covered (D4_code.md). Contract: D4 rev 2.8, md5 c1c77993d0fbb6e14c9ea96851dbfaef (file name keeps rev2.7). Nothing run on a GPU by this review.

QUOTE: bs_optimizer/bench/d4_onestep.py | "indeterminate" % (k, mev_, float(torch.trace(QC)), float(torch.trace(QS_full))))

### Checked
- Refusals before any write: every wc_refuse and wc_check in run_d4.sh precedes wc_begin, the first mkdir or write. d4_onestep.py refuses a mismatched mode, a bad size and an existing results.json before writing.
- Non-finite: a leave-one-out target, D_X difference, bias, variance or h that is not finite raises exit 3 (NONFINITE); a non-finite arm loss, decrease, Phi_1 or r_lin stops at its batch; rho_hat_32 NaN or <= 0 raises exit 2. The wrapper turns both into exit 6 and prints no 'D4 OK'.
- per_tensor_grams without AEs keeps its 5 returns, which s5c_readout.py (the only importer) uses; every d4 name it reads exists.
- Smoke of the installed files: node log d4_smoke_cpu_r26, exit 0, 'SMOKE OK' (smoke_r26/run_20261214_085039_1349422). Tiny model: code paths only.

### Findings
1. MUST. d4_onestep.py:1280: tr Q_C and tr Q_Sigma are printed only inside the INVESTIGATE line of a non-PD state, and results.json does not hold them or the M they come from (checked on the smoke results.json, k=10 and k=20). Contract rev 2.8 L22 lists both as printed per state. D4_theory.md predicts tr Q_C / tr Q_Sigma in 0.015-0.06 (80%) and M positive definite at all 4 states (95%), so the gated run would leave that prediction unscoreable without a GPU rerun. Fix: print and save both traces at every state. The code_r01 review and this smoke did not catch it.
2. Non-blocking. d4_onestep.py:715: e12_resolve no longer applies the 1e-4 floor to a resolved negative, which also changes s5c_readout.py:602. It matches E12 (d) as measerr.resolve does.

CODE: FAIL

## Range 63dc84f84e2a..48074d6637f5, code expert fork, job 20261214-015054_NONE_bench_review_b730
Diff md5 335430f40ee75fd2185280eba07ec3f7 (recomputed, matches). One code commit: 5b10459 (q1.r1 code_r01 install), two new files, no existing bench file changed. Installed q1r1_parts.py 08d00e33 and run_q1r1.sh 360f6a87 are byte-identical to the staged files signed in q1.r1_code.md (MD5SUMS md5 af06a8ae). Contract: q1.r1 v2, md5 8f0e5fc8540a2686d6519feda99ccacc (recomputed). Read only: both files, wrap_common.sh, run_task.py, the contract. No run in this review (the staged files' CPU smoke is in q1.r1_code.md).

QUOTE: bs_optimizer/active/inbox/2026-12-13_q1.r1.md | - **Stop:** reproduction or step-rebuild check fails (a bug: fix, do not read); smoke projection above 1 h for one seed (cut read steps to 22, 52, 97 and say so).

### Checked
- Contract: replay rates, read calls, sets D/A/S and seeds, the five corners, CG residual rule, identity, reading and seed rules, saved per-sequence losses and corner tensors, and the printed rebuild residual and m-outside-range share are all in the code. Every bench module it imports is in WC_FILES; the files exist.
- Under run_task.py: the four RUN lines match the wrapper's arguments; GATE and REPRO_LOG reach it; a non-zero python exit becomes wrapper exit 6 and is recorded as is.
- Refusals before any write: every wc_refuse, wc_check_* in run_q1r1.sh precedes wc_begin, the first mkdir or write. The GPU run needs the smoke's 'Q1R1 SMOKE OK' and the same q1r1_parts.py md5.
- Non-finite: held-out replay gate, v check and step rebuild stop (NaN fails `<=`); a non-finite line point inside the estimate and a non-finite decrease of any scored point stop with INVESTIGATE (exit 7); a non-finite CG residual marks the corner unsolved, and its step then stops at scoring.

### Findings (none blocking)
1. q1r1_parts.py:437-440: the reach-only point does not check its values: line() turns a non-finite loss on A into inf, and dec on S is stored without a finite check. No reading rule uses the point, and its grid lies at or below about 1.1 times the line optimum already searched, so a case is unlikely. Add the same finite check as score() at the next code change.
2. run_q1r1.sh:47: a failed or timed-out run leaves provenance.txt in its output folder, so the same RUN line refuses until the folder is moved.
3. Not code: q1.r1_theory.md says the numeric PREDICT lines are written at the code audit and before any run; the note holds none yet (theory's item).

CODE: PASS

## Range 48074d6637f5..7ac3cc2828df, code expert fork, job 20261214-015621_NONE_bench_review_2b95
Diff md5 949e2e8db73f0d0b39c49e09667ff2c0 (recomputed, matches). One code commit: f1bb815 (D4.u2 code_r01 install). Installed d4_onestep.py 14a855ac and d4_gain_split.py cfe8b5fb are the files D4.u2_code.md signed. Contracts: D4.u2 (theory/inbox/D4.u2.md) and, for the run d4_onestep.py keeps serving, D4 rev 2.8. No run in this review (the signed files' CPU tests are in D4.u2_code.md).

QUOTE: bs_optimizer/theory/inbox/D4.u2.md | (i) identity check: the mean over b of Φ_b at A0 and A1 reproduces the saved batch means to 1e-6 relative (and these the log's printed values to 1e-4); a failure is a code fault and nothing is read.

### Checked
- d4_onestep.py: the diff is the docstring, the YD4DUMP check and one save block. The block writes the arrays the arm loop used (L1213-1216: xd_m, xd_b, Gmm, Y, C, gI_loo, c) and changes no number. It runs after the arm loop's non-finite stop, so no state with a non-finite arm value is dumped.
- d4_gain_split.py against Method 2: phi_b equals the arm loop's phi; grad_b, k_i, g_u, the jackknife, the gbar contrast, the maximiser over per-tensor gains and the A / B / neither reading match the contract.
- Refusals before any write: YD4DUMP is checked at import, before cmd_onestep makes OUT. d4_gain_split.py writes no file; it refuses a missing input, a dump run without 'D4 OK' and a dump whose md5 is not the run's.
- Non-finite: a NaN in any array entering Phi_b, or in a saved or printed mean, fails the identity check (exit 2, nothing read); a NaN sum or curvature fails the sum k_i check or refuses. One field is outside these checks (finding 1).
- The d4u2_split command in the draft record matches the script's arguments; the default reference log is the one the contract names.

### Findings (none blocking)
1. d4_gain_split.py:214-216: the saved gI_oneblock is not checked for finiteness, and the identity check does not use it. A NaN there gives max(0.1, nan) = 0.1, so the outcome A or B would be read against 0.1 alone. The producer's value is trP.sum()/(trP.sum() + trS_full.sum()), and a NaN in those sums also reaches gI_loo and stops the A1 arm, so a dump from a passing run is not expected to hold one. Add a refusal on a non-finite gbar at the next code change.
2. d4_gain_split.py:32: YDEV defaults to cpu instead of being required. The signed d4u2_split command sets none (D4.u2_code.md observation 1).
3. Outside this range: the tr Q_C / tr Q_Sigma must finding of the f0220de..63dc84 section still stands in d4_onestep.py at this HEAD; it is task BENCH.f1.

CODE: PASS

## Range 7ac3cc2828df..c3deff7b734a, code expert fork, job 20261214-020843_NONE_bench_review_4e41
Diff md5 78fb52a557df99b16e18c7f64d486dca (recomputed, matches). Two code commits: 1704115 (gate_check rev7) and f08c678 (its K11 delta). Only bench/gate_check.py changed; the installed file is identical to 792d797, the commit that passed the delta review (Tb_code.md, 'gate_check rev7 delta review', with the clone e2e cases K1-K13, A1-A3, T1). Login node, CPU only; nothing run on a GPU.

QUOTE: bs_optimizer/bench/gate_check.py | # rev7: a quote of a file since moved or merged (no longer committed) is superseded when a LATER quote of the same

### Checked
- The rule does what the header (L14-L18) and the loop comment say: the excuse needs head_read's 'not committed at HEAD' and a non-empty `git rev-list -1 HEAD -- <path>`, then a counted quote placed after it. A never-committed path, a failing git call, a removed quote with no later counted quote, and a later quote that is not found or out of the role's set all refuse. A note still needs one counted quote; found-text and role-set checks are unchanged.
- Refusals before any write: gate_check.py writes no file; the new git call only reads.
- Non-finite values: the change handles no numbers.
- Run at HEAD c3deff7, `--task-start`: Tb passes with the three removed-file quotes warned; OH1v4MSE passes with one.

### Findings (none blocking)
1. gate_check.py:1255 and :1269: the new rule is labelled 'rev7', a label the file already uses for an older bench/__pycache__ rule (L298), and it sits below the existing rev8 one. Rename it at the next change.
2. gate_check.py:1272: the later counted quote need not re-check the same claim or be written after the file was removed. The stated rule allows this (noted in Tb_code.md).
3. Outside this range: the tr Q_C / tr Q_Sigma must finding (range f0220de..63dc84) is task BENCH.f1; this range does not touch d4_onestep.py.

CODE: PASS

## Range c3deff7b734a..3bcf0246105d, code expert fork, job 20261214-021932_NONE_bench_review_697b
Diff md5 27289e376827513739f1a0d1239713e6 (recomputed, matches). One code commit: 93dbb87 (E6S code_r01 install), three new files (e6s.py, run_e6s.sh, test_e6s.py), no existing bench file changed. The installed files are byte-identical to held/E6S/code_r01, signed in E6S_code.md. Contract: E6S rev 2, md5 ed29e98c258df0f1132a7683829880f4 (recomputed, matches the pin). Login node, CPU: the installed test_e6s.py, 'E6S TESTS OK', exit 0. No GPU run.

QUOTE: bs_optimizer/active/inbox/2026-12-14_E6S.md | **Stop condition:** the per-state table of r, R_W and s' in the three metrics with their SEs

### Checked
- Contract: the seven states and md5s, sets and seeds, the metrics M, P~, I and M on half the G set, N, S0, Sm, R_W, s', both jackknives, the lower bound below 2 SE, the four reading rules, the b* and per-tensor records and the saved per-batch and per-chunk terms are all in the code. No training step.
- Refusals before any write: every wc_refuse and wc_check in run_e6s.sh precedes wc_begin, the first mkdir or write. e6s.py refuses a wrong mode, seed or batch size and an existing result file before it makes its output folder.
- Non-finite: check_finite covers the nu check, every term and every statistic of each state and stops with INVESTIGATE (exit 8); the result JSON is written with allow_nan=False.
- Keys: the printed E6SKEY lines match the keys of the PREDICT lines in E6S_theory.md. The CPU wrapper smoke (wrap_smoke_r01, mse, same e6s.py md5) ends 'E6S SMOKE OK', PROVENANCE UNCHANGED.

### Findings (none blocking)
1. e6s.py loaded state (torch.load in main): lambda and u_taken get no finite check. A NaN in lambda makes pinv_of return zeros for that tensor without a stop, and max(urel, nan) drops a NaN from the u record. The states are md5-pinned and the save run checked u, so this is not expected to be reachable. Add check_finite on the loaded tensors at the next code change.
2. run_e6s.sh: only E6S_SMOKE is refused on a gated run. A stray YT, YV, YD, YTEMP or YNOISE would change the teacher; on the GPU the nu check would be what catches it, and the provenance file lists env Y*.
3. e6s.py prints 'E6S OK' into its log, which the wrapper copies to stdout before wc_end. On PROVENANCE CHANGED the output shows 'E6S OK' although the wrapper exits 5; the exit code and the PROVENANCE line are what count.

CODE: PASS

## Range 3bcf0246105d..e5a1b798a82e, code expert fork, job 20261214-022252_NONE_bench_review_5319
Diff md5 4d3c9a53de47ab1ca02a2fc34fb415f7 (recomputed, matches). One code commit: af2390c (E9R code_r01 install), one new file bench/e9r_rounds.py, no existing bench file changed. The installed file is byte-identical to held/E9R/code_r01 (md5 36cef7cb9dc64849226f6f9b4e9ee940), signed in E9R_code.md. Contract: active/inbox/2026-12-14_E9R.md, md5 137c7da16cf97b1633e34942b2129e7a (recomputed, matches the script's citation). Login node, CPU, 4 threads: `--smoke` of the installed file, exit 0, 'SMOKE_E9R OK', 39 s, output folder removed after; three refusals (existing --out, YDEV=cuda, YLOSS=mse) exit before creating a folder. No GPU run. The real run has not been made (no bso_E9R folder).

QUOTE: bs_optimizer/bench/e9r_rounds.py | if not SMOKE and not abs(f23 / F23_VALUE - 1.0) <= F23_TOL:

### Checked
- Contract: a1late.py and d1_scale.py functions are taken by ast under md5 pins; P_inf is the SVD of the mean and tangent directions per block and pair with cut 1e-10, smallest kept and largest cut printed; rounds 1, 2, 6, 12, 50, 200; the four deciding rows and the bufonly and control rows; F23 is reproduced before any row; reference, monotonicity, g_sub and control checks stop with exit 9 and no end state; end states (a) and (b) with the 0.5 ratio clause; the four printed keys match the PREDICT metric names.
- The smoke's records confirm the directly solved span is the installed one (mean and tangent residuals at most 6.3e-15; all reference checks OK). Its F23 value is from a random m and is not read.
- Refusals before any write: the env, existing-output and device checks precede os.makedirs.
- Non-finite values: a non-finite F23 value, reference residual, norm, e_r or g_sub residual stops with exit 9 (the comparisons are written so NaN fails); no end state is reached.

### Findings (none blocking)
1. e9r_rounds.py:375: E9R_M150_RATIO is set to nan when e_6 is exactly 0; the key is then printed and the run ends 'E9R OK'. Not expected to be reachable (e_6 would have to vanish bitwise). Stop on it at the next code change.
2. e9r_rounds.py:59: an unset YDEV is read as cpu instead of being required; the CPU device is still enforced and the signed RUN line sets no YDEV (noted in E9R_code.md).
3. e9r_rounds.py:30: the JSON labels string does not name the g_sub stand-in of the Muon rows; the fact from this run has to say it (noted in E9R_code.md).

CODE: PASS

## Range e5a1b798a82e..f0458dae511f, code expert fork, job 20261214-022703_NONE_bench_review_119b
Diff md5 ecc34c4500c7cc419f26f8ab6486c516 (recomputed, matches). Three code installs: 5f9e383 (A4 code_r02: new a4_switch.py, run_a4.sh), cde6c46 (LSORD code_r02: new lsord_onestep.py, run_lsord.sh), a6e4444 (TF32POOL code_r02: run_s5c.sh, s5c_readout.py). All six installed files are byte-identical to the held staging signed in A4_code.md, LSORD_code.md and TF32POOL_code.md. Contract md5s recomputed: A4 rev 3 99d6c46e, LSORD rev 2 d6e6765a, S5COMMON rev 1.4 da7d0469 (the last two match the wrappers' pins). Login node, no run: bash -n on the three wrappers and an ast parse of the three scripts pass; bench has no uncommitted change. The CPU smokes of the earlier reviews were not rerun.

QUOTE: bs_optimizer/bench/a4_switch.py | ok = all(abs(resid[s]) <= 0.1 * abs(G[s]) for s in SEEDS)

### Checked
- A4 against its contract: the four modes chain on the earlier pass marker and the same a4_switch.py; cells, seeds, stall runs, per-step calls, the d rows (15 post-refresh steps), the residual limit, the share labels, the stall reading r_x and the flop totals are as written. soap.py, bso.py and the six F1c files are md5-pinned.
- LSORD against its contract: states pinned, scales, two caps, same-step rule, E1 to E3, the decision rule and the printed PREDICT keys are as written.
- S5COMMON rev 1.4 L35: the training pool is drawn at TF32 on and checked against 718b0b1b before the overlap count; a mismatch prints the INVESTIGATE line and exits 8 with no reading; run_s5c.sh pins rev 1.4, refuses S5C_SMOKE_POOL_MD5 under GATE and keeps the POOL MD5 lines in the provenance.
- Refusals before any write: in the three wrappers every refusal precedes wc_begin and the first mkdir; lsord_onestep.py refuses a non-empty output folder before any work.
- Non-finite values: A4 marks a non-finite end or step loss, prints INVESTIGATE and exits 8 (the wrapper then exits 6 and prints no OK line); LSORD stops with exit 8 on a non-finite scale, cap or loss and on no usable root-test edge.

### Findings (none a must)
1. lsord_onestep.py:230: du = max(du, x) keeps du when x is NaN, so a NaN in one tensor's m_minus or nu can pass the CE U check. The states are md5-pinned and u itself is covered by the jvp finite check. Make the NaN stop at the next code change.
2. a4_switch.py:489: the replay check reads `r > 1e-4`, which a NaN passes, and rel_diff (L345) can drop a NaN. It needs a non-finite held-out value with finite batch losses, not expected to be reachable. Use `not r <= 1e-4` and `worst` at the next code change.
3. run_lsord.sh: the gated modes do not refuse without GATE (run_a4.sh does). A hand start of mse or ce with an accepted REPRO log would fill bso_LSORD/<mode>, which then blocks the gated run. Runs start through run_task.py.
4. Wording: run_a4.sh exits 6, not 8, when a4_switch.py stops with INVESTIGATE; the line reaches the node log.

CODE: PASS

## Range f0458dae511f..99a474be7a0e, code expert fork, job 20261214-024154_NONE_bench_review_d171
Diff md5 7892f53f334c46256f2f1020901c19af (recomputed, matches). One code commit: b102c66 (D4.m1 code_r02 install): new d4_m1.py, run_d4m1.sh, smoke_d4m1.sh; d4_onestep.py gains the YD4M1 switch (14a855ac to 70ce0ef1). The four installed files are byte-identical to held/D4.m1/code_r02, signed in D4.m1_code.md. Contract theory/inbox/D4.m1.md md5 c6c495a22dec0d24545bc8d2bfc0839c (recomputed, matches the wrapper's pin). Login node, no run: bash -n on the two wrappers and an ast parse of the two scripts pass; bench has no uncommitted change. The CPU smoke was not rerun: run_20261214_022754_1986527 (rc 0) ran files with the installed md5s. done.txt has no D4.m1 run.

QUOTE: bs_optimizer/bench/d4_m1.py | if not (chk_ii["rg_rel"] <= TOL_II and chk_ii["a3_gain_rel"] <= TOL_II):

### Checked
- Contract: the arms A4, A5, A6, A6s, A2s, A3s, checks (i)-(iii), the contrasts, records, PREDICT keys and the A/B/C reading are those signed in D4.m1_code.md. With YD4M1 unset the diff adds only argument refusals, so run_d4.sh, D4.u2's dump and s5c_readout.py (which imports d4_onestep) compute what they did.
- Refusals before any write: run_d4m1.sh's contract, variable, device, stage, path, tree, repro, pin, replay-input and GPU-memory checks all precede wc_begin; the python refuses YD4M1REF on a full run and YD4M1=1 without YD4A3=coupled at import.
- Non-finite values: a NaN in check (i) or (ii) fails the comparison and stops; a non-finite per-batch decrease, Phi_1, d^T G d or r_lin raises Stop(3) (partial results.json, wrapper exit 6, no 'D4M1 OK'); a NaN A2s or A3s scale reaches that stop.
- The staged D4MSE code_r02 (d4_onestep.py cbef2c26) carries the YD4M1 lines, so its install would not drop this change; code_r01 (f2ce476f) does not and must not be installed over it.

### Findings (none a must)
1. d4_m1.py:315 (reading): a late state whose two-gain M is not positive definite counts for no side, so with one of the two readable states resolved above 0 and the other not, the outcome reads B ("no per-tensor weight on m- is adopted") although the unread state could have made it A. The contract says only "as D4's M2" and does not fix this case; the outcome line lists the unread state. The two-gain M's smallest eigenvalue cannot exceed that of its M_full block (0.0145, 0.0132 printed by r26 at k = 150, 300), so the case is possible. At the next code change read it as indeterminate; smoke_d4m1.sh L143 asserts the present behaviour.

CODE: PASS

## Range 99a474be7a0e..593b39d289d1, code expert fork, job 20261214-024550_NONE_bench_review_10b8
Diff md5 7c0ab600c812f5d16c31d085f7af43b7 (recomputed, matches). Two code installs, five new bench files, no existing bench file changed: 3d896bf (A1 code_r01: mop.py 66773455, run_mop.sh 5b09fd26, test_mop.py 3bbbe5b7; signed in A1_code.md) and 90907f5 (MCOS code_r02: mcos.py c5e6d376, run_mcos.sh c43c602c; signed in MCOS_code.md). All five are byte-identical to the held staging. Contract md5s at HEAD: A1 rev 2 d6f66d6b (matches the wrapper pin, mop.py and the task record); MCOS c93864b7 (matches the pin and the record; the seed line was restored by 7fc3bb7, so the OWED item of the MCOS code review is met). The task records' commands carry the variables the wrappers require (mop_smoke_cpu sets YDEV=cpu and an empty CUDA_VISIBLE_DEVICES; run_mcos.sh sets them itself). Login node, no run: bash -n on both wrappers and an ast parse of the three scripts pass; bench has no uncommitted change. The smokes and test_mop.py were not rerun (held/A1 test_r01b.log has TEST_MOP OK).

QUOTE: bs_optimizer/bench/mop.py | if not (math.isfinite(rel) and rel <= REBUILD_TOL):
QUOTE: bs_optimizer/bench/mcos.py | need_finite("k=%d: group gradients" % k, A)

### Checked
- Contracts: the installed bytes are those traced against the contracts in A1_code.md and MCOS_code.md (arms, scale and cap rule, tests and outcomes for A1; sets, estimators, reading rule and checks for MCOS). Nothing was installed beyond them.
- Refusals before any write: in run_mop.sh and run_mcos.sh every argument, device, contract, pin, tree, repro, output-folder and GPU-memory check precedes wc_begin, the first mkdir. test_mop.py writes nothing.
- Non-finite values: mop.py stops with exit 8 on a non-finite common gradient, class direction, CG q^T G q, calibration form or loss, held-out loss or cap estimate; mcos.py raises on a non-finite m, group gradient, H product, estimator or SE before a reading, and its check comparisons are written so NaN fails. Both wrappers turn the INVESTIGATE / NONFINITE line into exit 8 and print no OK line.

### Findings (none a must)
1. mop.py:270 (build_diag): a non-finite per-sequence gradient V would make the kept-entry mask false and zero those entries without a stop. The CG product on the same states and set O stops first on a non-finite network, so only a fault in V alone would pass. Add finite_tree(V) at the next code change.
2. run_mcos.sh:34: a failed or killed label leaves bso_MCOS/<mode> and <mode>_wrap, and the same label is then refused until they are moved (run_mop.sh takes <mode>_r2.._r9). The ce branch also does not require GATE, so a hand start with an accepted REPRO log would fill bso_MCOS/ce and block the gated run.
3. run_mcos.sh:50: the GPU check asks 6000 MiB and the run spec 12000; the launcher waits for the larger figure (already noted in MCOS_code.md).

CODE: PASS

## Range 593b39d289d1..faba4f7ef684, code expert fork, job 20261214-024941_NONE_bench_review_1147
Diff md5 c67c3e20815c125c99f4c0e6f0d8aee7 (recomputed, matches). One code install, f113413 (P7i2 code_r01): p7i2.py b57a5bb6, p7i2_unit.py dea9ec03, run_p7i2.sh 4d9db721, the md5s signed in P7i2_code.md (diff 2682518c). Contract active/inbox/2026-12-14_P7i2.md md5 c05bfb437d1fe98536ce62d2a5d1f0bf (recomputed, matches the wrapper pin, p7i2.py's CON and the run-spec draft). Login node: p7i2_unit.py rerun on the installed files (CPU, P7I2 UNIT OK); bash -n on the wrapper passes; bench has no uncommitted change. Both run specs' YSMOKE folders (held/P7i2/smoke_r18/o6, o3) carry the md5s of all five P7i2 files and end P7I2 SMOKE OK. The wrapper smoke was not rerun; done.txt has no k = 400 run.

QUOTE: bs_optimizer/bench/p7i2.py | return A.add(u6, A.add(g6, gr, -1.0), 1.0 / delta)

### Checked
- Contract: the ladder 6/20/50/200 with no second CG solve, the guard b_r, the saved u_6, gbar_6 and gbar_200, the reading rule and the four READING P7I2_ lines are what the contract's Method, Reading rule and Code change sections say; state, solves, caps, lags, pins and p7i2_cg.py are unchanged. No other bench script or contract uses the three files.
- Refusals before any write: the wrapper's argument, GATE, smoke-variable, output-folder, tree, repro, contract, pin, t6-folder and smoke-md5 checks all precede wc_begin, the first mkdir. The removed runq-lock check is replaced by GATE = P7i2; run_task.py sets GATE and REPRO_LOG and holds the lane flock.
- Non-finite values: check_finite scans all of RES["p7i2"] (ladder, guard, null check, reading) and p7i2.py exits 8; the wrapper passes 8 through and prints no OK line. A NaN fails the admission comparisons (written as `not x <= tol`), and a NaN guard b_r makes e-hat_r invalid and is stored, so it stops too.

### Findings (none a must)
1. P7i2_theory.md:478: the older line PREDICT: p7i2_solve_k400_t6 | soap_call P(m)_vs_d_SOAP_rel is a PREDICT for the same label, its key is not in the lines the wrapper prints, and the contract's four PREDICT lines are not in the theory note (predict_score.py reads only that note). As it stands the script writes no score for t6; theory scores it, or adds the four P7I2_ lines before the run.
2. p7i2.py (reading_rule): P7I2_E5/E10 print "none" for an unresolved leg where the contract's line reads e-hat_200; the raw values stay in the LADDER lines (already noted in P7i2_code.md).

Not checked: GPU wall time and memory with the ladder (a leg cut at the 60-min budget reads unresolved, as the contract says).

CODE: PASS

## Range faba4f7ef684..e20302a8928c, code expert fork, job 20261214-025315_NONE_bench_review_69ff
Diff md5 cc785f250448d8c0e7b125276c3f11dd (recomputed, matches). One code install, 8868870 (Tb.u1 code_r01): two new bench files, tb_why.py 7f91d4d3 and run_tbu1.sh c0b577d8, byte-identical to held/Tb.u1/code_r01/ and to the md5s signed in Tb.u1_code.md (diff 2615f369). No existing bench file changed. Contract theory/inbox/Tb.u1.md md5 7a66ed13 (recomputed, matches the wrapper pin and tb_why.py's CONTRACT). Both replay results.json md5s match the wrapper pins. Login node: bash -n on the wrapper and an ast parse of tb_why.py pass; bench has no uncommitted change. The end-to-end CPU smoke of the code review was not rerun; no tbu1 run is in done.txt and no u1_* output folder exists.

QUOTE: bs_optimizer/bench/tb_why.py | RES["nonfinite_paths"] = tb.check_finite(RES["states"])
QUOTE: bs_optimizer/bench/run_tbu1.sh | wc_check_pin "$YIN/results.json" "$RESMD5" "Tb replay $YIN/results.json"

### Checked
- Contract: states, sets and seeds, slopes and curvatures on A, s*_GN and s*_H, the two-scale solve, the four line optima, W and its paired SE, the rate readout, the listed code checks and tolerances, the A/B/C reading and the scored key names are what the contract's Method, Reading rule and Done means sections say. The direction keys read from Tb's full runs (d, d_mu, d_a) are the ones tb_split.py writes. No other bench script or contract uses the two files.
- Refusals before any write: argument, variable, loss, seed, device, smoke-variable, output-folder, tree, repro, contract, pin and GPU-memory checks all precede wc_begin, the first mkdir. The python creates $YOUT only after that.
- Non-finite values: a NaN in a code check fails its comparison and exits 8 before any reading; check_finite scans all of RES["states"] before the outcome and exits 8; the wrapper turns exit 8 or an INVESTIGATE line into exit 8 and prints no RUN OK line.

### Findings (none a must)
1. node/predict_score.py:38 reads only active/gates/notes/Tb.u1_theory.md, which does not exist; the eight PREDICT lines are in the contract (theory/inbox/Tb.u1.md:57-64). The script will not score either label; theory scores them by hand, or files the lines in that note before the run (a later line is post-hoc to the script).
2. run_tbu1.sh: a failed or timed-out label leaves bso_Tb/u1_<loss> and its _wrap folder, and the same pinned command is then refused until they are moved. GATE is not required, so a hand start with an accepted REPRO log would fill those folders and block the gated run.
3. Already noted in Tb.u1_code.md, still as installed: tb_why.py:347 counts twice the G products (cost estimate only); a line ending at the grid's lower end is classed, not marked unreadable.

CODE: PASS

## Range e20302a8928c..b23ae2a165bf, code expert fork, job 20261214-030109_NONE_bench_review_8cba
Diff md5 6e95c916a07260d3ec6cc4f480468468 (recomputed, matches). Three installs: 7811096 (BENCH2 code_r01: bench2.py 9a052031, sweepB2_pool.py 18abf0b8, sweepB2.sh b82345bb, check_repro_b2.sh ab552604), 56ac610 (D4MSE code_r02: d4_onestep.py cbef2c26, run_d4mse.sh ec0e15e0, smoke_d4mse.sh 514bd1be), b0fe8f9 (Tb.u2 code_r02: tb_u2_ritz.py 744fa391, run_tbu2.sh 7dfdecfc). All nine are byte-identical to the reviewed held files. Read in this job: the d4_onestep.py diff, run_d4mse.sh, run_tbu2.sh, the shell bodies of sweepB2.sh and check_repro_b2.sh, the non-finite paths by grep; bench2.py, sweepB2_pool.py, tb_u2_ritz.py and smoke_d4mse.sh rest on their held reviews (same md5). No smoke was rerun.

QUOTE: bs_optimizer/bench/d4_onestep.py | if ys.LOSS not in ("ce", "mse"):
QUOTE: bs_optimizer/bench/run_tbu2.sh | GATE=Tb.u2 YLOSS=.. YN=.. YCGIT=.. YOUT=

### Checked
- d4_onestep.py: the CE path keeps its constants, rate, 250 MINRES iterations, pins and printed lines apart from the two added traces; the MSE branches are D4MSE's (H = I, rate 0.015, 1000 iterations, mse_s5.json, pool md5, h terms and reading); d4_m1.py's import path is unchanged.
- Refusals before any write: run_d4mse.sh and run_tbu2.sh put every check before wc_begin. sweepB2.sh: finding 3.
- Non-finite values: D4MSE stops on a non-finite leave-one-out target before the h terms are formed, and on non-finite arms; a NaN replay held-out reads DIFFERS. tb_u2_ritz.py returns 8 and run_tbu2.sh passes it on with no OK line. bench2.py exits on a non-finite loss and the pool halts the problem.

### Findings
1. MUST (D4.m1 cannot run). The D4MSE install replaced bench/d4_onestep.py (70ce0ef1 -> cbef2c26). D4.m1's installed_files still binds 70ce0ef1, so the field gate refuses its plan: node/done.txt has d4m1_smoke_cpu exit=77 "installed file bs_optimizer/bench/d4_onestep.py changed since install" (03:00:16). The file itself serves D4.m1 (m1_regress_r02 SMOKE OK on cbef2c26, D4MSE_code.md). Must: a D4.m1 code round on the installed d4_onestep.py that rebinds its md5 (with its CPU smoke), and the refused smoke label launched again. D4 and D4.u2 also list the file but are DONE.
2. Tb.u2 runs will be refused (outside bench/, no code change fixes it). The run specs still launch "./runq.sh tb_u2_<x> ./run_tbu2.sh"; gate_check.py refuses the id ("bad gate id 'Tb.u2'", exit 77, read-only call repeated here). tb_u2_ce64 showed RUNNING at 03:03 with no done.txt row. The five commands must drop "./runq.sh <label>" (the forms in run_tbu2.sh L6-L7), as Tb.u2_code.md round 2 already said.
3. sweepB2.sh (lane mode) writes OUT/lanes/L<n>.txt and provenance before the soap/muon, clean-tree and repro_ok refusals (L59 vs L101-L102), so a refused lane leaves its label used in that pool. No signed run spec starts a lane; fix before BENCH2's sweep stage.
4. check_repro_b2.sh L91: run spec b2_pin chains three pin steps; if the second or third fails, a rerun of the label stops at the first ("pins are never overwritten") and needs a new spec for the remaining problems.

OWED: Tb.u2 run specs drop ./runq.sh before the runs are launched again | coordinator | none

CODE: FAIL

## Range b23ae2a165bf..fc500de235d1, code expert fork, job 20261214-030502_NONE_bench_review_32c6
Diff md5 c1834774bf3dbfbc6953343cf5877346 (recomputed, matches). One code install, a573bb6 (task BGPRIOR code_r01): three new bench files, bgprior_align.py 0c45e127, signfit.py 5e16f371, run_bgprior.sh 968729b3, byte-identical to $SCRATCH/hn_logs/held/BGPRIOR/code_r01/ and to the md5s in BGPRIOR_code.md (diff 9b9674a9). No existing bench file changed; bestgain_grid.py 109620eb, bestgain_save.py 109dd186 and oh1.py d627076d are the md5s the contract names. Contract md5 f9721c2a (recomputed, matches the wrapper's CONMD5). All three files read in full against the contract's Method, Reading rule, RUN PLAN and New code sections. Login node: bash -n on the wrapper and an ast parse of both python files pass; bench has no uncommitted change. bgprior_grid_ce_a2_smoke ran under run_task at 16ac3d0 (exit 0, BGPRIOR OK); the two align smokes had not finished when this was read, and no GPU label has run.

QUOTE: bs_optimizer/bench/bgprior_align.py | stop("non-finite J at %s b=%d %s" % (st.tag, j, n))
QUOTE: bs_optimizer/bench/run_bgprior.sh | wc_check_contract "$CONTRACT" "$CONMD5"

### Checked
- Contract: the states per mode, seeds, a and b_dir, alpha with its SE, the free, same-sign and family fits with the Gram guard, the whole-direction two-sided cap, the design steps by one back-projection, the contrasts, the (a)/(b)/floor rules, the task decision, part 3's condition, the line-optimum readout and its key, the U CHECK and SCALE CHECK levels, the const-arm grid acceptance, the reuse of BGKSTEP's state, the run-spec argument counts and the chain between labels are what the contract says. The launcher sets GATE and REPRO_LOG, which the wrapper reads. PREDICT keys are printed with the value directly after the key, which predict_score.py reads.
- Refusals before any write: arguments, loss, seed, device and gate, smoke variables, tree, contract, chain, part-3 condition, output folders, repro, soap.py pin, replay behind the states and GPU memory all precede wc_begin. The python refuses before it makes its output folder.
- Non-finite values: alpha, H, r, den, a1, eta*, every scored J, the contrasts and the line-optimum losses stop with INVESTIGATE (exit 8); rho^_32 NaN or <= 0 stops; a NaN printed on stdout exits 8 through bestgain_grid.py's guard, and the wrapper turns both into exit 8.

### Findings (none a must)
1. bgprior_align.py L320-L322: if a reference grid json had r32 = Infinity where this script's is finite, rel() is NaN and max(rel_es, NaN) drops it, so the SCALE CHECK would pass that batch. The five arm-1 jsons hold no Infinity; the arm-2 json is made by this plan.
2. run_bgprior.sh: in the not-run case the conditional labels exit 0 with the "not run:" line and print none of the RUN PLAN's pass markers (REPLAY OK, GRID OK, ALIGN OK). The contract asks for that record; the run specs carry no pass-marker field.
3. run_bgprior.sh: a grid step killed by timeout ends exit 8 (gridcheck prints INVESTIGATE) and a REPLAY DIFFERS ends exit 6, the reverse of the header's codes. Both stop the run.
4. run_bgprior.sh records bestgain_grid.py's md5 in the provenance but does not check it against 109620eb.

CODE: PASS

## Range fc500de235d1..b83f39115ce2, code expert fork, job 20261214-031511_NONE_bench_review_aa4b
Diff md5 c81c4fce414474840f32400796faeae3 (recomputed, matches). One code install, 0d51f1a (D4.m1.u1 code_r01): d4_onestep.py 3e6387fd and d4_gain_split.py 90822f57, the md5s reviewed in D4.m1.u1_code.md (diff 37050680); bench has no uncommitted change. Contract theory/inbox/D4.m1.u1.md md5 90e4344e. No d4m1u1 run is in done.txt; the driver smoke was not rerun.

QUOTE: bs_optimizer/bench/d4_gain_split.py | print("CHECK FAIL (%s): a code fault; nothing is read" % ", ".join(bad), flush=True)

### Checked
- Contract: Method 1's per-tensor arrays are all added inside the YD4DUMP block from arrays the run already formed (h at scale c, not c*); no line outside that block changes. Method 2's six factors, the checks (i)-(iv), the jackknife SE, h/n, the solve residual, g_u(c*), the needed set S, the outcomes and the two PREDICT keys are what the contract says. The D4.u2 output is unchanged.
- Other contracts on d4_onestep.py (D4, D4.u2, D4.m1, D4MSE, S5c): the added code runs only with YD4DUMP=1. The install stales other tasks' signatures of the file; D4.m1_code.md records RESIGN: PASS 3e6387fd, and that the runs stay refused until run_gate's installed_files md5 is updated (node/swarm, filed there, not a bench change).
- Refusals before any write: d4_gain_split.py writes no file; a partial or wrong-shaped set of the new arrays, or arrays in some states only, exits 3 before any reading.
- Non-finite values: checked here (CPU, read-only, the author's smoke dump, one NaN put into each input of the split in turn). A NaN in Gmx, h_c, n_raw, trP_raw, trP, trSigma_full, xAxt, e_b, u_b, xd_m, xd_b, Gmm, Y, C or c stops it (exit 2 or 3).

### Findings (none a must)
1. d4_gain_split.py: a NaN in trSigma_loo alone prints "SE nan" for F_tgt, and a NaN in cstar or in the two solve residuals prints nan, each with exit 0. None enters a factor, S or a PREDICT key, and trSigma_loo shares its inputs with trSigma_full, which stops.
2. d4_gain_split.py: a dump without the new arrays gives the D4.u2 output and exit 0, with no "D4M1U1 SPLIT DONE". The d4m1u1_split command reads dump_m1u1, which d4m1u1_dump writes with the arrays.

CODE: PASS

## Range b83f39115ce2..9d6a1166f0f7, code expert fork, job 20261214-031858_NONE_bench_review_6d6b
Diff md5 af390c527333dfe79abfac23f9f33d66 (recomputed, matches). One code install, 7c8c9e8 (E9R.u1 code_r01): new file e9ru1_mem.py b788ab5c, the md5 reviewed in E9R.u1_code.md (staged diff f1da78d5); bench has no uncommitted change. Contract theory/inbox/E9R.u1.md md5 7b152119, the one the script cites. No e9ru1 run is in done.txt; the smoke was not rerun (smoke_r02 results.json: this md5, complete, no stop).

QUOTE: bs_optimizer/bench/e9ru1_mem.py | halt("verification failed (%s); no end state" % "; ".join(fails))

### Checked
- Contract: the weights c_t of both memories, the identity's five factors and s, the two replays, Limit taken by ast from e9r_rounds.py 36cef7cb, Verification 1-5 with their tolerances, the end states (d), (e), (f), (a), (b), (c) in the Stop condition's order, and the five PREDICT keys are what the contract says.
- Other contracts: the range adds one file and changes no existing bench file.
- Refusals before any write: arguments, loss, seed, existing output folder and device exit before the folder is made. The output folder bso_E9Ru1 does not exist.
- Non-finite values: V1 halts on a non-finite or large replay difference before any factor; V2-V5 are written as "not v <= tol", so a NaN fails them; a non-finite or non-positive s or factor fails; a log-difference sum that does not equal the gap, NaN included, halts. A pool md5 mismatch raises before the pool is returned.
- Real-mode inputs the smoke does not use (checked here, CPU, read-only): the pinned states 0, 150 and 500 and theta_150/500, m.pt load with their pinned md5s, the asserted metadata, matching keys and shapes, and finite values.

### Findings (none a must)
1. e9ru1_mem.py: the pin checks (soap.py, bench extracts, saved states) halt after the output folder is made, and the Muon state_00000 pin is checked only after the SOAP replay has been saved. Nothing is read from a wrong input; a rerun needs a new --out.
2. e9ru1_mem.py: the q,k,v,o share of s, d_t, |n_t|/|g_t| and the float32 gradient's null fraction are records with no finiteness test of their own. None enters a factor, an end state or a PREDICT key.

CODE: PASS

## Range 9d6a1166f0f7..f53331e85233, code expert fork, job 20261214-032300_NONE_bench_review_1c1f
Diff md5 2ebb97517d829f037d001eeb91be5ac9 (recomputed, matches). One commit, e625c04: gate_check.py (md5 0e33e521) gains pipeline_task and pipeline_check (L1329-L1371), so that a task record with md5 and a signed run spec is gated by pipeline.run_gate plus the argv after runq.sh. No other bench file changed; bench has no uncommitted change. Legacy gates take the unchanged path. Checked on the login node, read-only, no GPU: the gate as runq.sh calls it (env -i, /usr/bin/python3 3.6 -I), and run_e6s.sh and run_tbu2.sh with the environment runq.sh gives its child (both refuse before any write).

QUOTE: bs_optimizer/bench/gate_check.py | elif toks[i[0] + 1:] != [label] + list(argv):
QUOTE: bs_optimizer/bench/runq.sh | KEEP=(PATH=$SYSPATH HOME=$HOME SCRATCH=$SCRATCH LANG=C.UTF-8 LC_ALL=C.UTF-8 PYTHONPYCACHEPREFIX=$PYC)

### Checked
- A wrong label, a changed argv, a command without exactly one runq.sh, a label not in the plan, an earlier label without a fact and any exception all refuse (exit 77), before runq.sh writes a lock or a done.txt run line.
- Records without md5 or run_specs still take check(). All three callers (runq.sh, login_run.sh, runner_v4.sh L192) run the checker under env -i, so SWARM_SW and the other SWARM_* variables do not reach it.
- A gated run now leaves two done.txt lines (via=runq, then via=run_task with the same exit); runs_rows.py takes the last one.
- Legacy SCORED, RUNS-row and INVESTIGATE checks are not applied to a pipeline task; run_task already applies only the field gate.
- The change handles no numbers; non-finite handling is unchanged.

### Findings
1. MUST. gate_check.py L1364-L1369 compares only the words after runq.sh. The signed variables before it are not compared, and runq.sh's child runs under env -i and does not receive them (L114-L123). E6S's specs are of this form (GATE=E6S YDEV=cuda YLOSS=ce YSEED=5 ./runq.sh e6s_ce ./run_e6s.sh ...): the gate prints GATE OK for e6s_ce, and run_e6s.sh in the child's environment prints "ABORT: YDEV must be set" (exit 3). Launched as signed, it spends a check_repro, writes exit=3 lines, and L1362 then refuses the label for good. Before e625c04 the refusal was exit 77, which kept the label. Neither e6s label has run (only the 02:29 exit=77 line). Fix before e6s_ce is launched: pipeline_check refuses any VAR= word before runq.sh other than GATE and RUNQ_LOCK, and E6S's specs pass the variables as "./runq.sh e6s_ce env YDEV=cuda YLOSS=ce YSEED=5 ./run_e6s.sh ..." (the S5COMMON form). gate_check.py is in pipeline.PROTECTED, so a code job cannot make the gate change. run_e6s.sh pins the contract md5; a spec revision that changes the contract file needs that pin changed too.
2. runq.sh L121 passes GATE to the child only for an id without a dot, while L1337 accepts dots. A dotted task's runq spec passes the gate and its wrapper sees no GATE (Tb.u2's earlier specs; revised at 03:25 to drop runq.sh). The run_task started for tb_u2_ce64 before that revision (login13 pid 2121958, still waiting for the lane lock when read) holds the old command; the gate now refuses it, so it will end exit 77 and need a relaunch.
3. L1362 counts every exit word but 77 as a real run, including run_task's REPRO_FAIL, where the command never started. A runq.sh spec could not be relaunched after a repro failure.
4. The pipeline path's decision now rests on node/swarm/pipeline.py and its imports, read from the working tree; runq.sh compares only runq.sh, gate_check.py and runner_v4.sh with HEAD.

CODE: FAIL

## Range f53331e85233..fadde5fbd595, code expert fork, job 20261214-033420_NONE_bench_review_6d38
Diff md5 4cbf61e32e16173acf5edea8f2da34b4 (recomputed, matches). One commit, 460a53f: gate_check.py loses pipeline_task and pipeline_check and is byte-identical to the reviewed rev7 at f08c678 (md5 92e373e3; blob 42870ffe at f08c678, fadde5f and HEAD). No other bench file changed; bench has no uncommitted change. The range handles no numbers. Checked on the login node, read-only, no GPU.

QUOTE: bs_optimizer/bench/gate_check.py |     return check(gid, label, argv)
QUOTE: bs_optimizer/bench/gate_check.py | prob = "sys.path line not recognised (%s)" % m.group(1).strip()[:80]

### Checked
- Cause of the revert: rev8 put a sys.path line in gate_check.py that the legacy scan (path_target) does not resolve. At HEAD gate_check.py has no such line, and the scan reports no unrecognised line among the files used by run_tb.sh, run_tbu1.sh or run_oh1.sh.
- Refusals before any write: the legacy path is rev7's, unchanged. Run read-only, E6S e6s_ce is refused (no committed E6S_active.md), before runq.sh writes a lock or a run line.
- The must finding of the section above (signed VAR= words not compared) concerns code that is no longer in the file. It applies again if rev8 returns.

### Findings (none a must)
1. E6S's signed specs call runq.sh (e6s_ce, e6s_mse), so both are refused again until rev8 returns. Fail-closed: the labels are kept. Its return needs a delta review, a form the scan accepts (no unresolved sys.path line in a bench file), and the refusal of VAR= words before runq.sh other than GATE and RUNQ_LOCK.
2. Outside this range: with rev7 the scan also refuses run_tbu2.sh (tb_u2_ritz.py:74-75). Tb.u2's current specs do not call runq.sh, so no present run meets it.

CODE: PASS

## Range fadde5fbd595..763ab69d9f45, code expert fork, job 20261214-050144_NONE_bench_review_4cbf
Diff md5 3a053ec296441957cf01fdc0be8d4725 (recomputed, matches). One commit, 7459e47: bench/gate_check.py only (47 added lines, md5 32d72f48). Its blob (4e52b5b2) is that of 7c3226e, which GATE-REV9 passed (E6S_code.md L54-L69). It brings back pipeline_task and pipeline_check with the two changes BENCH.f3 (a) and the last two sections asked for: a VAR= word before runq.sh other than GATE and RUNQ_LOCK is refused (L1371-L1373), and the import scan skips MACH_BENCH files (L514-L515). rev9 keeps its sys.path line; the scan no longer reads it, and gate_check.py stays compared with HEAD by runq.sh. BENCH.f3 (b) is in pipeline.py check_runs with the same pattern. Checked on the login node, read-only, no GPU, at HEAD 0ed709a (bench unchanged since 763ab69 by this range, no uncommitted bench change).

QUOTE: bs_optimizer/bench/gate_check.py | elif [x for x in toks[:i[0]] if not re.match(r"^(GATE|RUNQ_LOCK)=[A-Za-z0-9._/-]*$", x)]:
QUOTE: bs_optimizer/bench/gate_check.py | continue      # machinery: bound by HEAD checks; rev8's own import of the swarm code is not a bench import (rev9)

### Checked
- Gate as runq.sh calls it (env -i, /usr/bin/python3 3.6 -I): the signed e6s_ce command opens ('pipeline task E6S md5 ed29e98c run e6s_ce'); a changed argv, e6s_mse before e6s_ce has a fact, and s5c_readout15_ce_s5 before its smoke has a fact are refused (rc 77).
- pipeline_check in memory on altered copies of the E6S record: opens with GATE=, no prefix, GATE= plus RUNQ_LOCK=; refuses YDEV=, YSEED=, env, bash, 'cd . &&', no runq.sh, two runq.sh. Ids '../tasks/E6S', 'E6S ', '.E6S', unknown and OH1v4MSE take the legacy path.
- Legacy: --repro opens; the import scan of bso.py, run_oh1.sh, run_tb.sh, run_tbu1.sh and run_e6s.sh reports nothing; run_tbu2.sh is refused on tb_u2_ritz.py:74-75 as under rev7. The 215-case comparison of GATE-REV9 was not rerun.
- E6S under run_task.py: it holds bso_runlock_lane0 and the signed runq.sh takes bso_runlock, so the two do not wait on each other; CUDA_VISIBLE_DEVICES and REPRO_LOG reach the child.
- Refusals are exit 77 before runq.sh takes a lock or writes a done.txt line. The range handles no numbers; non-finite handling is unchanged. E6S was not launched.

### Findings (none a must; 1-3 are carried from earlier sections, and no current runq spec meets 1 or 2)
1. The pipeline gate accepts a dotted task id (L1341), but runq.sh L121 passes GATE to the child only for ids without a dot.
2. L1371 allows RUNQ_LOCK=$SCRATCH/hn_logs/bso_runlock_lane<n>, the lock run_task.py already holds for a GPU spec of that lane; runq.sh would then wait on it.
3. L1363 counts REPRO_FAIL as a real exit, and pipeline_check imports node/swarm/ from the working tree without a HEAD comparison.
4. The refusal message does not show the 'runq.sh LABEL env VAR=... script' form that BENCH.f3 (a) names (the record check's message does).

CODE: PASS

## Range 763ab69d9f45..23113852c443, code expert fork, job 20261214-050742_NONE_bench_review_f8ae
Diff md5 2b460c0a627844c3b1a1f89f366b0e3d (recomputed with core.abbrev=7, matches). Nine code installs: D1, P7i2.m1, Tb.m1, Tb.u6, BGKSTEP, q1.r1.u1, q1.r1.u2, q1.r1.u3, S5COMMON; 20 bench files. Each held directory's MD5SUMS has the md5 its code review passed, and every installed bench file is byte-identical to it. The content of each file was reviewed under its task; this section checks what the install does to the bench as a whole.

QUOTE: bs_optimizer/bench/e9ru1_mem.py | halt("%s md5 %s != %s" % (name, got, PINS[name]))
QUOTE: bs_optimizer/bench/e9ru1_mem.py | os.makedirs(ARGS.out)

### Checked
- Contracts: for all nine tasks the committed contract file has the md5 of the task record. The wrappers that pin a contract md5 (run_d1, run_s5c, run_p7i2m1, run_tbm1, run_tbu6, run_bgk) pin that one. run_q1r1u1.sh and run_q1r1u2.sh pin none; the field gate compares it (pipeline.py run_gate).
- Pins of bench files by other bench files: all current except the two on d1_scale.py below.
- Shared files changed (run_d1.sh, d1_scale.py, run_s5c.sh, s5c_readout.py): d1_scale.py keeps lin_proj, _sylv, make_project, mask, to64, MUON_DIR, MUON_STATES, SOAP_FILES, ARM and K_RUN identical by AST to 763ab69.
- Refusals before any write: the new wrappers refuse through wrap_common.sh before wc_begin; q1r1u3_mem.py, which runs with no wrapper, refuses a non-empty output folder and a wrong device before it makes the folder.
- Non-finite values: tb_u6.py and q1r1u3_mem.py stop on them; run_bgk.sh, run_q1r1u2.sh, run_tbm1.sh, run_p7i2m1.sh and run_s5c.sh pass the python stop on as a non-zero exit. s5c_readout.py now investigates a non-finite or non-positive rho^_24, the value that caps D3.

### Findings
1. MUST. e9ru1_mem.py L33 pins d1_scale.py at ac3bb8cf, the file before this range; the installed file is 850e0f11 (D1 code_r02). E9R.u1's signed run e9ru1_mem was launched on login13 at 05:05 (run_task.py pid 1420462, still waiting when read at 05:16, no done.txt line, no bso_E9Ru1 folder). It will halt at the extract of d1_scale.py, after making bso_E9Ru1/mem and after its check_repro, with exit 9 and nothing measured. Fix: set only the d1_scale.py pin in e9ru1_mem.py to 850e0f11951bdf1ad85d67ac25e2d13d (the installed file; the extracted names are unchanged), then the code review and run spec follow as for any E9R.u1 code change; a relaunch needs a new --out if the folder was made. Do not edit e9r_rounds.py for this: e9ru1_mem.py and run_q1r1u2.sh pin its md5.
2. e9r_rounds.py L31 carries the same stale pin. E9R is DONE, so no present run meets it; a rerun would halt the same way.
3. run_bgk.sh and run_tbm1.sh do not themselves require GATE, unlike the other new wrappers; a hand launch with a repro log would run without the field gate. run_task.py launches are gated.

CODE: FAIL

## Range 23113852c443..b61b151aee8a, code expert fork, job 20261214-053344_NONE_bench_review_baa7
Diff md5 5d98e223ea90c1111ff924aad09cf3af (recomputed, matches). One commit, c46dfa9c: LSORD code_r03 installed, bench/run_lsord.sh only. The installed file is edf85d4b, byte-identical to held/LSORD/code_r03/ (reviewed 51cfb961, LSORD_code.md). The change is the header md5, CONMD5 and WC_SCOPE. Checked on the login node at HEAD 50e66329, read-only, no GPU, no uncommitted change in bench or the contract.

QUOTE: bs_optimizer/bench/run_lsord.sh | for f in $WC_FILES; do WC_SCOPE="$WC_SCOPE bs_optimizer/bench/$f"; done
QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | A commit to one of the run's own files still gives exit 5.

### Checked
- Contract: the file is committed with md5 5ae69579, equal to CONMD5 and to the task record; its "Wrapper fix" asks for exactly this WC_SCOPE and CONMD5.
- WC_SCOPE: the contract plus the twelve WC_FILES, all tracked. It is assigned after wc_init's default and before wc_check_clean, wc_prov and wc_end, so all three use it. The bench files the run loads (lsord_onestep, oh1, bso, yardstick_seq, series, rootR, by their import lines) are all in it; soap.py and the states are md5-pinned.
- Refusals before any write: order and conditions unchanged; wc_begin is still the first mkdir. bash -n passes.
- Non-finite values: the INVESTIGATE (exit 8) and python-status (exit 6) lines are unchanged, and lsord_onestep.py is still 793a6983.
- lsord_ce: the task record shows it RUNNING; no run.log, ce folder or done.txt line at 05:34. It was not launched or touched by this review.

### Findings (none a must)
1. installed_files of the task record lists run_lsord.sh only, so the gate's installed-file check does not cover lsord_onestep.py (equal to the reviewed file now; N1 of the r03 review).
2. WC_SCOPE includes gate_check.py, runq.sh and check_repro.sh, so another task's install of one of these during lsord_ce still gives exit 5. The contract asks for this.

CODE: PASS

## Range b61b151aee8a..069a4600f6ad, code expert fork, job 20261214-053853_NONE_bench_review_41f2
Diff md5 d53bbcfda70f86144a1d67332f75dc25 (recomputed, matches). Two installs, four new files, no existing file changed: d5de7d7a (q1.r1 code_r02: bench/q1r1_vh.py 2fec0bf7, run_q1r1_vh.sh 7027d9bb, reviewed 2a8ec0c9) and 8504952e (RUN.u1 code_r01: bench/runu1_coeffs.py 5e31f814, run_runu1.sh 1fd1bf2d, reviewed e2d1ff74). The installed md5s equal the reviewed ones; contracts are 17ff9e68 (q1.r1) and 241859ed (RUN.u1), as in those reviews.
VERDICT: PASS (no must)

QUOTE: bs_optimizer/active/inbox/2026-12-13_q1.r1.md | - h_v = −δ(a_v − a): the part of δa1 that would be absent if both runs used v_ex, at the line optima.
QUOTE: bs_optimizer/theory/inbox/RUN.u1.md | - C3: every coefficient finite; `lsord_mse.pt` and state md5s as stated.

### Checked
- Contracts: the reader's h_v, delta a1, paired bootstrap (1000, seed 46000 + seed), pair and three-pair rules match q1.r1's Reading rule, and the record fields it reads are the ones q1r1_parts.py and q1r1u1_split.py write. runu1's identity terms, changed sets, deciding term, AGREE, thresholds, C1-C3 and metric keys match RUN.u1.
- Refusals before any write: in both wrappers every wc_refuse and pin check precedes wc_begin, the first mkdir. The seed gate the reader calls is stdlib and writes nothing.
- Non-finite values: the reader stops (INVESTIGATE, exit 7) on a non-finite decrease or a record mean that differs; runu1 stops (exit 8) on a non-finite coefficient, scale or decrease, and no readout is printed before every state's checks.
- Run here (login CPU, output to a temp folder since removed, not a result): q1r1_vh.py smoke on the saved seed 6 files exit 0, CHECK seed 6 OK; runu1_coeffs.py CPU smoke exit 0, C3 finite. The wrappers were not run. No GPU.

### Findings (none a must)
1. run_q1r1_vh.sh L31: 'run' needs only the seeds' .done files and its output folder is one-shot. If q1r1_s5_gpu ends at its time limit, or a seed's run is refused, the reading made then has fewer counted steps (the contract's "otherwise not counted") and cannot be remade. Queue q1r1u1_s5_gpu before q1r1_vh_cpu in that case.
2. run_q1r1_vh.sh L21: WC_CONTRACT is logged but wc_check_contract is not called (run_runu1.sh checks its contract md5).
3. run_runu1.sh L19: GATE is not required by the wrapper; a hand launch with a repro log would run without the field gate. run_task.py launches are gated.

CODE: PASS

## Range 069a4600f6ad..2e92ddc4343c, code expert fork, job 20261214-054257_NONE_bench_review_7910
Diff md5 139d462d33f583f42da1fa17b9e48940 (recomputed, matches). One commit, 02761ead: BENCH.f4 code_r01 installed, bench/e9ru1_mem.py line 33 only, PINS["d1_scale.py"] ac3bb8cf -> 850e0f11. The installed file is efa25aa2, the md5 reviewed in BENCH.f4_code.md (diff 62a30040). This closes must finding 1 of range 763ab69d9f45..23113852c443.
VERDICT: PASS (no must)

QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH.f4.md | - **Stop condition:** the installed e9ru1_mem.py pins d1_scale.py at 850e0f11951bdf1ad85d67ac25e2d13d and E9R.u1's gate is open for that file.
QUOTE: bs_optimizer/bench/e9ru1_mem.py | PINS = {"e9r_rounds.py": "36cef7cb9dc64849226f6f9b4e9ee940", "d1_scale.py": "850e0f11951bdf1ad85d67ac25e2d13d"}

### Checked
- On disk: bench/d1_scale.py is 850e0f11 and bench/e9r_rounds.py 36cef7cb, both equal to their pins. Contract theory/inbox/E9R.u1.md is 7b152119, the md5 the script names.
- Run here (login13, CPU, 4 threads, --smoke, output to a temp folder since removed, not a result), at HEAD 2e92ddc4: exit 0, SMOKE_E9RU1 OK, 196 s. Both extracts, the soap.py md5 and the saved-state md5s passed; V2, V4, V5 did not halt. No GPU; --smoke reads no saved-state value (V1, V3 are real-mode only).
- Refusals before any write: order unchanged; the env, existing --out and device refusals precede makedirs (L54-73).
- Non-finite values: unchanged. V1 requires isfinite, V2-V5 use `not x <= limit`, and s and every factor must be finite and > 0 (L472) before any end state.
- State: e9ru1_mem has not run (no bso_E9Ru1 folder). E9R.u1's record still holds e9ru1_mem.py b788ab5c and a run_requires hold on the label until its re-sign review passes; that is BENCH.f4's step (b), not part of this diff.

### Findings (none a must; both older than this range)
1. bench/e9ru1_mem.py:73: makedirs(--out) precedes the module and input pin checks (L130, L120, L400), so a pin halt uses up the one-shot output folder.
2. bench/e9r_rounds.py:31 still pins d1_scale.py at ac3bb8cf; E9R is DONE, a rerun would halt.

CODE: PASS

## Range 2e92ddc4343c..69304d9d0881, code expert fork, job 20261214-063854_NONE_bench_review_403a
Diff md5 134b5a6a56e44ca784f761733374e569 (recomputed, matches). One commit, ed285bfb: D4MSE.m1 code_r01 installed, three new files, no existing bench file changed: bench/d4_ownscale.py dabbed13, run_d4mse_own.sh 085fa769, smoke_d4mse_own.sh f331e917, equal to the md5s reviewed in D4MSE.m1_code.md (diff 4f17fe60). Contract active/inbox/2026-12-14_D4MSE.m1.md is 9ad6de85, the md5 the wrapper pins.
VERDICT: PASS (no must)

QUOTE: bs_optimizer/active/inbox/2026-12-14_D4MSE.m1.md | every per-batch decrease of A2 and A3 at c* equals results.json's `dec` within max(1e-6 nat, 1e-4 relative)
QUOTE: bs_optimizer/bench/d4_ownscale.py | if not diff <= max(DEC_ABS, DEC_REL * abs(row["dec"])):

### Checked
- Contract: the step, s_b (xd = phi1 - dGd/2 from the records, as d4_onestep.py stores phi1 = xd + dGd/2), the four arms, the check before any reading, the printed quantities, the rule (k = 300, 500, 550; A2s resolved with and without floor; z'; the Var_jk proxy) and the outcome counts match Object and Method 1-6. The operator and step lines match d4_onestep.py one_state.
- Refusals before any write: in run_d4mse_own.sh every refusal, contract check and pin check precedes wc_begin (L58), the first mkdir. A gated run pins both input results.json files and the four states.
- Non-finite values: a NaN or inf c* loss fails the check (`not diff <=`), INVESTIGATE, exit 2; any other non-finite per-sequence loss stops with NONFINITE n, exit 2; a non-positive or non-finite s_b stops; all states are computed before any is read. The record fields used (g, phi1, dGd, dec, r_lin, c*, Var_jk, min eigenvalue) are all finite in the pinned onestep_mse_r1/results.json (read here).
- The CPU smoke was not rerun. Its log (held/D4MSE.m1/smoke_r01.out, run_20261214_055759_1177895) ran the three installed md5s: SMOKE OK. No d4mse_own_s5 line in node/done.txt and no bso_D4/own_mse_r1 folder: the full run has not happened.

### Findings (none a must)
1. bench/d4_ownscale.py:152: makedirs(out) precedes the script's own record, md5 and manifest refusals (L153-164). Under the wrapper the pins cover these and YOUT already exists; a direct call that refuses leaves an empty folder.
2. bench/run_d4mse_own.sh:21: wc_refuse_on_gate omits the tiny-model variables (YV YD YT YNB YB YHO YO YNOISE). A gated run carrying one is refused by d4_onestep.py's import check, after wc_begin has used up the one-shot YOUT.

CODE: PASS

## Range 69304d9d0881..7c4dde391292, code expert fork, job 20261214-064353_NONE_bench_review_203c
Diff md5 d7655bf9885f4e0d578e4033d06fde76 (recomputed, matches). One commit, 904f3e38: A1.u2 code_r02 installed, three new files, no existing bench file changed: bench/mop_diag.py 0a8a1484, run_mop_diag.sh 464ef43d, test_mop_diag.py cc72fe7c, equal to the md5s reviewed in A1.u2_code.md (diff 01136002). Contract theory/inbox/A1.u2.md is 1ef52b25, the md5 the script and wrapper name.
VERDICT: PASS (no must)

QUOTE: bs_optimizer/theory/inbox/A1.u2.md | New `bench/mop_diag.py` importing `mop.py`'s functions (`mop.py` unchanged, md5 6677345579743e9d581f0153073b33a5).
QUOTE: bs_optimizer/bench/mop_diag.py | if not (total > 0 and math.isfinite(total)):

### Checked
- Contract: the five arms, set L (1024, seed 31061, generator 4248, chunks of 32, checked for shared sequences), the D_L/D_32 and diagL records, the flags, the (E)/(C)/unresolved rule and the four printed keys match the Method, Reading rule and Predictions sections. Nothing is called the best step; no damped or floored arm (§1); one step only (§8).
- Refusals before any write: in run_mop_diag.sh every refusal (args, device, loss, seed, output dir, clean tree, repro for ce, contract, mop.py, soap.py, parent results, four states, GPU memory) precedes wc_begin, the first mkdir.
- Non-finite values: the common gradient estimate, every arm direction, the calibration forms, every scored and calibration loss and the cap estimate stop the run (NONFINITE / INVESTIGATE, exit 8), and the wrapper does not print MOPD OK.
- Run here (CPU, 4 threads): test_mop_diag.py from the installed folder, TEST_MOP_DIAG OK; bash -n of the wrapper OK. GPU path not run (CPU fork). No bso_MopD folder and no mop_diag line in node/done.txt: the run has not happened.

### Findings (none a must)
1. bench/mop_diag.py:78: no explicit finite check on D, D_L1, D_L2, A, B (set O: mop.build_diag, the same); a NaN gives an all-false keep mask and zeroes that tensor. A non-finite sampled gradient also reaches a matrix tensor here (the biases share their cotangent with w1, w2, head), where the Kronecker arms stop the run (non-finite direction, or an eigh error, which exits 6 rather than 8) before any arm is scored.
2. bench/mop_diag.py:384: makedirs(out) precedes the soap.py, mop.py and parent-results md5 refusals (L387-393). The wrapper pins all three first; a direct call that refuses leaves an empty folder.

CODE: PASS

## Range 7c4dde391292..4954f7683c0a, code expert fork, job 20261214-070942_NONE_bench_review_d9b1
Diff md5 a1b57bd7d08314e484cba05d54090361 (recomputed, matches). One bench commit, 7e249dce: LSORD.u3 code_r01 installed, two changed files, bench/lsord_onestep.py 0c9333a0 and run_lsord.sh 9825a2d8, equal to the md5s reviewed in LSORD.u3_code.md (diff 96d9cb64). Contract theory/inbox/LSORD.u3.md is f561ea57, the md5 the wrapper pins.
VERDICT: PASS (no must)

QUOTE: bs_optimizer/theory/inbox/LSORD.u3.md | the level is set by the state's saved `gain_rule`, as in BGPRIOR's signed contract
QUOTE: bs_optimizer/bench/lsord_onestep.py | if rule not in U_TOL:

### Checked
- Contract "Code" items 1 and 2: the CE U check uses ppool 1e-6 (a1 k=300) and const 1e-4 (a2 k=60, 100), an absent or other rule stops, the E1 line prints rule and level, the returned E1 dict records both; the wrapper pins this contract and mode ce writes ce_r2 and ce_r2_wrap. MSE branch, arms, scales, caps and decision rule: unchanged. No arm uses the rebuilt u.
- The other importer, runu1_coeffs.py (through run_runu1.sh), does not call check_e1; no name it uses changes.
- Refusals before any write: every refusal in run_lsord.sh (args, seed, device, smoke variables, output dirs, clean tree, repro, contract, soap.py and state pins, GPU memory) precedes wc_begin, the first mkdir.
- Non-finite values: du <= level is false for a NaN du; E3 and the scale, cap and loss checks are unchanged (finding 1 for the one gap).
- Run here (login CPU): bash -n OK; the three pinned CE states hold only finite lam, m_minus, nu, u_taken, g and Q in all 20 tensors. The GPU path was not run. No lsord_ce_r2 line in node/done.txt and no bso_LSORD/ce_r2 folder: the run has not happened.

### Findings (none a must)
1. bench/lsord_onestep.py, CE branch of check_e1 (`du = max(du, ...)`): max drops a NaN second argument, so a tensor whose rebuild is NaN passes the U check unseen. Present before this change; the check decides only whether to stop, the arms step along the saved u_taken, and the pinned states are finite.
2. bench/lsord_onestep.py:2: the docstring head still names the parent contract and its md5.

CODE: PASS

## Range 4954f7683c0a..a495bd13b12a, code expert fork, job 20261214-071433_NONE_bench_review_a71b
Diff md5 7c8321e35366ed2642728b4a341b0b0e (recomputed, matches). Two bench commits, five new files, no existing bench file changed: a1f4abe2 (BGPRIOR.u1: bgpu1_read.py f358ec6e, run_bgpu1.sh 44bab978) and 5bde2748 (CR56.r1: cr56_trace.py fcd8494e, cr56_read.py 61bd4c35, run_cr56.sh 65c5e148). The md5s equal those reviewed in BGPRIOR.u1_code.md and CR56.r1_code.md. Contracts theory/inbox/BGPRIOR.u1.md f3d3cc96 and active/inbox/2026-12-14_CR56.r1.md fbf9934e are the ones the wrappers pin.
VERDICT: PASS (no must)

QUOTE: bs_optimizer/theory/inbox/BGPRIOR.u1.md | - θ_k of the new states equals the BESTGAIN state's, relative difference ≤ 1e-6 (`BGPU1_STATE_MAX`).
QUOTE: bs_optimizer/bench/bgpu1_read.py | N, C, R, K = H0 - H0x, Q - Qx, S - H0 - Q, H0x + Qx
QUOTE: bs_optimizer/active/inbox/2026-12-14_CR56.r1.md | - Memory rebuilt: s⁻_k + u⁻_k equals the saved `m_minus` (rotated to weight space), relative ≤ 1e-3 per state (`CR56_MEM_MAX`).
QUOTE: bs_optimizer/bench/cr56_read.py | stop("set overlap")

### Checked
- BGPRIOR.u1: Identity 1 (S = N + C + R + K) and Identity 2 (alpha = -cS - grad.a_perp, signs against bga.State.back = -G+v and alpha_on_F), the reading rule's order and thresholds, the five Verification levels (a failure stops before any table line, NaN compares false) and the four PREDICT keys agree with the contract. The read mode requires the replay's BGPU1 OK with the current bestgain_save.py and oh1.py.
- CR56.r1: the memory recursion and telescoped m_full, the two SE formulas, the C-R5 and C-R6 verdict rules, the four PREDICT keys, the overlap and verification stops and the trace's eta/g_ew check agree with the contract. Both reference logs hold eta and g_ew at every step used (a1 1..300, a2 1..100).
- Refusals before any write: in both wrappers every refusal (args, loss, seed, device, gate, smoke variables, clean tree, contract, output dirs, chain, repro, pins, GPU memory) precedes wc_begin, the first mkdir.
- Non-finite values: cr56_read finite-checks every verification and verdict number; bgpu1_read finite-checks the table's point values and its checks fail on NaN; the stdout guard exits 8 on any printed NaN, and the wrappers also exit 8 on NONFINITE or INVESTIGATE lines and do not print the OK marker.
- Run here (login CPU): bash -n of both wrappers and a compile of the three scripts OK. No GPU path run in this fork.
- State of the runs: bgpu1_replay exit=0 (BGPU1 OK); cr56_trace exit=KILLED (run_task: signal 15) on login13; no bgpu1_read or cr56_read line in node/done.txt yet.

### Findings (none a must)
1. bench/run_cr56.sh:42: the killed cr56_trace left bso_CR56_r1/trace_wrap (provenance and log) and an empty trace_ce/a1, so the same signed RUN line is now refused ("exists and is not an empty directory") until that partial output is moved aside. The refusal is as designed (never overwritten); the relaunch needs the move.
2. bench/bgpu1_read.py:207 and bench/cr56_trace.py:72: makedirs precedes a later md5 refusal (align/summary.json, reference json). The wrappers pin both first; a direct call leaves only an empty folder.
3. bench/cr56_read.py:305: C-R6 prints "contributes" where alpha_full is resolved positive on A but not on a half of A, a case the contract's two clauses do not settle (N1 of CR56.r1_code.md). All values are saved.
4. bench/run_bgpu1.sh:70: asks 4096 MiB against the record's mem_mib 4000 (finding 2 of BGPRIOR.u1_code.md, unchanged).

CODE: PASS

## Range a495bd13b12a..b39ff28177e5, code expert fork, job 20261214-103525_NONE_bench_review_1900

VERDICT: PASS (no must)

QUOTE: bs_optimizer/active/inbox/2026-12-14_Tb.m1.md | Code change: `run_tbm1.sh` does not call `wc_check_runq`; in its place it refuses a gated run unless `GATE` = `Tb.m1`
QUOTE: bs_optimizer/bench/run_tbm1.sh | CONMD5=f4ba905c08e56598f72c38cc76924e19

### Checked
- Range: diff md5 420ab896a47c03d83b956ad099013389, run_tbm1.sh and smoke_tbm1.sh only (install 5631dbff). Installed files equal held/Tb.m1/code_r03; tb_m1.py is unchanged in the range.
- The change is the contract's Launch paragraph: GATE = Tb.m1 refusal in place of wc_check_runq, both scripts take md5 f4ba905c08e56598f72c38cc76924e19 (equal to the contract's md5 now). Every other refusal stays.
- Lane and repro under run_task.py: a non-CPU run takes the lane's directory lock (runq_lock), runs check_repro and passes GATE and REPRO_LOG into the command's environment. The wrapper still runs wc_check_repro and the clean, contract, pin and GPU-memory checks.
- Refusals before any write, run here (login CPU, CUDA_VISIBLE_DEVICES empty): GATE unset, GATE = Tb, wrong YCONMD5, YN set, YDEV=cpu, YLOSS=ce each exit 3 with nothing written; with GATE = Tb.m1 and REPRO_LOG=/nonexistent the run passes the GATE check and TREE CLEAN and stops at the repro refusal, nothing written.
- Non-finite values: tb_m1.py turns a non-finite result into exit 8 (tb_m1.py end of main); the wrapper stops the state loop, prints INVESTIGATE, exits 8 and never prints TBM1 OK. Unchanged by the range.
- bash -n of both scripts OK. pipeline.run_gate(Tb.m1, tbm1_gpu2) returns no reason. No GPU run here.

### Findings (none a must)
1. bench/run_tbm1.sh:13: GATE is an environment variable only, so a hand launch with GATE=Tb.m1 passes without the field gate or the lane lock. It is the form the contract names (run_q1r1.sh, run_tbu2.sh).
2. bench/smoke_tbm1.sh:54: the added "GATE unset" case has not run inside the smoke (the contract states tbm1_smoke_cpu is not rerun). The same refusal was run here directly.

CODE: PASS

## Range b39ff28177e5..3095a9140ca2, code expert fork, job 20261214-105922_NONE_bench_review_4a58

VERDICT: PASS (no must)

QUOTE: bs_optimizer/theory/inbox/q1.r1.u2.u1.md | 2. The recomputed B_rr and B_ff match the saved b on S to 1e-3 relative at all ten states; otherwise abort.
QUOTE: bs_optimizer/bench/q1r1u2u1_exch.py | if not bool(torch.isfinite(dec).all()):

### Checked
- Range: diff md5 a94e220e57be65618f14f2613f89565c, two new files (install 9bd2dba5): q1r1u2u1_exch.py (md5 7794c113) and run_q1r1u2u1.sh (md5 d11a90c1). Both equal the staged held/q1.r1.u2.u1/code_r01 copies reviewed in q1.r1.u2.u1_code.md. No other bench file changed, so no other task's script is affected.
- Contract (md5 21dc0d2f, equal to the md5 in the smoke's run_task line): corners and their (state, preconditioner) keys, H_P / H_th / J, the reading rule's counting, pass, accounts, ordering dependence and end states P/S/E/N, the capped split and its limit, verification 1-4, the three PREDICT keys and the RUN lines agree with the code.
- Refusals before any write: every wc_refuse, the repro check and the GPU memory check precede wc_begin. bso_q1r1 and bso_q1r1u1 are only read; all ten states and ten corner files exist now.
- Non-finite values: a non-finite decrease on S (uncapped or capped) stops with INVESTIGATE (status 7, wrapper exit 6, no OK marker); a NaN fails the rebuild, saved-loss, saved-b and identity checks; a non-finite root test leaves the capped split unprinted.
- Smoke: q1r1u2u1_smoke_cpu ran through run_task.py during this review, exit=0 (done.txt), SMOKE CHECK OK, Q1R1U2U1 SMOKE OK, PROVENANCE UNCHANGED. Its provenance.txt matches both patterns the GPU mode greps for. Run here (login node, read only): bash -n of the wrapper and ast parse of the script, pass. No GPU run here.

### Findings (none a must)
1. bench/q1r1u2u1_exch.py:38: a failed check goes through q1r1_parts.stop, which writes results.json labelled task q1.r1 (empty states) into this task's output folder, beside exch.json. The INVESTIGATE line and the exit code are correct.
2. bench/run_q1r1u2u1.sh:27: WC_CONTRACT is a theory/inbox path whose md5 is part of the start/end provenance comparison; a merge that moves the file during the run ends it with PROVENANCE CHANGED (exit 5), no OK marker. The run is minutes long.

CODE: PASS

## Range 3095a9140ca2..5902848c456a, code expert fork, job 20261214-111642_NONE_bench_review_484b

VERDICT: PASS (no must)

QUOTE: bs_optimizer/active/inbox/2026-11-30_1938_active-admin_D6-GN-diag-transport-rev4.8.md | A state counts toward (A) or (B) only where all four readings agree; otherwise the state reads (C).
QUOTE: bs_optimizer/bench/d6_onestep.py | REPLAY_OK = {"3798cd92db19f40ff355d1a233ea1d10"}    # the d6_onestep.py md5 that wrote the rev 4.6 replay states (read, not rerun)

### Checked
- Range: diff md5 90ecb1524f91ad5cad3070ffe3961049, d6_onestep.py and run_d6.sh only (install 41b87ec6, D6 code_r50). Installed md5s 96a505e7 and 142656cc equal the held/D6/code_r50 files passed in D6_code.md; wrap_common.sh is unchanged (7cf5f346); the contract is rev 4.8, md5 c82b7b98, as pinned.
- D6 against rev 4.8: TEST outcomes T1/T2/T3, D seed 31003 split in halves, the signed two-sided capped step, Z^A, Z^B, the dec_a precondition, the four readings, the guard at 90/95/99%, routing and pass markers agree with the contract and the tm5 ruling.
- Importer of the changed script: s5c_readout.py uses K, KR, LR, replay, transport; only replay's two INVESTIGATE exits changed (1 to 8), which run_s5c.sh passes through as 8.
- Run here (login CPU, 4 threads, wrapper smoke, outputs in $SCRATCH/hn_logs/held/bench_review_484b/): test on the real replay states: ETAD TEST DONE outcome=T2, D6 TEST OK, exit 0; onestep: ONESTEP DONE, BRANCH CE, D6 OK, exit 0; a smoke hook without the smoke switch: ABORT exit 3, no directory made. Cut sizes: no value is read. bash -n and an ast parse pass.
- Refusals before any write: all wc_refuse calls and the GPU memory check precede wc_begin. Non-finite values: arm, scale, g_D, TEST and scored-loss checks exit 8 and the wrapper passes 8 through.

### Findings (none a must)
1. bench/run_s5c.sh:50 and bench/s5c_readout.py:491: both require the installed d6_onestep.py to be the replay's writer (3798cd92; now 96a505e7), so reusing the bso_S5C replay now refuses (before any write in the wrapper). s5c_readout15_ce_s5 ended before this install. A rerun, or new code calling load_states on those states, needs the writer md5 pinned as d6_onestep.py REPLAY_OK does.
2. bench/d6_onestep.py:699: the contract names the shadow draws among the sets D is disjoint from and an overlap print; the code checks F, G~ and the scored batches, not the shadow draws, and prints only on failure.
3. bench/d6_onestep.py:780: ZTEST prints dec_a, Z^A, Z^B but not the gain with its SE, which the theory prediction for rev 4.8 reads; it follows from the three saved SEs in onestep.json.
4. bench/d6_onestep.py:734: the self-projection eta* readout prints nan when u^T G u is not positive, with no INVESTIGATE under T2; never read by the branch.
5. bench/d6_onestep.py:683: rev 4.6's readouts rho_T, "depends on T", the gain medians and the b09 guard are no longer printed (contract: "all else unchanged"); the rev 4.6 run holds them and no branch reads them.

CODE: PASS

## Range 5902848c456a..b75f25bee2ff, code expert fork, job 20261214-112528_NONE_bench_review_089c

VERDICT: PASS (no must)

QUOTE: bs_optimizer/active/inbox/2026-12-14_q1.r1.u3.m1.md | Exactly one end state, printed by code from calls 52 and 97
QUOTE: bs_optimizer/bench/q1r1u3m1_path.py | if not abs(u - d) <= TOL_STEP * d:

### Checked
- Range: diff md5 55c7d6fb3ff1c846616abbd6b498410c, one new file (install 950afdaa): q1r1u3m1_path.py, md5 6bbdc2a9, equal to the staged copy passed in q1.r1.u3.m1_code.md. No other bench file changed and no other bench script imports it, so no other task's script is affected.
- Contract (md5 5cf1804f, the md5 in the run's run_task line): factors L, S, Z, W and their product, t = 2..k-1 and c_t, the q, k, v, o and g-weighted records, lr_j, the four pinned input md5s, verification 1-4, the carrying criterion, end states (a)-(d) from calls 52 and 97, the key names and the RUN line agree with the code.
- Refusals before any write: a non-CPU YDEV exits at import and a non-empty --out is refused before the folder or log is touched. Inputs are only read.
- Non-finite values: the replays' theta and g are checked finite; a NaN in Dbar, |u_j| or a factor fails verification 2-4 (every comparison is written "not x <= limit" or tests isfinite); verification failure and a failed log-ratio sum exit 9 with no end state and no decision key.
- Run (read, not rerun): q1r1u3m1_s6_cpu through run_task.py, exit=0, Q1R1U3M1 OK; V2 differences 0, V3 2.5e-16, V4 5.1e-14. Spot check from the printed rows: delta_L at call 52 = ln(15.2576/16.581) = -0.083 as keyed; the carrier sets {} at 52 and {L} at 97 follow from the printed ratios, so end state (c).

### Findings (none a must)
1. bench/q1r1u3m1_path.py:204: the input md5 checks run after --out and log.txt are made, so a failed or missing input leaves a non-empty folder that the same RUN line then refuses. No end state or OK marker results.
2. bench/q1r1u3m1_path.py:28: YDEV defaults to cpu rather than being required (SWARM_SETUP, shared login node); other values are refused. As already noted in the task's code review.

CODE: PASS

## Range b75f25bee2ff..873c7031f810, code expert fork, job 20261214-113805_NONE_bench_review_b01b

VERDICT: PASS (no must)

QUOTE: bs_optimizer/theory/inbox/Tb.m1.m1.md | Gate (exit 8 if missed): −cQx rebuilt from these reproduces u_mu to 1e-8 relative per tensor
QUOTE: bs_optimizer/bench/tb_m1m1.py | if not gate_rel[n] <= TOL_U:

### Checked
- Range: diff md5 2ae5024aa60621cbd8a93217355ebe1a, two new files (install 167ae3c5): tb_m1m1.py (md5 6dee978f) and run_tbm1m1.sh (md5 2e4ef547). Both equal the staged $SCRATCH/hn_logs/held/Tb.m1.m1/code_r01 copies passed in Tb.m1.m1_code.md. No other bench file changed and no other bench or node script names them, so no other task's script is affected.
- Contract (md5 466050e6, as pinned): M, x, the rank q_i, q_x, q_u, q_w, q_e, the pooled sums, the two commutator ratios, the u_mu gate, the input md5s, the three PREDICT keys and label, the RUN line and the pass marker agree with the code.
- Refusals before any write: every wc_refuse, the pin checks, the contract check and the output-absent check precede wc_begin; a smoke switch with GATE set is refused. Inputs are only read.
- Non-finite values: a NaN or zero u_mu fails the gate (every comparison "not x <= limit"); any non-finite reading stops after both states with INVESTIGATE (exit 8, passed through by the wrapper), no PRED line and no OK marker.
- Run here (login node, CPU, 4 threads): bash -n and an ast parse pass; the wrapper smoke (the first end to end; output $SCRATCH/hn_logs/held/Tb.m1.m1/bench_review_b01b/): PINS OK, gate 3.99e-13 (500) and 6.46e-13 (150) against 1e-8, PROVENANCE UNCHANGED, TBM1M1 WRAP SMOKE OK, exit 0. Its readings are on random tensors and no value is used.

### Findings (none a must)
1. bench/run_tbm1m1.sh:22: the contract is pinned under theory/inbox/ and its md5 is in the start/end provenance comparison; a merge that moves the file refuses the run (before any write) or, during the run, ends it with PROVENANCE CHANGED (exit 5), no OK marker.
2. bench/tb_m1m1.py:149: on b0.w1 and b1.w1 (rows > cols) commute_x divides by the rows operator, the larger side. This follows the contract's formula with Q_U on the rows; cite the two values with that denominator. No PREDICT line uses it.

CODE: PASS

## Range 873c7031f810..b2e6fb7adb33, code expert fork, job 20261214-114335_NONE_bench_review_5bd7

VERDICT: PASS (no must)

QUOTE: bs_optimizer/theory/inbox/q1.r1.u2.u2.md | The wrapper checks the clean tree, the md5 pins, the smoke's OK from the same script and `repro_ok.sh`.
QUOTE: bs_optimizer/bench/q1r1u2u2_mr.py | if not sn <= snorm[-1] * (1.0 + MONO_REL):

### Checked
- Range: diff md5 205b6d5c4298d9c593d876ff8baba7da, two new files (install af9d7c74): q1r1u2u2_mr.py (md5 ff4e763b) and run_q1r1u2u2.sh (md5 aa269861). Both equal the staged code_r01 copies passed in q1.r1.u2.u2_code.md. No other bench file changed and no other bench or node script names them, so no other task's script is affected.
- Contract (md5 6ed0f651): right-hand sides, P' = the pinned limit_projection with E removed inside its base, the smoothed CG, the 125/250/2000 stop rule, verifications 1-4, the reading rule, the four keys, the PREDICT and RUN labels, the wrapper's limits and the pass marker agree with the code.
- Refusals before any write: GATE, loss, seed, smoke variables, device, non-empty output, clean tree, the four wrapper pins, smoke-before-run on the same script md5, repro and GPU memory all precede wc_begin. Inputs are only read; the 14 state and vector files and results.json match their pinned md5s on disk now.
- Non-finite values: q^TGq, |r|^2 and the true residuals are tested finite; verifications 1-4 are written "not x <= limit", so a NaN halts; each halt exits 8, which the wrapper passes through with no OK marker and no PRED key.
- Run here: bash -n and an ast parse pass. The script's CPU smoke (dbg_q1r1u2u2_code/, same md5) was read, not rerun. The wrapper has not run end to end: it requires GATE, so its first run is the RUN smoke line.

### Findings (none a must)
1. bench/q1r1u2u2_mr.py:331: the state and vector md5s are checked only in python, after the output folder exists (the wrapper pins results.json, not these); a mismatch ends in exit 8 with a non-empty folder that the same RUN line then refuses. No result is read.
2. bench/run_q1r1u2u2.sh:30: the contract is under theory/inbox/ and enters only the provenance md5 list; a move by a theory merge during the run ends it with PROVENANCE CHANGED (exit 5), no OK marker.
3. bench/q1r1u2u2_mr.py:262: classify() has a class "stopped" that the contract's reading rule does not name; it counts as unsolved. A fact that meets it says so.
4. bench/run_q1r1u2u2.sh:37: the 75 min limit leaves about 9 min over the stated worst case on an unshared GPU; a timeout leaves partial results and a folder that the same RUN line refuses.

CODE: PASS

## Range b2e6fb7adb33..50895f225e04, code expert fork, job 20261214-121919_NONE_bench_review_cac4

VERDICT: PASS (no must)

QUOTE: bs_optimizer/theory/inbox/q1.r1.u3.m1.u1.md | M2_f = B·D²·H to 1e-10; R ≤ 1 + 1e-10 for qk and vo; κ ≤ 1 + 1e-12.
QUOTE: bs_optimizer/bench/q1r1u3m1u1_null.py | if not x["kappa"] <= 1 + TOL_KAP:

### Checked
- Range: diff md5 13ef88999dbacf2017c13a4251fdd5b5, one new file (install a7fa84ad): q1r1u3m1u1_null.py, md5 dc57d2db, equal to the staged copy passed in q1.r1.u3.m1.u1_code.md. No other bench file changed.
- Contract (md5 51837e43): the parts of N_theta g, M2_f, B, D2, H, kappa, the carriers, the four end states, calls 22/52/97 deciding, verifications 1-4, the keys, the PREDICT and RUN labels and the OK / INVESTIGATE markers agree with the code. The two parent files it takes code from match their pinned md5 on disk now.
- Refusals before any write: the three env values, the two code md5 values and a non-empty --out are refused before anything is written.
- Non-finite values: replay theta and g are tested finite; a non-finite null part reaches nu, Nbar, M2 and kappa, and "not kappa <= limit" fails; factors are tested finite and positive; a failed check exits 9 with no end state and no decision key.
- Not rerun here: the CPU tests of the same md5 in q1.r1.u3.m1.u1_code.md. The RUN has not started (no output folder).

### Findings (none a must)
1. bench/q1r1u3m1u1_null.py:187: the running maxima (split, parts here; Null.worst in q1r1u3_mem.py) use max(old, new), which drops a NaN new value, and lines 206-208 keep LN and mean M2 without their own finiteness test. No path was found where these are NaN while |n|^2 is finite (same inputs), and a NaN |n|^2 fails kappa.
2. bench/q1r1u3m1u1_null.py:312: the input md5 check runs after --out exists; a mismatch stops with exit 9 and leaves a non-empty folder that the same RUN line then refuses. No result is read.

CODE: PASS

## Range 50895f225e04..c89d9a2378be, code expert fork, job 20261214-123928_NONE_bench_review_9baa

VERDICT: PASS (no must)

QUOTE: bs_optimizer/theory/inbox/q1.r1.u2.u2.u1.md | 3. Σ_f X_f = Δ_p(7) − Δ_p(6) to 1e-8 at all five calls.
QUOTE: bs_optimizer/theory/inbox/q1.r1.u3.u1.md | 4. P + K + N = C² to 1e-10.
QUOTE: bs_optimizer/bench/q1r1u3u1_align.py | if not worst_s <= TOL_SUM:

### Checked
- Range: diff md5 97b3b050903004dde23f3d33adaca610, three new files (installs 02ead8fd, 77031e86), no earlier bench file changed: q1r1u2u2u1_mem.py f8e8ca74, run_q1r1u2u2u1.sh 285f10b3, q1r1u3u1_align.py 0140c4cb, each equal to its staged copy passed in q1.r1.u2.u2.u1_code.md and q1.r1.u3.u1_code.md (MD5SUMS md5 455f1d5d and 6bc1cce9).
- Contracts (md5 2b27e0f5 and 766e3193, unchanged since those reviews): read whole against the installed code. Seeds and rates, the factors and their identity, the label and carrier rules, end states, verifications, keys, PREDICT and RUN labels and the OK / INVESTIGATE markers agree.
- q1r1u2u2u1_mem.py against its parent q1r1u3_mem.py (058e44fc): the diff (read to the start of seed_compare, the rest in the whole file) holds the changes the contract names.
- On disk now: the pinned inputs of both tasks (two replays, three json files) and q1r1u3_mem.py match their md5; the wrapper's eight listed bench modules exist; bash -n passes; bench/ is clean; neither task has an output folder.
- Refusals before any write: env values, device, a non-empty --out and, for u2u2u1, the wrapper's md5, clean-tree, smoke, repro and memory checks are all refused before a write.
- Non-finite values: u2u2u1 tests the step, the gate ratios and every factor finite, and its limits are written "not x <= limit". u3u1 tests the replays, the held gradients and the regenerated gradient; a non-finite C_g or C_n fails verification 3. Each halt exits 9 with no end state.
- Not rerun here: the authors' CPU smokes of the same md5.

### Findings (none a must)
1. bench/q1r1u3u1_align.py:379: max() over the sum_err values drops a NaN that is not first, and Null.worst (q1r1u3_mem.py) uses max(old, new), which drops one too. A NaN P, K or N would need a non-finite a1, a2 or null of them while the held gradients and the null parts of g_t are finite; no such path was found. It would read as "not carried".
2. bench/q1r1u3u1_align.py:295: the input md5 checks run after --out exists; a mismatch ends in exit 9 with a non-empty folder that the same RUN line then refuses. No result is read.
3. bench/run_q1r1u2u2u1.sh:35: the contract is under theory/inbox/ and enters only the provenance md5 list; a move by a theory merge during the run ends it with PROVENANCE CHANGED (exit 5), no OK marker.

CODE: PASS

## Range c89d9a2378be..2c1bd3389e39, code expert fork, job 20261214-125133_NONE_bench_review_b1ef

VERDICT: PASS (no must)

QUOTE: bs_optimizer/active/inbox/2026-12-14_1133_propose-next_active.md | An identity of the definitions; Δ = ln(θ_b,fail/θ_b,fine) = Δ_R + Δ_K + Δ_U. The use of the median for S is a choice.
QUOTE: bs_optimizer/bench/p12141142ac_top.py | if not emiss <= QUAD_REL:

### Checked
- Range: diff md5 f61f51d8f35b131d8d81363a511c81b0 (recomputed), installs da168939 and fe28b1ed: p12141142ac_top.py d0d1a8cc and run_p12141142ac.sh 6dbdde48 (new), run_cr56.sh 92917571 (header md5 and CONMD5 only); each equals its staged copy passed in P12141142ac_code.md and CR56.r1_code.md. bench/ is clean.
- P12141142ac against its contract (md5 1430fc12): the body and whole operators, Lanczos, R, K, U and S, verifications 1-3, the carrier and end-state rules, the keys, the OK / INVESTIGATE markers and both RUN labels agree. The six state md5s and DF92's results.json md5 match the files on disk.
- CR56.r1: the new pin equals the committed contract (md5 edba6338).
- Refusals before any write: GATE, YLOSS, YSEED, device, non-empty folder, clean tree, pin, smoke, repro and GPU memory precede wc_begin. Run here: the wrapper with GATE unset exits 3 with nothing written. bash -n passes on both wrappers.
- Non-finite values: every G v and Rayleigh quotient is tested finite, the limits are written "not x <= limit" (a NaN R, K or U fails R K U = theta_b), Delta <= 0 or NaN halts; exit 8, no end state.
- Not rerun here: the CPU test of the same md5 in P12141142ac_code.md. No run of p12141142ac_* or cr56_*_r2 is in done.txt.

### Findings (none a must)
1. bench/p12141142ac_top.py:236: the running maxima (also lines 254-256) use max(old, new), which drops a NaN new value. No path was found where a NaN stays hidden: it would also enter G v or e, which are tested.
2. bench/run_p12141142ac.sh:28: the contract md5 is recorded, not checked (no wc_check_contract); the field gate of run_task.py checks the contract before launch.
3. The three PREDICT lines are in the contract only; P12141142ac_theory.md has none, so node/predict_score.py will not score the run (as in P12141142ac_code.md).
4. bench/cr56_trace.py:2 and cr56_read.py:2 still name the old contract md5 fbf9934e (comment only).

CODE: PASS

## Review of 2c1bd3389e39..b4b928f7e5db (job 20261214-130442_NONE_bench_review_0d96, HEAD c0f0fb78), fork of the code expert

VERDICT: PASS (no must)

RULINGS: both scripts are measurements on saved states and gradients, with no training step and no statement about training, the best step or R. rho_hat_32 is a root-test estimate under the 0.999 guard; order 1, CG 250, 6 projection rounds and 48 batches are labelled truncations of stand-ins. Muon and SOAP are reference points.

QUOTE: bs_optimizer/theory/inbox/Tb.m1.u1.md | Gates, before any reading (a failure is exit 8, INVESTIGATE)
QUOTE: bs_optimizer/theory/inbox/E9R.u1.u2.md | No end state if a Verification check fails.

### Checked
- Range: diff md5 6ba49c9f9bb3e21bd4d443c4fab89765 (recomputed), installs dbcfab63 (E9R.u1.u2) and 72e8b039 (Tb.m1.u1): e9ru1_soapmem.py a14388b1, tb_m1u1.py d18044d2, run_tbm1u1.sh 7b821522, smoke_tbm1u1.sh cf31a84c, all new files, each equal to its staged copy passed in E9R.u1.u2_code.md and Tb.m1.u1_code.md. bench/ is clean; bash -n and a Python parse pass.
- Tb.m1.u1 against its contract (md5 6345020d): the inputs, both operators, the fresh draws and weights, gates 1-5, the corners, T, N, L and the row rule, the printed keys, the two RUN commands and the pass lines agree.
- E9R.u1.u2 against its contract (md5 722a5c51): the pinned inputs, the two arms that differ in one flag, a_k, e_k, r_k, Verification 1-3, the end states and the RUN line agree; bso.tf32_set restores the flags it changes.
- Refusals before any write: in run_tbm1u1.sh GATE, loss, contract md5, smoke variables, device, output path, clean tree, repro, pins and GPU memory all precede wc_begin. In e9ru1_soapmem.py the YDEV, device and existing-folder refusals precede the folder; the input checks do not (finding 1).
- Non-finite values: tb_m1u1.py gates compare "x <= limit" or "value < 0" (a NaN fails, exit 8), and check_finite over dirs, solves, corners and the draw check runs before any corner is read; e9ru1_soapmem.py tests e and the arm difference finite and fails a NaN verification, exit 9, before any key or end state.
- Not rerun here: the CPU smokes of the same md5s recorded in the two code notes.

### Findings (none a must)
1. bench/e9ru1_soapmem.py:64: the output folder and log are created before the input md5 checks (L177-L181) and the layout check (L188). A failed check halts with INVESTIGATE and no end state, but leaves the folder, so the same RUN line is then refused. Both pins matched at the code review.
2. bench/tb_m1u1.py:302: a corner with cos^2 undefined or exactly 0 (L284, L289) makes the CORNER line format None and end in a TypeError (exit 1, wrapper exit 9) rather than a column-0 INVESTIGATE; check_finite does not see None. No reading results.
3. bench/e9ru1_soapmem.py:127: max(worst, x) drops a NaN defect of Q^T Q. It is a record only; a non-finite Q would enter m_arm, which is tested.
4. bench/e9ru1_soapmem.py:42: --smoke is not refused when GATE is set; only the signed command keeps it off. Its keys carry SMOKE_.
5. Neither task has a _theory.md gate note with its PREDICT lines, which node/predict_score.py reads, so neither run is scored by script (theory role's files; also noted at both code reviews).

CODE: PASS
