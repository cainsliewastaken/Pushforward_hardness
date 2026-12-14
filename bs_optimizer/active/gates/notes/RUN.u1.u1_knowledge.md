## Audit of theory/inbox/RUN.u1.u1.md, knowledge, 2026-12-14, job 20261214-110655_RUN.u1.u1_audit_54f7

contract_md5: 6a4b19cdd4f42318690fc70f24beba0b

VERDICT: PASS

RULINGS (as the contract quotes them): "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1): obeyed, order 2 is named a truncation of a scale rule. "Anything about more than one step or about the final loss." (§8): obeyed, the path to θ_k is named as not covered and no claim is made about it.

R-H0b PASS, PARTLY_MEASURED (first item). INDEX.md and ASSETS.md read, with the lines added since (DF55-DF96). Same question: DF96 (runu1: the coefficients, the deciding-term counts, F's signs; records why open), DF74 (u1 order-1/order-2 one step), DF69 (the run behind DF74). F19 is a series-truncation error on CE, another object. grep for b12 over knowledge/, active/inbox and theory/inbox finds no other reading of why. No run, and the one product read (runu1_mse.pt, ASSETS row) is reused, not remade.
The table was recomputed here on CPU from runu1_mse.pt (md5 caeb7fe6, as in DF96): every cell matches (a_2 < 0 / b_12 < 0 counts 64/0, 41/64, 64/32, 63/64; cos 0.5564, -0.3272, 0.0035, -0.0773; median, min, max of |t_2/t_1| and the counts above 1: 37, 64, 0, 5). At k = 500 the 5 batches above 1 have t_2 < 0, t_3 > 0, consistent with DF96's 5 decided by t_2.
R-H0p PASS (my row): no claim on the best step, R, training or the end loss; F's coefficients are read as F's, a stand-in per DF96.
R-H0b+ N/A: no design estimate is made.
R-H2 PASS: numbers name the saved file and DF96.
R-H11 PASS: "preliminary", "post hoc", "1 seed (5)" stated at the premise and the table.
R-H12 PASS: the run folder is named; the producing commit (ea6cf5f5) and md5 are in DF96, which the contract cites (W3).
R-H14 PASS: first task on this difference (records/facts/runu1.json opened it); nothing returns to a directory.
R-H15 PASS: no difference between published optimizers. The design gap stays recorded: Done means 3 writes the table and revive condition to DF96's open item.
R-S1 PASS. R-S2 reported (W1).

Wording findings (none blocks; none changes "no run, no sign may be assumed"):
- W1 (L48): "the change of the deciding term ... is a change in the alignment of z_2 with z_1 against its alignment with the residual" is more than the table shows. |t_2/t_1| also carries eta_1, |z_1| and |r| (3 eta_1 |b_12| / (2 |a_2|)), none of which is split out; from k = 60 to 100 |cos(z_1, z_2)| falls from 0.556 to 0.327 while the median ratio rises from 1.02 to 8.15. Also t_2 decides at both 60 and 100; the change of term is from 100 to 300. Carry to knowledge only "the ratio |t_2/t_1| differs by state", or name all the factors.
- W2 (L18, L58, L65): the theory line numbers are off by one at HEAD (Theorem 2.6 at L177 is right; the LSORD.u2 bullet is L738, row O4-a/b is L945; L944 is O3-a). Row O4-a's text is the order shortfall, not the coefficients' signs.
- W3 (Done means 3): the knowledge note names commit ea6cf5f5 and the md5 of runu1_mse.pt, and that the table is a reduction not saved to a file.

QUOTE: bs_optimizer/knowledge/facts/DF96.md | **Open:** why F's own a_2 and b_12 have their sizes and signs at a state (the theory gives none, THEORY row O4-a)
R-H0b: PARTLY_MEASURED
ROW: PASS
