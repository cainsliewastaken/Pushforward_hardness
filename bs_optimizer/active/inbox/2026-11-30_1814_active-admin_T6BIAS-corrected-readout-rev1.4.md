# T6BIAS rev 1.4: is ppool's early gain biased by its estimator, and can that bias account for OHCE's early result? (why-task)
AUTHOR: active_admin:am4 (proposer fork), 2026-11-30. RULES_AT 7d8eaea HEAD 7483b3a FRAME_DIFF none. Supersedes rev 1.3 (72a2d7e2). Source: active/inbox/2026-11-30_1751_theory-admin_oh1v4-T6-bias-miss.md (fbc90bf3, tm5).
**Why question.** OH1 v4's corrected-estimator bias check missed on both losses: predicted < 1e-3 (OH1-v4 rev 3.1 L178), logged bias_lw CE +0.015 to +0.033 at k ≤ 100, MSE −0.024 to −0.065 at k ≤ 300. Is ppool's estimator biased by that much against its own target, and can that bias account for OHCE's early per-step result?
The original SCORED lines (OH1v4_theory.md L260, OH1v4MSE_theory.md L215) stand. This readout's labels are t6bias_ce and t6bias_mse.
WHY-OPEN: why the logged bias_lw misses. Test: rule 3 below. If the bias proper meets, the miss was the old comparator (an unweighted step mean against one pooled ratio, plus lag), not the estimator.
DECISION: whether the estimator's own early bias can account for the early gain gap (arm 1's noise-corrected d_g at k ≤ 100: 0.221/0.338/0.281 above the fixed 0.1, seeds 5/6/7).

## Decision (R-H00)
- **Reader:** OHCE. Its early result has the fixed gain ahead at k = 100 (+0.0352, SE 0.0097; 3 seeds, preliminary; $SCRATCH/hn_logs/held/OHCE/OHCE_RESULT.md md5 338296cc… L4; fact active/inbox/2026-11-30_1804_knowledge-admin-km3_OHCE-readout-fact.md 9f4f9109). Under the per-step-causes-first rule (CHARTER L426), this task rules the estimator's early bias in or out. Only a POSITIVE bias (gain too high) can account for the fixed gain being ahead, so the bias is read signed.
- **Gap:** gap_low = 0.221, the smallest seed's d_g at k ≤ 100 (OHCE_RESULT.md L8; the energy-weighted medians, summary_v4.txt 8db039df… L9/L99/L189, give 0.227/0.402/0.306).
  - **Outcome A** (estimator ruled out, preliminary; CE 3 seeds): OHCE's early account rests on the target (D4 / BESTGAIN: whether Thm 5's g* is the right gain early); early readings treat g_t as unbiased with this bias stated.
  - **Outcome B** (estimator ruled in): OHCE's early account carries the measured bias, and the gain estimator's early phase is a design item before any D4/BESTGAIN reading.
  - **Between:** both stay open for OHCE: it carries the measured bias as a stated share of gap_low, and the target account (BESTGAIN) proceeds unchanged.
- **Precision:** the A/B cut-offs below (0.1 and 0.5 of gap_low); the WHY-OPEN test at max(1e-3, 2 SE). **Effort:** small, CPU minutes. **Stop condition:** the per-tensor, per-phase table, and outcome A, B or between for OHCE.

## Readout (tm5 S5 fix; checks $SCRATCH/hn_logs/held/masters/theory5/T6BIAS13_check/ probe13.py 9925d15b, boot13.py c09acba5)
- **Target:** Thm 3(i)'s target for the gain the run used: the ratio of expectations over the SAME trailing window W = t−T..t−1, T = min(T*, n), equal weights (oh1.py 7a18b61a L355–363, the version the arms ran; installed oh1.py is now d627076d after a97b558, not used here). At k < 52, where T* is NaN, T is the logged per-step field T (steps available), as oh1.py L355 computes it. No lag and no flanks against this target.
- **Bias proper:** the within-window bootstrap bias of the FULL estimator: resample the T pairs (X_j, Y_j) = (sig2_j, nu2_j) of W with replacement (B_boot = 2000, fixed seed), recompute b and the clip at [0, 1] on each resample, bias = mean(g*) − r, r the full-window estimate. It includes the clip and the b-plug-in noise. [truncation: readings iid within the window (Thm 3(ii)); O(T⁻²) remainder]. Not the jackknife-minus-b difference, which cancels by construction.
- **Drift part:** the same bootstrap on X, Y linearly detrended inside W; bias − bias_detrended printed beside each row (drift inside W does bias the resampled estimate; tm5 measured MSE k ≤ 52 −0.0015).
- **SE (one definition, used everywhere):** per tensor and phase, the across-seed SE of the per-seed phase mean (the seed is the unit; tensors share each step's batch, so tensors are S-weighted within seed, never counted as units); dof CE 2, MSE 1 (mse_s7_a1 never run), printed. Steps with T < 3 → "hypotheses fail".
- **Lag:** −(T+1)/2·ġ reported separately, for reference only. The logged bias_lw is not used.
- **Fields:** read by schema index from res[0].info.steps_log[*].gain[tensor], names from info.schema.gain. A missing field stops the script with a list.

## Decision rule, end to end
1. Per tensor and phase (k ≤ 100, 100–300, > 300; k < 52 shown separately inside k ≤ 100) and seed: the mean bias proper over steps with T ≥ 3.
2. No step with T ≥ 3 → "hypotheses fail" (total offset of gw − R_flank, R_flank the right-flank ratio of sums of rev 1.2 (not the region R), lag included and labelled, ± seed SE).
3. WHY-OPEN test: |seed-mean bias| ≤ max(1e-3, 2 SE) → "meets"; otherwise "exceeds" (2 SE a convention, no family-wise claim; preliminary).
4. OHCE (CE, k ≤ 100, S-weighted over tensors within seed, then seed mean m and SE, t₂,0.95 = 2.92): m + 2.92·SE < 0.1·gap_low = 0.022 → A; m − 2.92·SE > 0.5·gap_low = 0.11 → B; otherwise between. MSE is reported, not OHCE's reader.

## Needed? (R-H0)
- R-H0a: PARTLY_ANSWERED. Thm 3(i) target [exact]; the bias proper is a computation from logged readings.
- R-H0b: PARTLY_MEASURED. bias_lw: CE summary 8db039df… L34/124/214, MSE summary c356eea4… L34/63/124/153; its "±" is the old comparator's spread, not an error bound. tm5's feasibility values ($SCRATCH/hn_logs/held/masters/theory5/T6BIAS12_check/jack_out.txt d55201a9; probe13/boot13 outputs) are preliminary. No fact or RUNS row holds the bias proper.
- R-H0c: NOT_DONE_BEFORE (OHCE measures held-out contrasts, a different object). So the task is: a computation from saved logs.

## Method
CPU only, login05, a worker fork, no rerun: CE ce_s{5,6,7}_a1.json and MSE mse_s{5,6}_a1.json (md5s per RUNS.md). Thread-capped; script md5 recorded; each number printed beside its source.

## Predictions
- **tm5 (restated under S5, preliminary):** CE k ≤ 100 seed-mean S-weighted |bias proper| ≤ 0.003 (80%) → outcome A (85%). bias_lw's +0.015–0.033 is the old comparator plus lag (75%). MSE k ≤ 52: −0.002 ± 0.005 with a clip-driven tail (70%). Bootstrap medians from probe13 (84 windows, s5): CE k ≤ 52 −0.0001, 52–100 −0.0002; MSE k ≤ 52 −0.0017.
- **Proposer:** outcome A (80%).

## Cost and Lookups
- Cost: CPU minutes (84 windows × 2000 resamples per tensor-seed); no GPU, no node.
- Theory: MEMORY_GAIN Thm 3 (i)–(iv), Thm 5.
- Notes: OH1v4_theory.md L260, L262; OH1v4MSE_theory.md L215; OHCE (OHCE_RESULT.md 338296cc… L4, L8); D4; BESTGAIN; MSEgap theory note L304.
- Tried before: tm5's decomp.py (a36159ff), $SCRATCH/hn_logs/held/masters/theory5/T6BIAS12_check/ (jack.py 51096dd7, jack_out.txt md5 d55201a9635ff9e71d221f65308512a7: CE seeds 5, 6 and MSE seed 5 only), T6BIAS13_check.
- Movement history: new item; stuck loop: no.

## CHANGES (rev 1.4)
1. STRUCTURAL (tm5 S5; theory): bias proper = within-window bootstrap of the full estimator (b and clip recomputed per resample), replacing jackknife − b effect + clip; drift part printed beside it; truncation labelled.
2. STRUCTURAL (tm5 cut-offs, R-H6; theory, active): A/B rule signed, seed-mean with t₂·SE, cut-offs 0.1 and 0.5 of gap_low; "between" named.
3. STRUCTURAL (cm S4; closed, theory): one SE definition, across seeds per tensor and phase; tensors not units (tm5 W10).
4. STRUCTURAL (K-W1 consequence; knowledge): gap_low taken from OHCE_RESULT.md L8 (0.221), not the carried 0.23–0.35.
5. STRUCTURAL: tm5's predictions restated under the bootstrap (tm5 W9).
6. WORDING: cm W9 (drift statement, now the drift part); cm W10 (R_flank defined in rule 2); cm W11 (A labelled preliminary); km3 K-W2 (feasibility seed coverage), K-W3 (T at k < 52), K-W4 (OHCE and jack_out citations), K-W5 (column-0 DECISION line); am3 W1 (between's next step), W2 (OHCE source line); oh1.py version note.
