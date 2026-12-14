# Tb.u2: theory note (scores)

DECISION: how Tb's full-size ray fractions on CE are read: more CG iterations, or the restricted-ray fraction removed from Tb's outcome (a)
QUOTE: bs_optimizer/theory/inbox/Tb.u2.md | is printed as a label (`over_loss_<x>_<N>`) and enters no rule

## The contract's PREDICT lines for q, copied unchanged (node/predict_score.py reads this note; q needs mse64, not run yet)
PREDICT: tb_u2_read | q_mu_64 | 0.001 0.1 | Tb.u2 P1
PREDICT: tb_u2_read | q_a_64 | 0.001 0.1 | Tb.u2 P1

## tb_u2_ce64 (dispatcher fork of the theory expert, job 20261214-054956_Tb.u2_score_judgement_2b24)
Contract `bs_optimizer/theory/inbox/Tb.u2.md` (md5 5167eedb). Run: done.txt L265, exit 0; log `$SCRATCH/hn_logs/node/tb_u2_ce64.log`; check_i at most 5.4e-15, check_ii at most 1.8e-15, checks_failed 0 (L40). P1 (q) is not measured by this run. The h lines of P2 are not copied above: the CE solve alone fixes them, so they are scored here. h is read at k = 250, as `bench/tb_u2_ritz.py` read does.

SCORED: tb_u2_ce64 P2 mu | h >= 10 and Hc converged (55 %) | h = 1.047 (k = 1000: 1.68); Hc change 64 to 250 = 0.468; L15, L27, L29 | missed | C2 row: h <= 3 and Hc unconverged, "not H (the CE state's Psi)"
SCORED: tb_u2_ce64 P2 a | h >= 10 and Hc converged (55 %) | h = 8.64 (k = 1000: 20.5); Hc change 64 to 250 = 0.067; L22, L34, L36 | missed | C2 row "mixed" at k = 250; the reading depends on k
SCORED: tb_u2_ce64 P3 | CE Delta changes by more than 20 % from 500 to 1000 iterations in both groups, decision (ii) (55 %) | change 0.114 (mu), 0.071 (a); L16-L17, L23-L24 | missed | C3 rule gives decision (i), smallest saved k within 20 % of Delta_1000 is 500 in both groups (a at k = 250: 0.209)
SCORED: tb_u2_ce64 P4 | check (i) holds | max relative 5.4e-15 against 1e-6; L22 | held | exact identity up to rounding

Limits: 1 seed, one state (150), N = 64, preliminary; block-restricted order-1 stand-ins. C3 is a 20 % change between two saved iterates. It is not a bound on the converged value: Delta still rises from 500 to 1000 and theta_min still falls. rho50 of arm H also still moves with k (L15-L17, L22-L24). No statement of THEORY.md is contradicted.

## tb_u2_mse64 (dispatcher fork of the theory expert, job 20261214-064800_Tb.u2_score_judgement_6fff)
Contract as above (md5 5167eedb). Run: exit 0 (`$SCRATCH/hn_logs/node/tb_u2_mse64.done`), log `$SCRATCH/hn_logs/node/tb_u2_mse64.log`; check_i at most 1.7e-15, check_ii at most 1.3e-15, checks_failed 0 (L26). q = rho50(CE,H) / rho50(MSE) at k = 250, as `bench/tb_u2_ritz.py` read does; CE values from L15, L22 of the tb_u2_ce64 log. The read mode itself needs all four solves (the 1024 pair is not scored here), so q is computed from the two saved results.json.

SCORED: tb_u2_mse64 P1 mu | q_mu_64 in [0.001, 0.1] (75 % for q <= 0.1 in both groups) | q = 0.00832 (rho50 2.825e-05 CE / 3.395e-03 MSE; k = 1000: 0.0024); L15 | held | C1: tail supported; CE unconverged biases q upward, so the support holds
SCORED: tb_u2_mse64 P1 a | q_a_64 in [0.001, 0.1] (same P1) | q = 0.0159 (5.924e-05 / 3.729e-03; k = 1000: 0.0065); L22 | held | C1: tail supported
SCORED: tb_u2_mse64 P4 | check (i) holds | max relative 1.7e-15 against 1e-6 | held | exact identity up to rounding

C1 at N = 64: "tail supported" in both groups. MSE Delta changes by 0.12 % (mu) and 0.015 % (a) from k = 500 to 1000, and Delta_250 is below loss_D 10.98 (L11, L15, L22). Limits: 1 seed, one state (150), N = 64, preliminary. No statement of THEORY.md is contradicted.

## tb_u2_ce1024 (dispatcher fork of the theory expert, job 20261214-082603_Tb.u2_score_judgement_e534)
Contract as above (md5 5167eedb). Run: done.txt exit 0, git b0ae430e; log `$SCRATCH/hn_logs/node/tb_u2_ce1024.log` (md5 87a8fe1f), results.json md5 31b413cf; check_i at most 2.1e-15, checks_failed 0 (L32). The only contract prediction this solve decides is P4. P1 (q) needs the MSE solve at the same N, and the PREDICT lines of P1 and P2 are at N = 64; P3 is at N = 64.

SCORED: tb_u2_ce1024 P4 | check (i) holds | max relative 2.1e-15 against 1e-6; L15 | held | exact identity up to rounding

Readings with no prediction (not scored), k = 250: h = rho50(CE,Hc)/rho50(CE,H) = 1.02 (mu), 20.2 (a); Hc change 64 to 250 = 0.348 (mu), 0.023 (a); L15, L20, L25, L30. So at N = 1024 the C2 rows read "not H" for mu and "H is the cause" for a (at N = 64: "not H" and "mixed"). Arm H change 64 to 250 = 0.381 (mu), 0.350 (a), so CE is unconverged at full size too; Delta_250 = 0.792 (mu), 1.057 (a) is below loss_D 2.853 (L11, L15, L20). Limits: 1 seed, one state (150), preliminary; block-restricted order-1 stand-ins; C2 enters no branch of the decision. No statement of THEORY.md is contradicted.

## tb_u2_mse1024 (dispatcher fork of the theory expert, job 20261214-120508_Tb.u2_score_judgement_a7a1)
Contract as above (md5 5167eedb). Run: done.txt L317, exit 0; log `$SCRATCH/hn_logs/node/tb_u2_mse1024.log` (md5 a1c1081e), results.json md5 6699f318; check_i at most 1.1e-15, checks_failed 0 (L22). The only contract prediction this solve decides by itself is P4; P1 and P2 are at N = 64.

SCORED: tb_u2_mse1024 P4 | check (i) holds | max relative 1.1e-15 against 1e-6; L20 | held | exact identity up to rounding

Readings with no prediction (not scored), k = 250, computed from the saved results.json of tb_u2_ce1024 and this run as `bench/tb_u2_ritz.py` read does: q = rho50(CE,H)/rho50(MSE) = 0.00473 (mu), 0.00379 (a), so C1 at N = 1024 reads "tail supported" in both groups, as at N = 64. MSE Delta changes from k = 64 to 250 by 0.050 (mu), 0.057 (a), and Delta_250 = 3.81, 2.96 is below loss_D 10.99 (L11, L15, L20); rho50 and theta_min still move from 128 to 250, and no k = 500 exists at this size. `tb_u2_ritz.py read` itself has not run (no tb_u2_read row in done.txt), so the tb_u2_read PREDICT lines and C3's printed outcome stay with that run. Limits: 1 seed, one state per loss (150), preliminary; block-restricted order-1 stand-ins; C1 compares (loss, trajectory) pairs. No statement of THEORY.md is contradicted.
