# Per-mode optimizer on the Swin: established findings (2026-10-19)

Summary of what the per-mode optimizer line (optimizer/STABLE_PER_MODE_OPTIMIZER.md, sections 9-17) established, for use in the
paper. The line is stopped (user decision, 2026-10-19); training uses SOAP + Kalman. Setting throughout: the Swin on 2D turbulence,
SOAP checkpoints at step 24,000 (seeds 3 and 4), exact forward-mode curvature products, Gauss-Newton G = (2/N) J^T J and the training
kernel K = (2/N) J J^T. Every number has its note section in brackets; the raw outputs are listed there.

## 1. The kernel's spectrum splits into a resolvable top and an unresolvable bulk

- **The top is a property of the data, not of the batch.** A 342-step Lanczos basis on 256 pairs is reproducible across independent
  data down to theta ~ 1 (about 0.005 x the top): all ~240 Ritz pairs there converge, two independent sets give the same subspace
  (overlap 0.997-1.000) and the same curvature (to 0.5 %) [13.3].
- **Below theta ~ 1 the Krylov vectors are not modes.** No pair below 0.1 converges in 342 steps (residual / theta 0.3-9); each is a lump
  whose spectral spread equals its residual, and the vectors follow the start vector, not the data (random-start overlap <= 0.06) [13.3,
  15.1]. The curvature along them still transfers within 6 %.
- **Most of the residual sits where the kernel barely acts:** 57-70 % of the batch residual's energy lies below 1e-5 x the top
  eigenvalue, for P = I, diag(G)^-1/2 and diag(G)^-1 alike; no positive-definite preconditioner changes J's range, so this part is
  reachable only by the kernel growing (the lift) [13.1].

## 2. Per-layer bases do not diagonalise the bulk

- **In SOAP's basis a coordinate's response is set by coupling, not by the coordinate.** Measured same-batch response a_k of 16,380 modes
  over 380 steps (both seeds): the mode's own time mean explains < 1 % of a_k's variance; its own weight change explains 1-7 % of its
  gradient change; 40-50 % of mode-steps overshoot (a > 1); past responses predict the next flip at AUC 0.54-0.57 [17.8].
- **The overshoot is broad.** Under SOAP's own step (its basis and lr / sqrt(v)), ~22,000 true directions have a step size above 1 and
  ~13,000 above 2 (stochastic Lanczos count); removing the 237 resolvable top modes leaves these counts unchanged and removes only the
  extreme tail (above 50: 132 -> 10) [17.11]. With every coordinate at its own curvature rate in SOAP's basis the count rises to ~431,000
  [17.12].
- **Basis built from the network (deflated K-FAC from output probes) is not better:** coordinates still overshoot (53-58 % with a > 1,
  self R^2 ~ 0.05) [section 18, fork]; the number of overshooting directions grows with the depth reached: ~5 / ~900 / ~4,000 at per-mode
  rates down to 1e-2 / 1e-3 / 1e-4 x the top, for K-FAC and SOAP's basis alike [17.15].

## 3. Where the edge-of-stability bounce lives, and what removing it buys

- **The bounce is in the top.** A step that holds every true direction of the step batch below its edge (a nonnegative-residual
  polynomial in G) shows no sign alternation at lags 1-10 in any decile, against SOAP's lag-2 autocorrelation of -0.13 to -0.25 [10.8].
  The top modes carry 93-98 % of the gradient's energy at these checkpoints [17.10].
- **Taking the top out of SOAP exactly is possible but must be kept current.** With the stored top vectors frozen, SOAP's bulk step
  (about 40x the top step) kicks the top through the imperfect deflation (U^T G bulk = R^T bulk, 2-100x the top's own gradient); the top
  oscillates (largest modes flip sign on 76-79 % of steps) and the run diverges after ~300 steps [17.22]. A Rayleigh-Ritz refresh of the
  top block every 25 steps, with the bulk's push cancelled from the residuals, removes the divergence and brings the top's sign flips
  to noise level (0.51; largest ten 0.63) [17.23 setup].
- **A flat bulk step kicks the top harder, and an LLM-scale top representation does not yet hold it** [19, fork]. The top stored in
  function space (sketched outputs of a 32-pair probe, no n x k basis), stepped at a = 0.5 with a per-mode Kalman gain, holds the top on
  its own (realized a 0.48) and its block is stable on independent data with the coupling included (largest step size 0.91) [19.3, 19.7].
  With a bulk step it bounces: held-out lag-1 of the top coordinates' changes -0.96 to -1.03 (the period-2 signature; SOAP alone
  -0.32 to -0.45) in all four arms of run 3 (SOAP or Muon bulk, seeds 3 / 4, 1,000 s) [19.8]. Muon alone leaves 2-5x SOAP's top error
  energy; with the top, Muon's top energy is 3.6e-4 to 1.4e-3 against SOAP-bulk's 2e-5 to 2e-4 [19.4, 19.8]. Two per-mode feedbacks
  (an innovation-correlation gain, a measured-response step correction) misread the bulk's kicks as the mode's own overshoot and switch
  the top off [19.4, 19.7]. The streaming refresh keeps the used modes current (residual 0.05-0.08 x lam) but the converged set shrinks
  from ~150 to 1-34 modes within one sweep [19.8]. Top + SOAP diverged on s3 (step 451); none of the arms beat SOAP alone.
- **Controlled result.** SOAP with the exact, refreshed top against SOAP, same settings and same 1,000-step cooldown: ~1 % lower
  validation per step at the end on both seeds (-1.2 % / -0.6 % at step 24,950), at ~8x the cost per step [17.23]. Removing the bounce
  in the top is real but is not where SOAP's remaining loss is.

## 4. What limits a per-mode step below the top

- **The limit is set by how curvature transfers across data, not by the basis.** A step built on a 32-pair curvature batch is held below
  its edge on that batch by construction (largest step size 0.42-0.43 <= 0.5), but overshoots independent data 3-12x unless its floor is
  raised to ~Lambda / 8 of the preconditioned operator (fresh-data step size 1.7-1.8) [17.15, 17.17]. The overshoot scales exactly as
  1 / floor: a fixed set of directions that are weak on the curvature batch and stiff in the population [fork, 17.19]. Removing the top
  of the preconditioned operator as the batch sees it does not lower the usable floor (fresh-data step size grows 1.7 -> 8-15) [17.19].
- **Without the floor the Taylor radius binds.** With no damping below the floor and curvature on 256 pairs, the stage error scales the
  bulk step back on 73 % of steps; the end point at equal wall-clock time equals the damped 32-pair run's (1.869e-3 vs 1.868e-3) [17.20].
- **The roughness ratio of the step's kernel sets the cost of resolving the rough part.** Lambda / sigma_R^2 of the preconditioned
  kernel K_P (Krylov functional of the residual): 338 without a preconditioner, 169 in SOAP's basis at the per-coordinate curvature
  scale, 275-338 in the deflated K-FAC basis (depth 16); a polynomial needs degree ~2 sqrt(ratio) ~ 25-40 to move the residual's rough
  part at the full rate [17.13-17.14].
- **Batch noise is not the limit** on this problem (four independent measurements) [section 12].

## 5. Training results (constant step settings, from SOAP 24k; validation x 1e-3 at equal wall-clock time)

| | ~300 s | ~600 s | ~850 s | ~1,160 s |
|---|---|---|---|---|
| exact top + polynomial in SOAP's preconditioned kernel, s3 | 2.06 | 1.95 | 1.90 | 1.87 |
| SOAP, 8,000-step cooldown, s3 | 2.50 | 2.13 | 1.77 | 1.39 |

The polynomial method leads for ~600 s and then flattens; it differs from SOAP in ~11 ways besides the top (step rule, scale power,
no momentum, frozen basis, no schedule, ...), so this is not a controlled comparison [17.18, 17.21]; the controlled one is section 3.

## 6. Statements for the paper (supported by the above)

1. The training kernel of a trained Swin has a top of ~240 directions (down to ~0.005 x the top eigenvalue) that is reproducible across
   data and drifts slowly; below it, single modes are not resolvable at affordable cost.
2. Per-layer (Kronecker-type) bases do not diagonalise the bulk: coordinate responses are dominated by coupling, and SOAP's step
   overshoots ~2 x 10^4 true directions.
3. The edge-of-stability oscillation lives in the top and can be removed by stepping the top exactly, if the top is kept current; doing
   so improves SOAP by ~1 % per step at this stage of training.
4. Below the top, the depth to which per-mode steps can be trusted is set by the transfer of curvature across data (a sampling limit),
   and without damping by the Taylor radius; most of the residual lies outside the kernel's effective range and needs the lift.
