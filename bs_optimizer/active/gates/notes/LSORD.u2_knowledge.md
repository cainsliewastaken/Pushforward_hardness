# LSORD.u2: knowledge audit (knowledge role, dispatcher fork, job 20261214-032656_LSORD.u2_audit_7ea5)
CONTRACT: bs_optimizer/theory/inbox/LSORD.u2.md md5 042c0c44803aeb20e562312118ea29f6
HEAD: 7109ecf

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: every order is called a truncation and a design choice of the scale rule.
L191 (not proved): "Anything about more than one step or about the final loss." Obeyed: one step per state, no end loss.

## First item, R-H0b: PARTLY_MEASURED
Searched: knowledge/INDEX.md and knowledge/ASSETS.md (whole, at the expert's frame, plus the LSORD rows added since), DF24, DF49, DF69, knowledge/SUMMARY.md R23 bullet, the sibling draft theory/inbox/LSORD.u1.md (several steps, a different question).
- DF69 holds D = mean(Δ_2 − Δ_1) on u1 at the four states (C-des; DF69 L18). It does not hold the split by longer and shorter batches, the secant signs, or c* on u1. DF69's cover line lists the u1 negative D at k = 60 and 500 as uncovered; this contract covers it.
- Product reused: bso_LSORD/mse/lsord_mse.pt (ASSETS row of lsord_mse, DF69). No run, no new product.

## Numbers checked
CPU re-run of the contract's own reduction on lsord_mse.pt (md5 be6b7aff1df042f01b402faa5153959a, matches; login node, python -I, 2 threads). All table entries match: D, the shorter / longer / same counts, the secant signs (13/0; 42/22; 30/34; 29/33), c* 1.30 / 1.08 / 0.93 / 0.80, D from fit, 10 of 13 at the cap with median eta_2/top 0.950, and the C-arm values at k = 60 (43 shorter, 30/13, c* 1.05) and k = 500. The log (md5 fa13aac3) gives D, SE and the 58-of-64 count as quoted (L54, L57, L64, L100, L146, L192). The direction u1 is the saved one and does not depend on the scale batch (bench/lsord_onestep.py L193), so "one curve per state" and the identity for D hold.

## Wording (non-blocking; apply in the fact or with a revision)
W1. c* = 1.30 at k = 60 lies beyond every C-des applied step (top at most 0.002814), so it is an extrapolation of the order-2 fit; say so beside it. The fit's largest residual there is 0.0060, against D = 0.0049.
W2. "a matter of the scale's estimate and of the cap, not of the order" reads wider than "What this does not show" (batch estimate or truncation not separated); limit it to orders 2 to 8 on the same batches (k = 4, 8 repeat D, log L55, L56, L193, L194).
W3. "reads keep at k = 60 and 500 and indeterminate at k = 100 and 300" is the δ = 0 reading; under δ_2 all four read keep (L54, L100, L146, L192).
W4. Lookups and Needed? do not name the reused ASSETS row or the fact the task will produce (WORKER_GUIDE §4).

## Row
R-H0b+: N/A. No estimator is built or run.
R-H2: PASS. The objects compared are named; caps are labelled root-test estimates; fit labelled a truncation.
R-H11: PASS. 1 seed, MSE, labelled preliminary.
R-H12: PASS. Saved file, md5, parent commit 13edff0 and the script are given.
R-H14: PASS. New task from a fact difference; no history.
R-H15: PASS. No optimizer difference is added. The u1 part of DF69's cover line is answered by this task.
R-S1: PASS. "Mode" is not used.
R-S2: PASS, with W1 to W3.
R-H0p on this row: PASS. No order is called the best step, no reference is a bar, nothing about training.

## Owed by knowledge
OWED: correct DF69's LSORD_theory.md line citations (L485, L487-L491 and L493-L499 point past the 101-line file; the SCORED lines are L89-L93 and the post-hoc account L95-L99) | knowledge | none

QUOTE: bs_optimizer/theory/inbox/LSORD.u2.md | So the sign of D is fixed by which way order 2 moves each batch scale and whether F's curve rises or falls there.
QUOTE: bs_optimizer/theory/inbox/LSORD.u2.md | The two resolved states have **opposite causes**.
R-H0b: PARTLY_MEASURED
ROW: PASS
VERDICT: PASS

## Delta round on the revision (job 20261214-033641_LSORD.u2_audit_059c)
CONTRACT: bs_optimizer/theory/inbox/LSORD.u2.md md5 48e73eb0fa0ed0fad91be2ea94ea90ed
HEAD: 7e474bf

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: orders are labelled truncations and a design choice of the scale rule.
L191 (not proved): "Anything about more than one step or about the final loss." Obeyed: one step per state, no end loss.

## First item, R-H0b: PARTLY_MEASURED (unchanged)
Since the earlier round the new knowledge entry is the Tb fact (Muon group split), which holds nothing on the line order along u1. DF69 (D on u1, L18) and the reused ASSETS row (L174) stand as cited. No run, no new product.

## Changes checked (diff 042c0c44 -> 48e73eb0)
CPU recount on lsord_mse.pt (md5 be6b7aff1df042f01b402faa5153959a; login node, seconds, python -I): k = 60 C-des c*·η_1 above its cap estimate on 64 of 64 and above every applied step on 62; C-arm above its cap on 42; k = 100, 300, 500 c* = 1.08 / 0.93 / 0.80 with no scaled step above its cap, so "0.80 to 1.08" is read under the stated rule. D and the shorter / longer counts repeat. Log (md5 fa13aac3): the δ = 0 and δ = 0.18 readings (L54, L100, L146, L192) and the k = 4, 8 values (L55, L56, L193, L194) are as written. THEORY.md L868 is the O4-a/b row. W1 to W4 of the earlier round are met.

## Row
R-H0b+: N/A. No estimator is built or run.
R-H2: PASS. Caps labelled root-test estimates; c* not read above them; the fit labelled a truncation.
R-H11: PASS. 1 seed, MSE, post hoc, preliminary.
R-H12: PASS. Saved file, md5, parent commit 13edff0 and the script are given.
R-H14: PASS. New task from a fact difference; no move back.
R-H15: PASS. No optimizer difference is added; Done means 1 records the two unread causes as open with a revive condition.
R-S1: PASS. "Mode" is not used.
R-S2: PASS.
R-H0p on the whole contract: PASS. No order is called the best step, no reference is a bar, nothing about training.

## Owed by knowledge (not blocking this contract)
When the Done means 1 entry is merged: its two open causes go in knowledge/SUMMARY.md "Unexplained differences" with a COVERED: or REQUESTED: ending. The DF69 line-citation OWED line above is still open (DF69 still cites LSORD_theory.md L487-L499).

QUOTE: bs_optimizer/theory/inbox/LSORD.u2.md | c* at k = 60 is not read
QUOTE: bs_optimizer/theory/inbox/LSORD.u2.md | The same entry records as **uncovered and open**, not closed by this task
R-H0b: PARTLY_MEASURED
ROW: PASS
VERDICT: PASS
