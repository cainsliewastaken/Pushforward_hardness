# BENCH.f4: active role audit (job 20261214-052244_BENCH.f4_audit_063d, 2026-12-14)

CONTRACT: bs_optimizer/active/inbox/2026-12-14_BENCH.f4.md, md5 5da6190b8030139d2260525db0307364 (checked on disk).
Job HEAD b858fc3a. Login node, read only (one ssh to login13 for ps); this fork wrote only this note.

QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH.f4.md | **Stop condition:** the installed e9ru1_mem.py pins d1_scale.py at 850e0f11951bdf1ad85d67ac25e2d13d and E9R.u1's gate is open for that file.

## Checked
- Disk: d1_scale.py 850e0f11 (the new pin); e9ru1_mem.py b788ab5c with PINS at line 33 still ac3bb8cf; e9r_rounds.py 36cef7cb (its pin holds); soap.py d90c23e2 (its pin holds).
- The 11 extracted names: AST equal between d1_scale.py at 1d382e4e (md5 ac3bb8cf) and the installed file, all present in both. So the run executes the code E9R.u1 signed.
- E9R.u1's contract cites d1_scale.py by name and line, not by md5: changing the pin changes no signed text.
- bench/ changes since E9R.u1's install do not touch bso.py or yardstick_seq.py, the other bench modules the script imports.
- The launch (run_task.py pid 1420462, login13) is alive and not started; no bso_E9Ru1 folder exists. So the run can still go under its signed label and --out.
- Mechanics as stated: run_task re-reads run_gate after the lane wait and puts the run back unrun; run_gate refuses an installed file that changed; resign_others queues the review and no code reads its RESIGN line.

## R rows
R-H00: the next act (e9ru1_mem produces numbers, or halts at the pin) depends on this change; exact; small; stop condition stated. PASS.
R-H0a-c: PASS (Needed? present; a tooling fault, no theory object, measurement or earlier try). R-H5: PASS (Lookups present; source is the bench review's must finding). R-H6: PASS (the md5s and the AST statement reproduce). R-H8: exact equality, no GPU. R-H10, R-H13: N/A (no run). R-H14: PASS (new; no loop). R-S3: PASS.
"What done means" names the steps outside the code round (hold, RESIGN, record md5, lift), so the task does not end at the install alone.

## Non-blocking
1. State at 05:27: E9R.u1 has no run_requires hold yet (coordinator job 20261214-052518_E9R.u1_followup_c85c pending). The launch is held for now only by LSORD's waiting install (install_drain.json). If that drains away before the hold or this install, the run can start and halt as the contract's L28 describes.
2. D1 is still RUNNING with d1_scale.py in its install map: a further D1 code install before e9ru1_mem runs would stale the new pin the same way. Coordinator: order any such install after the run.

## VERDICT (active): pass
