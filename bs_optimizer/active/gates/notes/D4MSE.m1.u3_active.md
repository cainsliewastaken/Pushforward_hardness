# D4MSE.m1.u3: active audit

## First audit (dispatcher fork of the active expert, job 20261214-104558_D4MSE.m1.u3_audit_acdd)
Submission: bs_optimizer/theory/inbox/D4MSE.m1.u3.md, contract_md5 6b036bab0ed3dc6ac5a5575f57815d0f (md5sum checked). Job names HEAD 11869a0e (git object in this checkout: commit); checkout HEAD at the audit b40a27e7.
QUOTE: bs_optimizer/theory/inbox/D4MSE.m1.u3.md | The pooled family is the subspace z = (s, sg·1), so its best Φ₁ decrease is at most the weighted family's

VERDICT: BLOCK (one must finding; the answer itself, no further run now, stands on items 1 and 3).

M1 (must; L25-L26, L37). A2's "pooled" gain is one value per tensor, not one scalar for all tensors: bench/d4_onestep.py L1213-L1214 (gI = trP/(trP + trS), indexed by tensor), applied per tensor at L1373. In onestep_mse_r1/results.json (md5 c0e3bd460338d0a559290c92407219ec) A2 has 20 gains per batch, at k = 500 from 0.114 to 0.608 (batch means). So A2 is not in the subspace z = (s, sg·1); A2 and A3 are two points of the same per-tensor family (s, g_1..g_n). The inclusion in item 2 therefore says nothing about these arms, "not of the two families" has no two families behind it, and T2's "joint solve of item 2 for both families" would read one scalar gain against per-tensor gains, not the pooled target against the weighted one.
Minimal fix: state A2 as per-tensor pooled gains; drop the family inclusion (item 2 may keep the per-tensor linear solve: the joint optimum of (s, g_i) is neither arm); rewrite T2's reading as a comparison of the two targets (e.g. each gain vector as its target gives it at its own scale).

Other findings (none blocks).
W1. L25 takes gains common to the batches; the arms' gains are leave-one-batch-out per batch (d4_onestep.py L1214, L1373). Item 2 as algebra does not describe the arms exactly; say so.
W2. L33 "no design choice depends on which side of 0.2 it lies": the parent contract's outcome list opens a squared-error design question for the weighted target on "5W ahead" at >= 2 of 3 states. Name that branch and say what undecided does to it (neither opens nor bars it; T1 is the route). The conclusion holds: Proposition 5.11, not the 20 %, decides adoption.

R-H00: PASS (decision, precision, effort named; not measuring is the proportionate outcome). R-H0a: PASS (Prop. 5.11, Thm 4.9(5), THEORY L418 as cited). R-H0b: PASS (DF93 L6, L43 checked). R-H0c: PASS (closed/INDEX.md: only OH5, another question).
R-H5: PASS. R-H6: PASS (the 20 % is called not derived; parent L87). R-H8, R-H10, R-H13: N/A (no run, no code change). R-H14: PASS (opened from a fact difference). R-S3: PASS.

## Second audit (dispatcher fork of the active expert, job 20261214-110655_D4MSE.m1.u3_audit_812e)
Submission: bs_optimizer/theory/inbox/D4MSE.m1.u3.md, contract_md5 3e8d4e30ecb14f284dacf666aca4df32 (md5sum checked). Job names HEAD 4410ae01; checkout HEAD at the audit 8422e1ed.
QUOTE: bs_optimizer/theory/inbox/D4MSE.m1.u3.md | So the ratio 0.23 / 0.08 / 0.28 is the margin between these two target constructions, and the joint solve does not give what that margin would be at a best step.

VERDICT: PASS (no must finding).

M1 of the first audit is repaired. A2 is stated as per-tensor pooled gains (20 values; checked: bench/d4_onestep.py L1213-L1214 gI_loo of shape (batches, tensors), L1373 passes it to A2), the family inclusion and "not of the two families" are gone, and T2 reads the two targets' gain vectors, each at its own scale. Item 2's algebra checked: z = (s, s g_i) enters linearly; beta is in range(H) because Hz = 0 gives G^{1/2} U_b z = 0 for every b and x is in range(G).
Items 1 and 3 checked: D4MSE.m1 L87 (the 20 % is a disclosed constant); THEORY L408, L419, L564, L656 say what is cited. The answer (no further measurement now) follows from them.

Wording findings (do not block; for the theory merge).
- W2 (kept from the first audit). "no design choice depends on which side of 0.2 it lies": the parent contract opens a squared-error design question for the weighted target on "5W ahead" at >= 2 of 3 states. Undecided neither opens nor bars it; T1 is the route.
- W4. "positive beyond 2 SE at all four states": at k = 150 all 64 A3s batches and 31 of A2s's are "left R or unclassified" (DF93 scales table). Label it where merged.
- W5. "The joint solve's optimum is neither arm" is by construction, not checked at the states; read it as "neither arm is built as that optimum".
- W6. "Tried before" omits D4MSE.u1, D4MSE.m1.u1 and .u2.

R-H00: PASS (decision, precision, effort and stop named; not measuring is proportionate). R-H0a: PASS (partly: Theorem 4.9(5), "Use in a design", Proposition 5.11). R-H0b: PASS (DF93 L37, L39, L43). R-H0c: PASS (closed/INDEX.md has no row on this margin).
R-H5: PASS. R-H6: PASS (no design proposed; the 20 % is called not derived). R-H8: N/A (no run). R-H10: N/A. R-H13: N/A. R-H14: PASS (opened from a fact difference; no directory move). R-S3: PASS (no further agent or run).
