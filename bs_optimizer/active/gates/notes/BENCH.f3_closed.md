# BENCH.f3: closed role audit (job 20261214-033201_BENCH.f3_audit_ced7, 2026-12-14)

CONTRACT: bs_optimizer/active/inbox/2026-12-14_BENCH.f3.md, md5 dca794d6d5eb91c6b6320ab1a0d2da84 (checked on disk).
Job HEAD e0004d2; checked again at HEAD 161986a. Read only, login node. This fork wrote only this file.

RULINGS: no BEST_STEP §0–§1 ruling or §8 non-result is touched; no theory object enters (contract L11).

## R-H0c (first): not tried
- closed/INDEX.md: no closed, on-hold or retired item concerns the pipeline gate or signed run specs. BENCH.f1 and BENCH.f2 are other faults.
- The refusal is not made anywhere: node/swarm/pipeline.py check_runs (L469-L492) has no such rule, and bench/gate_check.py has no pipeline_check at 161986a. The only carrier is the pending coordinator job 20261214-033142_BENCH.f3_followup_c11a. No duplicate.

QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH.f3.md | - **(a) bench/gate_check.py, pipeline_check:** when the signed command calls runq.sh once, add a refusal if any word before it is not `GATE=...` or `RUNQ_LOCK=...`.
QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH.f3.md | The finding is discharged only when (a) is committed; the request to the coordinator carries that condition.

## MUST (R-H1, R-H9): the object the contract and its done condition name is not at HEAD
- Commit 460a53f (2026-12-14 03:33:53, after the draft) put gate_check.py back to rev7 and removed the 41 lines of rev8, pipeline_check among them. L2 and L27 name a function and lines that are not in the file.
- Signing closes BENCH.f3 as a code task and leaves the finding owed until "(a) is committed" (L36). (a) is an edit of the absent function. A returning gate revision written without the refusal brings the fault back, and the closed task no longer tracks it.
- L19 and L21 no longer hold: the E6S task record (read this job) is blocked_on "until gate rev9", and the active audit's rerun and this fork's rerun of L19's command give GATE REFUSED E6S.
- Fix: state the revert; bind the refusal and the discharge condition to the returning gate revision (rev9), whatever its function is named, as part of its delta review; say e6s_ce waits for that revision; correct coordinator job c11a, which also says e6s_ce need not wait. Change (b) does not depend on the gate file and stands.

## R-H0p (whole contract): PASS
- No decision option or reading rule claims anything about R, the best step, a reference or an estimator.

## Row
- Rows: R-H0c PASS (above). R-H14 PASS (new task, no earlier move). R-H5 PASS (Needed? and Lookups present; the E6S code audit's clone run is cited, not repeated, E6S_code.md:49).
- R-H9: FAIL (MUST above). No research direction is closed; the failure is that the owed change can be lost.
- R-H1: FAIL (MUST above). Still true at 161986a: gate_check.py and runq.sh are in pipeline.PROTECTED (pipeline.py:411).
- R-H3, R-H4, R-H11: N/A. No truncation, baseline or measurement.

## Non-blocking
1. closed/INDEX.md gets a line for this machinery record once it stands (open until the refusal is committed). Not in this job's write set.

## VERDICT (closed): block
