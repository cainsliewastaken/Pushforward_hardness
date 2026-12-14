# LSORD.u2: active audit (dispatcher fork of the active expert, job 20261214-032656_LSORD.u2_audit_20ee, 2026-12-14)

HEAD: 7109ecf
CONTRACT: bs_optimizer/theory/inbox/LSORD.u2.md contract_md5=042c0c44803aeb20e562312118ea29f6 (verified)
VERDICT: BLOCK (two items, both small text fixes; no run, no code)
Read: the contract whole; knowledge/facts/DF69.md; records/facts/lsord_mse.json; active/gates/notes/LSORD_theory.md; the run log node/lsord_mse.log (md5 fa13aac3, the blocks used); the closed/INDEX.md OH1 line.
Checked on CPU (login node, seconds, script outside the repo plus the contract's own script): the contract's script on bso_LSORD/mse/lsord_mse.pt (md5 be6b7aff1df042f01b402faa5153959a) reproduces every number of the table and of the C-arm paragraph. u is the saved per-state direction, independent of the scale batches (bench/lsord_onestep.py md5 793a6983, L10 and L25), so the one-curve identity of Method holds.

QUOTE: bs_optimizer/theory/inbox/LSORD.u2.md | At cap-set points the F optimum beyond the cap estimate is not claimed
QUOTE: bs_optimizer/theory/inbox/LSORD.u2.md | so a higher order pays at a state only if it moves the batch scales toward the scoring set's line optimum

## Findings

**M1 (must). c* at k = 60 is an F optimum beyond the cap estimate, which the contract says it does not claim.**
Under C-des at k = 60, 61 of 64 order-1 steps are within 0.98 of their cap and c* = 1.30. Recount on the saved file: c*·η_1 is above the batch's own C-des estimate on all 64 batches (largest 1.298 × top), and the largest scaled step is above every applied step (0.002814), so the value is an extrapolation of the quadratic with no data there. Under C-arm, c* = 1.05 puts 42 of 64 scaled steps above their own C-arm estimate. The table (L34 block), the Answer ("c* from 0.80 to 1.30") and Done means 1 would record both as F optima, against L48's own sentence and BEST_STEP's region. The same Answer sentence says the offset "is a matter of the scale's estimate and of the cap, not of the order", while L48 says it is not shown whether it comes from the 32-sequence batch or from the truncation.
Fix: print the k = 60 c* values as "extrapolated above the cap estimate, not read" (or drop them), give the offset range from k = 100, 300, 500 only (0.80 to 1.08), and replace "not of the order" by what was read: line orders 4 and 8 give the same D as order 2.

**M2 (must). The theory line of Done means 2 is not exact as worded.**
D = mean_b s_b(η_k − η_1) is exact (s_b is the secant slope, so it is the definition). "So a higher order pays at a state only if it moves the batch scales toward the scoring set's line optimum" does not follow from it: without a shape assumption on Δ(η) there need not be one optimum, and D > 0 can come with a move away from the maximiser. Under Δ concave on the applied range it is a necessary condition per batch (D_b > 0 implies Δ'(η_1)(η_k − η_1) > 0), and on the mean only as an average of that product; it is not sufficient (an overshoot moves toward and loses; a gain must also exceed the cost, Proposition 5.13).
Fix: state the line with "[shape: Δ concave in η on the applied range]" and "necessary, not sufficient", or record only the identity.

## Rubric, active row
- R-H00 PASS: decision, precision, effort named (L12-L14); zero run cost. Note N1.
- R-H0a-c PASS: block present; theory partly (Proposition 5.13 gives the rule, not the sign of D), knowledge partly (DF69 has D, theory's account covers u_c only), closed not tried (OH1 compared end losses).
- R-H0p FAIL (M1, M2); else PASS: orders are labelled truncations, caps estimates, one step, no reference used as a bar, ruling quotes match BEST_STEP L21 and L191.
- R-H5 PASS: not a repeat (LSORD_theory.md's post-hoc account is u_c only). R-H6 N/A: no constant enters the reading. R-H8 N/A: no run; the reading is post hoc (N2). R-H10 PASS: CPU read. R-H13 N/A: no run. R-H14 PASS: new task from fact difference 2. R-S3 PASS.

## Notes (not blocking)
- N1. The keep-or-raise decision is already readable from the log: at δ = 0.18 all four u1 states say "keep" (L54, L100, L146, L192 blocks), and no state says "raise" at δ = 0. What the task adds is the account of the recorded difference. L51's "keep at k = 60 and 500, indeterminate at 100 and 300" is the δ = 0 reading and should say so.
- N2. The table and the two causes are a post-hoc decomposition of one seed: the knowledge entry labels them "post hoc, preliminary".
- N3. The batch-level cause (why the batch order-2 term has its sign; batch size against direction or truncation error) stays open; the submission should point it at THEORY's open rows O4-a and O4-b, so it is not read as explained.
- N4. "F's decrease is still rising over [η_2, η_1]" (L43): what is shown is a positive secant over that interval.
- N5. DF69 cites LSORD_theory.md L493-L499, which the file does not have (the passage is at L95-L99): a knowledge fix, as L18 of the contract says.

# LSORD.u2: active audit, delta round on the revision (dispatcher fork of the active expert, job 20261214-033641_LSORD.u2_audit_d9f1, 2026-12-14)

HEAD: 7e474bf
CONTRACT: bs_optimizer/theory/inbox/LSORD.u2.md contract_md5=48e73eb0fa0ed0fad91be2ea94ea90ed (verified)
VERDICT: PASS
Read: the revised contract whole; the diff against the version blocked here (042c0c44); log node/lsord_mse.log (md5 fa13aac3) L49-L56, L100, L146, L187-L194; records/pipeline/LSORD.u2/revise_48e73eb0.json; knowledge/facts/DF69.md; records/facts/lsord_mse.json.
Checked on CPU (login node, seconds, script read from stdin, outside the repo) on bso_LSORD/mse/lsord_mse.pt (md5 be6b7aff1df042f01b402faa5153959a): u1 D and shorter/longer counts as in the table; k = 60 C-des c* c·η_1 above its batch's cap on 64 of 64 and above every applied step on 62; C-arm above its cap on 42; c* = 1.08 / 0.93 / 0.80 at k = 100 / 300 / 500 with no scaled step above its cap. The log lines cited for δ = 0, δ = 0.18 and orders 4 and 8 read as written.

QUOTE: bs_optimizer/theory/inbox/LSORD.u2.md | c* at k = 60 is not read
QUOTE: bs_optimizer/theory/inbox/LSORD.u2.md | is necessary, not sufficient, for a batch to gain

## Earlier findings
- M1 met: k = 60 c* is "not read", the range is 0.80 to 1.08 from k = 100, 300, 500, and "not of the order" is replaced by the k = 4, 8 readings and "is not read".
- M2 met: the line of Done means 2 carries the concave shape and "necessary, not sufficient"; under concavity Δ(η_k) − Δ(η_1) <= Δ'(η_1)(η_k − η_1), so the implication holds.
- N1 to N4 met (δ labelled; post hoc, preliminary; the two causes recorded open with O4-a/b and a revive condition; "secant"). N5 is knowledge's, still owed, not this contract's.

## Rubric, active row (whole contract)
- R-H00 PASS: decision, precision (sign per state of D) and effort (small, reason) named; no run.
- R-H0a-c PASS: block present and its three answers stand: theory gives the rule (Proposition 5.13), not the sign at a state; DF69 has D, not the u1 cause; closed not tried.
- R-H0p PASS: orders are labelled truncations and a design choice, caps root-test estimates, c* not read above them, one step, no reference used as a bar, nothing about training or the end loss.
- R-H5 PASS: Lookups now name the sibling LSORD.u1 and R23 and say this reading settles neither. The new knowledge/inbox DF49 readings are several-step readings and hold no one-step u1 value.
- R-H6 N/A: no constant enters the reading (δ = 0.18 is the parent's readout). R-H8 N/A: no run; post hoc, labelled. R-H10 PASS: CPU read. R-H13 N/A: no run. R-H14 PASS: a new content version of a new task.
- R-S3 PASS: one CPU reduction, no run.

R-H0a–c, R-H00, R-H5, R-H10, R-H14, R-S3: PASS; R-H6, R-H8, R-H13: N/A.
VERDICT: PASS
