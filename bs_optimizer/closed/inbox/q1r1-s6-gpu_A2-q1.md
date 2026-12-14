# Closed review: result q1r1_s6_gpu against A2:q1 (job 20261214-030445_NONE_closed_review_0c94, closed role, HEAD 78eca5e)

A2:q1: why published SOAP's MSE failures above rate 0.02 are abrupt and seed-dependent (knowledge R1).

**Decision: keep_closed, meaning no second reopening.** This is not a research closure: the question stays open and task q1.r1 carries it.

## What the result is
- q1r1_s6_gpu is the first GPU seed of q1.r1, the task opened by the last reopening of A2:q1. SRC: records/closed/A2-q1.json ("opened": "q1.r1")
- DF68 records it as preliminary, one seed, stand-in, stopped at 7 of 10 states, status open. SRC: knowledge/INDEX.md:116
- At calls 22, 52 and 97 the failing run's a1 is below the fine run's: 0.20659 against 0.65987, 0.2357 against 1.1053, 0.29223 against 0.43786. SRC: $SCRATCH/hn_logs/node/q1r1_s6_gpu.log:42, :48, :54, :59, :65, :70
- The information/operator split is not established: corner c is unsolved at 7 of 7 states. SRC: records/facts/q1r1_s6_gpu.json (differences, first entry)

So the result confirms the per-step gap the reopened task asks about and explains none of it. Nothing in it answers A2:q1 or contradicts the premise of the reopening.

## Why no new task
Every open part already has a task (states read from $SCRATCH/hn_logs/swarm/tasks/ at this review):

| open part | carried by |
|---|---|
| per-step part of the gap, and its seed dependence | q1.r1 (RUNNING: s6 followed, s7 running, s5 planned) |
| split not established; missing calls and pair bootstrap | q1.r1.u1 (PROPOSED) |
| -G_D^+ solves on MSE not converged | q1.r1.u2 (PROPOSED) |
| share of m outside range(G_D), failing against fine | q1.r1.u3 (PROPOSED) |
| F3's early reading against s_A here | q1.r1.m1 (PROPOSED) |

A reopening would open a second task with the question q1.r1 already holds (R-H5, duplicate).

## For the closed admin and for q1.r1 (not part of the decision)
- closed/INDEX.md line 32 (A2:q1) is out of date: it names the contract `active/inbox/2026-12-14_0035_propose-next_active.md` as "in audit, never run". The task record now names `active/inbox/2026-12-13_q1.r1.md`, and the task is running.
- u1, u2 and u3 are only PROPOSED. If q1.r1 finishes and they do not move, A2:q1 has to be checked again for a gap with no follow-up.
- Seeds 7 and 5 use the same 250-iteration CG (records/facts/q1r1_s6_gpu.json), so the split may stay unestablished on them as well. That is u1's and u2's question.
