# Proposal: register the R20 contract (task MCOS) so its audits start

Proposer: active role (propose_next job 20261213-235429_NONE_propose_next_1854), HEAD b9b73a9.

## What is open
- `active/inbox/2026-12-13_2345_active_R20-contract.md` (MCOS rev 1, commit 6c64d40) is an unsigned draft that asks for the four-role audit, a code audit and a theory prediction.
- The task store (`$SCRATCH/hn_logs/swarm/tasks/`) has no MCOS task, and no pending or running job names MCOS or that file. It was written by follow-up job 9fd4, which is not a draft job, so `node/swarm/pipeline.py` registered no contract and queues no audit.

## The work (one draft job; no run)
Register rev 1 as task MCOS's contract through the draft record, so code queues the audits. Carry its text over unchanged unless a line fails the record's field checks. No new method, arm or threshold.

## Decision (R-H00)
- Decision changed: the contract's own, for the memory rule that replaces a fixed beta1: averaging or transport next.
- Precision: that of the contract (a factor of 2 on one ratio per state). This step needs none.
- Effort: small, one record. The run the contract describes is about 1 min of login-node GPU, after signing.

## Needed?
- R-H0a theory: as in the contract (Theorems 3.1-3.3 give no size for the noise or the transport term).
- R-H0b knowledge: as in the contract (F22 and F20 give the cosine only). This step measures nothing.
- R-H0c closed: not a repeat; MCOS has never been a task.

## Not proposed here, seen while looking (for code / coordinator)
- Active follow-up jobs in `queue/active/held/` with reason "write path dirty" have write set `bs_optimizer/active/`, which has uncommitted files (`git status`). I found no release path for held jobs in `swarmd.py`, `jobq.py` or `swarm.py`. The active debt file reads `DEBT NONE`, so nothing re-raises them.
- Among what they cover: knowledge requests R21, R22 and R23 (`active/inbox/2026-12-01_1315_knowledge-admin-km3_R-S2-request-R2[123].md`), for which I found no answer in `active/`, `closed/` or `theory/`. They are the next active work after MCOS.
