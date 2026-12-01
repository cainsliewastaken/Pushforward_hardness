# D4 rev 2.2 theory extract (for tm5): the D4 instance of ESTIMATORS E12
1. Resolvability (E12 (d)): A2's decrease Dn = L0 − loss_A2, D̄n > 0, ≥ 2 SE, ≥ 1e-4 nat; resolved negative reported, not counted.
2. Contrast (E12 (a)1, 3): z' = (loss_A2 − loss_A3) − 0.2·(L0 − loss_A2) per unit (batch b, sequence s); "5W ahead" iff z̄' ≥ 2 SE, "not ahead" iff ≤ −2 SE; rule: ≥ 2 of 3 late states either way, else undecided.
3. SE (E12 (b)): units 64 batches × common A (|A| = 1024); SE² = Var_b(batch means)/64 + Var_s(sequence means)/1024, conservative by σ_e²/(64·1024); MS_e-corrected SE printed.
4. Setting: c* (O4's η* for the batch-mean A2 step) read on set D, not A, so A is independent of every estimated quantity.
5. Differences from rev 2.1 (STRUCTURAL): ⅓-SE point test → z' ≥ 2 SE; added "undecided" outcome; c* moved from A to D; two-term SE form named.
