## Audit of theory/inbox/RUN.u1.md (md5 241859ed648fc78f09791ac84d4971cd), closed, 2026-12-14, HEAD 0ed5aaa, job 20261214-045613_RUN.u1_audit_7d6c

VERDICT: PASS.

RULINGS:
- BEST_STEP §1: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: line orders are called truncations and a design choice of the scale rule, caps root-test estimates (contract line 9); 0.9 and 0.5 are stated readout conventions that enter no design.
- BEST_STEP §8 non-result: "Anything about more than one step or about the final loss." Obeyed: one step per state; line 22 excludes training and end loss.

R-H0c PASS (first). Not tried, closed or held. closed/INDEX.md: LSORD.u1 (line 37) is the several-step order question; no line splits the order-2 move of a batch line scale into its terms. knowledge: DF74 records exactly this item as open ("(i) why the batch's order-2 term has its sign at a state"), DF69 is its parent run; no asset holds series coefficients a_j, b_jl along u1 at these states (ASSETS.md row of bso_LSORD/mse/; run_dir in bench/lsord_onestep.py returns D, eta, raw_jvp, top, rho only); no bench/runu1* file and no bso_RUNU1 folder exists. Not flawed by design: the identity (lines 26-28, checked: it is phi_2 - phi_1 of the two line models) gives the terms, not their values at a state. Siblings are disjoint: RUN.u2 is item (ii) (offset of the batch scales), RUN.u3 is the tuned rates.

R-H0p PASS: no claim on R, the best step or training; F named a stand-in for the full data.
R-H9 PASS: nothing moves to closed/.
R-H14 PASS: new task from a fact's open item; no earlier move of it.
R-H5 PASS: Needed? and Lookups present and accurate at the cited lines (DF74 lines 12, 15, 26; closed/INDEX.md:37; ASSETS.md:178; theory/THEORY.md row O4-a/b was line 901 at the draft commit, 903 since e207224). Reuses states, batches, F and lsord_mse.pt.
R-H1 PASS: eta_1, eta_2 and caps are read from the parent's saved output and reproduced by check C1; F's loss by C2; S_F is read at the batch's eta_1, as line 37 says.
R-H3 PASS: order 2 is the object asked about, labelled a truncation.
R-H4 N/A: no baseline.
R-H11 PASS: 1 seed, preliminary, post hoc direction choice (lines 9, 66).

Non-blocking (wording):
1. DF74 carries a revive condition for this item that the contract does not mention (lines 3, 75 say only that no run was asked). The condition is not met (no design steps along u1), and it is not a closed/ entry; the task stands as the follow-up of an open why (charter, "Every open why gets a test at once"). The Done-means-2 submission should say that item (i) was tested without the revive condition, so DF74's wording and knowledge/SUMMARY.md's "open, with no task" are updated with it.
2. Lookups has no movement-history line (WORKER_GUIDE §4): history checked here, new item, no loop.
3. DF74 reads orders 4 and 8 giving D close to order 2's; citing it would say why the order-2 terms are the ones split.

QUOTE: bs_optimizer/knowledge/facts/DF74.md | Revive condition for both: a design that steps along the pooled-gain direction has to choose its line order or its scale estimator.
