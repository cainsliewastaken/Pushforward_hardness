# MF1. Muon lr_M sweep at fixed aux Adam rate (3 seeds, 600 steps): best lr_M 0.02 on both losses; not a tuned Muon (superseded by MF3)
Area: muon

Settings: momentum 0.95, Nesterov, ns_steps 5, weight decay 0 (Muon group); aux Adam betas (0.8, 0.95), eps 1e-10 (P6 contract rev 6.1), aux rate fixed, not swept: CE 0.02, MSE 0.01. Linear decay over 600 steps; harness `bench/bso.py` `run_muon` (start, batches, held-out set, end ÷ floor as F1c). 3 seeds (5, 6, 7). MF1's cells stay as measured; MF3 cites them.
**Not tuned:** the aux rate moves the end loss far more than lr_M. Aux check at lr_M 0.02 (runs P6_aux_ce, P6_aux_mse; `$SCRATCH/hn_logs/bso_P6_muon/auxcheck_{ce,mse}/`): CE 1.4028 / 1.2581 / 1.2105 at aux 0.01 / 0.04 / 0.08; MSE 13.4774 / 7.0011 / 3.4709 at aux 0.005 / 0.02 / 0.04; best at the top of both ranges. The lr_M tables hold only at aux 0.02 (CE), 0.01 (MSE); no number here is a reference point.

Rows: lr_M; columns: end ÷ floor at seeds 5 / 6 / 7, mean; then paired difference to lr_M 0.02 (se), seeds favouring 0.02.

| lr_M | CE s5/s6/s7 | CE mean | CE − 0.02 (se), fav. | MSE s5/s6/s7 | MSE mean | MSE − 0.02 (se), fav. |
|---|---|---|---|---|---|---|
| 0.005 | 1.3783/1.3301/1.3642 | 1.3575 | +0.0261 (0.0030) 3/3 | 13.9227/11.9046/13.3183 | 13.0485 | +1.9972 (0.1801) 3/3 |
| 0.01 | 1.3556/1.3130/1.3431 | 1.3372 | +0.0058 (0.0013) 3/3 | 12.6114/10.5519/11.9995 | 11.7209 | +0.6696 (0.1916) 3/3 |
| **0.02** | 1.3483/1.3099/1.3361 | **1.3314** | – | 11.8415/10.2528/11.0598 | **11.0513** | – |
| 0.04 | 1.3662/1.3247/1.3520 | 1.3476 | +0.0162 (0.0009) 3/3 | 11.9527/10.3735/10.9820 | 11.1027 | +0.0514 (0.0647) 2/3 |
| 0.08 | 1.4568/1.4056/1.4452 | 1.4359 | +0.1044 (0.0044) 3/3 | 12.3679/18.9523/11.6126 | 14.3109 | +3.2596 (2.7200) 3/3 |

- CE best 0.02 inside the range. **MSE best 0.02 preliminary** (upper neighbour within one paired SE). 0 diverged, 0 replays.
- Flops: 3.116e11 per 600-step run; Muon step 5.193e8, of which Newton–Schulz 6.636e7; ratio to SOAP (F1c, 3.753e11) 0.8303.
- Side by side (per flop, not a ranking, not equal-flop): CE Muon 1.3314 / SOAP F1c 1.3419 / Adam AF4 (828 steps, 3.714e11) 1.3225; MSE (preliminary) 11.0513 / 10.8754 / 11.9150.
- Muon minus SOAP per step: CE −0.0105 (se 0.0018, 3/3 Muon lower), beyond 2 paired SE, unexplained (needs an active task); MSE +0.1760 (se 0.4310, 1/3), within 2 paired SE.

Run: `$SCRATCH/hn_logs/bso_P6_muon/sweep_{ce,mse}/` (6166b2f) (runs P6_sweep_ce, P6_sweep_mse). Scored: held (both sweeps). **Open.**

Records (contracts, submissions and runs this fact was taken from): `2026-11-30_1215_knowledge-admin_MF1-draft.md`, `2026-11-30_P6-muon-rev6.1.md`

COVER-CHECKED: P6_aux_ce | bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split-rev2.2.md | covers: the per-step part, which parameter group carries Muon's one-step decrease at MF3's pair (run as `tb_ce`: the per-step test failed, DF70; Tb closed without k = 300) | uncovered: why the tuned aux rate sits where it does, per step and in the 600-step end loss (R8) | REQUESTED: active/inbox/2026-11-30_1303_knowledge-admin-km_R-S2-requests.md
COVER-CHECKED: P6_aux_mse | bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split-rev2.2.md | covers: the per-step part, which parameter group carries Muon's one-step decrease at MF3's pair (run as `tb_mse`: the per-step test passed, DF71) | uncovered: why the 600-step end loss depends on the auxiliary rate far more than on lr_M (R8's end-loss part) | REQUESTED: active/inbox/2026-11-30_1303_knowledge-admin-km_R-S2-requests.md
