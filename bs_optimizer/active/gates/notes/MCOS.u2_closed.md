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

## 2026-12-14: closed audit of MCOS.u2, revision (job 20261214-063458_MCOS.u2_audit_a463)
CONTRACT: bs_optimizer/theory/inbox/MCOS.u2.md md5 41b3efac860dc42646c9953b6c4e6023
HEAD: 9c0084cb
DECISION: is it taken as a premise that the mean gradient persists over the momentum window, or is an age-by-age replay run first (the note: not taken from these states, not run)?

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
"Anything about more than one step or about the final loss." (§8, not proved). Obeyed: the cause along the trajectory stays "reading, not proved" and the alternation/turnover split is [open].

## First item, R-H0c: NOT_DONE_BEFORE
closed/INDEX.md and closed/SUMMARY.md, MCOS.m1, DF81, DF21, DF75, F22: no closed or held entry asks why m holds little of the current mean gradient. OH2, OH3, OH5, OH1v5 and CR56 (named in the note) read other things. Nothing is rerun.

## Earlier closed findings
M1 (sd of the past share): answered; 0.033, 0.030, 0.031 and 2.4, 2.3, 2.6 sd recomputed from the EST lines of node/mcos_ce.log. M2 (merge text and T1): answered; the sentence is limited to these states and T1 fires on a proposing contract. W1-W3: answered.

## Row
R-H9: PASS. No closure; the replay is left as a hold with two triggers that can both fire.
R-H14: PASS. Same task, new contract version; no move back.
R-H5: PASS. No run; Lookups cite DF21 and the holds are named.
R-H1: FAIL (M3).
R-H3: PASS. Order 2 along the line and sigma^2 at theta_k are named.
R-H4: N/A.
R-H11: PASS. 1 seed, one trajectory, 3 early states, CE, stated.
R-H0p on this row: PASS. No cap, bar or step is at issue.

M3 (must). c/S reads m.g(theta_k), where m is built from the batch gradients that were used in training. For j >= 1 the noise of batch k-j moved theta_k, so its product with g(theta_k) is not mean zero (THEORY Lemma 3.5(3)). The note identifies the reading with sum w_j C_j over the MEAN gradients ("exact over the batch noise at the realised states", then "[exact, for the true values]") and reads some past mean gradients as reversed. A negative past share can come from the used batches' own noise with every C_j >= 0. I did not catch this in my first section. It matters for this row because the merge text and the open part (alternation against turnover) would keep a cause that was not read, and the held replay would be set up to split a reversal that may not exist. Fix: write c/S as sum w_j C_j plus the used-batch noise term (j >= 1, not mean zero, size [open]); state the negative sign for the used batch gradients only; drop the inference about past mean gradients here and in the Answer. The decision stands: a mean gradient that had not moved would give no such term, so a share near 1 stays excluded.

## Non-blocking
W4. closed/INDEX.md has no line yet for MCOS.m1's replay hold; the closed role adds one line for both notes when they are signed.

QUOTE: bs_optimizer/theory/inbox/MCOS.u2.md | [exact over the batch noise at the realised states]
QUOTE: bs_optimizer/theory/inbox/MCOS.u2.md | A negative weighted sum with positive weights needs some past gradients with a negative component along the current mean gradient [exact, for the true values].
QUOTE: bs_optimizer/theory/inbox/MCOS.u2.md | Persistence of the mean gradient over the window is not taken from these states; this says nothing about other states or designs.
QUOTE: bs_optimizer/theory/THEORY.md | is not an unbiased reading of $\nabla L(\theta_k)$
R-H0c: NOT_DONE_BEFORE
ROW: BLOCK
VERDICT: BLOCK (M3)

## 2026-12-14: closed audit of MCOS.u2, second revision (job 20261214-065035_MCOS.u2_audit_4ac9)
CONTRACT: bs_optimizer/theory/inbox/MCOS.u2.md md5 39c68d5a78e27a55170e701fecee8a7b
HEAD: 3a6f9d3f
DECISION: is it taken as a premise that the mean gradient persists over the momentum window, or is an age-by-age replay run first (the note: not taken from these states, not run)?

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
"Anything about more than one step or about the final loss." (§8, not proved). Obeyed: the causes along the trajectory are labelled "reading, not proved", and the past mean gradients' share, reversal and turnover are [open].

## First item, R-H0c: NOT_DONE_BEFORE
closed/INDEX.md (read whole when this expert was made; the cited holds re-read at lines 17, 18, 20, 22, 30) holds no entry asking why m holds little of the current mean gradient. OH2, OH3, OH5, OH1v5 and CR56 are on hold and read other things; no settle condition of theirs is met here. MCOS.m1 carries the noise share; its age-by-age replay is the run this note also holds, one run for both. Nothing is rerun.

## Earlier closed findings
M3: answered. c/S is written as sum w_j C_j plus the used-batch term N, whose size is [open] (Lemma 3.5(3)); the negative share is stated for the used batch gradients only; the inference about reversed past mean gradients is gone from the table bullets, the Answer, T2 and the merge text. The decision stands on the unchanged-mean-gradient case, where each term of N has mean zero. M1 and M2 stay answered.

## Row
R-H9: PASS. No closure; the replay is a hold whose triggers (T1 a proposing contract, T2 a design needing reversal or turnover) can both fire.
R-H14: PASS. Same task, new contract version; no move back.
R-H5: PASS. No run; Lookups cite DF21 and the neighbouring holds are named.
R-H1: PASS. sd(a) recomputed from mcos_ce.log at k=105: S2 n = 5.053, sqrt(S2 n) SE_S / (2S) = 0.033, as in the note; past share (a-0.1)/0.9 = -0.09, -0.08, -0.09 at k = 105, 150, 305.
R-H3: PASS. Order 2 along the line, first order in the noise and sigma^2 at theta_k are named.
R-H4: N/A. Published SOAP is where the states come from.
R-H11: PASS. 1 seed, one trajectory, 3 early states, CE, stated.
R-H0p on this row: PASS. No cap, bar or step is at issue; R membership of the line minima is stated as unchecked.

## Non-blocking (wording)
W5. The R-H0a cite THEORY.md:903 does not land on the "more than one step or the final loss" line (line 914 at HEAD); cite section and text.
W6. The R20 cite knowledge/SUMMARY.md:124 is now line 125 (later fact jobs).
W7. Lookups omit Lemma 3.5(3), which the note relies on.
W4 stands: when the note is signed, closed/INDEX.md gets one line for the replay hold, serving MCOS.u2 and MCOS.m1.

QUOTE: bs_optimizer/theory/inbox/MCOS.u2.md | It does not give the sign of any past $C_j$: the term $N$ can make $a$ small with every $C_j\ge0$.
QUOTE: bs_optimizer/theory/inbox/MCOS.u2.md | Then run MCOS.m1's age-by-age replay, one run serving both notes.
QUOTE: bs_optimizer/theory/inbox/MCOS.u2.md | That reading excludes a mean gradient unchanged over the window at these states, so persistence is not taken from them
R-H0c: NOT_DONE_BEFORE
ROW: PASS
VERDICT: PASS
