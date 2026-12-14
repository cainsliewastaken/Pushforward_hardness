# Closed review: result q1r1_s7_gpu against A2:q1 (closed role, job 20261214-112359_NONE_closed_review_37ef, HEAD 0f59e99f)

A2:q1: why published SOAP's MSE failures above rate 0.02 are abrupt and seed-dependent (knowledge R1).

**Decision: keep_closed, meaning no second reopening.** This is not a research closure: the question stays open and task q1.r1 carries it.

## What the result is
- q1r1_s7_gpu is the second seed of q1.r1, the task opened by the last reopening of A2:q1. SRC: records/closed/A2-q1.json ("opened": "q1.r1")
- DF99: 1 seed (7), rates 0.02 (fine) and 0.025 (failing), 10 of 10 states, preliminary, status open. SRC: knowledge/facts/DF99.md
- The failing run's a1 is below the fine run's beyond 2 SE at calls 37, 52, 77, 97; at call 22 the sign is opposite, within 2 SE (+0.01883, SE 0.012). SRC: $SCRATCH/hn_logs/node/q1r1_s7_gpu.log, the five "PAIR 0.02/0.025" lines
- No part passes the reading rule: information, operator, scale and v handling are all indeterminate. SRC: same log, "VERDICT seed 7" line
- Corner c is not a G+ solve at 10 of 10 states, so information and operator are not split. SRC: knowledge/facts/DF99.md
- Against seed 6 (DF68), the failing-against-fine order of c's residual does not recur, and m's share outside range(G_D) has no consistent order. SRC: knowledge/facts/DF99.md

The result repeats the smaller per-step decrease of the failing run on a second seed and does not say which part of the step carries it or why it depends on the seed. It does not answer A2:q1 and does not contradict the premise of the reopening. Seed and rate pair differ together between the two runs (seed 6: 0.025/0.03; seed 7: 0.02/0.025), so their differences cannot be assigned to the seed.

## Why no new task
| open part | carried by (state at this review, $SCRATCH/hn_logs/swarm/tasks/) |
|---|---|
| per-step part of the gap; seed 5 (run q1r1_s5_gpu, not yet run) | q1.r1 (RUNNING) |
| information/operator split | q1.r1.u1 (RUNNING), q1.r1.u2.u2 (SIGNED) |
| cause of the difference from seed 6 (seed or rate pair), SEs on the parts, operator part | q1.r1.u1.u1.u1 (PROPOSED, opened from this result) |
| why the residual and null-share order changes at seed 7 | q1.r1.u2.u2.u1 (PROPOSED, opened from this result) |

A reopening would open a second task with the question q1.r1 already holds (R-H5, duplicate). Both uncovered differences of the fact record have an opened task, so neither is a gap without follow-up.

## For the admins (not part of the decision)
- closed: the A2:q1 row of closed/INDEX.md and the A2:q1 line of closed/SUMMARY.md describe q1.r1 by its stopped seed-6 run [DF68]; they do not mention DF99.
- knowledge: DF99's COVER-CHECKED line names `active/inbox/2026-11-30_1303_knowledge-admin-km_R-S2-requests.md` as the REQUESTED file for the cause of the difference from seed 6, and that file does not mention q1.r1 or DF99. The follow-up exists as q1.r1.u1.u1.u1, so the pointer is what needs correcting.
- u1.u1.u1 and u2.u2.u1 are only PROPOSED. If q1.r1 and its follow-ups end without moving them, A2:q1 has to be checked again.
- The record also lists P5 under bears_on_closed; this note does not decide it.
