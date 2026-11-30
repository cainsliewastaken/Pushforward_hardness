# Knowledge: comparison of the optimizers (regenerated from the facts by the knowledge admin, 2026-11-29)

Per-optimizer pages: `soap/SUMMARY.md` and `adam/SUMMARY.md`. Take every number from the fact it cites [F1c, AF1].

## Which optimizers have facts

- Published SOAP, the baseline, tuned at 3 seeds: CE rate 0.025, MSE rate 0.015 (MSE preliminary) [F1c].
- Published Adam, tuned at 3 seeds: CE 0.02, MSE 0.01 (MSE preliminary) [AF3].
- Adam's diagnostics AF1 and AF2 are at one untuned rate, one seed [AF1, AF2].
- The SOAP re-implementation in `bench/bso.py` is not SOAP and not a baseline; it is recorded in `closed/` as a consequence of the charter, not as a research closure [C6].

## Which is better

- At equal training flops, 3 seeds, both tuned (MSE preliminary): see the section below [AF4].
- SOAP's diagnostics (F2–F9) were measured at CE rate 0.02 and MSE rate 0.01, not at the tuned rates; Adam's at its untuned rate; so the comparisons below are between untuned runs at one seed and are preliminary [F2, F1c, AF1].
- SOAP alone has root-test facts, at its tuned CE rate 0.025 and one state: its step is inside the root-test estimate of R ($1/\hat\rho$ 0.3906 on D at order 24), and its one-step decrease there is 3.616e-4 nats on F on one set draw and 3.2356e-4 on the other (the two code paths draw different sets, KG2). Adam has no root-test fact, so nothing compares the two against R [F10, F13, F18, KG2, AF1].

## Side by side (preliminary; one seed, different rates)

- Estimated edge of R early (`edge_lin`, an estimate, not R): CE, SOAP 1.41 and Adam 0.33 at step 5; MSE, SOAP 59.6 and Adam 1.88 at step 25 [F2, AF1].
- Estimated edge late: CE, SOAP 0.05 and Adam 0.03 at step 505; MSE, SOAP 0.04 and Adam 0.04 at step 505 [F2, AF1].
- CE line optimum (`s_line`, a stand-in, not the best step): SOAP 0.59–1.33 at steps 105–405 and 1.9 up to 8 from step 505; Adam 0.75–8 over the run [F3, AF1].
- CE fraction of the line optimum's decrease: SOAP 0.50–1.00 at steps 105–405; Adam 0.17–1.00 [F3, AF1].
- MSE line optimum early: SOAP 0.017–0.47 at steps 25–105; Adam 0.22–5.9 over the run [F3, AF1].
- Measured gain (the pooled weight-basis estimator, a stand-in, not Theorem 12's $\chi_k$) against the fixed $1-\beta_1=0.1$ of both: CE, SOAP 0.046–0.224 and Adam 0.038–0.241; MSE, SOAP 0.077–0.681 and Adam 0.016–0.741 [F5, AF2].
- *Reading (interpretation):* all four pooled stand-in gain ranges (E4) contain the fixed value 0.1, and the ranges of the two optimizers overlap on each loss; the facts do not say whether the difference from the fixed value matters (on hold as OH5, for SOAP only) [F5, AF2, OH5].

## Side by side at equal training flops (3 seeds; one bench, one size)

- CE: Adam 1.3225 (828 steps, rate 0.02), SOAP 1.3419 (600 steps, rate 0.025); Adam minus SOAP −0.0194, se 0.0028, 3/3 seeds [AF4, F1c].
- MSE (preliminary): Adam 11.9150 (rate 0.01), SOAP 10.8754 (rate 0.015); Adam minus SOAP +1.0396, se 0.4762, 0/3 seeds [AF4, F1c].
- Training flops: Adam 3.714e11, SOAP 3.753e11, ratio 0.9897; matrix products only [AF4].

## Published SOAP against the re-implementation (seed 5 only, preliminary)

- They match at CE rate 0.02 (1.3652 against 1.3642) and differ elsewhere, for example CE 0.06 (1.4807 against 1.8007), MSE 0.02 (10.60 against 14.53) and MSE 0.03 (16.92 against 10.95) [C6].
- Their flop counts for 600 steps differ: 4.78e11 against 3.75e11 [C6].
- Published SOAP's own spread across seeds on MSE is large: at rate 0.02 the seeds give 14.53, 8.98 and 12.00 [F1c].
- The on-hold directions were measured on the re-implementation, so their results are not comparisons with published SOAP [OH1, OH2, OH5].

## Unexplained differences, and the open task that covers each

- Why Adam is often short of its line optimum on CE but not consistently on MSE, while SOAP at rate 0.02 is near its line optimum mid-run on CE: active task A3 stage 2a (Adam is now tuned, AF3) [AF1, F3, AF3].
- Why published SOAP fails abruptly and seed-dependently on MSE above about 0.02, while on CE its best rate is well located: active task A2 [F1c].
- Why the re-implementation differs from published SOAP: active task A4 [C6].
- Why SOAP's early MSE steps go far further past the estimated edge than Adam's (at different rates): no task yet; A2 covers SOAP alone [F2, AF1].
- Whether the linearised estimate of R is reliable enough to compare optimizers by: at one SOAP state it lies beyond the root-test estimate along pcg2 (ratio 1.19), and Adam's `edge_lin` values are linearised only. Task A1-T-rootlin covers SOAP; no task covers Adam [F12, AF1].
- Why the equal-flop difference has opposite signs on CE and MSE: no task yet; A3 stage 2a measures line optima at the tuned rates, one part of it [AF4].
- Why both optimizers' MSE end losses are non-monotone in the rate at single seeds (SOAP seed 5, Adam seed 6): A2 covers SOAP only [F14, AF3].
