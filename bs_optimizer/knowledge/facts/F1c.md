# F1c. Tuned rate at 3 seeds: CE 0.025 (mean 1.3419), MSE 0.015 (mean 10.8754, preliminary); MSE fails abruptly and seed-dependently above about 0.02
Area: soap

Published SOAP, 600 steps, end loss ÷ floor (mean of last 3 held-out evaluations); derived numbers from `sweep_summary.py`. Seeds 5, 6, 7; a seed changes the student start, teacher, batch stream and held-out set. Supersedes F1b and the F1 cells it reruns (A1 stage 0b, 2026-11-28).
**CE** (floors 1.8415, 1.7430, 1.8213). Rows: rate; columns: seed, mean.

| Rate | seed 5 | seed 6 | seed 7 | mean |
|---|---|---|---|---|
| 0.01 | 1.4157 | 1.3749 | 1.4048 | 1.3985 |
| 0.015 | 1.3811 | 1.3406 | 1.3678 | 1.3632 |
| 0.02 | 1.3642 | 1.3275 | 1.3530 | 1.3482 |
| **0.025** | 1.3604 | 1.3168 | 1.3486 | **1.3419** |
| 0.03 | 1.3680 | 1.3181 | 1.3625 | 1.3495 |
| 0.04 | 1.4699 | 1.4275 | 1.4582 | 1.4519 |

Paired other − tuned, mean (SE), every seed favouring 0.025: 0.01 +0.0565 (0.0008); 0.015 +0.0212 (0.0014); 0.02 +0.0063 (0.0022); 0.03 +0.0076 (0.0036); 0.04 +0.1100 (0.0004).
**MSE** (floor 1.28). Rows: rate; columns: seed, mean.

| Rate | seed 5 | seed 6 | seed 7 | mean |
|---|---|---|---|---|
| 0.003 | 18.4580 | 15.3589 | 16.9054 | 16.9074 |
| 0.005 | 14.1468 | 11.7496 | 13.0576 | 12.9847 |
| 0.01 | 12.3372 | 10.1775 | 11.4816 | 11.3321 |
| **0.015** | 12.3312 | 9.2698 | 11.0251 | **10.8754** |
| 0.02 | 14.5319 | 8.9789 | 12.0001 | 11.8370 |
| 0.025 | 23.2068 | 8.7015 | 27.1079 | 19.6721 |
| 0.03 | 10.9529 | 25.5671 | 36.9928 | 24.5043 |
| 0.04 | 11.1451 | 23.8333 | 53.8144 | 29.5976 |
| 0.05 | 65.3068 | 18.2686 | 47.3712 | 43.6489 |
| 0.1 | 61.3461 | 75.2296 | 83.8191 | 73.4649 |
| 0.3 | 92.7876 | 62.9485 | 90.2779 | 82.0047 |

Paired neighbour − tuned: 0.01 +0.4567 (SE 0.2603), all three seeds; 0.02 +0.9616 (SE 0.7193), two of three.
- Rounded for summaries: CE 1.3419; MSE means 10.88 (0.015), 19.67 (0.025), 43.65 (0.05); seed values 14.53, 8.98, 12.00 at 0.02; 8.70, 27.11 at 0.025; 25.57 at 0.03. Above about 0.02, single MSE runs jump to 1.6–5.9× their loss at the next lower rate (seed 5: 11.15 at 0.04, 65.31 at 0.05).
- Reproduction: 42 match, 0 mismatch with F1b at 4 decimals; seed 5 at 0.003, 0.1, 0.3 matches `bso_soap_mse.json` (18.4580, 61.3461, 92.7876). OH1 v2's published-SOAP arms reproduce F1c at 4 decimals: CE 0.025 1.3604 / 1.3168 / 1.3486 (`bso_OH1_v2_ce`, `bso_OH1_v2_ce_s6_r3`, `bso_OH1_v2_ce_s7_r3`), MSE 0.015 12.3312 / 9.2698 / 11.0251 (`bso_OH1_v2_mse_s{5,6,7}`). Consistent with deterministic runs, not proof.
- Predictions (from facts and judgement, not theory; BEST_STEP says nothing on end loss), all met: repeated values match, tuned rates unchanged; MSE 0.003 seeds 6, 7 "about 15.3 and 16.9" → 15.3589, 16.9054; MSE 0.1, 0.3 seeds 6, 7 "about 50–90" → 62.9485–90.2779 (top 0.3 above the range).
- In time (F14): failing MSE runs stall on the early plateau, no upward held-out moves in steps 10–150; failure not monotone in rate at seeds 5, 6.
Saved: seven F1c run files, incl. `mse_s{5,6,7}.json` (field `hl`: held-out trajectory every 10 steps, read by F14); A3 checked them unchanged after the OH1 v2 reproductions. F16, F17, F21, F22 replay F1c's trajectory as reference.
Run: `$SCRATCH/hn_logs/bso_A1_sweep0b/` (e4910df). **Open** (task A2): MSE failure above about 0.02.
Run labels in full: A1_sweep0b.

Records (contracts, submissions and runs this fact was taken from): `2026-11-28_1920_worker_A1-stage1a-result.md`
