## Audit of theory/inbox/RUN.u1.u2.md (md5 17d2589d97c49d4a7881abd2b498a7e8), closed, 2026-12-14, HEAD eafafa2a, job 20261214-110849_RUN.u1.u2_audit_827e

VERDICT: PASS. No must finding.

RULINGS:
- BEST_STEP §1: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: the order-1 and order-2 cuts are named truncations and a design choice of the scale rule; the caps are read as the parent saved them, labelled root-test estimates, not R.
- BEST_STEP §8 non-result: "Anything about more than one step or about the final loss." Obeyed: one step per state; no statement about training or the end loss.

R-H0c PASS (first). Not tried, closed or held. closed/INDEX.md: LSORD.u1 (line 37) is the several-step order question. DF96 leaves k = 60 "mixed" and open, and records/facts/runu1.json difference 2 opened this task with no cover. DF74 has F's secant positive on the 13 batches (F still falls there), not F's order-2 model at those scales. RUN.u1.u1 asks why a_2, b_12 have their signs; RUN.u2 splits the batch scales' offset at k = 100, 300, 500 and does not read k = 60. Not flawed by design: a reduction of saved coefficients; nothing is measured again, and no statement of the theory gives the split.
QUOTE: bs_optimizer/knowledge/facts/DF96.md | At k = 60 the reading is mixed and left open.
R-H0p PASS: F a stand-in, caps estimates, orders truncations; no claim on R, the best step, training or end loss.
R-H5 PASS: Needed? and Lookups present, with the movement-history line. RUN.u1's rule (mixed changes no decision) is left as read; this count is labelled a second, post hoc readout that replaces no number.
QUOTE: bs_optimizer/theory/inbox/RUN.u1.u2.md | DF96's "mixed" stays as read under RUN.u1's conventions; this count is a second, post hoc readout and replaces no number.
R-H9 PASS: nothing is moved to closed/. The three uncovered items are named (line 53): the sizes of F's a_2, b_12 are row O4-a (task RUN.u1.u1); the batch scales' offset is RUN.u2; F's own cap at k = 60 enters none of the three counts (all at the batch's eta_1) and no decision reads it.
R-H14 PASS: new task from a fact's difference; no earlier move.
R-H1 PASS: identity and proof checked (derivative of phi_2 - phi_1 is eta S; product of roots a_2/b_22 < 0). The contract's script re-run on a login-node CPU from runu1_mse.pt (md5 caeb7fe6, checked): F root 0.0024208, batch roots and caps as stated, 11/5/0 of 13, F scales 0.0036280 and 0.0033195, S_F = -2.50 at k = 500; a_2 < 0 and b_22 > 0 on 64 of 64 and on F. Added check: on the changed batches where the mixed model's slope at eta_1 is <= 0, it has no positive slope anywhere below eta_1, so "slope > 0" does count the move.
R-H3 PASS. R-H4 N/A: no baseline. R-H11 PASS: 1 seed, preliminary, post hoc, one step per state (lines 9, 34).

Non-blocking (for the knowledge fact and the theory line):
1. The 13 batches are those where the batch's own slope is positive; record beside them the all-batch counts (re-run here: F's whole model has a positive slope at the batch's eta_1 on 0 of 64, the order-2 swap on 5 of 64).
2. "where LSORD.u2 already put the miss" (line 51): LSORD.u2 treats the miss as the scale's estimate and cap as a decision, with the batch-against-truncation cause left open there; RUN.u2 read it at k = 100, 300, 500, not at k = 60. Do not carry it into DF96 as shown at k = 60. The counts hold the batch's cap fixed, so they show the order-1 slope differs, not the cap.
3. The knowledge fact should keep DF74's revive condition for the k = 60 items left open (a design that steps along the pooled-gain direction has to choose its line order or its scale estimator), so the answer to a one-seed, one-state question is not read as a closure.
