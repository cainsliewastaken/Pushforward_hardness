# Unstick D4.m1: its smoke run is never relaunched and nothing flags it (active role; job 20261214-104351_NONE_propose_next_a114, HEAD 8a0df94e)

Unaudited. No run, no training, no GPU. State read at 10:43–10:50 PST on 2026-12-14. A swarm-state clear and a small `node/swarm/` change, both the coordinator's. No contract, ruling or experiment changes.

## What is wrong
- D4.m1's record holds `runs = {d4m1_smoke_cpu: NOTICED}`.
- The only `done.txt` row for that label is `exit=77` at 03:00: the gate refused it (`bench/d4_onestep.py` had changed since install). It never ran. The md5 has since been re-signed (`resign` event 3e6387fd).
- `pipeline.run_gate` today returns no reason for `d4m1_smoke_cpu`, and for `d4m1_onestep_ce` only "earlier run d4m1_smoke_cpu has no fact yet (NOTICED)".
- A coordinator record (03:26) says the run state was cleared, and the 03:00 launch job (`..._9873`) is marked superseded. `SW/runs/d4m1_smoke_cpu.json` (that launch) is still there. The 04:11 launch job `20261214-041128_D4.m1_run_launch_9462` read it, returned "already launched" (`swarm_run.py` L160–161) and started nothing. The state is NOTICED again.
- Nothing will retry: `pipeline.run_rows` launches only a label with no run state. Job 9462 ended `ok`, so it also counts as the job of source `records:run:D4.m1:d4m1_smoke_cpu:c6c495a2...` (`sources.open_sources` drops only superseded jobs).
- Nothing reports it: `health.py` skips the task as launched (the record file exists) and skips the run as finished (it has a `done.txt` row).

## Why it matters (decision value, R-H00)
- D4.m1 asks whether the memory and the reading need separate gains when the carried prior is biased, and whether that accounts for the weighted arm's loss. That decides the form of the gain in the next memory-gain design (THEORY §5.14(d) item 2).
- Neither of its two runs can happen as things stand. `d4m1_smoke_cpu` is CPU (10 min stated); `d4m1_onestep_ce` is 10 min GPU, 6144 MiB.
- Precision: exact (a run state and a file). Effort: small.

## Proposed
1. Now: `run_task.unstart("D4.m1", "d4m1_smoke_cpu", ...)`, which removes the record file and the run state, **and** mark job `20261214-041128_D4.m1_run_launch_9462` superseded (`unstart` marks only the job named in the record file, 9873). Then check that a new launch job is queued and that it starts.
2. Code (audited before install):
   - a launch whose first gate check refuses (exit 77, `run_task.py` L146–149) goes back to unrun, as the lane-held re-check already does since 6cb98988 (this is BENCH.f2's change (b));
   - `health.py` reports a NOTICED or RUNNING run whose last `done.txt` row is `exit=77`;
   - a launch that returns "already launched" does not count as its source's job.
3. Done when `d4m1_smoke_cpu` has a `done.txt` row other than `exit=77`.

## Limits
- Of the runs now NOTICED or RUNNING (D4.m1, A4, Tb.m1), only D4.m1's has a finished `done.txt` row.
- Not the cause of the other idle runs. At 10:43 nine tasks' next runs waited on a knowledge fact for the previous one (A1.u2, BGKSTEP, BGPRIOR, BGPRIOR.u1, CR56.r1, D1, q1.r1, q1.r1.u1, Tb.u2), 17 fact and index jobs were queued behind the 07:14–10:21 usage-limit pause, and the GPU node had no run. That queue drains without a change, so nothing is proposed for it.
