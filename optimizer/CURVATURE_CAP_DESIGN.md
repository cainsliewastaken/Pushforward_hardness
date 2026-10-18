# Per mode, can the stiff-end oscillation be removed? (design for review, 2026-10-18, revision 3)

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

1. With each mode's step capped by its own curvature, so that a_k = eta_k x lambda_k <= c < 2 whatever lambda_k does: does the stiff-end
   oscillation stop, per mode, or does sharpening push the modes back to an edge anyway?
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
| E0 | exact | Adam: lr x m_k / (sqrt(v_k) + eps) (control, no cap) |
| E1 | exact | E0 x min(1, c / a_k), a_k = lr x lambda_k / (sqrt(v_k) + eps), c = 1 |
| P0 | probe | Adam in KronQ's basis (control, no cap) |
| P1 | probe | P0 x min(1, c / a_ij), c = 1 |

- One learning rate for all arms, chosen in a short pilot so that E0 / P0 show a stable edge-of-stability equilibrium (the regime of
  interest); the cap only changes modes with a_k > c, so it does not need its own learning rate. c = 1 (a second value, 1.9, only if the
  first is ambiguous).
- b1 0.98, b2 0.95, eps 1e-8, weight decay 0.01, clip 1.0, for every arm.
- Between rebuilds lambda_k is held fixed (exact arms); if the cap goes stale (lambda rising between rebuilds), measurement 2 shows it and
  R is shortened.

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

- **E1 removes the oscillation and the bulk calms down and becomes predictable:** the stiff-end oscillation is what makes the bulk
  unmodellable, and a per-mode curvature cap fixes it. P1 then says whether the cheap basis is enough.
- **E1 removes the oscillation but the bulk stays jittery:** the bulk's jitter has another cause; the stiff end is not the obstacle.
- **E1 cannot stop the oscillation (sharpening defeats the cap even with exact lambda):** per-mode capping is not enough; the oscillation is
  not a plain-step instability of the modes themselves.
- **E1 works but P1 does not:** the oscillating directions are not KronQ's modes; a scalable version needs a basis closer to the exact one.

## 7. Cost (estimate)

- Exact rebuild about 1-2 min on a compute node (login timing 2.0 ms per column at 15.8k parameters on a busy shared GPU), 50 rebuilds per
  run: about 1-1.5 h for E0 and E1; the probe arms also need the reporting rebuilds, so about the same. The training itself is seconds.
- 4 arms x 2 seeds = 8 runs, on 2 nodes in parallel (one run per GPU): about 1.5 h, about 3 node-hours on m5326.
- Cheaper option if needed: R = 200 (25 rebuilds, about half the cost).
- Code: one script, `optimizer/curvcap.py`, checked arm by arm on the login GPU before any job.
