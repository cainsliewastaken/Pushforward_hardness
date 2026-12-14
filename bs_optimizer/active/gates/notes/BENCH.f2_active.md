# BENCH.f2: active role audit (job 20261214-030911_BENCH.f2_audit_d334, 2026-12-14)

CONTRACT: bs_optimizer/active/inbox/2026-12-14_BENCH.f2.md, md5 a704ddace05b551430745230fed163f7 (checked on disk).
HEAD: 8456779. Read only; nothing run. This fork wrote only this file.

QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH.f2.md | **That does not fix D4.m1.** The finding is discharged only when D4.m1's gate returns no reason and d4m1_smoke_cpu has a done.txt row other than exit=77.

## R-H00 (first): PASS
- Decision: whether d4m1_smoke_cpu and d4m1_onestep_ce can launch; behind them, D4.m1's choice of the memory's form. A real outcome changes it: today both are refused and no other row moves D4.m1.
- Precision exact (md5 equality, a gate with no reason). Effort small (two state changes with tests, no GPU). In proportion. It also recurs without (a): D4.m1.u1 plans a further edit of the shared d4_onestep.py (D4.m1.u1.md L70).

## Claims checked against code and disk
- tasks.py: a code event is refused in RUNNING. pipeline.py rows(): a code job only from SIGNED or a failed CODE. True.
- pipeline.py install(): writes only install_map targets under bench/; resign_others queues a text-reply review and nothing reads its line. True.
- run_task.py unstart(): clears only NOTICED or RUNNING; d4m1_smoke_cpu is SCORED (records/scores/d4m1_smoke_cpu.json, "not scorable"). True.
- bench/d4_onestep.py is cbef2c26; D4.m1 binds 70ce0ef1; D4MSE binds cbef2c26, so restoring the old file refuses D4MSE. True.
- "No code round and no run" is right: the change is in node/swarm. The coordinator follow-up 20261214-030854_D4.m1_followup_b16d is pending and carries the change and the done condition.

## Row
- R-H0a-c: PASS (Needed? present; tooling fault; job 7033 reused, not repeated).
- R-H5: PASS (Lookups present; not BENCH.f1).
- R-H6: PASS (cites the refusing lines of code and the bench review finding).
- R-H8: PASS (prediction: the smoke exits 0, resting on m1_regress_r02 on cbef2c26; no GPU cost).
- R-H10, R-H13: N/A (no run). R-H14: PASS (new task). R-S3: PASS (one machinery job).

## Non-blocking (for the coordinator's follow-up and the code audit of the swarm change)
1. Order for D4.m1: apply (b) no later than (a). The refused row has a score record and a pending fact job (20261214-030054_D4.m1_fact_1688). If that job moves d4m1_smoke_cpu to FACT and only the md5 is rebound, run_gate opens d4m1_onestep_ce on a smoke that never ran.
2. (b) should supersede the refused row's pending score and fact jobs, not only the launch jobs: a fact job applied to the relaunched run would be an illegal step and leave the task STUCK.
3. Keep "only done.txt row" to mean a single row (at most one automatic relaunch); a command's own exit 77 (Tb.u2) passes run_gate and would otherwise loop.
4. (c) reads one text line (D4M1-RESIGN) once, by hand, against (a)'s own rule; job 7033 was queued before (a), so this is acceptable only for it.

## VERDICT (active): pass
