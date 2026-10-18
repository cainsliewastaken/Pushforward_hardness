# Per-mode curvature cap: design of a ground-up test (draft for review, 2026-10-18; revised the same day)

Status: design only. Nothing built or run. Swin only (2D turbulence); no other architectures.

Revision: the curvature basis is now KronQ's Gauss-Newton probe basis (per layer, Kronecker), not an exact full-network Gauss-Newton
eigendecomposition on a small model. The probe costs one extra backward pass on one micro-batch per statistics step, so the test runs on
the **full-size Swin at 256^2** with the existing code, instead of a downsampled toy. The exact small-model basis survives only as an
optional one-time check of how close KronQ's basis is to the exact one (section 8).

## 1. Question

Along the stiff end of the preconditioned training kernel the modes sit at the edge of stability and oscillate (step-to-step gradient
reversal; THEORY.md section 24). Measured 2026-10-17/18 on tuned SOAP:

- the top eigenvalue of the linearised step, a = lr x (2/N) x eig(J P J^T), is an equilibrium of the dynamics (about 190 at lr 4.24e-3;
  it returns there within 100-200 steps after a learning-rate change);
- damping the step along the top directions raised that equilibrium (about 190 -> 300) instead of removing the oscillation;
- most of the soft-end (bulk) fluctuation is deterministic (66-82% survives a frozen batch) and lies largely along the top curvature
  directions (59-72% of its principal directions inside the top-20 curvature eigenvectors).

**Question:** if every mode of a curvature eigenbasis gets its own step, capped so that a_k = eta_k x lambda_k stays below the stability
edge whatever lambda_k does, (i) does the stiff-end oscillation disappear, or does sharpening still bring the modes back to an edge;
(ii) does the soft-end fluctuation fall (the causal test: stiff end damped -> soft end calmer); (iii) does training end better than tuned
SOAP, under the same schedule and tuning effort?

Every quantity needed for (i)-(iii) is logged in every run (section 5).

## 2. Model, data, schedule

- **Network and data:** the full-size Swin (embed 256, depth 4, patch 8, window 8; `--budget 35e9`) on the 2D-turbulence HDF5 at 256^2,
  exactly the setting of the tuned SOAP runs.
- **Schedule:** WSD, 15,000 steps, warmup 100, last 20% decayed linearly to 0; batch 128.
- **Seeds:** tuning on seed 1; final comparison on seeds 3, 4, 5. Tuned SOAP (lr 4.24e-3, b1 0.98) already exists on exactly these
  settings and seeds (`swin_tune1`, `swin_tune3`), so arm A is reused, not rerun.

## 3. The curvature basis (KronQ's Gauss-Newton probe)

- Per KronQ layer (all block weight matrices with their biases, [W | b]): the input factor A = E[x x^T] over token rows, and the output
  factor S = E[delta delta^T] from the **random-sign probe**: one extra backward pass with +-1 output cotangents, so that
  E[delta delta^T] is the Gauss-Newton output factor of the squared loss (`kronq_lm.py`, `probe='fisher'`). EMA b = 0.95, stats_rows 8192,
  refreshed on KronQ's adaptive schedule.
- Modes: u_i v_j^T, the Kronecker eigenbasis of S x A; curvature of mode (i, j): lambda_ij = s_i a_j x lam_scale (lam_scale = 2 / N_out,
  the squared-loss normalisation used in the harness). Everything outside the KronQ layers (embeddings, head, norm gains) is AdamW, as in
  KronQLM.
- This is the training kernel's Gauss-Newton form (THEORY.md section 10) per layer, in Kronecker approximation. Known limitation (measured
  2026-10-16 on SOAP's trajectory): within a layer the curvature is not diagonal in this basis (off-diagonal spread 0.2-0.5), and much of a
  layer's gradient change comes from other layers. Section 5 measures how much this matters for the cap.

## 4. Arms

| Arm | Step for mode (i, j) | Isolates |
|---|---|---|
| A | tuned SOAP (existing runs) | baseline |
| B | Adam in KronQ's basis: lr x m / (sqrt(v) + eps) (`--kq_step adam --kq_probe fisher`, b1 tuned) | the basis alone |
| C | B x min(1, c / a_ij), a_ij = lr x lambda_ij / (sqrt(v_ij) + eps) | **per-mode curvature cap**: every mode's a <= c by construction |

- a_ij is the mode's effective plain-step eta x lambda under Adam's normalisation (the step multiplier along the mode is lr / (sqrt(v) + eps)).
- c in {1.0, 1.9} (below the plain-step edge 2; momentum only widens the stable region).
- v: EMA b2 = 0.95; eps 1e-8; weight decay and clipping as the SOAP runs (0.01 decoupled; clip 1.0).
- Code needed: only the cap in arm C (a few lines in KronQAdam's per-mode update, `swin_kalman.py`), and the logging of section 5.

## 5. Measurements (every run of B and C)

Every 500 steps, on a fixed probe batch (32 pairs):

1. **Calibration of lambda:** for 50 modes spread over the spectrum, the Rayleigh quotient of the exact Gauss-Newton matrix, (u v^T)^T G (u v^T),
   by one Gauss-Newton-vector product each (J^T J by jvp and vjp), against s_i a_j x lam_scale. Checks that the cap's a_ij is on the right
   absolute scale; if not, the cap acts at the wrong level and the arm is uninterpretable.
2. **Spectrum of a_ij** over all modes (log-binned histogram, top 20) and the **top eigenvalue of the full linearised step** (Lanczos on
   lr (2/N) J P J^T, 30 steps), so that a mode-wise cap can be compared with the network-wide edge. Tests (i): does lambda_ij keep rising
   under the cap (sharpening), and does the network-wide top eigenvalue stay below the edge.
3. **Per-mode oscillation:** lag-1 correlation of each mode's gradient coordinate over 50 consecutive steps (basis fixed in the window), as a
   function of lambda_ij (continuous; deciles only for display).
4. **Soft-end fluctuation:** V(1) / 2R_B per mode as a function of lambda_ij, with R_B from the split-batch difference. Tests (ii).
5. **Off-diagonal leak:** for the top-20 modes by a, the share of the Gauss-Newton response G (u v^T) landing outside the mode. Says how much
   the Kronecker basis's non-diagonality undermines the cap.

Every eval (every 500 steps): validation loss (512 pairs), and at the end 50-step rollout error (16 starts), as the SOAP runs.

## 6. Protocol

- **Stage 0, validation (no training, login GPU or a short job):** at the tuned SOAP 24k checkpoint, build KronQ's probe basis, and run
  measurements 1 and 5. Gate: lambda calibration within a factor of about 2 across the spectrum, and the off-diagonal leak of the top modes
  reported. If the calibration fails, fix the scale before any run.
- **Stage 1, tuning (seed 1):** B over lr in {0.5, 1, 2} x 4.24e-3 and b1 in {0.95, 0.98}: 6 runs. C at B's best b1, over the same 3 lr and
  c in {1.0, 1.9}: 6 runs. Selection metric, fixed in advance: final validation loss.
- **Stage 2, final (seeds 3, 4, 5):** best B and best C: 6 runs. Compared with tuned SOAP on the same seeds.

## 7. Outcomes and what each decides

- **C beats A and B, and the network-wide top eigenvalue stays below the edge:** a per-mode curvature cap is a real lever.
- **C keeps every mode's a below c, but the network-wide top eigenvalue still reaches an edge, or the stiff end still oscillates:** the cap in a
  per-layer Kronecker basis is not enough; the oscillating directions are not KronQ's modes (measurement 5 says how far off). Then the exact
  small-model check (section 8) decides whether an exact basis would do it.
- **C stays below the edge, oscillation gone, but does not beat A:** the stiff-end oscillation is not what limits training here.
- **(ii) separately:** if the soft-end fluctuation falls in C relative to B, the stiff end drives it (causal); if not, it does not.

## 8. Optional exact check (only if section 7's second outcome occurs)

On a small Swin (embed 32, 2 blocks, about 28k parameters, 64^2 data), at a few checkpoints only: the exact full-network Gauss-Newton
eigenbasis (built column by column, about 1-2 min per build on a compute node) against KronQ's probe basis on the same weights:
subspace overlap of the stiff ends and the agreement of the per-mode lambda. A one-time comparison, not a training arm.

## 9. Cost (estimate)

- KronQ with the probe on the full Swin: about 0.16 s per step on one GPU (1-node timing, 2026-10-16), so a 15k-step run is about 45 min.
- Stage 0: under 15 min. Stage 1: 12 runs; stage 2: 6 runs. Total 18 runs, about 14 GPU-hours, about 3.5 node-hours on m5326 (8 runs per
  2 nodes at a time, about 2.5 waves).
- The measurements of section 5 add a few percent (about 100 Gauss-Newton-vector products every 500 steps).
