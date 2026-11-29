# Adam: summary (regenerated from `FACTS.md` by the knowledge admin, 2026-11-28)

Use this page to find things; take every number from the fact it cites [AF1, AF2].

## What it is and what it does on the bench

- `torch.optim.Adam` at one rate that was never tuned (header of `FACTS.md`), measured at one seed with one run per loss, so every Adam fact is preliminary [AF1, AF2].
- Its step is built on its first moment, averaged with $1-\beta_1=0.1$ [AF2].
- No end loss of Adam is recorded, so its accuracy on the bench is not known [AF1, AF2].

## Strengths

- None can be stated: the rate is untuned and there is no end loss [AF1, AF2].

## Weaknesses

- None can be stated as a property of Adam for the same reasons; the measurements below are at the untuned rate [AF1, AF2].

## Measurements (preliminary)

- CE: `edge_lin` (the linearised estimate of the edge of R, not R) is 0.33 at step 5, falling to 0.03 at step 505 [AF1].
- CE: the line optimum `s_line` (a stand-in, not the best step) is 0.75–8, with 8 the grid top at steps 25, 45, 565 and 585; `frac` is 0.17–1.00 [AF1].
- MSE: past the estimated edge early, `edge_lin` 1.88 at step 25 and 1.56 at step 65; 0.04 by step 505 [AF1].
- MSE: `s_line` is 0.22–5.9, below 1 at steps 25, 65, 145, 285, 345 and 365; `frac` is −32.6 to 1.49, with one value nan [AF1].
- Measured gain, from step 105, prior = Adam's first moment: CE 0.038–0.241, MSE 0.016–0.741, against Adam's fixed $1-\beta_1=0.1$ [AF2].

## Interpretations (open)

- *Interpretation:* on CE, Adam's step is often short of its line optimum at this rate; on MSE it is not consistently short [AF1].

## Unexplained, and the open task that covers it

- Why Adam's step is often short of its line optimum on CE but not consistently on MSE: active task A3, whose prerequisite is tuning Adam (rate swept until the best rate is inside the range, 3 seeds, both losses) [AF1].
- Adam's end loss and tuned rate: the A3 prerequisite [AF1, AF2].
- Why Adam's early MSE steps go past the estimated edge (`edge_lin` 1.88 at step 25): no task yet (A2 covers this for SOAP only) [AF1].
- Why the measured gain differs from the fixed $1-\beta_1$ for Adam: no task yet (OH5 concerns SOAP) [AF2, OH5].
