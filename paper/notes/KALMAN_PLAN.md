# Kalman-filtered KronQ on the Swin: claims audit, per-mode filter design, experiment rules (2026-10-17)

Scope: the Swin on 2D turbulence (`optimizer/swin_rewind.py`, Shifter `nersc/pytorch:26.01.01`), 10,000 steps at batch 64 unless
stated. MLP results are not used here (user rule). Every number below is a final validation MSE, seed 1 / seed 2.

## 1. What is measured and what is interpretation

Measured end to end (2 seeds; these stand):

| Result | Numbers |
|---|---|
| KronQ's learned multipliers hurt | u fixed at 0: 0.0043 / 0.0044 against KronQ 0.0053 / 0.0047, with or without warmup |
| Residual-weighted / SOAP-style basis statistics help | Adam step, probe basis 0.0039 / 0.0041 -> per-token residual basis 0.0034 / 0.0035 |
| An adaptive per-layer Kalman gain beats a fixed one | adaptive 0.0027 / 0.0027 (with exploration) against fixed K = 1/6 0.0036 / 0.0038 |
| **Current base** (per-layer adaptive Kalman, SOAP's statistics in 256-blocks, selective decay 3e-4, no exploration) | **0.00250 / 0.00251**; SOAP 0.00263 / 0.00269; SOAP + Kalman (full) 0.00256 / 0.00258; SOAP + Kalman (256-blocks) 0.00287 / 0.00279 |
| Variants that lost or tied *as implemented* | both per-mode gains; sign / momentum exploration; rotation-raised gain (3x worse); implicit prediction (+28 %); adaptive v (+10 %); uncertainty step (+2-6 %); q/k sphere; plain decay |

Interpretations (not tests; to be read with care):

- "Per-mode gains cannot work at batch 64": NOT established. Both offline estimators used (gradient differences over a short
  window; lag-1 innovation products) are the noisiest available; they show those estimators cannot resolve per-mode drift.
- Gradient noise scale "in the thousands": biased upward (drift inside the window counts as noise). Upper bound only.
- Mechanism readings (multipliers favour low-curvature modes; slow overshoot at the high-curvature end; early commitment) rest on
  twin-dump measurements but are readings of them.

## 2. The per-mode filter, derived

Per mode k (a coordinate of KronQ's basis), local-level model: g_t = mu_t + n_t, mu_t = mu_{t-1} + w_t, Var n = r, Var w = q.
Filter C <- C + K (g - C), innovation e = g - C_prev.

**Optimal steady-state gain** from phi = q / r:  K*(phi) = (-phi + sqrt(phi^2 + 4 phi)) / 2. (K* ~ sqrt(phi) for small phi.)

**r from inside the step (no history, no drift bias).** Split the batch into halves with mean gradients h1, h2 (g = (h1 + h2) / 2):
r = E[(h1 - h2)^2] / 4. Verified numerically (B = 64: 0.04699 against 0.04688). With data parallelism the per-rank gradients give
this for free.

**q by covariance matching.** For a filter run with gain K (not necessarily optimal) the innovation variance c0 = E[e^2] satisfies
c0 = P + q + r with P = ((1 - K)^2 q + K^2 r) / (K (2 - K)), hence

    q = K (2 - K) c0 - 2 K r.

Verified numerically for q / r = 0.001 ... 1 (e.g. q = 0.01, K = 0.1: q_hat 0.0097). Needs per mode: an average of e^2 (c0) and an
average of the split noise (r); no stored previous innovation.

**Hard limit (the reason earlier attempts could not work as built).** q is a small difference of two large numbers when q << r. With
an average over H steps, std(c0) ~ c0 sqrt(2 / H), so std(q_hat) ~ K (2 - K) c0 sqrt(2 / H). Near the optimum (K ~ sqrt(q / r),
c0 ~ r) a per-mode estimate is usable (std(q_hat) < q) only when

    H > 8 r / q.

So a mode with q / r = 0.01 needs about 800 steps of its own history, q / r = 0.001 about 8,000. A mode's identity only lasts while
its eigenvector is stable (measured: subspace overlap 0.96-0.98 over 500 steps at the high-curvature end late in training; much
lower elsewhere and early). Consequences:
- for strongly noise-dominated modes, no estimator from the mode's own history can set its gain; this is a property of the data,
  not of the method chosen;
- a larger batch divides r by the batch factor and so divides the required H by it;
- the estimate must be **shrunk toward the pooled (per-layer) value** with a weight set by its own reliability (empirical Bayes):
  q_k_used = s_k q_hat_k + (1 - s_k) q_layer, s_k = var_between / (var_between + var_est_k), var_est_k = (K (2 - K) c0_k)^2 2 / H.
  The per-mode gain then departs from the layer gain only where the mode's own evidence supports it, and equals the layer gain
  (the current base) where it does not. No new constant.

## 3. Every setting and how it is fixed

| Setting | How it is set | Not set by |
|---|---|---|
| Per-mode gain K_k | K*(q_k_used / r_k), computed each step (no adaptation rate) | a learning rate on log K (removed) |
| r_k (noise) | split-half estimate each step, averaged over H_r steps | the momentum's own history (drift-biased) |
| c0_k | average of e^2 over H steps | - |
| H (averaging horizon of c0, r) | from basis stability: per layer, the number of steps over which the measured subspace overlap stays > 0.9 (logged at refreshes); capped by the run length | a guess; a fixed 100 |
| Shrinkage s_k | from the estimate's own variance (formula above) and the spread of q_hat across the layer's modes | a tuned constant |
| K_min | 1 / H (no averaging horizon longer than a mode's lifetime) | a fixed 0.02 |
| Start | K = 1 at step 1 (C = g, no bias correction); estimates start contributing after H_min = 10 steps, with the layer gain used until then | per-mode gains started at 1 and walked down slowly (the first per-mode version's flaw) |
| Basis refresh | c0 and r moved by squared overlaps (as v); K recomputed | resetting the gain (rotation variant: 3x worse) |
| Learning rate | 3e-3 at batch 64; scaled by sqrt(B / 64) for every method when the batch changes | per-method retuning (none for KronQ, by rule) |
| Everything else | as the current base | - |

State per weight: C, v, c0, r (4 tensors; bf16 C and v, fp32 c0 and r while testing) against the base's C, v, previous innovation.

## 4. Order of work (each step decides whether the next is worth doing)

1. **Logging-only diagnostic** (no change to training): the current base at batch 64, with the split backward on, logging per layer at
   every 250 steps for a fixed sample of modes: r_k, c0_k, q_hat_k, var_est_k, the shrinkage s_k, K*, curvature rank, and the
   subspace overlap at each refresh. One run per seed, 2 seeds.
2. **Offline from (1):** (a) does q_hat repeat across seeds and across time where H > 8 r / q holds; (b) what fraction of modes
   meets the bound at batch 64, and as a function of curvature rank and training time; (c) the distribution of K* after shrinkage
   against the layer gain. If almost no mode departs from the layer gain after shrinkage, the per-mode filter cannot help at this
   batch, and that is the result; stop there.
3. **Only if (2) shows real departures:** the shrunk per-mode gain against the current base, 2 seeds (4 if the margin is near the
   seed spread), same code version, same settings, one change.
4. **Baseline firming in parallel:** 2 more seeds of the current base and of SOAP, and SOAP + Kalman + the same selective decay
   (full), to separate what the decay and the blocked basis contribute.

## 5. Experiment audit: what was badly set up so far, and the rules from now on

| Flaw | Where | Effect | Fixed by |
|---|---|---|---|
| Learning rate not scaled when the batch changed | batch-128 run 1 | all methods looked worse; ours by more | rule: lr x sqrt(B / 64) for every method |
| Samples vs steps not decided before running | batch 128 | had to be settled after the fact | rule: matched samples by default, stated up front |
| Per-mode gain started at 1 with a slow rate | per-mode gain v1 | 4-6x worse at step 1000; finals 16-35 % worse | design in section 3 (layer gain until evidence exists) |
| Weakest estimator chosen without listing alternatives | per-mode gains, offline q/r check | conclusions about per-mode gains overstated | section 2; claims in section 1 downgraded |
| Fitted constant from one checkpoint (1500) | per-mode KronQ v1 | trust; it turned out not to bind | rule: no constants fitted on one checkpoint |
| Hard or two-category splits by curvature | stiff / bulk, two-gain blend | assumption the user rejected | rule: continuous, time-varying quantities only |
| No stability analysis of a feedback loop before running | explicit step prediction | NaN within 70 steps | rule: derive the loop's gain and its bound first |
| Mixed baselines in one table (exploration on / off, our / SOAP statistics, different decays) | several summaries | comparisons not like for like | rule: every table lists every difference from its control |
| Single-seed baselines | SOAP ablations (blocked SOAP 1 seed) | weak references | rule: >= 2 seeds; effects inside the seed spread are nulls |
| Mid-run numbers read as results | many | leads repeatedly faded | rule: finals only; mid-run labelled as such |
| Reimplementation not checked against the original first | Kalman reimplementation | a gain-ordering bug ran briefly | rule: feature-off must reproduce the control (bitwise or to rounding, explained) before any run |
| Short training only (10k steps, ~1.6 passes) | all comparisons | rankings may change with longer training | planned: 20k-40k-step comparison of base vs SOAP |
| SOAP lr not checked at a new batch | batch 128 | baseline possibly off its optimum | rule: same scaling rule for all; note it in the table |

Checklist before any run:
1. The question, and what each outcome would change, written down first.
2. A matched control in the same batch of runs: same code version, same settings, exactly one change.
3. >= 2 seeds; the seed spread reported; differences inside it called nulls.
4. Feature-off equivalence check passes (bitwise, or to rounding with the reason).
5. Any feedback loop (gain, prediction, decay) analysed for stability before it runs.
6. Every setting derived from a measured quantity, with the derivation written down; no constant fitted on one checkpoint.
7. Batch changes: lr x sqrt(B / 64) for every method, matched samples, stated in the table.
8. Finals only in conclusions; tables list every difference from the control.
