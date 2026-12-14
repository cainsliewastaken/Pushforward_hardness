# F1b. Tuned rate at 3 seeds (superseded by F1c)
Area: soap

Same values as F1c's rows (F1c reruns and matches all 42 at 4 decimals); the 10 F1 values at seed 5 it repeated matched at 4 decimals. MSE 0.003, 0.1, 0.3 not rerun (seed-5 values in `bso_soap_mse.json`, F1 ᵈ). Tuned CE 0.025: beats 0.02 by 0.0063 (all three seeds; about 3 paired SE) and 0.03 by 0.0076 (all three; about 2 SE). Tuned MSE 0.015 (preliminary): beats 0.01 by 0.46 (all three; about 1.8 SE) and 0.02 by 0.96 (two of three; about 1.3 SE). Predictions met: CE best rate in [0.015, 0.03], mean 1.36 ± 0.03; MSE large spread, best in [0.01, 0.03], mean in [9, 13].
*Interpretation (open):* on MSE SOAP fails abruptly and seed-dependently above about 0.02 (runs jump to 1.6–5.9× their loss at the next rate down); seed 5's minimum at 0.03 is one such irregular run, not the trend. Fits F2's early steps far past the estimated edge; not explained.
Run: `$SCRATCH/hn_logs/bso_A1_sweep0/` (commit not recorded; predates `runq.sh`).
Run labels in full: bso_A1_sweep0/ce_s5, bso_A1_sweep0/ce_s6, bso_A1_sweep0/ce_s7, bso_A1_sweep0/mse_s5, bso_A1_sweep0/mse_s6, bso_A1_sweep0/mse_s7.
