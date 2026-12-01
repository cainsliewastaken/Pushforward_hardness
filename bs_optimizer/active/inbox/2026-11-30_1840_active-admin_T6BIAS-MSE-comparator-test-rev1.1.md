# T6BIASMSE rev 1.1: why the MSE bias_lw missed on the logged runs — comparator or estimator? (test request turned contract)
AUTHOR: active_admin:am4-proposer (fork), 2026-11-30 18:40. RULES_AT 7d8eaea, FRAME_DIFF none. Revises rev 1 (bb449877, b7d19e6). From tm5's TEST request `active/inbox/2026-11-30_1832_theory-admin_t6bias-mse-comparator-test.md` (204fb694…, 188ba98) and `WHY-OPEN: oh1v4mse_T6_bias` (T6BIAS_theory.md; CHARTER L427).
**Why question:** on the two logged MSE runs, the readout predicted the corrected estimator's bias < 1e-3, but the logged bias_lw medians over tensors are −0.02395 (s5) and −0.0648 (s6) at k ≤ 100 (`bso_OH1_v4_mse/summary_v4.txt` c356eea4 L34, L124). On each of these runs, is the miss the comparator (bias_lw: step-mean of gw minus the phase-long ratio, median over tensors) or the estimator (its own bias proper m, boot14 method)?
DECISION: Reader: none. The test closes or routes the open why oh1v4mse_T6_bias for the two logged MSE runs (CHARTER L427); no design reads the MSE estimator bias (D4's MSE leg is held, BESTGAIN reads the gain target).

## Decision (R-H00)
- Reader: none (as the DECISION line). Cheapest check that can confirm or refute on the logged runs: CPU, saved data, no GPU.
- Why per seed, not across seeds (tm5 S1): across the 2 seeds the SE at dof 1 is |d₅ − d₆|/2; from the logged medians alone that is 0.0204, so t₁·SE ≈ 12.71 × 0.0204 ≈ 0.26 ≫ |d| ≈ 0.07: an across-seed rule reads "not decidable" with certainty, known before the run. The why concerns these logged runs; on a given run bias_lw is deterministic from the log and m carries only its estimation error, so each run is decided on its own.
- Precision: per run, the sign of d_s = bias_lw,s − m_s against 0.003 (tm5's round-5 resolution floor, disclosed) at 2·SE_boot,s.
- Effort: small (one CPU script over 2 saved jsons, minutes). Stop condition: the table below with one outcome per seed for the decisive row; the WHY-OPEN line is then closed, routed as resolved, or MISS-ROUTED.

## Needed? (R-H0)
- R-H0a: not decided by the theory (a finite-window bias against a phase-long reference; MEMORY_GAIN Thm 3 gives the lag term only under its drift condition, which fails on MSE: OH1v4MSE_theory ε-bounds met 0%).
- R-H0b: PARTLY_MEASURED. boot14 part B (`theory5/T6BIAS14_check/boot14_out.txt`, on-disk md5 66c73763; its own trailing md5 line "a1435bda" is stale, T6BIAS round 8) L35–36 gives MSE m on k ≤ 52 and 52–100 (S-weighted), not on k ≤ 100. tm5's match (`theory5/T6BIAS_res_check/match_mse.py` 881c13e9, `match_mse_out.txt` 53a3a2bf L1–4) gives on k ≤ 52 the d values matched median +0.07446 (SE 0.03954) and matched S-weighted +0.13075 (SE 0.00226); these are d = bias_lw − m, not bias_lw. Its header (L2) says k ∈ (1,100] but L18/L25 restrict to k ≤ 52, which is why it did not reproduce the logged k ≤ 100 medians. This run recomputes those k ≤ 52 rows as a cross-check of that script; the decisive k ≤ 100 matched median and per-tensor m are new.
- R-H0c: not tried; the T6BIAS result note (CE comparator) is the same question on CE.
- So: a computation from saved logs of what is not decided.

## Method (CPU, saved logs only)
1. Reproduce: per tensor, bias_lw on k ∈ (1, 100] exactly as `bench/oh1v4_summary.py` e3b7abef L174–185 from `mse_s{5,6}_a1.json` (RUNS L387/388; a0bf2041…, 18d2a1a1…); must match the logged per-tensor column (s5 L12–31, s6 L102–121) to 4 significant digits and the median to L34/L124, else stop (`INVESTIGATE reproduce`). Print the rows dropped as non-finite per tensor (expected 20 of 1980 per seed).
2. On the same steps and tensors, m per tensor and seed by boot14's method (abff0c0d), and SE_boot,s by a block bootstrap over steps within the phase: block length ≥ T* (logged per tensor; the largest T* in the phase sets the block), at least 5 blocks, 200 resamples, the whole estimator recomputed per resample. Fewer than 5 blocks in a phase → that seed's outcome there is "not decidable".
3. d_s per seed in three statistics (matched median = median of bias_lw − median of m; matched S-weighted; per-tensor S-weighted) for phases k ≤ 100, k ≤ 52, 52–100; print every per-tensor value and the md5s of inputs and script.

## Reading rules (fixed now; per seed s; the miss is NEGATIVE)
- d_s < 0 and |d_s| − 2·SE_boot,s > 0.003 → "miss is the comparator on run s".
- d_s > 0 and |d_s| − 2·SE_boot,s > 0.003 → "opposite: the comparator pushes against the miss on run s" (the estimator's own bias is more negative than the logged miss).
- |d_s| + 2·SE_boot,s ≤ 0.003 → "estimator accounts on run s".
- Else → "not decidable on run s".
- Decisive row: matched median, k ≤ 100 (the logged statistic and phase). The other rows explain the k ≤ 52 sign flip and are reported, not decided.
- Routing (each outcome's consequence):
  - both seeds "comparator" → `WHY-OPEN` closed: "miss is the comparator, logged runs only, 2 seeds, preliminary"; nothing further (no reader).
  - both seeds "opposite" → resolved finding, sent to the theory admin (estimator bias on MSE larger than the logged miss; it bears on MEMORY_GAIN Thm 3's lag term on MSE); the theory admin decides whether a theory/inbox note or task follows; not MISS-ROUTED.
  - both seeds "estimator accounts" → WHY-OPEN closed: "the estimator accounts, logged runs only, preliminary"; theory admin told (the < 1e-3 prediction missed on the estimator itself).
  - seeds disagree, or any "not decidable" → `MISS-ROUTED: oh1v4mse_T6_bias | no task: per-run outcomes <s5>/<s6> disagree or not decidable; no reader; revive if a design reads the MSE estimator bias`.
- Labels on every outcome: "logged runs only, 2 seeds, dof 1 across seeds, preliminary, single problem (yardstick_seq MSE)".

## Predictions (proposer; theory admin's in its note)
- Step 1 reproduces (90%). Decisive row: d negative at both seeds (60%); "comparator" on s6 (60%), on both seeds (35%). The k ≤ 52 flip comes from the statistic, not the phase (70%).

## Cost
- CPU only, login05, `env CUDA_VISIBLE_DEVICES= YDEV=cpu shifter --image=nersc/pytorch:26.01.01 python -u`, thread-capped; ≈ 2 jsons × 20 tensors × 99 steps × 200 block resamples × 3 phases, about 3–8 min. No GPU, no allocation.

## RUN PLAN (gate v6)
- Label t6biasmse_cpu (login CPU). The exact RUN command is written with the staged script (gated fork worker, `$SCRATCH/hn_logs/held/T6BIASMSE/code/`, code audit by cam) and signed by an active RUN-call then. PASSMARK: t6biasmse_cpu | T6BIASMSE OK. Stop markers: INVESTIGATE reproduce, non-finite, exit ≠ 0.

## Lookups
- Theory: MEMORY_GAIN Thm 3 (lag term; drift condition), §7; E12. New mathematics: none.
- Facts and logs: summary_v4.txt (c356eea4) L12–34, L102–124; boot14_out.txt (66c73763) L35–36; match_mse_out.txt (53a3a2bf) L1–4; RUNS L387/388.
- Tried before: T6BIAS result note (CE comparator); tm5's k ≤ 52 match (phase restricted in code, L18/L25). Different: k ≤ 100 reproduction first; per-run decision with a block bootstrap.
- Movement history: new item (T6BIAS's MSE why). Stuck loop: no.

## CHANGES (rev 1 → 1.1)
1. STRUCTURAL (theory S1; areas theory, active): the decision is per seed on the logged runs with a step-block bootstrap SE (blocks ≥ T*, ≥ 5 blocks, 2·SE_boot), not across seeds at t₁ (which could only read "not decidable"); the decidability arithmetic is in the Decision (tm5 W1).
2. STRUCTURAL (closed S1; areas closed, theory): a branch for a resolved d opposite to the miss, routed to the theory admin as a resolved finding, not MISS-ROUTED; every outcome has a stated routing.
3. STRUCTURAL (theory, active): predictions restated for the per-seed rule.
4. WORDING: K-T1/W2 tm5's k ≤ 52 numbers named d; K-T2 k ≤ 52 rows exist, recomputed as a cross-check; W3 why tm5's match did not reproduce (L2 vs L18/L25); K-T3 dropped rows printed per tensor; K-T4/W1 labels "logged runs only, 2 seeds, preliminary, single problem"; K-T5/W-M2 column-0 DECISION line; W-M1 RUN line written with the code; tm5 W2 cites T6BIAS round 8 for the stale trailing md5.
