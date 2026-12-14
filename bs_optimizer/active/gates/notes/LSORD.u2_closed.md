# LSORD.u2: closed audit (closed dispatcher fork, job 20261214-032656_LSORD.u2_audit_e49b, 2026-12-14)

HEAD: 7109ecf (job)
CONTRACT: bs_optimizer/theory/inbox/LSORD.u2.md contract_md5=042c0c44803aeb20e562312118ea29f6 (verified)
Read: the contract whole; closed/INDEX.md (OH1, OH2, OH1v5 rows at HEAD; the rest as held) and closed/SUMMARY.md; records/facts/lsord_mse.json; knowledge/facts/DF69.md; the R23 bullet of knowledge/SUMMARY.md; theory/THEORY.md Propositions 5.12, 5.12a, 5.13 and the open table; active/gates/notes/LSORD.u2_active.md, LSORD.u2_knowledge.md, LSORD.u1_closed.md; the lines of node/lsord_mse.log and bench/lsord_onestep.py cited. No run, no GPU. The table was not re-run here (the knowledge and active notes each reproduced it).

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: every order is called a truncation and a design choice of the scale rule.
L191 (§8): "Anything about more than one step or about the final loss." Obeyed: one step per state, no end loss.

## First item: R-H0c, already tried?
PASS, not tried. OH1 (closed by the owner, "this task only, no research avenue") compared order-k arms by end loss. theory's post-hoc c* account (LSORD_theory.md) covers u_c only, and DF69 lists the u1 negative D as uncovered. No closed or held item splits D by the batches order 2 shortens and lengthens. Proposition 5.12a's requested read (P12140254th-read) is another quantity (end slopes at stepped points). Not measuring what the theory gives: the sign of D at a state is not given by Proposition 5.10 or 5.13.

QUOTE: bs_optimizer/theory/inbox/LSORD.u2.md | What this does not show: why the batch's order-2 term has the sign it has at a state
QUOTE: bs_optimizer/theory/inbox/LSORD.u2.md | A knowledge inbox submission records the table and the two causes with the labels above
QUOTE: bs_optimizer/theory/inbox/LSORD.u2.md | Tried before: none found in closed/INDEX.md for the order of one step's line scale.

## Findings
M1 (must, R-H9; contract L48 and "Done means"). The task answers which way order 2 moves the batch scales and whether F rises there. It leaves unread why the batch's order-2 term has that sign at a state, and whether the offset of the batch scales from F's optimum comes from the 32-sequence batch or the truncation (L48). "Done means" records only the table, the two causes and the identity for D. Once DF69's "uncovered: the u1 negative D at k=60 and k=500" is marked covered by this task, the unread part is in no knowledge cover line, no hold and no revive condition: a gap with no follow-up (charter §7, closed role). Fix: add to "Done means" that the knowledge entry records these two as uncovered and open, not closed, with their place in the theory's open table (O4-a, O4-b, theory/THEORY.md L868) and one revive condition, for example: a design that steps along the pooled-gain direction has to choose its line order or scale estimator. No run is asked for.

Not blocking:
W1. "Tried before" names closed/INDEX.md only. It omits active/: the sibling LSORD.u1 (several steps, order 2 against jvp) and request R23, neither of which this task settles (WORKER_GUIDE §4). One line naming both, and saying the u1 one-step reading does not close R23 (a) or the order question, fixes it.
W2. "a matter of the scale's estimate and of the cap, not of the order" (Answer) reads wider than L48, which leaves batch against truncation unseparated. The active note (M1) and knowledge note (W2) already ask for this change.

## Row
R-H9 FAIL (M1). Nothing moves to closed/; no closed/INDEX.md line changes with this audit.
R-H14 PASS: new task from a fact difference; nothing returns to an earlier directory.
R-H5 PASS: not a repeat; no run, the saved lsord_mse.pt is reused (W1).
R-H1 PASS: u1 is the saved direction and the scale batches are drawn independently of it (bench/lsord_onestep.py L25), F is one fixed set, so D is the difference of one curve at two applied scales.
R-H3 PASS: orders are parameters (2, with 4 and 8 read in the log), the quadratic fit labelled order 2 in eta.
R-H4 N/A: no published-optimizer baseline.
R-H11 PASS: 1 seed, MSE, labelled preliminary.
R-H0p on this row: PASS. No order is called the best step, caps are estimates, no reference is a bar.
R-H0c: NOT_TRIED
ROW: FAIL
VERDICT: BLOCK

## Delta round on the revision (closed dispatcher fork, job 20261214-033641_LSORD.u2_audit_4643, 2026-12-14)

HEAD: 7e474bf (job)
CONTRACT: bs_optimizer/theory/inbox/LSORD.u2.md contract_md5=48e73eb0fa0ed0fad91be2ea94ea90ed (verified)
Read: the diff 5a9e6c8..e536ffa of the contract whole; closed/INDEX.md (read at HEAD: the OH1, OH2, OH4 rows; the rest as held); knowledge/facts/DF69.md; the open table of theory/THEORY.md (L868); lines L54-L56 and L192-L194 of node/lsord_mse.log. No run, no GPU.

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: orders are labelled truncations of the scale rule.
L191 (§8): "Anything about more than one step or about the final loss." Obeyed: one step per state, no end loss.

## First item: R-H0c, already tried?
PASS, not tried (unchanged). Lookups now names LSORD.u1 and R23 as well as closed/INDEX.md; neither settles this reading. No closed or held item asks it.

## Earlier findings
M1 (R-H9) resolved: "Done means" 1 now records both unread parts as uncovered and open, with their open-table rows (O4-a, O4-b) and a revive condition; no run is asked for.
W1 resolved: active/ consulted and named. W2 resolved: the Answer now says batch against truncation is not read.

QUOTE: bs_optimizer/theory/inbox/LSORD.u2.md | The same entry records as **uncovered and open**, not closed by this task
QUOTE: bs_optimizer/theory/inbox/LSORD.u2.md | Revive condition for both: a design that steps along the pooled-gain direction has to choose its line order or its scale estimator.
QUOTE: bs_optimizer/theory/inbox/LSORD.u2.md | the one-step u1 reading here settles neither R23 (a) nor the several-step order question.

## Row
R-H9 PASS: nothing moves to closed/; no closed/INDEX.md line changes; the unread parts carry a follow-up line and a revive condition.
R-H14 PASS. R-H5 PASS (not a repeat; saved lsord_mse.pt reused). R-H1 PASS. R-H3 PASS (orders 2, 4, 8 as parameters; the fit labelled order 2 in eta). R-H4 N/A. R-H11 PASS (1 seed, MSE, preliminary).
R-H0p on this row: PASS. No order is called the best step, caps are estimates, no reference is a bar.
R-H0c: NOT_TRIED
ROW: PASS
VERDICT: PASS
