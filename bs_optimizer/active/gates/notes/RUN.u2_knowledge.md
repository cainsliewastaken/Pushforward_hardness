## Audit of theory/inbox/RUN.u2.md, knowledge, 2026-12-14, job 20261214-045745_RUN.u2_audit_14ec

contract_md5: 87e70c3692d758cd1e5601387b32536f

VERDICT: BLOCK (one must finding: the cost of the batch scatter; the table and "order 1 stays" hold).

RULINGS (as the contract quotes them): "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1): obeyed, orders are labelled truncations and design choices, caps estimates. "Anything about more than one step or about the final loss." (§8): obeyed, one step per state.

R-H0p PASS: one-step readings of a line model along one direction; no claim about the best step, R, training or end loss; no reference optimizer compared.

R-H0b PARTLY_MEASURED (first item). INDEX.md and ASSETS.md read. Matches: DF74 (c* 1.08 / 0.93 / 0.80 on the same file; its open item (ii) is this question), DF69 (parent run and saved file), DF64 (the spread factor 1/(1+V) on CE gain steps), DF75 (another split of a line-optimum ratio from saved output, other optimizers, states and question). None splits the MSE u1 offset into truncation, batch mean and scatter.
R-H0b products PASS: lsord_mse.pt reused (ASSETS.md row of bso_LSORD/mse/); no new product.

Recomputed (login-node CPU, lsord_mse.pt md5 be6b7aff1df042f01b402faa5153959a, no file written): c*, T, B, 1/(1+V), the gap column and every SE of the table reproduce; no order 1-8 step at k = 100, 300, 500 is at the cap estimate (one batch at k = 500 sits at scale 0); m4 and m8 differ by at most 0.017 %; the degree 2, 3, 4 maximisers agree to 0.07 % and lie in the sampled range.

Finding 1 (must). The cost given is (1 - 1/c*)^2, the part one common multiplier on the same scattered scales recovers. What the 32-sequence scales lose against F's best single scale on u1, under the contract's own quadratic shape, is (1 - r)^2 + r^2 V with r = m over that scale. Measured: 1.8 %, 6.4 %, 23.1 % at k = 100, 300, 500, of which the scatter term r^2 V is 1.1 %, 6.4 %, 23.0 %, against (1 - 1/c*)^2 = 0.5 %, 0.5 %, 6.5 %. At k = 300 c* is near 1 because T B above 1 offsets 1/(1+V) below 1, not because the scale's batch estimate is cheap. Done means 1 would record these costs and the answer as a fact, and a design choosing an estimator would read them. Fix: give the loss against the best single scale with its two parts beside (1 - 1/c*)^2, say what each is, and restate "the only one of the three that costs more than 1 %". "Order 1 stays" is unaffected.

R-H2 FAIL: finding 1 (the part recovered by a multiplier stated as the offset's cost).
R-H11 PASS: 1 seed, post hoc, preliminary.
R-H12 PASS: input path, md5, parent commit 13edff0 and script given; DF74's c* and D match the fact.
R-H14 PASS: new task from DF74's open item.
R-H15 PASS: no difference between published optimizers; covers DF74 (ii), leaves (i).
R-S1 PASS. R-S2 FAIL: finding 1.
Wording (does not block): the open rows O4-a/b are at theory/THEORY.md:903, not :901.

QUOTE: bs_optimizer/theory/inbox/RUN.u2.md | it is the only one of the three that costs more than 1 % of the step's decrease
R-H0b: PARTLY_MEASURED
ROW: BLOCK
