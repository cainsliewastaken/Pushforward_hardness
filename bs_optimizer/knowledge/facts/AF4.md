# AF4. Adam at equal training flops (828 steps) vs SOAP F1c: CE Adam lower by 0.0194 (3/3); MSE SOAP lower by 1.0396 (0/3), MSE preliminary
Area: adam

Adam $K_A=828$ steps (own linear decay over 828), published defaults, against SOAP's 600 steps (F1c, not rerun; betas (0.9, 0.95)). Flops: matrix products only, elementwise work excluded, SOAP rotations and eigenbasis refreshes included: Adam 3.714e11, SOAP 3.753e11, ratio 0.9897. Memory reported, not judged: Adam 2P; SOAP 2P plus per-matrix factors. 3 seeds; CE as F1c; **MSE preliminary**.
Rows: loss and Adam rate; values seeds 5 / 6 / 7 → mean.
- CE: 0.015 1.3593/1.3201/1.3442 → 1.3412; **0.02** 1.3396/1.3026/1.3252 → **1.3225**; 0.03 1.3715/1.3421/1.3473 → 1.3537. SOAP 0.025, 1.3419. Adam − SOAP **−0.0194 (se 0.0028)**, 3/3 Adam lower.
- MSE: 0.007 14.3306/12.6868/12.8874 → 13.3016; **0.01** 13.3604/11.1395/11.2451 → **11.9150**; 0.015 16.0930/14.2524/12.3295 → 14.2250. SOAP 0.015, 10.8754. Adam − SOAP **+1.0396 (se 0.4762)**, about 2.2 se, 0/3 Adam lower.
- Best Adam rate inside the three-rate range on both (CE: 0.015 +0.0187, se 0.0007; 0.03 +0.0312, se 0.0050; MSE: 0.007 +1.3866, se 0.2100; 0.015 +2.3100, se 0.6225; all 3/3).
- Predictions (A3 P3: CE SOAP lower by 0.01–0.05 at 2 SE; MSE undecided; from facts and judgement, not theory): CE missed; MSE missed.
Run: `$SCRATCH/hn_logs/bso_A3_eqflop_r2/` (cfd9594). **Open:** the difference on each loss and why its sign differs between CE and MSE (needs an active task).
Run labels in full: a3_eqflop_r2.
NOT-NEW: a3_eqflop | same numbers as a3_eqflop_r2; not traceable (rc=4, provenance changed), so it was rerun
- Scored (from `knowledge/inbox/merged/2026-12-07_1800_main_theory-merge-facts.md`, merged 2026-12-08) (theory ACCOUNTS (6), at commit bb998bf): A3 (AF3, AF4) scoring: 3 parts held, 2 parts missed; cause of the misses: weak [W] bases. These were per-flop and end-loss predictions, facts-based, outside the theory's scope (BEST_STEP §8 line 191; t6, 2026-11-29).

Records (contracts, submissions and runs this fact was taken from): `2026-12-07_1800_main_theory-merge-facts.md`
