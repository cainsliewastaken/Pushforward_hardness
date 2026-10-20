# Kalman-filtered momentum on the Swin: decisions, results, open work, experiment rules (updated 2026-10-18)

Scope: the Swin on 2D turbulence (Shifter `nersc/pytorch:26.01.01`). MLP results are not used here (user rule). Numbers are final
validation MSE, seed 1 / seed 2, unless stated.

## 1. Decisions (user)

- **2026-10-19: the current Kalman variants are not ahead of SOAP once the decay is included; the decay is the open problem.**
  User's reading of the SOAP control at basis 0.99 (section 4): the per-mode adaptation works at high lr (it copes better with the
  basis instability and the edge of stability), but the methods cannot yet deal with a decay: SOAP closes the gap as the lr falls
  (v4 + transport against SOAP -31 % at the decay start, -11 % at the end of the 15k run; per-tensor -5.4 %, losing seed 5) and with
  a tuned schedule would likely match or beat them. No further confirmation runs of this pattern (a longer decay or run is judged
  unnecessary). The line is not closed: what is needed is a version that keeps the high-lr advantage through the decay.

- **The method under test is SOAP with only its first moment replaced by the adaptive Kalman momentum** ("we are testing the kalman
  gain, everything else needs to be the same", 2026-10-17, Swin chat). Code: `optimizer/swin_kalman.py --opt soap --soap_kal adapt`
  (commit 279ef84). One gain per parameter tensor, adapted to whiten the innovations; everything else is SOAP's own code path.
  Check: with a fixed gain of 0.05 it reproduces SOAP (beta1 0.95) to 4 digits; plain SOAP in that script reproduces the fork's runs
  exactly at step 500.
- **Schedule: warmup-stable-decay (WSD)**, decay over the last 20 % of the run (`--sched wsd --decay_frac 0.2`, commit c061ade).
  The linear-to-zero schedule used before was inherited from the earlier harnesses, never chosen for the Swin, and held the Kalman
  gain back. All new comparisons use WSD.
- **Two branches run in parallel, each checking the other's work:** the Swin chat on SOAP + Kalman (the method), the fork on the
  KronQ hybrid (section 3). Before proposing anything, each reads the other's latest results.

## 2. Results for the method (Swin chat; re-checked against the raw result files on 2026-10-17)

| Setting | SOAP | SOAP + Kalman | Rollout error, steps 1-20 (SOAP / + Kalman) |
|---|---|---|---|
| Batch 64, 10k steps, linear (fork, full factors) | 0.00263 / 0.00269 | 0.00256 / 0.00258 | - |
| Batch 64, 10k, linear, 256-blocks (fork) | 0.0030 (1 seed) | 0.00287 / 0.00279 | - |
| Batch 128, 5k, linear, lr 4.24e-3 | 0.00314 / 0.00321 | 0.00305 / 0.00300 | 0.022 / 0.025 vs 0.027 / 0.024 |
| **Batch 128, 15k, WSD, lr 4.24e-3** | 0.00212 / 0.00209 | **0.00194 / 0.00193** | **0.0170 / 0.0169 vs 0.0129 / 0.0126** |
| Batch 128, 15k, cosine to 10 % | 0.00222 / 0.00215 | 0.00210 / 0.00196 | 0.032 / 0.024 vs 0.028 / 0.018 |

- The lead is largest while the lr is high (13-28 % through the WSD stable phase) and shrinks in the decay (8-9 % at the end).
- Cost: 0.142 against 0.124 s/step (x1.15). At equal wall-clock time the stable-phase lead is 9-18 %; the final lead extrapolated to
  equal time is about 3-6 % (fit of SOAP's stable curve; real uncertainty). A 17.2k-step WSD SOAP run would measure it.
- The median per-tensor gain sits at the 0.02 floor for most of training: in practice an adaptive averaging window of ~50 steps.
- Per-mode gains inside SOAP (`--soap_kal_permode`): rate 0.01 ties the per-tensor gain (0.00297 / 0.00302); rate 0.05 loses the
  gain (0.00320 / 0.00316). Same outcome as in the KronQ hybrid (section 3).

## 3. The KronQ hybrid branch (fork; background for the method)

The hybrid (`optimizer/swin_rewind.py --opt kronq --kq_step kal --kq_probe emp --kq_swap 1 --dec_sel 3e-4`) is SOAP's statistics in
KronQ's 256-blocked basis with KronQ's refresh, biases inside the basis, AdamW gains, curvature-selective decay, no clipping, and the
per-layer Kalman momentum. At batch 64, 10k steps, linear: 0.00250 / 0.00251. It differs from SOAP in seven places besides the
momentum, so its lead cannot be put on any one of them; the decay is one part (0.00274 / 0.00282 without it).

Measured in this branch (2 seeds each; "as implemented"):
- KronQ's learned multipliers hurt (u fixed at 0: 0.0043 / 0.0044 against 0.0053 / 0.0047).
- Residual-weighted / SOAP-style statistics beat the Gauss-Newton probe basis (0.0034 / 0.0035 against 0.0039 / 0.0041).
- Adaptive per-layer gain beats a fixed gain (0.0027 against 0.0036 / 0.0038).
- Lost or tied: per-mode gains (both versions), exploration (sign and momentum forms), rotation-raised gain (3x worse), implicit
  step prediction (+28 %), gain-driven second moment (+10 %), uncertainty-sized step (+2-6 %), q/k sphere, plain decay.

Interpretations, not tests: the per-mode estimators used were the noisiest available, so "per-mode gains cannot work" is not shown;
the gradient noise-scale numbers are upward-biased; the mechanism readings rest on twin-dump measurements.

## 4. Per-mode gains (updated 2026-10-18; supersedes the 2026-10-17 text, which explained the ties wrongly)

**Result.** Per-mode gains beat the per-tensor gain once each mode's statistics follow its direction. 6k steps, constant lr after
warmup, batch 128, lr 2.1e-3, floor 0.005, factor EMA (`--soap_shampoo_beta`) 0.99 in every arm; ratio of final val to the matched
per-tensor control (same code path, same seed):

| Version | Seed 3 | Seed 4 | Seed 5 | Mean | Extra memory per m x n matrix |
|---|---|---|---|---|---|
| Version 4 + transport (`--soap_kal_permode 4 --pm4_transport 1`) | 0.973 | 0.916 | 0.879 | **0.923** | 3mn |
| Factored, row x column whitening (`--pm5 1 --pm5_frame 200`) | 0.985 | 0.964 | 0.929 | **0.959** | m + n |

Both win on every seed at every evaluation; the lead is largest early (0.76 and 0.89 at step 500) and narrows. Commit 2509a27.

**Full length (15k, WSD 0.2 decay, same settings, seeds 3 / 4 / 5; `$SCRATCH/swin_full15`, 2026-10-18):**

| Arm | Finals | Mean | Ratio to control per seed |
|---|---|---|---|
| Per-tensor Kalman, basis 0.99 (control) | 0.00170 / 0.00171 / 0.00192 | 0.00178 | - |
| Factored row x column (`--pm5 1`) | 0.00169 / 0.00172 / 0.00180 | 0.00174 | 0.990 / 1.006 / 0.938 (mean -2.2 %) |
| Version 4 + transport | 0.00165 / 0.00166 / 0.00173 | **0.00168** | 0.971 / 0.970 / 0.902 (mean -5.2 %) |

Version 4 + transport keeps its lead through the decay on all seeds; the factored version mostly does not (one seed +0.6 %). For
reference (other runs, standard basis 0.95, different commit and data order, so not like for like): per-tensor Kalman 0.00183,
SOAP b1 0.98 0.00189.

**SOAP control at basis 0.99 (2026-10-19, `$SCRATCH/soap99_15`, job 60019892, commit f6c290d):** tuned SOAP (lr 4.24e-3, b1 0.98),
`--soap_shampoo_beta 0.99`, otherwise the settings above; plus SOAP at lr 2.1e-3 on seed 3 as an lr check.

| Arm | s3 | s4 | s5 | Mean | vs SOAP per seed |
|---|---|---|---|---|---|
| SOAP, lr 4.24e-3 | 0.00187 | 0.00191 | 0.00186 | 0.00188 | - |
| SOAP, lr 2.1e-3 | 0.00184 | - | - | - | 0.984 (inside noise) |
| Per-tensor Kalman | 0.00170 | 0.00171 | 0.00192 | 0.00178 | 0.910 / 0.895 / 1.033 (mean -5.4 %) |
| Version 4 + transport | 0.00165 | 0.00166 | 0.00173 | 0.00168 | 0.883 / 0.868 / 0.932 (mean -10.6 %) |

- v4 + transport beats SOAP on every seed; per-tensor Kalman loses on seed 5.
- The lead shrinks through the decay: v4 + transport against SOAP is -31 % at step 12,000 (decay start), -20 % at 14,000, -11 % at
  15,000; the lower-lr SOAP's 11 % mid-run lead over tuned SOAP shrinks to 1.6 % at the end. Whether a longer run closes the gap is
  not shown.
- Cost per step (same day, different nodes): SOAP 0.148 s, v4 + transport 0.160 s (x1.08); equal-wall-clock run not done.

**Noise floor.** Two per-tensor controls that differ only in floating-point path (plain vs split backward) end 2.9 % apart at 6k on
the same seed. Single-seed differences below ~3 % at 6k are noise.

**Why the earlier per-mode versions failed (measured from the twin dumps, `$SCRATCH/swin_twin2`, and the old SOAP dumps).**
- SOAP's bulk eigenvectors spin inside near-degenerate bands (median relative eigenvalue gap 0.000-0.02 in the bulk): the
  single-vector overlap with the basis 100 steps earlier is at chance, while the band SUBSPACE persists well above chance over
  2,000 steps (subspace overlap 0.45-0.68 against 0.20-0.40 at random).
- Version 4 kept its per-mode statistics by sort position, as SOAP keeps v, so after each refresh they described directions that
  were gone: 33-48 % worse than the per-tensor gain at 24k (3 seeds). With overlap transport (column-normalised squared overlaps,
  float64; TF32 matmuls err ~1e-4) the deficit becomes the lead above. Smoothing 0.99 instead of 0.9 made the old version worse
  (a longer memory mixed more unrelated directions), which is how the cause was found.
- In a fixed frame, per-mode drift relative to batch noise (~q/r) is reproducible between independent halves (+0.58 to +0.72 late,
  rising over training) and row x column separable (the additive fit recovers 88-117 % of the reproducible structure); in SOAP's
  rotating frame it is washed out (+0.02 to +0.30). Per-step noise from a half-batch gradient: the median mode beats its noise within
  1-9 samples in a fixed frame late in training, against 17-46 in SOAP's frame. The earlier "140-285 samples" counted drift as noise.

**Tried and failed (one seed each unless stated; all with exact pooled checks passing):** stiffness-scaled gains K_T (v/v_ref)^p, all
p in [-0.5, 0.5] (both signs lose; -0.5 diverged); per-mode gains in a stable frame with single-mode lag-1 statistics (+9.7 %);
fluctuation-direction filter, rank 10 per matrix (+27 %, and r x params memory); factored gains with direct drift-to-noise by
covariance matching (x10.7: the optimizer's own fluctuation is read as drift, gains held near 1); SOAP's v transported instead of
re-sorted (+2.8 %, within noise); frame + filter combined (diverged: the two corrections double-apply along the tracked directions).

**Kalman vs SOAP on the same trajectory (twin, SOAP shadow b1 0.98 at lr 4.24e-3):** update cosine 0.65-0.86; the Kalman update is
0.17-0.20 x SOAP's late in training at half its lr, i.e. about a third per unit lr: the longer average cancels more noise.

## 4b. How close each optimizer runs to its momentum edge (measured 2026-10-19)

`optimizer/atop_scan.py` (commit 249894d) on every saved checkpoint (seeds 3-5, steps 6k-24k; v4 seeds 3-4): the largest step size
a_top of the optimizer's own step operator (its basis Q and second moment v from the saved state, lr, momentum-free; exact curvature
products on 128 independent pairs, 30 Lanczos steps), against the momentum edge 2 (1 + b) / (1 - b) with b = 1 - K, K the momentum gain
weighted by the top direction's energy per tensor (median per-mode gain per tensor for v4). Linear model, preconditioner frozen, gradient
clipping not included. Raw: `$SCRATCH/kx_tests/edge_scan/*.json`.

| Optimizer | a_top | edge | a_top / edge (median, range) |
|---|---|---|---|
| SOAP, b1 0.98 | 156-197 | 198 | 0.91 (0.79-0.99) |
| SOAP + per-tensor Kalman (kmin 0.005) | 407-578 | 556-680 (K on the top ~0.006) | 0.78 (0.72-0.85) |
| SOAP + per-mode Kalman v4 (no transport) | 347-463 | 320-435 (K on the top ~0.009-0.012) | 1.10 (0.85-1.39) |

- SOAP sits at 80-99 % of its edge through training (the edge-of-stability regime).
- The per-tensor Kalman gain runs ~20 % below its edge: its low gain raises the edge (~650) more than its larger step size (a_top ~500,
  2.5-3x SOAP's) uses up.
- **Per-mode Kalman v4 runs past its linear edge on 7 of 8 checkpoints.** Its per-mode gains rise on the top direction (0.009-0.012
  against the 0.005 floor), lowering the edge below a_top. This fits its oscillation (lag 1 -0.18 to -0.23, lag 2 -0.35 to -0.48,
  OSCILLATION_BY_OPTIMIZER.md), the strongest of the three. (These checkpoints are v4 without transport; v4 + transport, the best arm in
  section 4, saved no checkpoints.)
- **Theory-derived cap (proposal, untested):** the gain that keeps the top below its edge with margin m is K <= 4 / (m a_top + 2), about
  0.007 at a_top ~ 470, m = 1.2. a_top can be tracked during training by a warm-started power iteration (a few curvature products every
  R steps, one stored vector): a cap on the per-mode (or per-tensor) gains of the tensors the top direction loads on.
- **Test (2026-10-19, rejected).** `optimizer/edge_cap.py` + `swin_kalman.py --edge_cap 1.2 --edge_R 50` (commit f6c290d): v4 + transport,
  15k WSD from scratch, tracking from step 200, power iteration on 32 pairs of the step batch every 50 steps; job 60018277 (m5326, 1 node,
  4 GPUs, 53 min). Matched control: uncapped v4 + transport s3 on the same commit, identical to `swin_full15` v4tr_s3 (1.6527e-3, same
  values at steps 500 and 1000), so the swin_full15 s4 / s5 finals serve as controls. Raw: `$SCRATCH/edgecap15/{res,log}`.

  | seed | v4 + transport | + edge cap 1.2 | change |
  |---|---|---|---|
  | 3 | 1.6527e-3 | 1.8872e-3 | +14.2 % |
  | 4 | 1.6596e-3 | 1.9037e-3 | +14.7 % |
  | 5 | 1.7341e-3 | 2.0171e-3 | +16.3 % |

  Rollout NMSE at h10: 0.0097-0.0106 capped against 0.0091 (s3 control). Cost 0.178 against 0.160 s/step (+11 %; 0.8 s per measurement).
  a_top 190-360 for most of training, so K_cap ~0.010-0.014, and the cap bound on ~99 % of all per-mode gains at most measurements
  (0 % only once the cooldown dropped a_top to ~15). **Why it lost:** as implemented the cap is global: one a_top, measured on the top
  direction, clamps every mode's gain, so it turns the adaptive gain into a near-constant momentum b ~ 0.99 for all ~3 x 10^6 modes.
  The edge argument holds only for the top direction; each mode's edge depends on its own step size. This differs from the proposal
  above (cap only the tensors the top loads on), and that version was not tested. The run shows only that a single global cap is
  harmful, by 14-16 % against a seed spread of ~5 %.

## 4c. Does the existing momentum point down the river? (measured 2026-10-19, `optimizer/river_check.py`)

The question behind a proposed step along the river with no new optimizer state: does the stored first moment already point along the
long-window displacement? Saved constant-lr states (`$SCRATCH/swin_long24`, steps 6k/12k/18k/24k, seeds 3-5). D_t is the 6,000-step
displacement with weight decay's shrink removed. u_t is the momentum's descent direction. a(x) is the stiffness of direction x under
the optimizer's own step: the Rayleigh quotient of lr P^1/2 G P^1/2, G on 128 pairs. Raw: `$SCRATCH/kx_tests/river/`.

| | SOAP (lr 4.24e-3) | Per-tensor Kalman (lr 2.1e-3) |
|---|---|---|
| cos(D_t, D_t+6k), Euclidean / whitened | 0.44-0.56 / 0.71-0.81 | 0.33-0.42 / 0.54-0.66 |
| cos(u_t, D_t), Euclidean (null ~5e-4) | 0.040-0.059 | 0.029-0.057 |
| a_top | 155-196 | 414-586 |
| a(u) | 20-35 | 7-17 |
| a(D) | 0.08-0.29 | 0.09-0.29 |
| a(random direction) | 0.04-0.05 | 0.06-0.08 |

- **A river exists at the 6k scale.** Successive 6k displacements point the same way: whitened cosine 0.54-0.81, against a null of
  ~5e-4.
- **The existing momentum does not carry it.** Its cosine with D is 0.03-0.06. The momentum is dominated by stiff directions: a(u) is
  7-35, which is 100x a(D). So the zero-memory step along the river is ruled out.
- **The river direction is flat:** a(D) is 0.1-0.3, three orders of magnitude below a_top. Most directions are flat
  (a(random) ~ 0.05), so this alone does not show that a large step along D would help. The slope of the loss along D was not measured.
- Not shown: whether a feasible online window (much shorter than 6k steps) recovers D. Any such estimate needs a long-window state
  (+mn memory). Not pursued without a measured payoff (user, 2026-10-19: no extra state unless certain).

## 4d. Weighted edge cap, drift-triggered refresh, low rank of the per-mode gains (fork, 2026-10-19; job 60020573, code 2d69dcf)

v4 + transport, 15k WSD (settings of section 4), one GPU per arm on one node; raw: `$SCRATCH/kvcap15/{res,log,kv}`. Read against
section 1: these target high-lr stability and memory, not the decay. Validation x 1e-3 at 3k / 6k / 9k / 12k (decay start) / 15k,
and the decay's own gain 12k -> 15k:

| Arm | 3k | 6k | 9k | 12k | 15k | decay gain |
|---|---|---|---|---|---|---|
| v4 + transport s3, control on this commit (identical to swin_full15 v4tr_s3) | 4.000 | 3.036 | 2.614 | 2.478 | 1.653 | 33.3 % |
| + edge cap weighted by each mode's share of the top direction (margin 1.2), s3 | 3.979 | 3.011 | 2.574 | 2.478 | 1.674 (+1.3 %) | 32.4 % |
| same, s4 (control: swin_full15 v4tr_s4 1.660, decay gain 31.0 %) | 3.823 | 2.894 | 2.568 | 2.493 | 1.667 (+0.4 %) | 33.1 % |
| + drift-triggered basis refresh (tau 0.02), s3 | 5.013 | 3.673 | 3.046 | 2.840 | 2.073 (+25 %) | 27.0 % |
| SOAP, basis 0.99, s3 / s4 (soap99_15) | 5.94 / 6.28 | 4.71 / 4.39 | 3.80 / 3.99 | 3.58 / 3.75 | 1.871 / 1.911 | 47.8 / 49.0 % |

- **Weighted cap: neutral** (+0.4 / +1.3 % at the end, -1.5 % at 9k on s3; within the ~3 % single-seed noise). Unlike the global cap
  (+14-16 %, section 4b) it touches almost nothing: the top direction's energy sits on an effective 2-230 modes (median ~60), the
  energy-weighted gain along it (median 0.0064-0.0067) is at the cap (0.0067) and the cap binds at 32-45 % of measurements, on a
  vanishing share of the gains. Removing the per-mode gains' excess on the top direction neither helps nor hurts; it does not change
  the decay (decay gain 32-33 % with or without, against SOAP's 48-49 %). Consistent with the other chat's point that the edge is not
  what limits v4 + transport.
- **Drift-triggered refresh: harmful** (+25 %, behind from step 3k). With tau 0.02 it refreshed 14.7 % of tensor-steps, more often than
  the fixed clock (10 %), not less. More refreshes mean more transports, each mixing the per-mode statistics; this run does not
  separate that from the irregular timing. Not a cost saving at this threshold.
- **The per-mode gains are low rank.** `kv_lowrank.py` on the dumps (log Kv per 2-D tensor, minus its mean; pooled over the 25 tensors):

  | step | rank 1 | rank 2 | rank 4 | row + column (the --pm5 form) | quadratic in (log eig_L, log eig_R) | gains at the 0.005 floor |
  |---|---|---|---|---|---|---|
  | 3,000 | 0.786 | 0.970 | 0.988 | 0.908 | 0.502 | 57 % |
  | 7,500 | 0.856 | 0.982 | 0.992 | 0.935 | 0.522 | - |
  | 12,000 | 0.885 | 0.986 | 0.993 | 0.937 | 0.534 | 51 % |
  | 15,000 | 0.800 | 0.966 | 0.972 | 0.921 | 0.681 | 0 % |

  Rank 2 (1.2 % of the per-mode memory) carries 97-99 % of the gain structure, and the additive row + column form 91-94 %. So the
  factored version's loss (section 4: -2.2 % against -5.2 %) is not a representation limit of the gains: it estimates them from its own
  row x column statistics, not from v4's per-mode sums. The memory of v4 is in its per-mode sums (av, bv), not in the gains. Caveat: about
  half the gains sit at the floor until the decay, which makes them easy to compress.
- **During the decay the per-mode gains rise.** At 12k half the gains are at the 0.005 floor (median 0.005); at 15k none are (median
  0.027, 10 % above 0.21, max 1.0). The gains shorten their averaging window by ~5x exactly when the lr falls, while SOAP keeps
  beta1 = 0.98 (gain 0.02) through the decay. One candidate for the decay deficit; not tested.

## 4e. A first-order lift kick (2026-10-19; `optimizer/lift_check.py`, `optimizer/lift_kick.py`; rejected)

Design (this chat, independent of LIFT_STEP.md by the user's instruction): the stage identity's cross term grows the kernel along the
residual fastest along B_r g, B_r = the Hessian of (2/N) <r, f> with r held fixed (one double-backward product). The kick is P B g,
with the residual filtered continuously (r - K r / lambda_top), preconditioned by the optimizer's own P, sized to a fraction eta of
the whitened length of the optimizer's real step. No optimizer state.

**Static check** (stored 24k checkpoints, seeds 3-5; 128 step pairs, 64 held-out pairs; `$SCRATCH/kx_tests/lift/`). Changes at eta = 0.3
of one real step:

| | Kernel along held-out residual, filtered | Held-out loss | a_top / edge |
|---|---|---|---|
| SOAP | +9 to +19 % | +2 to +4 % | 0.88-1.00 |
| Per-tensor Kalman | +8 to +16 % | +8 to +13 % | 0.61-0.70 |

- The optimizer's own real step changes the kernel by < 1 % (and costs SOAP +5 to +12 % at eta 0.3).
- A random direction changes nothing.
- The Hessian product agrees with finite differences to 2e-4.
- The pre-stated payoff (the residual left after T steps of the linearised flow) could not be computed: Lanczos does not resolve the
  part of the residual where the kernel is tiny. It was replaced by a training test.

**Training test** (job 60021891; m5326, 4 GPUs, 12 min; `$SCRATCH/liftkick`, commit 0dbcdd8). SOAP from 24k with the 17.23 cooldown
(1,000 steps, linear), seeds 3 / 4, with and without the kick (every 25 steps, eta 0.3, filtered, 32 pairs). The controls reproduce
17.23 exactly (1.7134 / 1.8064e-3). The kick arms crashed at the last kick, at step 25,000 where the lr reaches 0 (fixed since), so
the comparison is at step 24,950:

| seed | control | + lift kick | change |
|---|---|---|---|
| 3 | 1.7650e-3 | 1.7776e-3 | +0.7 % |
| 4 | 1.8478e-3 | 1.8691e-3 | +1.2 % |

- The kick is behind on 16 of 20 evaluations: up to +6.7 % early on s4, +0.5 to +1.2 % late.
- Cost: ~3.3 s per kick, so 0.13 s per step at R = 25 (about +60 % at this model size).
- The criterion (more than 3 % lower on both seeds) is not met; the lift kick is dropped. The kernel growth it produces is real, but
  the fit does not turn it into lower loss within the cooldown.

## 5. Open work for the method (WSD from now on)

1. Equal-wall-clock comparison: SOAP with WSD for 17.2k steps against SOAP + Kalman at 15k (proposed in the Swin chat).
2. Scale-up: the method against SOAP on a larger Swin (cost estimate first).
3. The per-tensor gain's floor (0.02) binds for most of training; whether a lower floor (a longer window) helps is a one-flag test.

## 6. Experiment audit and rules

Flawed setups so far:

| Flaw | Where | Effect | Rule now |
|---|---|---|---|
| lr not scaled when the batch changed | batch-128 run 1 | all methods looked worse; ours more | lr x sqrt(B / 64) for every method |
| Samples vs steps not fixed in advance | batch 128 | settled after the fact | matched samples by default, stated up front |
| Untuned inherited schedule (linear to 0) | every run before WSD | held the momentum's effect back | schedule chosen deliberately (WSD now) |
| Per-mode gain started at 1 with a slow rate | per-mode v1 | 4-6x worse at step 1000 | new feedback designs start from the working pooled version |
| Weakest estimator chosen without listing alternatives | per-mode gains, offline q/r check | conclusions overstated | list the estimators and their limits first (section 4) |
| Constant fitted on one checkpoint (1500) | per-mode KronQ v1 | trust | no constants fitted on one checkpoint |
| Hard or two-category curvature splits | stiff / bulk, two-gain blend | rejected assumption | continuous, time-varying quantities only |
| No stability analysis of a feedback loop | explicit step prediction | NaN within 70 steps | derive the loop gain and its bound first |
| Mixed baselines in one table | several summaries | not like for like | every table lists each difference from its control |
| Single-seed references | blocked SOAP | weak reference | >= 2 seeds; effects inside the seed spread are nulls |
| Mid-run numbers read as results | many | leads repeatedly faded | finals only; mid-run labelled |
| Reimplementation run before an equivalence check | Kalman reimplementation | gain-ordering bug ran briefly | feature-off must reproduce the control first |
| Work proposed without reading the other branch | fork, 2026-10-17 | re-asked a settled question; hybrid differences discussed after the decision | read the other chat's latest results before proposing |
| Per-mode state kept by sort position across basis refreshes | per-mode versions 1-4 | statistics described vanished directions; 33-48 % worse | carry per-mode state by overlap (transport) or keep it in a stable frame |
| Per-mode statistics centred on the tensor gain without a reason | per-mode v2-3, stiffness rule | forced half the modes below the tensor gain; hid a 1.4-4x disagreement | no centring unless derived; report raw levels |
| Reference run from before a data-order change | 2k checks, 2026-10-17 | false "bug" in an equivalence check | rerun the reference on the same commit |
| TF32 matmuls in exactness checks | transport | 1e-4 errors broke bitwise checks | float64 (or fp32 with TF32 off) for transport and checks |
| Two corrections applied to the same components | frame + filter arm | divergence | compose corrections explicitly; check the combination pooled |
| Claimed sample requirements extrapolated from one case | "40,000 samples" | overgeneralised | state the case and scaling (~1/K*^2) with any count |

Checklist before any run:
1. The question, and what each outcome would change, written down first.
2. A matched control in the same batch of runs: same code version, same settings, exactly one change.
3. >= 2 seeds; the seed spread reported; differences inside it are nulls.
4. Feature-off equivalence check passes (bitwise, or to rounding with the reason).
5. Any feedback loop analysed for stability before it runs.
6. Every setting derived from a measured quantity, with the derivation written down.
7. Batch changes: lr x sqrt(B / 64) for every method, matched samples, stated in the table. Schedule: WSD.
8. Finals only in conclusions; tables list every difference from the control.
9. The other branch's latest results read first.
