# BGKSTEP.u3: closed note

## Audit of theory/inbox/BGKSTEP.u3.md, closed row (closed dispatcher fork, job 20261214-110849_BGKSTEP.u3_audit_175a, 2026-12-14)
RULES_AT: eafafa2a (job HEAD). No gate signature lines: the verdict goes to code in the job's record block.
CONTRACT: bs_optimizer/theory/inbox/BGKSTEP.u3.md md5 c108412a718c7ea569eedacc756ec4fa (md5sum checked)
DECISION: whether a test of the two arms' MSE states past k = 100 runs now or stays held under BGKSTEP.u1's T1-T4; the note's answer is held, no run, no new trigger.

RULINGS: (BEST_STEP.md §1 and §8 lines the note touches)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1): obeyed; no run, no series object used.
- "Anything about more than one step or about the final loss." (§8, not proved): obeyed; the end-loss difference is read as a logged measurement, and no statement carries a one-step rank over a run.

## R-H0c (done, planned or closed before?): PASS
closed/INDEX.md and SUMMARY.md were read whole at this expert's making; BGKSTEP, OH5, R14, R15 and MSEgap:q2 lines, DF2, DF24, DF39, DF88, DF97, node/done.txt and BGKSTEP rev 6 searched now. No several-step run or test past k = 100 has been run or closed. The same question was held by BGKSTEP.u1 (signed, THEORY.md L443); this note says so, adds only what was read since (DF97, DF88), keeps u1's decision and triggers, and proposes no run. Not a repeat of any run.
done.txt: bgkstep_mse_a12 exit=0; no mse_read or mse_a3 label has run, so T1-T3 are not met as the note says. D4MSE.m1 is a one-step reading (d4mse_own_s5) and sets no gain over a run, so T4 is not met. bgprior_replay_mse_a2 ended 11:11, after job HEAD; it makes arm 2's k = 100 state only.

## R-H9 (closing): PASS
The difference past k = 100 is held open under T1-T4, not closed. No direction is closed and nothing moves.

## Other row items
R-H14 PASS: no directory move; the reopening carries a new fact (DF97) and ends in the same hold, with no run repeated. R-H5 PASS: Needed? and Lookups name BGKSTEP.u1, the contracts and the facts. R-H1 PASS: both gains named stand-ins. R-H3 N/A: no truncation used. R-H4 N/A: no published optimizer. R-H11 PASS: DF facts labelled preliminary, one seed.
Numbers checked against DF97: alpha 1.33 (SE 0.097), 0.0184 (SE 0.0020), 0.0139 (SE 0.0022) match. Cited lines DF2 L11, DF97 L30, DF39 L29, THEORY.md L9, L439, L443 hold.

## Wording (never blocks)
W1. "if T1 fires, only arm 2's state is missing" holds for the sign, gain-range and prior readings. bgprior_align_mse has no gain target or estimator contrast, so for that item arm 1's saved state_k300.pt is read too, as BGKSTEP.u1's T1 says.
W2. The msegap_B early-to-late sign turn past k = 100 (DF24; knowledge R14) is still not named beside the hold (W1-W2 of the BGKSTEP.u1 audit); T1-T4 should be read as carrying it.
W3. closed/INDEX.md has no line for this hold (CE: R10 with C1-C3; MSE: T1-T4), although BGKSTEP.u1 is signed. That line is the closed role's own file and is owed by it; it does not change this note.

QUOTE: bs_optimizer/theory/inbox/BGKSTEP.u3.md | No several-step test past k = 100 has been run.
QUOTE: bs_optimizer/theory/inbox/BGKSTEP.u3.md | The difference past k = 100 is recorded open under BGKSTEP.u1's T1–T4
ROW: PASS
VERDICT: PASS
