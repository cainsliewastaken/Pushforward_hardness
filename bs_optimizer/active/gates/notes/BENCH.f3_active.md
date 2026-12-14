# BENCH.f3: active role audit (job 20261214-033201_BENCH.f3_audit_0112, 2026-12-14)

CONTRACT: bs_optimizer/active/inbox/2026-12-14_BENCH.f3.md, md5 dca794d6d5eb91c6b6320ab1a0d2da84 (checked on disk).
Job HEAD e0004d2; checked again at HEAD fadde5f. Read only, login node. This fork wrote only this file.

QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH.f3.md | 4. **Not done: the refusal.** So e6s_ce need not wait for this task.

## What holds
- At c674ed5 / e0004d2 the diagnosis was right: pipeline_check compared only the words after runq.sh, and runq.sh's child runs under env -i.
- gate_check.py is in pipeline.PROTECTED (pipeline.py:411) and install() refuses it (pipeline.py:519). No code round and no run is right.
- The store's runq specs are E6S (2) and S5COMMON (1), all with only GATE= before runq.sh.
- The coordinator request exists (job 20261214-033142_BENCH.f3_followup_c11a, pending) and carries the done condition.

## MUST: the state the contract signs is gone
- Commit 460a53f (03:33:53, after the draft) put gate_check.py back to rev7. There is no pipeline_check in the file. Its message: rev8 returns after a delta review; E6S is held.
- Rerun of State item 2 (gate_check.py E6S e6s_ce with the signed argv): GATE REFUSED E6S, "active note: .../E6S_active.md is not committed at HEAD", exit 77. So "GATE OK" and "e6s_ce need not wait" are false now.
- Change (a), and the pending coordinator request, name a function that is not there. The refusal has to go into the rev8 that returns, before its delta review, or rev8 comes back with the fault and needs a second gate change.
- Fix: state the revert; make (a) a part of the returning rev8 (same delta review, with no sys.path line the bench import scan rejects); say e6s_ce waits for that; correct the coordinator request. (b) does not depend on rev8 and can go in now.

## R rows
R-H00: the decision is real and the effort small; decision (1) is answered wrongly (see MUST).
- R-H0a-c: PASS (Needed? present; tooling fault; the E6S audit run reused). R-H5: PASS (Lookups; not BENCH.f2's fault).
- R-H6: PASS at the draft's HEAD. R-H8: exact open/refuse outcome, no GPU. R-H10, R-H13: N/A (no run). R-H14: PASS (new). R-S3: PASS.

## Non-blocking
1. The store's E6S record still has blocked_on "until revise: ..." although the revise ran: pipeline.py clears it only when the contract md5 changes (L192-193), and the revision kept ed29e98c. Coordinator: lift it when rev8 returns.
2. Nothing tracks "open until (a) is committed" once the coordinator job is marked done; a TRIGGER or DEBT line would.

## VERDICT (active): block

# BENCH.f3: active role audit of the revision (job 20261214-034330_BENCH.f3_audit_fc9c, 2026-12-14)

CONTRACT: bs_optimizer/active/inbox/2026-12-14_BENCH.f3.md, md5 c4553e8d5e8f9676cdde72b3b4752b55 (checked on disk).
HEAD c4e8592 (d764b30 by the time of the checks). Login node, read only; this fork wrote only this note.

QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH.f3.md | **That adds no refusal.** The finding is discharged only when (b) is committed and a gate revision that opens pipeline tasks (rev9) is committed with (a).

## The must findings on dca794d6
- active.1 and closed.2 (launch claim false after the revert): answered, State items 1-2; the E6S task record is blocked_on "until gate rev9".
- active.2 and closed.1 (change (a) aimed at an absent function): answered, (a) is now part of rev9 and its delta review; (b) stands apart. Coordinator job 20261214-034309_BENCH.f3_followup_6f0b corrects the first request.

## State since the revision (checked)
- (b) is committed: 949b84d (03:41:28), pipeline.py check_runs, with a test. It is not in 123e08d, the HEAD the contract states, so State item 5 and "Not done: the refusal, in either place" were overtaken before the text was written at 03:43.
- (a) is written in rev9, 7c3226e on branch swarm-cost-fix, not in HEAD; its pipeline_check has the same GATE=/RUNQ_LOCK= rule. Delta review is job 20261214-034057_E6S_followup_a6c0; no GATE-REV9 line yet.
- check_runs run by this fork on the specs of E6S (2), Tb.u2 (5) and S5COMMON (2): none refused for runq.sh. Refused as intended: env/bash/VAR= words before runq.sh. The gate side and the test suite were not run here.

## R rows
R-H00: the decision (what rev9 and the record check refuse) is real, exact and small; its two answers match what was written. The stop condition is open only on rev9's review and commit. R-H0a-c: PASS. R-H5: PASS. R-H6: PASS at the stated HEAD (see above for later). R-H8: exact, no GPU. R-H10, R-H13: N/A (no run). R-H14: PASS. R-S3: PASS.

## Non-blocking
1. The stale "not done" state leads to no wrong action: nothing is launched on it, E6S stays held, and signing closes with no code round. Because it names a done condition, the coordinator can close the request on (a) alone.
2. The contract asks for a code audit before install. (b) went in without one that I found; the pending delta review covers only the gate_check.py diff. Coordinator: add 949b84d to a bench or code review.
3. A command that hides runq.sh in a quoted string (bash -c '... ./runq.sh ...') passes check_runs. The gate would refuse it at launch (no runq.sh token), so it fails closed, with the exit=77 rerun path the contract's (b) describes. No current spec has that form.
4. Job c11a is still pending with the superseded text; drop it when 6f0b is taken.

## VERDICT (active): pass
