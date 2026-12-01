OHCE rev 1.2, theory extract (adds to rev 1.1's extract 0aff6b12):
1. Outcome (i) reads d_g = sqrt(max(0, Σ_i S_i[(ĝ_i − 0.1)² − sd_i²] / Σ_i S_i)) ≤ 0.02 (a convention), with sd_i = sqrt(vpool_i/T*_i) (the windowed estimator's sd, from the logged per-tensor vpool and T*; median ≈ 0.013).
2. The uncorrected RMS and the median sd are printed beside d_g. Both arms are scored on one held-out set per seed.
3. The early-bias miss: routing pending (theory, oh1v4_T6_bias).
