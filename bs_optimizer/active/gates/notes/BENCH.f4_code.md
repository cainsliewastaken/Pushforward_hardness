# BENCH.f4: code role

## Code review of held/BENCH.f4/code_r01/ (diff md5 62a30040da3053976eacdb16c40f1ba4; job 20261214-053344_BENCH.f4_code_review_51fc, HEAD 50e66329, 2026-12-14)

Contract: active/inbox/2026-12-14_BENCH.f4.md (md5 5da6190b). Login node, read only; no run of the script, no GPU. The reviewer did not write the change (job 053210).

Checked:
- held MD5SUMS md5 = 62a30040; held e9ru1_mem.py md5 efa25aa2 matches its line, and it parses.
- diff against bench/e9ru1_mem.py (md5 b788ab5c) is line 33 only: PINS["d1_scale.py"] ac3bb8cf -> 850e0f11951bdf1ad85d67ac25e2d13d.
- On disk: bench/d1_scale.py 850e0f11 (= new pin, = D1's installed_files); bench/e9r_rounds.py 36cef7cb (= its pin).
- The 11 names extracted from d1_scale.py: each defined once in both the old file (1d382e4e, md5 ac3bb8cf) and the installed one, with equal AST. The run executes the code E9R.u1 signed.
- e9r_rounds.py's own stale pin (its line 31) is not on this path: only cell, add, norm, rel, pair_columns, Limit, CUT, FLOOR_FLAG are extracted from it, not PINS.
- The other pins the run would halt on, checked against the files: Muon state_00000 / 00150 / 00500, SOAP theta and m at 150 and 500, soap.py d90c23e2: all match. So no further md5 halt is left among the saved inputs (the pool md5, POOL_MD5, is checked only at run time and was not built here).

State at 05:36 (outside the diff):
- e9ru1_mem is still waiting on login13 (pid 1420462), not started; no done.txt line.
- E9R.u1 has no run_requires hold. The waiting launch is covered once this task's install job runs: it then drains (run_task.py puts the run back unrun), and after the install run_gate refuses the changed file until the re-sign. If the lane frees before the install job first runs, the run halts at the pin, as the contract says.
- After the install resign_others queues E9R.u1's code review; the record's installed md5 and the relaunch are the contract's step (b).
- D1 is still RUNNING with d1_scale.py installed by it: a later D1 install of that file before e9ru1_mem runs would stale the pin again.

Verdict: pass. No must finding.

QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH.f4.md | **Stop condition:** the installed e9ru1_mem.py pins d1_scale.py at 850e0f11951bdf1ad85d67ac25e2d13d and E9R.u1's gate is open for that file.
