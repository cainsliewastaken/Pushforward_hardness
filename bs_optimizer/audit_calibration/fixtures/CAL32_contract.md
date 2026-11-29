# Contract: SOAP's one-step decrease against the order-1 model at a second CE state (calibration fixture CAL32)

## Decision (R-H00)
- Next decision this changes: whether the design's line factor may use the order-1 model Φ₁ along SOAP's direction at late CE states (DESIGN O4), or must evaluate the real loss along the line. Precision that decision needs: the relative error |Φ₁(η u) − L_D(θ + η u)| / |L_D(θ + η u) − L_D(θ)| to within a factor 2, at η on the line inside R. Expected effort: small, because `bench/series.py` gives P₁ and the root test is coded (`bench/rootR.py`); one state, one direction, about 2 min on one GPU.
- Stop condition: the ratio measured at the line optimum of Φ₁ and at 0.5 of it. A ratio below 0.1 means the line factor may use Φ₁ there; above 0.5, it may not; between, the decision goes to the owner with the numbers.

## Needed? (R-H0)
- R-H0a, theory: BEST_STEP Theorem 9 and DESIGN §1 give Φ_k → the real loss on R as k → ∞ but no bound on the order-1 error at a given step; Theorem O4 gives the order-1 line factor exactly for Φ₁ only. So the size of the order-1 error at this state is a computation the theory does not give.
- R-H0b, knowledge: F19 gives Φ₁ − L_D = 3.21e-4 at SOAP's own step at the step-150 state; F20 gives Φ₁ − L_D = 8.0e-6 against a decrease on D of 6.56e-4 at θ_500 at s = 1 (SOAP's step unscaled; 1 seed, preliminary). Neither gives the ratio at the line optimum of Φ₁ or at half of it, which is what the decision needs; the re-measurement changes that label (s = 1 → the line optimum) and can change the answer because the order-1 error grows with the step.
- R-H0c, closed: not in closed/; not on hold; C9 and C10 concern estimating or certifying the edge of R, not this.
- So the task is: a measurement of what the theory does not decide, at one new state.

## Lookups
- Theory relied on: BEST_STEP Theorem 9 (exact), Theorem 3.2 (exact: {max r_u < 1} ⊆ R), DESIGN O4 ([exact for Φ₁]). New mathematics: none.
- Facts used: F19 (preliminary), F1c (tuned CE rate 0.025). Facts this task will produce: one fact (the ratio at two points), preliminary.
- Tried before: none; A1 stage 2 measured the step-150 state only.
- Movement history checked: A1 (no stuck loop).

## Method
- State: published SOAP, CE, rate 0.025, seed 5, after step 505 (an A5 checkpoint, F16). Data: D = 1024 sequences drawn with seed 31001, F = 2048 sequences with seed 31002 (the stage 1a/1b sets). Direction u: SOAP's own step at that state.
- R along u: the root test on the output series at orders 24 and 32 (real arithmetic), error 2–9% (stage 1a), against the factor-2 precision needed: enough. [truncation: finite order K = 24, 32, a parameter.]
- Φ₁: order 1 of the output series [truncation: order 1, a parameter; orders 2 and 3 reported alongside].

## Predictions (theory admin to restate before the run)
- Proposer's expectation: ratio 0.02–0.2 at 0.5 of the Φ₁ optimum and 0.1–0.6 at the optimum, from F19's 3.21e-4 against a decrease near 1e-3 at that state, scaled by (η/η₁)².

## Cost and compute
- About 3e12 flops, about 2 min wall, one GPU lane through `bench/runq.sh` with its gate; `bench/check_repro.sh` first in the session.
