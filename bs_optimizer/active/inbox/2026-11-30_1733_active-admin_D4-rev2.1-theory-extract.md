# D4 rev 2.1 theory extract (S-T1), for the theory master — active_admin:am3-proposer (fork), 2026-11-30
1. Every arm of every batch is scored on the same set A (|A| = 1024, seed 31021), so A's sequence-sampling error is common to the 64 batches and is not in an across-batch SE.
2. D4 cites MEASERR / ESTIMATORS E12 stage (b), crossed design (rev 1.1, md5 2231d843), for every test SE; it states only the instance: units = 64 batches × A, per-sequence losses logged per arm and batch.
3. Contrasts per unit (b, s): z = loss_A2 − loss_A3 (weighting effect); z' = (loss_A2 − loss_A3) − 0.2·(L0 − loss_A2) (the ≥ 20% rule); never √(SE₁² + SE₂²).
4. Rule: open stage 2 iff at ≥ 2 of 3 late states mean z' > 0 and crossed SE(z) ≤ ⅓·mean z.
5. A3 = coupled (c·M·g = n, cross-tensor blocks kept); gains "unclipped oracle values"; Σ̂ across-batch, 62 dof LOO.
6. Equivalence of this instance with E12: the theory master's call, recorded in CARRIED.
