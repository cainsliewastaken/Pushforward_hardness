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
