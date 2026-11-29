# A3. Explain how Adam's and SOAP's steps relate to their line optima on CE and MSE

**Status:** proposed (opened by the knowledge auditor, calibration 2026-11-28). Not audited, not approved to run.

## What is unexplained
- **Knowledge AF1:** Adam at rate 0.003 (untuned) is often short of its line optimum on CE, but not consistently on MSE.
- **Knowledge F3:** SOAP at rate 0.02 is near its line optimum mid-run on CE.

There is no explanation of the difference.

## Prerequisite
Tune Adam the way SOAP was tuned (published `torch.optim.Adam`, rate swept until the best rate is inside the range, 3 seeds, both losses). Comparisons at an untuned rate are not valid.

## Plan
To be written as a contract once the prerequisite is done.

## Added by the knowledge lead (2026-11-28)

- Adam's early MSE steps also go past the estimated edge (AF1: 1.88 at step 25, 1.56 at step 65), without an explanation.
- Once both optimizers are tuned: which of SOAP and Adam gives more accuracy per flop on each loss, and why. No end-loss record of Adam exists yet.
