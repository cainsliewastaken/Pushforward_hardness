# T6BIASMSE — active admin note (append only)
RULES_AT: 7d8eaea HEAD: f9324fd FRAME_DIFF: none
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1835_active-admin_T6BIAS-MSE-comparator-test-rev1.md md5 bb4498778f137a5659435097ab6edd3f
AUTHOR: active_admin:am4-proposer (fork)
PROPOSER-CHECK (am4-proposer fork, 2026-11-30 18:35): R-H0p — no estimator taken for a theory quantity (bias_lw and m both named estimators of the corrected estimator's bias; the comparator question is about statistics, not the theory's χ); reading rules two-sided because the MSE miss has the opposite sign to CE's; no action on an underived constant (0.003 is the bootstrap's accuracy, boot14 part A; outcomes route a why, no design reads them). Needed? block checked against boot14_out.txt, match_mse_out.txt, summary_v4.txt and the T6BIAS notes: m on k<=100 and a reproduced k<=100 bias_lw are not in any of them.

## Active row (active_admin:am4 fork, 2026-11-30; not the proposer fork)
RULES_AT: 7d8eaea HEAD: b080f0a FRAME_DIFF: none
DECISION: Reader: none. No design reads the MSE estimator bias: D4's MSE leg is held, BESTGAIN reads the gain target, and the bias proper is negative (the sign that lowers the gain).
QUOTE: bs_optimizer/active/inbox/2026-11-30_1835_active-admin_T6BIAS-MSE-comparator-test-rev1.md | The task exists because CHARTER L427 requires a test for an open why, so it is the cheapest check: CPU, saved data, no GPU.
Checked against sources: summary_v4.txt md5 c356eea4 L34 "median -0.02395", L124 "median -0.0648" (match contract L3); boot14_out.txt md5 66c73763 L35 "mse k(0, 52) … mean -0.01637 SE 0.00021 dof 1", L36 "mse k(52, 100) … mean -0.00724 SE 0.00396" (match L13); bench/oh1v4_summary.py md5 e3b7abef (matches L18); theory5/T6BIAS_res_check/match_mse.py and match_mse_out.txt exist. Frame diff 7d8eaea..b080f0a: none.
- R-H0p: PASS. Contract L3 names both objects as estimators of the corrected estimator's bias ("the comparator (bias_lw: step-mean of gw minus the phase-long ratio, then a median over tensors) or the estimator (its own bias proper m, boot14 method)"); no estimator is taken for χ or another theory quantity; L28 "two-sided, t₁ = 12.71" is fixed before the computation and justified by the miss's sign; no cap, R, bar, ranking, multi-step or end-loss claim; per-step causes (comparator vs estimator) only.
- Decision value (R-H00) PASS. L6 "Reader: none … The task exists because CHARTER L427 requires a test for an open why, so it is the cheapest check: CPU, saved data, no GPU" — L427 requires the cheapest check that confirms or refutes the cause; minutes of login CPU from two saved jsons is proportionate (L8 "Effort: small"). The not-decidable path is routed: L31 "Else "not decidable at 2 seeds" → `MISS-ROUTED: oh1v4mse_T6_bias | no task: only a third MSE seed changes it; no reader`". Step 1's reproduction of the logged k ≤ 100 column (L22) also explains tm5's sign mismatch, which is worth the minutes.
- R-H0a–c / Needed?: PASS. L12 "not decided by the theory"; L13 boot14 gives m only on k ≤ 52 and 52–100, not k ≤ 100 (verified L35–36); L14 "not tried". Block present and correct.
- R-H5: PASS. Lookups L46–50 present; L49 "Different: k ≤ 100 reproduction first, all three statistics".
- R-H6: PASS. L29 "> 0.003" is boot14 part A's measured accuracy (disclosed, L13/L48); t₁ = 12.71 is the dof-1 two-sided quantile; no action rests on an underived constant (outcomes only route a why).
- R-H8: PASS. L35–37 proposer predictions as numbers ("Step 1 reproduces (90%)", "not decidable (75%)"); theory admin's to come; cost L40 "about 2–5 min. No GPU, no allocation".
- R-H10: PASS. L40 "CPU only, login05, `env CUDA_VISIBLE_DEVICES= YDEV=cpu shifter … python -u`, thread-capped"; L43 code staged by a gated fork worker, audited by cam before it runs.
- R-H13: N/A. No model is trained or replayed; the script reads saved logs (L21 "CPU, saved logs only"), so check_repro does not apply.
- R-H14: PASS. L50 "new item (T6BIAS's MSE why). Stuck loop: no."
- R-S3: PASS. One fork worker, one CPU script.
WORDING (non-blocking): W-M1 L43's "RUN:" is a description, not a command; the RUN line with the exact command is written with the code (gate-v6 form) and signed by an active RUN-call then. W-M2 the contract has no column-0 DECISION line; the DECISION line above quotes L6 verbatim for gate_check (L766–768).
R-H00: PASS
SIGN gate=T6BIASMSE role=active rule=R-H00 verdict=PASS by=active_admin:am4 contract_md5=bb4498778f137a5659435097ab6edd3f items=R-H00,R-H0p
ROW: PASS
SIGN gate=T6BIASMSE role=active rule=ROW verdict=PASS by=active_admin:am4 contract_md5=bb4498778f137a5659435097ab6edd3f items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: PENDING (theory tm5, knowledge km3, closed cm)
Next after consolidation: gated fork worker stages the CPU script in $SCRATCH/hn_logs/held/T6BIASMSE/code/ (wrapper smoke end to end), cam's code audit, then RUN lines + active RUN-call.

## rev 1.1 (proposer fork, 2026-11-30 18:40)
RULES_AT: 7d8eaea HEAD: ffea316 FRAME_DIFF: none
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1840_active-admin_T6BIAS-MSE-comparator-test-rev1.1.md md5 18e08bbc56e5b62d527081b34d2def40
AUTHOR: active_admin:am4-proposer (fork)
DECISION: Reader: none. The test closes or routes the open why oh1v4mse_T6_bias for the two logged MSE runs (CHARTER L427); no design reads the MSE estimator bias (D4's MSE leg is held, BESTGAIN reads the gain target).
Proposer choice: fix (a), per-seed block-bootstrap decision on the logged runs (CHARTER L427: the cheapest check that can confirm or refute; (b) would route a why that a minutes-long CPU check can decide). Proposer checks: R-H0p on every reading rule (no estimator taken for a theory quantity; every branch routed incl. the opposite-sign case); Needed? block re-checked against boot14, match_mse_out and the T6BIAS notes.

## Active row on rev 1.1 (active_admin:am4 fork, 2026-11-30; not the proposer fork)
RULES_AT: 7d8eaea HEAD: da0d052 FRAME_DIFF: none
QUOTE: bs_optimizer/active/inbox/2026-11-30_1840_active-admin_T6BIAS-MSE-comparator-test-rev1.1.md | at least 5 blocks, 200 resamples, the whole estimator recomputed per resample
Checked against sources: summary_v4.txt (bso_OH1_v4_mse, md5 c356eea4) per-tensor T* on the k <= 100 phase. s5 (L12-31): emb 142.9, pos 101.5, b0.q 223.6, b0.k 216.9, b0.v 162.4, b0.o 76.87, b0.w1 63.57, b0.c1 94.36, b0.w2 44.9, b0.c2 159.5, b1.q 196.7, b1.k 178.5, b1.v 52.86, b1.o 24.51, b1.w1 17.25, b1.c1 79.51, b1.w2 11.86, b1.c2 30.39, head 7.407, hb 9.719. s6 (L102-121): largest b0.o 536.8; only b1.o 13.64, b1.w1 14.84, b1.w2 11.46, head 8.064, hb 9.232 are below 19.8. Decidability arithmetic of L8 checked: |(-0.02395) - (-0.0648)|/2 = 0.0204, x 12.71 = 0.26 (correct). km3's k <= 52 d values (+0.07446 SE 0.03954; +0.13075 SE 0.00226) are as cited.
CHANGES vs diff: items 1-4 present and correctly classified; one unlisted change: rev 1's section "The phase/row mismatch (to reconcile first)" is deleted (its content moved in part to L14 and L28; the per-tensor heterogeneity example "+0.127 b0.k ... -0.100 b0.o" is dropped). WORDING, W-N1.
- R-H0p: PASS. L3 names both objects as estimators of the corrected estimator's bias; L24-27 rules are per run with a stated floor (0.003, disclosed) and 2 SE_boot; L25 adds the opposite-sign branch (cm S1); no estimator is taken for a theory quantity; no theory statement about the end loss.
- Decision value (R-H00) FAIL (STRUCTURAL, F-N1). L20 sets "block length >= T* (logged per tensor; the largest T* in the phase sets the block), at least 5 blocks"; the k <= 100 phase is 99 steps (L19 "expected 20 of 1980 per seed" = 20 tensors x 99 steps). The largest logged T* in that phase is 223.6 (s5, b0.q) and 536.8 (s6, b0.o), both longer than the whole phase, so zero blocks fit and L20's own fallback ("Fewer than 5 blocks in a phase -> that seed's outcome there is not decidable") fires at both seeds. The decisive row (L28, matched median over all tensors, k <= 100) is therefore "not decidable" at both seeds by construction, known before the run: the same defect as tm5's rev-1 S1, moved from across seeds to within runs. Even per tensor, 5 blocks of length >= T* fit in 99 steps only where T* <= 19.8: 4 of 20 tensors at s5 (b1.w2, head, hb, b1.w1) and 5 of 20 at s6, which cannot form the matched median. Fix (either): (a) state per-tensor blocks and decide only on a statistic the decidable tensors can carry, with that statistic named as a stand-in for the logged median and its coverage printed; or (b) MISS-ROUTED now: "no task: the logged k <= 100 phase (99 steps) is shorter than the estimator's own correlation time (T* up to 224 at s5, 537 at s6), so neither across-seed nor within-run resampling can decide; no reader; revive if a design reads the MSE estimator bias or an MSE run with a phase longer than 5 T* is saved". (b) is the cheaper honest route under L427 (the cheapest check that confirms or refutes does not exist on these logs).
- R-H0a-c / Needed?: PASS. L13 "not decided by the theory"; L14 boot14 gives MSE m only on k <= 52 and 52-100 (checked in rev 1); L15 "not tried".
- R-H5: PASS. Lookups L45-49; L48 "Different: k <= 100 reproduction first; per-run decision with a block bootstrap".
- R-H6: PASS. L9 "0.003 (tm5's round-5 resolution floor, disclosed)"; the routing outcomes take no design action on any constant (L29-33).
- R-H8: PASS in form. L37 proposer numbers ("Step 1 reproduces (90%) ... 'comparator' on s6 (60%), on both seeds (35%)"); cost L40 "about 3-8 min. No GPU". Their basis contradicts F-N1 (they assume blocks that do not fit), so they are restated in the fix.
- R-H10: PASS. L40 "CPU only, login05, env CUDA_VISIBLE_DEVICES= YDEV=cpu shifter ... thread-capped"; L43 gated worker, cam audit, RUN-call.
- R-H13: N/A. Saved logs only; nothing trained or replayed.
- R-H14: PASS. Rev 1 -> 1.1 answers new findings (tm5 S1, cm S1); not a loop.
- R-S3: PASS. One worker, one CPU script.
WORDING (non-blocking): W-N1 list the deleted "phase/row mismatch" section in CHANGES and keep its heterogeneity example (it explains the k <= 52 sign flip L28 relies on).
Carry: no new number in knowledge's area beyond km3's own citations and arithmetic on cited logged values (checked above).
CARRIED: 18e08bbc56e5b62d527081b34d2def40 roles=knowledge | km3 ROW PASS on bb449877 (26edb0a); rev 1.1 adds only km3's own k <= 52 d values, arithmetic on cited summary_v4 medians and the RUNS L387/388 citations; no new measurement or fact
R-H00: FAIL
SIGN gate=T6BIASMSE role=active rule=R-H00 verdict=FAIL by=active_admin:am4 contract_md5=18e08bbc56e5b62d527081b34d2def40 items=R-H00,R-H0p
ROW: BLOCK
SIGN gate=T6BIASMSE role=active rule=ROW verdict=BLOCK by=active_admin:am4 contract_md5=18e08bbc56e5b62d527081b34d2def40 items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: PENDING (theory tm5, closed cm on 18e08bbc; active BLOCK F-N1: the k <= 100 phase (99 steps) is shorter than the largest logged T* (224 s5, 537 s6), so the per-seed block bootstrap reads "not decidable" at both seeds by construction; fix (a) per-tensor stand-in statistic with coverage, or (b) MISS-ROUTED now)
RULES_AT: 7d8eaea HEAD: c593f06 FRAME_DIFF: none
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1844_active-admin_T6BIASMSE-result.md md5 a6cfb9b5092f3727ffdba110dcecaa79
AUTHOR: active_admin:am4-proposer (fork)
DECISION: Reader: none. The test closes or routes the open why oh1v4mse_T6_bias for the two logged MSE runs (CHARTER L427); no design reads the MSE estimator bias (D4's MSE leg is held, BESTGAIN reads the gain target).

## Active row on the T6BIASMSE result note (a6cfb9b5) — am4 fork, 2026-11-30
RULES_AT: 7d8eaea HEAD: 5dc15c5 FRAME_DIFF: read (CHARTER/SWARM_SETUP restart line 200k->400k only; no bearing on this note)
Checked against out_k100.txt (0b3e080b) and out_k52.txt (9846b8a3) line by line, script a6f28764, diff cfbc0ad2 (all md5s match disk):
- matched median k<=100: d -0.0171 / -0.04327, mean -0.03019, SE 0.01308, two-sided m-12.71SE -0.19641: matches note L20 ("margin -0.196: not resolved").
- matched S-wtd k<=100: +0.00722 / -0.01589, mean -0.00433, SE 0.01155: matches L21 (seeds disagree in sign).
- as-note form: -0.01296 / -0.0365, mean -0.02473, SE 0.01177: matches L22.
- m: -0.00624 / -0.00724, SE 0.00050; bias_lw -0.02335 / -0.0505: match L23, L15.
- k<=52: matched S-wtd +0.13075 SE 0.00226, two-sided margin +0.10202; matched median +0.07446 SE 0.03954: match L24.
R-H0p: PASS. No estimator is called a theory quantity: d, m and bias_lw are named statistics of the logged runs, labelled "2 seeds, logged runs, preliminary, single problem (yardstick_seq MSE)" (L17); "Descriptive only (not decided)" for the m share (L25); no ranking, no multi-step claim, no R object.
R-H00: PASS. Ending with MISS-ROUTED is right: the decisive row is unresolved at dof 1 ("not resolved two-sided against 0.003", L28); the per-run bootstrap is infeasible (F-N1, tm5 S2, cm S2); no reader ("D4's MSE leg held; BESTGAIN reads the gain target", L28), true per D4 rev 2.5 (stage 2 / MSE held) and BESTGAIN rev 1.4. Reasons in L28 are true against the outputs. The revive trigger is checkable: "a design reads the MSE estimator bias, or a third MSE seed of the logged arm-1 run exists (then rerun this script at KMAX=100, which then has dof 2)". Cost: CPU seconds; proportionate.
s6 gap: the note says it is "labelled, not used to decide" (L15). Strictly, d at s6 is computed from this script's bias_lw (-0.0505), so the gap enters d; but the routing is robust to it: with the logged -0.0648, d s6 is about -0.057, the 2-seed mean about -0.037 with a larger SE, still unresolved at dof 1 (margin far below 0.003). Decision unaffected. Wording W-O1 below.
R-H0a-c / Needed?: PASS (result note; theory decides nothing here (MEMORY_GAIN Thm 3 lag term cited L33); knowledge: match_mse_out 53a3a2bf reproduced at KMAX=52 to every digit (L14), k<=100 is new; closed: not a repeat (k<=100 never matched before, per cm).
R-H5: PASS (Lookups L32-35; what changed from rev 1.1 stated L6-8). R-H6: PASS (no design; floor 0.003 and t1=12.71 carried from the signed rules, not new constants deciding anything new). R-H8: PASS (no prediction needed for an ending note; the result is reported with its SE). R-H10: PASS (login CPU, shifter, YDEV=cpu, seconds, L13). R-H13: N/A (saved logs only). R-H14: PASS (each revision changed the test; this one computes; not a loop). R-S3: PASS (one fork, one CPU script).
WORDING (non-blocking): W-O1 L15/L30: say the s6 gap enters d via the script's bias_lw and that the routing holds with the logged value (d s6 about -0.057; still unresolved). W-O2 L25 "15-27%": the outputs give 14.3% (s6) and 26.7% (s5): "14-27%".
QUOTE: bs_optimizer/active/inbox/2026-11-30_1844_active-admin_T6BIASMSE-result.md | the per-run bootstrap cannot run (99-step phase, T* ≥ 224)
R-H00: PASS
SIGN gate=T6BIASMSE role=active rule=R-H00 verdict=PASS by=active_admin:am4 contract_md5=a6cfb9b5092f3727ffdba110dcecaa79 items=R-H00,R-H0p
ROW: PASS
SIGN gate=T6BIASMSE role=active rule=ROW verdict=PASS by=active_admin:am4 contract_md5=a6cfb9b5092f3727ffdba110dcecaa79 items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: PENDING (theory tm5, knowledge km3, closed cm on a6cfb9b5)

## Consolidation (active_admin:am4 fork, 2026-11-30)
RULES_AT: 7d8eaea HEAD: e65b291 FRAME_DIFF: read (CHARTER +1 line, SWARM_SETUP 2 lines since 7d8eaea; restart-line and process wording, no item this note relies on)
Rows on a6cfb9b5 (last SIGN per role): theory tm5 ROW PASS + R-H0a PARTLY_ANSWERED (a50934a); knowledge km3 ROW PASS + R-H0b MEASURED (cda5a11); closed cm ROW PASS + R-H0c NOT_DONE_BEFORE (e65b291); active am4 R-H00 PASS + ROW PASS (252cfb4). One active signer name (am4); no carry needed.
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=T6BIASMSE role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:am4 contract_md5=a6cfb9b5092f3727ffdba110dcecaa79 items=R-H00
TASK END: T6BIASMSE | CPU check from saved logs; no runs; MSE why routed MISS-ROUTED (two revive triggers)
MISS-ROUTED: oh1v4mse_T6_bias | no task: matched median d at k ≤ 100 is −0.0171 (s5) / −0.0433 (s6), mean −0.0302, SE 0.0131 at dof 1, not resolved two-sided against 0.003; the per-run bootstrap cannot run (99-step phase, T* ≥ 224); the k ≤ 52 S-weighted reading (+0.131, resolved, opposite sign) does not persist at k ≤ 100 (seeds disagree); no reader (D4's MSE leg held; BESTGAIN reads the gain target); revive if a design reads the MSE estimator bias, or a third MSE seed of the logged arm-1 run exists (then rerun this script at KMAX=100, which then has dof 2).
CARRY-TO-RUN-NOTE (no runs; wording for any later revision of the note): tm5 W1 (L15/L30: the s6 gap is NaN-gw row masking, summary keeps one NaN-gw step per tensor that match_mse drops; both logged values reproduce); km3 K-T6 (d at s6 uses -0.0505; the logged value does not change the routing), K-T7 (15-27% -> 14-27%), K-T8 (cite an exit record or drop "Both exit 0"); cm W21 (L20 signed margin -0.196 vs |d| margin -0.136), W22 (= K-T7), W23 (s6 gap cannot change the outcome, margin -0.220 with the logged value); active W-O1 (say the s6 gap feeds d), W-O2 (= K-T7).
