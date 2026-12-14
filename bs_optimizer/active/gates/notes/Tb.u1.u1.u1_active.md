## Active audit of Tb.u1.u1.u1, md5 2e79d96791c04f332a4479d6b5a579c2 (active fork, job 20261214-051047_Tb.u1.u1.u1_audit_14d7, 2026-12-14), HEAD 79b225cb
CONTRACT: bs_optimizer/theory/inbox/Tb.u1.u1.u1.md
contract_md5 2e79d96791c04f332a4479d6b5a579c2 (md5sum checked). Active row only, not the consolidated verdict.
DECISION: whether SOAP's MSE level, or what its fall is made of, needs a measurement or changes a design's scale rule, or neither
QUOTE: bs_optimizer/theory/inbox/Tb.u1.u1.u1.md | A design reads its scale at each state from that state's slope and curvature (Theorem 2.4), so none of this enters it.

Checked: mse-soap-0.01.json and mse-soap-0.03.json (md5s as printed in the note), bench/diag.py row fields, DF77, DF75, F3, the opening difference record, the Tb.u1.u1 note and audit, closed/INDEX.md A3. Both tables recomputed on CPU from the saved rows: they match to rounding (h 0.553 against 0.554, a 0.133 against 0.134). The capped rows are as stated. No GPU, no run.

R-H00: PASS. Decision, precision and effort (seconds of arithmetic) are named. "Neither", with two revive triggers.
R-H0a: PASS
R-H0p: PASS. The level in units of eta0 is kept apart from one-step objects; the order-2 cut is labelled.
R-H0b: PASS
R-H0c: PASS
R-H5: PASS
R-H6: PASS. No new constant enters a decision; a preliminary, post hoc reading.
R-H8: PASS (no run; post hoc stated; untuned rates stated)
R-H10: N/A
R-H13: N/A
R-H14: PASS
R-S3: PASS

Findings, none must.
1. The tables leave out bands with 5 usable rows each: steps 305-385 at both rates and 505-585 at rate 0.01. The check ranges at L49 (0.82-1.07, -1.4 to 1.6) come from all bands, the untabled ones included. In rate 0.01, 405-485 to 505-585, the level falls 1.38 with A flat (1.04) and C up 1.24 (A/C change ratio 0.84; a/h 1.01), so "the slope's change is the larger" holds for the four listed comparisons only, and late in the rate-0.01 run the slope does not fall. The headline "neither is shown to carry the fall" stands. The knowledge record should carry this comparison beside the four.
2. The tabled A and C are fitted from (D, level), not the g.w and w'Hw of the order-2 line; head them as fitted. The "a = 2D/s" of the per-row recipe reuses the letter a that the table gives to A/||w||.
3. The opening difference also asks about Muon against SOAP on MSE. The premise section cites Tb.u1.u1, whose answer (a ratio of two levels, read by no decision) is not restated; the closing rule (1)-(2) does not mention the ratio. One sentence would close it.

ROW: PASS
