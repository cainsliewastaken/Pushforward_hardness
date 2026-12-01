# T6BIAS rev 1.5: is ppool's early gain biased by its estimator, and can that bias account for OHCE's early result? (why-task)
AUTHOR: active_admin:am4-proposer (fork), 2026-11-30. RULES_AT 7d8eaea HEAD db828f9 FRAME_DIFF none. Supersedes rev 1.4 (1d91e18a). Source: active/inbox/2026-11-30_1751_theory-admin_oh1v4-T6-bias-miss.md (fbc90bf3, tm5).
**Why question.** OH1 v4's corrected-estimator bias check missed on both losses: predicted < 1e-3 (OH1-v4 rev 3.1 L178), logged bias_lw CE +0.015 to +0.033 at k ≤ 100, MSE −0.024 to −0.065 at k ≤ 300. Is ppool's estimator biased by that much against its own target, and can that bias account for OHCE's early per-step result?
The original SCORED lines (OH1v4_theory.md L260, OH1v4MSE_theory.md L215) stand. This readout's labels are t6bias_ce and t6bias_mse.
WHY-OPEN: why the logged bias_lw misses. Test: rule 3 below. If the bias proper meets, the miss was the old comparator (an unweighted step mean against one pooled ratio, plus lag), not the estimator.
DECISION: whether the estimator's own early bias can account for the early gain gap (arm 1's noise-corrected d_g at k ≤ 100: 0.221/0.338/0.281 above the fixed 0.1, seeds 5/6/7).

## Decision (R-H00)
- **Reader:** OHCE. Its early result has the fixed gain ahead at k = 100 (+0.0352, SE 0.0097, positive = fixed better; 3 seeds, preliminary; $SCRATCH/hn_logs/held/OHCE/OHCE_RESULT.md md5 338296cc… L4; fact active/inbox/2026-11-30_1804_knowledge-admin-km3_OHCE-readout-fact.md 9f4f9109). Under the per-step-causes-first rule (CHARTER L426), this task rules the estimator's early bias in or out. Only a POSITIVE bias (gain too high) can account for the fixed gain being ahead, so the bias is read signed.
- **Gap:** gap_low = 0.221, the smallest seed's d_g at k ≤ 100 (OHCE_RESULT.md L8). d_g is an unsigned RMS of the gain's distance from 0.1 and the smaller of the two gap measures at every seed; the energy-weighted medians minus 0.1 (summary_v4.txt 8db039df… L9/L99/L189: 0.3271/0.502/0.4064 − 0.1 = 0.227/0.402/0.306) are larger, so cut-offs from d_g are the harder bar.
  - **Outcome A** (estimator ruled out, preliminary; CE 3 seeds): OHCE's early account rests on the target (D4 / BESTGAIN: whether Thm 5's g* is the right gain early); early readings treat g_t as unbiased with this bias stated.
  - **Outcome B** (estimator ruled in): OHCE's early account carries the measured bias, and the gain estimator's early phase is a design item before any D4/BESTGAIN reading.
  - **Between:** both stay open for OHCE: it carries the measured bias as a stated share of gap_low, and the target account (BESTGAIN) proceeds unchanged.
- **Cut-offs (R-H6, disclosed conventions, not derived constants):** 0.1·gap_low = 0.022 reads "the bias accounts for at most a tenth of the smallest seed's gap" (ruled out); 0.5·gap_low = 0.11 reads "the bias accounts for at least half of it" (ruled in, the majority cause). Source: gap_low above; the fractions are the proposer's convention. What OHCE carries does not depend on them: in every outcome the readout prints the signed share m/gap_low with its t₂·SE interval, and OHCE carries that share; the cut-offs only label it. A result whose interval contains 0.022 or 0.11 is printed "near cut-off" and read as "between".
- **Precision:** the cut-offs above; the WHY-OPEN test at the bootstrap's accuracy (0.003). **Effort:** small, CPU minutes. **Stop condition:** the per-tensor, per-phase table, and outcome A, B or between for OHCE.

## Readout (tm5 S5 fix; checks $SCRATCH/hn_logs/held/masters/theory5/T6BIAS13_check/ probe13.py 9925d15b, boot13.py c09acba5; T6BIAS14_check/ boot14.py abff0c0d, clipfrac.py d9a9f869)
- **Target:** Thm 3(i)'s target for the gain the run used: the ratio of expectations over the SAME trailing window W = t−T..t−1, T = min(T*, n), equal weights (oh1.py 7a18b61a L355–363, the version the arms ran; installed oh1.py is now d627076d after a97b558, not used here). At k < 52, where T* is NaN, T is the logged per-step field T (steps available), as oh1.py L355 computes it, and T is printed on every k < 52 row. No lag and no flanks against this target.
- **Bias proper:** the within-window bootstrap bias of the FULL estimator: resample the T pairs (X_j, Y_j) = (sig2_j, nu2_j) of W with replacement (B_boot = 2000, fixed seed), recompute b and the clip at [0, 1] on each resample, bias = mean(g*) − r, r the full-window estimate. It includes the clip and the b-plug-in noise. [truncation: readings iid within the window (Thm 3(ii)); O(T⁻²) remainder]. Accuracy at these T about ±0.002–0.003 (boot14_out.txt 66c73763). Label: "understates positive clip bias where r < 0.1"; the S-weight of windows with r < 0.1 and r > 0.9 is printed per seed and phase (clipfrac_out.txt e5063d45: CE k ≤ 100 ≤ 0.7%).
- **Drift part:** the same bootstrap on X, Y linearly detrended inside W, the detrended series keeping their window means (so r is unchanged); bias − bias_detrended printed beside each row.
- **SE (one definition, used everywhere):** per tensor and phase, the across-seed SE of the per-seed phase mean (the seed is the unit; tensors share each step's batch, so tensors are S-weighted within seed, never counted as units); dof CE 2, MSE 1 (mse_s7_a1 never run), printed. Steps with T < 3 → "hypotheses fail".
- **Lag:** −(T+1)/2·ġ reported separately, for reference only. The logged bias_lw is not used.
- **Fields:** read by schema index from res[0].info.steps_log[*].gain[tensor], names from info.schema.gain. A missing field stops the script with a list.

## Decision rule, end to end
1. Per tensor and phase (k ≤ 100, 100–300, > 300; k < 52 shown separately inside k ≤ 100) and seed: the mean bias proper over steps with T ≥ 3.
2. No step with T ≥ 3 → "hypotheses fail" (total offset of gw − R_flank, R_flank the right-flank ratio of sums of rev 1.2 (not the region R), lag included and labelled, ± seed SE).
3. WHY-OPEN test (two-sided, t at the stated dof: t₂,0.975 = 4.30 CE, t₁,0.975 = 12.71 MSE; t and dof printed per band): |m| + t·SE ≤ 0.003 → "meets"; |m| − t·SE > 0.003 → "exceeds"; otherwise "not decidable". 0.003 is the bootstrap's accuracy (boot14), the smallest bias it can resolve. MSE readings are dof 1, weak and preliminary; an MSE "not decidable" leaves the MSE WHY-OPEN open.
4. OHCE (CE, k ≤ 100, S-weighted over tensors within seed, then seed mean m and SE, one-sided t₂,0.95 = 2.92): m + 2.92·SE < 0.022 → A; m − 2.92·SE > 0.11 → B; otherwise between. Rule 4 is one-sided because only the sign that can explain OHCE matters; rule 3 is two-sided because "meets" needs the bias small in either direction. MSE is reported (dof 1, preliminary), not OHCE's reader.

## Needed? (R-H0)
- R-H0a: PARTLY_ANSWERED. Thm 3(i) target [exact]; the bias proper is a computation from logged readings.
- R-H0b: PARTLY_MEASURED. bias_lw: CE summary 8db039df… L34/124/214, MSE summary c356eea4… L34/63/124/153; its "±" is the old comparator's spread, not an error bound. tm5's feasibility values (T6BIAS12_check/jack_out.txt d55201a9; probe13_out.txt; boot13_out.txt caf41177; T6BIAS14_check) are preliminary. No fact or RUNS row holds the bias proper.
- R-H0c: NOT_DONE_BEFORE (OHCE measures held-out contrasts, a different object). So the task is: a computation from saved logs.

## Method
CPU only, login05, a worker fork, no rerun: CE ce_s{5,6,7}_a1.json and MSE mse_s{5,6}_a1.json (md5s per RUNS.md). Thread-capped; script md5 recorded; each number printed beside its source.

## Predictions
- **tm5 (round 5, preliminary):** CE k ≤ 100 S-weighted seed-mean bias proper −0.004 to 0 (85%), outcome A (95%), negative (80%); CE WHY-OPEN "meets" (80%); MSE k ≤ 52 "exceeds", about −0.016 (75%); MSE k 52–100 "not decidable" at 2 seeds (80%). Bootstrap medians (boot13_out.txt caf41177, 84 windows, s5): CE k ≤ 52 −0.0001, 52–100 −0.0002; MSE k ≤ 52 −0.0017.
- **Proposer:** outcome A (80%).

## Cost and Lookups
- Cost: CPU minutes (84 windows × 2000 resamples per tensor-seed); no GPU, no node.
- Theory: MEMORY_GAIN Thm 3 (i)–(iv), Thm 5.
- Notes: OH1v4_theory.md L260, L262; OH1v4MSE_theory.md L215; OHCE (OHCE_RESULT.md 338296cc… L4, L8); D4; BESTGAIN; MSEgap theory note L304; T6BIAS_theory.md round 5 (ea91b92).
- Tried before: tm5's decomp.py (a36159ff), T6BIAS12_check/ (jack.py 51096dd7, jack_out.txt d55201a9635ff9e71d221f65308512a7: CE seeds 5, 6 and MSE seed 5 only), T6BIAS13_check, T6BIAS14_check.
- Movement history: new item; stuck loop: no.

## CHANGES (rev 1.5)
1. STRUCTURAL (tm5 S6; theory): rule 3 uses two-sided t at the stated dof (CE 4.30, MSE 12.71), floor 0.003 (bootstrap accuracy), and a third outcome "not decidable".
2. STRUCTURAL (cm R-H6(c) flag; theory, active): cut-offs stated as disclosed conventions with their reading; the signed share m/gap_low with its interval is printed and is what OHCE carries; "near cut-off" reads as between.
3. STRUCTURAL: tm5's predictions replaced by its round-5 predictions.
4. WORDING: tm5 W11 (clip understatement label, S-weight printed), W12 (detrended series keep window means), W13 (cut-offs disclosed; folded into item 2's text without the result); km3 K-W6 ("minus 0.1"), K-W7 (d_g unsigned RMS, smaller gap), K-W8 (boot13_out.txt caf41177); cm W12 (MSE dof 1 weak, WHY-OPEN stays open), W13 (T printed for k < 52); active W-A1 (cut-offs a convention), W-A2 (one- vs two-sided factors), W-A3 (MSE "dof 1, preliminary"); km3 a07bfc0-style "positive = fixed better" on OHCE's +0.0352.
