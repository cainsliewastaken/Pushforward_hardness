# BENCH.f2: closed role audit (job 20261214-030911_BENCH.f2_audit_f7d4, 2026-12-14)

CONTRACT: bs_optimizer/active/inbox/2026-12-14_BENCH.f2.md, md5 a704ddace05b551430745230fed163f7 (checked on disk).
HEAD: job start 8456779; re-read at 0d51f1a. Read only; nothing run. This fork wrote only this file.

RULINGS: no BEST_STEP §0–§1 ruling or §8 non-result is touched; no theory object enters (contract L11).

## R-H0c (first): not tried
- closed/INDEX.md read whole: no closed, on-hold or retired item concerns re-signing, the field gate or an exit=77 label. BENCH.f1 is another script's printing.
- No code at HEAD does (a) or (b): pipeline.py resign_others (L558-L581) queues a text-reply review and nothing rebinds installed_files; run_task.py unstart() (L40) clears only NOTICED or RUNNING; tasks.py L161 refuses a code event in RUNNING.

QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH.f2.md | Signing this contract closes BENCH.f2 as a code task with no code and no run. **That does not fix D4.m1.**

## R-H0p (whole contract): PASS
- No decision option or reading rule claims anything about R, the best step, a reference or an estimator. "Theory: not_answered" (L11) is a tooling fault, not a theory result. The prediction (L34) rests on a smoke and is labelled so.

## Row
- R-H9: PASS. Nothing about a direction is closed or dropped. D4.m1 stays RUNNING, and what is left open is named with a done condition (L32) and carried by the pending coordinator job 20261214-030854_D4.m1_followup_b16d.
- R-H14: PASS. New task, no earlier move.
- R-H5: PASS. Needed? and Lookups are present; job 7033 and smoke m1_regress_r02 are cited, not repeated.
- R-H1: PASS. The refusing lines are as described; done.txt L229 is the only d4m1 row (d4m1_smoke_cpu, exit=77).
- R-H3, R-H4: N/A. No truncation, optimizer or baseline.
- R-H11: N/A. No measurement claimed.

## Non-blocking (for active and the coordinator's follow-up)
1. The contract's state is overtaken. D4.m1.u1's install (0d51f1a, 03:14, after the draft) edited bench/d4_onestep.py again: it is now 3e6387fd, not cbef2c26. Job 7033 ended "D4M1-RESIGN: PASS cbef2c26", so (c)'s first branch is dead and its "else" applies: one re-sign under (a) against 3e6387fd. The job already queued for that md5 (20261214-031407_D4.m1_followup_5ef7) predates (a). The prediction's smoke (L34) was not run on 3e6387fd.
2. D4MSE now has the same fault: it binds cbef2c26, and d4mse_onestep_s5 is unrun (done.txt has d4mse_smoke_cpu only). Its re-sign job 20261214-031408_D4MSE_followup_eeb9 predates (a), so its RESIGN line will not be read, and resign_others does not queue the same source twice. (c) and the done condition name D4.m1 only. The follow-up should cover every live task refused this way: queue its re-sign under (a) after install.
3. Two requests ask for the same swarm change: b16d (coordinator, from this draft) and 20261214-031324_D4.m1_followup_abfb (code, from job 7033, running). One should carry it, on this contract's (a) to (c).
4. closed/INDEX.md gets one line for BENCH.f2 (machinery record; open until D4.m1's gate opens and d4m1_smoke_cpu has a row other than exit=77) once it stands. Not part of this audit's write set.

## VERDICT (closed): pass
