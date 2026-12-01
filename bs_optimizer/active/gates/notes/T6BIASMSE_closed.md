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

## T6BIASMSE rev 1.1 delta (round 2), closed row, 2026-11-30 — contract md5 18e08bbc56e5b62d527081b34d2def40
RULES_AT: 1919c28 HEAD: eb19b34 FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1840_active-admin_T6BIAS-MSE-comparator-test-rev1.1.md
Frame diff read: CHARTER and SWARM_SETUP appendix entries since 1919c28 (incl. L427 WHY-OPEN tests, L429 standing triggers, structural vs wording, one pass per directory); none changes this row's items.

RULINGS (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim; source held/masters/closed/RULINGS.md):
- L23: - Batch: the step is computed from the batch; the full dataset is used only by the theory, to judge a step once it is fixed. The full kernel and the uncertainty on each true kernel mode are taken as known ("left as an infinite series on the moments"). No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data. — obeyed: the SE is a block bootstrap (no distributional form); the gain is the design's per-tensor stand-in, not a theory object.
- L191: - Anything about more than one step or about the final loss. — obeyed: no theory claim about training; the readout is about a logged estimator's bias on two runs.

### R-H0p (whole rev 1.1, BEST_STEP terms)
- Object: d_s = bias_lw,s − m_s on each logged MSE run (comparator readout minus the estimator's own bias, boot14 method); a property of a design estimator (DESIGN M3 per-tensor truncation) on two runs, labelled "logged runs only, 2 seeds, dof 1 across seeds, preliminary, single problem" (L34). Allowed.
- Reading rules L24–27: four per-seed outcomes, sign-aware; none reads "not decidable" as "no effect"; no branch closes an avenue (R-H9). Allowed.
- Per-seed decision (L8): decided on each logged run, combined only by agreement (L30–33); disagreement or any "not decidable" routes MISS-ROUTED. Allowed, labelled preliminary.
- SE (L20): a step-block bootstrap within the phase; not labelled with its hypotheses (stationarity within the phase, blocks long enough to carry the window overlap). WORDING W4.
- Premise problem (S2 below): with the block rule as written, the decisive row cannot come out anything but "not decidable" on either seed, which the contract's own L8 argues is the wrong design ("reads 'not decidable' with certainty, known before the run").

### S1 (rev 1, closed) against the diff — FIXED
- L25: "d_s > 0 and |d_s| − 2·SE_boot,s > 0.003 → "opposite: the comparator pushes against the miss on run s"" with meaning "(the estimator's own bias is more negative than the logged miss)" — correct reading (the comparator hypothesis is contradicted on that run, not "not decidable").
- L31: both seeds "opposite" → resolved finding to the theory admin, "not MISS-ROUTED". Honest and concrete. S1 fixed.

### Branch-routing table (per seed: C comparator, O opposite, E estimator accounts, N not decidable)
| seeds (s5/s6) | routing (L30–33) | closes nothing (R-H9) | verdict |
|---|---|---|---|
| C/C | WHY-OPEN answered "miss is the comparator, logged runs only, 2 seeds, preliminary" | yes (answers a why, no avenue closed) | PASS |
| O/O | resolved finding to the theory admin; theory admin decides note or task | yes | PASS |
| E/E | WHY-OPEN answered "the estimator accounts …, preliminary"; theory admin told | yes | PASS |
| any disagreement (C/O, C/E, O/E) or any N | MISS-ROUTED with reason and revive trigger ("revive if a design reads the MSE estimator bias") | yes | PASS in form |
- Coverage: the per-seed rules are mutually exclusive (|d|+2SE ≤ 0.003 excludes |d|−2SE > 0.003) and exhaustive ("Else"); the seed combinations are covered (three agreements plus the catch-all). No gaps or overlaps. Consistent with CHARTER L427 / SWARM_SETUP §2b (every outcome routed).
- But see S2: under L20's block rule only the last row can occur.

### W1–W3 (rev 1) — FIXED
- W1: L34 labels every outcome "logged runs only, 2 seeds, dof 1 across seeds, preliminary". Fixed.
- W2: L14 "these are d = bias_lw − m, not bias_lw". Fixed.
- W3: L14 "Its header (L2) says k ∈ (1,100] but L18/L25 restrict to k ≤ 52". Fixed.

### CHANGES classification
- Items 1 (per-seed block bootstrap), 2 (opposite branch), 3 (predictions) STRUCTURAL; item 4 WORDING. Correct.

### Row (changed parts)
- R-H0c (row check): NOT_DONE_BEFORE. The decisive k ≤ 100 matched median and per-tensor m are new (boot14 L35–36 gives m on k ≤ 52 and 52–100 only; tm5's match restricted to k ≤ 52). The k ≤ 52 rows are recomputed as a stated cross-check (L14). WORDING W5: step 3 also recomputes m on 52–100, which boot14 L35–36 already gives; say it is a cross-check too.
- R-H14: PASS (new item from T6BIAS's MSE why; each move brought something new; unchanged since round 1).
- R-H5: PASS with W5.
- R-H1: FAIL (S2): the SE the decision needs cannot be computed under the stated block rule in a 99-step phase.
- R-H3: PASS with W4 (bootstrap hypotheses unstated).
- R-H4: N/A. R-H11: PASS (L34).
- R-H9: PASS (no closure in any branch).

## STRUCTURAL findings (rev 1.1)
- S2 (R-H0p, R-H1; contract L20, L28, L33): the block rule fixes the outcome before the run. L20 sets "block length ≥ T* (logged per tensor; the largest T* in the phase sets the block), at least 5 blocks", and "Fewer than 5 blocks in a phase → that seed's outcome there is "not decidable"". The decisive phase k ≤ 100 has 99 steps (summary_v4.txt L96 "[k<=100] 99 steps"), so 5 blocks need blocks ≤ 19.8 steps. The logged per-tensor T* in that phase run to 223.6 (s5, b0.q; summary_v4.txt L12–31, c356eea4) and 536.8 (s6, b0.o; L102–121). 16 of 20 tensors on s5 and 15 of 20 on s6 have T* ≥ 19.8. With the largest T* setting the block, both seeds read "not decidable" on every phase (k ≤ 52 and 52–100 are shorter still), so only the MISS-ROUTED row of the routing table can occur. This is the outcome L8 rejects for the across-seed rule ("reads 'not decidable' with certainty, known before the run"), and the same pattern as T6BIAS rev 1.1 S2 (blocks too long for the 99-step phase).
  Fix (either): (a) state now that the decisive row is "not decidable" by construction and route `MISS-ROUTED: oh1v4mse_T6_bias` without the bootstrap (keep steps 1 and 3 as the mismatch record if wanted); or (b) use a resampling unit that exists in the phase and carries the window overlap, with its hypotheses stated, e.g. per-tensor blocks of the effective window min(T*, k) with the matched median recomputed per joint resample, or another unit the theory row derives. Then show before the run that at least one decisive branch other than N is reachable. The theory admin should confirm the algebra (the block rule is tm5's, T6BIASMSE_theory.md L22).

## WORDING findings (never block)
- W4 (R-H3): label the block bootstrap with its hypotheses (stationarity within the phase; blocks long enough for the window overlap) as a truncation.
- W5 (R-H0c/R-H5): step 3's 52–100 m recomputes boot14 L35–36; say it is a cross-check.

VERDICT: BLOCK (S2, the SE rule makes every outcome "not decidable"; S1 and W1–W3 fixed; branch routing complete; not a repeat; not a loop; 2 WORDING).

QUOTE: bs_optimizer/active/inbox/2026-11-30_1840_active-admin_T6BIAS-MSE-comparator-test-rev1.1.md | block length ≥ T* (logged per tensor; the largest T* in the phase sets the block), at least 5 blocks, 200 resamples
QUOTE: bs_optimizer/active/inbox/2026-11-30_1840_active-admin_T6BIAS-MSE-comparator-test-rev1.1.md | Fewer than 5 blocks in a phase → that seed's outcome there is "not decidable".
QUOTE: bs_optimizer/active/inbox/2026-11-30_1840_active-admin_T6BIAS-MSE-comparator-test-rev1.1.md | d_s > 0 and |d_s| − 2·SE_boot,s > 0.003 → "opposite: the comparator pushes against the miss on run s"
QUOTE: bs_optimizer/active/inbox/2026-11-30_1840_active-admin_T6BIAS-MSE-comparator-test-rev1.1.md | Decisive row: matched median, k ≤ 100 (the logged statistic and phase).
DECISION: Reader: none. The test closes or routes the open why oh1v4mse_T6_bias for the two logged MSE runs (CHARTER L427); no design reads the MSE estimator bias (D4's MSE leg is held, BESTGAIN reads the gain target).
R-H0c: NOT_DONE_BEFORE
SIGN gate=T6BIASMSE role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=18e08bbc56e5b62d527081b34d2def40 items=R-H0c
ROW: FAIL
SIGN gate=T6BIASMSE role=closed rule=ROW verdict=FAIL by=closed_admin:cm contract_md5=18e08bbc56e5b62d527081b34d2def40 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11

### End proposal (am4 addendum, same round): end T6BIASMSE now with tm5's MISS-ROUTED line
Proposed line (T6BIASMSE_theory.md L46, eb19b34; active F-N1, T6BIASMSE_active.md L43, 3a61c8f): "MISS-ROUTED: oh1v4mse_T6_bias | no task: within a logged run the estimator's window spans most of k ≤ 100 (T 49–98, T* = inf early), so no per-run SE resolves m; across seeds 1 dof (t₁·SE ≈ 0.26 ≫ |d|); only a third MSE seed changes it; no reader; revive if a design reads the MSE estimator bias".
1. Arithmetic, from the logs: CONFIRMED. The k ≤ 100 phase is 99 steps (summary_v4.txt c356eea4 L96 "[k<=100] 99 steps"). Per-tensor phase-median T* reaches 223.6 (s5) and 536.8 (s6) (L12–31, L102–121). tm5's tstar_out.txt (d364a262) has T* = inf at some step for every tensor on both seeds, window T 49–98, and 0/20 tensors with max ≤ 19. Five blocks of length ≥ T fit nowhere, and at k ≤ 52 (51 steps, T up to 49) not even two. No per-run SE resolves m in either phase. This matches my S2 above.
2. Proper end? R-H0c: no repeat. R-H14: each move brought new evidence (rev 1.0 no-task → WHY-OPEN → test → this contract → infeasible bootstrap), so it is not a loop. R-H9: a MISS-ROUTED with no task leaves the why open and closes no avenue, provided it does not read as answered. In form, PASS.
3. Reason and revive trigger: NOT accurate as worded. The across-seed clause "1 dof (t₁·SE ≈ 0.26 ≫ |d|); only a third MSE seed changes it" is computed for the matched MEDIAN (logged medians, L8). It is not true of every statistic the two saved seeds can give.
   - tm5's own match_mse_out.txt (53a3a2bf L3) gives, at k ≤ 52, matched S-weighted d per seed 0.12848 / 0.13301, mean +0.13075, across-seed SE 0.00226. Two-sided t₁ margin is +0.10202 > 0.003. That is resolved at dof 1 with the two existing seeds, and opposite in sign to the miss.
   - The same script restricted the phase to k ≤ 52 in code (match_mse.py 881c13e9 L18/L25, against its own L2 header). Run on k ≤ 100 (the logged phase), the across-seed matched S-weighted d is a CPU, minutes, saved-data check that could resolve at dof 1. That is the cheapest check that can confirm or refute (CHARTER L427), and it exists.
   - Neither F-N1 nor tm5 S2 addresses the S-weighted statistic. Both generalise from the median.
   - So "only a third MSE seed changes it" is false for the S-weighted statistic, and the trigger list omits a check that is free now.
4. Label: "oh1v4mse_T6_bias" matches SCORED at OH1v4MSE_theory.md L215 and WHY-OPEN at T6BIAS_theory.md L280. PASS.
END PROPOSAL VERDICT: NOT PROPER as worded (reason and trigger misstate what the saved seeds can decide).
Fix (either):
- (a) Preferred (L427): first run tm5's match_mse.py with the phase set to k ≤ 100, as its header says. Route by the across-seed matched S-weighted d at dof 1, two-sided t₁ = 12.71, floor 0.003:
  - resolved and opposite → finding to the theory row;
  - resolved and negative → "miss is the comparator, S-weighted statistic, 2 seeds, preliminary";
  - else the MISS-ROUTED line.
  Label the outcome "S-weighted statistic, not the logged median".
- (b) Route now with a corrected line. Name the statistic: "the logged median at k ≤ 100 is not decidable within runs or across seeds". Cite the resolved k ≤ 52 S-weighted reading (+0.13075, SE 0.00226, opposite sign, 2 seeds, preliminary, a different statistic and phase). Drop "only a third MSE seed changes it". Add the revive trigger "or the k ≤ 100 across-seed S-weighted check is run".
