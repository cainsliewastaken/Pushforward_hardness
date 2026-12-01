T6BIAS rev 1.1, theory extract:
1. Object: E[gw_t] against Thm 3(i)'s S-weighted ratio over the same epoch. gw_t uses window T = min(T*, n), equal weights t−T..t−1 (oh1.py L355–363).
2. Reference: a disjoint ratio of sums in two flanks of M = max(3T, 30) centred on t − (T+1)/2, so linear drift cancels without ġ. Its own ratio bias O(1/(M N_eff)) is printed.
3. SE: block bootstrap, blocks ≥ T + 2M. Rule: |bias| ≤ max(1e-3, 2 SE), with 2 SE ≈ 0.003–0.01 deciding, a convention.
4. k ≲ 52 is flagged: total offset ± SE is named, not decided. The lag −(T+1)/2·ġ is reported separately.
