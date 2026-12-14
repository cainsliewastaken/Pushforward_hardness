# Does bgprior_align_mse reopen A3? No: keep closed (job 20261214-110322_NONE_closed_review_9614, HEAD 4b7fa625)

VERDICT: keep_closed (item bgprior_align_mse:A3)

## The item
- closed/INDEX.md row A3: closed on the owner's decision (2026-12-13, prompt 64); scope this task only (why Adam is short of its line optimum on CE but not consistently on MSE). It comes back only as a new task with a why question tied to a design decision.
- Triggers of record: (a)-(c) of closed/TRIGGERS_2026-12-01.md §4 (adopted in active/inbox/2026-12-13_2345_knowledge_R16-trigger-request.md).

## Why the result bears on A3
bgprior_align_mse prints `a3b_opposite_sides`, the readout built for trigger (b): the design's scale against the real-loss line optimum along one direction, u(0.1), with the same scale rule on CE and MSE.

## Trigger (b): not met
- `a3b_opposite_sides = 0` (node/bgprior_align_mse.log L79). L78: CE short 0, past 0 over 5 states; MSE short 0, past 0 over 2 states.
- MSE V (SE) [DF97]: k = 100: 8.88105e-05 (0.000564); k = 300: 0.00187401 (0.00214). CE V at the five states [DF82] are all within 2 SE of zero. V is resolved at no state of either loss.
- The trigger needs a resolved sign at 2 or more states of each loss, on opposite sides. None of the 7 states is resolved.
- V carries sign(s_A) (BGPRIOR rev 5 L196), so the reversed-label fault raised at theory's audit (BGPRIOR_theory.md L212) is not in this reading.
- Theory predicted 0 and it held (BGPRIOR_theory.md L223, L407).
- Limit: "not met" means unresolved (seed 5, 8 batches, preliminary). It does not show that the two losses sit on the same side. MSE k = 100 has s_A cap-set on 8 batches, where "past" is not called.

## Triggers (a) and (c): this result does not touch them
- (a): the directions read are OH1 v4's SOAP-eigenbasis steps, which (a) excludes; no Adam direction is involved.
- (c): needs an R15 or BGKSTEP label missed or WHY-OPEN with cause "the one-step scale target differs by loss". This is a BGPRIOR label and it held.

## The other CE/MSE difference in this result
The carried prior is downhill on fresh F at the MSE states (alpha 51.325, 1.33397) and uphill at arm 1's CE states [DF97, DF82]. That is a sign of the memory prior's direction, not Adam's step against its line optimum and not the scale rule, so it does not reopen A3. The fact record lists its cause as an uncovered difference; the related held requests are CR56 (closed/INDEX.md), which this job does not decide.

## No rerun
A sharper V would serve no design decision that the A3 row asks for, and MSE has only the two states. No new run is requested.
