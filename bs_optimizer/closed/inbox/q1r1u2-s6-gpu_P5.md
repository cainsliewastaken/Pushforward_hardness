# Closed review of q1r1u2_s6_gpu:P5 (job 20261214-103101_NONE_closed_review_8995, closed role, HEAD e012ceea)

**Decision: keep_closed** (no new task from P5). P5 was an owner hold, not a research closure; it is carried by q1.r1. This decision only says that no second task is opened for it.

## What P5 holds
- P2's information/operator split of SOAP's one-step decrease, re-measured on MSE. Nothing ran under P5; q1.r1 took up the split with its why question. SRC: closed/INDEX.md:26
- Revive condition: a why question tied to a named design decision. It is met by q1.r1. SRC: closed/inbox/q1r1-s6-gpu_P5.md:11

## What this result adds
- DF92 (1 seed, MSE, 7 states, preliminary): corner c (-G_D^+ on SOAP's m) stays unsolved by CG 250 at 7 of 7 states after the whole known null set is removed; the 6-round projection leftover is not the cause. SRC: knowledge/facts/DF92.md:20
- So the MSE split still has no usable corner c. It narrows the reason the split is unreadable; it gives no value of the split.
- Limit: further null directions of G_D are not excluded. SRC: knowledge/facts/DF92.md:27

## Is the gap carried?
- Why c stays unsolved: q1.r1.u2.u2 (PROPOSED). SRC: records/facts/q1r1u2_s6_gpu.json:69
- Why the failing run's m and g_D carry more weight on small eigenvalues: q1.r1.u2.u3 (PROPOSED). SRC: records/facts/q1r1u2_s6_gpu.json:76
- The split itself: q1.r1 and q1.r1.u1 are RUNNING (task records, $SCRATCH/hn_logs/swarm/tasks/).

## Why not reopen
- A task opened from P5 would ask what q1.r1 and q1.r1.u2.u2 ask, on the same states: a duplicate (R-H5).
- The result meets no further condition of the hold beyond the one q1.r1 already took up.

## For the closed merge job (closed/INDEX.md, line P5)
- State and revive rule unchanged. Optional addition to "how it ended": "c stays unsolved with the whole known null set removed (DF92, 1 seed); carried by q1.r1.u2.u2".
- If q1.r1.u2.u2 is dropped or held without an answer while q1.r1 still needs corner c, that is an unfollowed gap and this line is to be reviewed.
