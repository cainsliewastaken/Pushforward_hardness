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

## 2026-12-14: active audit of MCOS.u2, revision (job 20261214-063458_MCOS.u2_audit_bc9e)

Contract theory/inbox/MCOS.u2.md, contract_md5 41b3efac860dc42646c9953b6c4e6023, read whole. HEAD 9c0084cb.

**Earlier findings.** M1 (sd of the past share), M2 (1 - C_j by the fundamental theorem) and W1-W3 are answered; so are the closed and knowledge musts.

**Recomputed** (login node, read only; mcos_ce.log, ce_s5.json): sd(a) 0.033, 0.030, 0.031 and the past-share sd row (all six states); past share 2.4, 2.3, 2.6 sd below 0; SE(c)/S 0.002, 0.004, 0.006; |m|^2 - V and its 0.0009; S/19; seed-5 median s by band and the short counts 0, 2, 2. All reproduce (1 - 1/s for 305-395 is -0.48 from the unrounded median; the note prints -0.49).

**VERDICT: BLOCK** (1 must). The decision (persistence not taken as a premise; no replay) stands.

M1 (L23, L37, L54; R-S2, R-H6). m is built from the batch gradients used in training, g_hat_{k-j} = g(theta_{k-j}) + xi_{k-j}. theta_k depends on those batches, so xi_{k-j} . g(theta_k) is not mean zero for j >= 1 (THEORY Lemma 3.5(3), L277): a step built on xi_{k-j} moves the gradient, and the move correlates with that noise. So a = sum w_j C_j is not the expected c/S "over the batch noise at the realised states" (at fixed states the batches are fixed, not averaged over), and the negative past share is a reading of sum_{j>=1} w_j g_hat_{k-j} . g(theta_k), batch gradients, not of sum w_j C_j. "Some past gradients are reversed along it [exact, for the true values]" about the MEAN gradients therefore does not follow: the negative value can come wholly from the used batches' own noise, with every g(theta_{k-j}) . g(theta_k) >= 0. It goes into the closing record as read, and it names the cause of the difference wrongly. Fix: write c/S as sum w_j C_j plus the used-batch noise term (j >= 1), say the term is not mean zero and its size is open (Lemma 3.5(3)); state the sign as read for the used batch gradients only; drop the [exact] inference about past mean gradients here and in the Answer. What stays: m holds about 0.02 of g(theta_k) (measured), and a gradient that had not moved would give no such term, so persistence with a share near 1 stays excluded.

R-H00 PASS. R-H0a PASS with W1. R-H0b PASS. R-H0c PASS (INDEX lines 17, 18, 20, 22, 30 checked). R-H5 PASS. R-H6 FAIL (M1). R-H8, R-H10, R-H13 N/A (no run). R-H14 PASS. R-S3 PASS.

Not must:
W1 (L17). THEORY.md:268 and :912 are stale: the Momentum bullet is L257, the more-than-one-step line L901.
W2 (L48). The momentum window at k = 105 lies in steps 5-105, where the seed-5 median s is 1.0 (4 of 10 short), not in the 105-395 band; "reaches its line minimum" still covers it, "goes past" does not.

## 2026-12-14: active audit of MCOS.u2, second revision (job 20261214-065035_MCOS.u2_audit_1418)

Contract theory/inbox/MCOS.u2.md, contract_md5 39c68d5a78e27a55170e701fecee8a7b (md5sum matches), read whole, with the diff against dd85bf81. HEAD 3a6f9d3f.

**Earlier musts.** Active M1 of the second round (and closed.1, knowledge.1) is answered: m . g(theta_k) / |g(theta_k)|^2 is written as sum w_j C_j + N with N the used batches' noise; N is stated not mean zero for j >= 1 and its size open (Lemma 3.5(3)); the negative past share is a reading of the used batch gradients only; the [exact] inference about reversed mean gradients is gone and reversal is open beside turnover, in the text, the Answer, Revive T2 and the merge text.

**Checked the new argument.** If g(theta_{k-j}) = g(theta_k) over the window, then xi_{k-j} . g(theta_k) = xi_{k-j} . g(theta_{k-j}), and theta_{k-j} is fixed before batch k-j, so each term has mean zero and a would be 1 up to noise of order sd(a). a = 0.020, 0.030, 0.019 excludes that. This carries the decision (persistence not taken; no replay) without any reading of the C_j.

**Recomputed** (login node, read only; mcos_ce.log EST lines): a, past share, sd(a), past-share sd at all six states; 2.4, 2.3, 2.6 sd; SE(c)/S 0.002, 0.004, 0.006; |m|^2 - V = 0.00024, -0.00013, -0.00015; S/19. All match the note. The DF75 band table is unchanged from the version recomputed before.

**VERDICT: PASS** (0 must).

R-H00 PASS. R-H0a PASS. R-H0b PASS. R-H0c PASS. R-H5 PASS. R-H6 PASS. R-H8, R-H10, R-H13 N/A (no run). R-H14 PASS. R-S2 PASS (the difference is recorded with its open parts). R-S3 PASS.

Not must (no revision asked):
W1 (L17, L24). Some line cites have shifted under concurrent merges into THEORY.md and knowledge/SUMMARY.md (Lemma 3.5(3) is at L290 in the working tree; the R20 bullet is at SUMMARY.md:125). The cited statements are named in the text and are unchanged.
W2 (L37). DF21's cosine is cos(m-, g_D), with g_D not resolved at DF21's 10% stop; the note writes it with the true mean gradient.
W3 (L49). The momentum window at k = 105 lies in steps 5-105, where the seed-5 median s is 1.0, so "goes past" covers the k = 150 and 305 windows better than k = 105. The cause stays labelled a reading.
W4. closed/INDEX.md still needs the replay hold line for MCOS.m1 and MCOS.u2 once signed (closed role).
