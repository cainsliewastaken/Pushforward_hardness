# BENCH.f1: knowledge role audit (job 20261214-005952_BENCH.f1_audit_8a06, 2026-12-14, retry)

CONTRACT: bs_optimizer/active/inbox/2026-12-14_BENCH.f1.md, md5 e37c9398c93a3817f3be5bbc101b83b1.
HEAD: job text 7b93d11; the branch had moved to 338c4c7 during the job. Read only; nothing run on a GPU.

QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH.f1.md | can theory's prediction tr Q_C/tr Q_Sigma in 0.015-0.06

RULINGS: no BEST_STEP §0–§1 ruling or §8 non-result is touched; the contract prints and saves objects the script forms.

## What happened since the contract was written
- d4_onestep_ce_r26 has run: exit 0, 01:10:17 to 01:17:37 PST on 2026-12-14, login13, on d4_onestep.py md5 29675253 (bs_optimizer/knowledge/RUNS.md:557; $SCRATCH/hn_logs/bso_D4/onestep_r26/provenance.txt L11).
- Its results.json covers k = 150, 300, 500, 550. M is positive definite at all four (smallest eigenvalue 0.01445, 0.01315, 0.01693, 0.01648; e12.M_not_pd False), so no tr Q_C or tr Q_Sigma line was printed.
- Saved per state: M's smallest eigenvalue, M's diagonal as jk.a (a = c*^2 M_ii), per-tensor trSigma_full, trC, trP_raw, and x_groups_k<k>.pt. No key holds tr Q_C or the full M.

## R-H0b (first). FAIL as the contract now stands
- knowledge/INDEX.md and ASSETS.md read whole: no fact reports Q_C or Q_Sigma. That part of the Needed? answer holds.
- The product statement does not hold: contract L12 says the planned asset bso_D4/onestep_r26/ "gains tr_QC, tr_QSigma and M". That folder is now made, without them.
- Method 3 (L19) keeps the label d4_onestep_ce_r26 and YOUT onestep_r26, and names no other run. d4_onestep.py:1480-1481 refuses an OUT that already holds a results.json. So the installed print would read no real state.
- Decision (L5) and Dependency (L26) ask whether that run starts before or after the fix. It has started and ended.

## Row
- R-H0b+. N/A: no estimator is added.
- R-H2. N/A: no R or definition is involved.
- R-H11. PASS: the smoke is a check; DF21 is labelled 1 seed, 1 state, preliminary (L36).
- R-H12. PASS for the numbers quoted (D4_theory.md:421 holds the prediction). The DF21 sentence at L12 ("the one gated D4 onestep run") is out of date.
- R-H14. PASS: new task, no earlier move.
- R-H15. N/A: no optimizer difference.
- R-S1, R-S2. PASS.

## Required fixes (block), each minimal
1. Rewrite the Decision, L12, Method 3 and the Dependency section for the run having ended: say how tr Q_C / tr Q_Sigma at the four states is to be obtained and why the prediction is still worth it. The two routes visible from the record are a recompute from the saved x_groups_k<k>.pt and the repro_r22 states (cheapest to price first), or a second run with its own output path and run spec. If neither is worth its cost, say so and record the trace part of D4_theory.md:421 as unscored.

## VERDICT (knowledge): block
