# LSORD: code review of held/LSORD/code_r01 (code expert fork, job 20261214-005801_LSORD_code_review_73de, 2026-12-14)

HEAD: 078ef58 (job); fff9e03 at the time of reading
CONTRACT: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md md5 d6e6765a2536e2b23fd6616009552dd7 (recomputed)
Staged: $SCRATCH/hn_logs/held/LSORD/code_r01/ (diff md5 50fae495e459e32308115d35d6a2f3ce = md5 of MD5SUMS); lsord_onestep.py 3ac71a16, run_lsord.sh b1a1131f, both match MD5SUMS.
VERDICT: FAIL (two musts, both in how the wrapper runs under node/swarm/run_task.py; no must in the theory-to-code trace)

## RULINGS (best_step/BEST_STEP.md)
L21 (no partial sum as a result) is obeyed: every order is printed as a truncation of the scale rule. §8 L191 (nothing about more than one step) is obeyed: one step is read.

QUOTE: bs_optimizer/bench/wrap_common.sh | [ -n "$own" ] || wc_refuse "not launched by runq.sh on this node (lock owner: $(cat "$lk/owner" 2>/dev/null))"

## Musts
M1. The smoke label cannot run. run_task.py builds the command's environment with GATE=LSORD for every label. The planned smoke command (`env CUDA_VISIBLE_DEVICES= YDEV=cpu OMP_NUM_THREADS=8 bash run_lsord.sh smoke`) does not unset it, so run_lsord.sh:33 refuses with exit 3; lsord_onestep.py:368-369 would refuse again.
Fix: in smoke mode accept GATE (drop run_lsord.sh:33 and the GATE part of lsord_onestep.py:368); keep YDEV=cpu and the empty CUDA_VISIBLE_DEVICES.

M2. No gated run can start. run_lsord.sh:39 calls wc_check_runq, which needs the runq.sh lock directory with this shell's pid. run_task.py takes an fcntl lock on bso_runlock_lane0.flock and writes no owner file, so lsord_mse and lsord_ce exit 3 before any work.
Fix: drop line 39 (run_task.py holds the lane lock and runs check_repro), as bench/run_d4.sh does; keep wc_check_repro on the REPRO_LOG it passes.

The contract says the runs go through bench/runq.sh. The task's run specs go through run_task.py instead: a wording item on the contract.

## Trace (R-H1, R-H1b): agrees
- jvp scale (lsord_onestep.py:121-132) against oh1.py L1033-1070: num = -a1 with a1 = r0.z1/N on the raw residual, den = u^T G u (CE: sum p z1^2 - (sum p z1)^2), den <= 0 gives 0.
- Line scale (L135-139): oh1.line_min (L648) unchanged on zs[:k+1] with no correction terms, on [0, 0.999 rho^]; end point set to top within 1e-5; same step within 1e-5 top (L279-281).
- Caps (L260-261): C-des = rho^32 of pool union batch on MSE (oh1.pool_norms, oh1._nadd) and of the batch on CE; C-arm = rho^24 of the batch. Root-test estimates, labelled; no step is called inside R.
- Delta on fresh sequences in float64; SE two-term over batches and sequences (L148-151); decision rule L162-177 and L341-361 match the contract, including no veto at D = 0 and delta_2 alternative 0.13 giving "indeterminate".
- State files and pins are checked by the wrapper and by load_states. The theory note's metric keys are printed with the value last and pass the wrapper's grep into the node log.

## Evidence from the earlier attempt of this job (read, not rerun here)
$SCRATCH/hn_logs/bso_codereview_LSORD_b0FX/ (drive.py, drive2.py, mse2.log, ce2.log): a CPU run with 2 batches and F 64, all states, with an E1 stop turned into a printed line. Both losses reached "LSORD OK". Not a result. That attempt's output record lists one denied Bash command that contains this loop; I do not know by which command the logs were then made. The verdict and both musts do not depend on them.

## Non-blocking
N1. E1 depends on TF32 (the image sets TORCH_ALLOW_TF32_CUBLAS_OVERRIDE=1). In those CPU logs: MSE eta* rel 8.5e-4 at k=60 and 9.4e-4 at k=100 (limit 1e-3), 1.5e-2 at k=500; CE U check 3.45e-4, 4.73e-4, 2.6e-4 (limit 1e-6). On GPU the MSE values reproduced at rel 0 at all four states (bso_MSEgap_B/mse_s5_gapB_onestep.log), and the CE U check gave max diff 0 (bso_BESTGAIN/grid_ce_wrap/grid.log), there on other k=60 and k=100 files than the pinned a2 ones. So E1 must keep running under the default flags, as staged, and the CE check on the a2 states is not yet shown on GPU. The CPU smoke reads k=60 only.
N2. The smoke runs MSE only; the CE loader and CE E1 are first run by the gated path on the GPU.

CODE: FAIL (M1, M2)

# LSORD: code review of held/LSORD/code_r02 (code expert fork, job 20261214-012515_LSORD_code_review_ded0, 2026-12-14)

HEAD: c83f797 (job)
CONTRACT: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md md5 d6e6765a2536e2b23fd6616009552dd7 (recomputed)
Staged: $SCRATCH/hn_logs/held/LSORD/code_r02/ (diff md5 0ffe159b5fe478ce6774631464b6d302 = md5 of MD5SUMS); lsord_onestep.py 793a6983, run_lsord.sh 9127b03f, both match MD5SUMS. The r01 review is in git history.
VERDICT: PASS (no must finding)

## RULINGS (best_step/BEST_STEP.md)
L21 (no partial sum as a result) is obeyed: every order is printed as a truncation of the scale rule. §8 L191 (nothing about more than one step) is obeyed: one step is read.

QUOTE: bs_optimizer/node/swarm/run_task.py | "CUDA_VISIBLE_DEVICES": "0", "GATE": tid}

## The r01 musts
Diff r01 to r02 (both files compared): only the header comments, the two refusals and the runq call changed.
- M1 fixed: the smoke no longer refuses GATE (wrapper refusal dropped; lsord_onestep.py:368 keeps only DEV == cpu). wrap_common's wc_init refuses GATE only under LSORD_WRAP_SMOKE=1, which run_task's `env -i` does not carry. No GATE refusal in oh1.py, bso.py, yardstick_seq.py, series.py or rootR.py (grep).
- M2 fixed: wc_check_runq is gone; run_task holds the lane flock and runs check_repro; the gated path keeps wc_check_repro on the REPRO_LOG that run_task passes (the path cut from check_repro's final "REPRO OK (...; log <path>)" line), with CUDA_VISIBLE_DEVICES=0 on both sides of repro_ok.sh's GPU check.

## Path under run_task
Task record: plan lsord_smoke, lsord_mse, lsord_ce; commands equal the contract's three lines; install map puts both files in bs_optimizer/bench. The smoke command overrides CUDA_VISIBLE_DEVICES to empty and sets YDEV=cpu; gated labels default YDEV=cuda before wc_init. shifter and shifterimg are in /usr/bin (run_task's PATH). bench has no uncommitted change now. Every file in WC_FILES other than the two new ones is in the bench.

## Trace (R-H1, R-H1b): agrees
- jvp scale (lsord_onestep.py, jvp_scale): -a1/den with a1 = r0.z1/N on the raw residual (oh1.resid0), den = u^T G u (CE: sum p z1^2 - (sum p z1)^2), den <= 0 gives 0.
- Line scale (line_scale): oh1.line_min (L648-673) unchanged on zs[:k+1], dl = [], on (0, 0.999 rho^]; its end-point midpoint is within about 1e-6 of top, inside the 1e-5 snap; same-step rule 1e-5 top.
- Caps (run_dir): C-des = rho^32 of pool union batch on MSE (oh1.pool_norms, oh1._nadd), of the batch on CE; C-arm = rho^24 of the batch. Root-test estimates, labelled; no step is called inside R.
- Delta on fresh sequences in float64; two-term SE (crossed); state_verdict and loss_verdicts follow the contract's rule (no veto at D = 0; delta_2 = 0.13 changing the verdict gives "indeterminate"; Z <= -2 SE keep only where Delta_1 is resolved).
- E1-E3, the set-overlap check and the state pins are present. The theory note's PREDICT keys are printed with the value last and pass the wrapper's grep.

## Non-blocking
N1. E1 runs under the image's TF32 default. In the earlier CPU logs ($SCRATCH/hn_logs/bso_codereview_LSORD_b0FX/, read for the r01 note, not rerun) the CE U check missed 1e-6 on CPU; on GPU it is not yet shown on the pinned a2 states. A miss stops with INVESTIGATE before any arm, so it cannot give a wrong result.
N2. The smoke runs MSE k = 60 only; the CE loader and CE E1 are first run by lsord_ce.
N3. The 25 and 20 min run times are the contract's estimates, not timed; the wrapper stops at 55 min.
N4. Wording: the contract says the runs go through bench/runq.sh; they go through node/swarm/run_task.py.
Nothing was run for this review except file reads, md5sum, diff and a read of the task record.

CODE: PASS

# LSORD: code review of held/LSORD/code_r03 (code expert fork, job 20261214-051302_LSORD_code_review_4980, 2026-12-14)

HEAD: 961a4037 (job)
CONTRACT: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md md5 5ae6957913da717b90930fc18e4a5ed2 (rev 3, recomputed)
Staged: $SCRATCH/hn_logs/held/LSORD/code_r03/ (diff md5 51cfb961d8c7119bf5b1cd58919eeaa0 = md5 of MD5SUMS); one file, run_lsord.sh edf85d4b, matches MD5SUMS; bash -n passes. r01 and r02 reviews are above.
VERDICT: PASS (no must finding)

## RULINGS (best_step/BEST_STEP.md)
L21 (no partial sum as a result) is obeyed: every order is printed as a truncation of the scale rule. §8 L191 (nothing about more than one step) is obeyed: one step is read. No computed quantity changed from r02.

QUOTE: bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md | A commit to one of the run's own files still gives exit 5.

## Change from the installed wrapper (9127b03f), by diff
Header comment, CONMD5, and WC_SCOPE = the contract plus each WC_FILES name as bs_optimizer/bench/<name>. This is what rev 3 asks for. wrap_common.sh (7cf5f346) and lsord_onestep.py (793a6983) are unchanged and not in the install map. The R-H1/R-H1b trace of r02 therefore stands.

## Checked
- WC_SCOPE covers what the run executes from the bench: lsord_onestep imports oh1 (series and rootR through it); oh1 imports yardstick_seq, series, rootR, bso (grep of import lines). soap.py and the states are md5-pinned outside the bench. Every WC_FILES name is tracked. wc_init sets a default WC_SCOPE before the wrapper's assignment, so the narrower one is the one used by wc_check_clean, wc_prov and wc_end.
- Exit 5 is kept for a commit or an uncommitted change to the contract or a listed file during the run.
- lsord_ce, the one label left in the plan: the three CE state md5s and soap.py on disk equal the wrapper's pins; bso_LSORD/ce and ce_wrap do not exist, so no refusal on the outputs; YDEV defaults to cuda; REPRO_LOG comes from run_task.
- Locks: run_task holds bso_runlock_lane0 (directory and flock); check_repro.sh runs runq.sh on the default bso_runlock, a different directory; the wrapper takes none. No self-wait.
- The two CE PREDICT lines of LSORD_theory.md are already in the note.

## Non-blocking
N1. The install map lists run_lsord.sh only, and pipeline._install sets installed_files to the files it copied (node/swarm/pipeline.py L663). After this install the gate's "installed file changed" check no longer covers bench/lsord_onestep.py. It equals the reviewed 793a6983 now; a committed change before lsord_ce would not be refused (the wrapper does not pin it either).
N2. As before: E1's CE U check (1e-6) is not yet shown on GPU on the pinned a2 states; a miss stops with INVESTIGATE before any arm, so it cannot give a wrong result. The CE loader is first run by lsord_ce. The 20 min is not timed; the wrapper stops at 55 min.
N3. Unchanged from r02: repro_ok needs the check_repro log to be newer than the last bench commit, so an install between check_repro and the wrapper's check gives a refusal (exit 3, nothing written).
Nothing was run for this review except file reads, md5sum, diff, bash -n, git reads and reads of the task record and logs.

CODE: PASS
