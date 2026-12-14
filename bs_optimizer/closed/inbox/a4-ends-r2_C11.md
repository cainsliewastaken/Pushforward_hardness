# Closed review: result a4_ends_r2 against C11 (closed role, job 20261214-121749_NONE_closed_review_bcc4, HEAD f660c081)

C11: task A4, why the `bso.py` SOAP re-implementation differs from published SOAP.

**Decision: keep_closed, meaning no second reopening.** This is not a research closure. C11 was reopened on 2026-12-01, the owner opened task A4 on 2026-12-13, and A4 carries the question.

## What the result is (DF107; MSE preliminary, single problem)
- With all switches off, the harness reproduces published SOAP: max relative held-out difference 0 (log L104).
- CE rate 0.04: the variant ends below published SOAP at seeds 5, 6, 7 (G = -0.1197, -0.1178, -0.1225), and all switches on matches the variant (max |on - var|/|G| 0.035918, log L105).
- MSE 0.02 and 0.025: G is negative at seeds 5 and 7 and positive at seed 6. All switches on fails the contract's residual check at three of six cell-seeds.
- No switch share is measured, and no cause is read.

The result does not contradict the premise of the reopening. The difference is there at 3 seeds on CE, and on MSE its sign depends on the seed. It does not answer C11. Both predictions, P1 and P2, held (records/scores/a4_ends_r2.json).

## Why no new task
| open part | carried by |
|---|---|
| which switch accounts for the CE gap | A4 (`a4_switch`) |
| per-step effect of each handling choice, incl. lead D1 | A4 (`a4_step_r2`) |
| MSE end-loss sign differing by seed | A4.u1 (PROPOSED) |
| what carries the MSE residual |all-on - variant| | A4.u2 (PROPOSED) |
| why the three stalling runs differ | A4.u3 (PROPOSED), with A4's stall runs |

`a4_step_r2` and `a4_switch` have no node log at this review. Task states were read from `$SCRATCH/hn_logs/swarm/tasks/A4*.json`. A new task would duplicate work already held (R-H5).

Check C11 again if A4 ends without running `a4_step_r2` and `a4_switch`, or if A4.u1, u2 or u3 is dropped without an answer.

## For the closed admin (not part of the decision)
Three texts still say nothing has been run or measured and are stale after DF107:
- `closed/INDEX.md`, row C11 ("reopened; owner question pending ... Never run, no fact");
- `closed/README.md#c11` ("SIGNED, not yet run; ... no fact");
- `closed/SUMMARY.md`, the C11 and C6 bullets ("Nothing has been measured").

The record also lists C6 under bears_on_closed. This note does not decide it. DF107 does not use the variant as a baseline, so C6's scope is as it was.
