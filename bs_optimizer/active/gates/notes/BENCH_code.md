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
