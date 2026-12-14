# BENCH.f4: closed role audit (job 20261214-052244_BENCH.f4_audit_50f5, 2026-12-14)

CONTRACT: bs_optimizer/active/inbox/2026-12-14_BENCH.f4.md, md5 5da6190b8030139d2260525db0307364 (checked on disk).
Job HEAD b858fc3a. Login node, reads only; this note is the fork's only write.

RULINGS: no BEST_STEP §0–§1 ruling or §8 non-result is touched; no theory object enters (contract L11).

## R-H0c (first): not tried, not closed, not on hold
- closed/INDEX.md: no closed, on-hold or retired item concerns bench md5 pins. BENCH.f1, f2 and f3 are other faults.
- The change is not made: bench/e9ru1_mem.py is still md5 b788ab5c and L33 still pins d1_scale.py at ac3bb8cf. No other task carries this edit; BENCH.f4 was opened by the bench review (records/bench/763ab69d9f45..23113852c443.json).

QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH.f4.md | In bs_optimizer/bench/e9ru1_mem.py line 33, set PINS["d1_scale.py"] from "ac3bb8cf6418ce6e54a7c594b70a87ba" to "850e0f11951bdf1ad85d67ac25e2d13d". Nothing else in the file changes.
QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH.f4.md | The one-line change is reviewed and installed, E9R.u1's record carries the new md5 after a RESIGN PASS, and the hold is lifted. No run belongs to this task.

## R-H1: PASS
- md5sum at this HEAD: d1_scale.py 850e0f11951bdf1ad85d67ac25e2d13d, e9r_rounds.py 36cef7cb9dc64849226f6f9b4e9ee940, e9ru1_mem.py b788ab5c.
- AST of the 11 extracted names (e9ru1_mem.py:151-152), d1_scale.py at commit 1d382e4e (md5 ac3bb8cf) against the installed file: 11 found in each, none differs.
- run_task.py reads the gate again after the lane wait (L179-L184), so a hold set while the run waits puts it back unrun.

## R-H0p (whole contract): PASS
- No decision option or reading rule claims anything about R, the best step, a reference or an estimator.

## Row
- R-H0c PASS. R-H14 PASS (new task, no earlier move). R-H5 PASS (Needed? and Lookups present). R-H1 PASS.
- R-H9 PASS with note 1: no research direction is closed; the two owed steps are in the done condition (L31) and this audit sends the request that carries them.
- R-H3, R-H4, R-H11: N/A. No truncation, baseline or measurement.

## Non-blocking (no round)
1. L24-L28 ask the coordinator for the hold and for the md5 write, but as prose: the draft job's reply has no outbound block, and no coordinator job or queue file named BENCH.f4 when read at about 05:24. At that time E9R.u1 had no run_requires, e9ru1_mem.json showed it launched on login13 and done.txt had no row for it. This fork's reply routes both steps to the coordinator. The lane it waits for has been held since 05:09 by a run stated at 35 min (contract L25).
2. active/gates/notes/D1_code.md:308 asked for D1 code_r02 to be installed only after e9ru1_mem ended; 611c8b87 installed it first. The line has follow-up "none" and nothing enforced the order.
3. L34 leaves bench-review findings 2 (bench/e9r_rounds.py:31) and 3 (run_bgk.sh, run_tbm1.sh without GATE) unaddressed. They are recorded in BENCH_code.md:377-378 with no task or request found. This fork's reply routes a follow-up for them.

## VERDICT (closed): pass
