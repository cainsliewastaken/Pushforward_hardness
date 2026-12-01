OHCE rev 1.3, theory extract (adds to 1.1 0aff6b12 and 1.2 15ecb1a2):
1. d_g = sqrt(max(0, Σ_i S_i[(ḡ_i − 0.1)² − sd_i²] / Σ_i S_i)), with ḡ_i the phase mean of the used g_t (lag included), S_i = Snu_bar_i and sd_i = sqrt(vpool_i/L), L = steps in the phase. d_g's error is ≈ 0.005; (i) holds if d_g ≤ 0.02 (a convention).
2. The phase median and sd(g_t) are not used (they over-correct toward (i); tm5 median_sd.py e25da12a).
3. The early-bias miss is routed to T6BIAS rev 1 (398b61a).
