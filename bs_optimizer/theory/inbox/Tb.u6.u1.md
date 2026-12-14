# Tb.u6.u1: the link from Muon's one-step aux reading to its 600-step loss (R8's end-loss part)

Drafted by the theory expert's dispatcher fork (job 20261214-062038_Tb.u6.u1_draft_d1e3). Opened by difference 1 of `bs_optimizer/records/facts/tbu6_ce.json` (task Tb.u6, fact DF84). Decided from saved output: no run, no code. Muon is a reference point; no ranking. HEAD ee54e6eb.

RULINGS (BEST_STEP, verbatim, the one this task touches):
- "Anything about more than one step or about the final loss." (§8, not proved)

## Restatement
Tb.u6 asked why MF3's tuned aux rate (CE 0.16) is not Muon's one-step best along the aux part (DF70). It tested one cause, batch noise, and recorded the rest under R8. This task asks whether anything now allows the link from a one-step scale to the 600-step loss to be tested.

## Decision (R-H00)
Next decision: whether to open a test of the link now, or leave it under R8's end-loss part, requested, where Tb.u4, RUN.u4 and Tb.u6 put it.
Precision: yes or no on each revive trigger, from existing records; no new number is measured.
Effort: small (lookup only).
Result: **no new test.** The task closes as decided, without an explanation.

## Needed? (R-H0a–c)
R-H0a theory: partly. A one-step scale of a direction is exact (bs_optimizer/theory/THEORY.md:157). More than one step and the final loss are not covered (bs_optimizer/theory/THEORY.md:901), and why the 600-step loss depends on the aux rate is recorded as not covered (bs_optimizer/theory/THEORY.md:704).
R-H0b knowledge: partly. Both ends are measured, the link is not: the end losses against the aux rate (bs_optimizer/knowledge/facts/MF3.md:12), the one-step parts at two states (bs_optimizer/knowledge/facts/DF70.md:12), and the one-step sign over fresh batches, with the why recorded open (bs_optimizer/knowledge/facts/DF84.md:23).
R-H0c closed: not_tried. No attempt at the link has been made; Tb.u4, RUN.u4 and Tb.u6 deferred it.

## The premise (R-H0p): two different objects
The one-step reading is a multiplier on the call's aux rate at one state. MF3's 0.16 is the initial rate of a 600-step run, and a different rate gives different states from step 1 on. The theory states no relation between the two, so the difference contradicts no statement.

## Per-step causes, in the CHARTER's order (L409)
From `theory/inbox/Tb.u6.md` and DF84:
1. Readout: at state 150, for DF70's batch, reading the aux part alone does not produce the difference.
2. Estimator (batch noise): not the cause of the sign at state 150 (64 of 64 fresh batches positive). Undecided at state 500 (Indeterminate). Tb.u6's reading rule asks no further run, and no decision below reads that sign.
3. Cap: none of the line optima is cap-set.
4. Code: the replay checks passed.
5. Target: the one-step object is the loss after this step; the tuned rate's object is the loss after 600 steps. This is what is left. No statement reaches it, so no per-step test of it is defined here.

So no test of the link is filed: a further one-step reading would give the first object again.

## Revive triggers at HEAD ee54e6eb (from `theory/inbox/Tb.u6.md`)
- (T1) Tb's final reading on a loss is outcome (a): **not met, and can no longer fire** (Tb is done at (c) on both losses; `closed/INDEX.md` L39).
- (T2) a design contract sets two coupled rates for different parameter groups: **not met.** Tb.u1's MSE run read outcome B (one scale; `$SCRATCH/hn_logs/node/tbu1_mse.log` L87), which opens no per-group candidate; no CE output of Tb.u1 was found.
- (T3) per-problem Muon tuning on BENCH2 shows the same lr_M × aux interaction: **not met.** BENCH2 has no tuned reference on its problems (`knowledge/SUMMARY.md` L5, F24).
- (T4) per-problem Muon tuning on BENCH2 shows the aux rate setting the end loss on another problem: **not met**, same reason.
- (T5) state 150 reads Indeterminate and a design relies on item 1's sign: **cannot fire** (state 150 read Up).

## Reading rule
No design takes a rate from Muon: a design reads its scale at each state from the line optimum (Theorem 2.4) under the edge of R. No decision reads why Muon's tuned aux rate sits where it does. R8's end-loss part stays **requested** (not answered), with T2, T3 and T4 live. This task adds no trigger.

## Done means
This note is signed; Tb.u6.u1 closes from the saved output as a repeat of R8's end-loss part. No theory statement changes. For knowledge: nothing new is measured; DF84's open line stands, with T1 and T5 marked as unable to fire.

## Lookups
Theory relied on: Theorem 2.4; the Tb.u4 and RUN.u4 bullets under Proposition 5.12c; §9. Facts: MF3, DF70, DF84, F24. Saved output: `$SCRATCH/hn_logs/bso_Tb/u6_ce/results.json` (md5 c2ef1e4e), `$SCRATCH/hn_logs/node/tbu6_ce.log` (md5 b7cb7945). Tried before: P6, Tb, Tb.u4, RUN.u4, Tb.u6. Movement: a repeat of a deferred request; no new attempt is made.
