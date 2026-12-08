# MF2. Muon at MF3's pairs, equal training flops (723 steps): below SOAP (F1c) and Adam (AF4) on both losses, 3 seeds, preliminary
Area: muon

Muon (as MF3) at CE lr_M 0.04, aux 0.16 and MSE lr_M 0.04, aux 0.08, plus lr_M neighbours 0.02 and 0.08, for $K_M=723$ steps with its own linear decay. $K_M$ = 3.753e11 (SOAP F1c) ÷ 5.193e8 (Muon step; Newton–Schulz 6.636e7) = 722.7 → 723. Last held-out evaluation at step 720, logged training flops 3.739e11: ratio 0.9963 to SOAP (F1c, 600 steps, 3.753e11), 1.0067 to Adam (AF4, $K_A$ 828, 3.714e11; its summary counts 820 steps). End/floor as F1c (mean of last 3 held-out evaluations). 3 seeds (5, 6, 7), bench yardstick_seq.

Rows: lr_M; values end/floor at seeds 5 / 6 / 7 → mean.
- CE (aux 0.16): 0.02 1.1766/1.1643/1.1694 → 1.1701 (summary's best, lower end, no extension below); **0.04 (pair)** 1.1765/1.1696/1.1657 → **1.1706**; 0.08 1.2837/1.2672/1.2756 → 1.2755. Minus 0.02: 0.04 +0.0005 (se 0.0026, 1/3 favouring 0.02); 0.08 +0.1054 (se 0.0013, 3/3). **CE preliminary** (neighbours tie; no edge rule in MF2).
- MSE (aux 0.08): 0.02 2.2848/2.5405/2.2337 → 2.3530; **0.04 (pair, best, inside)** 2.2922/2.1302/2.1574 → **2.1933**; 0.08 8.9072/7.7125/2.9925 → 6.5374. Minus 0.04: 0.02 +0.1597 (se 0.1276, 2/3 favouring 0.04), 1.25 paired SE, below 2-SE precision; 0.08 +4.3441 (se 1.7797, 3/3), seed-dependent. **MSE preliminary.**

Equal flops, paired by seed (per flop, not a ranking): rows loss; columns Muon (723 steps, 3.739e11), SOAP (F1c, 600, 3.753e11), Adam (AF4, 828, 3.714e11), Muon − SOAP, Muon − Adam.

| Loss | Muon | SOAP | Adam | Muon − SOAP | Muon − Adam |
|---|---|---|---|---|---|
| CE | 1.1706 | 1.3419 | 1.3225 | −0.1713 (se 0.0121, 3/3 Muon lower) | −0.1519 (se 0.0095, 3/3) |
| MSE (preliminary) | 2.1933 | 10.8754 | 11.9150 | −8.6821 (se 0.8421, 3/3) | −9.7217 (se 0.6736, 3/3) |

- Per seed (5 / 6 / 7): CE − SOAP −0.1839 / −0.1472 / −0.1829, − Adam −0.1631 / −0.1330 / −0.1595; MSE − SOAP −10.0390 / −7.1396 / −8.8677, − Adam −11.0682 / −9.0093 / −9.0877 (matches the theory admin's recomputation).
- At CE lr_M 0.02: − SOAP −0.1718 (se 0.0098, 3/3); − Adam −0.1524 (se 0.0073, 3/3).
- All differences beyond 2 paired SE. 0 diverged, 0 replays, all finite. End losses are measurements, not theory results.
- Scored (P6_mf2_ce / P6_mf2_mse): flop computation (3.754e11 per MF2 run, K_M 723) held; no end-loss prediction was in force (R-H8 lapse, MISS-ROUTED, no task).

Run: `$SCRATCH/hn_logs/bso_P6_muon/eqflop_{ce,mse}/` (2ca2d75). **Open:** why below SOAP and Adam requested (R9, `active/inbox/2026-11-30_1445_knowledge-admin-km2_R-S2-request-R9.md`); aux dominance R8; MSE lr_M × aux interaction R11.

Records (contracts, submissions and runs this fact was taken from): `2026-11-30_1445_knowledge-admin-km2_R-S2-request-R9.md`, `2026-11-30_P6-muon-rev7.1.md`
