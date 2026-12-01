T6BIAS rev 1.2, theory extract:
1. R_ref is a Thm 3(i) ratio of sums, disjoint from t−T..t−1, time-weighted so its weighted mean time = t − (T+1)/2. Each side has ≥ max(T,10) readings, else the step is excluded and coverage printed.
2. M per tensor-phase is chosen from {max(T,10), 2T, 3T}, minimising B(M) (Thm 3 plug-in ratio bias) + D(M) (second-order drift [truncation, third-order remainder not computed]); both printed.
3. SE_line² = v_pool(1/T + 1/(2M))(T/L_eff) [first order, Thm 3(ii)]; seed replication is a cross-check; no SE → "hypotheses fail".
4. Rule: coverage < 0.5 or no SE → hypotheses fail; B or D > tol = max(1e-3, 2SE) → not decidable; otherwise meets or exceeds by |mean| vs tol. k < 52 is excluded, and early readings then carry the logged offset as a stated error.
