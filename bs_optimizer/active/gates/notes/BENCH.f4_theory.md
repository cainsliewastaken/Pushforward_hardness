# BENCH.f4: theory role audit (job 20261214-052244_BENCH.f4_audit_8703, 2026-12-14)

CONTRACT: bs_optimizer/active/inbox/2026-12-14_BENCH.f4.md, md5 5da6190b8030139d2260525db0307364 (checked on disk).
Job HEAD b858fc3a. Login node, read only except this note.

QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH.f4.md | No method, command, estimator, verification or prediction of E9R.u1 changes.

## Premise (R-H0p)
The contract makes no claim about R, the best step, Phi_k, a gain, a reference or an error. It changes one md5 constant. PASS.

## Checked
- md5 on disk: e9ru1_mem.py b788ab5c (line 33 still pins d1_scale.py at ac3bb8cf); d1_scale.py 850e0f11; e9r_rounds.py 36cef7cb.
- git show 1d382e4e:bs_optimizer/bench/d1_scale.py has md5 ac3bb8cf. The 11 names e9ru1_mem.py:151-152 extracts are each present once in the installed file, and none is among the top-level names that differ between the two files (main, pair_columns, cell, CUT, TOL_PROJ, DirectProj, CONTRACT, ProjectorResidual, readout2_state). So the functions that compute E9R.u1's quantities (projector lin_proj/_sylv/make_project, mask, to64) are the code it signed (R-H1, R-H1b).
- theory/inbox/E9R.u1.md (md5 7b152119) cites d1_scale.py by name and line, not by md5.
- records/bench/763ab69d9f45..23113852c443.json: must finding 1 is this pin; the change is what it asks.
- State at 05:30: run_task.py E9R.u1 e9ru1_mem (login13 pid 1420462) alive; I found no bso_E9Ru1 output folder.

## Rows
R-H00 PASS (the run produces numbers or halts at the pin on this change; exact; small). R-H0a PASS (tooling fault; the theory does not answer or need to). R-H1, R-H1b PASS (above). R-H2, R-H2a, R-H2b, R-H3, R-H11 N/A (no estimator, truncation, run or result in this task). R-H6 PASS (no constant of a method; the md5 is the file's). R-H7 PASS (no new method). R-H8 N/A (no run, nothing to predict). R-H14 PASS (new task).

## Non-blocking
The task is useful only if the pin is installed before e9ru1_mem starts; the contract states the hold and the re-sign needed for that and what happens otherwise.

## VERDICT (theory): pass
