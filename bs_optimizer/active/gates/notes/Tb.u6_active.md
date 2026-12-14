# Tb.u6 active audit, contract_md5 1f7fc922292bb2e08dc0ddbe89295029 (dispatcher fork of the active expert, job 20261214-033641_Tb.u6_audit_124d, HEAD 7e474bf)
CONTRACT: bs_optimizer/theory/inbox/Tb.u6.md (md5sum checked). Active row only, not the consolidated verdict. The other roles' Tb.u6 notes were not read.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "Anything about more than one step or about the final loss." (§8, not proved)

DECISION: whether a new test of the gap between the tuned aux rate and the one-step best is opened now, or it stays with R8's end-loss part and the open P6_aux WHY held by Tb

## Checked
- records/facts/tb_ce.json difference 3; DF70; MF3; F17; Tb.u4 (draft) and its triggers; Tb.u1's method and predictions; D1 rev 2.7 (states, batches); Tb rev 2.2 stop condition; Tb_theory.md scoring of tb_ce; THEORY L157, L848, Corollary of Proposition 5.10; CHARTER's per-step-causes entry. No GPU, no run.
- Item 1 recomputed: dec(d) - dec(d_mu) = -2.8168e-2 (state 150), -5.365e-4 (state 500). The inference "loss at s = 1 above loss at s = 0, so the minimiser is below 1 on a unimodal line" is correct; unimodality is a shape hypothesis, not a truncation.

## Row
- R-H0p PASS: nothing about the final loss is claimed; no bar; no path effect diagnosed.
- R-H00 PASS: both outcomes possible, one sign is enough for item 1, effort small.
- R-H0a-c PASS as far as answered.
- R-H5 PASS: Tb, Tb.u1, Tb.u4 named; overlap with Tb.u4 noted below.
- R-H6 PASS; R-H8, R-H10, R-H13 N/A: no run, no code.
- R-H14 FAIL (finding 1): an open per-step cause is deferred with nothing that tests or revives it.
- R-S3 PASS.

## Findings
1. MUST. Item 2 leaves the estimator cause open ("Whether these two batches are typical is not measured"), and no open task reads it: Tb.u1 uses the same states and the same one-batch step d, tb_ce_k300 is one more state with one batch, D1 reads one batch per state. T1-T4 do not catch it either. So item 5's "the step-level causes of the P6_aux WHY are still being tested (k = 300, Tb.u1)" does not hold for this cause, and CHARTER's order (per-step causes first; every open why gets a test) is not met. Fix, either: (a) request the cheap test - at the saved states 150 and 500, published Muon's step from several fresh batches with the same optimizer state, L(theta + d_mu) against L(theta + d) on F per batch (and s_line of d_a if wanted), a login-GPU diagnostic of minutes - by a WHY-OPEN line with its TEST file; or (b) state why no outcome of it can change the decision (R-H00), and add a revive trigger for it. The corollary of Proposition 5.10 does not settle it: it compares a batch population's scale with its mean step's, and says nothing about where one batch's line optimum lies in the population.
2. "Open elsewhere" and T4: T4 reads s*_{a|mu} from Tb.u1's output, but Tb.u1's contract does not print or score it (it prints a_a, c_mua, c_aa), and the only request for it is in Tb.u4, unsigned. Add an OWED line or name who computes it. T4 also does not "contradict item 1": an order-1 value on A of at least 1 against the all-order sign on F would show that order 1 is not the loss along that line.
3. T1-T3 are cited by line number from Tb.u4, a draft not signed (its active row was BLOCK). Write the three triggers out here, or cite where R11's trigger is already tracked.
4. "F17 ... 3 seeds": F17 has 2 admissible seeds (5, 7; knowledge/facts/F17.md, correction C1), and the reading used is labelled "Interpretation (open)". No decision rests on it here.
5. T1-T4 give R8's own question (the aux rate against lr_M, over training) no trigger if BENCH2 shows it on another problem; T3 is about the interaction only.
6. Soft: Tb.u4 and Tb.u6 both hold R8's end-loss part; one note could carry both.

QUOTE: bs_optimizer/theory/inbox/Tb.u6.md | Whether these two batches are typical is not measured.

ROW: BLOCK
