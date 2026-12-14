# Tb.u7: why published SOAP's MSE steps at 145–185 are short of their line optimum (rate 0.01) while tuned Muon's whole step at state 150 is longer than its own

Drafted by the theory expert (job 20261214-035141_Tb.u7_draft_afd3). Opened by `bs_optimizer/records/facts/tb_mse.json`, difference 6. Unaudited. A derivation from saved output: no run, no code.

RULINGS (BEST_STEP, verbatim, the ones this task touches):
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)

SOAP and Muon are reference points measured to understand a scale effect; no ranking. MSE only (CE: Tb.u3, Tb.u5).

## Decision (R-H00)
Next decision: whether this difference calls for a measurement or a design change (a schedule factor or a per-optimizer correction on a design's scale), or none.
Precision: the sign of (rate used − line-optimal rate) at the compared states; levels to a factor 1.5.
Effort: small (arithmetic on the saved diag output and on DF71; CPU, seconds).
Result: **none.** A design takes its scale per step from the line optimum (Theorem 2.4) with no schedule factor, so the mechanism below does not enter it.

## Needed? (R-H0a–c)
R-H0a theory: partly. The one-step scale of a direction is given (`bs_optimizer/theory/THEORY.md:157`) and the split of s_line into line-optimal rate and schedule is an identity (`bs_optimizer/theory/THEORY.md:665`); the level of the line-optimal rate is not derived (`bs_optimizer/theory/THEORY.md:879`).
R-H0b knowledge: partly. F3 (`bs_optimizer/knowledge/facts/F3.md:6`) and DF71 (`bs_optimizer/knowledge/facts/DF71.md:34`) hold the two readings. Neither writes them against the schedule.
R-H0c closed: not_tried. A3, the nearest closed row (Adam, CE against MSE, `bs_optimizer/closed/INDEX.md:24`), was closed without its line-optimum test.
Premise (R-H0p): holds at steps 145–185. At step 125 the 2.15 is the grid's cap (item 2), not a minimum found inside the grid.

## Derivation
1. **[exact]** Proposition 5.12b: with published steps linear in the rate, η_k = η0·φ_k the rate used (φ_k = 1 − (k−1)/600) and η†_k the line-optimal rate along the same step,
   s_line(k) = (η†_k/η0) / φ_k.
   "Short" means φ_k < η†_k/η0; "long" means φ_k > η†_k/η0.
2. **SOAP [measured, 1 seed, rate 0.01, preliminary].** From `$SCRATCH/hn_logs/bso_diag/mse-soap-0.01.json` (md5 e73ed5be), rows `s_best`, `edge_lin`. The grid's top is min(8, 0.999/edge_lin) (`bs_optimizer/bench/diag.py:113`); this saved run has no `hit` field, so a row is called capped when `s_best` equals the top.

   | step | φ | s_line | η†/η0 = s_line·φ | capped |
   |---|---|---|---|---|
   | 125 | 0.793 | 2.154 | 1.71 | yes |
   | 145 | 0.760 | 1.827 | 1.39 | no |
   | 165 | 0.727 | 2.237 | 1.63 | no |
   | 185 | 0.693 | 1.118 | 0.78 | no |
   | 205 | 0.660 | 1.000 | 0.66 | no |
   | 505 | 0.160 | 0.916 | 0.15 | no |

3. **Muon [measured, DF71, 1 seed, preliminary].** Whole step s_line 0.4808 at state 150 (φ = 0.75: its call used lr_M 0.03 of 0.04) and 0.5014 at state 500 (φ = 1/6). So η†/η0 = 0.36 and 0.084 by item 1.
4. **The comparison.** At steps 145–165, SOAP's η†/η0 (1.4–1.6) is above the schedule's factor (0.73–0.76): short. Muon's at state 150 (0.36) is below it (0.75): long. The difference is the level of each step's line optimum in units of its own η0, about 4 times apart here; the schedule's factor is the same to within 0.03. At step 185 SOAP's level is 0.78, 2 times Muon's, and the step is near its optimum (s_line 1.1).
5. **The rate 0.01 is not SOAP's tuned one** (MSE 0.015, F1c). Dividing SOAP's η†/η0 by 1.5 gives 0.93, 1.09 and 0.52 at steps 145, 165, 185, against φ = 0.76, 0.73, 0.69. This is arithmetic on the 0.01 run's states only: a run at 0.015 visits other states, so it does not give the sign of SOAP's tuned step.

## F3's early MSE line "2–60× too long" is not a line optimum (already on record: q1.r1.m1)
`bs_optimizer/active/inbox/2026-12-14_q1.r1.m1.md:12` already states this from the same saved file. At steps 5–125 every `s_best` equals the grid's top (step 25: s_line 0.0168 = 0.999/59.56). At steps 5–105 the point s = 1 lay outside the grid, and at steps 25–105 it lowered the loss 2 to 52 times more than the top did (`frac`). So these values are caps, and "the step was 2–60× longer than its line optimum" does not follow (`bs_optimizer/knowledge/facts/F3.md:6`). The uncapped optimum is q1.r1.m1's run q1m1_line_s5 (planned, not run); until then it is not measured. The relabel of F3, AF1, their INDEX lines and the summaries is q1.r1.m1's OWED line (`bs_optimizer/active/gates/notes/q1.r1.m1_knowledge.md:35`); this task adds nothing to it.

## What this does not explain, and why no task follows
- **Why the two levels differ, and why each falls over the run.** Not derived (`theory/THEORY.md` L879). No decision reads either, since a design reads its scale at each state.
- **Why the tuned η0 sits where it does.** Chosen by the end loss (F1c, MF3); BEST_STEP §8 reaches nothing of that.
- **Limits.** Not like for like: other trajectories; SOAP's line set is 1024 fresh sequences with the grid capped at the linearised edge (a truncation, not R's membership), Muon's is DF71's set A inside 0.999·ρ̂32 and not cap-set. SOAP's saved run has no recorded commit (F3). One seed each. The numbers carry no statement about the loss after more than one step.

## Reading rule and revive triggers
Closed as decided: the difference is each optimizer's line-optimal rate in units of its own η0 against the same decay factor (item 4). It opens again if (T1) a design contract multiplies its per-step scale by a schedule factor (`bench/bso.py` `decay=1`, or `eta='sched'` on a design arm), or (T2) a Tb MSE run gives an s_line that item 1 cannot state (a capped or uncomputable line optimum on the whole step).

## Done means
This note is signed; Tb.u7 closes from the saved output. The knowledge record cites items 1–5. The correction of F3's capped line is carried by q1.r1.m1's OWED line, not by this task. `bs_optimizer/active/inbox/2026-11-30_A1-T-rootlin-rev2_T-a.md:3` cites F2's multiple of the linearised edge, not a line optimum; it stands.

## Recompute (CPU, seconds)
`python3 -I -c` over `mse-soap-0.01.json`: for each row, top = min(8, 0.999/edge_lin), φ = 1 − (k−1)/600, print `s_best`, `s_best·φ`, `s_best == top`.

## Lookups
Theory relied on: Theorem 2.4, Proposition 5.12b. Facts: F1c, F3, DF71, MF3. Contract: q1.r1.m1 (holds the capped-grid reading). Tried before: A3 (closed, not run). Movement: first contract for this difference (MSE counterpart of Tb.u5).
