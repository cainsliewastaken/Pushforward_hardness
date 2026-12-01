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
