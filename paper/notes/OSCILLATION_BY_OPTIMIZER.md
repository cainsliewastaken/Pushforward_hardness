# Does each optimizer oscillate? SOAP, per-tensor Kalman, per-mode Kalman, one measurement (2026-10-18)

Status: measured, Swin on 2D turbulence. All three optimizers measured with the identical code path; every number below is read from
the saved JSON files listed under Sources. Companion to `GRADIENT_FLUCTUATION_FACTS.md` (F10-F12), whose F12 test this repeats inside
the training harness.

## Answer

**All three oscillate, in every mode, at short periods (2-4 steps).** None rings at a mode's own momentum period. The oscillation differs
in shape and strength:

- **SOAP:** weak. Lag 2 negative everywhere (-0.13 at the rough end to -0.25 at the smooth end); lag 1 near zero except at the rough end
  (-0.07). About half the modes have a negative lag-1.
- **Per-tensor Kalman:** stronger at lag 2 (-0.22 to -0.44), lag 1 near zero (-0.05 to +0.01), positive lags 3-4, negative lag 5.
- **Per-mode Kalman:** strongest. Lag 1 -0.18 to -0.23 and lag 2 -0.35 to -0.48 in **every** decile; 99-100 % of modes have a negative
  lag-1. The pattern (-, -, +, +, -) is a damped cycle of about 4 steps. It does not depend on the mode's own gain: by deciles of the
  per-mode momentum b = 1 - K, lag 1 is -0.18 to -0.21 and lag 2 -0.39 to -0.44 throughout.

## Setup

- Checkpoints: step 24,000 of the constant-lr (stable-phase) runs, seeds 3 and 4.
  - SOAP: lr 4.24e-3, b1 0.98 (`$SCRATCH/swin_long24/state/L_soap_s{3,4}`).
  - Per-tensor Kalman: `--soap_kal adapt --kal_kmin 0.005`, lr 2.1e-3 (`$SCRATCH/swin_long24/state/L_kal_s{3,4}`).
  - Per-mode Kalman: the same plus `--soap_kal_permode 4` (`$SCRATCH/swin_v4long/state/v4_s{3,4}`).
- Each resumed with `swin_kalman.py --resume ... --ring_dir ...` (exact resume of weights, optimizer state, data stream and RNG) and
  run 1,000 steps at constant lr with **its own optimizer code**: the Kalman gains keep adapting. The probe only reads state.
- Measurement (`optimizer/osc_probe.py`, class `RingProbe`; F12's definition): every mode of block 1's six weight matrices (786,432
  modes), the clipped training-batch gradient in SOAP's basis fixed at the start, first 50 steps dropped, autocorrelation of each mode's
  centred series to lag 400. Modes sorted into deciles of their stiffness a = lr lambda / sqrt(v) (lambda: Gauss-Newton diagonal from 32
  Gaussian output probes on 64 random training pairs); deciles are for display only. White-noise band of one mode's lag-1 over 950 steps:
  about +/- 0.06; the decile means average 78,643 modes each.
- Login GPU (login30), about 6 min per run.

## Mean autocorrelation by decile of a (seed 3 / seed 4)

| Optimizer | decile | a | lag 1 | lag 2 | lag 3 | lag 4 | lag 5 | lag 10 | max abs lags 20-400 | share of modes with lag 1 < 0 |
|---|---|---|---|---|---|---|---|---|---|---|
| SOAP | 1 (rough end) | 1.7e-3 / 1.8e-3 | -0.07 / -0.07 | -0.14 / -0.13 | +0.09 / +0.08 | -0.01 / -0.01 | -0.00 / +0.00 | -0.01 / -0.01 | 0.01 / 0.01 | 0.82 / 0.82 |
| SOAP | 5 | 1.3e-2 / 1.2e-2 | +0.00 / -0.01 | -0.14 / -0.14 | +0.08 / +0.08 | -0.04 / -0.04 | -0.01 / -0.00 | -0.03 / -0.02 | 0.01 / 0.02 | 0.44 / 0.46 |
| SOAP | 10 (smooth end) | 7.7e-2 / 7.3e-2 | -0.02 / -0.02 | -0.25 / -0.25 | +0.04 / +0.04 | -0.05 / -0.04 | -0.03 / -0.02 | -0.02 / -0.01 | 0.01 / 0.02 | 0.48 / 0.48 |
| Per-tensor Kalman | 1 | 1.5e-3 / 1.4e-3 | -0.05 / -0.04 | -0.22 / -0.24 | +0.11 / +0.09 | +0.07 / +0.09 | -0.06 / -0.05 | +0.02 / +0.01 | 0.01 / 0.00 | 0.79 / 0.74 |
| Per-tensor Kalman | 5 | 2.0e-2 / 1.9e-2 | -0.04 / -0.01 | -0.32 / -0.32 | +0.15 / +0.12 | +0.08 / +0.10 | -0.09 / -0.07 | +0.04 / +0.02 | 0.01 / 0.01 | 0.59 / 0.49 |
| Per-tensor Kalman | 10 | 1.6e-1 / 1.5e-1 | -0.00 / +0.01 | -0.43 / -0.44 | +0.05 / +0.03 | +0.10 / +0.11 | -0.06 / -0.05 | +0.02 / +0.01 | 0.01 / 0.01 | 0.47 / 0.43 |
| Per-mode Kalman | 1 | 1.0e-3 / 1.1e-3 | -0.22 / -0.23 | -0.35 / -0.40 | +0.22 / +0.26 | +0.05 / +0.07 | -0.12 / -0.16 | +0.02 / +0.05 | 0.01 / 0.02 | 1.00 / 1.00 |
| Per-mode Kalman | 5 | 1.1e-2 / 1.2e-2 | -0.19 / -0.19 | -0.40 / -0.43 | +0.18 / +0.20 | +0.08 / +0.09 | -0.10 / -0.12 | +0.03 / +0.04 | 0.01 / 0.01 | 0.99 / 1.00 |
| Per-mode Kalman | 10 | 7.5e-2 / 7.4e-2 | -0.18 / -0.18 | -0.47 / -0.48 | +0.14 / +0.15 | +0.14 / +0.13 | -0.08 / -0.09 | +0.02 / +0.03 | 0.01 / 0.01 | 0.99 / 0.99 |

All ten deciles of every run are in the JSON files; the omitted deciles lie between the rows shown.

Momentum b = 1 - K at the start: SOAP 0.98 for every mode. Per-tensor Kalman 0.995 for every block-1 matrix (all at the gain floor
0.005). Per-mode Kalman, quantiles 1/10/50/90/99 %: 0.984 / 0.993 / 0.995 / 0.995 / 0.995 (both seeds); at the end of the 1,000 steps the
same to three decimals.

## What it shows and what it does not

- **The oscillation is not each mode's own momentum dynamics.** Each mode's own heavy-ball period, (1 + b - (1 - b) a) / (2 sqrt b) =
  cos(2 pi / period), is 160 steps or longer at these a and b (no ringing at all in the lowest SOAP decile); the autocorrelation is flat from lag 20 to lag 400 in every run. The
  short-period pattern is nearly the same across a factor of 50-100 in a and across the per-mode gains, so it does not come from the
  mode's own curvature or gain.
- **Possibly the top directions' ringing, leaked into every mode** (F7, F10, F14 of the facts note). At these checkpoints the top a
  of the full operator (Lanczos, converged, but with the central-difference J v that underestimates the curvature; facts note F14
  and its caveat) is 164-192 for SOAP, 483-509 for per-tensor Kalman and 309-359 for per-mode
  Kalman: all below the linear momentum edge (198 at b 0.98; 798 at b 0.995) as measured; for SOAP (0.83-0.97 of the edge) this is not
  settled until rechecked with exact products. Below the edge the top directions are stable and underdamped,
  with predicted periods 2.2-2.8, 3.4-3.5 and 4.3-4.7 steps. The measured per-mode shapes are short-period in all three and longest for
  per-mode Kalman, the same order; the lag signs do not match a single damped cosine at those periods (for per-mode Kalman a 4.3-step
  cosine gives lags 1-5 signs +, -, -, +, + against the measured -, -, +, +, -). A per-mode autocorrelation mixes many directions, so
  this is not a test of the top directions. The projection test (the gradient's autocorrelation on the top eigenvectors) was
  not pursued (decision 2026-10-18): SOAP's basis is re-sorted every 10 steps and the step operator's top directions turn too (top-8 subspace cosine 0.44 after 20 steps, harness smoke), and the per-mode method does not use SOAP's basis or momentum. The leak
  itself is shown by correlation (F7), not by an intervention. (Earlier values here, a ~ 190 / ~ 580 / ~ 354 and periods 2.3 / 3.1 /
  4.3, were unconverged or unsourced.)
- **The per-mode gains do not remove it.** Per-mode Kalman oscillates more than per-tensor Kalman at lag 1 in every decile
  (-0.18 to -0.23 against -0.05 to +0.01), with lag 2 about equal or stronger.
- **Disagreement with F12 (reported as found; this measurement supersedes F12 for SOAP and per-tensor Kalman, and the cause will not
  be rerun, decision 2026-10-18).** F12 gives per-tensor Kalman a lag-1 of -0.16 (lowest a) to -0.28 (highest a), from
  the same checkpoints and the same statistic. Here, inside the harness, lag 1 is -0.05 to +0.01 while lag 2 is -0.22 to -0.44. SOAP
  differs less (F12 -0.10 to -0.07, here -0.07 to -0.02). The two measurements differ in two ways: F12's script rebuilds SOAP with each
  tensor's gain frozen at its checkpoint value, and draws batches from its own 16-chunk cache; the harness runs the real optimizer
  (gains adapting) on the run's own data stream, and with TF32 matmuls (ring_test.py: fp32). The data differ in kind: ring_test.py
  draws from one fixed 16-chunk cache for the whole run, the harness from a buffer that replaces a chunk every 8 steps (facts note
  F14). Which difference causes it is not established.

## Limits

- These are the older configurations. The current best per-tensor (`ctl`) and per-mode (`v4tr`: transport, basis averaging 0.99)
  configurations of `$SCRATCH/swin_full15` saved no checkpoints, so they are not measured.
- Block 1 only (six matrices, 786k of 3.16M modes); one 950-step window at step 24,000; two seeds.
- SOAP's basis fixed at the start: single basis vectors rotate within 10 steps (F8), so a "mode" here is a fixed direction, not a
  tracked eigenvector; the same holds for all three optimizers, so the comparison is like for like.
- The cause of the oscillation is not established. These arms are below their momentum edge (F14), so "edge of stability" is not
  the description for them; underdamped ringing of the top directions, leaked by correlation (F7, F10), is the candidate, untested by
  intervention. Without momentum, past the edge, the flip is shown by intervention (F13). See the facts note's open items.

## Sources

- Code: `optimizer/osc_probe.py` (`RingProbe`), hook in `optimizer/swin_kalman.py` (`--ring_dir`), launcher `$SCRATCH/osc/ring/chain.sh`.
- Output: `$SCRATCH/osc/ring/{soap,kal,v4}/ring_s{3,4}.json` (every decile, lags 1-400, gain quantiles) and `log_s{3,4}.txt`;
  `$SCRATCH/osc/ring/chain.log` (host, start time, base commit f222b4d plus the uncommitted hook).
