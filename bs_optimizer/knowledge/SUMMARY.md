# Knowledge: comparison of the optimizers (regenerated from the facts by the knowledge admin, 2026-11-30)

Per-optimizer pages: `soap/SUMMARY.md`, `adam/SUMMARY.md` and `muon/SUMMARY.md`. Take every number from the fact it cites [F1c, AF3, MF3].

Every fact summarised here is single-problem: one synthetic teacher-sequence bench, with CE and MSE as two losses on it; the other problems in the training data are not measured yet. Costs are in one convention, matrix products only, in units of F, one forward pass on the batch; published per-step costs SOAP 4.14 F, Adam 3 F, Muon 3.44 F; series_flops converts to flops in the same unit [FL1].

## Which optimizers have facts

- Published SOAP, the baseline, tuned at 3 seeds: CE rate 0.025, MSE rate 0.015 (MSE preliminary) [F1c].
- Published Adam, tuned at 3 seeds: CE 0.02, MSE 0.01 (MSE preliminary) [AF3].
- Adam's diagnostics AF1 and AF2 are at one untuned rate, one seed [AF1, AF2].
- Published Muon, lr_M and its auxiliary Adam rate tuned jointly at 3 seeds, pairs settled: CE lr_M 0.04, aux 0.16 (mean 1.1957); MSE lr_M 0.04, aux 0.08 (mean 2.5458); the lr_M margin over 0.02 is narrow on both losses (+0.0029, se 0.0024; +0.1182, se 0.0992). MF3 supersedes MF1 as the tuned record [MF3, MF1].
- The SOAP re-implementation in `bench/bso.py` is not SOAP and not a baseline; it is recorded in `closed/` as a consequence of the charter, not as a research closure [C6].

## What the facts say about the step (findings, not rankings)

- Where SOAP's one-step shortfall comes from (CE, 1 seed, θ_150 and θ_500, preliminary): replacing its first moment by the full-data gradient gives the information part 0.06358 and 0.01931 nats; the operator part is 0.001126 (undetermined in sign; corner c is a stand-in) and 0.002847; the memory share is 0.954 in nats; with no SE over F, this comparison is not decided under E12 (theory/ESTIMATORS.md), and the share is a readout only [F20].
- How R constrains SOAP's own step (CE θ_150, tuned rate, preliminary): it sits inside the root-test estimate of R (an estimate, not R) at $1/\hat\rho$ 0.3906 / 0.4087 on D at orders 24 / 32 [F10].
- The full-data corners of that split reach the edge of the region estimate or stay near it, so at θ_150 the operator comparison is edge-bound [F20].
- At SOAP's own step the order-1 series misses the real loss by 3.21e-4 nats and order 2 by 3.20e-6 [F19].
- One-step gains do not predict end-loss effects: the summed one-step tail estimate is 0.0342 / 0.0336 / 0.0382 ÷ floor, while taking each tail step at its line optimum raised the end loss (1.3650 against 1.3604 at seed 5, 1.3543 against 1.3486 at seed 7) [F16, F17].
- What a cheap edge estimate recovers (estimate-relative, 1 seed): on CE, k32 on the batch stays within [1/2, 2] of the order-32 pool-and-batch reference at all 40 points; on MSE along the Gauss–Newton direction it overstates by up to 75.84 at early states [F21].
- Measured gain (the pooled weight-basis estimator, a stand-in, not Theorem 12's $\chi_k$) against the fixed $1-\beta_1=0.1$: CE, SOAP 0.046–0.224 and Adam 0.038–0.241; MSE, SOAP 0.077–0.681 and Adam 0.016–0.741 [F5, AF2].
- *Reading (interpretation):* all four pooled stand-in gain ranges contain the fixed value 0.1, and the ranges of the two optimizers overlap on each loss; the facts do not say whether the difference from the fixed value matters [F5, AF2, OH5].
- MSE end loss is not monotone in the rate above the tuned rate for both SOAP (seed 5: 14.5319 at 0.02, 10.9529 at 0.03) and Adam (seed 6: 53.0756 at 0.015, 14.1603 at 0.02), at single seeds [F14, AF3].

## Side by side (preliminary; one seed, different rates)

- Estimated edge of R early (`edge_lin`, an estimate, not R): CE, SOAP 1.41 and Adam 0.33 at step 5; MSE, SOAP 59.6 and Adam 1.88 at step 25 [F2, AF1].
- Estimated edge late: CE, SOAP 0.05 and Adam 0.03 at step 505; MSE, SOAP 0.04 and Adam 0.04 at step 505 [F2, AF1].
- CE line optimum (`s_line`, a stand-in, not the best step): SOAP 0.59–1.33 at steps 105–405 and 1.9 up to 8 from step 505; Adam 0.75–8 over the run [F3, AF1].
- MSE line optimum early: SOAP 0.017–0.47 at steps 25–105; Adam 0.22–5.9 over the run [F3, AF1].

## Side by side at equal training flops (3 seeds; one bench, one size; numbers per flop, not a ranking)

- CE: Adam 1.3225 (828 steps, rate 0.02), SOAP 1.3419 (600 steps, rate 0.025); Adam minus SOAP −0.0194, se 0.0028, 3/3 seeds [AF4, F1c].
- MSE (preliminary): Adam 11.9150 (rate 0.01), SOAP 10.8754 (rate 0.015); Adam minus SOAP +1.0396, se 0.4762, 0/3 seeds [AF4, F1c].
- Training flops: Adam 3.714e11, SOAP 3.753e11, ratio 0.9897; matrix products only [AF4].
- Muon at equal training flops (MF3 pairs, 723 steps, 3.739e11 flops; preliminary; single-problem): CE 1.1706, MSE 2.1933; Muon minus SOAP CE −0.1713 (se 0.0121), MSE −8.6821 (se 0.8421); minus Adam CE −0.1519 (se 0.0095), MSE −9.7217 (se 0.6736); 3/3 seeds [MF2].
- Muon per step, not equal-flop: CE 1.1957 and MSE 2.5458 at 3.116e11 flops per 600-step run; Muon minus SOAP CE −0.1462 (se 0.0097), MSE −8.3296 (se 0.8448), 3/3 seeds [MF3].

## Published SOAP against the re-implementation (seed 5 only, preliminary)

- They match at CE rate 0.02 (1.3652 against 1.3642) and differ elsewhere, for example CE 0.06 (1.4807 against 1.8007), MSE 0.02 (10.60 against 14.53) and MSE 0.03 (16.92 against 10.95) [C6].
- Published SOAP's own spread across seeds on MSE is large: at rate 0.02 the seeds give 14.53, 8.98 and 12.00 [F1c].
- The on-hold directions were measured on the re-implementation, so their results are not comparisons with published SOAP [OH1, OH2, OH5].

## Unexplained differences, and whether an open task covers each (R-S2)

- Why SOAP fails abruptly and seed-dependently on MSE above about 0.02: A2 is done (branch C, mixed, preliminary) without explaining it, and its follow-ups have no task; no open task [F1c, F14, F15]. REQUESTED: active/inbox/2026-11-30_1303_knowledge-admin-km_R-S2-requests.md (R1)
- Why SOAP's early MSE steps go far further past the estimated edge than Adam's (at different rates): no task [F2, AF1]. REQUESTED: active/inbox/2026-11-30_1303_knowledge-admin-km_R-S2-requests.md (R2)
- Why Adam is often short of its line optimum on CE but not consistently on MSE: A3 stage 2a, not yet run (A3's file says so; STATUS.json marks A3 done) [AF1, F3, AF3]. COVERED: A3
- Why the equal-flop difference has opposite signs on CE and MSE: no task; A3 stage 2a measures one part of it [AF4]. REQUESTED: active/inbox/2026-11-30_1303_knowledge-admin-km_R-S2-requests.md (R3)
- Why both optimizers' MSE end losses are non-monotone in the rate at single seeds: no task (A2, which covered SOAP only, is done) [F14, AF3]. REQUESTED: active/inbox/2026-11-30_1303_knowledge-admin-km_R-S2-requests.md (R4)
- Why the measured gain differs from the fixed $1-\beta_1$: on hold as OH5 for SOAP; no task for Adam [F5, AF2, OH5]. REQUESTED: active/inbox/2026-11-30_1303_knowledge-admin-km_R-S2-requests.md (R5)
- Why the re-implementation differs from published SOAP: A4 was not created; the owner's confirmation is pending [C6, C11]. REQUESTED: active/inbox/2026-11-30_1303_knowledge-admin-km_R-S2-requests.md (R6)
- Whether the linearised estimate of R is reliable enough to compare optimizers by: A1-T-rootlin (proposed) covers SOAP; Adam's `edge_lin` values are linearised only and no task covers them [F12, AF1]. REQUESTED: active/inbox/2026-11-30_1303_knowledge-admin-km_R-S2-requests.md (R7)
- Why Muon's end loss depends far more on its auxiliary Adam rate than on lr_M: no task explains it; P6 only measured it [MF3]. REQUESTED: active/inbox/2026-11-30_1303_knowledge-admin-km_R-S2-requests.md (R8)
- Why Muon's end loss is below SOAP's and Adam's at the tuned pairs (per step, Muon minus SOAP CE −0.1462, se 0.0097; MSE −8.3296, se 0.8448; at equal flops CE −0.1713, se 0.0121; MSE −8.6821, se 0.8421; 3/3 seeds): P6 measured it; no task asks why [MF3, MF2]. REQUESTED: active/inbox/2026-11-30_1445_knowledge-admin-km2_R-S2-request-R9.md (R9)
- Why Muon's MSE end loss depends on the interaction of lr_M and the aux rate (aux 0.16: 8.4938 at lr_M 0.04, 2.9650 at lr_M 0.02): no task asks why [MF3]. REQUESTED: active/inbox/2026-11-30_1609_knowledge-admin-km2_R-S2-requests-R10-R11.md (R11)
