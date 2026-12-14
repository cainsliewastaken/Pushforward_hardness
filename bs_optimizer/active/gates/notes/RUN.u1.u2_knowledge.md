## Audit of theory/inbox/RUN.u1.u2.md, knowledge, 2026-12-14, job 20261214-110849_RUN.u1.u2_audit_14d0

contract_md5: 17d2589d97c49d4a7881abd2b498a7e8

VERDICT: PASS

RULINGS (as the contract quotes them): "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1): obeyed, order 2 is named a truncation of a scale rule, every cap a root-test estimate. "Anything about more than one step or about the final loss." (§8): obeyed, one step per state, no claim on training or end loss.

R-H0b PASS, PARTLY_MEASURED (first item). INDEX.md and ASSETS.md read, with the DF rows added since. Matches: DF96 (runu1: AGREE 0.846 at k = 60, t2 deciding 13 of 13, F's and the batch's coefficients; it does not hold F's slope at the batch scales), DF74 (the 13 shortened batches, 10 of them at the cap estimate, F's secant positive 13 of 13), DF69 (the run behind DF74). knowledge/inbox/2026-12-14_0532_theory_RUN.u2.md reads the order-1 scales' offset at k = 100, 300, 500 and states k = 60 is not read, so it is not this question. theory/inbox/RUN.u1.u1.md reads signs of a_2 and b_12, not the swap. grep for b12 and runu1_mse in active/inbox, theory/inbox and knowledge/inbox finds no other swap reading. No run; the one product read (runu1_mse.pt, ASSETS row) is reused.
Recomputed here on a login-node CPU from runu1_mse.pt (md5 caeb7fe6, as in DF96 and the contract): 11 / 5 / 0 of 13; F's root 0.0024208; batch roots mean 0.0022635, sd 0.00046, range 0.00070 to 0.00304; batches 1 and 16 below F's root (0.992, 0.962); 10 cap-set, 3 interior (1, 8, 16); slopes -42 to 0 (batch order-1), -145 to -227 (F order-1), -126 to -231 (F whole model); F scales 0.0036280 and 0.0033195; caps 0.00141 to 0.00281; S_F = -2.50 at k = 500; a_2 < 0 and b_22 > 0 on 64 of 64. Over all 64 batches: F's S positive on 59, the order-2 swap gives phi' > 0 on 5, the whole-model swap on 0.

R-H0p PASS (my row): F is read as a stand-in, orders as truncations; no claim on R, the best step, training or the end loss.
R-H0b+ N/A: no design estimate is made.
R-H2 PASS: the numbers come from the named file, DF96 and DF74.
R-H11 PASS: "post hoc", "1 seed (5)", "preliminary", "stand-in" stated at the rulings block, the Result heading and Done means 1.
R-H12 PASS: input file, md5 and run commit ea6cf5f5 are named in Done means 1; the reduction script is in the contract.
R-H14 PASS: first task on this difference (records/facts/runu1.json opened it); nothing returns to a directory.
R-H15 PASS: no difference between published optimizers; the design question is recorded and followed by this item, with the three uncovered items named for the fact.
R-S1 PASS. R-S2 reported (W1).

Wording findings (none blocks; none changes a number or the decision "order 1 stays on u1"); apply at the merge of the fact:
- W1 (Answer, Done means 1): "the move is the batch sample's on 13 of 13" rests on the whole-model swap (order 1 and order 2 together) at the batch's eta_1; the order-2 swap alone leaves 5 of 13. The 13 are selected on the batch's own slope being positive, and F's whole model has phi' > 0 on 0 of all 64 batches, so the 0 of 13 is not special to them: state both. "What differs from F is where the batch's order-1 model puts its minimum against the cap" holds the batch's cap fixed; F's cap was not saved, so the counts show the order-1 slope differs.
- W2 (Done means 1): keep DF96's AGREE 0.846154 "mixed" beside the new count; the new count is on a stand-in set and replaces no number.
- W3 (Not covered): RUN.u2 is finished and does not read k = 60 (knowledge/inbox/2026-12-14_0532_theory_RUN.u2.md), so for k = 60 "whether the batch scales' offset is the batch's or the truncation's" is unread, not covered by RUN.u2.
- W4 (citations): at HEAD the LSORD.u2 bullet is theory/THEORY.md:738 (not 737), row O4-a/b is L945 (not 944), and the runu1 row is knowledge/ASSETS.md:192 (not 189).

QUOTE: bs_optimizer/knowledge/facts/DF96.md | At k = 60 the reading is mixed and left open.
R-H0b: PARTLY_MEASURED
ROW: PASS
