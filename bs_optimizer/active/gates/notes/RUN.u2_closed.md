## Audit of theory/inbox/RUN.u2.md (md5 87e70c3692d758cd1e5601387b32536f), closed, 2026-12-14, job 20261214-045745_RUN.u2_audit_bf19

VERDICT: PASS.

RULINGS
- BEST_STEP §1, "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: line orders are called truncations and a design choice of the scale rule, caps root-test estimates; 2 SE is a stated readout convention that enters no design.
- BEST_STEP §8 non-result, "Anything about more than one step or about the final loss." Obeyed: one step per state; training and end loss are excluded.

R-H0c PASS (first). Not tried, closed or held. closed/INDEX.md read whole: LSORD.u1 is the several-step order question; no line splits the offset of a line scale. DF74 records part (ii) as open with no task and no run. DF64 and the Corollary of Proposition 5.10 give the factor 1/(1+V), with no truncation or batch-mean factor. RUN.u1 is DF74's part (i). Not flawed by design: theory gives the form of the split, not its sizes at a state.

R-H0p PASS: no claim on R, the best step or training.
R-H9 PASS: nothing moves to closed/.
R-H14 PASS: new task from a fact's open item; no earlier move of it.
R-H5 PASS: Needed? and Lookups present; the saved output of lsord_mse is reused.
R-H1 PASS: recomputed read-only on a login-node CPU from lsord_mse.pt (md5 be6b7aff1df042f01b402faa5153959a): c*, T, B and 1/(1+V) reproduce at k = 100, 300, 500, and (1 - 1/c*)^2 is what the contract says it is, the loss against the same scales times c*.
R-H3 PASS: order 8 and the quadratic shape are labelled.
R-H4 N/A: no baseline.
R-H11 PASS: 1 seed, post hoc, preliminary.

Non-blocking.
1. (1 - 1/c*)^2 is not the decrease the order-1 scales lose against F's line optimum eta+. Under the contract's shape that loss is (1 - r)^2 + r^2 V, r = m/eta+ = 1/(T B); recomputed here: 1.8 %, 6.4 %, 23.1 % at k = 100, 300, 500, against 0.5 %, 0.5 %, 6.5 %. At k = 300 the scatter costs 6.4 % although c* is near 1. This agrees with the active role's finding 1 (RUN.u2_active.md). The choice "order 1 stays" is unchanged. Give both readings before the figures reach knowledge.
2. Done means 1 says the entry covers part (ii) of DF74's "Not explained". It covers it in part: k = 60 is not read, k = 300 is unresolved and the content of B is not split. The submission should say these stay open.
3. DF74 gives a revive condition (a design that steps along u1 has to choose its order or scale estimator). It is not met. The submission should say part (ii) was read without it, so DF74 and knowledge/SUMMARY.md do not go on reading "open, with no task".

QUOTE: bs_optimizer/theory/inbox/RUN.u2.md | it is the only one of the three that costs more than 1 % of the step's decrease

## Audit of theory/inbox/RUN.u2.md (md5 c757939eb84bd0633d6558c18f7d7d6d), closed, 2026-12-14, job 20261214-051509_RUN.u2_audit_45dd, HEAD 19aa451a

VERDICT: PASS.

RULINGS
- BEST_STEP §1, "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: line orders are called truncations and a design choice of the scale rule, caps root-test estimates; 2 SE is a stated readout convention that enters no design.
- BEST_STEP §8 non-result, "Anything about more than one step or about the final loss." Obeyed: one step per state; several steps and end loss are excluded.

R-H0c PASS (first). Not tried, closed or held. closed/INDEX.md: LSORD.u1 is the several-step order question and no line splits a line scale's offset or loss. DF74 has part (ii) open with no task. DF75 and DF77 split other line-optimum ratios (other optimizers, states, question). Not flawed by design: theory gives the form of the split, not its sizes at a state.

R-H0p PASS: no claim on R, the best step or training; eta+ is called an oracle reference.
R-H9 PASS: nothing moves to closed/.
R-H14 PASS: a revision of a new task from a fact's open item; no earlier move.
R-H5 PASS: Needed? and Lookups present; the saved output of lsord_mse is reused; LSORD.u1 named and not claimed settled. Its hold is unaffected: "Order 1 stays" is read one step on u1 only.
R-H1 PASS: the contract's script, run read-only on a login-node CPU, reproduces c*, T, B, 1/(1+V) and every entry and SE of the loss table, V/(1+V) = 1.3, 5.9, 17.7 % and the measured 1.80, 6.37, 23.06 %. The identity 1 - mean_b Delta(eta_b)/Delta(eta+) = (1 - r)^2 + r^2 V holds under the stated shape.
R-H3 PASS: order 8 and the quadratic shape are labelled.
R-H4 N/A: no baseline.
R-H11 PASS: 1 seed, post hoc, preliminary.

Earlier finding 1 of this note (the cost read as (1 - 1/c*)^2) is answered by the loss table and the revised answer.

Non-blocking.
1. Done means 1 says the entry covers part (ii) of DF74's "Not explained". It covers it in part: k = 60 is not read, c* at k = 300 is unresolved from 1 and the content of B is not split. The submission should say these stay open.
2. DF74's revive condition (a design that steps along u1 has to choose its order or scale estimator) is not met and the contract does not say so. The submission should record that part (ii) was read without it, and that the estimator question the answer raises (scatter loss 6.4 % and 23.0 % at k = 300, 500; no computable estimator read) stays open under that condition, so that it has a recorded follow-up.

QUOTE: bs_optimizer/theory/inbox/RUN.u2.md | what any computable scale estimator would lose
