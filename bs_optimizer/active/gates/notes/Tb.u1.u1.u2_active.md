
## Active audit, job 20261214-063854_Tb.u1.u1.u2_audit_3212 (md5 2a7f9203180a4932e2622677098a4fa4, HEAD 197422d4)

RULINGS (best_step/BEST_STEP.md §1, verbatim): "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
QUOTE: bs_optimizer/theory/inbox/Tb.u1.u1.u2.md | The first row is not the dependence of the loss on a group's rate at the tuned pair: the other part is absent from it.

Row
R-H00: PASS. The decision (a run, a change to a design's scale rule, or neither) is named, with precision and effort; the answer is neither, from saved output.
- R-H0a–c: PASS. THEORY.md L699, L705, L901, DF85 L11/L12/L20 and MF3 L14 say what the note cites.
- R-H0p: PASS. The premise is checked and corrected: the Muon part shorter than its line optimum holds with the aux part held at 0; with it taken (Proposition 5.12c) the multiplier is below 1.
- R-H5: PASS. Declared as the same link Tb.u6.u1 deferred; no new attempt is claimed. The new content is the conditional multiplier, arithmetic on DF85.
- R-H6, R-H8, R-H10, R-H13: N/A (no design, run or compute).
- R-H14 / follow-up: PASS. R8's end-loss part and R11 stay requested with their triggers.
- R-S3: PASS. No new task or run.

Checked (CPU recompute from DF85's a, c, c_μa)
- Table rows 1–3 match: conditional Muon / aux 0.0993 / 0.4209 (150), 0.2937 / 0.4278 (500); order-1 joint times s_two 1.107 / 0.526, 0.865 / 0.383; c_μa / a_μ = 0.94, 0.80.
- Real-loss differences on F match (−0.131, −0.0049, −0.186, −0.0122); order-1 joint over one-scale decrease differs by 3.1 % and 4.8 %.
- results.json md5 a19427d4 matches. records/facts has tbu1_mse only, so no tbu1_ce record at this HEAD.

Findings (no must: none changes the decision, a trigger's state or a number)
1. theory/inbox/Tb.u1.u1.u2.md, table row 2 label "held: other part taken at the tuned rate": the part held is the call's step, at the call's rate (lr_M 0.03 at state 150 after the linear decay, DF85), not at the tuned initial rate. The column header and the numbers are right.
2. Same file, second bullet under the table: the conditional values 0.099 / 0.294 are order 1; the real-loss check shows only that they lie below one half (no SE of the differences, as the note says). Quote them in knowledge with the order-1 mark, as Done means already does.

Verdict: PASS.
