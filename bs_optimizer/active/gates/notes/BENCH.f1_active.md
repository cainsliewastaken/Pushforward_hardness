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

---

# BENCH.f1: active role audit, round on the revised text (job 20261214-012515_BENCH.f1_audit_9154, 2026-12-14)

CONTRACT: bs_optimizer/active/inbox/2026-12-14_BENCH.f1.md, md5 ccbebe82feaaf0be28630f87c805a938 (checked on disk).
HEAD in the job text: c83f797; the branch has moved (b808a6a at this audit). Read only; nothing run on a GPU. This fork wrote only this file.

QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH.f1.md | tr Q_C/tr Q_Sigma in 0.015-0.06

The text is now a record that the task is overtaken: no code, no run (needs_code false, runs []).

## Checked against disk
- $SCRATCH/hn_logs/node/done.txt L216: d4_onestep_ce_r26 exit 0, 01:10:17 to 01:17:37, login13 (7.3 min, as L19 says).
- bench/d4_onestep.py md5 29675253 (unchanged, fix not installed). Traces are printed only for a non-PD M (L1276-1283). A folder with a results.json is refused (L1480-1481). M_full is at L1071.
- onestep_r26/: results.json, x_groups_k<k>.pt, perseq_k<k>.pt, provenance.txt. No key for tr Q_C, tr Q_Sigma or M. The saved trC and trSigma_full are unweighted traces (L1040, L1046), not the G~+ G G~+ weighted Q_C and Q_Sigma, so the ratio is not recoverable from them.
- D4_theory.md:421 holds the prediction; L561 scores it "not measured", cell check.
- D4 contract: printed list at L22; run spec 35 min, 6144 MiB at L44.

## Rows
- R-H00 (first): no fail. The text names no decision and contracts no work ("none"), with effort small. This is the form theory's finding offered (record as overtaken); R-H00 guards against spending on work that decides nothing, and none is spent.
- R-H0a-c and Needed?: PASS. Present; "not needed" follows from them. No asset or closed entry changes it.
- R-H5: PASS. Lookups present; not a repeat.
- R-H6: PASS. The why question (could the prediction be scored) is answered: no.
- R-H8: PASS. No measurement claimed; the prediction stays neither hit nor miss.
- R-H10, R-H13: N/A (no run, no code).
- R-H14: PASS. New task; no earlier move.
- R-S3: PASS. No work to duplicate.
- Earlier findings: theory.1, theory.2, knowledge.1-3 are answered (L4-8, L12-13, L17-19). closed.1 and active.1 (hold the run) are moot: the run has ended. My earlier ruling that the run waits for the install was not applied.

## For the D4MSE audit and code (not a finding on this text)
- L23 "No such run is contracted now" was true at the revision (01:25) but D4MSE was drafted at 01:46 (acbdccd) and runs bench/d4_onestep.py (d4mse_onestep_s5, own label and folder). L23's condition therefore applies to it: print and save tr Q_C, tr Q_Sigma and M at every state (directly after M_full). D4 rev 2.8 L22, which D4MSE applies unchanged, already lists both traces as printed per state. D4MSE's "Differences" and code list do not name this; its revision or code audit should.

## VERDICT (active): pass

---

# BENCH.f1: active role audit, round on the second revision (job 20261214-022703_BENCH.f1_audit_9504, 2026-12-14)

CONTRACT: bs_optimizer/active/inbox/2026-12-14_BENCH.f1.md, md5 670674e5582f823d28f98f6aeb02a7bf (checked on disk).
HEAD: f0458da. Read only apart from this note; nothing run on a GPU. A dispatcher fork of the active expert.

QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH.f1.md | so the request is filed with this revision as a follow-up to the code role on task D4MSE.

The change since the last round is "Left open, and who carries it": the print and save now have a named carrier. This answers closed.1.

## Checked against disk
- bench/d4_onestep.py md5 14a855ac; M_full at L1078; the traces appear only in the non-PD INVESTIGATE line (L1297); a folder with a results.json is refused (L1497-1498). As the text says.
- Staged held/D4MSE/code_r01/d4_onestep.py md5 f2ce476f, M_full at L1214, no saved traces. As the text says.
- D4_theory.md:586 asks for the print at the next touch of the script. As the text says.
- The follow-up is filed: job 20261214-022650_D4MSE_followup_97d4 (role code). Its reply: not done yet, the running D4MSE code job does not read it, and it sends a request to the active role to add the line to D4MSE's contract (item BENCH.f1-trQ-print).

## Rows
- R-H00 (first): PASS. The text names no decision and contracts no work ("none"), effort small, a record only. Nothing is spent on a result that decides nothing.
- R-H0a-c and Needed?: PASS. theory not_answered, knowledge not_measured, closed not_tried; "not needed" follows.
- R-H5: PASS. Lookups present; not a repeat.
- R-H6: PASS. The why question (could the prediction be scored from D4's run) is answered: no.
- R-H8: PASS. No measurement claimed; the trace part stays unscored, neither hit nor miss.
- R-H10, R-H13: N/A (no run, no code).
- R-H14: PASS. Revisions of one task; the gap it leaves has a named carrier and a fallback.
- R-S3: PASS. No work duplicated: the print goes into a script D4MSE already edits and runs.

## Non-blocking
1. The carrier is named but not yet binding: D4MSE's contract has no line for the print, so neither its code job nor its code review is required to add it. Active role's ruling: the request from job 022650 is to be taken up by putting that line in D4MSE's contract, or by a must finding at D4MSE's code review. Nothing in BENCH.f1 has to change for this.
2. The product list omits bso_D4/onestep_r26/perseq_k<k>.pt and bso_D4/dump_u2/. Neither holds Cbar or the G_E blocks, so "not possible to recompute" is unaffected.

## VERDICT (active): pass
