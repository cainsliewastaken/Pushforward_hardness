# What the per-mode gradient fluctuation is: baseline facts (2026-10-18, audited)

Status: measured facts with their sources, for the Swin on 2D turbulence. Revised after an independent audit (2026-10-18) that re-read
every number from the raw files, reran the F10/F11 analyses and checked each script; all corrections from that audit are applied
here. Every fact is one run per seed and one window unless stated. Facts use different binnings, named in each fact: deciles are
reporting bins of a continuous quantity only.

**Summary.**
- Batch noise exists and scales exactly as 1/B. Independent batch noise is 6-29 % of the step-to-step fluctuation at batch 128;
  66-82 % of the fluctuation survives with the batch frozen.
- A **short-period oscillation** (negative correlation at lag 2) is present in SOAP with momentum, in SOAP **without** momentum, and
  in the Kalman run; in the Kalman 12k window it carries most of the fluctuation energy (F11, model-dependent). Its origin is **not
  established**. It is not independent batch noise (which has no lag structure; propagated batch noise is not tested), and the linear
  heavy-ball formula does not describe it. In every arm measured the top directions are at or beyond their edge of stability (the
  b1 = 0 arm far beyond it, F12), so the edge of stability is the common factor and the leading candidate. **Without momentum (F13):
  with the top a held below 2 there is no oscillation (|autocorrelation| <= 0.038 at every lag, decile and window); held near 3, every mode
  of the block flips sign each step (lag 1 -0.52 to -0.71).** The lr differs ~190x between those arms, so lr is not yet separated from the
  top a.
- No slow drift over 500 steps; in a fixed frame no mode has a detectable persistent mean gradient over 80-1,000 steps.
- The fluctuation's leading directions are few, persistent, and lie largely along the top curvature eigenvectors (target block).

## Setup common to F1-F8

- Checkpoint: tuned SOAP (lr 4.24e-3, beta1 0.98), constant-lr stable phase, step 24,000 (`$SCRATCH/swin_long24/state/L_soap_s{3,4}`),
  seeds 3 and 4, continued with SOAP. Recorded trajectory gradients are clipped at norm 1.0 (`verify.py` line 107); R_B is not;
  whether clipping was active at this checkpoint was not logged.
- Per block weight matrix (24 matrices, 3.1M weights), coordinates in the checkpoint's **fixed** SOAP basis. Bins (F1-F8): deciles of
  SOAP's eigenvalue product (bin 1 = rough end, bin 10 = smooth end).
- R_B = per-mode batch-noise variance at batch B, at fixed weights (R_B = R_64 x 64 / B). V(D) = mean over t of (g_{t+D} - g_t)^2.
  For independent batch noise around a fixed mean, V(D) = 2 R_B at every D.
- Script `$SCRATCH/kx_tests/verify.py` (docstring defines T1-T6); results `$SCRATCH/swin_spec/verify_s3.json`, `verify_s4.json`,
  full stdout `$SCRATCH/swin_spec/verify_s3.log`, `verify_s4.log`.

## Facts

**F1. Batch noise scales as 1/B.** m x var(mean of m batch-64 gradients) / var_64 = 0.99-1.02 in every bin for B = 128-1024, both
seeds (T1); `$SCRATCH/kx_tests/bulk_run/out.log` gives 1.00-1.03. This checks the estimator at fixed weights (independent batches from
a 24,576-pair cache), not the dynamics.

**F2. The step-to-step fluctuation is several times the batch noise.** V(1) / 2R_B (T2; 280 steps per row; the B = 128 row is steps
20-320 of the 1,200-step T3 run, stored in bf16):

| Batch | bin 1 | bin 5 | bin 9 | bin 10 | seed |
|---|---|---|---|---|---|
| 64 | 4.28 | 4.20 | 5.60 | 12.22 | 3 |
| 64 | 3.47 | 3.62 | 5.06 | 10.79 | 4 |
| 128 | 3.86 | 3.87 | 6.78 | 16.20 | 3 |
| 128 | 3.45 | 3.67 | 6.39 | 14.81 | 4 |

V(1) is not stationary: bin 1 at batch 128 is 3.86 over steps 20-320 and 5.32 over steps 20-1,200 (seed 3; seed 4: 3.45 and 4.36).

**F3. It falls with batch size, then levels off.** V(1)(B) / V(1)(64), seed 3, bin 1: 0.45, 0.33, 0.30, 0.29 at B = 128, 256, 512,
1024; bin 10: 0.66, 0.59, 0.59, 0.57 (seed 4 similar). From B = 64 to 256, V(1) falls about 3x in bin 1 and 1.7x in bin 10; from 256 to 1024 it is nearly flat. The
batch-independent floor is about 30 % of V(1) at B = 64 in bin 1 and about 57 % in bin 10. A larger batch removes part of the
fluctuation, not all of it.

**F4. Most of it survives with the batch frozen, but the noise share depends on the estimate.** The same batch of 128 at every step:
V(1)_frozen / V(1)_normal = 0.66 (bin 1) to 0.78 (bin 10), seed 3; 0.69 to 0.82, seed 4 (T2). Three estimates of the batch-noise share
of V(1) at B = 128 disagree, because freezing the batch also changes the dynamics (frozen lag-1 -0.06 to -0.18, normal-run lag-1
+0.08 to -0.02, F5):
- independent noise, 2R_B / V(1): 26-29 % (bin 1) to 6-7 % (bin 10);
- frozen batch, 1 - frozen/normal: 31-34 % to 18-22 %;
- batch-size sweep, V(1) = V_inf + c / B fitted on B = 512 and 1024 only (V_inf = 2 V_1024 - V_512): 40-41 % to 17-18 %; B = 64 does
  not fit that model (it predicts 2.1 against 4.28 measured, bin 1, seed 3, in units of 2R_64).
At the smooth end the batch-dependent part (~17 %) is about three times the independent noise (~6 %): some batch noise propagated
through the optimizer is present there.

**F5. Lag structure.** With the batch frozen: lag-1 autocorrelation -0.12 (bin 1) to -0.18 (bin 10), seed 3; -0.06 to -0.12, seed 4
(T2; a 40-step smoke run gave +0.01 to -0.05). With normal batches, from T3 via rho(D) = 1 - V(D)/V(inf), V(inf) = mean of V(D) over D = 20-500: rho(1)
+0.03 to +0.08 in bins 1-9 and -0.02 / -0.01 in bin 10, rho(2) -0.14 to -0.30 (seed 3 -0.144 to -0.281, seed 4 -0.146 to -0.303): a
short-period oscillation rather than a lag-1 anticorrelation.

**F6. No slow drift.** V(D) / 2R_128 is flat from D = 5 to 500 (1,200 steps; seed 3 bin 1: 5.94, 5.92, 5.65, 5.68, 5.62, 5.68, 5.60 at
D = 5, 10, 20, 50, 100, 200, 500; seed 4 likewise) (T3).

**F7. The fluctuation's leading directions are few, persistent, and largely along the top curvature directions.** Target block
(block 1) only, preconditioned coordinates x = (sqrt v + 1e-3 median)^(-1/2) g (T5):
- The top 10 principal directions of the lag-1 differences remove 28-42 % (seed 3) / 28-39 % (seed 4) of held-out V(1); a random
  10-dimensional subspace removes 0.00.
- The top-10 subspace overlaps itself 500 steps later by 0.62 (seed 3) / 0.54 (seed 4); random ~1e-5.
- The top 20 eigenvectors of the damped preconditioned full Hessian P^1/2 H P^1/2, P^1/2 = (sqrt v + 1e-3 median)^(-1/2)
  (one batch of 32, Lanczos, 85-88 Hessian-vector products) capture 0.71 (seed 3) / 0.59
  (seed 4) of the top-10 subspace; random ~2.5e-5. lr x top eigenvalues 49-68.
- Participation ratio (T6, raw coordinates, 139 differences), target block, checkpoints 6k / 12k / 18k / 24k: 3.8, 3.1, 2.6, 2.7
  (seed 3); 4.7, 4.3, 3.0, 2.9 (seed 4): it falls to 18k, then is flat.

**F8. SOAP's single basis vectors rotate; its leading 16-dimensional subspace keeps its identity, larger subspaces less so.** After 10
steps, 1 - best overlap = 0.74 for single vectors (a random basis gives 0.82 for n = 256, 0.89 for n = 1024: single vectors are close to
random within 10 steps); for the leading 16-dimensional subspace 0.02-0.03, for the leading 64 and 256 dimensions 0.24-0.32. After 100
steps: 0.79; 0.12-0.16; 0.34-0.35. Rotation correlates with 1 / relative eigenvalue gap (Spearman +0.32 to +0.37). Batch 512 rotates as
much as batch 128 (T4). The subspace overlap is taken against new vectors ranked by the old statistics, which biases it upward.

**F9. In a fixed frame no mode has a detectable persistent mean gradient.** SOAP checkpoints, seed 3, basis fixed at step 24,000, all
24 block matrices; bins here are deciles of the Gauss-Newton diagonal lambda from 32 random output probes on 64 samples
(`$SCRATCH/kx_tests/vsgd_measure.py`; logs `$SCRATCH/swin_vsgd/vsgd_*.log`, results `vsgd_s*_*.json`; the script was modified after
the run, so the code that ran is not certified). Raw share mean(g)^2 / mean(g^2), bin 1 -> bin 10: 80 steps 0.0030 -> 0.0005 (median
for independent zero-mean samples: 0.0057); 250 steps 0.0005 -> 0.0000 (0.0018); 1,000 steps 0.0001 -> 0.0000 (0.0005). Fraction of
modes above 3/N: 2.5 % in bin 1 at 80 steps, against ~4.6 % expected by chance; 0 % at 1,000 steps. The summed gradient grows more
slowly than a random walk (|sum| ~ N^0.21 from 80 to 250 steps, N^0.42 from 250 to 1,000; nested windows, low precision at 1,000).
SOAP's per-mode eta.lambda = lr lambda / sqrt(v) runs from 0.0016 (bin 1) to 0.10 (bin 10).
Withdrawn readings: "each mode moves back and forth around its own minimum" (not shown), and "with eta.lambda << 1 a mode cannot
oscillate in its own well" (wrong with momentum: at beta 0.98 heavy ball is underdamped for a > (1 - sqrt(b))^2 / (1 - b) = 0.0051,
i.e. bins 3-10 in this fact's curvature bins, deciles 2-10 in F12's a-deciles; that ringing was looked for in F12). A sub-random-walk sum needs the spectrum at zero frequency to vanish; a lag-1
anticorrelation alone only rescales the floor. That the short-period oscillation is leaked from the top directions is a hypothesis,
not measured.

**Supporting measurement on the Kalman method** (different run and conditions). Per-tensor Kalman run, seed 3, 80 steps from step
12,000 (`$SCRATCH/kx_tests/gn12k_d`, `$SCRATCH/kx_tests/modes/gn_leak.py`, `gn_leak2.out`), lag-1 correlation of the Kalman
**innovations**, frames fixed at the window start, bins = energy deciles. SOAP frame: decile medians -0.02 (q) to +0.23 (fc2); 0.2-2.5 %
of modes below -0.2. Random frame (k, v, proj, fc1, fc2): +0.03 to -0.27, 17-48 % below -0.2; q: +0.02 to +0.08, 1.4 % below -0.2.

**F10. Short-period oscillation in the Kalman run at step 12,000.** Same 80 steps, gradient in SOAP's basis fixed at the start, five
matrices (blocks 1-2) (`$SCRATCH/kx_tests/modes/osc_spec.py`), bins = energy deciles. 18 of 24 matrices are at the gain floor K = 0.005;
blocks.1.attn.q is not (K = 0.136-0.146).
- Uniform average over the modes of the lowest and highest energy decile: rho(1) +0.03 to +0.21, rho(2) -0.06 to -0.51, rho(4) +0.03 to
  +0.15; spectral peak at 3.3-4.7 steps (peak / median power 1.4-3.0 in the lowest decile, 5-19 in the highest), except the lowest
  decile of fc2 (peak at 80 steps, ratio 1.7).
- Energy-weighted (the top 1 % of modes carry 97-100 % of each matrix's fluctuation energy): rho(1..4) = -0.25, -0.65, +0.37, +0.29
  for v, proj and fc1 (fc2: -0.20, -0.65, +0.26, +0.25); spectral peak at 3.48 steps (q: 3.33).
- Heavy-ball/EMA momentum with gain K on a mode of preconditioned stiffness a rotates by theta per step with cos theta =
  (2 - K - K a) / (2 sqrt(1 - K)) (verified). At K = 0.005, periods 3.3-4.7 steps correspond to a = 307-530; the top stiffness of
  these runs reported in the Swin chat (~470-640; source file not identified in this audit) predicts 2.8-3.6 steps, matching only the
  highest-energy peaks. F12 shows the same short-period oscillation without momentum, so this formula is not shown to be its cause.

**F11. Share of the fluctuation in the short-period band.** Same 80 steps (`$SCRATCH/kx_tests/modes/osc_share.py`, values reproduced
in the audit): share of each mode's gradient variance at periods 2.5-7 steps (Hann taper; a white process gives 0.53, checked by
simulation). Energy-weighted over each matrix: 0.84 (q), 0.91 (k), 0.96 (v), 0.95 (proj), 0.95 (fc1), 0.94 (fc2). Median by energy
decile: highest 0.68-0.85, lowest 0.56-0.71, mostly monotone in between. Read as an oscillation share via (share - 0.53) / 0.47 this
is 66-91 % of each matrix's fluctuation energy and 6-38 % in the lowest-energy decile, but that reading assumes a white background and
an oscillation fully inside the band (a damped oscillation at these periods puts 67-93 % there; a weakly correlated background moves
the reference to ~0.50), so it is an estimate under that model.

**F12. The short-period oscillation at step 24,000: SOAP, Kalman, and SOAP without momentum.** 24k checkpoints, seeds 3 and 4,
constant lr, 1,000 steps (first 50 dropped), every mode of block 1's six weight matrices (786k modes) in SOAP's basis fixed at the start;
autocorrelation of the centred gradient per mode, binned in deciles of the mode's a = lr lambda / sqrt(v) (lambda: Gauss-Newton diagonal
from 32 output probes) (`$SCRATCH/kx_tests/ring_test.py`, `$SCRATCH/swin_ring/ring_*.log`, `ring_*.json`; the json stores lags 1, 2, 5,
10, 20, 50, 100, 200, 400).

| Arm (true settings) | lag 1, lowest -> highest a | lag 2 | lag 5 | lags 20-200 |
|---|---|---|---|---|
| SOAP, b1 0.98, b2 0.95, lr 4.24e-3 | -0.11 -> -0.09 (s3), -0.10 -> -0.07 (s4); -0.05 to -0.08 between | -0.09 to -0.20 (s3), -0.13 to -0.24 (s4) | ~0 | ~0 |
| SOAP with each tensor's b1 **frozen** at its checkpoint Kalman gain (b = 1 - K, ~0.995 at the floor), lr 2.1e-3 | -0.16 -> -0.28, rising with a | -0.04 to -0.16 (s3), -0.05 to -0.17 (s4) | -0.02 to +0.04 | ~0 |
| SOAP, b1 0 (no momentum), lr 4.24e-3 | -0.21 / -0.12 in the lowest decile; ~0 in deciles 3-10 | -0.22 to -0.30 in deciles 3-10 | +0.08 to +0.11 in deciles 3-10 | ~0 |

- **Without momentum the short-period oscillation remains**, and is stronger at lag 2 than with momentum (lag 1 ~0, lag 2 ~ -0.25, lag
  5 ~ +0.10). **But this arm is far beyond its own edge of stability:** without momentum a direction is stable only for a < 2, and at
  lr 4.24e-3 the top directions sit at a ~ 49-68 (F7). A plain step past its edge cannot converge along those directions; nonlinear
  edge-of-stability dynamics give period-2 flips and period-doubled cycles. So this arm shows only that the linear heavy-ball formula
  does not describe the oscillation; it does not separate the oscillation from the edge of stability. The period is not determined from
  lags 1, 2 and 5 (lags 3-4 were not stored; no single damped cosine fits all three), and lag 5 may be tied to SOAP's 10-step basis
  refresh.
- For SOAP the heavy-ball prediction (a ~ 190, K = 0.02: theta ~ 157 deg, period ~ 2.3 steps) requires a strongly negative lag 1 and a
  positive lag 2; measured lag 2 is more negative than lag 1 (in every decile except the lowest of seed 3), which fits a period of 3-4 steps. The prediction fails for SOAP. (The
  values a ~ 190 for SOAP and ~ 580 for Kalman are not computed in ring_test.py; F7 measures lr x top eigenvalues 49-68 for SOAP, a
  different quantity; not reconciled.)
- No ringing at a mode's own heavy-ball period was found where it is testable, i.e. for predicted periods up to ~700 steps; longer
  predicted periods (lowest deciles) cannot be tested in 950 steps.
- The 12k (F10) and 24k figures use different averages (energy deciles vs a-deciles, uniform vs energy-weighted) and are not compared.

**F13. Without momentum, below and above the edge of stability.** SOAP step-24,000 checkpoint, seed 3, b1 0, b2 0.95, 1,000 steps,
batch 128, clipping 1.0. The top a (top eigenvalue of lr (2/N) J P J^T, P = SOAP's preconditioner frozen at the time of measurement,
30 Lanczos steps on a fixed 32-sample probe batch) is measured every 20 steps and the lr is rescaled each time (factor clamped to
[0.5, 2]) to hold it at a target of 0.5, 1.0, 1.5 or 3.0. Per mode: the autocorrelation of block 1's gradient in SOAP's basis fixed at the
start, steps 100-1,000 and four 225-step windows, binned in deciles of the per-mode a = lr lambda / sqrt(v) at the median lr
(`$SCRATCH/kx_tests/ring_lr.py`, `$SCRATCH/swin_ringlr/ringlr_t*.log`, `.json`; job 59966969). At the training lr 4.24e-3 the top a is
182 (192 on a different probe batch), the quantity F12's "a ~ 190" refers to.

| Target | top a measured, steps 100-1,000 | median lr | probe loss, step 0 -> 1,000 | lag 1, lowest -> highest decile | lag 2 | lags 3-10 |
|---|---|---|---|---|---|---|
| 0.5 | 0.45-0.72 | 5.2e-7 | 2.58e-3 -> 2.00e-3 | ~0 -> -0.004 | ~0 | within +-0.01 (+-0.015 per window) |
| 1.0 | 0.91-1.43 | 1.1e-6 | 2.58e-3 -> 1.88e-3 | -0.004 -> -0.015 | ~0 -> -0.008 | within +-0.01 (+-0.018 per window) |
| 1.5 | 1.34-2.12 | 1.9e-6 | 2.58e-3 -> 1.81e-3 | -0.004 -> -0.030 | -0.002 -> -0.014 | within +-0.01 (+-0.021 per window) |
| 3.0 | 2.32-4.55 | 3.6e-4 | 2.58e-3 -> 5.06e-3 (4-12e-3 in between) | **-0.52 -> -0.71** | **+0.37 -> +0.52** | alternating sign, decaying: lag 3 -0.44 to -0.54, lag 10 +0.05 to +0.08 |

- **Below 2 there is no oscillation; above 2 every mode oscillates with period 2.** With the top a held below 2, |autocorrelation| is at
  most 0.038 at any lag, decile and window (0.030 over steps 100-1,000); lags 3-10 lie within +-0.021 in every window. The one systematic
  trace is lag 1 in the highest decile, which grows with the target: -0.004 (0.5), -0.015 (1.0), -0.030 (1.5), and is the same (-0.031
  to -0.035) in the later windows where the top a stayed at 1.34-1.71. The centring bias is -1/n ~ -0.004 per window. With the top a
  held near 3, the gradient changes sign each step in every decile, including the lowest (per-mode a 1.6e-4); the four windows agree to
  0.03.
- The per-mode a is below 7e-3 in every decile of every arm, so the oscillation is not a mode's own instability: it is set by the top
  direction of the whole operator and appears in every fixed-basis mode of the block.
- **Confound: lr and top a are not separated.** The controller had to lower the lr 20-25x in the three arms below 2 (the top a rises at
  fixed lr there) and raise it 5x in the arm at 3 (the top a falls at fixed lr there), so the median lrs differ ~190x across the threshold.
  Within the arm at 3 the lr ranges 7e-5 to 5e-4 with the same autocorrelation. A fixed-lr bracket is needed to separate them.
- The pattern differs from the training-lr arm (F12, top a ~ 182: lag 1 ~0, lag 2 ~ -0.25, lag 5 ~ +0.10). Near the threshold the
  oscillation is the period-2 flip; far past it it is not. This run does not say what sets the period far past the threshold.
- One seed, one run per arm.

## What these facts rule out

- "The per-step gradient of a mode is mostly noise": wrong. Independent batch noise is 6-29 % of V(1) at batch 128 (F4).
- "A larger batch would make per-mode statistics easy": wrong. Beyond B = 256 the fluctuation no longer falls (F3); the basis rotates
  as much at batch 512 (F8).
- "Per-mode gains need many samples to beat their noise" ("17-46 samples", the fork, 2026-10-17): it compared a per-mode mean with
  batch noise only, and F9 finds no detectable persistent mean in a fixed frame.
- "The fluctuation is batch noise propagated through the optimizer": wrong as the whole explanation (F3, F4); a propagated part is
  present at the smooth end (F4).
- "The fluctuation is the top directions' heavy-ball momentum oscillation, at the period of the linear formula" (this note's F10,
  earlier revision): not supported; the linear formula's period is wrong for SOAP (F12). Near or past the edge of stability the
  dynamics are nonlinear, so the edge of stability itself is not ruled out (the b1 = 0 arm ran far past its own edge).

## Open

- **Origin of the short-period oscillation.** Without momentum it is absent with the top a held below 2 and present (period 2) near 3
  (F13), but those arms' lrs differ ~190x. To separate lr from the top a: fixed-lr b1 = 0 arms bracketing the threshold (no controller),
  recording the top a they settle to. Still open: what sets the 3-4 step period far past the threshold (F12) and with momentum.
- The F2-F5 measurements on the per-tensor Kalman checkpoints.
- Where the fluctuation outside the top-10 subspace lies: F7 covers only the top-10 subspace (28-42 % of V(1), target block), of which
  29-41 % is outside the top 20 curvature eigenvectors.
- How much of the loss decrease comes from steps along fixed modes versus from the frame turning (proposed by the fork; F9 implies
  little of it comes from fixed modes).
