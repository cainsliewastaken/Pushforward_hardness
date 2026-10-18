# What the per-mode gradient fluctuation is: baseline facts (2026-10-18)

Status: measured facts with their sources, for the Swin on 2D turbulence. Every number below was re-read from the raw output files
on 2026-10-18. Where a claim made earlier in a chat contradicts these facts, it is listed at the end as withdrawn.

**Summary.** The step-to-step fluctuation of the gradient, mode by mode in SOAP's basis, is mostly **deterministic, oscillatory
dynamics**, not sampling noise. Batch noise exists and behaves exactly as 1/B, but it is the minority part. The deterministic part
does not fall with batch size, survives with the batch frozen, is weakly oscillatory (negative lag-1), shows no slow drift over 500
steps, and is concentrated in a few persistent directions that lie largely along the top curvature eigenvectors (the smooth end). In a
fixed frame no mode has a measurable persistent mean gradient over 80-1,000 steps.

## Setup common to F1-F8

- Checkpoint: tuned SOAP (lr 4.24e-3, beta1 0.98), constant-lr stable phase, step 24,000 (`$SCRATCH/swin_long24/state/L_soap_s{3,4}`),
  seeds 3 and 4. Continued with SOAP from the checkpoint.
- Per block weight matrix (24 matrices, 3.1M weights), coordinates in the checkpoint's **fixed** SOAP basis. "Bins" are deciles of
  SOAP's eigenvalue product, used only to report a continuous quantity (bin 1 = rough end, bin 10 = smooth end).
- R_B = per-mode batch-noise variance at batch B, measured at fixed weights by resampling batches. V(D) = mean over t of
  (g_{t+D} - g_t)^2. For pure independent batch noise around a fixed mean, V(D) = 2 R_B at every D.
- Script `$SCRATCH/kx_tests/verify.py` (docstring defines T1-T6); results `$SCRATCH/swin_spec/verify_s3.json`, `verify_s4.json`
  (the job's stdout is in the Swin chat's transcript; `$SCRATCH/swin_verify/verify_s*.log` hold only the first lines).

## Facts

**F1. Batch noise exists and scales exactly as 1/B.** m x var(mean of m batch-64 gradients) / var_64 = 1.00 in every bin for
B = 128, 256, 512, 1024, both seeds (T1). Independent confirmation at 1-2 %: `$SCRATCH/kx_tests/bulk_run/out.log`.

**F2. The step-to-step fluctuation is several times larger than batch noise.** V(1) / 2R_B (T2, 300 steps):

| Batch | bin 1 | bin 5 | bin 9 | bin 10 | seed |
|---|---|---|---|---|---|
| 64 | 4.28 | 4.20 | 5.60 | 12.22 | 3 |
| 64 | 3.47 | 3.62 | 5.06 | 10.79 | 4 |
| 128 | 3.86 | 3.87 | 6.78 | 16.20 | 3 |
| 128 | 3.45 | 3.67 | 6.39 | 14.81 | 4 |

**F3. It does not fall with batch size.** V(1) / 2R_B grows about in proportion to B (seed 3, bin 1: 4.28, 5.60, 10.27, 19.55 at
B = 64, 256, 512, 1024; seed 4: 3.47, 4.94, 9.13, 17.21). Since R_B falls as 1/B (F1), V(1) itself stays roughly constant: the
fluctuation is not sampling noise. A larger batch does not remove it.

**F4. It survives with the batch frozen.** The same batch of 128 at every step (no batch noise at all): V(1)_frozen / V(1)_normal =
0.66 (bin 1) to 0.78 (bin 10), seed 3; 0.69 to 0.82, seed 4 (T2). Two thirds to four fifths of the fluctuation is deterministic.

**F5. The deterministic part oscillates weakly.** Lag-1 autocorrelation of g with the batch frozen: -0.12 (bin 1) to -0.18 (bin 10),
seed 3; -0.06 to -0.12, seed 4 (T2). (A 40-step smoke run gave -0.01 to -0.05.)

**F6. No slow drift.** V(D) / 2R_128 is flat from D = 5 to D = 500 (1,200 steps; seed 3 bin 1: 5.94, 5.92, 5.65, 5.68, 5.62,
5.68, 5.60 at D = 5, 10, 20, 50, 100, 200, 500; seed 4 likewise) (T3). Over 500 steps a mode's gradient does not wander away.

**F7. The fluctuation is low-dimensional, persistent, and lies along the top curvature directions.**
- The top 10 principal directions of the lag-1 differences remove 28-42 % (seed 3) / 28-39 % (seed 4) of held-out V(1) across the
  bins; a random 10-dimensional subspace removes 0.00 (T5).
- The top-10 subspace overlaps itself 500 steps later by 0.62 (seed 3) / 0.54 (seed 4); random ~1e-5.
- The top 20 curvature eigenvectors (Lanczos, preconditioned, 85-88 Hessian-vector products) capture 0.72 (seed 3) / 0.59 (seed 4)
  of the top-10 fluctuation subspace; random ~2.5e-5. lr x top eigenvalues 50-68.
- The participation ratio of the fluctuation falls over training (target block, checkpoints 6k / 12k / 18k / 24k: 3.8, 3.1, 2.6,
  2.7 seed 3; 4.7, 4.3, 3.0, 2.9 seed 4) (T6): it concentrates as training proceeds.

**F8. SOAP's single basis vectors rotate; its leading subspace does not.** After 10 steps, 1 - best overlap = 0.74 for single
vectors, 0.02-0.03 for the leading 16-dimensional subspace; after 100 steps 0.79 and 0.12-0.16. Rotation correlates with 1 / relative
eigenvalue gap (Spearman +0.32 to +0.39). Batch 512 rotates as much as batch 128 (T4). The rotation is not driven by batch noise.

**F9. In a fixed frame there is no persistent per-mode mean gradient.** Same checkpoints, SOAP basis fixed at step 24,000, all 24
block matrices, curvature lambda from 32 random output probes (`$SCRATCH/kx_tests/vsgd_measure.py`, `$SCRATCH/swin_vsgd/vsgd_*.log`,
`vsgd_s*_*.json`). Raw share mean(g)^2 / mean(g^2), seed 3, bin 1 -> bin 10:
  80 steps 0.0030 -> 0.0005 (independent zero-mean samples would give ~0.0057); 250 steps 0.0005 -> 0.0000 (floor ~0.0018);
  1,000 steps 0.0001 -> 0.0000 (floor ~0.0005). Noise-corrected signal share 0.0000 in every bin at every window.
  The share sits below the zero-mean floor and falls faster than 1/N: each mode's summed gradient stays bounded. SOAP's per-mode
  eta.lambda = lr lambda / sqrt(v) runs from 0.0016 (bin 1) to 0.10 (bin 10): far below any stability limit except for the extreme top
  directions.
  **Correction (2026-10-18):** an earlier reading of this fact, "each mode moves back and forth around its own minimum", is withdrawn.
  With eta.lambda << 1 a mode cannot oscillate in its own well (a plain step converges monotonically; heavy-ball ringing at the mode's
  own period was looked for and is absent, F12). The bounded sums come from the short-period oscillation of F10-F12, leaked into every
  mode from the top directions: a negative autocorrelation at lag 1 or 2 cancels adjacent steps (a lag-1 autocorrelation rho shrinks the
  variance of a sum by about 1 + 2 rho).

## Supporting measurement on the Kalman method (different run, different conditions)

Per-tensor Kalman run, seed 3, resumed from step 12,000 for 80 steps (`$SCRATCH/kx_tests/gn12k_d`, analysis
`$SCRATCH/kx_tests/modes/gn_leak.py`, output `gn_leak2.out`). Lag-1 correlation of the Kalman **innovations** (not of g), SOAP basis
fixed at the window start: median +0.05 to +0.2 across the energy range; only 0.2-2.5 % of modes below -0.2. In a random frame the same
innovations give median -0.1 to -0.27 and 14-48 % of modes below -0.2. Not directly comparable with F5 (innovations vs gradients,
Kalman vs SOAP, normal vs frozen batch); the identical SOAP-vs-Kalman comparison is being made in the Swin chat.

**F10. The fluctuation carries a damped oscillation with a period of ~4 steps, in every energy range, at the frequency of the top
directions' momentum oscillation.** Per-tensor Kalman run (gain mostly at its floor 0.005), seed 3, 80 consecutive steps from the
step-12,000 checkpoint, gradient in SOAP's basis fixed at the start (`$SCRATCH/kx_tests/modes/osc_spec.py` on
`$SCRATCH/kx_tests/gn12k_d`). Mode-averaged autocorrelation, lowest and highest energy decile: rho(1) +0.03 to +0.21, rho(2) -0.06 to
-0.51, rho(4) +0.03 to +0.16 (v, proj, fc1, fc2, q); spectral peak at 3.3-4.7 steps (peak / median power 1.4-3.7 in the lowest decile,
5-19 in the highest). Heavy-ball/EMA momentum with gain K on a mode of preconditioned stiffness a rotates by theta per step with
cos theta = (2 - K - K a) / (2 sqrt(1 - K)); at K = 0.005 the measured periods correspond to a ~ 310-490, against the top stiffness of
these Kalman runs measured in the Swin chat (~470-640). One run; the SOAP comparison (predicted period ~2.3 steps at K = 0.02, a ~ 190)
is not yet measured with this script. The SOAP 24k V(D) of F6 has the same signature (V(2) > V(1), flat from D = 5).

**F11. How much of the fluctuation the oscillation carries.** Same 80 steps (`$SCRATCH/kx_tests/modes/osc_share.py`): share of each
mode's gradient variance at periods 2.5-7 steps (Hann taper); a flat (white) spectrum puts 0.53 there, so the oscillation's part is
(share - 0.53) / 0.47. Energy-weighted over each matrix: 0.84 (q), 0.91 (k), 0.96 (v), 0.95 (proj), 0.95 (fc1), 0.94 (fc2), i.e. 66-91 %
of the fluctuation energy is the oscillation. Per mode it falls continuously toward the rough end: median share in the highest-energy
decile 0.68-0.85 (oscillation's part 32-68 %), in the lowest 0.56-0.71 (6-38 %); the remainder there is broadband, consistent with the
18-34 % batch-noise share of F4. One run, one window; the excess-over-flat estimate assumes a white background.

**F12. The short-period oscillation at step 24,000, SOAP and Kalman, and without momentum; no ringing at a mode's own period.**
From the 24k checkpoints, seeds 3 and 4, constant lr, 1,000 steps (first 50 dropped), every mode of block 1's six weight matrices
(786k modes) in SOAP's basis fixed at the start; autocorrelation of the centred gradient series to lag 400, per mode, reported in
deciles of the mode's own a = lr lambda / sqrt(v) (lambda: Gauss-Newton diagonal from 32 random output probes)
(`$SCRATCH/kx_tests/ring_test.py`, `$SCRATCH/swin_ring/ring_*.log`, `ring_*.json`). The three arms ran with these true settings:

| Arm (true settings) | lag-1 autocorrelation, lowest -> highest a | lags 20-200 | ringing at the mode's own heavy-ball period (165-5,000 steps)? |
|---|---|---|---|
| SOAP, b1 0.98, b2 0.95, lr 4.24e-3 | -0.10 -> -0.07 (both seeds, -0.05 to -0.11 in between) | ~0 (+-0.01) | no |
| SOAP + Kalman, each tensor at its own checkpoint gain (b = 1 - K, ~0.995 at the floor), b2 0.95, lr 2.1e-3 | -0.16 -> -0.28, rising with a | ~0 (-0.02 to +0.01) | no |
| SOAP, b1 0 (no momentum), b2 0.95, lr 4.24e-3 | -0.12 to -0.21 in the lowest-a decile, ~0 elsewhere | ~0; lag 5 +0.08 to +0.11 at every a (unexplained; SOAP refreshes its basis every 10 steps) | - |

With F10's formula and the top stiffness of each run (SOAP a ~ 190, K = 0.02: theta ~ 157 deg, period ~ 2.3 steps; Kalman a ~ 580 at
24k, K = 0.005: theta ~ 117 deg, period ~ 3.1 steps) the leaked oscillation predicts a negative lag-1 autocorrelation in both, stronger
for the Kalman run; that is what is measured. At 12k (F10) the Kalman top stiffness is lower (a ~ 310-490), the period ~4 steps, and
lag 1 is positive with lag 2 negative. Removing momentum removes it outside the lowest-a decile. Not measured here: lags 2-4
individually at 24k (only lags 1, 5, 20, 50, 100, 200 were printed).

## What these facts rule out

- "The per-step gradient of a mode is mostly noise": wrong. Batch noise is about 18-34 % of the step-to-step fluctuation (1 - F4);
  the rest is deterministic dynamics.
- "A larger batch would make per-mode statistics easy": wrong for the dominant part (F3, F4, F8). It removes only the batch-noise part.
- "Per-mode gains need many samples to beat their noise" (stated as "17-46 samples" in the fork, from twin dumps, 2026-10-17): the
  number compared a per-mode mean with batch noise only, and F9 shows there is no persistent per-mode mean in a fixed frame to beat. The
  question that number answered was the wrong one.
- "The fluctuation is batch noise propagated through the optimizer" (stated in the Swin chat before F4 was measured): falsified by F4.

## Open

- The same F2-F5 measurements on the per-tensor Kalman checkpoints (in progress in the Swin chat).
- Whether the deterministic fluctuation of F4-F7 is the edge-of-stability oscillation of the top curvature directions seen through
  SOAP's basis, or also intrinsic to the rough end: F7 says 59-72 % of its leading subspace is in the top 20 curvature eigenvectors, so
  at most ~30-40 % of that subspace is elsewhere.
- How much of the loss decrease comes from steps along fixed modes versus from the frame turning (proposed by the fork; F9 implies
  little of it can come from fixed modes).
