# Tb.u4: does the dependence of Muon's end loss on its auxiliary Adam rate need a task beyond R8 and R11?

Drafted by the theory expert (job 20261214-033022_Tb.u4_draft_4837). Opened by `bs_optimizer/records/facts/tb_ce.json`, difference 5 (the record is held in the swarm's quarantine; its DF70 is at `knowledge/facts/DF70.md`). Derivation and lookup only: no run, no code. Unaudited.
HEAD: 2684b2b.

RULINGS (BEST_STEP, verbatim, the ones this task touches):
- "Anything about more than one step or about the final loss." (§8, not proved)
Muon is a reference point measured to understand a scale effect; no ranking.

## Restatement
Goal: the highest accuracy per flop, no bar. Tb reads one step at Muon's tuned pair. The end loss depends strongly on the auxiliary rate (MF3), and that dependence over 600 steps is already requested (R8; its interaction with lr_M, R11). This task checks those requests before anything new is opened.

## Decision (R-H00)
Next decision: whether a separate task on the rate dependence over training is opened now, or R8's end-loss part and R11 stay requested with stated revive triggers.
Precision: yes or no on each trigger, from existing records; no number is measured.
Effort: small (this note).
Result: **no new task.** R8 and R11 stay requested; the triggers are listed below.

## Needed? (R-H0a–c)
R-H0a theory: partly. Theory gives the one-step scale along a direction (Theorem 2.4, `theory/THEORY.md` L157–L159) and nothing about more than one step or the final loss (`theory/THEORY.md` §9, L848; BEST_STEP §8).
R-H0b knowledge: partly. MF3 (`knowledge/facts/MF3.md`) has the end losses against both rates (3 seeds). DF70 (`knowledge/facts/DF70.md`) has the one-step parts at the tuned pair on CE (1 seed, states 150 and 500). No fact has a reading that links either rate to the end loss.
R-H0c closed: not_tried. No closed direction asks why the end loss depends on the rate.
Active: Tb (R8's step-level part; its k = 300 and MSE full-size states have not run), Tb.u1 (why s = 1 passes the line optimum; running).

## The requests, as they stand
- **R8** (`active/inbox/2026-11-30_1303_knowledge-admin-km_R-S2-requests.md` L44): answered by T-b, which is Tb (`active/inbox/2026-11-30_1301_active-admin-am_routing-proposals.md` L19). Tb claims a partial answer: the step at one pair; "the rate dependence over training stays open" (Tb rev 2.2, Why question).
- **R11** (`active/inbox/2026-11-30_1609_knowledge-admin-km2_R-S2-requests-R10-R11.md` L13): covered in part by Tb, the rest not needed now, with a revive trigger (`active/inbox/2026-11-30_1612_active-admin-am2_R10-R11-answer.md` L12–L15).

## What can be said from theory and the existing numbers
1. **[exact]** At a fixed state and optimizer state the aux step d_a is linear in this call's aux rate (no weight decay), and d = d_μ + d_a. So the aux rate's one-step dependence, with the Muon part taken too, is the line s ↦ L(θ + d_μ + s·d_a), s the multiplier on the tuned aux rate. It is not the line s ↦ L(θ + s·d_a) that Tb's s_line(d_a) reads.
2. **[exact for Φ₁; R dropped, kernel at θ]** With a_x = −g·d_x, c_xy = d_xᵀG d_y and c_aa > 0:
   Φ₁(d_μ + s d_a) − Φ₁(d_μ) = −s (a_a − c_μa) + ½ s² c_aa,
   so the order-1 best multiplier given the Muon part is s*_{a|μ} = (a_a − c_μa)/c_aa = s*_GN(d_a) − c_μa/c_aa. At one step the whole of the lr_M × aux interaction that R11 names is the term c_μa (and the same with the roles exchanged for lr_M). Tb.u1 prints a_a, c_μa and c_aa at states 150 and 500 of both losses, so s*_{a|μ} follows from its output by arithmetic. **No further run is asked.** When tbu1_mse and tbu1_ce are scored, s*_{a|μ} is computed beside s*_GN(d_a) and recorded in their facts.
3. **[arithmetic of DF70's point values, 1 seed, preliminary]** dec(d) − dec(d_μ) on F is −2.817e-2 at state 150 and −5.366e-4 at state 500: at s = 1, adding d_a to d_μ raised the F loss at both states. No SE of this difference is recorded, and at state 500 neither term's difference is shown resolved. It says nothing about other aux rates' end losses: a different rate gives different states from step 1 on.
4. **Not covered, and not derivable here:** why the 600-step end loss depends on the aux rate. No statement of the theory reaches it (BEST_STEP §8), and one-step decreases have not predicted end-loss effects on this bench (F17, `knowledge/INDEX.md` L31; SOAP, 3 seeds, preliminary). A run at the tuned pair's states therefore cannot decide it, and none is proposed.

## Reading rule and revive triggers
R8's end-loss part and R11's rest stay **requested** (not closed, not answered). A task is opened for them when any of these holds:
- (T1) Tb's final reading on a loss is outcome (a) (after the k = 300 state and the MSE full run); CE is (c), provisional;
- (T2) a design contract sets two coupled rates for different parameter groups (this includes Tb.u1's outcome A leading to a two-scale design): that contract carries the interaction question (`active/gates/notes/Tb.u1_closed.md` L34);
- (T3) per-problem Muon tuning on BENCH2 shows the same lr_M × aux interaction on another problem.
None holds at HEAD 2684b2b. The one-step aux multiplier (item 2) is a readout, not a test of R8 or R11.

## Done means
This note is signed; Tb.u4 closes as a deferral with T1–T3; the Tb.u1 scorer adds s*_{a|μ} (item 2) to the two facts.

## Lookups
Theory relied on: Theorem 2.3, Theorem 2.4; the identity of item 2 is proved by expanding Φ₁. Facts: MF3, DF70; F17. Tried before: Tb, Tb.u1; R9/R11 answers. Movement: a repeat of R8/R11, recorded as a deferral; no stuck loop (no new attempt is made).
