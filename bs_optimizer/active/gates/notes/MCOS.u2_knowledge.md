# MCOS.u2: knowledge audit (knowledge role, dispatcher fork, job 20261214-061505_MCOS.u2_audit_4f19)
CONTRACT: bs_optimizer/theory/inbox/MCOS.u2.md md5 c16c740ae281053b70e97c0042c3f573
HEAD: 1f2d4d5c
DECISION: does a memory design take it as a premise that the mean gradient persists over the momentum window, or is an age-by-age replay run first?

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
§8 (not proved): "Anything about more than one step or about the final loss." Obeyed: the cause along the trajectory is marked "reading, not proved" and the alternation/turnover question is left open.

## First item, R-H0b: PARTLY_MEASURED
Searched: knowledge/INDEX.md, ASSETS.md and SUMMARY.md (MCOS, F4, F22, line-optimum lines); DF81, DF75, F22, F4; records/facts/mcos_ce.json; node/mcos_ce.log; bso_A5_line_r2/ce_s5.json.
- The small along-gradient share is measured (DF81, run mcos_ce); why it is small is its Open (2) and the SUMMARY bullet REQUESTED R20. The line scales are saved (DF75). No run is asked and none is remade.
- No fact joins the two or gives the share by age. The join is arithmetic on saved output.

## Numbers checked
a = c/S, the past share (a-0.1)/0.9, |m|^2 - V (0.00024, -0.00013, -0.00015), the scatter 0.0009, S and S/19 reproduce from node/mcos_ce.log. The median s row is DF75's seed-5 column; 1-1/s reproduces.

## M1 (must). The noise scale of the past share is the superseded one, and the reading built on it is wrong (R-H2, R-S2)
L33: "With the noise of $m$ along $\bar g$ (sd of $a$ about 0.05, 0.06, 0.08 at the three states; `theory/inbox/MCOS.u1.md`), the past share is 1.0 to 1.6 sd below 0." The cited note no longer says this. It gives sd of a = 0.033, 0.030, 0.031 (from the saved SE of S), a_past = -0.09 (0.036), -0.08 (0.033), -0.09 (0.034), and "The early negative share is 2.4–2.6 standard deviations from zero" (MCOS.u1.md, md5 64e929cb, after its revision). The 0.05/0.06/0.08 row is the V/r_eff estimate that audit of MCOS.u1 rejected. So the heading "The negative sign is not resolved at one state" does not hold on the figure the note cites.
Fix: restate with sd 0.033, 0.030, 0.031 and 2.4-2.6 sd (first order, sigma^2 at theta_k), and say what follows for "cancel": the past gradients' weighted sum has a negative part along g-bar at each of the three states at that level, 1 seed; how much is alternation against turnover stays open. The Decision (coherence excluded) does not change.

## Non-blocking
W1. L44 "Up to step 395 the step typically goes past its line minimum": the table starts at step 105. In ce_s5.json checkpoints 5-55 mostly have s_A of 1 or more (not past the minimum). Write "steps 105-395". The window of the state k = 105 is the steps before 105, where checkpoints 85, 95 have s_A 0.79, 1.0.
W2. F4 reads m - g-bar along g-bar at "-1% to -8%", which read as a share would be coherence. DF81 records the disagreement and MCOS.u3 (audited PASS by knowledge, md5 a6d34fad) reads it as a unit error. One sentence in the note would keep "coherence is excluded" from resting on silence about it.
W3. The THEORY.md line cites: the Momentum bullet is now L267 and the more-than-one-step line L910 (L257, L900 moved with later merges).
W4. L37-L42: name DF75's run commit (ac220ff) beside the file (R-H12).
W5. After signing, knowledge updates DF81 Open (2) and the SUMMARY bullet: the cause stays a reading, so the why is not explained.

## Row
R-H0b+: N/A (no design estimate).
R-H2: FAIL (M1).
R-H11: PASS. 1 seed, CE, one trajectory, 3 early states, labelled preliminary.
R-H12: PASS apart from M1 (W4 minor).
R-H14: PASS. First pass of this task.
R-H15: PASS. No new optimizer difference; the SUMMARY bullet stays REQUESTED.
R-S1: PASS. "Mode" is not used.
R-S2: M1. The cause is correctly marked as a reading.

QUOTE: bs_optimizer/theory/inbox/MCOS.u2.md | the past share is 1.0 to 1.6 sd below 0.
QUOTE: bs_optimizer/theory/inbox/MCOS.u1.md | The early negative share is 2.4–2.6 standard deviations from zero.
QUOTE: bs_optimizer/knowledge/facts/DF81.md | (2) Why m's component along ḡ is so small at k = 105–305.
R-H0b: PARTLY_MEASURED
ROW: FAIL
VERDICT: BLOCK (M1)

# MCOS.u2: knowledge audit of the revision (knowledge role, dispatcher fork, job 20261214-063457_MCOS.u2_audit_0c09)
CONTRACT: bs_optimizer/theory/inbox/MCOS.u2.md md5 41b3efac860dc42646c9953b6c4e6023
HEAD: 197422d4
DECISION: does a memory design take it as a premise that the mean gradient persists over the momentum window, or is an age-by-age replay run first?

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
§8 (not proved): "Anything about more than one step or about the final loss." Obeyed: the cause along the trajectory is marked "reading, not proved"; alternation/turnover is left open.

## First item, R-H0b: PARTLY_MEASURED
Searched: knowledge/INDEX.md, ASSETS.md, SUMMARY.md (MCOS, F4, F22, imprint and seen-batch lines); DF81, DF75, DF21, DF43, F22; node/mcos_ce.log; theory/THEORY.md Lemma 3.5; bench/d4_onestep.py (what x is).
- a = c/S is measured (DF81, run mcos_ce), the line scales are saved (DF75), and the why is REQUESTED R20. No run is asked and none is remade. No fact splits the share by age.

## Earlier findings (audit of md5 c16c740a)
M1 applied: sd of a 0.033, 0.030, 0.031; sd of the past share 0.036, 0.033, 0.034; 2.4, 2.3, 2.6 sd. All reproduce from node/mcos_ce.log (S, SE_S, S2 0.05263, n 96), as do the SE of c over S (0.002, 0.004, 0.006) and the three later states' sd. W1, W2, W4 applied. W3 applied with wrong numbers, which were mine: see W6.

## M2 (must). The measured past share is not the share of the past mean gradients (R-H2, R-S2)
L23 labels a = sum w_j C_j, C_j built from true mean gradients, "exact over the batch noise at the realised states". c = m.g(theta_k) holds sum w_j xi_(k-j).g(theta_k) beside sum w_j g(theta_(k-j)).g(theta_k), and theta_k depends on every earlier batch: theory/THEORY.md Lemma 3.5 (3) and its proof. Given the realised theta_k the past batches' noise does not have mean zero, so that term is not zero in expectation. At first order a step taken along a batch's noise lowers the later gradient along it, so the expected sign is negative, the sign that was read. Its size is open (Lemma 3.5 (3); DF43, R21). mcos_ce read no past mean gradient, so it cannot separate the two terms.
Consequences. L37 "some are reversed along it" and L54 "That some past gradients point against the current one is read" are not established for mean gradients: all C_j could be at or above 0 with the negative reading coming from the noise term. L36's sd treats the past noise as independent of g(theta_k), so "the sign is resolved" holds for the calls' gradients as read, not for the past mean gradients.
The earlier audit (M1 fix, mine) asked for the sentence on the past gradients and missed this.
What stands: a is about 0.02, the momentum holds little of the current mean gradient, and with a constant mean gradient the noise term would vanish and a would be 1 in expectation. So persistence is not taken and the Decision does not change.
Fix: write a = sum w_j C_j + sum w_j xi_(k-j).g(theta_k)/|g(theta_k)|^2, drop "exact" from the first sum alone, say the second term is not zero (Lemma 3.5 (3)), expected negative at first order, size open; state the negative past share as a reading of the calls' gradients as computed; move "reversal of the past mean gradients" to open beside turnover (L37, L54, merge text L64). No run.

## Non-blocking (wording)
W6. L17: theory/THEORY.md:268 is Lemma 3.4; the Momentum bullet is line 257. Line 912 is not the more-than-one-step line (901 at HEAD; 902 in the working tree). My W3 gave the wrong numbers.
W7. L18: knowledge/SUMMARY.md:123 is the A1 bullet; the R20 bullet is line 124.
W8. L36: DF21 records cos(m-, x), x the mean of D's group gradients (g_D), which DF21 reads as not resolved at its 10% stop. Write cos(m-, g_D), not the true mean gradient.

## Row
R-H0b+: N/A (no design estimate).
R-H2: FAIL (M2).
R-H11: PASS. 1 seed, CE, one trajectory, 3 early states, labelled preliminary.
R-H12: PASS. Run folders, md5 and the DF75 commit named.
R-H14: PASS. A revision with changed content.
R-H15: PASS. No new optimizer difference; the SUMMARY bullet stays REQUESTED.
R-S1: PASS. "Mode" is not used.
R-S2: M2.

QUOTE: bs_optimizer/theory/inbox/MCOS.u2.md | That some past gradients point against the current one is read
QUOTE: bs_optimizer/theory/inbox/MCOS.u2.md | [exact over the batch noise at the realised states]
QUOTE: bs_optimizer/theory/THEORY.md | A batch $B_j$, $j\le k$, used in training is not such a batch at $\theta_k$
R-H0b: PARTLY_MEASURED
ROW: FAIL
VERDICT: BLOCK (M2)

# MCOS.u2: knowledge audit of the second revision (knowledge role, dispatcher fork, job 20261214-065035_MCOS.u2_audit_eec3)
CONTRACT: bs_optimizer/theory/inbox/MCOS.u2.md md5 39c68d5a78e27a55170e701fecee8a7b
HEAD: ca3bdafd (job HEAD 3a6f9d3f)
DECISION: does a memory design take it as a premise that the mean gradient persists over the momentum window, or is an age-by-age replay run first?

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
§8 (not proved): "Anything about more than one step or about the final loss." Obeyed: the two causes along the trajectory are marked "reading, not proved"; reversal and turnover are left open.

## First item, R-H0b: PARTLY_MEASURED
Searched: knowledge/INDEX.md, ASSETS.md, SUMMARY.md (MCOS, F4, F22, imprint and seen-batch lines); DF81, DF75, DF21, F22; node/mcos_ce.log; theory/THEORY.md Lemma 3.5.
- a = c/S is measured (DF81, run mcos_ce), the line scales are saved (DF75), and the why is REQUESTED R20. No run is asked and none is remade. No fact splits the share by age.

## Earlier findings (audit of md5 41b3efac)
M2 applied: c/S is now sum w_j C_j + N, with N the used batches' noise, stated not mean zero for j >= 1 and its size open; the negative past share is a reading of the calls' gradients as computed; reversal of the past mean gradients is open beside turnover (text, Answer, Revive, merge text). W7 and W6 were applied; the cited lines have moved again (W9). W8 is not applied.

## Checked
Recomputed from node/mcos_ce.log: a, the past share, sd(a), the past-share sd at all six states; 2.4, 2.3, 2.6 sd; SE of c over S 0.002, 0.004, 0.006; |m|^2 - V = 0.00024, -0.00013, -0.00015; the scatter 0.0009; S/19. results.json md5 cf4f5dce matches.
Persistence argument: with a constant mean gradient over the window each xi_(k-j).g(theta_(k-j)) has mean zero (theta_(k-j) is fixed before batch k-j) and sum w_j C_j = 1, so a near 0.02 excludes it. The Decision rests on this and on no reading of the C_j.

## Non-blocking (wording)
W8. L37: DF21 records cos(m-, g_D), g_D being D's group mean that DF21 reads as not resolved at its 10% stop; the note writes it with the true mean gradient.
W9. Line cites at HEAD ca3bdafd: Lemma 3.5 starts at theory/THEORY.md:287 (L24 says 279); the more-than-one-step line is 914 (L17 says 903, a blank line); the R20 bullet is knowledge/SUMMARY.md:125 (L18 says 124).
W10. After signing, knowledge updates DF81 Open (2) and the SUMMARY bullet: persistence is excluded as the expectation, the cause stays a reading, so the why is not explained.

## Row
R-H0b+: N/A (no design estimate).
R-H2: PASS. The reading is no longer stated as the past mean gradients' share; sd truncation named.
R-H11: PASS. 1 seed, CE, one trajectory, 3 early states, labelled preliminary.
R-H12: PASS. Run folders, md5 and the DF75 commit named.
R-H14: PASS. A revision with changed content.
R-H15: PASS. No new optimizer difference; the SUMMARY bullet stays REQUESTED.
R-S1: PASS. "Mode" is not used.
R-S2: PASS.

QUOTE: bs_optimizer/theory/inbox/MCOS.u2.md | So $\sum_jw_jC_j$, the share for the mean gradients alone, is not read by $a$.
QUOTE: bs_optimizer/theory/inbox/MCOS.u2.md | It is not an error bar on the past mean gradients' share
QUOTE: bs_optimizer/knowledge/facts/DF81.md | (2) Why m's component along ḡ is so small at k = 105–305.
R-H0b: PARTLY_MEASURED
ROW: PASS
VERDICT: PASS
