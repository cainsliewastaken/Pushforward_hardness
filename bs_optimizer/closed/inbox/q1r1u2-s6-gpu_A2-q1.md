# Closed review: result q1r1u2_s6_gpu against A2:q1 (closed role, job 20261214-103101_NONE_closed_review_3e73, HEAD e012ceea)

A2:q1: why published SOAP's MSE failures above rate 0.02 are abrupt and seed-dependent (knowledge R1).

**Decision: keep_closed, meaning no second reopening.** This is not a research closure: the question stays open and task q1.r1 carries it.

## What the result is
- q1r1u2_s6_gpu is a run of q1.r1.u2, a follow-up of q1.r1, the task opened by the last reopening of A2:q1. SRC: records/closed/A2-q1.json ("opened": "q1.r1")
- DF92: 1 seed, preliminary, measure-only, order-1 Gauss-Newton with CG 250. SRC: knowledge/facts/DF92.md
- Corner c stays unsolved at 7 of 7 states after the whole known null set is removed from SOAP's m (states solved 0, helped 1). SRC: $SCRATCH/hn_logs/node/q1r1u2_s6_gpu.log:69, :70
- kappa of m and of g_D is larger in the failing run than in the fine run at 3 of 3 matched calls; no cause is read. SRC: $SCRATCH/hn_logs/node/q1r1u2_s6_gpu.log:72, :73

The result rules out one cause of the unsolved corner (the leftover of the 6-round projection) and adds one difference between the failing and fine runs (more weight of m and g_D on small eigenvalues of G_D). It does not say which per-step part of SOAP's step loses the decrease, or why that depends on the seed. It does not answer A2:q1 and does not contradict the premise of the reopening.

## Why no new task
Every open part already has a task (states read from $SCRATCH/hn_logs/swarm/tasks/ at this review):

| open part | carried by |
|---|---|
| per-step part of the gap, and its seed dependence | q1.r1 (RUNNING) |
| information/operator split: missing calls, pair bootstrap, seeds 7 and 5 | q1.r1.u1 (RUNNING), q1.r1.u1.u1 (DRAFTED), q1.r1.u1.u2 (AUDITING) |
| why -G_D^+ m stays unsolved after the known null set is removed | q1.r1.u2.u2 (PROPOSED, opened from this result) |
| why the failing run's m and g_D carry more weight on small eigenvalues | q1.r1.u2.u3 (PROPOSED, opened from this result) |
| state against preconditioner split of h_P | q1.r1.u2.u1 (DRAFTED) |
| share of m outside range(G_D), failing against fine | q1.r1.u3 (RUNNING) |

A reopening would open a second task with the question q1.r1 already holds (R-H5, duplicate). Both differences this result leaves uncovered have an opened task, so neither is a gap without follow-up.

## For the closed admin (not part of the decision)
- closed/INDEX.md, row A2:q1, and closed/SUMMARY.md describe q1.r1 by its stopped seed-6 run [DF68]; they do not mention DF92.
- u2.u2 and u2.u3 are only PROPOSED. If q1.r1 and its follow-ups end without moving them, A2:q1 has to be checked again.
- The record also lists P5 under bears_on_closed; this note does not decide it.
