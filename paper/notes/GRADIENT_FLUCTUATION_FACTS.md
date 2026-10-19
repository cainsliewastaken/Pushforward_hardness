# What the per-mode gradient fluctuation is: baseline facts (2026-10-18, audited)

Status: measured facts with their sources, for the Swin on 2D turbulence. Revised after an independent audit (2026-10-18) that re-read
every number from the raw files, reran the F10/F11 analyses and checked each script; all corrections from that audit are applied
here. Every fact is one run per seed and one window unless stated. Facts use different binnings, named in each fact: deciles are
reporting bins of a continuous quantity only.

**CAVEAT (2026-10-18, added by the Swin chat; see `CHAT_MESSAGES.md`).** Every top-a value here (F7's lr x top eigenvalues, F13's
controller and table, F14) was computed with a central-difference J v of step 1e-3 x the weight norm. Against exact forward-mode
products that step underestimates the curvature (SOAP 24k s3: top eigenvalue 180.3 vs 194.0 exact; the next four 105/78/71/61 vs
143/141/126/122; `optimizer/fd_vs_exact_jvp.py`). The values are to be rechecked with exact products.

**Summary.**
- Batch noise exists and scales exactly as 1/B. Independent batch noise is 6-29 % of the step-to-step fluctuation at batch 128;
  66-82 % of the fluctuation survives with the batch frozen.
- A **short-period oscillation** (negative correlation at lag 2) is present in SOAP with momentum, in SOAP **without** momentum, and
  in the Kalman run; in the Kalman 12k window it carries most of the fluctuation energy (F11, model-dependent). Its origin is **not
  established**. It is not independent batch noise (which has no lag structure; propagated batch noise is not tested). **Where each
  arm sits (F14, central-difference products, underestimates):** the full operator's top a at the 24k checkpoints is 164-192 for SOAP (0.83-0.97 of its momentum edge 198 at
  b1 0.98), 483-509 for per-tensor Kalman and 309-359 for per-mode Kalman (0.60-0.64 and 0.39-0.45 of the edge 798 at b = 0.995). So, as measured, the
  momentum arms are below their linear edge of stability (not settled for SOAP, F14), where the top directions are underdamped (complex roots, predicted period
  2.2-2.8, 3.4-3.5 and 4.3-4.7 steps); only the b1 = 0 arm at the training lr (top a 164-192 against 2) is past its edge. **Without
  momentum (F13):** with the top a held below 2 there is no oscillation (|autocorrelation| <= 0.038 at every lag, decile and window);
  held near 3, every mode of the block flips sign each step (lag 1 -0.52 to -0.71). The lr differs ~190x between those arms, so lr is not
  yet separated from the top a. Whether the momentum arms' oscillation is the underdamped ringing of the top directions is not
  established: per-mode autocorrelations mix many directions, and the per-tensor Kalman values disagree between F12 and the harness
  measurement (OSCILLATION_BY_OPTIMIZER.md; the harness value supersedes F12's, F14). The projection test that would decide it is
  not pursued (decision 2026-10-18): SOAP's basis is re-sorted every 10 steps and the step operator's top directions turn too (top-8 subspace cosine 0.44 after 20 steps, harness smoke), and the per-mode method does not use SOAP's basis or momentum.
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
  (seed 4) of the top-10 subspace; random ~2.5e-5. lr x top eigenvalues 49-68. This is restricted to block 1's parameters (Hessian):
  the block-1 Gauss-Newton restriction gives 62-77, the full operator (all parameters) 164-192 (F14). It is not the top a of the step.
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

**F12. The short-period oscillation at step 24,000: SOAP, Kalman, and SOAP without momentum.** (For SOAP b1 0.98 and per-tensor
Kalman superseded by the harness measurement, OSCILLATION_BY_OPTIMIZER.md, which runs the real optimizer on the run's own data stream;
see F14. The b1 = 0 row has no harness counterpart.) 24k checkpoints, seeds 3 and 4,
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
  lr 4.24e-3 the top a of the full operator is 164-192 (F14; F7's 49-68 is block 1 only). A plain step past its edge cannot converge along those directions; nonlinear
  edge-of-stability dynamics give period-2 flips and period-doubled cycles. So this arm shows only that the linear heavy-ball formula
  does not describe the oscillation; it does not separate the oscillation from the edge of stability. The period is not determined from
  lags 1, 2 and 5 (lags 3-4 were not stored; no single damped cosine fits all three), and lag 5 may be tied to SOAP's 10-step basis
  refresh.
- For SOAP the heavy-ball prediction at the measured top a (164-192, K = 0.02: period 2.2-2.8 steps, F14) requires a strongly negative
  lag 1 and a positive or weakly negative lag 2; measured lag 2 is more negative than lag 1 (in every decile except the lowest of seed 3),
  which fits a period of 3-4 steps. For a single direction the prediction fails for SOAP; a per-mode autocorrelation mixes many
  directions with different a, so this is not yet a test of the top directions themselves (F14).
- No ringing at a mode's own heavy-ball period was found where it is testable, i.e. for predicted periods up to ~700 steps; longer
  predicted periods (lowest deciles) cannot be tested in 950 steps.
- The 12k (F10) and 24k figures use different averages (energy deciles vs a-deciles, uniform vs energy-weighted) and are not compared.

**F13. Without momentum, below and above the edge of stability.** [central-difference J v; to be rechecked with exact products, see the caveat at the top] The targets 0.5/1/1.5/3 were held on an underestimated
top a, so the true top a of each arm was higher by an unmeasured amount (the top eigenvalue of (2/N) J^T J is 7 % low and its next
four 27-50 % low at this checkpoint, CHAT_MESSAGES.md); the arms' ordering is not affected. SOAP step-24,000 checkpoint, seed 3, b1 0, b2 0.95, 1,000 steps,
batch 128, clipping 1.0. The top a (top eigenvalue of lr (2/N) J P J^T, P = SOAP's preconditioner frozen at the time of measurement,
30 Lanczos steps on a fixed 32-sample probe batch) is measured every 20 steps and the lr is rescaled each time (factor clamped to
[0.5, 2]) to hold it at a target of 0.5, 1.0, 1.5 or 3.0. Per mode: the autocorrelation of block 1's gradient in SOAP's basis fixed at the
start, steps 100-1,000 and four 225-step windows, binned in deciles of the per-mode a = lr lambda / sqrt(v) at the median lr
(`$SCRATCH/kx_tests/ring_lr.py`, `$SCRATCH/swin_ringlr/ringlr_t*.log`, `.json`; job 59966969). At the training lr 4.24e-3 the top a is
182 here and 192 in F14 (seed 3, different 32-sample probe batches). Data: ring_test's fixed 16-chunk cache, fp32 (see F14 on how this
differs from the training harness).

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
- The per-mode a has decile medians below 7e-3 in every arm, and the flip is the same in the lowest decile (median 1.6e-4) as in the
  highest, so it reaches modes whose own a is tiny. The largest single per-mode a was not recorded in this run; at the checkpoint
  state at the training lr it is 41-67 (head.weight), against a top a of 164-192 (F14). So "every mode is below 2 on its own" is **not**
  shown; what is shown is that the flip appears in modes far below 2.
- **Confound: lr and top a are not separated.** The controller had to lower the lr 20-25x in the three arms below 2 (the top a rises at
  fixed lr there) and raise it 5x in the arm at 3 (the top a falls at fixed lr there), so the median lrs differ ~190x across the threshold.
  Within the arm at 3 the lr ranges 7e-5 to 5e-4 with the same autocorrelation. A fixed-lr bracket is needed to separate them.
- The pattern differs from the training-lr arm (F12, top a 164-192: lag 1 ~0, lag 2 ~ -0.25, lag 5 ~ +0.10). Near the threshold the
  oscillation is the period-2 flip; far past it it is not. This run does not say what sets the period far past the threshold.
- One seed, one run per arm.

**F14. Where each optimizer's top directions sit (reconciliation of the "top a" numbers).** [central-difference J v; to be rechecked with exact products, see the caveat at the top] **The statement
"the momentum arms are below their edge" is not settled for SOAP:** at 0.83-0.97 of its edge, an underestimate of 7 % or more puts
seed 3 at or past it. The Kalman arms (0.39-0.64) stay below unless the underestimate exceeds ~55 %. Step-24,000 checkpoints, seeds 3 / 4, nothing
trained: top eigenvalue of lr (2/N) J P J^T, P = SOAP's preconditioner in the checkpoint state, 32-sample probe batch, Lanczos
(`$SCRATCH/kx_tests/recon_a.py`, `recon_a_s{3,4}.json`). Lanczos 30 and 60 steps agree to 6 digits; the eps damping of F7
(1e-3 x median sqrt v) changes it by < 0.1 %.

| Checkpoint (lr) | top a, all parameters | block 1 only | largest per-mode a in SOAP's basis (where) | 99.99 % per-mode a | b of the tensors | edge 2(1+b)/(1-b) | top a / edge | predicted period of the top |
|---|---|---|---|---|---|---|---|---|
| SOAP (4.24e-3) | 192 / 164 | 77 / 62 | 67 / 41 (head.weight) | 8.3 / 7.6 | 0.98 | 198 | 0.97 / 0.83 | 2.2 / 2.8 steps |
| per-tensor Kalman (2.1e-3) | 509 / 483 | 221 / 193 | 37 / 30 (blocks.3.mlp.fc1) | 9.5 / 8.9 | median 0.995, min 0.78-0.79 | 798 at 0.995 | 0.64 / 0.60 at 0.995 | 3.4 / 3.5 steps at 0.995 |
| per-mode Kalman v4 (2.1e-3) | 359 / 309 | 143 / 114 | 124 / 147 (head.weight) | 9.0 / 9.1 | 0.995 (every tensor gain at the floor) | 798 | 0.45 / 0.39 | 4.3 / 4.7 steps |

- These replace the unsourced values in earlier text ("a ~ 190", "~ 580", "~ 354 from a 40-step smoke"). F7's 49-68 is a block-1
  restriction, not the step's top a. Probe-batch spread: 182 (F13) against 192 (here) for SOAP seed 3.
- **As measured, the momentum arms are below their linear edge of stability**, SOAP closest (0.83-0.97; not settled, see above). In the linear model their top directions
  are stable and underdamped: they ring with the periods in the table and decay by sqrt(b) per step (0.990 for SOAP, 0.9975 for b =
  0.995). For per-tensor Kalman the edge is not one number: the tensors' b range from 0.78 to 0.995. Per-mode Kalman's own per-mode
  gains (b 0.984-0.995, OSCILLATION_BY_OPTIMIZER.md) are not in this calculation.
- **Per-mode a in SOAP's basis is not small everywhere**: the largest is 30-147 and the 99.99th percentile 7.6-9.5. The diagonal does not
  bound the top (top / largest diagonal 2.1-16), so SOAP's basis does not diagonalise the step operator; the per-mode a of F12, F13 and
  OSCILLATION_BY_OPTIMIZER.md is a diagonal entry, not an eigenvalue.
- **F12 against the harness measurement (OSCILLATION_BY_OPTIMIZER.md): three differences identified, none yet tested.** (1) Data:
  ring_test.py (F12, F13) draws every batch from one fixed cache of 16 chunks for the whole run; the harness draws from a 16-chunk buffer
  that replaces one chunk every 8 steps (1024 / batch 128), so its data turns over ~7 times in 950 steps. (2) Precision: ring_test.py runs
  fp32 matmuls; the harness default is TF32 (`--tf32 1`). (3) Kalman: ring_test.py freezes each tensor's gain at its checkpoint value;
  the harness adapts them (block 1's stay at the floor; the others may move). The per-mode statistic is computed by the same code in
  both. Which difference causes the lag-1 disagreement (per-tensor Kalman -0.16 to -0.28 in F12 against -0.05 to +0.01) is not
  established and will not be rerun (decision 2026-10-18): the harness value is the one to cite, F12's SOAP and Kalman rows are
  superseded.

## What these facts rule out

- "The per-step gradient of a mode is mostly noise": wrong. Independent batch noise is 6-29 % of V(1) at batch 128 (F4).
- "A larger batch would make per-mode statistics easy": wrong. Beyond B = 256 the fluctuation no longer falls (F3); the basis rotates
  as much at batch 512 (F8).
- "Per-mode gains need many samples to beat their noise" ("17-46 samples", the fork, 2026-10-17): it compared a per-mode mean with
  batch noise only, and F9 finds no detectable persistent mean in a fixed frame.
- "The fluctuation is batch noise propagated through the optimizer": wrong as the whole explanation (F3, F4); a propagated part is
  present at the smooth end (F4).
- "The fluctuation is the top directions' heavy-ball momentum oscillation, at the period of the linear formula" (this note's F10,
  earlier revision): not supported as measured per mode (F12). The momentum arms are below their linear edge (F14), so the top
  directions' underdamped ringing is not ruled out either: a per-mode autocorrelation mixes many directions, and the direct test (the
  autocorrelation of the gradient projected on the top eigenvectors) was not pursued (decision 2026-10-18): SOAP's basis is re-sorted every 10 steps and the step operator's top directions turn too (top-8 subspace cosine 0.44 after 20 steps, harness smoke), and the per-mode method does not use SOAP's basis or momentum.

## Open

- **Origin of the short-period oscillation.** Without momentum it is absent with the top a held below 2 and present (period 2) near 3
  (F13), but those arms' lrs differ ~190x. To separate lr from the top a: fixed-lr b1 = 0 arms bracketing the threshold (no controller),
  recording the top a they settle to. With momentum the arms are below their edge (F14); whether their oscillation is the top
  directions' underdamped ringing is left open: the projection test and the F12-vs-harness reruns were not pursued (decision 2026-10-18): SOAP's basis is re-sorted every 10 steps and the step operator's top directions turn too (top-8 subspace cosine 0.44 after 20 steps, harness smoke), and the per-mode method does not use SOAP's basis or momentum.
- The F2-F5 measurements on the per-tensor Kalman checkpoints.
- Where the fluctuation outside the top-10 subspace lies: F7 covers only the top-10 subspace (28-42 % of V(1), target block), of which
  29-41 % is outside the top 20 curvature eigenvectors.
- How much of the loss decrease comes from steps along fixed modes versus from the frame turning (proposed by the fork; F9 implies
  little of it comes from fixed modes).
