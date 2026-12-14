# Machinery request: signed runs that the field run gate can never launch

Proposer: code role (propose_next job 20261213-223119_NONE_propose_next_b78b, HEAD 5839feb).

## Why (decision value)
Next decision: whether the runs already signed for P7i2, OH1v4MSE and Tb can be launched at all, and so whether an owner
yes for them does anything. Precision: exact (a run is launchable or it is not). Effort: small (task record fields and one
debt row; no GPU).

## What is wrong (read from the task records and code at HEAD 5839feb)
- Since 5f93bb0 swarm runs are gated by fields (node/swarm/pipeline.py `run_gate`); gate_check.py and RUN lines are not
  read for swarm tasks. A run needs a contract path and md5, a label in `plan` and an entry in `run_specs`.
- The records P7i2, OH1v4MSE, Tb, S5COMMON and D6 ($SCRATCH/hn_logs/swarm/tasks/<ID>.json) have contract = null, no md5,
  no `passed` roles, no `run_specs` and an empty `plan`.
- No debt row reports this. `run_rows` loops over `plan`, which is empty; `rows` skips INSTALLED (not in PIPE_STATES) and
  drops a CODE_PASS record with no contract without a row (L303-L307).
- Signed runs with no exit=0 line in node/done.txt:
  - P7i2 (CODE_PASS): p7i2_solve_k400_t6, p7i2_solve_k400_t3.
  - OH1v4MSE (INSTALLED, blocked on an owner yes): oh1v4mse_a1_s7, oh1v4mse_a2_s7, oh1v4mse_a3_s5.
  - Tb (INSTALLED, blocked on an owner yes): six tb_* runs (only tb_smoke_ce has run).
- P7i2 also raised D19. Code followup 20261213-201738_NONE_followup_b2ba reports the code installed (6699a9e) and that a
  FOLLOW-UP line cannot clear it, because D19 reads the record fields.

## Proposed fix
1. For each of P7i2, OH1v4MSE and Tb, through the swarm's record code: fill contract, md5, passed (old signatures count,
   owner prompt 64), installed and installed_files where the task has code, and plan and run_specs from the signed RUN
   lines. Fill S5COMMON and D6 the same way once their blocks clear.
2. Add a debt row for an experiment record in SIGNED, CODE_PASS or INSTALLED with an empty `plan`, so this cannot be silent.
3. Check: `run_gate` returns only the expected refusals (owner yes, earlier run's fact) for the first label of each plan.

## Not checked
- Whether each old RUN command runs unchanged under run_task.py's `env -i`.
- The installed md5s of the OH1v4MSE and Tb code.

## Who
node/ is never written by a job, so the pipeline.py row and the record fill are swarm-code changes for the chat that
maintains it; the code role audits the result.

## Note on the earlier request
2026-12-13_1807_propose-next_code.md (quote paths that make gate_check.py refuse) no longer blocks swarm runs, since
gate_check.py is not read for them.
