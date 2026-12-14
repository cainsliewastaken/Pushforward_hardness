# MCOS code review of held/MCOS/code_r01/ (code role, dispatcher fork, job 20261214-023404_MCOS_code_review_dce5)
CONTRACT: bs_optimizer/active/inbox/2026-12-13_2354_propose-next_active.md md5 9f7031adf211498b96804ea5e02364c2 (file at HEAD 0f4d18a; the four audits passed md5 c93864b76ea171639b2dd23ba42f8197)
diff_md5 7e2668fb3197623b04e889ac1abcc356; mcos.py md5 b46b62627055296dfa5204712e154434; run_mcos.sh md5 032b96e0bf5e8887121d58c8c390bb4f.

## Verdict: FAIL (two must findings; neither is in the estimators)

B1 (must). The diff runs a contract text that no role signed. run_mcos.sh:21 pins md5 9f7031ad and mcos.py:69 draws H with seed 31061. The task record and all four passes are on md5 c93864b7, whose L46 says seed 31097. The one-seed edit came in commit 212e7a9 (an OH1 follow-up job). As things stand node/swarm/pipeline.py:542-543 refuses both labels ("contract ... changed since it was signed"), and with the signed text restored the wrapper's own md5 check would refuse instead. Fix, one of two: (a) active restores L46 to the signed text (c93864b7) and code sets SEED_H = 31097 and CONMD5 = c93864b76ea171639b2dd23ba42f8197; (b) active re-signs 9f7031ad (CARRIED line or new audit) before the run, and the code stays. (a) needs no new audit. The closed note (W5) flagged the same edit as wording; the seed changes no audit item, but the gate compares md5s.

B2 (must). mcos_smoke is refused every time it is launched. The signed command is `bash run_mcos.sh smoke`; node/swarm/run_task.py:89-90 gives it a fresh environment with CUDA_VISIBLE_DEVICES=0 and no YDEV. run_mcos.sh:14 sets no YDEV for smoke, so bench/wrap_common.sh:35 exits 3; with YDEV=cpu set, run_mcos.sh:32 would still refuse the non-empty CUDA_VISIBLE_DEVICES. mcos_smoke is first in the plan, so mcos_ce never starts. Fix: in the smoke branch of run_mcos.sh, `export YDEV=cpu CUDA_VISIBLE_DEVICES=` and drop the two refusals at L31-L32.

## What was checked and passes
- Python path on the tiny model (copy of mcos.py, bench on PYTHONPATH, login CPU): exit 0, SELFTEST stats OK, saved-file m rel 0 at both states, MCOS OK. Log: $SCRATCH/hn_logs/held/MCOS/review_smoke_2074695/run.log. The wrapper itself was not executed.
- Main-run inputs, read on CPU: repro_r22 state_k150/k500 hold names, theta, gB, lr_call, state{exp_avg, exp_avg_sq, Q, step} as load_saved reads them (lr_call 0.01875 at k = 150; step = k - 1); onestep_r26 x_groups are 8 x shape stacks over D in index order; the F1c json has one SOAP arm at 0.025; all six pinned md5s (contract aside) match.
- R-H1 / theory-to-code: soap_parts equals bench/d3_scale.py's (the rebuilt step dropped); published soap.py steps before its preconditioner update, so the captured state gives t = k and the bias factor and weights w_i (sum 1, S2 = 1/19) are right. S, sigma^2, c, E, V, rho, rho_Q and the delete-one jackknife match the contract's item 4-5; one group is 32 sequences = one batch. |a|_M^2 = |S dz|^2/N with S = diag(sqrt p)(I - 1 p^T) equals stepgap.Gv's weighting, cross-checked in the run. The reading rule and the 5-of-6 count match L58-L63. Checks stop with INVESTIGATE before any rho.
- Keys cos_k, rho_k, rhoM_k, rhoE_k match the theory PREDICT lines; the wrapper's grep passes them to the run log.

## Not blocking
- run_mcos.sh:7 and :53 say and check 6000 MiB; the run spec states 12000. The launcher waits for the larger figure.
- The 8 D group means are compared with D4's x_groups and only the largest relative difference is recorded.

QUOTE: bs_optimizer/active/inbox/2026-12-13_2354_propose-next_active.md | G = Ψᵀ H Ψ on H (256 sequences, seed 31061, in no group)
QUOTE: bs_optimizer/node/swarm/run_task.py | "CUDA_VISIBLE_DEVICES": "0", "GATE": tid}
