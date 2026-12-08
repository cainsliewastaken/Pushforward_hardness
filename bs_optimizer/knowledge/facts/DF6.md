# DF6. D6 why-test at CE θ_150, θ_500: with an independent numerator (η_D) the scale leaves the cap and every arm lowers the F loss; with the self-memory numerator every arm is cap-set and raises it
Area: designs

Run d6_test_etaD. CE, seed 5, 2 states, 4 batches (61000–61003), **preliminary**; CPU, not a gated run; read-only on DF7's saved states. Cap 0.999·ρ̂₂₄ (unit-direction estimate). F 2048, seed 31002, drawn on CPU (same set as neither GPU stream). η_self = −⟨mix, u⟩ / uᵀGu (self-memory O4 numerator); η_D = −g_D·u / uᵀGu, g_D on D (1024 sequences, seed 63000). No SE (4 batches).

Rows: state and arm. Columns: η_self, η_D, their ratio, batches capped (self / D), dec at capped η_self, dec at η_D. dec = mean over F of L₀ − L(θ + η u), positive = decrease; means over the 4 batches.

| state | arm | η_self | η_D | η_self/η_D | capped self / D | dec_self (capped) | dec_D |
|---|---|---|---|---|---|---|---|
| 150 | a09 | 0.0744 | 0.0089 | 8.4 | 4/4 / 0/4 | −0.02380 | +0.00249 |
| 150 | awa | 0.0575 | 0.0126 | 4.6 | 4/4 / 0/4 | −0.01149 | +0.00805 |
| 150 | b09 | 0.0745 | 0.0098 | 7.7 | 4/4 / 0/4 | −0.02187 | +0.00286 |
| 150 | bwb | 0.0577 | 0.0131 | 4.4 | 4/4 / 0/4 | −0.01079 | +0.00831 |
| 500 | a09 | 0.0667 | 0.0050 | 13.6 | 4/4 / 0/4 | −0.05092 | +0.00093 |
| 500 | awa | 0.0655 | 0.0051 | 13.2 | 4/4 / 0/4 | −0.04459 | +0.00101 |
| 500 | b09 | 0.0669 | 0.0051 | 13.5 | 4/4 / 0/4 | −0.05050 | +0.00095 |
| 500 | bwb | 0.0658 | 0.0051 | 13.1 | 4/4 / 0/4 | −0.04493 | +0.00101 |

- Transport pairs at η_D (b − a, same batch and F), positive at 4/4 batches in every pair: k = 150 bwb − awa +0.000250 (~3% of dec_a), b09 − a09 +0.000366 (~15%); k = 500 bwb − awa +0.000006 (~0.6%), b09 − a09 +0.000012 (~1.3%). Preliminary readouts (no SE).
- Per cell, the capped η_self step raises L_F in 31 of 32 batch-arm cells.

Run: `$SCRATCH/hn_logs/held/D6/test_etaD/` (script outside the repo, in the folder; imports `bench/d6_onestep.py`; commit not recorded). Scored: held. **Explained** for the scale (MISS-ROUTED: self-projection numerator → cap; D6 rev 4.7 adopts the ḡ_D numerator). The 64-batch transport readout with crossed SE is D6 rev 4.7/4.8.
