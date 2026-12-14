# BENCH2.u1, closed audit (job 20261214-104749_BENCH2.u1_audit_cc3b, HEAD 8dcc01bb, contract md5 a641a4caa6480a4e8b9a172b403758c5)

VERDICT: PASS

RULINGS (BEST_STEP §8, verbatim, the one the contract touches):
- "Anything about more than one step or about the final loss." Obeyed: the note states no theory result; it reads wall time from one saved log.

DECISION: whether a GPU profile is run to attribute SOAP's wall-time gap, or not (contract result: not run).
QUOTE: bs_optimizer/theory/inbox/BENCH2.u1.md | R-H0c closed: not_tried. No closed direction asks it.

## First item: R-H0c, already tried? PASS (not tried)
- closed/INDEX.md (md5 30a1fbdb, read whole) has no line on wall time, seconds per step or profiling. A search of closed/ for those terms finds one unrelated item, a declined P7 wall-time overrun (closed/inbox/2026-12-14_0122_propose-next_closed.md L52). C6 concerns the bso.py re-implementation's flops and loss, not the published soap.py's time.
- No closed or on-hold entry is reopened or contradicted. F24 and F26 are the only timing readings, and neither splits a step.

## Row
- R-H9 PASS: nothing moves to closed/. The result is a refusal to measure on decision value (R-H00), with revive T1, T2 and the gap left open (contract L45, L47). That is a hold, not a §8 closure: "closes as decided" must not be read or indexed as closing the question why.
- R-H14 PASS: new task, no movement history, first contract version.
- R-H5 PASS: not a repeat; the Lookups section is present (contract L51-L52).
- R-H1 PASS: the object is the published soap.py (md5 d90c23e2); the log md5 3f1fb765 matches. The five tensordot calls per preconditioned side per step (one Gram, four rotations) agree with step, update_preconditioner, project and project_back as read.
- R-H3 N/A: no truncation. R-H4 PASS: published optimizers, used as reference points, no ranking. R-H11 PASS: one 50-step run per cell, seed 5, shared GPU, stated (contract L23); no explanation is claimed (L37).
- R-H0p PASS on the whole note: nothing about R, the best step or a gain; no reference is treated as a bar; wall time is kept apart from flops.
- Revive check today: T1 not met. T2 not met: the BENCH2 rev 4 rule sends a sweep over 60 min to a node session (from F26's estimates, lm: 25 × (149 + 65 + 101) s = 131 min), and no remedy in SOAP's execution is proposed.

## Findings (none must)
1. Contract L47 "BENCH2.u1 closes": closed/INDEX.md should carry it as on hold (not closed), revive T1 or T2; a line for the closed role in the commit that changes the task's state. T2 is likeliest to be met at the lm sweep.
2. Contract L47 "stays recorded as open": the record is F26 L21 and records/facts/b2_timing.json; knowledge/SUMMARY.md's "Unexplained differences" has no bullet for this gap (R-H15, the knowledge role's).

Line numbers, corrected: the revive conditions are contract L44 (not L45); the Lookups section is L52-L53 (not L51-L52).
