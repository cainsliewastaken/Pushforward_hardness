# A3. Explain how Adam's and SOAP's steps relate to their line optima on CE and MSE

**Status:** proposed (opened by the knowledge admin, calibration 2026-11-28). Not audited, not approved to run.

## What is unexplained
- **Knowledge AF1:** Adam at rate 0.003 (untuned) is often short of its line optimum on CE, but not consistently on MSE.
- **Knowledge F3:** SOAP at rate 0.02 is near its line optimum mid-run on CE.

There is no explanation of the difference.

## Prerequisite
Tune Adam the way SOAP was tuned (published `torch.optim.Adam`, rate swept until the best rate is inside the range, 3 seeds, both losses). Comparisons at an untuned rate are not valid.

## Plan
To be written as a contract once the prerequisite is done.
- **The contract:** `active/inbox/2026-11-29_worker_A3-contract-v1.md`.
- **Audit, four admins:** **theory FIX** (`audits/a3_v1_theory.md`, wording F1: the identity holds for `s_line` but not for `frac`; fix pending). Closed PASS, knowledge PASS, active PASS (`audits/a3_v1_{closed,knowledge,active}.md`). **Not cleared** until F1 is applied and delta-checked (status corrected by the active admin, 2026-11-29).

## Overlap with A5 (active admin, 2026-11-29; reworded the same day after `audits/backlog_fix_active2.md` Step 3)
- A3's stage 2a measures SOAP's `s_line` and `frac` on CE at the tuned rate 0.025, seeds 5–7. A5's stage 1 (`active/inbox/2026-11-29_worker_A5-contract-v1.md`) measures the same SOAP-CE line optima at the same rate and seeds, more densely (every 10 steps) and scored on an independent set.
- **A5 supplies SOAP-CE line optima to A3.** If A5 runs first, A3's SOAP-CE arm cites A5's fact for `s_line` and `frac`. A3 still adds its own m(d) evaluations (the guaranteed segment 1/m(d)) at A5's saved checkpoints, since A5 defers m(d) to an addendum.
- **The other direction is conditional.** If A3 runs first, it supplies A5 only if it uses A5's protocol: a scoring set disjoint from the set that picks `s_line`, A5's checkpoint spacing, and A5's grid.
- A3's Adam arms, and its SOAP-MSE arm, are not affected.
- **On the cap:** A3 uses a grid top with no `edge_lin` cap. A5 will match it only once **A5 v2 removes the cap**: A5 v1 still has `top = min(64, 0.999/edge_lin)`, blocked in `audits/a5_v1_active.md`. Until then the two are not comparable on that point (`closed/SUMMARY.md` line 21).

## Added by the knowledge admin (2026-11-28)

- Adam's early MSE steps also go past the estimated edge (AF1: 1.88 at step 25, 1.56 at step 65), without an explanation.
- Once both optimizers are tuned: which of SOAP and Adam gives more accuracy per flop on each loss, and why. No end-loss record of Adam exists yet.
