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
