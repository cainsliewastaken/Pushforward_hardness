# Tb.u3: why are published SOAP's late CE steps short of their line optimum while tuned Muon's step at state 500 is longer than its own?

Drafted by the theory expert (dispatcher fork, job 20261214-032958_Tb.u3_draft_f8e1). Opened by `bs_optimizer/records/facts/tb_ce.json`, difference 4 (F3, F16, DF70). Unaudited.
HEAD: 540c93f.

RULINGS (BEST_STEP, verbatim, the ones this task touches):
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)
Everything here is one step at one state on a given direction. Nothing is said about which rate or schedule ends lower.

## Restatement
Goal: the highest accuracy per flop, no bar. SOAP and Muon are reference points. F3/F16 find SOAP's late CE steps short of the real-loss line optimum; DF70 finds Muon's step at state 500 longer than its own. This task says what the two numbers share and where they differ.

## Decision (R-H00)
Next decision: whether to open a design or why task on SOAP's late "short" steps against Muon (to treat the late shortness as a defect of SOAP's direction, or a gain to borrow from Muon), or to close difference 4.
Precision: whether the line-optimum rate stays within a factor of about 2 late in the run while the scheduled rate falls by about 10 times.
Effort: small (no run; two saved outputs and one identity).
Stop condition: the table below, and the matched-schedule ratio SOAP/Muon.

## Needed? (R-H0a–c)
R-H0a theory: partly. Theorem 2.4 (`theory/THEORY.md` L157) gives the order-1 line scale of a direction and Theorem 2.6 (L175) the line objective at all orders; neither derives a schedule, which §9 lists as not proved (L851).
R-H0b knowledge: partly. F16 (`knowledge/facts/F16.md` L11), F3 (`knowledge/facts/F3.md` L5) and DF70 (`knowledge/facts/DF70.md` L31) state s_line and that no fact explains the contrast. `bench/a5_f3log.py` (L4) defines decay × s_line; no fact reports it.
R-H0b products: everything needed is saved: `$SCRATCH/hn_logs/bso_A5_line_r2/ce_s{5,6,7}.json` (md5 85436eb1…, 0ab8f6ba…, 32c2adc6…; per checkpoint s_A, rate, linearised edge) and `$SCRATCH/hn_logs/bso_Tb/ce/s{150,500}/results.json` (md5 03f44fd9…, afd2ca76…; s_line and the call's rates).
R-H0c closed: not_tried. No entry of closed/ asks it. A3 (closed) is Adam's case, a different optimizer.
So the task is: a reading of saved output through one identity. No run.

## What theory gives [exact]
At a state reached after k−1 steps, a step that is linear in its rate is d = dec(k)·v, v the step at the peak rate and dec(k) = 1 − (k−1)/K the schedule. This holds for published SOAP and for Muon with its auxiliary Adam at weight decay 0, both groups decayed alike. The line optimum along d is the line optimum along v, so
  s_line(k) = s̃(k) / dec(k),
s̃(k) the line optimum in multiples of the peak-rate step (a property of the loss at the state and the direction). So s_line > 1 ("short") iff s̃ > dec, and s_line < 1 ("long") iff s̃ < dec. The sign compares a measured property of the state with an imposed number. It is not by itself a statement about the direction.

## Reading (from the saved outputs; read while drafting)
SOAP, CE, rate 0.025, K 600, seeds 5–7, 10 checkpoints per window and seed; s̃ = s_A·dec (grid uncapped, chosen on set A):

| steps | dec (middle) | s̃ median [min, max] | median s_A |
|---|---|---|---|
| 5–95 | 0.92 | 0.956 [0.525, 1.689] | 1.040 |
| 105–195 | 0.75 | 0.600 [0.250, 0.893] | 0.789 |
| 205–295 | 0.59 | 0.434 [0.250, 0.713] | 0.732 |
| 305–395 | 0.42 | 0.330 [0.024, 0.602] | 0.789 |
| 405–495 | 0.25 | 0.255 [0.130, 0.413] | 1.000 |
| 505–595 | 0.09 | 0.265 [0.139, 0.400] | 2.770 |

From step 405 s̃ stays at about 0.26 while dec falls from 0.33 to 0.01. s_A passes 1 where dec drops below s̃, about step 450; F16's k_x = 495 is the first checkpoint after which it stays above 1. F3's 1.9 up to 8 (rate 0.02) is the same division: 1.9 at step 505 is s̃ = 0.30, and 6.5 at step 565 is s̃ = 0.39.

Muon, seed 5, pair (0.04, 0.16), line optimum on its own set A, not cap-set:

| state | dec at the call | s_line | s̃ = s_line·dec |
|---|---|---|---|
| 150 | 0.75 | 0.3522 | 0.264 |
| 500 | 0.167 | 0.5287 | 0.088 |

At matched schedule positions SOAP's s_A over Muon's s_line is 1.9–2.2 near step 150 (SOAP 0.67–0.79 at 145, 155) and 2.4–4.5 near step 500 (SOAP 1.26–2.37 at 495, 505). At step 500 Muon's s̃ (0.088) is below dec (0.167); SOAP's (about 0.26) is above it.

## Answer
1. [exact identity plus the reading] SOAP's late "short" steps are the linear decay passing below a line optimum that stops falling. In peak-rate units SOAP's late line optimum is not larger than earlier: it is smaller than in every window before step 405 and level with 405–495.
2. The opposite sign for Muon at state 500 is not a late-phase difference in kind. Muon's tuned peak pair sits further above its own one-step line optimum than SOAP's peak rate does, by about 2 times at step 150 already and 2–4 times at step 500. Under one common schedule that factor puts Muon's s_line below 1 where SOAP's is above 1.
3. Not explained, and not pursued: why end-loss tuning picks a peak rate that far above the one-step line optimum for Muon and less for SOAP. It concerns many steps and the final loss (BEST_STEP §8). F17 is consistent with it (taking SOAP's tail steps at the line optimum ended higher, 2 admissible seeds) and derives nothing. Why s_line < 1 at state 150 for Muon's whole step is Tb.u1's question.
Decision: close difference 4. No task treats SOAP's late shortness as a gain to take over from Muon. A design's scale target stays s* read at the state (Propositions 5.10, 5.12a), not a multiple of either schedule. Revive: a design proposes a prescribed step scale or schedule in place of a per-step reading.

## Limits
Different trajectories, seeds (SOAP 5–7, Muon 5 only), line sets and line searches (SOAP: 45-point log grid, step ratio 1.17, no cap; Muon: refined, inside 0.999·ρ̂₃₂). Two Muon states. SOAP's R membership was not tested with a root test; s_A times the linearised source rate is 0.05–0.22 at the 33 checkpoint rows from step 495, so the line optima lie inside the linearised edge **[truncation: linearised rates; not R]**. Preliminary. The states themselves depend on the schedule: nothing is said about s_line under a constant rate.

## Predictions
None: the saved values were read while drafting, so no forecast is possible. P0 (exact): s_line·dec is unchanged by rescaling the peak rate at a fixed state.

## Done means
Signed, the task closes as decided from the saved outputs; the two tables are reproduced by reading `s_A`, `eta_line` (s̃ = eta_line/0.025) and `edge_lin` from the three A5 files and `s_line` and `lr_M_call` from the two Tb files (dec = lr_M_call/0.04). The result is submitted as one fact beside F16 and DF70.

## Lookups
Theory relied on: homogeneity of a line search in the step's length (Theorems 2.4, 2.6); §9 (no schedule rule). Facts: F3, F16, F17, DF70. Tried before: none. Movement history: new task from fact difference 4; no stuck loop.
