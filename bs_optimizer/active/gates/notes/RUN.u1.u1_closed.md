## Audit of theory/inbox/RUN.u1.u1.md (md5 6a4b19cdd4f42318690fc70f24beba0b), closed, 2026-12-14, HEAD 4410ae01, job 20261214-110655_RUN.u1.u1_audit_14aa

VERDICT: PASS. No must finding.

RULINGS:
- BEST_STEP §1: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: a_2, b_12 are named coefficients of the order-2 cut, a truncation and a design choice; caps are not used; no claim about the best step.
- BEST_STEP §8 non-result: "Anything about more than one step or about the final loss." Obeyed: one step per state; the path that led to θ_k is left open and no statement is made about it.

R-H0c PASS (first). Not tried, closed or held. closed/INDEX.md: LSORD.u1 (line 37) is the several-step order question; RUN.u3 (line 38) is SOAP's tuned CE rate. DF96 line 32 records why F's a_2 and b_12 have their signs and sizes as open; records/facts/runu1.json difference 1 opened this task with no cover. LSORD.u2, RUN.u1, RUN.u1.u2 and RUN.u2 read the move and the batch scales' offset, not this. Not flawed by design: it derives what the theory does not give and reads a saved file; nothing is measured again.
QUOTE: bs_optimizer/knowledge/facts/DF96.md | **Open:** why F's own a_2 and b_12 have their sizes and signs at a state
R-H0p PASS: orders named truncations; F a stand-in in the parent; no claim on R, the best step, training or end loss.
R-H5 PASS: Needed? and Lookups present. No run, so no repeat of a measurement.
R-H9 PASS: nothing is moved to closed/ by this note; "RUN.u1.u1 closes" ends a task, with row O4-a left open and a revive condition (see 2 below).
R-H14 PASS: new task from a fact's open item; no earlier move.
R-H1 PASS: Identities 1 to 3 checked by hand (phi_2 - phi_1 and the reflection (y, u) -> (2f - y, -u): r, z_1 change sign, z_2 does not). Table recomputed on a login-node CPU from runu1_mse.pt (md5 caeb7fe6): counts of a_2 < 0 and b_12 < 0, cos on F, median, min, max and count above 1 of |t_2/t_1| all match at k = 60, 100, 300, 500.
R-H3 PASS: order 2 is the object asked about. R-H4 N/A: no baseline.
R-H11 PASS: 1 seed, preliminary, post hoc (lines 9, 33).

Non-blocking (fix before the text is carried into DF96 or theory/):
1. Line 48 ("the change of the deciding term between the states is a change in the alignment of z_2 with z_1 (b_12) against its alignment with the residual (a_2)") does not follow. |t_2/t_1| = 3 eta_1 |z_1| |cos(z_1,z_2)| / (2 |r| |cos(r,z_2)|), so |z_1|/|r| and eta_1 enter too. From the saved file: the batch median of |t_2/t_1| / |cos(z_1,z_2)| is 1.82, 23.95, 2.47, 2.11 at k = 60, 100, 300, 500; from k = 60 to 100 the median |cos| falls (0.56 to 0.33) while the median ratio rises (1.02 to 8.15). Drop the sentence or say that the two alignments, |z_1|/|r| and eta_1 all change and are not separated (|r| is not saved).
2. Done means 1 (line 57): the why is not answered, so the closed/INDEX.md line at the task's end is "on hold: inconclusive", not closed. Line 51's revive condition is narrower than DF74's for the same open item (i) ("a design that steps along the pooled-gain direction has to choose its line order or its scale estimator"); the knowledge note of Done means 3 should keep DF74's beside it.
3. Lookups has no movement-history line (WORKER_GUIDE §4): history checked here, new item, no loop.
