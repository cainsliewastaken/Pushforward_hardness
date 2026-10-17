# Kalman-filtered momentum on the Swin: decisions, results, open work, experiment rules (updated 2026-10-17)

Scope: the Swin on 2D turbulence (Shifter `nersc/pytorch:26.01.01`). MLP results are not used here (user rule). Numbers are final
validation MSE, seed 1 / seed 2, unless stated.

## 1. Decisions (user)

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

## 4. Per-mode gains: why they tie, and the only version worth trying

Local-level model per mode: g = mu + n, mu_t = mu_{t-1} + w, Var n = r, Var w = q; optimal gain K*(q/r) = (-phi + sqrt(phi^2 + 4 phi)) / 2.
r can be measured inside a step from two half-batch gradients, r = E[(h1 - h2)^2] / 4 (checked numerically); q from the innovation
variance, q = K (2 - K) E[e^2] - 2 K r (checked numerically). But q is a small difference of large numbers when q << r: a mode's own
history can set its gain only after about **H > 8 r / q** steps (q / r = 0.01: ~800 steps; 0.001: ~8,000), longer than most modes
keep their identity. This explains both per-mode results (they tie). A larger batch divides r and so H by the batch factor. The only
principled per-mode version shrinks each mode's estimate toward the per-tensor value by its own reliability (empirical Bayes), which
cannot do worse than the per-tensor gain. Low priority: the expected gain at this batch is small.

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
