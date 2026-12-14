# MCOS.u1: closed audit (closed role, dispatcher fork, job 20261214-060100_MCOS.u1_audit_1647)
CONTRACT: bs_optimizer/theory/inbox/MCOS.u1.md md5 1516af3daf3621dc2e94494007b593b3
HEAD: 023ae250
DECISION: does MCOS.u1 call for a measurement or a design change of its own, apart from MCOS.m1 (it says no and closes as a duplicate)?

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
"Anything about more than one step or about the final loss." (§8, not proved). Obeyed: L26 marks the cause [open] and claims nothing about another schedule.

## First item, R-H0c: NOT_DONE_BEFORE
Read closed/INDEX.md and closed/SUMMARY.md (whole), records/facts/mcos_ce.json, DF81, MCOS.m1, the MCOS notes, Tb.u3, $SCRATCH/hn_logs/node/mcos_ce.log. No closed or held entry asks why the noise share rises or whether the decay is the cause. It is the same question as MCOS.m1 (difference 1 of the record, "opened": "MCOS.u1"; same output, same identity), so the duplicate holds.

## Row
R-H9: PASS. Closing a duplicate unit closes no direction. The question stays with MCOS.m1, L17 reopens it here if MCOS.m1 is withdrawn or fails for more than a text repair, and MCOS.m1's triggers T1 and T2 apply. Unlike Tb.u3's twin, MCOS.m1 is not yet signed (my M1 on it is a text repair), so L17 is needed and is there.
R-H14: PASS. First pass of this task; no move back.
R-H5: PASS. Nothing is rerun; no run is asked.
R-H1: FAIL (M1).
R-H3: PASS. No series is cut; V's truncation is inherited from MCOS.m1.
R-H4: N/A. Published SOAP is where the states come from.
R-H11: PASS. 1 seed, preliminary, labelled (L8).
R-H0p on this row: PASS. No cap, R, bar or step is at issue.

M1 (must; checked here, same finding as the active note). L29 says the noise of m along the mean gradient is not in results.json, and L30 takes it as the average direction's, V/r_eff. The saved output gives it to first order through the jackknife SE of S: sd(a) = sqrt(S2 n/4) SE_S / S with n = 96, S2 = 0.0526 (it includes the noise-noise part of Var S, so it errs large). From the log's S and SE_S: 0.033, 0.030, 0.031, 0.058, 0.070, 0.090 at k = 105 to 585, against L30's 0.05 to 0.21. Then a_past = 0.16 at k = 545 is 2.0 sd from 0, and 0.43 at k = 585 is 4.3 sd from 0; only k = 500 is not resolved from 0. So L31 to L33 would carry "unresolved" into MCOS.m1's merge text for a part that the saved data resolves at k = 585, and weakly at 545.
Fix: drop the limit section, or restate it with the SE_S-based sd (late positive past share seen at 545 at about 2 sd and at 585 at about 4 sd, not at 500; the factor 60 rough).

## Correction to my MCOS.m1 audit (MCOS.m1_closed.md)
W2 there, and the words "the lag along g is weakly resolved" in its M1, took MCOS.u1's limit unchecked; with the sd above they are withdrawn. M1 there stands without them: |l|/phi is level at k = 105 to 305 and rises from k = 500, and at 585 it is resolved (1 - a = 0.52 with sd 0.09).

## Non-blocking
W1. L26 "The lag is not proportional to the rate" holds over the six states taken together, not at k = 105 to 305, where |l|/phi is 0.19, 0.19, 0.21. State the range, as asked of MCOS.m1.
W2. L20: the multi-step line is THEORY.md:900; :899 is the Theorem 7.1 line.

QUOTE: bs_optimizer/theory/inbox/MCOS.u1.md | The noise of $m$ along $\bar g$ is not in `results.json`.
QUOTE: bs_optimizer/theory/inbox/MCOS.u1.md | its item 4 (a second, late part) should be read as unresolved.
QUOTE: bs_optimizer/theory/inbox/MCOS.u1.md | If MCOS.m1 is withdrawn or fails audit for a reason other than a repair of its text, this question reopens under MCOS.u1.
R-H0c: NOT_DONE_BEFORE
ROW: BLOCK
VERDICT: BLOCK (M1)
