# BENCH.f2: theory role audit (job 20261214-030911_BENCH.f2_audit_c01a, 2026-12-14)

CONTRACT: bs_optimizer/active/inbox/2026-12-14_BENCH.f2.md, md5 a704ddace05b551430745230fed163f7 (checked on disk).
HEAD in the job text: 8456779; the branch has moved since (b83f391 at this audit). Read only; no GPU, nothing run on the bench.

QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH.f2.md | **R-H0a theory: not_answered.** A tooling fault; no theory object enters.
QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH.f2.md | So this task has **no code round and no run**. It records the diagnosis and sends the change to the coordinator, who installs swarm tooling.

## R-H0p (whole contract): PASS
The decision is whether D4.m1's refused runs can launch. No claim is made about R, the best step, Phi_k, chi_k, a reference or an estimate's error. No ruling of BEST_STEP §0-§1 or §8 is touched. A smoke that does not pass is called a fault of the file, not evidence about the theory.

## R-H0a (answerable by the theory): PASS
BEST_STEP and theory/ do not answer why a field gate refuses a file. Nothing is measured that the theory computes.

## R-H00 (decision value): PASS
Today both D4.m1 runs are refused; the change decides whether they launch. md5 equality is the precision needed; the effort is two state changes with tests.

## Theory rows
- R-H1, R-H1b: N/A here (no estimator added or changed). D4.m1's and D4MSE's estimators stay tied to their reviewed files through change (a): an md5 is rebound only on a re-sign PASS for that md5.
- R-H2, R-H2a, R-H3, R-H7: N/A (no estimate, truncation or method).
- R-H2b0, R-H2b: nothing to score here. A relaunched run gets its own score job, since the after_run source carries the done.txt line's time (node/swarm/sources.py:99); the not_scorable record of the refused launch stays in git history.
- R-H6: PASS (the reason is the refusing code lines and the bench review finding).
- R-H8: PASS. No run in this contract. L34 is a fact-based prediction, called a prediction, not a theory result.
- R-H11: PASS (no measurement claimed). R-H14: PASS (new task).

## Non-blocking (no round; for the follow-up and the re-sign)
1. bench/d4_onestep.py on disk is now 3e6387fd (D4.m1.u1 install, 0d51f1a, 03:14), so the cbef2c26 PASS of job 7033 (D4M1-RESIGN) no longer matches. Change (c)'s "else" branch applies: one re-sign of D4.m1 against 3e6387fd. L34's "passed on cbef2c26" says nothing about 3e6387fd; that re-sign has to cover D4.m1's paths on the new file. The same install also moved the file under D4MSE's binding.
2. A re-sign that finds changed behaviour on D4.m1's path must end FAIL and go to a D4.m1 code round with its theory audit, so that the object identity of its estimators is checked again.

## VERDICT (theory): pass
