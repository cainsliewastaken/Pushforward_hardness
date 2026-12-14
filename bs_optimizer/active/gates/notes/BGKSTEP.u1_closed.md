# BGKSTEP.u1: closed note

## Audit of theory/inbox/BGKSTEP.u1.md, closed row (closed dispatcher fork, job 20261214-060241_BGKSTEP.u1_audit_7776, 2026-12-14)
RULES_AT: 55806237 (job HEAD). No gate signature lines: the verdict goes to code in the job's record block.
CONTRACT: bs_optimizer/theory/inbox/BGKSTEP.u1.md md5 8154b71fa0e6ea6e0fe1cadd5ad325da (md5sum checked)
DECISION: whether a test of the arms' difference past k = 100 runs now or waits for BGKSTEP's MSE outcome row; CE is closed here.

RULINGS: (BEST_STEP.md §1 and §8 lines the note touches)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1): obeyed; no run, no series object used.
- "Anything about more than one step or about the final loss." (§8, not proved): obeyed; the trajectory differences are read as logged measurements, not as theory.

## R-H0c (has it been done before?)
Read closed/INDEX.md and SUMMARY.md whole; searched knowledge/SUMMARY.md, DF2, DF24, DF26, DF35, DF39, DF42, DF82, closed/FOLLOWUP_2026-12-01.md, closed/TRIGGERS_2026-12-01.md, the R10 and C-R3 answers, BGKSTEP rev 6, node/done.txt and ASSETS states. No several-step run or test past k = 100 is in any of them, so no rerun is proposed and "no run now" repeats nothing. L39 checked: bgkstep_mse_a12 has a log and no done.txt line at 06:13, so BGKSTEP was running.
Two recorded gaps sit on the same question and the note names neither:
- R10 (why the CE derived-minus-fixed end difference changes sign across seeds): answered "not needed now" with a revive trigger (active/inbox/2026-11-30_1612); the trigger fired and the answer of record was BGKSTEP, which reads CE to k = 100 only (active/inbox/2026-12-01_1340 §C-R3). knowledge/SUMMARY.md R10 bullet and DF42 "Open" still record it.
- msegap_B's sign turn between k = 100 and 300 (DF24; R14, REQUESTED): BGKSTEP rev 6 says it "is not covered".
R-H0c: NOT_DONE_BEFORE (nothing rerun); the Lookups and the closed answer are incomplete (R-H5).

## R-H9 (closing): FAIL for CE
M1. L36 and L49 close CE ("no test", "no resolved difference to explain") with no revive condition, and the open R10 line is not disposed of. The sign split that R10 asks about forms after k = 100: at k = 100 arm 2 is lower at 3 of 3 seeds (+0.0181, +0.0517, +0.0357); at k = 600 the signs are −0.0247, +0.0326, +0.0034. Past k = 100 seed 6 stays positive at all 50 logged points (+0.023 to +0.049) and seed 5 is negative at 40 of 50. A paired mean within its SE supports "no run now" (R10's own verdict); it does not settle why the seeds differ (one run per (seed, arm), preliminary). A recorded gap closed with nothing that brings it back is improperly closed (CHARTER compact L62). Minimal fix: name R10 and DF42's open line and hold the CE part past k = 100 with a revive trigger (R10's two fit: a design contract whose decision depends on the CE gain past k = 100; a resolved difference on another problem or with more seeds; BGKSTEP's CE row being path can be added). Same finding as active's must; checked here against the logged res[0].hl.
MSE: PASS. It is left open with triggers T1–T4, not closed.

## Other row items
R-H14 PASS: a new item; no directory move. R-H5 FAIL: the Needed? block and Lookups omit R10 (same as M1). R-H1 PASS: arm 1 and arm 2 gains are called stand-ins; the excess ratio is defined. R-H3 N/A: no truncation used. R-H4 PASS: no published optimizer. R-H11 PASS: preliminary, post hoc, one run per (seed, arm), stated.
Table (L28–L34): recomputed from the ten logged jsons; every entry matches to rounding.

## Wording (never blocks)
W1. Name msegap_B's early-to-late sign turn (DF24; R14) in the MSE hold, so T1–T4 carry it.
W2. T1's arm-1 state at k = 300 is saved ($SCRATCH/hn_logs/bso_BESTGAIN/states_mse/state_k300.pt) and already read (DF2 at a shared prior, DF24 with own memories): reuse them; only arm 2's k = 300 state and reading are missing.
W3. The MSE hold needs a closed/INDEX.md line with T1–T4 (closed role's file, written when it merges this); "Done means" should say the hold is recorded there, not as cover by this note.

QUOTE: bs_optimizer/theory/inbox/BGKSTEP.u1.md | No several-step test past k = 100 is closed or held.
QUOTE: bs_optimizer/theory/inbox/BGKSTEP.u1.md | There is no resolved difference for a run past k = 100 to explain.
ROW: FAIL
VERDICT: BLOCK
