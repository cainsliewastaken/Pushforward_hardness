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

## Follow-up (code, job 20261213-210419_TF32POOL_followup_6ce8, HEAD 0226dce)

### Checked (read-only; nothing installed or run on a GPU)
- Staged code_r01: `md5sum -c MD5SUMS` OK on every line; md5 of MD5SUMS = 9425ce4e5cd32e07aff1be348e72ec46.
- The five staged md5s equal those in the review (active/gates/notes/TF32POOL_code.md L151 and addendum scope).
- The five installed files equal code_r01/base/; each *.vs_installed.diff applied to the installed file gives the staged md5.
- Since the review HEAD 5cf907c, bench/ changed only in check_summaries.py and gate_check.py (not among the five). bench/ is clean.
- Not run: tb_* real lines (done.txt holds only tb_smoke_ce), p7i2_solve_k400_t6 and _t3.

### Record to write (owner chat: no job and no `swarm` command can write SW/tasks/)
TF32POOL.json:
- state: "CODE_PASS"; blocked_on: []
- code_dir: "held/machinery/tf32pool/code_r01/"
- diff_md5 and code_pass: "9425ce4e5cd32e07aff1be348e72ec46"
- install_map: [{"file": "bso.py", "to": "bs_optimizer/bench/bso.py"}, {"file": "d1_scale.py", "to": "bs_optimizer/bench/d1_scale.py"},
  {"file": "s5c_readout.py", "to": "bs_optimizer/bench/s5c_readout.py"}, {"file": "run_s5c.sh", "to": "bs_optimizer/bench/run_s5c.sh"},
  {"file": "run_d1.sh", "to": "bs_optimizer/bench/run_d1.sh"}]

The dispatcher then queues the scripted install (pipeline.run_rows, PIPE-install-TF32POOL).
S5COMMON.json: clear blocked_on once the install commit exists.
P7i2.json (D19-P7i2): the proposal says its code is already in bench/; not re-checked here.

### Order
Recommended: install now. bso.py is in the USES lists of Tb and P7i2, so their code signs need a re-sign pass (a code
audit, no GPU) before their unrun lines; Tb's lines also still wait on an owner yes, while S5COMMON waits only on this
install. Tb_code.md L290-L293: the change leaves Tb's two run paths unaffected. The proposal's "pause note" saying to
install after Tb and P7i2 was not found here.

After the install: bench/check_repro.sh must print REPRO OK before any run; the old bso_D1/d1_repro outputs are moved
aside before d1_repro.
