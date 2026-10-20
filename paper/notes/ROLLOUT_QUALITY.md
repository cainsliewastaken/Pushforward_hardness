# What makes the emulator better: the one-step error on the dynamics-amplified scales, not the held rough error (2026-10-19)

The check proposed in LIT_FEATURE_LEARNING.md 4.1, run on 36 stored checkpoints. The solver's tangent linear operator is used ONCE, offline,
as the yardstick for "better" (never in training); every quantity proposed for use in an optimizer is computed from the network and the
data alone. Code `optimizer/jac_align.py`; raw `$SCRATCH/kx_tests/jac/jac_align16.json` (16 starts; the 4-start run `jac_align.json` agrees).

## 1. Setup
- Checkpoints: SOAP, per-tensor Kalman, per-mode Kalman v4; seeds 3 / 4 / 5; steps 6k / 12k / 18k / 24k (36).
- Truth: the torch reimplementation of py2d (multistep/turb2d/solver.py) at the data's parameters (N 256, Re 1000, forcing k 4, drag 0.1,
  beta 20, h 1e-4, emulator step 0.1); it reproduces the stored increments to 3e-4 .. 1.9e-3 (relative) on the 16 starts. J_Phi v by
  central differences in float64 along 4 white and 4 band-limited unit directions (wavenumber bands 1-4, 4-16, 16-48, 48-128) at 16
  validation fields (frames 420,256 + 2,000 j).
- Network: F(omega) = omega + TS YSC net((omega - TM) / TS); increment tangent inc_F(v) = YSC jvp(net, x, v) (fp32, TF32 off); compared with
  inc_Phi(v) = J_Phi v - v by relative error and cosine per direction.
- Rollout: 20 autoregressive steps from the same 16 starts, NMSE against the stored trajectory (the harness's normalisation).
- Roughness quantities (no solver): the one-step residual on the 16 start fields, its held share (Krylov-slow part at gamma = 0.2, Lanczos
  32 from the residual, LIFT_STEP 11), the **fast residual energy** (1 - held share) ||r||^2 / N, and the residual's energy by wavenumber band.

## 2. The dynamics amplify large scales and damp fine ones (truth, 16 starts)
||J_Phi v|| / ||v||: band 1-4: 2.23 (2.08-2.50); 4-16: 1.03; 16-48: 0.86; 48-128: 0.44; white noise 0.48. A one-step error at wavenumbers
below ~16 grows under the true dynamics; an error above ~16 decays by half or more per step.

## 3. Every network is right at the amplified scales and wrong at the damped ones
Relative error of the increment tangent, mean over starts (range over all 36 checkpoints): band 1-4: 0.26-0.34; 4-16: 0.12-0.17
(cosine 0.99); 16-48: 0.56-0.66; 48-128: 1.13-1.34 (worse than predicting no response). The networks AMPLIFY fine-scale perturbations,
||J_F v|| / ||v|| = 1.17-1.40 at band 48-128 against the truth's 0.44, Kalman most (1.33-1.40; its kernel top is 1,400-2,300 against
SOAP's 200). Over training the large- and mid-scale errors fall slowly (0.335 -> 0.30, 0.160 -> 0.129 from 6k to 24k); the fine-scale
error does not (1.21 at every step).

## 4. What predicts rollout error (log-log, 36 checkpoints; h = horizon in emulator steps)

| quantity | corr. with h1 | h5 | h10 | h20 | R^2 of log h10 |
|---|---|---|---|---|---|
| validation loss (256 pairs) | 0.995 | 0.852 | 0.846 | 0.792 | 0.72 |
| residual energy on the starts | 1.000 | 0.876 | 0.869 | 0.818 | - |
| **fast residual energy (1 - held) ||r||^2** | 0.844 | **0.977** | **0.951** | **0.915** | **0.90** |
| held energy (held share x ||r||^2) | 0.850 | 0.513 | 0.525 | 0.482 | - |
| residual energy in bands 1-16 | 0.849 | 0.987 | 0.960 | 0.923 | 0.92 |
| residual energy in bands 16+ | 0.949 | 0.686 | 0.693 | 0.644 | - |
| Jacobian error, bands 1-4 / 4-16 / 16-48 | 0.85 / 0.81 / 0.80 | 0.50 / 0.46 / 0.54 | 0.51 / 0.46 / 0.55 | 0.47 / 0.42 / 0.52 | - |
| Jacobian error, band 48+ (and the network's amplification there) | -0.51 | -0.27 | -0.29 | -0.30 | - |

Within each seed (12 checkpoints), correlation with h10: validation loss 0.92 / 0.64 / 0.92; fast energy 0.89 / 0.86 / 0.92; bands 1-16
energy 0.93 / 0.90 / 0.91; held share alone 0.24 / -0.20 / 0.35.

- **The one-step error on the scales the dynamics amplify predicts the rollout error; the held rough error does not.** The fast residual
  energy, a quantity of the paper's roughness theory (the residual's energy outside its Krylov-slow part), explains 90 % of the variance of
  the 10-step rollout error against 72 % for the validation loss, and 0.98 correlation at 5 steps against 0.85. Its Fourier counterpart
  (energy below wavenumber 16) does the same (R^2 0.92), which says that the kernel's fast directions are the large scales here. The held
  part, 45-80 % of the one-step loss, is forgotten by the dynamics (damped 0.44-0.86 per step) and its energy correlates with rollout only
  through the total.
- **Jacobian fidelity at the damped scales is irrelevant to rollout, and negatively correlated with it across these checkpoints:** the
  Kalman networks have the worst fine-scale response (they amplify what the truth damps by 3x) and the best rollout, because they fit the
  amplified scales best (fast energy 4.2e-4 against SOAP's 4.6e-4 and v4's 5.8e-4 on seed 3).
- **At 24k, per seed:** fast energy orders the optimizers' rollouts within every seed (s3: kal 4.2e-4 -> h10 0.014, soap 4.6e-4 -> 0.024,
  v4 5.8e-4 -> 0.019; s4: kal 1.45e-3 -> 0.069, v4 1.51e-3 -> 0.061, soap 1.14e-3 -> 0.045; s5: kal 7.4e-4 -> 0.029, soap 8.0e-4 -> 0.037,
  v4 8.5e-4 -> 0.031), up to the seed-4 inversion of kal and v4 (0.069 vs 0.061 at 1.45e-3 vs 1.51e-3), inside the noise of 16 starts.

## 5. Reading in the theory's terms
- The held rough error (Part I's floor, the Krylov-slow part of the residual under the current kernel) is, for this emulator, the part of
  the one-step error that the dynamics damp. What the rollout amplifies is the residual on the kernel's fast directions, which the network
  can fit and which the edge-of-stability bounce leaves partly unfit. This is why removing the bounce (the exact top, 17.23; the Kalman
  momentum, KALMAN_PLAN 2) buys more on rollout than on validation: the Kalman arm's rollout gain was 25 % against 8 % on validation.
- Cor. 24a (the full-set residual moves by the cross kernel K_full,B g_B) and the moving-frame identity say where a stable fitter's
  one-step error sits: in the held part. The rollout then forgets it. An optimizer that fits the fast part cleanly at every step is better
  for rollout at equal validation loss, and the fast residual energy is the quantity to minimise, computable on the training batch with a
  few Krylov products (the Lanczos from the residual that lift_probe / lift_rate already run), no solver, no Fourier bands.
- The fine-scale response (the network amplifies what the truth damps) is a stability property of the emulator that none of these
  optimizers controls and that validation loss does not see; it did not limit the 20-step rollouts here, but it is the mechanism that would
  limit longer ones (the predecessor paper's error amplification). It is a property of the architecture's rough-scale behaviour, and the
  place where "roughness" in the paper's sense and rollout stability meet.

## 6. Caveats
Three seeds, 16 starts, horizons to 20 steps; one architecture and one data set. "Kernel-fast = large scale" is measured, not derived. The
Krylov-slow part at one absolute gamma is a coarse split; a graded version (the residual's spectral measure against rollout growth rates per
kernel eigenvalue band) is the next refinement. The validation loss here is on 256 pairs of the test region and differs from the harness's.

## 7. The older runs that logged rollouts (user: "we have already run something similar"; checked 2026-10-19)
Twenty finished 15k WSD arms at basis 0.99 logged rollouts (16 starts, 20 steps): SOAP (soap99_15), per-tensor Kalman, pm5 factored and
v4 + transport (swin_full15), the edge-cap arms (edgecap15, kvcap15). Across them, log rollout against log final validation correlates
0.85 at 5 steps, 0.45 at 10, 0.17 at 20; the validation range is 1.25x, the h10 range 1.5x, the h20 range 2.1x. Per seed, the Kalman arms'
gains over SOAP: v4 + transport val -12 / -13 / -7 %, h5 -7 / -20 / -8 %, h10 -3 / -21 / +6 %, h20 +10 / -45 / +31 %; per-tensor Kalman
val -9 / -10 / +3 %, h10 +2 / +2 / +26 %. (KALMAN_PLAN 2's -25 % rollout gain was a different protocol, batch 128 at basis 0.95, two seeds.)
- At 5 steps the rollout gain is the validation gain; at 10-20 steps the differences between finished arms (10 % in validation) are inside
  the rollout noise of 16 starts and the seed spread (SOAP's own h20 spans 3.6e-2 .. 5.6e-2 across seeds). These runs neither confirm nor
  refute "less bounce -> better rollout": the effect, if present, is below what 16 starts and 3 seeds resolve at these validation differences.
- Section 4's regression had its power from a 2-3x range of fast energy over training time and seeds, not from finished-arm differences of
  10 %. A rollout comparison between finished optimizers that differ by a few percent in validation needs the fast residual energy measured
  on their final weights (none of these runs saved them) and a rollout evaluation of several hundred starts, which is cheap (20 forward
  passes per start) and should be the harness default for any future comparison. The proposed SOAP vs exact-top rerun is only worth running
  with saved final states, >= 256 rollout starts and three seeds.

## 8. The controlled pair rerun with the quality metrics: SOAP vs the exact top (2026-10-19; job 60023781, 15 min; `$SCRATCH/ctrl2`)
The 17.23 protocol (SOAP's settings, the same 1,000-step cooldown from SOAP 24k, seeds 3 / 4; hybrid = exact top refreshed every 50 steps,
SOAP on the deflated gradient), with 256 rollout starts and the final states saved; the finals and the two 24k starting points then scored
by `jac_align.py` on its 16 validation starts (fast residual energy = (1 - held share) x residual energy per output on those fields).

| arm | harness val (512) | harness rollout h5 / h10 / h20 (256 starts) | scoring: val (256) | held share | fast residual energy | rollout h10 (16 starts) | top of K |
|---|---|---|---|---|---|---|---|
| SOAP 24k start, s3 | 2.57e-3 | - | 2.571e-3 | 0.792 | 4.55e-4 | 2.39e-2 | 194 |
| SOAP final, s3 | 1.713e-3 | 3.51e-3 / 7.97e-3 / 2.82e-2 | 1.553e-3 | 0.912 | 1.12e-4 | 7.71e-3 | 222 |
| exact top final, s3 | 1.745e-3 | 3.76e-3 / 9.14e-3 / 3.85e-2 | 1.583e-3 | 0.905 | 1.25e-4 | 8.57e-3 | 342 |
| SOAP 24k start, s4 | 3.37e-3 | - | 3.375e-3 | 0.611 | 1.14e-3 | 4.46e-2 | 200 |
| SOAP final, s4 | 1.806e-3 | 3.98e-3 / 9.50e-3 / 3.83e-2 | 2.627e-3 | 0.545 | 1.05e-3 | 4.37e-2 | 237 |
| exact top final, s4 | 1.899e-3 | 4.46e-3 / 1.07e-2 / 4.32e-2 | 2.728e-3 | 0.552 | 1.06e-3 | 4.29e-2 | 365 |

- **The exact top does not win on rollout.** With 256 starts the hybrid is 7 / 15 / 37 % (s3) and 12 / 13 / 13 % (s4) worse than SOAP at
  5 / 10 / 20 steps, and 2 / 5 % worse on validation (at refresh 50 the 17.23 lead of ~1 % is gone). Its fast residual energy is 11 % (s3)
  and 1 % (s4) above SOAP's: the exact top did not leave a cleaner fast part at the end of the cooldown. The cooldown removes the bounce
  for SOAP by itself, and the hybrid's stale top (refresh 50) kicks the fast part instead. The per-mode line stays closed, now on both metrics.
- **The fast residual energy predicted the rollouts across the cooldown, where the validation loss did not.** Seed 3: the cooldown cut
  the fast energy 4.1x (4.55e-4 -> 1.12e-4) and the 10-step rollout error 3.1x (2.39e-2 -> 7.71e-3) while validation fell 1.65x. Seed 4:
  validation fell 1.28x but the fast energy only 1.09x (1.14e-3 -> 1.05e-3), and the 10-step rollout error moved 2 % (4.46e-2 -> 4.37e-2):
  the whole validation gain of seed 4's cooldown sat in the held part, which the dynamics forget, and its rollout did not improve. Across
  the four finals and two starts the ordering of the 10-step rollout follows the fast energy exactly (1.12 < 1.25 < 4.55 x 1e-4 ...
  1.05 < 1.06 < 1.14 x 1e-3), and the harness's 256-start rollouts agree with the 16-start scoring to within 15 %.
- **A side effect worth recording:** taking the top exactly raises the kernel's top eigenvalue by 50 % over the cooldown (342 / 365 against
  SOAP's 222 / 237 from 194 / 200): the bounce is also the top's self-stabilisation (THEORY Thm 55), and removing it lets the top sharpen.
  The hybrid's fine-scale Jacobian error is correspondingly a little worse (1.24 / 1.31 against 1.21 / 1.29).
- Seed 4's finals score 2.6-2.7e-3 on the 256 test-region pairs against the harness's 1.8-1.9e-3 on its own 512: the two sets differ;
  the comparisons above are within one set.

Consequence. The quality metric holds up on a controlled pair and on the two cooldowns, and it says the exact top is not the way to a
cleaner fast part. What lowers the fast residual energy at the end of training is, so far, only the cooldown itself, and by an amount
that differs 4x between seeds for the same schedule; finding what makes seed 4's cooldown leave its fast part unfit (its residual has 2-3x
more energy at wavenumbers 1-16 at every checkpoint, ROLLOUT_QUALITY 4) is the first question for a better emulator.
