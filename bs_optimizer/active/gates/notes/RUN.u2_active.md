## Audit of theory/inbox/RUN.u2.md (md5 87e70c3692d758cd1e5601387b32536f), active, 2026-12-14, HEAD d4094b4, job 20261214-045745_RUN.u2_audit_be55

VERDICT: BLOCK (one fix, wording and three numbers; the table and the choice "order 1 stays" hold).

Read: the contract; records/pipeline/RUN.u2/draft_87e70c36.json; knowledge/facts/DF74.md; knowledge/inbox/2026-12-14_0345_theory_LSORD.u2.md; theory/THEORY.md (Corollary of 5.10, Propositions 5.12, 5.12a, 5.13, 5.13b, §9 rows O4); bench/lsord_onestep.py.

Recomputed on a login-node CPU from lsord_mse.pt (md5 be6b7aff1df042f01b402faa5153959a matches), writing no file: the table's c*, T, B, 1/(1+V), the gap column and all SEs reproduce to the printed figures. No u1 step at k = 100, 300, 500 is at the cap estimate (one batch at k = 500 has order-k scale 0, the lower end, in L1-L8). m4 and m8 differ by at most 0.017 %; the degree 2, 3, 4 maximisers agree to 0.06 % and lie inside the sampled range. The identity c* = (eta+/m)/(1+V) is correct under the stated quadratic shape.

Finding 1 (must). L49 and L52 price the miss by (1 - 1/c*)^2, which is only what one multiplier on the same scattered scales recovers. The batch scatter also costs directly, against F's best single scale eta+ on u1. By the contract's own shape, 1 - mean_b Delta(eta_b)/Delta(eta+) = (1 - r)^2 + r^2 V, with r = m/eta+ = 1/(T B). Measured on the same file:
| k | lost, direct | (1 - r)^2 | r^2 V | the contract's (1 - 1/c*)^2 |
| 100 | 1.8 % | 0.7 % | 1.1 % | 0.5 % |
| 300 | 6.4 % | 0.0 % | 6.4 % | 0.5 % |
| 500 | 23.1 % | 0.1 % | 23.0 % | 6.5 % |
So "the only one of the three that costs more than 1 % of the step's decrease" is false of the scale's batch estimate: at k = 300 it costs 6.4 %, hidden because c* near 1 is T B above 1 cancelling 1/(1+V) below 1. The decision is scale estimate against line order, so this is the number a design would act on, and Done means 1 would put it into knowledge. Fix: at L49 and L52 give the loss against eta+ with its two parts, and say that (1 - 1/c*)^2 is the part a single multiplier recovers. The order-8 scales lose 1.3 %, 6.8 %, 23.8 %, so "order 1 stays" is unchanged and the case for the estimator question is stronger.

Finding 2 (not must). DF74 (L26) gives a revive condition for this item (a design that steps along u1 has to choose its order or scale estimator) and no design does yet; the contract does not say so. The work is a 10 s reduction already done, so it does not block; one sentence would record it.

Items: R-H00 PASS (decision named, 2 SE, effort small). R-H0a-c PASS (theory gives the split's form, not the sizes; DF74 leaves (ii) open; closed/INDEX has no such split). R-H0p PASS (orders and caps labelled as truncation and estimates; no best step, no several-step claim). R-H1 FAIL (finding 1: the "cost" is not the step's lost decrease). R-H2 PASS. R-H3 PASS (series order 8 labelled; quadratic shape checked). R-H5 PASS (not RUN.u1, not LSORD.u1/u2). R-H6 PASS. R-H8 N/A (no run). R-H10 PASS. R-H11 PASS (1 seed, post hoc, preliminary). R-H12 PASS (file md5, parent commit). R-H13 N/A (no GPU run). R-H14 PASS (new task from a fact difference). R-H15 PASS (covers (ii), leaves (i)). R-S1 PASS. R-S2 FAIL (finding 1). R-S3 PASS.

QUOTE: bs_optimizer/theory/inbox/RUN.u2.md | it is the only one of the three that costs more than 1 % of the step's decrease

## Delta audit of theory/inbox/RUN.u2.md (md5 c757939eb84bd0633d6558c18f7d7d6d), active, 2026-12-14, HEAD 19aa451a, job 20261214-051509_RUN.u2_audit_2728

VERDICT: PASS.

Read: the whole contract; this file, RUN.u2_closed.md, RUN.u2_knowledge.md; records/pipeline/RUN.u2/*.json; knowledge/facts/DF74.md; theory/THEORY.md L518 and L903; compact/AUDIT_RUBRIC.compact.md.

Rerun (login-node CPU, the contract's own script plus the offset/scatter difference, no file written; lsord_mse.pt md5 be6b7aff1df042f01b402faa5153959a matches): both tables reproduce, values and SEs. Scatter minus mean offset of the order-1 loss: +0.36 % (SE 0.41) at k = 100, unresolved; +6.35 % (SE 1.09) at k = 300; +22.9 % (SE 4.3) at k = 500. Order-8 mean offset at k = 100: 0.01 %. So the answer's "not resolved from each other" and "resolved" both hold. The algebra of the loss identity, of V/(1+V) after the multiplier and of Done means 2's (1 - 1/c*)^2/(1+V) is correct under the stated quadratic shape.

Earlier block (finding 1): fixed. L50-63 give the loss against F's best single scale with its two parts and say what (1 - 1/c*)^2 is; L66 restates the answer; the sentence "the only one of the three that costs more than 1 %" is gone. The knowledge role's line-number remark is fixed (THEORY.md:903 is row O4-a/b).

Items: R-H00 PASS (decision, 2 SE, small effort). R-H0a PASS (theory gives the split's form, not its sizes). R-H0b PASS (DF74 leaves (ii) open; saved file reused). R-H0c PASS (closed/ has no such split, as the closed role read it). R-H0p PASS (orders labelled truncations, caps estimates; one step; no best-step, several-step or end-loss claim). R-H0 block PASS. R-H1 PASS (the loss reported is the decrease lost against F's best single scale, named an oracle reference). R-H1b N/A (no design code). R-H2 PASS. R-H2a PASS (order 8 and the quadratic shape labelled and checked). R-H2b N/A (no miss, no run). R-H3 PASS. R-H4 N/A. R-H5 PASS. R-H6 PASS. R-H7 PASS. R-H8 N/A (no run). R-H9 N/A. R-H10 PASS (no GPU). R-H11 PASS (1 seed, post hoc, preliminary). R-H12 PASS (file, md5, commit 13edff0, script). R-H13 N/A. R-H14 PASS (new task from a fact's open item; one revision for one finding). R-H15 PASS. R-S1 PASS. R-S2 PASS. R-S3 PASS.

Non-blocking, for the submission that closes the task:
- One of the 64 order-1 scales at k = 500 is zero (arms L1 to L8; jvp has none). It is inside the measured 23.1 % (a zero step loses all of the decrease, 1/64 of the mean); the answer is unchanged. The fact should say so.
- DF74's revive condition (a design stepping along u1 has to choose its order or scale estimator) is not met; the submission should say part (ii) was read without it, and that k = 60, the unresolved offset at k = 300 and the content of B stay open (Done means 1 says "covering part (ii)").
- Done means 2's theory line should name the batch's line optimum as the order-k scale with k a parameter (USER_RULES B2), not only m8.

QUOTE: bs_optimizer/theory/inbox/RUN.u2.md | The order-8 scales lose 1.3, 6.8, 23.8 %: a higher order leaves the scatter loss in place. Order 1 stays.
