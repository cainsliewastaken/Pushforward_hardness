# MCOS.u2: closed audit (closed role, dispatcher fork, job 20261214-061505_MCOS.u2_audit_37b2)
CONTRACT: bs_optimizer/theory/inbox/MCOS.u2.md md5 c16c740ae281053b70e97c0042c3f573
HEAD: 1f2d4d5c
DECISION: is it taken as a premise that the mean gradient persists over the momentum window, or is an age-by-age replay run first (the note: not taken, not run)?

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
"Anything about more than one step or about the final loss." (§8, not proved). Obeyed: the cause is a labelled reading (L46) and alternation or turnover is [open] (L50).

## First item, R-H0c: NOT_DONE_BEFORE
Searched closed/INDEX.md and closed/SUMMARY.md, knowledge/INDEX.md, DF81, DF75, F22, F16, DF21, DF6, records/facts/mcos_ce.json, MCOS.u1, MCOS.m1, CR56 and the MCOS closed notes. No closed or held entry asks why m holds little of the current mean gradient. MCOS.u1 and MCOS.m1 carry difference 1 (the noise share), not this one. CR56 never ran. The nearest existing measurement is DF21 (W1); it gives the sign at one state and no cause.

## Row
R-H9: FAIL (M2). No file moves to closed/; the open part is left as a hold with triggers, but the merge text and its trigger T1 act together as a closure from one seed.
R-H14: PASS. First task on this difference; no move back.
R-H5: PASS for repeat (no run; nothing is rerun). Lookups incomplete (W1, W2).
R-H1: FAIL (M1). The algebra a = sum w_j C_j and the slope ratio 1 - 1/s under the named order-2 truncation check; the median s_A, 1 - 1/s and the short counts recomputed from ce_s5.json agree with the table.
R-H3: PASS. The line quadratic (order 2) and sigma^2 at theta_k are named.
R-H4: N/A. Published SOAP is where the states come from.
R-H11: PASS. 1 seed, 3 early states, CE, stated (L54).
R-H0p on this row: PASS. No cap, bar or step is at issue; R membership of the line minima is stated as unchecked.

M1 (must). L33 heads "The negative sign is not resolved at one state" and gives sd(a) as about 0.05, 0.06, 0.08, citing theory/inbox/MCOS.u1.md. That file now says the opposite: sd of a is 0.033, 0.030, 0.031 and the early negative share is 2.4–2.6 standard deviations from zero (its first draft was corrected; MCOS.u1_closed.md M1). Recomputed here from the S and SE_S of mcos_ce.log: past share at 2.4, 2.3, 2.6 sd below 0 at k = 105, 150, 305. The status of the sign would go wrong into the open part (alternation against turnover) and the hold that keeps it. Fix: give the current sd values, state the negative sign as resolved at about 2.5 sd per state (1 seed), and carry that into the Answer and the open line.

M2 (must). L60 says persistence of the mean gradient over the window "is not a premise a design may take", to be merged into THEORY.md from 1 seed, one trajectory, one problem (a = 0.48 at k = 585 on the same run). T1 (L57) revives the age-by-age replay only when a signed design contract rests on that premise, which the merged sentence forbids, so T1 cannot fire and the avenue is closed on a one-seed reading (R-H9; charter §8). Fix: limit the sentence to what was read ("not shown: about 0.02 at these states", no prohibition on designs), and let T1 fire on a contract that proposes the premise, not only on a signed one.

## Non-blocking
W1. DF21 (cited by MCOS.m1, not here) already measured the carried memory before the current batch at theta_150: cos(m-, g_D) = -0.1229, |m-| 0.07717, |g_D| 0.1572, which is the past share's sign read directly, without replacing the current batch by its mean. Cite it in R-H0b and Lookups (same D draw as MCOS, so not independent of the noise in g).
W2. Name the neighbouring holds: OH2, OH3, OH5, OH1v5 (transport or measured-gain designs; all stay on hold, nothing here meets a settle condition) and CR56, whose task CR56.r1 is now drafted.
W3. When the note is signed, the age-by-age replay is a hold (T1, T2); the closed role records its closed/INDEX.md line, beside MCOS.m1's same replay, so one run serves both.

QUOTE: bs_optimizer/theory/inbox/MCOS.u2.md | **The negative sign is not resolved at one state [reading].**
QUOTE: bs_optimizer/theory/inbox/MCOS.u1.md | The early negative share is 2.4–2.6 standard deviations from zero.
QUOTE: bs_optimizer/theory/inbox/MCOS.u2.md | so persistence of the mean gradient over the window is not a premise a design may take
QUOTE: bs_optimizer/theory/inbox/MCOS.u2.md | A signed design contract sets a momentum decay or carries an untransported mean on the ground that the mean gradient persists
QUOTE: bs_optimizer/knowledge/facts/DF21.md | |x| 0.1572, |m⁻| 0.07717, |x̃| 0.1835, cos(m⁻, x) −0.1229
R-H0c: NOT_DONE_BEFORE
ROW: BLOCK
VERDICT: BLOCK (M1, M2)

## Correction to the section above (same job, appended; the earlier lines are left as written)
CONTRACT: bs_optimizer/theory/inbox/MCOS.u2.md md5 c16c740ae281053b70e97c0042c3f573

M1 as worded above is wrong in one point: the committed theory/inbox/MCOS.u1.md (md5 1516af3d) does not "say the opposite". Its L30 gives 0.05, 0.06, 0.08, as MCOS.u2 cites. The revised text I had read was in the working tree, uncommitted, and is no longer there. The QUOTE line above that cites MCOS.u1.md for "The early negative share is 2.4–2.6 standard deviations from zero" matches no committed text and is withdrawn.

M1 (must), replacing the one above. L33 heads "The negative sign is not resolved at one state" with sd(a) from MCOS.u1.md L30, which is labelled a reading and assumes the noise of m along the mean gradient has the average direction's variance V/r_eff. The saved output gives that noise to first order from the jackknife SE of S, sd(a) = sqrt(S2 n) SE_S / (2 S) (MCOS.u1_closed.md M1): 0.033, 0.030, 0.031. Recomputed here from mcos_ce.log: the past share is 2.4, 2.3, 2.6 sd below 0 at k = 105, 150, 305. Fix: give these sd values from the saved output, state the negative sign as resolved at about 2.5 sd per state (1 seed), and carry that into the Answer and the open line.

M2 and W1–W3 stand as written.

QUOTE: bs_optimizer/theory/inbox/MCOS.u1.md | the standard deviation of $a$ is about 0.05, 0.06, 0.08, 0.12, 0.14, 0.21
QUOTE: bs_optimizer/active/gates/notes/MCOS.u1_closed.md | Then a_past = 0.16 at k = 545 is 2.0 sd from 0
R-H0c: NOT_DONE_BEFORE
ROW: BLOCK
VERDICT: BLOCK (M1, M2)
