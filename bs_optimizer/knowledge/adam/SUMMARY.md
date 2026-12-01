# Adam: summary (regenerated from `FACTS.md` by the knowledge admin, 2026-11-30)

Use this page to find things; take every number from the fact it cites [AF1, AF2, AF3, AF4]. Every fact here is single-problem: one synthetic bench, CE and MSE as two losses on it; the flop convention is fact FL1 in `knowledge/soap/FACTS.md` [AF3, FL1].

## What it is and what it does on the bench

- `torch.optim.Adam`, published defaults; AF1 and AF2 were measured at one rate that was never tuned, one seed, one run per loss, so they are preliminary [AF1, AF2].
- Its step is built on its first moment, averaged with $1-\beta_1=0.1$ [AF2].
- Published Adam, tuned at 3 seeds at 600 steps: CE 0.02 (mean 1.3748); MSE 0.01 (mean 16.2942), preliminary [AF3].
- AF1 and AF2 are at the untuned rate 0.003, one seed; AF3 sweeps 0.003 among its rates [AF1, AF2, AF3].

## Strengths

- At equal training flops (828 Adam steps against SOAP's 600), CE: Adam 1.3225 and SOAP 1.3419, a difference of −0.0194 (se 0.0028) with all 3 seeds lower for Adam [AF4].

## Weaknesses

- At equal flops, MSE (preliminary): Adam 11.9150 and SOAP 10.8754, a difference of +1.0396 (se 0.4762), no seed lower for Adam [AF4].
- Per step (600 each), Adam's end loss is above SOAP's on both losses: CE 1.3748 against 1.3419, MSE 16.2942 against 10.8754 [AF3].
- MSE is not monotone in the rate above 0.01 at single seeds (seed 6: 53.0756 at 0.015, 14.1603 at 0.02) [AF3].

## Measurements (preliminary)

- CE: `edge_lin` (the linearised estimate of the edge of R, not R) is 0.33 at step 5, falling to 0.03 at step 505 [AF1].
- CE: the line optimum `s_line` (a stand-in, not the best step) is 0.75–8, with 8 the grid top at steps 25, 45, 565 and 585; `frac` is 0.17–1.00 [AF1].
- MSE: past the estimated edge early, `edge_lin` 1.88 at step 25 and 1.56 at step 65; 0.04 by step 505 [AF1].
- MSE: `s_line` is 0.22–5.9, below 1 at steps 25, 65, 145, 225, 285, 325, 345, 365, 385, 425 and 565; `frac` is −32.6 to 1.49, with one value nan; `frac` on both losses is a ratio of one-step decreases and a readout only under E12 [AF1].
- Measured gain (the pooled weight-basis estimator, a stand-in, not Theorem 12's $\chi_k$), from step 105, prior = Adam's first moment: CE 0.038–0.241, MSE 0.016–0.741, against Adam's fixed $1-\beta_1=0.1$ [AF2].

## Interpretations (open)

- *Interpretation:* on CE, Adam's step is often short of its line optimum at this rate; on MSE it is not consistently short [AF1].

## Unexplained, and the open task that covers it

- Why Adam's step is often short of its line optimum on CE but not consistently on MSE: A3 stage 2a, at the tuned rates, not yet run (A3's file says so; STATUS.json marks A3 done) [AF1, AF3].
- Why Adam's early MSE steps go past the estimated edge (`edge_lin` 1.88 at step 25): no task (A2, which covered SOAP only, is done) [AF1].
- Why the measured gain differs from the fixed $1-\beta_1$ for Adam: no task yet (OH5 concerns SOAP) [AF2, OH5].
- Why Adam's end loss at equal flops is below SOAP's on CE and above it on MSE: no task explains it; A3 stage 2a (line optima at the tuned rates) covers one part [AF4].
- Whether Adam's non-monotone MSE rates have the cause of SOAP's: no task (A2, which covered SOAP only, is done) [AF3, F14].
