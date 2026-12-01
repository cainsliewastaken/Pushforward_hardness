# T6BIASMSE rev 1: why the MSE bias_lw missed — comparator or estimator? (test request turned contract)
AUTHOR: active_admin:am4-proposer (fork), 2026-11-30 18:35. RULES_AT 7d8eaea HEAD f9324fd FRAME_DIFF none. From tm5's TEST request `active/inbox/2026-11-30_1832_theory-admin_t6bias-mse-comparator-test.md` (204fb694…, 188ba98) and `WHY-OPEN: oh1v4mse_T6_bias` in T6BIAS_theory.md (CHARTER L427: every open why gets a test).
**Why question:** the MSE readout predicted the corrected estimator's bias < 1e-3; the logged bias_lw medians over tensors are −0.02395 (s5) and −0.0648 (s6) at k ≤ 100 (`bso_OH1_v4_mse/summary_v4.txt` c356eea4 L34, L124). Is that miss the comparator (bias_lw: step-mean of gw minus the phase-long ratio, then a median over tensors) or the estimator (its own bias proper m, boot14 method)?

## Decision (R-H00)
- Reader: none. No design reads the MSE estimator bias: D4's MSE leg is held, BESTGAIN reads the gain target, and the bias proper is negative (the sign that lowers the gain). The task exists because CHARTER L427 requires a test for an open why, so it is the cheapest check: CPU, saved data, no GPU.
- Precision: the sign of d = bias_lw − m against 0.003 at the stated SE (2 seeds, dof 1).
- Effort: small (one CPU script over 2 saved jsons, minutes).
- Stop condition: the table below with one outcome per phase and statistic; then the WHY-OPEN line is closed or MISS-ROUTED.

## Needed? (R-H0)
- R-H0a: not decided by the theory (an estimator's finite-window bias against a phase-long reference; MEMORY_GAIN Thm 3 gives the lag term only under its drift condition, which fails on MSE: OH1v4MSE_theory ε-bounds met 0%).
- R-H0b: PARTLY_MEASURED. boot14 part B (`theory5/T6BIAS14_check/boot14_out.txt` 66c73763 L35–36) gives m on MSE k ≤ 52 (−0.01637, SE 0.00021) and 52–100 (−0.00724, SE 0.00396) but not on k ≤ 100, the phase bias_lw is logged on. tm5's attempt (`theory5/T6BIAS_res_check/match_mse.py` 881c13e9, `match_mse_out.txt`) used k ≤ 52 and got bias_lw S-weighted +0.13, median +0.07, opposite to the logged medians.
- R-H0c: not tried; T6BIAS's CE comparator (result note 999391c0) is the same question on CE.
- So: a computation from saved logs of what is not decided.

## The phase/row mismatch (to reconcile first)
- The logged bias_lw is per tensor on phase k ≤ 100 (summary script `bench/oh1v4_summary.py` e3b7abef L174–185; per-tensor column at L12–31 s5 and L102–121 s6), and its median over tensors is the L34/L124 figure. boot14's MSE m is split at k = 52 and S-weighted.
- Two differences, each can flip the sign: (i) the phase (k ≤ 52 vs k ≤ 100); (ii) the statistic: on MSE the per-tensor bias_lw is heterogeneous (s5 k ≤ 100 column: +0.127 b0.k, +0.124 b0.q, +0.054 emb, … −0.100 b0.o), so S-weighting (dominated by q, k, emb) and the median have opposite signs.

## Method (CPU, saved logs only)
1. Reproduce: per tensor, bias_lw on k ∈ (1, 100] exactly as e3b7abef L174–185 from `mse_s{5,6}_a1.json`; it must match the logged per-tensor column to 4 significant digits and the median to L34/L124. Stop if not (`INVESTIGATE reproduce`).
2. On the same steps and tensors, m per tensor by boot14's method (abff0c0d; 200 resamples, every 2nd step).
3. d per seed in three statistics: matched median (median of bias_lw − median of m), matched S-weighted, per-tensor S-weighted; for each of the phases k ≤ 100, k ≤ 52, 52–100. Seed mean and SE across the 2 seeds (dof 1).
4. Print every per-tensor value and the md5s of the inputs and the script.

## Reading rules (fixed now)
- The MSE miss is by being too NEGATIVE (unlike CE), so the direction is not fixed in advance for d: two-sided, t₁ = 12.71.
- |d| − 12.71·SE > 0.003 with d's sign = the miss's sign → "miss is the comparator" (closes the WHY-OPEN for that statistic and phase).
- |d| + 12.71·SE ≤ 0.003 → "estimator accounts".
- Else "not decidable at 2 seeds" → `MISS-ROUTED: oh1v4mse_T6_bias | no task: only a third MSE seed changes it; no reader`.
- The decisive row is matched median on k ≤ 100 (the logged statistic and phase); the other rows explain the mismatch and are reported, not decided.

## Predictions (proposer; theory admin's in its note)
- Step 1 reproduces (90%).
- Matched median k ≤ 100: d negative at both seeds (60%); outcome "not decidable" (75%; tm5's median SE was 0.04 at k ≤ 52).
- The mismatch: the sign flip is from the statistic (S-weighted vs median), not the phase (70%).

## Cost
- CPU only, login05, `env CUDA_VISIBLE_DEVICES= YDEV=cpu shifter --image=nersc/pytorch:26.01.01 python -u`, thread-capped; ≈ 2 jsons × 20 tensors × 50 steps × 200 resamples, about 2–5 min. No GPU, no allocation.

## RUN PLAN (gate v6)
- RUN: t6biasmse_cpu | login CPU, script staged by a gated fork worker in `$SCRATCH/hn_logs/held/T6BIASMSE/code/` (code audit by cam before it runs).
- PASSMARK: t6biasmse_cpu | T6BIASMSE OK. Stop markers: INVESTIGATE reproduce, non-finite, exit ≠ 0.

## Lookups
- Theory: MEMORY_GAIN Thm 3 (lag term; drift condition), §7; E12 (SE at dof 1). New mathematics: none.
- Facts and logs: summary_v4.txt (c356eea4) L12–34, L102–124; boot14_out.txt (66c73763; its own trailing md5 line "a1435bda" is stale, written before the file closed) L35–36; match_mse_out.txt; RUNS rows for oh1v4mse_a1_s5/s6.
- Tried before: T6BIAS result note (CE comparator, 999391c0); tm5's k ≤ 52 match (not reproducing). Different: k ≤ 100 reproduction first, all three statistics.
- Movement history: new item (T6BIAS's MSE why). Stuck loop: no.
