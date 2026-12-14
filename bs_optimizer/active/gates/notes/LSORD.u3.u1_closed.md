# LSORD.u3.u1: closed audit (closed dispatcher fork, job 20261214-105922_LSORD.u3.u1_audit_9cad, 2026-12-14)

HEAD: 3095a914 (job); 3d65f235 at the time of writing
CONTRACT: bs_optimizer/theory/inbox/LSORD.u3.u1.md contract_md5=501a79f665dc26025ced7197deaa9937 (verified)
Read: the contract whole; closed/INDEX.md (OH1 and LSORD.u1 rows) and closed/SUMMARY.md (as held, LSORD.u1 line at HEAD); knowledge/facts/DF50.md, DF95.md, DF54.md; records/facts/lsord_ce_r2.json (difference 1); summary.txt of the three run folders; the scale lines of bench/oh1.py at 8b899a1; LSORD.u3_closed.md; LSORD.u3.u1_active.md. No run, no GPU.

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: order 2 is named a truncation of the scale rule.
L191 (§8): "Anything about more than one step or about the final loss." Obeyed: every several-step reading is called a measurement.

## First item: R-H0c, already tried?
PASS. No closed or held item settles the CE several-step or end-loss effect of the order. OH1 (closed by the owner, this task only; closed/INDEX.md L16) produced the runs and drew no order conclusion. LSORD.u1 (on hold) is the MSE cause. DF54's grid (re-implementation era, seed 5) has line k = 2, 4, 8 and uncapped jvp arms at other scale factors and no order-1 line arm, so it does not answer it. DF50 and DF95 state the three differences and "no consistent sign"; the seed-spread reading, the equal-flops count and the two extra differences between the arms are new readings of saved output, and nothing is rerun. In oh1.py the line arm searches (0, top) and the jvp arm caps only above top, as the contract's (b) implies.

QUOTE: bs_optimizer/theory/inbox/LSORD.u3.u1.md | - R-H0c closed: TRIED. These runs belong to OH1, closed by the owner (`closed/INDEX.md` L16).
QUOTE: bs_optimizer/theory/inbox/LSORD.u3.u1.md | So arm 3 minus arm 1 is not an order-2 minus order-1 line effect
QUOTE: bs_optimizer/theory/inbox/LSORD.u3.u1.md | **State of the cause.** This task closes the reading.

## Findings
M1 (must, R-H5). The contract has no `## Lookups` section (WORKER_GUIDE §4): its sections are RULINGS, Decision, Needed?, the reading, Predictions, Done means, New readings for DF50. R-H5 reads "present and accurate, else FAIL". The Needed? block's citations are right. Fix: add the section: theory relied on (BEST_STEP §8; THEORY "Scope of 5.13 over several steps", Proposition 5.13, §8(e)); facts with labels (DF49, DF50, DF95, DF69, preliminary); assets reused (the three run folders, oh1.py at 8b899a1), none produced; tried before (OH1 closed, LSORD.u1 on hold, LSORD.u2, LSORD.u3, DF54's grid); movement history (from DF95 difference 1; no loop). Same finding as the active note's M1. No reading, number or decision changes.

Not blocking:
W1. "R-H0c closed: TRIED" reads as if the question had been tried and settled. What was run is the arm pair (OH1); the question is not settled by any closed or held item.
W2. The settle condition names only a paired several-step chain of line k = 1 against k = 2. Per-step causes come first: LSORD.u1's condition starts with the one-step pair at OH1 v2's own states (DF95 used OH1 v4's states, a stand-in). The chain settles the order effect, not why arm 3 minus arm 1 has its values, which includes (a) and (b). The closed/INDEX.md line should carry both steps, per-step first.
W3. The cause goes to closed/INDEX.md and closed/SUMMARY.md as on hold, inconclusive, in the commit that changes the task's state (the contract's OWED line).

## Row
R-H9 PASS: nothing is closed as research; the cause is held as inconclusive with what would settle it (W2).
R-H14 PASS: a new task from DF95's difference 1; no return to a directory.
R-H5 FAIL (M1). The task itself is not a repeat.
R-H1 PASS: arm 1 and arm 3 are what the text says; the difference is not called an order effect.
R-H3 PASS: orders are named (1 and 2), as truncations.
R-H4 N/A: no published-optimizer value enters the decision.
R-H11 PASS: 3 seeds, one run per cell, CE, labelled preliminary.
R-H0p on this row: PASS. No order is called the best step, the cap is not called R, no reference is a bar.
R-H0c: NOT_TRIED
ROW: FAIL
VERDICT: BLOCK

# LSORD.u3.u1: closed audit, revision (closed dispatcher fork, job 20261214-112528_LSORD.u3.u1_audit_7f1a, 2026-12-14)

HEAD: b75f25be (job); f289379f at the time of writing
CONTRACT: bs_optimizer/theory/inbox/LSORD.u3.u1.md contract_md5=6947d8649b2248171ff4ab00a0942cf3 (verified)
Read: the whole contract and its diff 96b981d1 to e9cdd015; the closed note on 501a79f6 and the active note on it; closed/INDEX.md (OH1, LSORD.u1, RUN.u3, Tb rows) and the OH1 lines of closed/SUMMARY.md at f289379f; the LSORD rows of knowledge/INDEX.md and ASSETS.md; THEORY "Scope of 5.13 over several steps" and the RUN.u5 bullet. No run, no GPU.

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: order 2 is named a truncation of the scale rule.
L191 (§8): "Anything about more than one step or about the final loss." Obeyed: every several-step reading is called a measurement.

## First item: R-H0c, already tried?
PASS. Unchanged from the first audit: no closed or held item settles the CE several-step or end-loss effect of the order. OH1 (closed by the owner, this task only; closed/INDEX.md L16) produced the runs and drew no order conclusion; LSORD.u1 (on hold, with RUN.u5 under it) is the MSE cause; DF54's grid has no order-1 line arm. No new closed or held line since bears on it. Nothing is rerun.

QUOTE: bs_optimizer/theory/inbox/LSORD.u3.u1.md | - Tried before: OH1, closed (`closed/INDEX.md` L16); LSORD.u1, on hold (`closed/INDEX.md` L37)
QUOTE: bs_optimizer/theory/inbox/LSORD.u3.u1.md | So arm 3 minus arm 1 is not an order-2 minus order-1 line effect
QUOTE: bs_optimizer/theory/inbox/LSORD.u3.u1.md | **State of the cause.** This task closes the reading.

## Findings
M1 of the first audit is met: `## Lookups` is present with theory, facts with labels, assets reused (none produced), tried before with what differs, and movement history.

Not blocking:
W1 (carried). "R-H0c closed: TRIED" means the arm pair was run (OH1), not that the question was settled.
W2 (carried). The settle condition names only the paired several-step chain. LSORD.u1's starts with the per-step pair at OH1 v2's own states; DF95's pair is at OH1 v4's states, a stand-in. The closed/INDEX.md line carries both, per-step first: the chain reads the order effect, and it alone does not say why arm 3 minus arm 1 has its values ((a), (b)).
W3. The THEORY.md line pointers in Needed? and Lookups are a few lines off at HEAD (Scope of 5.13 is L743, RUN.u5 L746); the names identify the statements.
W4. The cause goes to closed/INDEX.md and closed/SUMMARY.md as on hold, inconclusive, in the commit that changes the task's state (the contract's OWED line).

## Row
R-H9 PASS: nothing is closed as research; the cause is held as inconclusive with what would settle it (W2).
R-H14 PASS: a new task from DF95's difference 1; no return to a directory.
R-H5 PASS: Lookups present; the task is not a repeat.
R-H1 PASS: arm 1 and arm 3 are what the text says; the difference is not called an order effect.
R-H3 PASS: orders are named (1 and 2), as truncations.
R-H4 N/A: no published-optimizer value enters the decision.
R-H11 PASS: 3 seeds, one run per cell, CE, labelled preliminary.
R-H0p on the whole contract: PASS. No order is called the best step, the cap is not called R, no reference is a bar, no end loss revises the order rule.
R-H0c: NOT_TRIED
ROW: PASS
VERDICT: PASS
