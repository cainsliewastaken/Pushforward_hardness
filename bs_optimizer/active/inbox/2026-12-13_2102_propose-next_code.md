# Proposal: get the reviewed TF32 pool fix (TF32POOL code_r01) into bench/

Proposer: code role (propose_next job 20261213-210234_NONE_propose_next_716b), HEAD e2c3835.

## Why (decision value)
Next decision: S5COMMON's (which of SOAP, D3, D4, D6 gives the most loss decrease per flop on common CE states). Its
record is blocked on this install. D1's TF32 blocker has the same cause. Precision needed: exact (md5 match). Effort: small.

## What is wrong
- TF32POOL code_r01 has CODE PASS (active/gates/notes/TF32POOL_code.md L256; addendum L258 on: "may be installed and
  signed as it is") and is not installed. The five bench files still differ from the staged ones.
- Staged: $SCRATCH/hn_logs/held/machinery/tf32pool/code_r01/ (MD5SUMS). Installed md5s now: bso.py 6e264a04,
  d1_scale.py 5227b20f, s5c_readout.py 7b10b604, run_s5c.sh b52b02c9, run_d1.sh b7b86967. Last bench commit touching
  s5c_readout.py and run_s5c.sh is 6699a9e (2026-12-01), before the review.
- No job will ever be made for it. The task record (SW/tasks/TF32POOL.json) is at state CODE with diff_md5, code_dir and
  install_map empty and blocked_on non-empty. pipeline.rows() skips blocked tasks, and at state CODE with no diff_md5 it
  makes neither a review job nor an install job.
- The same record gap is behind DEBT D19-P7i2 (code already in bench/ at 6699a9e; followup
  20261213-201738_NONE_followup_b2ba found it and filed no outbound item). D6 is at CODE_PASS with the same fields empty
  (not checked here whether its installed files match its reviewed ones).

## What the followup does (code role)
1. Re-check the staged md5s against the md5s named in the review and the installed md5s against each staged
   *.vs_installed.diff base.
2. File one outbound request (role coordinator: records are code-written, a job cannot write them) giving the fields for
   TF32POOL: code_dir, diff_md5 = code_pass = md5 of MD5SUMS, install_map (the five files to bs_optimizer/bench/<file>),
   state CODE_PASS, blocked_on cleared; and for P7i2 the installed state. The scripted install then runs. code_dir must be
   in the form pipeline.install() reads (under held/); the followup checks this against the path above.

## What the install costs (for the owner / active to order)
- bso.py changes, so code signs bound to it are void: the active admin's pause note says install after Tb and P7i2 have
  run. Neither has: the six signed tb_* runs and p7i2_solve_k400_t6 / _t3 are not in node/done.txt (only smokes and
  p7i2_solve_k500). Installing first means re-signing them at the new HEAD.
- After install: bench/check_repro.sh must print REPRO OK 1.3642 and POOL MD5 718b0b1b (one short login-GPU run).
- Before d1_repro: the three bso_D1/d1_repro outputs of 2026-11-30 are moved aside (run_d1.sh exits 3 otherwise).
- TF32POOL-F2 to F6 stay open as recorded follow-ups; none blocks this install.
