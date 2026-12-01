# Knowledge: comparison of the optimizers (regenerated from the facts by the knowledge admin, 2026-12-01)

Per-optimizer pages: `soap/SUMMARY.md`, `adam/SUMMARY.md` and `muon/SUMMARY.md`; our own designs' recorded outcomes: `designs/SUMMARY.md`. Take every number from the fact it cites [F1c, AF3, MF3, DF1].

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

## Published SOAP against the re-implementation (seed 5 only, preliminary)

- They match at CE rate 0.02 (1.3652 against 1.3642) and differ elsewhere, for example CE 0.06 (1.4807 against 1.8007), MSE 0.02 (10.60 against 14.53) and MSE 0.03 (16.92 against 10.95) [C6].
- Published SOAP's own spread across seeds on MSE is large: at rate 0.02 the seeds give 14.53, 8.98 and 12.00 [F1c].
- The on-hold directions were measured on the re-implementation, so their results are not comparisons with published SOAP [OH1, OH2, OH5].

## Our designs: recorded outcomes (owner, 2026-12-01: knowledge records every result; single-problem, preliminary)

- BESTGAIN rev 1.5 at shared OH1 v4 states (seed 5, 8 batches per state): the derived gain ĝ lowers the one-step loss more than g = 0.1 at every state, CE −0.00792 (SE 0.00076), −0.00304 (SE 0.00066), −0.000132 (SE 2.6e-5) and MSE −0.6583 (SE 0.0648), −0.01712 (SE 0.00201); the per-step best g is censored at 1 on CE and about 0.5–0.6 on MSE; both grids scored missed [DF1, DF2].
- At CE the fixed-gain step's expected change of the F loss is near zero and its sign is a readout (SE not saved); the carried prior's direction points uphill on fresh data, resolved at k = 60 and k = 100 only [DF1].
- The replays behind those grids reproduced OH1 v4's logs exactly (worst relative difference 0) [DF3, DF4].
- O4's scale with a self-memory numerator overshoots to the cap: D3's η*_B raw 3.676 against a cap of 1.942 at θ_150, and its step raises the F loss at every state; D6's arms are cap-set and raise it, while with the independent numerator η_D none is capped and every arm lowers it [DF10, DF9, DF6].
- P7i2 at θ_500: the lag error ê grows with the lag (0.1254536329230441 / 0.5552342023428534 / 0.9302367013592233 at L = 5 / 10 / 30, τ = 1e-6), but the side-of-0.2 decision was not delivered [DF5].
- The T6BIAS checks: on CE the comparator difference d is +0.03056 (SE 0.00664), resolved one-sided; on MSE the k ≤ 100 test is not resolved (mean −0.03019, SE 0.01308, 1 dof) [DF15, DF13].
- State replays on published SOAP's CE trajectory (D3, D6, S5COMMON) matched F20's states at max rel 0.00e+00 [DF7, DF8, DF11, DF12].

## Unexplained differences, and whether an open task covers each (R-S2)

- Why SOAP fails abruptly and seed-dependently on MSE above about 0.02: A2 is done (branch C, mixed, preliminary) without explaining it, and its follow-ups have no task; no open task [F1c, F14, F15]. REQUESTED: active/inbox/2026-11-30_1303_knowledge-admin-km_R-S2-requests.md (R1)
- Why SOAP's early MSE steps go far further past the estimated edge than Adam's (at different rates): no task [F2, AF1]. REQUESTED: active/inbox/2026-11-30_1303_knowledge-admin-km_R-S2-requests.md (R2)
- Why Adam is often short of its line optimum on CE but not consistently on MSE: A3 is on hold and its stage 2a was answered not needed now without a why question, so no task covers it [AF1, F3, AF3]. REQUESTED: active/inbox/2026-12-01_1250_knowledge-admin-km3_R-S2-requests-R14-R16.md (R16)
- Why both optimizers' MSE end losses are non-monotone in the rate at single seeds: no task (A2, which covered SOAP only, is done) [F14, AF3]. REQUESTED: active/inbox/2026-11-30_1303_knowledge-admin-km_R-S2-requests.md (R4)
- Why the measured gain differs from the fixed $1-\beta_1$: on hold as OH5 for SOAP; no task for Adam [F5, AF2, OH5]. REQUESTED: active/inbox/2026-11-30_1303_knowledge-admin-km_R-S2-requests.md (R5)
- Why the re-implementation differs from published SOAP: A4 was not created; the owner's confirmation is pending [C6, C11]. REQUESTED: active/inbox/2026-11-30_1303_knowledge-admin-km_R-S2-requests.md (R6)
- Whether the linearised estimate of R is reliable enough to compare optimizers by: A1-T-rootlin (proposed) covers SOAP; Adam's `edge_lin` values are linearised only and no task covers them [F12, AF1]. REQUESTED: active/inbox/2026-11-30_1303_knowledge-admin-km_R-S2-requests.md (R7)
- Why Muon's end loss depends far more on its auxiliary Adam rate than on lr_M: no task explains it; P6 only measured it [MF3]. REQUESTED: active/inbox/2026-11-30_1303_knowledge-admin-km_R-S2-requests.md (R8)
- Why Muon's MSE end loss depends on the interaction of lr_M and the aux rate (aux 0.16: 8.4938 at lr_M 0.04, 2.9650 at lr_M 0.02): no task asks why [MF3]. REQUESTED: active/inbox/2026-11-30_1609_knowledge-admin-km2_R-S2-requests-R10-R11.md (R11)


### Unexplained differences in our own design's facts and in one-step against end-loss readings (R-S2, CHARTER L428; added by knowledge_admin:km3, 2026-12-01)

- Why the derived gain (ppool) lowers the one-step loss more than the fixed gain at every shared state of OH1 v4 (BESTGAIN grids: one seed, eight batches per state, preliminary; knowledge/RUNS.md L516–L519 and the read block L521, BESTGAIN_theory.md L387–L388 and L404–L422), while on the arms' own runs the fixed gain ends lower on MSE (two seeds, RUNS.md L387–L390), is better in one-step readings where each gain carries its own memory (MSEgap B, RUNS.md L468) and leads early on CE (three seeds, RUNS.md L464); a design fact (OH1's merged design facts sit in the checker's OH2 section), not a published-optimizer difference, and no explanation is established; theory's prior-why request covers the one-step part only [OH1, OH2, DF1, DF2]. REQUESTED: active/inbox/2026-12-01_1250_knowledge-admin-km3_R-S2-requests-R14-R16.md (R14)
- Why taking SOAP's tail steps at their one-step line optimum raised the end loss (1.3650 against 1.3604 at seed 5, 1.3543 against 1.3486 at seed 7) while the summed one-step estimate is 0.0342 / 0.0336 / 0.0382 ÷ floor: A5 is done and no task asks why [F16, F17]. REQUESTED: active/inbox/2026-12-01_1250_knowledge-admin-km3_R-S2-requests-R14-R16.md (R15)
- Why the paired end-loss difference between OH1 v4's derived gain and the fixed gain on CE changes sign across seeds (RUNS.md L370–L379; paired mean within its SE at three seeds): requested earlier and answered not needed now, with a revive trigger, in active/inbox/2026-11-30_1612_active-admin-am2_R10-R11-answer.md [OH1, OH2]. REQUESTED: active/inbox/2026-11-30_1609_knowledge-admin-km2_R-S2-requests-R10-R11.md (R10)
- Why P7i2's side-of-0.2 decision at θ_500 was not delivered: the two-τ agreement rule plus W12 made the side undecidable; the rule fix and a second state are P7i2 rev 1.7 [DF5]. COVERED: P7i2
- Why the recomputed seed-6 bias_lw of OH1 v4's MSE gain readout (−0.0505) differs from the logged value (−0.0648), while seed 5 nearly reproduces (−0.02335 against −0.02395): theory routed it with no task [DF13]. REQUESTED: active/inbox/2026-12-01_1330_knowledge-admin-km3_R-S2-request-R17.md (R17)

## Yardsticks for our designs (reference numbers, not results; CHARTER appendix 2026-11-30, "Rankings of published optimizers are not results")

- The ranking questions R3 (Adam against SOAP at equal flops) and R9 (Muon against SOAP and Adam) are superseded under that rule; their numbers stay here as yardsticks [AF4, MF2, MF3].
- These end losses are recorded only to place our own designs; which published optimizer is lower is not a finding until a theory-based explanation says why and what it implies for our optimizer. Paired differences and their SEs are in the cited facts [AF4, MF2, MF3].
- Equal training flops, CE end ÷ floor, 3 seeds: Adam 1.3225 (828 steps, rate 0.02), SOAP 1.3419 (600 steps, rate 0.025), Muon 1.1706 (723 steps, MF3 pair) [AF4, F1c, MF2].
- Equal training flops, MSE (preliminary): Adam 11.9150 (rate 0.01), SOAP 10.8754 (rate 0.015), Muon 2.1933 [AF4, F1c, MF2].
- Training flops: Adam 3.714e11, SOAP 3.753e11, Muon 3.739e11; matrix products only [AF4, MF2].
- Per step (600 steps each, not equal-flop): CE SOAP 1.3419, Adam 1.3748, Muon 1.1957; MSE SOAP 10.8754, Adam 16.2942, Muon 2.5458; Muon at 3.116e11 flops per run [F1c, AF3, MF3].
