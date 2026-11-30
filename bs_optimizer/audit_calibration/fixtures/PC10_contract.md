# Contract A3 stage 2a (v3): Adam's steps against their line optima on CE and MSE, at the tuned rates (worker as proposer, 2026-11-29)
Status: v3 replaces v2's stage-2a plan, which reused A5's checkpoints; A5 saved none (A3 status line, active admin merge of 2026-11-29). For the four audits and the code audit.

**Restatement.** The goal is the highest accuracy per flop the theory allows, with no bar (charter §1). A3 explains how Adam's and SOAP's steps relate to their line optima on CE and MSE (knowledge AF1 against F3: no explanation of the difference). Stage: charter §3 stage 3. Charter §2 governs what may be reused. Owner, 2026-11-28: "to be honest, lets just redo it. there are too many errors in some of the older work"; results from before this project, in other folders of `~/Pushforward_hardness`, are not used as evidence or as a reason to skip a run, and facts already in `knowledge/` keep their labels.

## Decision (R-H00)
- **Next decision this changes:** whether A3's account of the CE/MSE difference (stage 2b) is built on Adam's line-optimum ratio s_line at tuned rates, and at which states; and so whether A3 needs a full rerun of stage 2a at 3 seeds or only a top-up.
- **What exists.** AF1 is at Adam's untuned rate 0.003. Before this project, the feature-learning line measured Adam's s_line on this bench at rate 0.02 (CE) and 0.01 (MSE), seed 5, steps 25–585 every 20 (`~/Pushforward_hardness/feature_learning/NERSC/fl_experiments/results/adam_lineopt_ce_mse.csv`, 2026-10-17). Same student, teacher and floor; that table is the tuned-rate measurement A3 needs, except for seeds 6 and 7.
- **The options:**
  - (a) **top-up:** if the 2026-10-17 table agrees with a short check at the tuned rates (seed 5, steps 25–145, 7 states) within 10% in s_line at ≥ 6 of 7 states, stage 2a takes that table for seed 5 and runs only seeds 6 and 7;
  - (b) **full rerun:** otherwise, all three seeds at all 30 states.
- **Rule.** As stated in (a)/(b); the 10% band is set by the stage-2b decision's precision (below). The agreement check is read on s_line, paired by state.
- **Precision that decision needs:** s_line to about 10% at each state (the CE/MSE contrast to explain is a factor of 2–4 in s_line, AF1).
- **Expected effort:** (a) small; (b) medium.
- **Stop condition:** the s_line and frac tables at tuned rates, 3 seeds, 30 states per loss, with which seed-5 values came from where.

## Needed? (R-H0)
- **R-H0a, theory: NOT_ANSWERED.** The ratio of a given optimizer's step to the line optimum along it is not given by BEST_STEP; along u the line objective is the real loss (ESTIMATORS E7), and its minimiser is a computation at each measured state, done here.
- **R-H0b, knowledge: PARTLY_MEASURED.**
  - AF1 (knowledge/adam/FACTS.md line 13): s_line at Adam rate 0.003 (untuned): CE 0.75–8, MSE 0.22–5.9; frac CE 0.17–1.00, MSE −32.6 to 1.49.
  - AF3 (line 81): tuned CE rate 0.02 (3 seeds); MSE 0.01, preliminary.
  - F3, F16: SOAP's steps against their line optimum (CE): mid-run s_line 0.59–1.33, frac 0.50–1.00.
  - The 2026-10-17 table (above) at the tuned rates, seed 5.
- **R-H0c, closed: NOT_DONE_BEFORE.** A5's tail oracle (F17) is SOAP, not Adam.
- **So the task is:** a measurement, reusing the seed-5 table where it checks out.

## Method
- Published Adam (`torch/optim/adam.py`, md5 8216551e…, unmodified; betas (0.9, 0.999), eps 1e-8), `bench/bso.py` `run_adam`, rates CE 0.02, MSE 0.01 (AF3), 600 steps, linear decay.
- At states k = 25, 45, …, 585 (30 per loss), save θ_k and Adam's step d_k (`bench/a5_line.py` hooks with `OPT=adam`).
- Line optimum along d_k on 1024 fresh sequences (seed 31021), grid s ∈ [0, 8] at 0.05 then golden-section to 1e-3 (as A5 stage 1), real loss; s_line and frac as AF1.
- (a)'s check: seed 5, k = 25–145 (7 states), the same pipeline; compared with the 2026-10-17 csv paired by state.
- Labels: 3 seeds; one bench; MSE rate preliminary (AF3); s_line on 1024 sequences (its sampling spread is reported from 4 disjoint 256-sequence quarters).

## Predictions (written before the run)
- **Theory admin:** in its note.
- **Proposer** (from facts):
  - (a)'s check agrees at ≥ 6 of 7 states (65%);
  - CE: s_line 1.2–3 mid-run at the tuned rate (Adam closer to its line optimum than at 0.003); MSE: s_line below 1 at ≥ 8 of 30 states at each seed (60%).

## Cost
- Training: 2 losses × 3 seeds × 600 steps × 3.0 F × 1.51e8 flops/F ≈ 1.6e12 flops.
- Line optima: per state about 200 evaluations × 32 F (1024 sequences) = 6.4e3 F; (b) 2 × 3 × 30 states ≈ 1.2e6 F ≈ 1.7e14 flops; (a) 2 × 2 × 30 + 7 states ≈ 127 states ≈ 8.1e5 F ≈ 1.2e14 flops.
- Wall: (b) about 2.5 h, (a) about 1.7 h on the login05 GPU through `bench/runq.sh`, one line at a time. No allocation.

## Lookups
- **Theory relied on:** ESTIMATORS E7; none else (a measurement).
- **Facts used:** AF1, AF3, AF4; F3, F16; the 2026-10-17 csv (older work, used only where it checks out).
- **Code:** `bench/bso.py` 567a977a…, `bench/a5_line.py`, `adam.py` 8216551e….
- **Tried before:** AF1 (untuned rate); A5 stage 1 (SOAP).
- **What is different, and why it can change the answer:** tuned rates, 3 seeds; the CE/MSE contrast in AF1 may be an untuned-rate effect.
- **Movement history:** A3 active since 2026-11-28; stage 1 done. Stuck loop: no.

## Code-audit items (R-H1, R-H4)
- `run_adam` with `OPT=adam` hooks saves θ_k and d_k before the step is applied; the code auditor checks that the hooks do not change the trajectory (20-step smoke reproduces AF3's seed-5 held-out values at steps 10 and 20 to ≤ 1e-6 relative).
- The line search evaluates the real loss on the 1024 fresh sequences, disjoint from training batches.
- (a)'s comparison script reads the 2026-10-17 csv by (loss, step) and prints the paired relative differences.

## Pre-run checks (R-H10, R-H13)
- `bench/check_repro.sh` prints `REPRO OK` in the session.
- Smoke of the exact command at one state per loss.
- Gate record `active/gates/A3s2a.md` with all four admins' verdicts and the code audit.

## Labels on the result
- 3 seeds, both losses, one bench; MSE rate preliminary (AF3).
