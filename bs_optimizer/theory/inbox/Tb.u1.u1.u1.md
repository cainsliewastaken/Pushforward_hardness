# Tb.u1.u1.u1: on MSE, SOAP's line-optimal level and the split of its fall over steps into slope and curvature

Drafted by the theory expert (job 20261214-050650_Tb.u1.u1.u1_draft_ea36). Opened by `records/facts/bs_optimizer/knowledge/inbox/2026-12-14_0414_theory_Tb.u7.md.json`, difference 1. Unaudited. Child of Tb.u1.u1, whose CE reading this repeats on MSE. Arithmetic on saved output: no run, no new code.

RULINGS (BEST_STEP, verbatim, the ones this task touches):
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)

SOAP is a reference point measured to understand a scale effect; no ranking. MSE only.

## Decision (R-H00)
Next decision: whether SOAP's MSE level, or what its fall is made of, needs a measurement or changes a design's scale rule (a schedule factor, a per-optimizer constant, or a scale carried across steps), or neither.
Precision: for the fall, which of slope or curvature carries it (a factor 1.5 between their changes); nothing finer.
Effort: small (arithmetic on two saved JSON files; CPU, seconds).
Result: **neither.** A design reads its scale at each state from that state's slope and curvature (Theorem 2.4), so none of this enters it.

## Needed? (R-H0a–c)
R-H0a theory: partly. Theorem 2.4 gives the one-step scale of a direction (`theory/THEORY.md:157`); the level of a published optimizer's line-optimal rate and its change over steps are not derived (`theory/THEORY.md:677`, `theory/THEORY.md:887`).
R-H0b knowledge: partly. DF77 has SOAP's MSE η†/η0 at steps 145, 165, 185, 505 (rate 0.01) and lists why it falls as open (`knowledge/facts/DF77.md:26`). No fact splits the fall into slope and curvature on MSE.
R-H0c closed: not_tried. A3, the nearest closed row (Adam against its line optimum, CE and MSE, `closed/INDEX.md:24`), is about Adam.

## The premise (R-H0p)
As in Tb.u1.u1, and none of it depends on the loss. The level η†/η0 divides a one-step quantity by η0, chosen by the end loss (§8): not a one-step object. The fall compares different states along a path: it can be read, not derived.

## What one step gives
**[exact]** With d_k the step taken and w_k = d_k/φ_k (φ_k = 1 − (k−1)/600), the line optimum along w_k is s = η†_k/η0.
**[truncation: the line cut at order 2]** η†_k/η0 = A_k/C_k, A_k = −g·w_k, C_k = w_kᵀHw_k. Per unit length of the step: η†_k/η0 = a_k/(h_k‖w_k‖), a_k = A_k/‖w_k‖, h_k = C_k/‖w_k‖². Which of slope or curvature "carries" the fall depends on which pair is meant; both are printed.

## Reading from saved output (post hoc, not a prediction)
`$SCRATCH/hn_logs/bso_diag/mse-soap-0.01.json` (md5 e73ed5be) and `mse-soap-0.03.json` (md5 2e2e68ee): published SOAP, seed 5, one run per rate, MSE, `bench/diag.py`. **Neither rate is the tuned one (0.015).** Per row, D = `L0` − `Lbest` at s = `s_best`, a = 2D/s, c = a/s, A = a/φ, C = c/φ². Rows with `s_best` at the grid's top (min(8, 0.999/`edge_lin`)) are caps and are dropped: every row before step 145 (rate 0.01) and before step 245 (rate 0.03). Medians per band.

| rate | steps | rows | η†/η0 | A | C | ‖w‖ | a = A/‖w‖ | h = C/‖w‖² |
|---|---|---|---|---|---|---|---|---|
| 0.01 | 145–185 | 3 | 1.39 | 0.719 | 0.623 | 0.880 | 0.816 | 0.700 |
| 0.01 | 205–285 | 5 | 0.469 | 0.332 | 0.662 | 0.721 | 0.477 | 1.275 |
| 0.01 | 405–485 | 5 | 0.178 | 0.139 | 1.050 | 0.691 | 0.203 | 2.199 |
| 0.03 | 245–285 | 3 | 0.347 | 0.679 | 2.129 | 1.998 | 0.340 | 0.554 |
| 0.03 | 405–485 | 5 | 0.154 | 0.423 | 2.689 | 1.932 | 0.219 | 0.722 |
| 0.03 | 505–585 | 5 | 0.069 | 0.277 | 4.057 | 2.054 | 0.134 | 0.969 |

Changes from the earlier band to the later (slope falls by; curvature rises by):

| comparison | level falls by | A, C | a, h |
|---|---|---|---|
| 0.01, 145–185 → 405–485 | 7.8 | 5.2, 1.69 | 4.0, 3.1 |
| 0.01, 205–285 → 405–485 | 2.6 | 2.4, 1.59 | 2.35, 1.72 |
| 0.03, 245–285 → 405–485 | 2.25 | 1.61, 1.26 | 1.55, 1.30 |
| 0.03, 245–285 → 505–585 | 5.1 | 2.45, 1.91 | 2.55, 1.75 |

- **On MSE both change: the slope along SOAP's step falls and the curvature along it rises.** The slope's change is the larger in all four comparisons, but by a factor 1.5 or more only in some: in A against C for the two rate-0.01 comparisons (3.1, 1.5), and in neither rate-0.03 comparison (1.28, 1.28); per unit length it is 1.19 to 1.46 everywhere. So at the stated precision **neither is shown to carry the fall** [truncation: parabola; 1 seed per rate; untuned rates; preliminary].
- This differs from Tb.u1.u1's CE reading (tuned rate, 3 seeds), where the slope fell 1.7–2.1 and the curvature rose 1.22–1.24. The two are not like for like (rate, line set, line rule, bands), so no cause of the difference is read.
- Parabola check: the predicted decrease at s = 1, D(2/s − 1/s²), over the measured `L0` − `L1` for rows with |s − 1| > 0.2 has band medians 0.82–1.07 and single rows from −1.4 to 1.6. Only medians are read.
- Limits: the line is chosen and scored on the same 1024 fresh sequences (D biased upward; one parameter on a grid of ratio 1.17); the grid stops at the linearised edge (a truncation, not R's membership); the saved run has no recorded commit (F3); 3–5 rows per band.

## Reading rule and revive triggers
Closed as decided, no run: (1) the level in units of η0 is not a one-step object; (2) no decision reads what SOAP's MSE fall is made of; the split is recorded from saved output as "both, neither shown to carry it".
It opens again if (T1) a design contract multiplies its per-step scale by a schedule factor or a per-optimizer constant, or (T2) a design contract carries its scale across steps (Proposition 5.12a's estimator) and needs the cause of the drift on MSE.

## Done means
This note is signed; Tb.u1.u1.u1 closes from the saved output; the knowledge record takes the two tables and the sentence "both change, neither shown to carry the fall" as a preliminary, post hoc reading added beside DF77. The level and the cause of the fall stay **[open]** (`theory/THEORY.md:677`).

## Recompute (CPU, seconds)
`python3 -I -c` over the two files: per row top = min(8, 0.999/edge_lin), drop rows with s_best = top; D = L0 − Lbest, φ = 1 − (k−1)/600, w = dnorm/φ, A = 2D/(s·φ), C = 2D/(s·φ)², level = s·φ, a = A/w, h = C/w²; median of each over the rows of a band; a comparison divides two bands' medians.

## Lookups
Theory relied on: Theorem 2.4, Proposition 5.12b. Facts: DF77, DF75, F3. Tried before: Tb.u1.u1 (CE), Tb.u7 (MSE levels), A3 (closed, Adam). Assets reused: `bso_diag` MSE files. Movement: a new reading (MSE slope/curvature split) of saved output; no stuck loop.
