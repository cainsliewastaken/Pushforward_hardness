# T6BIASMSE result: the MSE bias_lw miss on the logged runs, k ≤ 100 (CPU, saved logs)
AUTHOR: active_admin:am4-proposer (fork), 2026-11-30 18:44. RULES_AT 7d8eaea, HEAD e9b147d. Ends T6BIASMSE; replaces rev 1.1 (18e08bbc).
**Why question:** on the two logged MSE runs the readout predicted the corrected estimator's bias < 1e-3, but the logged bias_lw medians at k ≤ 100 are −0.02395 (s5) and −0.0648 (s6) (`bso_OH1_v4_mse/summary_v4.txt` c356eea4 L34, L124). Is the miss the comparator (bias_lw) or the estimator (its own bias m)?
DECISION: Reader: none. The test closes or routes the open why oh1v4mse_T6_bias for the two logged MSE runs (CHARTER L427); no design reads the MSE estimator bias (D4's MSE leg is held, BESTGAIN reads the gain target).

## What changed from rev 1.1
- Rev 1.1's per-seed block-bootstrap rule is withdrawn as infeasible: the k ≤ 100 phase has 99 steps while T* is infinite early and up to 224 / 537 (phase medians), so no block ≥ T* fits and every seed reads "not decidable" before any run (active F-N1 3a61c8f; theory S2 eb19b34; closed S2 on 18e08bbc).
- Done instead (closed's fix (a)): tm5's matched comparator (`theory5/T6BIAS_res_check/match_mse.py` 881c13e9) rerun on k ∈ (1, 100], decided across the 2 seeds at dof 1, two-sided t₁ = 12.71, against the 0.003 floor.

## Method (CPU, login05, seconds)
- Script: `$SCRATCH/hn_logs/held/T6BIASMSE/check_k100/match_mse_k100.py` (md5 a6f287646c1030c7c8706e93b7a56838) = tm5's script with the hard-coded phase bound 52 (its L18, L25) replaced by `KMAX` (default 100); no other change (diff: `check_k100/match_mse.diff`, md5 cfbc0ad2).
- Inputs: `bso_OH1_v4_mse/mse_s5_a1.json` (a0bf2041cd0c170d2de88d482634c52c, RUNS L387) and `mse_s6_a1.json` (18d2a1a16840bfcb454a011b365f0909, RUNS L388).
- Command: `env CUDA_VISIBLE_DEVICES= YDEV=cpu OMP_NUM_THREADS=4 KMAX=<100|52> shifter --image=nersc/pytorch:26.01.01 python -u match_mse_k100.py`; outputs `out_k100.txt` (0b3e080bc13a31e15ce683832ab53b61), `out_k52.txt` (9846b8a3c436917cf6f75a1a42acd537). Both exit 0.
- Cross-check: KMAX=52 reproduces tm5's `match_mse_out.txt` (53a3a2bf) L1–4 to every printed digit.
- Reproduction of the logged statistic: this script's bias_lw (step-mean gw minus the phase-long ratio, median over 20 tensors) gives −0.02335 (s5) and −0.0505 (s6) against the logged −0.02395 and −0.0648. s5 agrees to 2.5%; s6 does not (22% smaller in size). The script's definition is not the summary script's exactly (`bench/oh1v4_summary.py` e3b7abef L174–185); the s6 gap is unexplained here and is labelled, not used to decide.

## Result (k ≤ 100; d = bias_lw − m; 2 seeds, logged runs, preliminary, single problem (yardstick_seq MSE))
| statistic | d s5 | d s6 | mean | SE (dof 1) | mean − 12.71·SE (two-sided, vs 0.003) |
|---|---|---|---|---|---|
| matched median (decisive) | −0.0171 | −0.04327 | −0.03019 | 0.01308 | |d| margin −0.196: not resolved |
| matched S-weighted | +0.00722 | −0.01589 | −0.00433 | 0.01155 | not resolved; seeds disagree in sign |
| as the note (median vs S-wtd) | −0.01296 | −0.0365 | −0.02473 | 0.01177 | not resolved |
- Bias proper m (median over tensors): −0.00624 (s5), −0.00724 (s6), SE 0.00050: small against bias_lw (−0.02335, −0.0505).
- k ≤ 52 for comparison (tm5's, reproduced): matched S-weighted d +0.13075 (SE 0.00226), resolved two-sided (margin +0.102), opposite sign to the miss; matched median +0.07446 (SE 0.03954), not resolved.
- Reading: the k ≤ 52 resolved opposite-sign S-weighted reading does not persist over the logged phase k ≤ 100 (there the seeds disagree in sign). The decisive matched median is negative at both seeds (the comparator direction) but not resolved at dof 1. Descriptive only (not decided): m is 15–27% of bias_lw's size on these runs.

## Routing (rev 1.1's branches applied to the decisive row)
MISS-ROUTED: oh1v4mse_T6_bias | no task: matched median d at k ≤ 100 is −0.0171 (s5) / −0.0433 (s6), mean −0.0302, SE 0.0131 at dof 1, not resolved two-sided against 0.003; the per-run bootstrap cannot run (99-step phase, T* ≥ 224); the k ≤ 52 S-weighted reading (+0.131, resolved, opposite sign) does not persist at k ≤ 100 (seeds disagree); no reader (D4's MSE leg held; BESTGAIN reads the gain target); revive if a design reads the MSE estimator bias, or a third MSE seed of the logged arm-1 run exists (then rerun this script at KMAX=100, which then has dof 2).
- The k ≤ 52 opposite-sign reading is sent to the theory admin as a resolved sub-phase observation (early phase only; bears on MEMORY_GAIN Thm 3's lag term on MSE); no task opened by this note.
- Open, labelled: the s6 bias_lw reproduction gap (−0.0505 vs logged −0.0648).

## Lookups
- Theory: MEMORY_GAIN Thm 3 (lag term; drift condition fails on MSE). New mathematics: none.
- Facts and logs: summary_v4.txt (c356eea4) L34, L124; match_mse_out.txt (53a3a2bf) L1–4; boot14_out.txt (66c73763) L35–36; RUNS L387/388.
- Tried before: T6BIASMSE rev 1, 1.1 (withdrawn rules); T6BIAS result note (CE). Movement history: new item. Stuck loop: no (each revision changed the test; this one computes).
