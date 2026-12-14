# CAPEST proposal: should CE design caps use the linearised estimate (about 3F) instead of the order-K root test (72–106F)?

Proposer: active role (propose_next job 20261214-004740_NONE_propose_next_5133; HEAD 4ce72f0). Unaudited. No run, no GPU: the contract asked for is text and arithmetic on saved results.

## RULINGS (verbatim, BEST_STEP)
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
- L191 (§8, not proved): "Anything about more than one step or about the final loss."
The cap stays the edge of R. The question is only which estimate of ρ(u) a design computes, and its cost.

## Decision value (R-H00)
- **Next decision:** which cap estimator the next design contracts carry, and the c_R that DERIV S4 puts in each candidate's cost.
- **Size of the effect** [count]: the DERIV totals (`theory/inbox/2026-12-14_0039_propose-next_theory.md`, T2–T3 and check C1–C3) show the cap dominating every capped candidate. D3 at β_I = 1 and K = 32 is 116.47F, of which 106.33F is the cap. With the linearised estimate at 3F (§5.11b row 5b) the same sum is about 13F, and about 10F if it shares row 3's jvp. At the signed 48F numerator the ratio is smaller (161.4F to about 58F) and still large.
- **Precision needed:** a factor of 2 on ρ (the owner's tolerance, CHARTER, "P1 tolerance": the design uses the estimate as a guide, and a step that may have left R is classified, never called inside).
- **Effort: small.** One note and its audits. Signed contracts are not re-opened by this proposal.

## Needed? (R-H0)
- **R-H0a theory: partly.** Proposition 6.2: the cap's precision matters only where the step reaches it. The validity of a cheap certificate is open (DERIV totals T5; §9).
- **R-H0b knowledge: measured, not decided.** F21 (1 seed, preliminary), r_lin over the order-32 pool-and-batch estimate: CE, all 40 points, median 1.158, max 2.036, 1 outside [1/2, 2] (overstated). MSE SOAP step: 1.142, 2.145, 2 of 20 out. MSE Gauss–Newton direction: 28.15 max, 9 of 20 out. k24 on the batch for comparison: CE 0 of 40 out.
- **R-H0c closed: a standing line forbids it.** `closed/SUMMARY.md` L36: no use of the linearised, batch-only estimate as R, as a cap or as a constraint [F8, OH1, OH6]. P1 rev 12.2 therefore printed r_lin's numbers and excluded it from the choice, saying adoption needs a reopening under closed/. So the closed role's verdict is the first gate.
  - **What is new** (R-H14): the line rests on F8 (an MSE step far past the estimate still lowered the loss). F21 is the first measurement of the estimate's ratio to the order-32 reference, state by state and by loss. The owner's factor-2 tolerance is the standard it is read against.

## What the contract has to settle
1. Closed: does L36 cover use as a labelled design cap on CE, or only as R? If it covers it, is F21's CE row enough to narrow the line to MSE?
2. The rule, stated before reading further data: CE only; SOAP-basis and order-1 Gauss–Newton directions (those F21 read); what the one point above 2 (2.036) means for the rule; MSE stays on the root test.
3. The limits, written into the verdict: F21 is one seed (5), one rate per loss, published SOAP states. A design direction with another memory rule was not measured. Where a run's own check finds the estimate off by more than 2×, the design goes back to the root test.
4. The code object: check that the r_lin of `bench/` that F21 measured is what §5.11b row 5b counts (the softmax bound is one-sided, the tanh and LayerNorm rates are truncations), and name the file and line.
5. Outcomes: (A) adopt on CE, so the next contracts and S4 carry c_R = 3F or 0; (B) keep the root test, with the reason; (C) more seeds needed, with the cheapest CPU or login-GPU readout named. No run is part of this contract.

## Not proposed
- No change to the theory's cap, no R-precision work, no owner question.
- Signed runs waiting to launch are already in the owner queue (items 606, 672, 890). A1's hold is in the owner queue (item 1007).

PROPOSE: contract | CAPEST | decide whether CE design caps use the linearised radius estimate (about 3F) in place of the order-K root test (72-106F), from F21 and closed/SUMMARY L36; no run | bs_optimizer/active/inbox/2026-12-14_0047_propose-next_active.md
