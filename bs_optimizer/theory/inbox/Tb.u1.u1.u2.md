# Tb.u1.u1.u2: why Muon's end-loss-tuned rates sit off the per-group one-step line optima (MSE, states 150 and 500)

Drafted by the theory expert's dispatcher fork (job 20261214-063405_Tb.u1.u1.u2_draft_6995). Opened by difference 1 of `bs_optimizer/records/facts/tbu1_mse.json` (task Tb.u1, fact DF85). Decided from saved output: no run, no code. Muon is a reference point measured to understand a scale effect; no ranking. HEAD d4f58d8e.

RULINGS (BEST_STEP, verbatim, the ones this task touches):
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)

## Restatement
At states 150 and 500, DF85 reads Muon's aux part longer than its own line optimum and its Muon part shorter, at the rates tuned on end loss (lr_M 0.04, aux 0.08). The task asks why. It splits into what one step says about the two rates, and the link from that to the 600-step loss.

## Decision (R-H00)
Next decision: whether this difference needs a run, or changes a design's scale rule (one scale or one per group; a rate taken from Muon), or neither.
Precision: the side of 1 on which each group's one-step best multiplier lies, with what is held stated; a yes or no on each revive trigger.
Effort: small (arithmetic on saved output; CPU, seconds).
Result: **neither.** No run.

## Needed? (R-H0a–c)
R-H0a theory: partly. The one-step dependence on one group's rate with the other part taken is an identity (`theory/THEORY.md:699`); why the 600-step loss depends on the rate is not covered (`theory/THEORY.md:705`, `theory/THEORY.md:901`).
R-H0b knowledge: partly. The one-step optima of each part and of the joint two-scale step are measured (`knowledge/facts/DF85.md:11`, `knowledge/facts/DF85.md:12`, `knowledge/facts/DF85.md:20`), and the tuned pair by end loss (`knowledge/facts/MF3.md:14`). No fact has the Muon part's scale with the aux part taken, and none links either to the end loss.
R-H0c closed: not_tried. No attempt at the link has been made; the Tb row of `closed/INDEX.md` is a task done at (c), not a research closure.

## The premise (R-H0p): "the Muon part is shorter than its line optimum" depends on what is held
"The line optimum of a part" is not one object for a step with two rates. With d = d_μ + d_a, a_x = −g·d_x, c_xy = d_xᵀG d_y **[truncation: order 1, R dropped, kernel at θ]**, DF85 gives:

| multiplier on the call's rate | held | state 150: Muon / aux | state 500: Muon / aux | object |
|---|---|---|---|---|
| a_x/c_xx | other part at 0 | 1.559 / 0.630 | 1.495 / 0.608 | the ratios the question cites; the part stepped from θ alone |
| (a_x − c_μa)/c_xx | other part taken at the tuned rate | **0.099** / 0.421 | **0.294** / 0.428 | the one-step dependence on this rate (Proposition 5.12c) |
| order-1 joint optimum, length then read on the real line | both free | 1.107 / 0.526 | 0.865 / 0.383 | the two-rate step; direction order 1 |
| one common multiplier (real line) | ratio of rates fixed | 0.481 / 0.481 | 0.501 / 0.501 | the whole step's line optimum |

- The first row is not the dependence of the loss on a group's rate at the tuned pair: the other part is absent from it. By Proposition 5.12c the dependence is the second row. **There both parts are longer than their one-step best, at both states.** The Muon part is not shorter.
- **Check on the real loss (saved, set F, no SE of the differences).** For a quadratic line, adding a part at multiplier 1 raises the loss iff its best multiplier is below ½. Adding d_μ to d_a: dec_F(d) − dec_F(d_a) = 0.212984 − 0.343985 = −0.131 (150), 0.014154 − 0.019029 = −0.0049 (500): it raises the loss. Adding d_a to d_μ: 0.212984 − 0.399114 = −0.186 and 0.014154 − 0.026343 = −0.0122: the same. Both agree with the second row.
- **Why the two rows differ [order 1].** The cross term c_μa is positive (0.530 at 150, 0.0313 at 500) and takes up 0.94 (150) and 0.80 (500) of the Muon part's slope a_μ: most of what d_μ would gain alone, d_a has already gained.
- The joint optimum keeps the Muon multiplier within 14 % of 1 and puts the aux multiplier at 0.38–0.53. DF85's outcome B says the two-scale step is worth only 0.024 / 0.048 of the one-scale decrease more than one common multiplier near 0.48–0.50, which halves the Muon rate. So the one-step loss on F pins the Muon rate alone weakly: the two choices differ by about 2 in that rate and by under 5 % in decrease.

## Why the one-step ratios are what they are
- Each part's alone optimum is its slope over its Gauss–Newton curvature to the contract's factor, residual curvature changing little (DF85). Higher orders and residual curvature are not the cause there.
- Why a_μ, c_μμ and c_μa take these values at these states is a property of Muon's direction after its own path. No statement derives them **[open]**; no decision reads them, since a design reads its own slope and curvature at each state.

## The link to the tuned rates
A tuned rate is the initial rate of a 600-step run, chosen by end loss under a linear decay; the multipliers above are on one call at one state of the run it produced. A different rate gives different states from step 1 on, and no statement relates the two (§8). This is the CHARTER's target cause (L409): the two objects differ. No one-step measurement reads the second object, so none is proposed.

## Reading rule and revive triggers
Closed as decided from saved output. No design takes a rate from Muon, and a design reads its scale at each state from the line optimum (Theorem 2.4) under the edge of R. DF85's outcome B stands: this note opens no per-group candidate. A design that does set two rates reads them jointly or conditionally, never each part alone.

R8's end-loss part and R11 stay **requested** (not answered). Triggers, as Tb.u6.u1 read them: (T2) a design contract sets two coupled rates for different parameter groups: not met (Tb.u1 MSE read outcome B; no `tbu1_ce` record at this HEAD). (T3), (T4) per-problem Muon tuning on BENCH2: not met (none has run). (T1), (T5) cannot fire. This task adds no trigger.

## Done means
This note is signed; Tb.u1.u1.u2 closes from the saved output. For `theory/THEORY.md`, under Proposition 5.12c: this note cited, with the second row and its scope. For knowledge: the table's second row as arithmetic on DF85 (preliminary, MSE, 1 seed, 2 states, order 1), and on the open line about the s = 1 step in `knowledge/SUMMARY.md`: "shorter than that of its Muon part" holds with the aux part held at 0, not with it taken (MSE).

Scope: MSE, seed 5, states 150 and 500, one step, preliminary. CE is Tb.u1's `tbu1_ce`, not read here.

## Recompute (CPU, seconds)
Inputs: DF85's a and c of d_μ and d_a and c_μa (`$SCRATCH/hn_logs/bso_Tb/u1_mse/results.json`, md5 a19427d4; `$SCRATCH/hn_logs/node/tbu1_mse.log`). Second row: (a_μ − c_μa)/c_μμ and (a_a − c_μa)/c_aa. Third row: solve [[c_μμ, c_μa], [c_μa, c_aa]] s = (a_μ, a_a), giving (0.920, 0.438) and (0.976, 0.432), times DF85's s_two (1.20265, 0.886605).

## Lookups
Theory relied on: Theorem 2.4; Proposition 5.12c. Facts: DF85, DF71, MF3, DF84. Tried before: Tb.u4, RUN.u4, Tb.u6.u1 (the same link, deferred). Assets reused: Tb.u1's MSE output. Movement: a correction of the question's premise (the conditional Muon multiplier) from saved output; no stuck loop.
