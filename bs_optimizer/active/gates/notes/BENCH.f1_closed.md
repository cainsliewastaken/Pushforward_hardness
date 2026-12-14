# BENCH.f1: closed role audit (job 20261214-005953_BENCH.f1_audit_1a81, 2026-12-14)

CONTRACT: bs_optimizer/active/inbox/2026-12-14_BENCH.f1.md, md5 e37c9398c93a3817f3be5bbc101b83b1 (checked).
HEAD: 7b93d11. Nothing run on a GPU. Read only.

RULINGS: none touched. The contract prints and saves tr Q_C, tr Q_Sigma and M, which the script already forms. It changes no computed value, step, cap, R, gain or rule, and makes no claim about more than one step (BEST_STEP §0–§1, §8).

## R-H0c (first): not tried
- closed/INDEX.md read whole: no closed, on-hold or retired item concerns these outputs. OH1–OH6, P5, P7 and A-items ask other questions.
- knowledge/INDEX.md and ASSETS.md: no line reports Q_C or Q_Sigma. The planned row for bso_D4/onestep_r26/ (ASSETS.md:202) is the run this fix feeds.
- The earlier D4 onestep run (onestep_r22, DF21) stopped at k=150 before the M block; its results.json has no tr_QC or M_traces key. The values cannot be read from saved data.
- queue and git log: no other job implements this print (D4's code job and install ran before the finding).

QUOTE: bs_optimizer/active/gates/notes/BENCH_code.md | tr Q_C and tr Q_Sigma are printed only inside the INVESTIGATE line of a non-PD state

## R-H0p (whole contract): PASS
- No decision option or reading rule makes a claim about a theory object. The decision (L5) is an ordering one: whether D4's run starts before or after the output fix.
- Theory's trace ratio is called a prediction with its basis (L11), not a theory result.

## Row
- R-H9: PASS. Nothing is closed, held or dropped. Review finding 2 is left out as non-blocking (L28), which closes no direction.
- R-H14: PASS. New task, no earlier move.
- R-H5: PASS. Needed? and Lookups are present (L10–14, L34–37). Checked: D4 contract rev 2.7 file L22 lists "per state M's smallest eigenvalue, tr Q_C and tr Q_Σ"; DF21 says what L12 says.
- R-H1: PASS. In d4_onestep.py (md5 29675253), QC (:1061) and QS_full (:1064) are the objects in M_full (:1071) and in the INVESTIGATE line (:1280-1281). rec is stored at R["partial"] (:1023), before the c* stops (:1101-1122), so the placement in Method 1 keeps the values for a stopped state.
- R-H3: N/A. No truncation added or changed.
- R-H4: N/A. No baseline or optimizer comparison.
- R-H11: PASS. No measurement; the smoke is a check (L22).

## Non-blocking (for active / code)
1. L26 says the fix must be installed before d4_onestep_ce_r26 starts and that this contract does not hold the run. Nothing named in the contract holds it. At about 01:01 PST the run_launch job 20261214-005858_D4_run_launch_7bad for that label was pending, waiting only on "no valid SW/gpu_node"; done.txt has no d4_onestep_ce_r26 line and bso_D4/onestep_r26/ does not exist. If it starts on md5 29675253, the trace part of D4_theory.md:421 is unscoreable from that run (a PD state saves neither trace nor M), and a second run needs a new output path, because run_d4.sh refuses an existing results.json. The hold, or the decision not to hold, needs an owner of its own (active role) before a GPU node is set.

## VERDICT (closed): pass

# BENCH.f1: closed role audit (job 20261214-012515_BENCH.f1_audit_0c99, 2026-12-14)

CONTRACT: bs_optimizer/active/inbox/2026-12-14_BENCH.f1.md, md5 ccbebe82feaaf0be28630f87c805a938 (checked).
HEAD: c83f797. Read only; nothing run. The note on the first text (md5 e37c9398, pass) is in git.

RULINGS: none touched. The record retires a print-and-save fix. It changes no computed value, step, cap, R, gain or rule, and makes no claim about more than one step (BEST_STEP §0–§1, §8).

## R-H0c (first): not tried
- closed/INDEX.md read whole: no closed, on-hold or retired item concerns these outputs.
- The run since the first text that touches them, d4u2_dump (done.txt L218, exit 0), printed no INVESTIGATE line, so no trace. Its gain_k<k>.pt holds C, the per-batch Grams, but not Cbar (bench/d4_onestep.py:610-616) and not GE, so neither tr Q_Sigma nor tr Q_C follows from it. "Unscored, no recompute" holds.

## R-H0p (whole contract): PASS
- Decision "none" and "not needed" make no claim about a theory object. The trace ratio is called a prediction, left unscored (neither hit nor miss), as D4_theory.md:561 has it.

## Row
- Checked: done.txt L216 (exit 0, 01:10:17-01:17:37), D4_theory.md:421 and :561, neither results.json nor bench/d4_onestep.py has tr_QC or M_traces, BENCH.f1_theory.md (no rerun asked).
- R-H9: the retirement closes no direction and needs no owner approval as a research closure. But the gap it leaves has no live follow-up: FAIL (finding 1).
- R-H14: PASS. Same task, new fact (the run happened).
- R-H5: PASS. Needed? and Lookups are present.
- R-H1: PASS. The traces at L1297-1298 are of QC (:1067) and QS_full (:1071), the terms of M_full (:1078).
- R-H3, R-H4: N/A. R-H11: N/A, no measurement claimed.

QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH.f1.md | No such run is contracted now.
QUOTE: bs_optimizer/active/gates/notes/D4_theory.md | print them at the next touch of bench/d4_onestep.py (WORDING, code).

## Findings
1. MUST (contract L22-23). The follow-up is "if a later contract runs bench/d4_onestep.py again, it includes the print and save; no such run is contracted now". At HEAD this is false: active/inbox/2026-12-14_D4MSE.md (in audit, L73 d4mse_onestep_s5, own label and OUT) edits and runs that script, D4.m1 edits it too, and neither carries the print. D4_theory.md:586 asked for it "at the next touch"; D4.u2 has touched and run the script since (install f1bb815, d4u2_dump) without it. No OWED line or assignment tracks it, and a retired record is read by no one who drafts those contracts. Fix, either one: name the carrier that now holds the print and save (D4MSE's or D4.m1's code step, recorded where that job reads it), or decline it for good with the reason (no decision reads the ratio; D4 rev 2.7 L22's "printed per state" stays undelivered).
2. Non-blocking. Line numbers predate the D4.u2 install: M_full is :1078 (not :1071), the results.json refusal is :1497-1498 (not :1480-1481), the installed script's md5 is no longer 29675253.
3. Non-blocking. "R-H0b products" (L13) omits bso_D4/dump_u2/ (ASSETS.md: second copies of the onestep_r26 products plus gain_k<k>.pt).

For the closed role after the record stands: closed/INDEX.md gets one line for BENCH.f1 (retired, overtaken; what revives it). Not part of this audit's write set.

## VERDICT (closed): block

# BENCH.f1: closed role audit (job 20261214-022703_BENCH.f1_audit_c29d, 2026-12-14)

CONTRACT: bs_optimizer/active/inbox/2026-12-14_BENCH.f1.md, md5 670674e5582f823d28f98f6aeb02a7bf (checked).
HEAD: f0458da. Read only; nothing run.

RULINGS: none touched. The record retires a print-and-save fix and names its carrier. It changes no computed value, step, cap, R, gain or rule, and makes no claim about more than one step (BEST_STEP §0–§1, §8).

## R-H0c (first): not tried
- closed/INDEX.md read whole: no closed, on-hold or retired item concerns these outputs.
- The print exists in neither the installed bench/d4_onestep.py (md5 14a855ac) nor the staged held/D4MSE/code_r01 (md5 f2ce476f) outside the non-PD INVESTIGATE line.

## R-H0p (whole contract): PASS
- "Decision: none" and "not needed" make no claim about a theory object. The trace ratio is called a prediction and left unscored (neither hit nor miss), as D4_theory.md:561 has it; the D4MSE traces are said not to score it (L25).

## Row
- Cited lines checked: done.txt L216, knowledge/RUNS.md:557, D4_theory.md:421, :561, :586, installed d4_onestep.py L1078, L1297, L1497-1498, staged code_r01 L1214. All agree.
- Block of job 0c99 (no live follow-up for the print): fixed. L23 names D4MSE's code round; the follow-up job 20261214-022650_D4MSE_followup_97d4 was queued with this revision. L24 gives the fallback and the done condition.
- R-H9: PASS. The record closes no direction; what is left open is named and tracked.
- R-H14: PASS. Same task, content changed (carrier and follow-up).
- R-H5: PASS. Needed? and Lookups are present; nothing is repeated.
- R-H1: PASS. The traces the carrier is to print are those of QC and QS_full, the terms of M_full.
- R-H3, R-H4: N/A. R-H11: N/A, no measurement claimed.

QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH.f1.md | Carrier: D4MSE's code round
QUOTE: bs_optimizer/active/gates/notes/D4_theory.md | print them at the next touch of bench/d4_onestep.py (WORDING, code).

## Non-blocking (for active)
1. The carrier does not hold the item yet. The D4MSE contract has no line for the print, and D4MSE's code job 20261214-021343_D4MSE_code_1d44 was queued before the follow-up. The follow-up job's reply (finished, not yet routed at this audit) says the staged code still lacks it and asks the active role to add one line to the D4MSE contract or name another round. That request is the live follow-up; it should be answered before D4MSE's code is reviewed and installed, or the next round that edits the script must be named.
2. L13 (R-H0b products) still omits bso_D4/dump_u2/.
3. closed/INDEX.md gets one line for BENCH.f1 (retired, overtaken; carrier of the open print) once the record stands. Not part of this audit's write set.

## VERDICT (closed): pass
