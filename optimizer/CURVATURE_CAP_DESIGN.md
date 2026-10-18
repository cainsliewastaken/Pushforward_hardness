# Per-mode curvature cap: design of a ground-up test (draft for review, 2026-10-18)

Status: design only. Nothing built or run. Swin only (2D turbulence); no other architectures.

## 1. Question

Along the stiff end of the preconditioned training kernel, the modes sit at the edge of stability and oscillate (step-to-step gradient
reversal; THEORY.md section 24). The measurements of 2026-10-17/18 found:

- the top eigenvalue of the linearised step, a = lr x (2/N) x eig(J P J^T), is an equilibrium of the dynamics (about 190 for tuned SOAP
  at lr 4.24e-3; it returns there within 100-200 steps after a learning-rate change);
- damping the step along the top directions raised that equilibrium (about 190 -> 300) instead of removing the oscillation;
- most of the soft-end (bulk) fluctuation is deterministic (66-82% survives a frozen batch) and lies largely along the top curvature
  directions (59-72% of its principal directions inside the top-20 curvature eigenvectors).

**Question:** if every mode of the exact curvature eigenbasis gets its own step, capped so that a_k = eta_k x lambda_k stays below the
stability edge whatever lambda_k does, (i) does the stiff-end oscillation disappear, or does sharpening still bring the modes back to an
edge; (ii) does the soft-end fluctuation fall (the causal test: stiff end damped -> soft end calmer); (iii) does training end better than
tuned SOAP, under the same schedule and tuning effort?

Every quantity needed to answer (i)-(iii) is logged in every run (section 5), so the outcome does not depend on follow-up experiments.

## 2. Model and data

- **Network:** `SW.build(embed_dim=32, depth=2, head_dim=16, patch_size=4, window_size=8, img=64)`: 2 Swin blocks (one shifted), 2 heads,
  about 28k parameters. Two blocks so that cross-layer coupling exists (on the full Swin about 90% of a layer's gradient change came from
  other layers). Depth 1 (15.8k parameters) is the fallback if 28k is too slow.
- **Data:** the same 2D-turbulence HDF5 (`full_index.h5`, pairs 20000-420000, lead 10), each frame **downsampled 256 -> 64 by 4x4 average
  pooling**, inputs and targets normalised as in the harness. *This changes the problem.* It is what makes the exact curvature basis
  affordable; the alternative (keep 256^2 with a scaled-down Swin) is listed in section 8.
- **Schedule:** WSD (warmup 100, stable, linear decay over the last 20% to 0), STEPS = 5000, batch 64. Same for every arm.
- **Seeds:** tuning on seed 1; final comparison on seeds 2, 3, 4 (fresh).

## 3. The exact curvature basis

- **Operator:** the Gauss-Newton matrix of the loss on a fixed curvature batch C (64 pairs, drawn once per seed, separate from training
  batches): G = (2 / N_C) J_C^T J_C, over **all** parameters (no blocking, no Kronecker factorisation). This is the parameter-side form of
  the training kernel K = Psi Psi^T / n (THEORY.md section 10), restricted to the curvature batch.
- **Built every R steps** column by column: J^T (J V) by batched forward-mode (jvp) then reverse-mode (vjp) products (`torch.func`, math
  attention backend). Measured on the login GPU (shared, so an upper bound): 2.0 ms per column at batch 32 for 15.8k parameters, so the full
  28k x 28k matrix in about 60-110 s at batch 64; `eigh` of 28k x 28k about 30-40 s; 3 GiB.
- **Refresh period R = 100 steps** (50 refreshes per run). Between refreshes the basis U is held fixed; lambda_k is not re-estimated
  between refreshes (a choice to keep cost down; see section 8).
- **State transport at a refresh:** per-mode first moment m and second moment v are carried to the new basis by the overlap matrix
  O = U_old^T U_new: m_new = O^T m_old, v_new = (O^2)^T v_old (squared overlaps, as KronQ). No re-sorting.

## 4. Arms

All arms apply their step in the coordinates of the current basis and rotate back. lr and the arm's own constants are tuned by the same
grid (section 6).

| Arm | Basis | Step for mode k | Isolates |
|---|---|---|---|
| A | SOAP (its own, per layer) | SOAP (Adam in SOAP's basis), b1 tuned | baseline |
| B | exact GN eigenbasis | Adam: lr x m_k / (sqrt(v_k) + eps) | the basis alone |
| C | exact GN eigenbasis | min(lr / (sqrt(v_k) + eps), c / lambda_k) x m_k | **per-mode curvature cap**: a_k <= c by construction |
| D | exact GN eigenbasis | lr_D x m_k / (lambda_k + delta) | damped Gauss-Newton (pure second order), reference |
| E | the fork's stable frame (per layer, transported) | as C, with lambda_k from diagonal curvature probes (Hutchinson: E[z (G z)], z random in that frame, EMA over refreshes) | how much of C a scalable estimate keeps |

- c in {1.0, 1.9} (below the plain-step edge 2; the cap is on the plain-step stability, momentum then only widens it).
- Momentum: EMA with b1 tuned per arm (A-E); v: EMA b2 = 0.95; eps 1e-8.
- Weight decay, gradient clipping: as the SOAP harness (0.01 decoupled; clip 1.0) for every arm.

## 5. Measurements (every run)

At every refresh (every R steps), on the curvature batch:

1. **Spectrum of a_k** for all modes: a_k = (effective step multiplier of mode k) x lambda_k, as a histogram on log bins, plus the top 20
   values. Tests (i): in C, max a_k <= c holds by construction; the question is whether lambda_k keeps rising (sharpening) and how fast.
2. **Top eigenvalue lambda_1 and the sum of the top 20** (sharpening trajectory), for every arm including A (for A, lambda in the same exact
   GN basis, so the arms are comparable).
3. **Per-mode oscillation:** lag-1 correlation of each mode's gradient coordinate over the R steps between refreshes (basis fixed in that
   window), reported as a function of lambda_k (continuous; deciles only for display).
4. **Soft-end fluctuation:** V(1) / 2R_B per mode as a function of lambda_k, with R_B from the split-batch difference (two half-batch
   gradients each step). Tests (ii).
5. **Residual measure:** the residual's energy on the curvature batch per mode, |u_k^T J^T e|^2, as a function of lambda_k (the roughness
   function on the kernel), to see whether C moves residual energy out of the soft end faster.

Every eval (every 250 steps): validation loss (512 held-out pairs, 64^2), 50-step rollout error (16 starts), train loss.

## 6. Protocol

- **Stage 0, pilot (gate):** A and B on seed 1, 5000 steps. Check on the small model that the phenomena exist: an a_max equilibrium, gradient
  reversal at the stiff end, deterministic soft-end fluctuation (a frozen-batch check of 300 steps at the end). If the small model does not
  show them, stop: the test would answer a different question. Also measures real cost per refresh.
- **Stage 1, tuning (seed 1):** each arm over lr in {0.5, 1, 2} x the arm's starting value (A from the full-size tuning scaled to the small
  model by one short sweep in stage 0; B-E from A); C also over c in {1.0, 1.9}; D over delta in {1e-3, 1e-2} x lambda_1. Selection metric,
  fixed in advance: final validation loss.
- **Stage 2, final (seeds 2-4):** the best setting of each arm.

## 7. Outcomes and what each decides

- **C beats A and stays below the edge:** the per-mode curvature cap is a real lever. E then says whether it survives a scalable estimate.
- **C stays below the edge, oscillation gone, but does not beat A:** the stiff-end oscillation is not what limits training here. Settles the
  question negatively.
- **C cannot keep the stiff end quiet (oscillation persists although a_k <= c):** the oscillation is not a plain-step instability; its cause
  is elsewhere (e.g. the second-moment normalisation, or the basis moving faster than R).
- **(ii) separately:** if the soft-end fluctuation falls in C relative to B, the stiff end drives it (causal); if not, it does not.

## 8. Choices to review

- 64^2 downsampling vs keeping 256^2 with a smaller Swin (patch 16, embed 32: about 30k parameters, but 4x the forward cost per column).
- Depth 2 (28k parameters) vs depth 1 (15.8k, about 3x cheaper per refresh).
- R = 100 vs a cheaper in-between lambda update (Rayleigh quotients of the top-r modes every 10 steps).
- Gauss-Newton vs the full Hessian (the theory's kernel is the Gauss-Newton form; the full Hessian adds the residual-weighted term).
- STEPS = 5000 at the small size: enough for a stable phase and a decay, to be checked in stage 0.

## 9. Cost (estimate, from the login-GPU timing; stage 0 replaces it with measurements)

- Exact-basis arms (B, C, D): 50 refreshes x about 100-150 s = about 1.5-2 h per run; A and E: about 10-20 min per run.
- Stage 0: 2 runs, about 2 GPU-hours. Stage 1: 3 + 3 + 6 + 6 + 3 = 21 runs, about 25 GPU-hours. Stage 2: 15 runs, about 20 GPU-hours.
- Total about 45 GPU-hours (about 11 node-hours on m5326), best as a batch job array (regular QOS), not interactive jobs.
- Code: new script `optimizer/curvcap.py` (model and data at 64^2, the exact-basis operator, arms A-E, all measurements), checked arm by arm
  on the login GPU before any job.
