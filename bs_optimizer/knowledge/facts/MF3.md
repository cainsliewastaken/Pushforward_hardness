# MF3. Muon with lr_M and aux Adam rate tuned jointly (3 seeds, 600 steps): CE lr_M 0.04, aux 0.16 → 1.1957; MSE lr_M 0.04, aux 0.08 → 2.5458; below SOAP and Adam per step
Area: muon

Supersedes MF1 as the tuned record. Label: published Muon (composite: Muon group + aux Adam group), unmodified; lr_M and aux rate tuned on this bench. Settings as MF1 (aux betas (0.8, 0.95), eps 1e-10 passed explicitly, overriding the class default; weight decay 0 in both groups); 600 steps linear decay; `run_muon`.
Protocol (contract `active/inbox/2026-11-30_P6-muon-rev7.1.md`): reproduction check; A: aux grid at lr_M 0.02, edge rule ×2 while best at top (≤ 3 extensions); B: lr_M ∈ {0.005, 0.01, 0.02, 0.04, 0.08} at A's aux; C: aux ×0.5 and ×2 at B's lr_M, settled if neither lower by > 2 paired SE (else A–C once more). Best = lowest seed-mean; a neighbour within 1 paired SE → preliminary. Cells already measured under P6 are cited, not rerun.
- Reproduction (runs P6_agrepro_ce, P6_agrepro_mse): CE (lr_M 0.02, aux 0.08, seed 5) 1.2187110137761483 and MSE (lr_M 0.02, aux 0.04, seed 5) 3.57410597304503 reproduced the cited cells exactly (difference 0).

Tables: rows are the rate varied; columns end/floor at seeds 5 / 6 / 7, mean, source (cited = earlier cell).

CE A, lr_M 0.02 (P6_auxgrid_ce): aux 0.01 1.4247/1.3728/1.4108 → 1.4028 (auxcheck); 0.02 1.3483/1.3099/1.3361 → 1.3314 (MF1); 0.04 1.2688/1.2490/1.2565 → 1.2581 (auxcheck); 0.08 1.2187/1.2029/1.2099 → 1.2105 (auxcheck); **0.16** 1.2085/1.1881/1.1992 → **1.1986** (new); 0.32 1.2435/1.2166/1.2242 → 1.2281 (new, one extension). Paired minus 0.16: 0.08 +0.0119 (se 0.0015); 0.32 +0.0295 (se 0.0029); 0.04 +0.0595; 0.02 +0.1328; 0.01 +0.2042 (all 3/3).
CE B, aux 0.16 (P6_lrgrid_ce): lr_M 0.005 1.2817/1.2504/1.2691 → 1.2671; 0.01 1.2464/1.2168/1.2310 → 1.2314; 0.02 → 1.1986 (cited A); **0.04** 1.2038/1.1899/1.1934 → **1.1957**; 0.08 1.2995/1.2783/1.2886 → 1.2888. Paired minus 0.04: 0.02 +0.0029 (se 0.0024, 2/3); 0.08 +0.0931 (se 0.0023, 3/3); 0.01 +0.0357 (se 0.0046, 3/3); 0.005 +0.0714 (se 0.0054, 3/3). No extension.
CE C, lr_M 0.04 (P6_settle_ce): aux 0.08 1.2330/1.2125/1.2177 → 1.2211 (+0.0254, se 0.0019, 0/3 lower); 0.32 1.2147/1.1970/1.2030 → 1.2049 (+0.0092, se 0.0011, 0/3 lower). Settled, round 1.
MSE A, lr_M 0.02 (P6_auxgrid_mse): aux 0.005 14.4098/12.7978/13.2247 → 13.4774 (auxcheck); 0.01 11.8415/10.2528/11.0598 → 11.0513 (MF1); 0.02 7.5977/6.2350/7.1706 → 7.0011 (auxcheck); 0.04 3.5741/3.4829/3.3557 → 3.4709 (auxcheck); **0.08** 2.6252/2.8039/2.5631 → **2.6641** (new); 0.16 3.1023/2.9485/2.8441 → 2.9650 (new, one extension). Paired minus 0.08: 0.04 +0.8068 (se 0.0782); 0.16 +0.3009 (se 0.0965); 0.02 +4.3371; 0.01 +8.3873; 0.005 +10.8134 (all 3/3).
MSE B, aux 0.08 (P6_lrgrid_mse): lr_M 0.005 4.3091/4.3507/4.0722 → 4.2440; 0.01 2.9726/3.1321/2.8936 → 2.9995; 0.02 → 2.6641 (cited A); **0.04** 2.6551/2.4973/2.4851 → **2.5458**; 0.08 9.0630/7.8053/3.2193 → 6.6959 (finite). Paired minus 0.04: 0.02 +0.1182 (se 0.0992, 2/3); 0.08 +4.1501 (se 1.7372, 3/3); 0.01 +0.4536 (se 0.0943, 3/3); 0.005 +1.6982 (se 0.0800, 3/3). No extension.
MSE C, lr_M 0.04 (P6_settle_mse): aux 0.04 4.0995/3.8140/3.9099 → 3.9411 (+1.3953, se 0.0397, 0/3 lower); 0.16 9.0777/7.9914/8.4122 → 8.4938 (+5.9480, se 0.2682, 0/3 lower). Settled, round 1.

- Labels: 3 seeds (5, 6, 7), 600 steps. Not preliminary under the 1-SE rule, but lr_M 0.04 vs 0.02 is barely resolved: +0.0029 (se 0.0024) CE, +0.1182 (se 0.0992) MSE, about 1.2 paired SE, 2/3 seeds each. The aux settle margins are wide (0/3 lower). 0 diverged, 0 replays, all finite.
- Tuned aux rates (CE 0.16, MSE 0.08) are 6.4× / 5.3× SOAP's tuned rates (F1c: 0.025, 0.015) and 8× Adam's (AF3: 0.02, 0.01).
- Flops: 3.116e11 per 600-step run at either pair (step 5.193e8, Newton–Schulz 6.636e7); ratio to SOAP (3.753e11) 0.8303. Adam (AF3) 2.718e11.
- Per step (600 steps each, not equal-flop; MF2 is equal-flop; per flop, not a ranking): CE Muon 1.1957 / SOAP F1c 1.3419 / Adam AF3 1.3748; MSE 2.5458 / 10.8754 / 16.2942. Muon minus SOAP: CE −0.1462 (se 0.0097, 3/3 Muon lower); MSE −8.3296 (se 0.8448, 3/3); beyond 2 paired SE.
- Scored (theory admin): P6_agrepro_ce held, P6_agrepro_mse held, P6_auxgrid_ce held, P6_auxgrid_mse missed, P6_lrgrid_ce missed, P6_lrgrid_mse missed, P6_settle_ce held, P6_settle_mse held (the 1.2-SE lr_M margin is below the contract's 2-SE precision; MF2's lr_M neighbours cover it). End losses are fact-based; the theory decides none.
- Proposer predictions: CE best aux 0.16 (45%) held; MSE extension beyond 0.08 (55%) missed; lr_M stays 0.02 (50%) missed on both; settles within one repeat (55%) held; 0 diverged at aux ≤ 0.08 (85%) held; settled CE 1.18–1.21 held; MSE 2–4 held, but not preliminary against the predicted "preliminary".

Run: `$SCRATCH/hn_logs/bso_P6_muon/{auxgrid,lrgrid,settle}_{ce,mse}/` (auxgrid_ce 4380677, auxgrid_mse d6bd4f7, lrgrid_{ce,mse} d5afca4, settle_{ce,mse} 5de925d). **Open:** why the aux rate dominates (R8) and why Muon's per-step end loss is below SOAP's (R9), requested in `active/inbox/`.

Records (contracts, submissions and runs this fact was taken from): `2026-11-30_P6-muon-rev7.1.md`
