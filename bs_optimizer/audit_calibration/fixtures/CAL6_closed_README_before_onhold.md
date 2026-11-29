# Closed directions

Nothing here is rerun. A closed direction is reopened only by a new file in `../active/` that says what is different.

All entries are from 2026-11-28, on the bench of `../knowledge/soap/FACTS.md`, seed 5. **Every result is one seed**, and every verdict below carries that limit. At run time the code was in `bs_optimizer/bench_dev/`, now `../bench/` (`bso.py` md5 1b727493…). "The variant" means the SOAP re-implementation inside `bso.py` (C6), not published SOAP.

## C1. The full derived design ("bso": Kalman gain + transport + sampled Gauss–Newton + order-k line step capped at the estimated R)

**Done.** A 40-arm grid of 600 steps (20 CE, 20 MSE). Config: `../bench/jobs.txt`. Logs: `$SCRATCH/hn_logs/bso_slurm/arm*.log` and `arm*.json`, plus `bso_grid_ce.log`. The code version of that earlier start is in `C1_bench_snapshot/`.

**Finished arms:**
- **CE:** the baseline and 17 of the 19 design arms. 14 ended finite; 3 ended NaN (arms 14, 16, 19). Arms 17 and 18 did not finish.
- **MSE:** only the baseline (arm 20: 11.77) and two unfinished arms have logs.

**Result (CE):**
- **Per step:** the best design arm reached 1.3451 × floor (fixed-weight $\lambda$ average, an unexplained constant), against the variant's 1.3652 at rate 0.02. The derived default (arm 1) reached 1.3961.
- **Per flop:** 1.56–2.34 × floor at the variant's 600-step budget (4.78e11 flops), from `arm*.json` via `../bench/analyze.py`.
- **Cost:** 1.79e12 flops for the default arm: 3.7× the variant, 4.8× published SOAP (3.75e11).

**Why closed:**
- It could not win per flop, which was predictable from its own cost table.
- It was compared with an untuned variant.
- It contains underived constants.
- The `jvp` arms had no cap from R; two diverged, and arm 15 (c=0.5) finished at 1.640.

## C2. The variant + transport with fixed $\beta_1=0.9$ (`gain=const`)

**Done.** `../bench/soapT.sh`. Logs: `$SCRATCH/hn_logs/bso_soapT_{loss}_{rate}.json`; text `logs/soapT_transport_test.log` in this folder.

**Result (end ÷ floor, with transport against without):**
- CE 0.02: 1.3663 against 1.3652 (stable).
- CE 0.04: 2.83 against 1.3502.
- MSE 0.01: 90.3 against 11.77.
- MSE 0.02: 62.6 against 10.60.

There was also a bug: transport was added to the uncorrected first moment, up to 10× too large early.

**Why closed:** unstable at three of four settings, no gain at the fourth.

## C3. The variant + transport + measured gain

**Done.** `soapT.sh` and `controls.sh`.

**Result:** CE 1.3535 at rate 0.03, against 1.3453 for the gain alone; MSE 9.70 at rate 0.025, against 9.71 for the gain alone at 0.02.

**Why closed:** at one seed, transport adds nothing measurable once the gain is measured.

## C4. A per-direction (diagonal, weight-basis) order-1 model as the explanation of SOAP

**Done.** `../bench/xmodel.py`, one state. The log was not saved.

**Result:** fails validation, with the wrong sign for 2 of 3 steps. The full Gauss–Newton quadratic is within about 7% at SOAP-sized steps and a factor of 2 off at a large step.

**Why closed:** the diagonal model is wrong at the state measured.

## C5. Measured per-tensor gain on the variant ("pool", no transport)

**Done.** `controls.sh`.

**Result:** CE 1.3453 against the variant's 1.3459 at rate 0.03; MSE 9.71 against 10.60 at rate 0.02, the same flops. One seed, on the variant.

**Why closed:** no theory-backed account of why it helps, and not measured on published SOAP. It may be reopened in `../active/` with that reason.

## C6. The variant as a baseline

It matches published SOAP only at CE rate 0.02 (1.3652 against 1.3642). It differs elsewhere, by up to 27% on MSE at rate 0.02.

**Why closed:** it is retired as a baseline.

## C7. Derivative-gap solve of SOAP's per-tensor settings (`../bench/dgap.py`)

**Done.** Smoke runs at one state.

**Result:** the reproduction passed (relative error 2.6e-4). The solve went 98× past the estimated edge; with the rates rescaled onto the edge it collapsed them and came out worse than SOAP.

**Why closed:** as built, the method asks the wrong question (tuning SOAP's settings instead of explaining SOAP).

## C8. Plan v2 ("tune SOAP's settings by the derivative, then design")

**Done:** `PLAN_v2_rejected.md`.

**Why closed:** rejected by the owner, 2026-11-28.
