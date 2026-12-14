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
