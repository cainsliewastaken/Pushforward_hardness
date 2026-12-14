# D4MSE.u1: why the pooled gain at SOAP's scale raises the squared-error loss at k = 150 and 300 (derivation from saved output; no run, no code)

Drafted by a theory-expert dispatcher fork (job 20261214-054124_D4MSE.u1_draft_e242, HEAD 5c8514b6). Opened by `bs_optimizer/records/facts/d4mse_onestep_s5.json`, difference 2. Unaudited. All readings: 1 seed, single problem, 4 states of one trajectory per loss, preliminary; oracle quantities (x read on D); gains are weight-basis stand-ins, never Theorem 12's χ_k. Φ₁ is a truncation (order 1, R dropped, kernel at θ) and one step: nothing here is about the best step, R or training.

RULINGS (BEST_STEP, verbatim): "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1) "Anything about more than one step or about the final loss." (§8, not proved)

## Decision (R-H00)
Next decision: whether DF80's rise at SOAP's scale c counts against the pooled gain target in the next derived memory-gain design on squared error. Result: it does not. The rise is the step being longer than twice its own line scale; a design reads its scale from the line optimum (THEORY Theorem 2.4, Proposition 5.12b) and takes no rate from SOAP. Which target wins at its own scale stays with D4MSE.m1.
Precision: at each state, whether c exceeds 2 s_b (below), with s_b to a few per cent.
Effort: small (arithmetic on arrays the D4MSE run saved).

## Needed? (R-H0a–c)
R-H0a theory: partly. `theory/THEORY.md` L518–L522 (corollary of Proposition 5.10) gives the criterion: batch steps at scale c raise the mean Φ₁ above no step iff c > 2 s_b. It gives no s_b at a state.
R-H0b knowledge: partly. `knowledge/facts/DF80.md` L38 open item (2) records that no scale or spread reading was made for squared error. `knowledge/facts/DF64.md` L6 has the split c/c_u and V on cross-entropy only.
R-H0c closed: not_tried. `closed/INDEX.md` L20 (OH5, on hold) compares gains over runs of several steps; it reads no line scale at SOAP's states.

## Premise (R-H0p)
The two squared-error readings set side by side are at different scales. DF80's A0 and A1 are both stepped at SOAP's c. DF24's two arms are each stepped at their own η* or line optimum (`knowledge/facts/DF24.md` L4–L9), on OH1 v4's trajectory and directions. THEORY L527: a comparison of gains states the scale at which each arm is stepped. So DF24 and DF80 do not contradict each other.

## Object (R-H1)
Per state and arm X (A0: gain 0.1; A1: pooled g*_I), batch steps d_b = −c G̃⁺[(1−g_b) m⁻ + g_b x̂_b], x = ∇L on D. With the run's arrays (`bench/d4_gain_split.py`, `phi_b`): mean Φ₁(c) = −cL + ½c²Q, L = mean_b[(1−g_b)·xd_m + g_b·xd_b], Q = mean_b[dᵀGd]/c². Line scale of the batch steps s_b = L/Q; own-scale decrease L²/(2Q). Line scale of the mean direction c_u = the run's η* on D (uncapped), V = c_u/s_b − 1 (THEORY L521).

## Derivation
**[exact for Φ₁; Theorem 2.4 and the corollary of Proposition 5.10]** at scale s the mean is Φ₁(s) = −sL(1 − s/(2 s_b)), so Φ₁(c) is positive (the loss model rises) iff c > 2 s_b; and c/s_b = (c/c_u)·(1 + V): how far SOAP's rate is past the mean direction's line optimum, times the batch scatter. ∎

## Readings (source: `$SCRATCH/hn_logs/bso_D4/onestep_mse_r1/results.json`, md5 c0e3bd460338d0a559290c92407219ec, and gain_k{150,300,500,550}.pt, md5 a4f2c990, e9ab6fd9, 27545a19, ff16adc4; CPU recompute, the recomputed Φ₁(c) equals the run's saved phi1_mean at every printed digit; the log `$SCRATCH/hn_logs/node/d4mse_onestep_s5.log`)

Squared error, pooled gain A1:

| k | s_b/c | c_u/c | V | Φ₁ change at c | real-loss decrease at c (DF80) |
|---|---|---|---|---|---|
| 150 | 0.383 | 0.648 | 0.69 | +1.077 | −0.933 |
| 300 | 0.324 | 0.547 | 0.69 | +0.934 | −0.855 |
| 500 | 0.561 | 1.069 | 0.91 | −0.0288 | +0.0200 |
| 550 | 1.235 | 2.090 | 0.69 | −0.0170 | +0.0186 |

1. s_b/c < ½ at k = 150 and 300 and nowhere else, which is where the loss rises. The sign of the real-loss decrease follows at all four states.
2. At k = 150 and 300 neither factor is enough alone. The mean direction is stepped 1.54 and 1.83 times past its line optimum, which would still lower Φ₁ (below 2); the scatter factor 1 + V = 1.69 takes the product to 2.61 and 3.08.
3. The fixed gain A0 has s_b/c = 1.23, 0.64, 0.82, 1.25: above ½ everywhere, so it lowers Φ₁ at c. Its step is shorter in the G metric: Q(A1)/Q(A0) = 13.2, 17.3, 7.6, 1.5 while L(A1)/L(A0) = 4.1, 8.7, 5.2, 1.5.
4. Cross-entropy (DF63, DF67; arrays `$SCRATCH/hn_logs/bso_D4/dump_u2/`): A1 has s_b/c = 0.89, 0.91, 1.35, 3.59, all above ½, with c_u/c = 2.00, 1.29, 1.60, 3.94 and V = 1.23, 0.42, 0.19, 0.10 (DF64's values). V is as large on cross-entropy at k = 150; what differs is that SOAP's c is short of the mean direction's line optimum there and past it on squared error at k = 150 and 300.
5. Each arm at its own batch line scale (Φ₁ decrease L²/(2Q), A0 → A1): squared error 0.525 → 0.671, 0.063 → 0.280, 0.021 → 0.074, 0.012 → 0.018 at k = 150, 300, 500, 550: the pooled gain is ahead at all four, the direction of DF24 at k = 300 and 500. Cross-entropy: 0.00231 → 0.01132, 0.00233 → 0.00354, 0.00087 → 0.00077, 0.00161 → 0.00144. This is Φ₁ on D, not the real loss; D4MSE.m1's A2s reads A1's real loss at s_b.

Classification (THEORY §6): most A1 batch steps at k = 150 are not shown inside R (2 of 64 inside the r_lin estimate; 56 of 64 at k = 300), so the rise there is "left R or unclassified"; no R is claimed.

## What this answers and what stays open
Answered at order 1: the rise is over-length of the pooled-gain step at SOAP's rate (items 1–2), and the difference from cross-entropy is in c_u/c (item 4). The difference from DF24 is the scale convention (Premise).
Open, not pursued here: why the mean direction's line optimum is below SOAP's rate on squared error at k = 150, 300 and above it on cross-entropy (the level of the line optimum in units of the rate, THEORY Proposition 5.12b, [open]; revive conditions as under Tb.u5 and Tb.u1.u1.u1); why V takes these values (DF64, [open]). DF24's early states (k = 60, 100, fixed gain ahead, cap-set) are not covered; they stay with R14.

## Changes
No theory statement changes: the corollary of Proposition 5.10 gives the result. No design change: a design reads its scale per step and takes no SOAP rate. No run, no code.

## Done means
Signed, the task closes as decided from the saved output named above; the readings of the two tables go to knowledge as a preliminary fact.

## Lookups
Theory relied on: Theorem 2.4; corollary of Proposition 5.10 (THEORY L518–L527); Theorem 4.13(1). Facts: DF80, DF63, DF64, DF67, DF24. No new mathematics.
