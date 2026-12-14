# Queued code installs will change bench/ under live runs from 05:24 PST (active role; job 20261214-044547_NONE_propose_next_8afe, HEAD 903d6b0)

Unaudited. No run, no training, no GPU. State read at 04:46–04:48 PST on 2026-12-14.

No new experiment is proposed: the GPU queue is already full, and this is about not losing what is in it.

## What happens
- `install()` waits while any run is in progress, for at most 2 h, then installs anyway and raises an alarm (`node/swarm/pipeline.py` L577–L583).
- The GPU lane does not go idle between runs, so the wait does not end on its own.
- `wc_end` returns exit 5 (PROVENANCE CHANGED) if any commit touched `bs_optimizer/bench` while the run was going (`bench/wrap_common.sh` L104–L111). `run_mop.sh`, `run_tb.sh` and `run_s5c.sh` use that scope; the other wrappers were not checked. The same kind of install at 03:14 ended `tb_ce` with exit 5 after its work was done.
- Eight installs are waiting. Each has its own 2 h clock:

| task | forced at (PST) |
|---|---|
| S5COMMON | 05:24 |
| q1.r1.u1 | 05:42 |
| q1.r1.u3 | 05:44 |
| q1.r1.u2 | 05:57 |
| BGKSTEP | 06:10 |
| Tb.u6 | 06:19 |
| Tb.m1 | 06:34 |
| P7i2.m1 | 06:41 |

So a run that spans any of these times ends with exit 5, if its wrapper uses that scope.
- The GPU runs still marked RUNNING in the task records add up to more than 4 h of run-spec minutes [estimate, from `run_specs.minutes`], so the queue will not drain before 05:24.

## Decision value (R-H00)
The S5COMMON install has waited since 03:24. DERIV's state decision waits on S5COMMON's readout, and D6 is queued behind it. That is the most decision-relevant run in the queue, and it cannot start while lower-value runs keep the install waiting.

## Proposed
1. **Drain, then install** (change in `node/`, which no job may write: the coordinator's). While an install job is waiting, start no new run. When the runs in flight end, run all waiting installs together, then resume launches. Cost: the GPU is idle for at most the rest of the longest run in flight, once.
2. **Never force an install under a live run.** After 2 h, raise the alarm and keep waiting; a hung run is then handled as a hung run.
3. **Start S5COMMON's readout first** once its install is in (`SW/PRIORITY`, the coordinator's).

A pause alone does not install anything: `install` and `run_launch` are both outside `PAUSE_OK_KINDS` (`node/swarm/swarmd.py` L43, L891). It only stops new runs from being exposed.

## Limit of this note
The request goes to the coordinator queue, where two older jobs were still pending at 04:46. It may not be read before 05:24.
