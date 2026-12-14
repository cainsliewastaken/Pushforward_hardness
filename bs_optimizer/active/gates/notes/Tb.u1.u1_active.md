## Active audit of Tb.u1.u1, md5 b81b3b57d66947a06aa315fd524f749c (active fork, job 20261214-050144_Tb.u1.u1_audit_14cb, 2026-12-14), HEAD 763ab69
CONTRACT: bs_optimizer/theory/inbox/Tb.u1.u1.md
contract_md5 b81b3b57d66947a06aa315fd524f749c (md5sum checked). Active row only, not the consolidated verdict.
DECISION: whether the three things Tb.u1 does not read need a measurement or change a design's scale rule, or neither
QUOTE: bs_optimizer/theory/inbox/Tb.u1.u1.md | A design reads its scale at each state from that state's slope and curvature (Theorem 2.4), so none of the three enters it.

Checked: the three A5 files (md5s as printed in the note), bench/a5_line.py row fields, DF75, F16, THEORY.md Theorem 2.4 and Proposition 5.12b, closed/INDEX.md A3. Table and falls recomputed on CPU from the saved rows. No GPU, no run.

R-H00: PASS. Decision, precision and effort (seconds of arithmetic) are named. The outcome "neither" closes a fact difference with named revive triggers.
R-H0a: PASS
R-H0p: PASS. The level in units of eta0 is rightly kept apart from one-step objects; the order-2 cut is labelled.
R-H0b: PASS
R-H0c: PASS
R-H5: PASS
R-H6: PASS. No new constant enters a decision; the split is a labelled, preliminary, post hoc reading.
R-H8: PASS (no run; post hoc stated)
R-H10: N/A
R-H13: N/A
R-H14: PASS
R-S3: PASS

Findings, none must.
1. L17, L45. The stated precision is a factor 1.5 between the two changes. Slope fall over curvature rise is 1.37, 1.39, 1.75 (seeds 5, 6, 7) on the table's recipe (set B decrease at the scale chosen on set A). The same fit on set A alone (LA0 - LA_sA), where the zero-slope condition belongs, gives 1.87, 1.58, 1.74, so the sentence on the slope holds in direction on both. Print both, or state the precision met.
2. L33, L36. The tabled A is 2D/level and C is A/level: fitted from (D, level), not the g.w and w'Hw of L26. Head the columns as fitted.
3. L40-L42, L46. Rounding: recompute gives check 1.08 (note 1.09), C 0.0317 (note 0.0318), length 1.74 (note 1.75). Seed 6 has one row from step 105 on with hit_A set (grid end), not mentioned; only medians are read.
4. L46. The s = 1 check is weak where s_A is near 1 (the prediction there barely depends on the curvature model). The claim stays labelled as a parabola truncation.

ROW: PASS
Line-number correction to the findings above (content unchanged): finding 1 is at L13 and L45 (not L17); finding 2 is at L29 and L36 (not L33; the g.w definition is L29, not L26); finding 3 is at L39, L41, L42 (not L40-L42, L46).
