## 2026-12-14: active audit of MCOS.u2 (job 20261214-061505_MCOS.u2_audit_e468)

Contract theory/inbox/MCOS.u2.md, contract_md5 c16c740ae281053b70e97c0042c3f573, read whole. Active forked at HEAD 1f2d4d5c.

**Recomputed** (login node, read only; from $SCRATCH/hn_logs/node/mcos_ce.log and DF75): the a and past-share rows; |m|^2 - V = 0.00024, -0.00013, -0.00015 and its scatter 0.0009; S/19; the DF75 seed-5 median s and 1 - 1/s; the short counts 0, 2, 2. All reproduce.

**VERDICT: BLOCK** (2 must). The decision (persistence is not taken as a premise; no replay) holds on a = 0.02-0.03.

QUOTE: bs_optimizer/theory/inbox/MCOS.u2.md | **The negative sign is not resolved at one state [reading].**
QUOTE: bs_optimizer/theory/inbox/MCOS.u2.md | by Theorem 3.2 $1-C_j$ is the transport term summed over the last $j$ steps

M1 (L33; R-H6, R-S2). sd(a) is given as about 0.05, 0.06, 0.08 and the past share as 1.0-1.6 sd below 0. Those values are MCOS.u1's first draft (md5 1516af3d), which three-role audit findings replace: it took the average direction's noise V/r_eff. The saved output gives the noise along g: sd(a) = sqrt(S2 n) SE_S / (2 S), n = 96, S2 = 0.05263, S and SE_S from the EST lines: 0.033, 0.030, 0.031 at k = 105, 150, 305 (MCOS.u1_active.md M1, MCOS.u1_knowledge.md, MCOS.m1_active.md R-S2). sd of the past share = sd(a)/0.9 = 0.036, 0.033, 0.034, so -0.09, -0.08, -0.09 are 2.3-2.6 sd below 0. The heading and the numbers are wrong. Fix: give these sd values from the saved output (not from the sibling's first draft); the negative sign is then resolved at about 2.5 sd per state (1 seed), which also bears on "add nothing along g" (L32): the past gradients are on the weighted mean slightly against g.

M2 (L24; R-H6). Theorem 3.2's T_{t-1} is the one-step change of the gradient of the PRIOR's loss (residual = posterior mean), and the prior mean also moves by learning. 1 - C_j here is in the true mean loss gradient (the run's S, c), whose change over j steps is the fundamental theorem of calculus on the true mean loss (true Hessian along the steps taken), not a sum of Theorem 3.2's terms. Same finding as on MCOS.m1 (MCOS.m1_active.md, R-H6 (1)). Fix: say that; name Theorem 3.2's term only as the prior's counterpart; say that g here is the true mean gradient, not THEORY section 0's.

R-H00: PASS (decision, precision, effort named; no run). R-H0a: PASS (THEORY.md:138, :257, :900 read). R-H0b: PASS with W1. R-H0c: PASS as far as this role reads. R-H5: PASS. R-H6: FAIL (M1, M2). R-H8, R-H10, R-H13: N/A (no run). R-H14: PASS (first task on this difference). R-S2: see M1, W2, W3. R-S3: PASS.

Not must:
W1. knowledge/SUMMARY.md:123 carries this question as REQUESTED R20; DF81.md:29 is the c/S row the table repeats. Neither is cited.
W2 (L46). A step at its line minimum removes the gradient's component along that one direction only; it does not follow that the earlier gradients' components along the current gradient vanish. Say "along that step only". The reading stays labelled.
W3 (merge text). "not a premise a design may take" reads as general; the saved states are one seed of one trajectory, and a is 0.48 at k = 585. Say "is not taken from these states".
