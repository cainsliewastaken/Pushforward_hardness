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
