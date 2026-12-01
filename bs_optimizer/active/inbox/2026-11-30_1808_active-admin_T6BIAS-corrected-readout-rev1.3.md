# T6BIAS rev 1.3: is ppool's early gain biased by its estimator, and can that bias account for OHCE's early result? (why-task)
AUTHOR: active_admin:am3-proposer (fork), 2026-11-30. RULES_AT 1708912 HEAD 3d75689 FRAME_DIFF read. Supersedes rev 1.2 (03fe7aeb). Source: active/inbox/2026-11-30_1751_theory-admin_oh1v4-T6-bias-miss.md (fbc90bf3, tm5).
**Why question.** OH1 v4's corrected-estimator bias check missed on both losses: predicted < 1e-3 (OH1-v4 rev 3.1 L178), logged bias_lw CE +0.015 to +0.033 at k ≤ 100, MSE −0.024 to −0.065 at k ≤ 300. Is ppool's estimator biased by that much against its own target, and can that bias account for OHCE's early per-step result?
The original SCORED lines (OH1v4_theory.md L260, OH1v4MSE_theory.md L215) stand. This readout's labels are t6bias_ce and t6bias_mse.
WHY-OPEN: why the logged bias_lw misses. Test: (a) below. If the bias proper is ≤ max(1e-3, 2 SE), the miss was the old comparator (an unweighted step mean against one pooled ratio), not the estimator.

## Decision (R-H00)
- **Reader:** OHCE. Its early result has the fixed gain ahead at k = 100 (+0.0352, SE 0.0097; 3 seeds, preliminary). Under the owner's per-step-causes-first rule, its per-step causes must be ruled in or out. This task decides whether the estimator's own early bias can account for the early gain gap (derived 0.23–0.35 above the fixed 0.1).
  - **Outcome A, the bias is small** (|bias proper| ≤ 0.01 against the 0.23–0.35 gap; tm5's preliminary ~1e-3 to 1e-2): the estimator's bias is ruled out as the cause. OHCE's early account then rests on the target itself (D4 / BESTGAIN: whether Thm 5's g* is the right gain early), and early readings may treat g_t as unbiased with this bias stated.
  - **Outcome B, the bias is comparable to the gap:** the estimator is ruled in. OHCE's early account carries the measured bias, and the gain estimator's early phase is a design item before any D4/BESTGAIN reading.
- **Precision:** per tensor and phase, |bias proper| against max(1e-3, 2 SE) to test the original prediction; the A/B reading needs only "≤ 0.01 versus ≥ 0.1". **Effort:** small, CPU minutes. **Stop condition:** the per-tensor, per-phase table, and outcome A or B for OHCE.

## Readout (tm5 candidate (a); cites $SCRATCH/hn_logs/held/masters/theory5/T6BIAS12_check/check12.py 7a0c46c5, jack.py 51096dd7)
- **Target:** Thm 3(i)'s target for the gain the run used is the ratio of expectations over the SAME trailing window W = t−T..t−1, with T = min(T*, n) and equal weights (oh1.py 7a18b61a L355–363). Against it there is no lag and no drift term, so no flanks, M, B, D or coverage cut are needed.
- **Bias proper:** at each step t with T ≥ 3, bias = (within-window jackknife bias of the raw ratio of sums, from the logged per-step nu2, sig2 in W) − (the applied b's effect, ≈ (1 − ĝ)·b) + (the clip effect at [0, 1]). The jackknife estimates the ratio bias to O(T⁻²) under Thm 3(ii)'s hypothesis: readings uncorrelated across steps. Drift inside W redefines the target and does not bias the jackknife at first order.
- **SE:** across tensors and seeds, with stated dof (CE 3 seeds, MSE 2, since mse_s7_a1 was never run), plus the jackknife's own variance, printed. Steps with T < 3 → "hypotheses fail".
- **k < 52:** read like the rest under (a). Only if (a) is not computable there: "hypotheses fail", with a measured total offset, the right-flank-only mean of gw − R, lag included and labelled, ± seed SE. The logged bias_lw is not used.
- **Lag:** −(T+1)/2·ġ is reported separately, for reference only.
- **Fields:** read by schema index from res[0].info.steps_log[*].gain[tensor], with names from info.schema.gain. A missing field stops the script with a list.

## Decision rule, end to end
1. Per tensor and phase (k ≤ 100, 100–300, > 300; k < 52 shown separately inside k ≤ 100), compute the mean bias proper and its SE over steps with T ≥ 3.
2. No step with T ≥ 3 → "hypotheses fail" (total offset as above).
3. |bias| ≤ max(1e-3, 2 SE) → "meets"; otherwise "exceeds".
4. For OHCE: k ≤ 100 S-weighted |bias| ≤ 0.01 at every seed → outcome A; ≥ 0.1 at any seed → outcome B; otherwise "between", with the value given.
5. A convention: 2 SE, no family-wise claim; preliminary.

## Needed? (R-H0)
- R-H0a: PARTLY_ANSWERED. Thm 3(i) target [exact]; the bias proper is a computation from logged readings.
- R-H0b: PARTLY_MEASURED. bias_lw is in the CE summary (md5 8db039df…, THEORY CHECKS L34/63/92/124/153/182/214…) and the MSE summary (md5 c356eea4…, L34/63/92/124/153/182). That "±" is the old comparator's spread with no SE; it is not an error bound. tm5's jack.py feasibility values are preliminary.
- R-H0c: NOT_DONE_BEFORE. So the task is: a computation from saved logs.

## Method
CPU only, login05, a worker fork, no rerun: CE ce_s{5,6,7}_a1.json and MSE mse_s{5,6}_a1.json (md5s per RUNS.md). Thread-capped; script md5 recorded; each number printed beside its source.

## Predictions
- **tm5:** late "meets" on ≥ 80% of tensor-phases (70%). k ≤ 100: residual bias after b ≤ 0.01 on ≥ 80% of tensor-steps (70%). Feasibility (jack.py, preliminary): raw-ratio jackknife bias median −0.0014/−0.0030 (CE k ≤ 52), −0.0005/−0.0009 (CE 52–100), −0.0084 (MSE k ≤ 52). Hence outcome A for OHCE (most likely).
- **Proposer:** outcome A (80%).

## Cost and Lookups
- Cost: CPU minutes; no GPU, no node.
- Theory: MEMORY_GAIN Thm 3 (i)–(iv), Thm 5.
- Notes: OH1v4_theory.md L260, L262; OH1v4MSE_theory.md L215; OHCE (k = 100 result); D4; BESTGAIN; MSEgap theory note L304.
- Tried before: tm5's decomp.py (a36159ff) and T6BIAS12_check.
- Movement history: new item; stuck loop: no.

## CHANGES (rev 1.3)
1. STRUCTURAL (tm5 S4; answers cm S3 and the active R-H00): the flank reference, M, B, D and the coverage cut are replaced by candidate (a): the same-window target, with bias proper = jackknife − b effect + clip effect; SE across tensors and seeds; k < 52 read under (a).
2. STRUCTURAL (active R-H00): the reader is named (OHCE's k = 100 result), with outcomes A and B and what each changes.
3. STRUCTURAL: tm5's predictions are restated under (a).
4. WORDING (cm W6): the "±" on the carried bias_lw is the old comparator's spread, not an error bound.
5. WORDING (cm W7): WHY-OPEN line added.
6. WORDING (cm W8): every item is classified.
