# RUN.u5: why the order-2 line-scale arm ends lower per step than the order-1 jvp arm on MSE (a repeat of the cause LSORD.u1 holds)

Drafted by the theory expert's dispatcher fork (job 20261214-050351_RUN.u5_draft_6382). Opened by the difference in `bs_optimizer/records/facts/bs_optimizer/knowledge/inbox/2026-12-14_0359_theory_LSORD.u1.md.json` (fact DF49). Decided from saved records: no run, no code. Unaudited.

RULINGS (BEST_STEP, verbatim, the ones this task touches):
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)

Orders 1 and 2 are truncations in a design's scale rule, not the best step. Every cap is a root-test estimate, not R.

## Decision (R-H00)
Next decision: whether the per-step pair at OH1 v2's own states is run now, or the cause stays on hold under LSORD.u1.
Precision: whether a current contract meets LSORD.u1's revive condition (yes or no).
Effort: small (reading; no run).
Result: **stays on hold.** No current design takes its line order from the several-step MSE effect, so no outcome of the run would change a choice now.

## Needed? (R-H0a–c)
R-H0a theory: partly. Proposition 5.13 is a one-step rule; the several-step effect is not decided by any statement and its cause is recorded open, with what would settle it (bs_optimizer/theory/THEORY.md:700, bs_optimizer/theory/THEORY.md:702).
R-H0b knowledge: partly. The effect is measured (bs_optimizer/knowledge/facts/DF49.md:21, :25) and the cause is recorded open (bs_optimizer/knowledge/facts/DF49.md:30). One step at other states is measured (bs_optimizer/knowledge/facts/DF69.md:6).
R-H0c closed: tried. LSORD.u1 asked this and holds it as inconclusive, with a revive condition (bs_optimizer/closed/INDEX.md:37).

## The premise (R-H0p)
- The effect holds in DF49: end ÷ floor is lower for the order-2 arm at 3 of 3 seeds at equal steps (600), by 0.74 to 3.93. It spends 4.58 against 3.88 SOAP flops; at SOAP's flop total it is lower at 1 of 3. One run per cell, post hoc, preliminary. It is not an accuracy-per-flop result.
- "One step does not put order 2 ahead" (DF69) is narrower than it reads. At k = 60 and 100 every batch steps to the same cap estimate at both orders, so those two states cannot show an order effect under that cap; at k = 300 and 500 D is negative and the contract's rule reads them indeterminate. The states are OH1 v4's, a stand-in for v2's. So the two readings do not contradict each other, and DF69 does not rule out a per-step cause at v2's states.
- Both arms' capped steps sit at a carried root-test estimate (0.35 to 2.83 times the fresh one in the v2 debug log): "left R or unclassified" (§6.1). The two arms' cap counts use different thresholds and are not compared.

## Revive condition: checked, not met
The condition is a design contract that needs this cause, or whose order choice depends on the several-step MSE effect (bs_optimizer/closed/INDEX.md:37). OH1 is closed by the owner. The order rule in use is the one-step rule of Proposition 5.13 as read by LSORD (DF69), and it is not revised from an end loss (bs_optimizer/theory/THEORY.md:700). The contracts of 2026-12-14 in `active/inbox/` were searched for an order-2 or line-order choice; none has one. Nothing new bearing on the cause is recorded since LSORD.u1: this task comes from the same knowledge record that LSORD.u1's readings fed.

## If it revives (not authorised by this note)
First the per-step pair: replay v2's arms 1 and 3 at seeds 5, 6, 7 (saved arm times 39 to 46 s), and at states along each arm read both scales from the same batch and direction, scored on one fresh F (§8(a), (d)). A resolved per-step gain for order 2 there would make the cause per step and reopen the MSE order choice for that direction; none would leave the path effect, to be read by a paired several-step chain. It needs a new or changed script and a code audit.

## Done means
This note is signed; RUN.u5 closes as decided, without an explanation, from the saved record. No theory change: THEORY.md L700–L702 already says what is open. R23 (a) stays recorded on MSE, carried by LSORD.u1's hold. The knowledge record's difference should point to closed/INDEX.md:37 as its cover, so that the same open item does not open another task without a new fact or a met revive condition.

## Predictions
None: no run.

## Lookups
Theory relied on: Proposition 5.13; "Scope of 5.13 over several steps"; §6.1; §8(a), (d). Facts: DF49, DF69 (preliminary). Saved derivation: `theory/inbox/LSORD.u1.md`. Tried before: LSORD.u1 (on hold), OH1 (closed). Movement history: a second task on the same open cause with no new fact between them.
