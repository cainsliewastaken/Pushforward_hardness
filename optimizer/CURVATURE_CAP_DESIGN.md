# Per mode, can the stiff-end oscillation be removed? (design for review, 2026-10-18, revision 4)

Status: design only. Nothing built or run. Swin only (2D turbulence).

## 0. Why this experiment (the user's goal, 2026-10-18)

The aim is to model training as well as possible. That needs a better per-mode model of the training kernel, or an approximation of it,
and that in turn needs a model of the bulk (the soft end of the spectrum). As things stand the bulk is too jittery to model: the
oscillation of the stiff modes at the edge of stability makes it change too quickly. So the question is whether training can be run so
that, **per mode, the stiff modes do not oscillate**, and whether the bulk then becomes slow and predictable. This is not an optimizer
comparison; no SOAP baseline is needed.

Measured so far (tuned SOAP, full-size Swin, 2026-10-17/18): the top eigenvalue of the linearised step settles at an equilibrium (about
190) and returns there after a learning-rate change; damping the step along the top directions moved the equilibrium (to about 300) but did
not remove the oscillation; most of the bulk's step-to-step fluctuation is deterministic (66-82% survives a frozen batch) and lies largely
along the top curvature directions (59-72%).

## 1. Questions

1. With each mode's step set by its own curvature, eta_k = c / lambda_k, so that every mode has the same a_k = eta_k x lambda_k = c whatever
   lambda_k does: does the stiff-end oscillation stop, per mode, or does sharpening push the modes back to an edge anyway?

   Why c, from the plain step's per-mode map x -> (1 - a) x: a < 1 decays without sign changes; a = 1 is the Newton step (solved in one
   step); 1 < a < 2 decays but flips sign every step (the oscillation, although stable); a = 2 (the edge-of-stability bound, eta = 2 / lambda)
   flips sign without decaying, which is the sustained bounce measured on SOAP; a > 2 grows. So the bound 2 / lambda is the edge of
   instability, and the edge of oscillation is 1 / lambda: **c = 1** is the fastest step with no oscillation; **c = 1.9** is the control that
   should still oscillate (decaying, alternating), confirming the oscillation sits where the per-mode map says.
2. If it stops: does the bulk's jitter fall, and does the bulk become predictable (its gradient change explained by a linear model of the
   kernel over a useful horizon)?
3. Does it need the exact curvature basis, or does KronQ's cheap probe basis do the same?

## 2. Model, data, schedule

- Small Swin: `SW.build(embed_dim=32, depth=2, head_dim=16, patch_size=4, window_size=8, img=64)`, about 28k parameters (two blocks, so
  cross-layer coupling exists).
- 2D turbulence (`full_index.h5`, pairs 20000-420000, lead 10), frames average-pooled 256 -> 64, normalised as in the harness.
- From scratch, 5,000 steps, WSD (warmup 100, last 20% decayed to 0), batch 64, seeds 1 and 2.

## 3. Bases

- **Exact:** the full-network Gauss-Newton matrix G = (2/N_C) J_C^T J_C on a fixed curvature batch C (64 pairs), built column by column
  (jvp then vjp, `torch.func`), eigendecomposed; modes u_k with exact lambda_k. Rebuilt every R = 100 steps. First and second moments are
  carried to the new basis by overlaps (m_new = O^T m_old, v_new = (O^2)^T v_old).
- **Probe (scalable):** KronQ's per-layer Kronecker basis from the random-sign Gauss-Newton probe (`kronq_lm.py`, probe='fisher'), with
  lambda_ij = s_i a_j x lam_scale; one extra backward on one micro-batch per statistics step.

## 4. Arms (training)

| Arm | Basis | Step for mode k |
|---|---|---|
| E0 | exact | Adam: lr x m_k / (sqrt(v_k) + eps) (control; b1 0.98) |
| E1 | exact | c x w_k x g_k / lambda_k with c = 1 (no flip) |
| E2 | exact | the same with c = 1.9 (near the bound: decays, alternates) |
| P0 | probe | Adam in KronQ's basis (control; b1 0.98) |
| P1 | probe | as E1 with lambda_ij = s_i a_j x lam_scale, c = 1 |

- **No momentum in E1, E2, P1:** g_k is the mode's minibatch gradient coordinate. Momentum changes the per-mode map (EMA momentum is stable
  up to (1 - b) a < 2 (1 + b) and stops flipping over a different range), so c would no longer mean what section 1 says.
- **No learning rate in E1, E2, P1:** c and lambda_k set the step.
- **Noise at the soft end:** for small lambda_k, c / lambda_k is large and would amplify batch noise. Each mode's step carries the Wiener
  factor w_k = gbar_k^2 / (gbar_k^2 + R_k), with gbar_k an EMA (b = 0.9) of the mode's gradient and R_k its batch-noise variance (EMA of the
  split-batch difference). It shrinks a mode's step to the part that is signal, mode by mode, with no tuned constant. A mode whose gradient is
  pure noise does not move.
- **Weight decay** 0.01 for every arm; **gradient clipping** only in E0 and P0 (clip 1.0 as the harness): clipping rescales every mode and
  would change the per-mode map in E1, E2 and P1. A divergence guard stops a run whose validation loss exceeds 10x its start.
- E0 / P0: one learning rate, chosen in a short pilot so that they show the edge-of-stability equilibrium (the regime of interest).

## 5. Measurements (every run, all arms)

Reporting basis: the exact Gauss-Newton eigenbasis at each rebuild (also built for the probe arms, every 100 steps, so all arms are seen in
the same exact modes). Everything is reported as a function of lambda_k (continuous; deciles only for display).

1. **Oscillation per mode:** lag-1 correlation of each mode's gradient coordinate over each 100-step window (basis fixed in the window). Question 1.
2. **Sharpening:** the full spectrum of a_k at every rebuild, the top lambda and the top a. Does lambda_k keep rising under the cap?
3. **Bulk jitter:** V(1) / 2R_B per mode (step-to-step gradient change over twice the batch noise, R_B from the split-batch difference). Question 2.
4. **Bulk predictability:** in each window, the same-batch gradient change g(W_t+D, batch t) - g(W_t, batch t) for D = 1, 5, 20, against the
   linear prediction G Delta-w (exact G at the window start, Delta-w the accumulated step): explained share per mode. A predictable bulk is
   one whose change the linear kernel model explains over the horizon D. Question 2.
5. **Frozen-batch check** at steps 2500 and 4500: 100 steps on one fixed batch; how much of the bulk jitter remains without batch noise.
6. Validation loss and train loss every 250 steps (context only).

## 6. What the outcomes decide

- **E1 has no oscillating modes (lag-1 correlation >= 0 everywhere), E2 oscillates at the stiff end, and in E1 the bulk calms down and becomes
  predictable:** the stiff-end oscillation is what makes the bulk unmodellable, and a curvature-set step per mode removes it. P1 then says
  whether the cheap basis is enough.
- **E1 has no oscillating modes but the bulk stays jittery:** the bulk's jitter has another cause; the stiff end is not the obstacle.
- **E1 still oscillates although a_k = 1:** the oscillation is not the plain per-mode instability (e.g. the basis or lambda_k goes stale between
  rebuilds, or the dynamics are not diagonal in the exact basis); measurement 2 shows which.
- **E1 works but P1 does not:** the oscillating directions are not KronQ's modes; a scalable version needs a basis closer to the exact one.

## 7. Cost (estimate)

- Exact rebuild about 1-2 min on a compute node (login timing 2.0 ms per column at 15.8k parameters on a busy shared GPU), 50 rebuilds per
  run: about 1-1.5 h for E0 and E1; the probe arms also need the reporting rebuilds, so about the same. The training itself is seconds.
- 5 arms x 2 seeds = 10 runs, on 3 nodes in parallel (one run per GPU), or 2 nodes in two waves: about 1.5-3 h, about 3-4 node-hours on m5326.
- Cheaper option if needed: R = 200 (25 rebuilds, about half the cost).
- Code: one script, `optimizer/curvcap.py`, checked arm by arm on the login GPU before any job.
