# T6BIAS rev 1: does ppool's estimator meet its predicted bias when read as the predicted object? (why-task)
AUTHOR: active_admin:am3-proposer (fork), 2026-11-30. RULES_AT 1708912 HEAD 3d75689 FRAME_DIFF read. Source request: active/inbox/2026-11-30_1751_theory-admin_oh1v4-T6-bias-miss.md (md5 fbc90bf3…, tm5).
**Why question.** OH1 v4's corrected-estimator bias check missed on both losses: predicted < 1e-3 (OH1-v4 rev 3.1 L178, first order), logged bias_lw CE +0.015 to +0.033 at k ≤ 100 and +0.002 to +0.008 later; MSE −0.024 to −0.065 at k ≤ 300 and −0.001 to −0.002 late. Is that the estimator, or the readout?
- tm5's R-H2b diagnosis (OH1v4_theory.md L260; OH1v4MSE_theory.md L215; decomposition $SCRATCH/hn_logs/held/masters/theory5/T6bias_check/decomp.py a36159ff, decomp_out.txt 32de80e9): the readout (bench/oh1v4_summary.py L174/L185) compares an unweighted step mean of gw_t with one phase-wide pooled ratio.
- So it contains MEMORY_GAIN Thm 3(iv)'s first-order lag −(T+1)/2·ġ (CE early ≈ +0.02) and an aggregation term (MSE ≈ −0.02 to −0.06).

## Decision (R-H00)
- **Next decision:** whether early-phase readings may treat ppool's g_t as unbiased, or must carry the lag and early-window term as a stated error. This bears on OHCE (rev 1.2's open S4, early readings conditional), MSEgap (theory note L304) and OH1v5 (on hold).
- **Precision:** per tensor and phase, |bias| against max(1e-3, 2 SE) where Thm 3(ii)'s hypotheses hold (finite 4th moments, T* ≫ 1); elsewhere the residual is named, not decided.
- **Effort:** small, CPU minutes. **Stop condition:** the per-tensor, per-phase table, each line "meets" / "exceeds" / "hypotheses fail: residual named".

## Needed? (R-H0)
- R-H0a: PARTLY_ANSWERED. Thm 3(i) is the target [exact], 3(ii) the variance [truncation: first order in T^{-1/2}], 3(iv) the lag [first order]. The corrected readout's value on these runs is a computation from logs.
- R-H0b: PARTLY_MEASURED. The bias_lw readouts are in the CE and MSE summaries (CE summary_v4.txt L34/124/214 and later phases), with SCORED missed at OH1v4_theory.md L260 and OH1v4MSE_theory.md L215. The corrected readout has not been computed.
- R-H0c: NOT_DONE_BEFORE. No closed or on-hold item reads it.
- So the task is: a computation from saved logs.

## Method (CPU only; login05; a worker fork; no rerun)
Inputs: $SCRATCH/hn_logs/bso_OH1_v4_ce/ce_s{5,6,7}_a1.json and $SCRATCH/hn_logs/bso_OH1_v4_mse/mse_s{5,6}_a1.json (md5s per RUNS.md), with per-step gain fields (nu2, sig2, g, T*, gdot). For each tensor and phase (k ≤ 100, 100–300, > 300):
(a) The bias against Thm 3(i)'s own target: each step's T*-window Σν²-weighted ratio of the readings, compared with the same ratio on readings independent of that window (the next T* steps), net of the logged lag term −(T+1)/2·ġ. The lag term is printed separately.
(b) SE by block bootstrap over steps (block ≥ T*, 200 resamples, seeded).
(c) Hypothesis flags: T* ≤ 10, the 4th-moment readout xm4/kap_u.
Thread-capped (`env CUDA_VISIBLE_DEVICES= YDEV=cpu OMP_NUM_THREADS=4`); the script's md5 recorded; each number printed next to its source field. If the jsons lack a needed per-step field, the task stops and lists the missing fields; no rerun is proposed here.

## Reading rule
This is a one-step estimator property per tensor and phase, not an E12 paired contrast and not a multi-step claim. It is read as above (|bias| ≤ max(1e-3, 2 SE), a stated convention), with seeds reported separately (CE 3 seeds, MSE 2 seeds; preliminary).

## Predictions (from tm5's request; the theory admin may restate them in its note)
- Where Thm 3(ii)'s hypotheses hold (late phases, T* ≫ 1), |corrected bias| ≤ max(1e-3, 2 SE).
- Early CE: the logged excess is mostly the lag term (≈ +0.02).
- MSE early: the aggregation term dominates, and the residual is named where T* ≤ 10.
- Proposer: "meets" on ≥ 80% of late tensor-phases at every seed (70%).

## Cost
CPU only, seconds to minutes on login05; no GPU, no node.

## Lookups
- Theory: MEMORY_GAIN Thm 3 (i)–(iv), Thm 5; BEST_STEP §8 L191 (not invoked); E12 (scope noted).
- Notes: OH1v4_theory.md L260, OH1v4MSE_theory.md L215, OHCE rev 1.2, MSEgap theory note L304.
- Logs: CE and MSE jsons and summaries as above; tm5's decomposition (decomp.py a36159ff).
- Tried before: none.
- Movement history: new item; stuck loop: no.
