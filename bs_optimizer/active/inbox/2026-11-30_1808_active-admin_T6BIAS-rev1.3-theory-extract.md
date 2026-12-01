T6BIAS rev 1.3, theory extract:
1. Target: Thm 3(i)'s ratio of expectations over the SAME trailing window W = t−T..t−1 (T = min(T*, n), equal weights); no lag or drift term against it.
2. Bias proper = within-window jackknife bias of the raw ratio (logged nu2, sig2; O(T⁻²) under uncorrelated readings) − applied b's effect (≈ (1−ĝ)b) + the clip effect; steps with T ≥ 3; T < 3 → hypotheses fail.
3. SE across tensors and seeds (CE 3, MSE 2), with the jackknife variance printed. Rule: |bias| ≤ max(1e-3, 2 SE) meets; a convention.
4. OHCE reader: k ≤ 100 S-weighted |bias| ≤ 0.01 → A (estimator ruled out; the target carries OHCE's early account); ≥ 0.1 → B.
