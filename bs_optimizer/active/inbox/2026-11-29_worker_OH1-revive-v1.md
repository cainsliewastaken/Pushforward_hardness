# OH1 revive v1: the derived design on published SOAP (worker contract, 2026-11-29)

**Decision.** This run decides which of the corrected OH1 arms has a **per-step** value against tuned published SOAP (CE 0.025, seed 5, 600 steps). Those arms go on to component tests and to the per-flop question; the others are dropped from OH1 v2. It is not a per-flop test, because every design arm costs 19–20× SOAP's flops per step (measured below). At SOAP's 600-step budget a design arm gets about 30 steps. Preliminary: one seed, CE only (MSE next).

## Code (in `$SCRATCH/hn_logs/held/oh1/`, to be copied to `bench/`)
- `oh1.py` (md5 1dc5b16b…): class `OH1(SOAP)` subclasses the published class (soap.py d90c23e2…, unmodified) and keeps its projection, GG accumulation, eigh/QR refresh, skipped first step and bias correction. The add-ons are switches: sampled-output λ (Gauss–Newton), Kalman gain, transport (gnd/exact), and an order-k line step or jvp scale capped at R. Arms with `opt=soap` run `bso.run_soap` unchanged. Flops follow run_soap's convention, plus bso.py's counts for each extra pass, rotation and series.
- `run_oh1.sh` (md5 148bb3b7…): clean-tree check, `check_repro.sh`, md5s recorded at the start and end and compared, a 20-step smoke run of all arms, then one process per arm, each through `runq.sh` under `timeout 15m`, followed by a completion check and a summary.
- `test_oh1.py` (md5 b91e6a56…): the transport unit check, the identity check and the summary table.

## The fixes, and how each was shown to work
1. **On published SOAP.** With every add-on off, OH1 reproduces `bso.run_soap` exactly.
   - GPU, CE, seed 5, 100 steps: max |held-out difference| = 0, end/floor 1.869549 for both (`dbg_oh1_gpu1`).
   - Toy check: bitwise-equal weights over 12 steps with refreshes (`dbg_oh1_cpu/cmp.py`).
   - On CPU the bench curves differ by about 1e-3. The toy check is bitwise there, so this is CPU nondeterminism in the bench's backward pass, not the class.
2. **Transport bug (the `gain=const` arms).** SOAP's `exp_avg` is the uncorrected average, so the gradient estimate is m̂ = exp_avg/(1−β1^t). bso.py added the transport T, which is in gradient units, to the uncorrected `exp_avg` at full weight. The correct prior is m̂_{t−1}+T, i.e. `exp_avg += (1−β1^(t−1))·T`, so the old code applied 1/(1−β1^(t−1)) times too much: 10× at the first transported step, 1.9× at the next, decaying after that. It is the same defect as OH2.
   - Unit check (M2 on a model linear in the weights, quadratic loss, exact gradients, exact transport): the prior mean must equal the new gradient at every step.
   - Fixed: relative error 1.1e-6 (max 1.3e-6 over 40 steps). With `bugT=1`: 0.086 at the first transported step, max 0.285.
3. **Line step.** Along u the loss is A(z(η)) − s·z(η), affine in the targets (BS Theorem 9), so the batch enters order j only through a_j = r0·z_j/N.
   - The objective now uses DESIGN O5's a_j = Ē·P_j/n.
   - a_1 = m·u, from the filtered gradient (as before).
   - a_j for j ≥ 2: the M3 reading. The noise comes from the two halves (M3a), and the prior mean is 0 [truncation: no transported prior for these terms]: χ_j = clip(1 − ς_j²/â_j², 0, 1) and a_j = χ_j â_j.
   - Checks:
     - the series' â_1 equals the autograd g·u to 4 digits at every check;
     - the χ_j are logged;
     - `YCHK` compares the old and fixed objectives with the measured held-out change of the same step.
4. **Cap at R.** R comes from `rootR.radius` on the order-24 output series along u, on the full batch. The jvp arms take min(c·η*, 0.999R), and the line step searches on [0, 0.999R).
   - The jvp c=1 arm, NaN in the old grid, is finite over 100 steps (end 1.8875), capped on 99/100 steps.
   - R on a 4-sequence sub-batch overstates the full-batch R by up to 2.5× (`dbg_oh1_gpu2`). That is beyond the 2–9% the decision tolerates, so R stays on the full batch.

## Debug findings the run will test
- **Both step rules sit at the cap.** The root-test R along u is small (η ≈ 0.004–0.035), and every design arm's step sits at it on 96–99% of steps. The line step therefore evaluates its order-4 objective at η ≈ R, where a truncated series is least accurate.
- **Fix 3 barely changes the step.**
  - At the checked states χ_2 and χ_3 were 0.82–1 in most checks (0 in a few), and χ_4 was often 0.
  - The batch objective predicts decreases of 0.07–0.5. The held-out loss falls by at most 0.036, and once rose by 0.001: 3× to 80× less than predicted.
  - Almost all of the predicted decrease is the order-1 term η·m·u. So the error lies in the filtered gradient along u = −λ⁺m (noisy small-λ directions, the audit's pseudo-inverse defect), not in the order ≥ 2 terms. Recorded here, not fixed (outside the four approved fixes).
- **100-step debug, end/floor:** SOAP 1.8695; const 1.7572; pool 1.7699; pi1+λ-ema 1.8831; jvp 1.8875; pi1 default 1.8978; exact 1.9047.

## Arms (CE, seed 5, K = 600)
| # | Arm | Why |
|---|---|---|
| 0 | published SOAP, rate 0.025 | baseline (F1c tuned rate) |
| 1 | samp/gn/pi1/gnd/line | the derived default |
| 2 | + lamavg=ema | best old arm (1.3451); control: vema |
| 3 | gain=const, gnd, line | the transport-fix arm; control: β1 |
| 4 | gain=pool, gnd, line | old 1.3600; best at 100 steps after const |
| 5 | pi1, trans=exact, line | old 1.3872; the other transport estimator |
| 6 | pi1, gnd, jvp c=1 | capped jvp; NaN before |

Control settings, kept and not derived: β1 and β2 (0.9, 0.95), eps, vema 0.95, c, rcap 0.999, line grid (61 log points, 25 golden steps), pinv tolerance, k = 4, kR = 24, rsub = B.

## Cost (measured on the login31 GPU, CE, 100 steps; seconds per 100 steps)

| Arm | Seconds per 100 steps |
|---|---|
| SOAP | 1.9 (4.3 including warm-up) |
| derived default | 44.6 |
| λ-ema | 60.6 |
| const | 45.7 |
| pool | 49.8 |
| exact | 53.7 |
| jvp | 52.9 |

- **Flops per step:** 19–20× SOAP for the design arms. The order-24 root test is most of it: about 72 forward passes per step.
- **Projected run:** 600 steps × the arms above is about 31 min. With the smoke run (about 1.5 min) and `check_repro`, about 35 min on one GPU. Each arm takes at most about 6 min.

## Prediction slots (filled before the run; the theory admin may overwrite)
| Arm | end/floor at 600 (worker's guess from the 100-step debug) | Theory admin's prediction | Beats SOAP's 1.3604 (F1c, seed 5) per step? |
|---|---|---|---|
| 1 default | 1.37–1.42 | | |
| 2 λ-ema | 1.35–1.40 | | |
| 3 const | 1.33–1.37 | | |
| 4 pool | 1.33–1.37 | | |
| 5 exact | 1.37–1.43 | | |
| 6 jvp | 1.37–1.45, finite | | |
| SOAP 0.025 | 1.3604 (F1c) | | — |

Reading: if no arm beats 1.3604 per step, OH1 v2 starts from the order-1 information defect above, not from more arms. If const or pool wins, the next test is transport alone on SOAP (OH2), fixed, at the tuned rate.
