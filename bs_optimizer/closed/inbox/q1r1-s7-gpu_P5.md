# Closed review of q1r1_s7_gpu:P5 (job 20261214-112359_NONE_closed_review_9e7f, closed role, HEAD 0f59e99f)

**Decision: keep_closed** (no new task from P5). P5 was an owner hold, not a research closure; q1.r1 carries it. This decision only says that no second task is opened under P5.

## What P5 holds
- P2's information/operator split of SOAP's one-step decrease, re-measured on MSE. Nothing ran under P5; q1.r1 took the split up with its why question. SRC: closed/INDEX.md:26
- Revive condition: a why question tied to a named design decision, met by q1.r1 (closed/inbox/q1r1-s6-gpu_P5.md).

## What this result adds
- DF99 (1 seed, seed 7, MSE, 10 of 10 states, preliminary): the failing run's own step lowers the fixed set less than the fine run's at 4 of 5 matched calls. SRC: knowledge/facts/DF99.md
- Corner c (-G_D^+ on SOAP's m) is not a G+ solve at 10 of 10 states (true residual 3.88 to 14.8 against 0.2), so information and operator are not split at any call. It gives no value of P5's split. SRC: knowledge/facts/DF99.md
- The seed 6 pattern of c's residual and m's share outside range(G_D) does not recur at seed 7. SRC: knowledge/facts/DF99.md

## Is each open part carried? (task states read 2026-12-14)
- The split itself: q1.r1 (RUNNING).
- Cause of the seed 6 / seed 7 difference, SEs on the parts, the operator part: q1.r1.u1.u1.u1 (PROPOSED).
- Why c stays unsolved: q1.r1.u2.u2 (SIGNED; asked on seed 6 states).
- Why the failing-against-fine order of the residual and null share changes at seed 7: q1.r1.u2.u2.u1 (PROPOSED).
- Small-eigenvalue weight of m and g_D: q1.r1.u2.u3 (AUDITED).

## Why not reopen
- A task opened from P5 would ask what q1.r1 and its follow-ups already ask, on the same states: a duplicate (R-H5).
- The result meets no further condition of the hold beyond the one q1.r1 took up.

## For the closed merge job (closed/INDEX.md, line P5)
- State and revive rule unchanged. "How it ended" can read: "its seed 6 and seed 7 runs did not establish information against operator (corner c unsolved; DF68, DF99; 1 seed each)".
- Review this line again if q1.r1.u1.u1.u1 or q1.r1.u2.u2 is dropped or held without an answer while q1.r1 still needs corner c.
- q1.r1's pending seed 5 run uses the same CG setting if unchanged, so it may leave c unsolved again; that is for q1.r1 and q1.r1.u2.u2, not a reason to open a P5 task.
