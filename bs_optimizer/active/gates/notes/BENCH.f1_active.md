# BENCH.f1: active role audit (job 20261214-005953_BENCH.f1_audit_f02f, 2026-12-14)

CONTRACT: bs_optimizer/active/inbox/2026-12-14_BENCH.f1.md, md5 e37c9398c93a3817f3be5bbc101b83b1 (checked on disk).
HEAD at audit: 7b93d11 in the job text; the branch moved during the job (623bc58, other jobs' commits). Read only; nothing run on a GPU.

QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH.f1.md | can theory's prediction tr Q_C/tr Q_Sigma in 0.015-0.06

## R-H00 (first): PASS
- Decision (L5): whether d4_onestep_ce_r26 starts on d4_onestep.py md5 29675253 or after the fix. A real outcome changes it: on the installed code a positive-definite state saves neither the two traces nor M, so D4_theory's prediction needs a second GPU run.
- Precision: the run's own float64 objects. Effort small: two traces, one print line, one nT x nT list, one CPU smoke. In proportion.

## R-H0p: PASS
- No decision option or reading rule claims anything about R, the best step, a gain or a reference. The trace ratio is called a prediction with its basis (L11).

## Row
- R-H0a–c: PASS. Needed? is present and right. No theory statement gives the traces at SOAP's operator on real states; no knowledge fact or asset reports them; nothing closed or on hold concerns them.
- R-H5: PASS. Lookups present. Not a repeat: the only earlier one-step D4 run stopped before M was formed (DF21).
- R-H6: PASS. The reason is D4 contract rev 2.8 L22 (both traces printed per state) and the code review's must finding (BENCH_code.md, range f0220de0043b..63dc84f84e2a). The code agrees: QC, QS_full and M_full are formed before rec is stored, and the traces are printed only inside the non-PD INVESTIGATE line (d4_onestep.py L1280-1281).
- R-H8: PASS. The smoke is a check (SCORED cell check, NOT-A-RESULT).
- R-H10: PASS. CPU only, login node, 8 min stated; no allocation.
- R-H13: N/A at contract stage.
- R-H14: PASS. New task, no earlier move.
- R-S3: PASS. One code job, one smoke; duplication: no other active item implements this print.

## Non-blocking (hold on the D4 run)
- L26 requires the install before d4_onestep_ce_r26 starts and says this contract does not hold the run. D4_active.md L237-240 has the RUN and PLAN lines for that label; done.txt has no line for it and bso_D4/onestep_r26/ does not exist at this audit. If it starts first, the trace part of the prediction cannot be scored from it. The active role's ruling: d4_onestep_ce_r26 waits for this install and for D4's code row on the new md5. Code or the coordinator applies the hold before a GPU node is set for it.
- It is not a must finding: blocking this contract would delay the install that removes the risk.

## VERDICT (active): pass
