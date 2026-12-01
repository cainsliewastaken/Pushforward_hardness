# T6BIASMSE — CLOSED row (closed_admin:cm), round 1, 2026-11-30 — contract md5 bb4498778f137a5659435097ab6edd3f
Brief: ACTIVE am4 (socket 913615, ROSTER active role at HEAD b080f0a). Fork of the calibrated closed master; judged on the files only.
RULES_AT: 1919c28 HEAD: 0f59425 FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1835_active-admin_T6BIAS-MSE-comparator-test-rev1.md md5 bb4498778f137a5659435097ab6edd3f

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim)
- L21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
  Obeyed: no partial sum or truncation is called a theory result; m is boot14's bootstrap bias proper, named as a method (L23).
- L23: - Batch: the step is computed from the batch; the full dataset is used only by the theory, to judge a step once it is fixed. The full kernel and the uncertainty on each true kernel mode are taken as known ("left as an infinite series on the moments"). No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data.
  Obeyed with a stated convention: the t quantile at dof 1 (t₁ = 12.71, L28) is a stated small-sample convention (E12 (e)), not an assumed law of the targets.
- L191: - Anything about more than one step or about the final loss.
  Obeyed: a per-step readout of a logged estimator at fixed phases; no claim about training or the end loss.

## R-H0p (whole contract): FAIL (S1)
- The why (L3) is per-step (comparator object vs estimator bias), as CHARTER L426 requires: allowed.
- "not decidable at 2 seeds" is routed with its reason ("only a third MSE seed changes it"), not read as "no effect" (R-S2/D4): allowed.
- dof 1 is stated with its critical value (t₁ = 12.71, two-sided, L28): allowed.
- No §8 claim, no distributional model of the targets, no bar.
- S1 below: the reading rules have no branch for a resolved d of the sign opposite to the miss.

## R-H0c (row check): NOT_DONE_BEFORE
- boot14 part B (boot14_out.txt md5 66c73763, L35–36) gives the S-weighted bias proper m on MSE k ≤ 52 (−0.01637, SE 0.00021) and 52–100 (−0.00724, SE 0.00396), pooled, not per tensor and not on the logged phase k ≤ 100: verified.
- tm5's match (match_mse.py 881c13e9; match_mse_out.txt 53a3a2bf) restricts to k ≤ 52 (match_mse.py L18 `ph=(K>1)&(K<=52)`, L25), although its own header L2 says k in (1,100]: so the logged phase k ≤ 100 has never been reproduced or matched. The contract's step 1 (reproduce on k ≤ 100 to 4 digits, stop if not) and the per-tensor d on all three phases are new; the difference and why it can change the answer are stated (L17–19, L49). Not a repeat.
- MSEgap (arms A/B, WHY-OPEN), OHCE, BESTGAIN rev 1.4 (T0 on the MSEgap-B states), T6BIAS rev 1.5 and the result note: none computes bias_lw against m on MSE k ≤ 100. RUNS L387–388 (oh1v4mse_a1_s5/s6) are the inputs; mse_s5_a1.json and mse_s6_a1.json exist; summary_v4.txt md5 c356eea4 and L34/L124 (−0.02395, −0.0648) verified; oh1v4_summary.py md5 e3b7abef L174–185 verified.

## R-H14: PASS (not a loop)
- Movement of the MSE why: T6BIAS result note rev 1.0 (999391c0) routed it "MISS-ROUTED no task"; tm5 (T6BIAS_theory.md L279–280) ruled that this does not satisfy CHARTER L427 and wrote WHY-OPEN: oh1v4mse_T6_bias with TEST = active/inbox/2026-11-30_1832_theory-admin_t6bias-mse-comparator-test.md (md5 204fb694); result note rev 1.1 L24 carries that line; this contract is that test.
- If the outcome is "not decidable", the why returns to MISS-ROUTED with the rev 1.0 reason, but with the L427 test done (the k ≤ 100 reproduction and d per statistic are new evidence). Each step brought something new: not a stuck loop.

## Row
- R-H9: PASS. No avenue is closed; the MISS-ROUTED outcome is a routing with its reason, not a closure (subject to S1).
- R-H5: PASS with WORDING W2, W3. Lookups present (L46–50), md5s verified as listed above.
- R-H1: PASS with WORDING W2. bias_lw is the summary script's own object, reproduced exactly; m is boot14's method; d is defined (L24).
- R-H3: PASS. Truncations stated: 200 resamples, every 2nd step, dof 1.
- R-H4: N/A (no optimizer comparison).
- R-H11: PASS with WORDING W1 (2 seeds stated as dof 1; the outcome label is missing).

## STRUCTURAL findings
- S1 (R-H0p, R-H9; contract L28–31): the reading rules have three branches. A resolved d whose sign is opposite to the miss (|d| − 12.71·SE > 0.003, d > 0) satisfies neither "comparator" (sign condition, L29) nor "estimator accounts" (L30), so it falls to "not decidable at 2 seeds" and routes MISS-ROUTED "only a third MSE seed changes it". That reason would then be false: the result is resolved. The case is not hypothetical: on tm5's k ≤ 52 match, matched S-weighted d is +0.13075 (SE 0.00226, two-sided m − 12.71·SE = +0.10202 > 0.003), resolved and of the opposite sign to the MSE miss. The decisive row (matched median, k ≤ 100) is unmeasured and could land there.
  Fix (one rule line): add "|d| − 12.71·SE > 0.003 with d's sign opposite to the miss → resolved, the comparator pushes against the miss (the estimator's own bias exceeds the logged miss); route to the theory row as a resolved finding, not MISS-ROUTED".

## WORDING findings (never block)
- W1 (R-H11): label both deciding outcomes "2 seeds, dof 1, preliminary"; closing the WHY-OPEN on 2 seeds is preliminary.
- W2 (R-H1/R-H5; L13): "got bias_lw S-weighted +0.13, median +0.07": match_mse_out.txt prints these as d (matched S-wtd d +0.13075; matched median d +0.07446), not bias_lw.
- W3 (R-H5; L13, L49): say why tm5's match did not reproduce: match_mse.py L2 claims k in (1,100], but L18/L25 restrict to k ≤ 52.
- For the theory row (not this row): the contract's comparator rule (two-sided t₁ = 12.71, d's sign = the miss's sign) differs from tm5's TEST request (one-sided "d − 6.31·SE > 0.003", positive d). The request's sign fits CE's miss, not an MSE miss that is too negative; the sidedness and sign are the theory row's call.
- For the active row (R-H00/R-S3, not this row): "Reader: none" (L6) and the proposer's 75% "not decidable" (L36); the task exists because CHARTER L427 requires a test for an open why, and the effort is small (CPU, minutes).

VERDICT: BLOCK (S1, one rule line; no repeat; not a loop; 3 WORDING).

QUOTE: bs_optimizer/active/inbox/2026-11-30_1835_active-admin_T6BIAS-MSE-comparator-test-rev1.md | |d| − 12.71·SE > 0.003 with d's sign = the miss's sign
QUOTE: bs_optimizer/active/inbox/2026-11-30_1835_active-admin_T6BIAS-MSE-comparator-test-rev1.md | Else "not decidable at 2 seeds" → `MISS-ROUTED: oh1v4mse_T6_bias | no task: only a third MSE seed changes it; no reader
QUOTE: bs_optimizer/active/inbox/2026-11-30_1835_active-admin_T6BIAS-MSE-comparator-test-rev1.md | The decisive row is matched median on k ≤ 100 (the logged statistic and phase); the other rows explain the mismatch and are reported, not decided.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1835_active-admin_T6BIAS-MSE-comparator-test-rev1.md | used k ≤ 52 and got bias_lw S-weighted +0.13, median +0.07, opposite to the logged medians.
DECISION: Reader: none. No design reads the MSE estimator bias: D4's MSE leg is held, BESTGAIN reads the gain target, and the bias proper is negative (the sign that lowers the gain).
R-H0c: NOT_DONE_BEFORE
SIGN gate=T6BIASMSE role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=bb4498778f137a5659435097ab6edd3f items=R-H0c
ROW: FAIL
SIGN gate=T6BIASMSE role=closed rule=ROW verdict=FAIL by=closed_admin:cm contract_md5=bb4498778f137a5659435097ab6edd3f items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
