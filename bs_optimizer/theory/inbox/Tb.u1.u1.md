# Tb.u1.u1: SOAP's line-optimal level, the Muon–SOAP difference and the fall over steps: what theory and saved output can say

Drafted by the theory expert (job 20261214-045719_Tb.u1.u1_draft_042b, HEAD 47ddf1f). Opened by the knowledge fact record of `knowledge/inbox/2026-12-14_0348_theory_Tb.u5.md` (DF75), difference 1. Unaudited. Child of Tb.u1. A derivation and arithmetic on saved output: no run, no new code.

RULINGS (BEST_STEP, verbatim, the ones this task touches):
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)

SOAP and Muon are reference points measured to understand a scale effect; no ranking. CE only.

## Decision (R-H00)
Next decision: whether the three things Tb.u1 does not read need a measurement or change a design's scale rule (a schedule factor, a per-optimizer constant, or a scale carried across steps), or neither.
Precision: for the fall, which of slope or curvature carries most of it (a factor 1.5 between their changes); nothing finer.
Effort: small (arithmetic on the saved A5 output; CPU, seconds).
Result: **neither.** A design reads its scale at each state from that state's slope and curvature (Theorem 2.4), so none of the three enters it.

## Needed? (R-H0a–c)
R-H0a theory: partly. Theorem 2.4 gives the one-step scale of a direction (`theory/THEORY.md` L157); the level of a published optimizer's line-optimal rate and its change over steps are marked not derived (`theory/THEORY.md` L675, L885).
R-H0b knowledge: partly. DF75 has η†/η0 for SOAP by band and for Muon at two states, and lists why it is lower for Muon and why it falls as open (`knowledge/facts/DF75.md` L24). No fact splits the fall into slope and curvature.
R-H0c closed: not_tried. A3, the nearest closed row (Adam short of its line optimum on CE, `closed/INDEX.md` L24), is about Adam and was closed with its line optima not run.

## The premise (R-H0p): three different objects
1. **The level η†/η0** is a one-step quantity (η†, the best rate along the step at one state) divided by η0, which is chosen by the end loss of a 600-step run. No statement reaches η0 (§8). So the level in units of η0 is not a one-step object, and no one-step derivation gives it.
2. **The Muon–SOAP difference** is a ratio of two such levels, read on different trajectories, rates and line rules. It carries both η0's. A comparison of the two directions at one state would be a different object, and it ranks reference points.
3. **The fall over steps** compares different states. At each state the line optimum is one-step; how it changes from state to state depends on the path, which theory does not reach (§8). It can only be read.

## What one step gives
**[exact]** With d_k the step taken and w_k = d_k/φ_k the step per unit of relative rate (φ_k = η_k/η0), the line optimum of the loss along w_k is s = η†_k/η0.
**[truncation: the line cut at order 2]** η†_k/η0 = A_k/C_k, with A_k = −g·w_k (slope) and C_k = w_kᵀHw_k (curvature). At order 2 the fall of the level is the fall of A_k against the change of C_k. The sign and size of either change over steps is not derived.

## Reading from saved output (post hoc, not a prediction)
Saved rows: `$SCRATCH/hn_logs/bso_A5_line_r2/ce_s{5,6,7}.json` (md5 85436eb1, 0ab8f6ba, 32c2adc6; the run of F16, commit ac220ff; published SOAP, η0 = 0.025, 60 checkpoints per seed, set A of 1024 sequences). Per row, with φ = `eta`/0.025, D = `LB0` − `LB_sA` (decrease on set B at the scale s = `s_A` chosen on set A): a parabola through the line's value and zero-slope point at s gives a = 2D/s and c = a/s, so A = a/φ, C = c/φ². Its check: the same parabola predicts the decrease at s = 1 as D(2/s − 1/s²), against the saved `LB0` − `LB1` (rows with |s − 1| > 0.2).

Medians of 10 checkpoints per band; each cell is seeds 5 / 6 / 7.

| steps | η†/η0 | A (slope) | C (curvature) | ‖w‖ = ‖d‖/φ | check: predicted / measured decrease at s = 1 |
|---|---|---|---|---|---|
| 105–195 | 0.59 / 0.56 / 0.61 | 0.0129 / 0.0137 / 0.0147 | 0.0256 / 0.0240 / 0.0231 | 1.66 / 1.66 / 1.66 | 0.99 / 0.94 / 1.00 |
| 205–295 | 0.42 / 0.40 / 0.49 | 0.0107 / 0.0116 / 0.0116 | 0.0236 / 0.0281 / 0.0270 | 1.67 / 1.67 / 1.66 | 1.09 / 0.95 / 0.96 |
| 305–395 | 0.29 / 0.34 / 0.37 | 0.0079 / 0.0078 / 0.0090 | 0.0233 / 0.0232 / 0.0244 | 1.69 / 1.69 / 1.69 | 0.98 / 1.21 / 0.96 |
| 405–495 | 0.25 / 0.29 / 0.24 | 0.0077 / 0.0082 / 0.0069 | 0.0318 / 0.0293 / 0.0277 | 1.70 / 1.71 / 1.70 | 1.01 / 1.01 / 0.96 |
| 505–595 | 0.26 / 0.24 / 0.30 | 0.0089 / 0.0086 / 0.0088 | 0.0257 / 0.0325 / 0.0295 | 1.73 / 1.75 / 1.75 | 0.94 / 1.04 / 0.96 |

- From steps 105–195 to 405–495 the level falls by 2.0 to 2.6. The slope falls by 1.7 / 1.7 / 2.1 and the curvature rises by 1.24 / 1.22 / 1.20. The step's length per unit of relative rate stays at 1.66–1.71.
- **So on CE, over steps 105–495, most of SOAP's fall is the slope along its own step getting smaller, not the step getting longer or the curvature along it getting larger** [truncation: parabola; 3 seeds; preliminary].
- The parabola check holds in the band medians (0.94–1.21) and fails at single checkpoints (predicted/measured from −0.9 to 7.3 where the decrease at s = 1 is near 0). Only band medians are read. s_A is on a 45-point log grid (ratio 1.17 between points), R membership is not checked (F16).
- **Why the slope falls is not decided.** Two candidates, neither separated by saved output: the gradient signal shrinking against batch noise along the step (Proposition 5.10's noise term), and the signal itself shrinking. No decision reads which.

**Muon.** The same split cannot be read at state 150 from DF70: the parabola through its line optimum (s = 0.3522, F decrease 1.8107e-2) predicts −4.3e-2 at s = 1 against −1.50e-2 measured, so orders above 2 matter there. Tb.u1's run prints a and c along Muon's step at states 150 and 500; that reading belongs to Tb.u1.

## Reading rule and revive triggers
Closed as decided, no run: (1) the level in units of η0 is not a one-step object; (2) the Muon–SOAP difference is a ratio of two such levels and no decision reads it; (3) the fall of SOAP's level is mainly a falling slope along its step, a reading recorded from saved output.
It opens again if (T1) a design contract multiplies its per-step scale by a schedule factor or a per-optimizer constant, or (T2) a design contract carries its scale across steps (Proposition 5.12a's estimator) and needs the cause of the drift.

## Done means
This note is signed; Tb.u1.u1 closes from the saved output; the knowledge record takes the table and the sentence on the slope as a preliminary, post hoc reading added beside DF75. Parts (1) and (2) stay **[open]** in `theory/THEORY.md` Proposition 5.12b with this note cited.

## Recompute (CPU, seconds)
`python3 -I -c` over the three files: per row D = LB0 − LB_sA, s = s_A, φ = eta/0.025, A = 2D/(s·φ), C = 2D/(s·φ)², level = eta_line/0.025, ‖w‖ = dnorm/φ; median of each over the 10 rows of a band (all rows have D > 0); check = median of D(2/s − 1/s²)/(LB0 − LB1) over rows with |s − 1| > 0.2.

## Lookups
Theory relied on: Theorem 2.4, Proposition 5.10, Proposition 5.12b. Facts: DF75, DF70, F16. Tried before: Tb.u5 (the levels and the identity), A3 (closed). Assets reused: the A5 line output. Movement: a new reading (slope/curvature split) of saved output; no stuck loop.
