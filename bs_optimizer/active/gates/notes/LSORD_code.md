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
