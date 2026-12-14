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

## Round 2: revision c4553e8d (job 20261214-034330_BENCH.f3_audit_9a0a, 2026-12-14)

CONTRACT: bs_optimizer/active/inbox/2026-12-14_BENCH.f3.md, md5 c4553e8d5e8f9676cdde72b3b4752b55 (checked on disk).
Job HEAD c4e8592; read at d764b30. Login node, reads only; this section is the fork's only write.

RULINGS: no BEST_STEP §0–§1 ruling or §8 non-result is touched; no theory object enters (contract L11).

### R-H0c (first): not tried, not closed, not on hold
- closed/INDEX.md: no item concerns the pipeline gate or signed run specs.
- The work is partly made already, see the non-blocking items: (b) is committed (949b84d, 03:41, after the contract's stamped HEAD 123e08d); (a) is written as rev9 on branch swarm-cost-fix (7c3226e, not in HEAD).

QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH.f3.md | **rev8 is reverted.** 460a53f put bench/gate_check.py back to rev7
QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH.f3.md | **(a) in gate rev9, pipeline_check, as part of rev9's delta review:** when the signed command calls runq.sh once, add a refusal if any word before it is not `GATE=...` or `RUNQ_LOCK=...`.
QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH.f3.md | The finding is discharged only when (b) is committed and a gate revision that opens pipeline tasks (rev9) is committed with (a).

### Round 1 MUST (R-H1, R-H9): met
- The revert is stated (L18); (a) and the discharge condition are bound to rev9 and its delta review (L28, L38); e6s_ce and e6s_mse wait for rev9 (L19); job c11a is corrected (L32; pending coordinator job 20261214-034309_BENCH.f3_followup_6f0b carries the same text and conditions).
- L19-L20 checked: the command gives GATE REFUSED E6S (E6S_active.md not committed at HEAD); done.txt has one e6s_ce row (exit=77) and none for e6s_mse; E6S contract md5 ed29e98c matches run_e6s.sh.

### R-H0p (whole contract): PASS
- No decision option or reading rule claims anything about R, the best step, a reference or an estimator.

### Row
- R-H0c PASS. R-H9 PASS (no research direction closed; the owed change has a done condition and a pending request). R-H14 PASS (same item, new content). R-H5 PASS (Needed? and Lookups present; the E6S code audit's clone run is cited, not repeated). R-H1 PASS (the named objects are placed where they are at the stamped HEAD). R-H3, R-H4, R-H11: N/A.

### Non-blocking (no round)
1. L22 and coordinator job 6f0b still ask for (b): pipeline.py check_runs has it since 949b84d, with a test (test_pipeline.py:315-319). Only (a) with rev9 is owed. The request asks for a code audit before install; this audit saw no code record for 949b84d and did not search for one (code role).
2. rev9 exists as 7c3226e (branch swarm-cost-fix; its message says it holds (a)); the request should name it so it is reviewed and merged, not written a second time. It keeps a sys.path line and has the bench import scan skip machinery files; whether that meets L28's condition is for rev9's delta review.
3. closed/INDEX.md gets a line for this machinery record once it stands (open until rev9 is committed with (a)). Not in this job's write set.

## VERDICT (closed): pass
