# Theory audit: A1 Stage 0 (restatement, checklist, amendments, verdict, result)

Auditor role: theory (charter §7). Item: `active/A1_reference_and_ladder.md`, sections "Stage 0: restatement and pre-run checklist", "Stage 0: audit verdict", "Stage 0: result", plus the "Stage 0 done" header line. Evidence numbers are from `knowledge/soap/FACTS.md` F1 and F1b. No runs made; arithmetic below recomputed by hand from the F1b tables.

```
VERDICT: BLOCK
R-H1: PASS — Stage 0 compares published SOAP with itself across rates and seeds (A1 checklist "Objects compared"). No reference or stand-in is involved and nothing is called "best". The restatement names the reference correctly: the best step, lowest loss of the summed series inside R (BEST_STEP §4, Thm 5), d* on the bench (charter §2). The settings line states the non-default betas (0.9, 0.95) and weight decay 0, so the object is what the text says. Note for the R-H4 auditor (not scored here): these two settings are neither the class defaults nor swept nor derived. The checklist also omits the linear decay to 0 (it appears only in the FACTS header and STATUS.json).
R-H2: PASS — R is not computed in Stage 0. Every mention of R in the restatement uses the owner's definition. The F1b interpretation that Stage 0's result cites calls F2 "the estimated edge" and does not question the definition.
R-H3: PASS — "Series orders: none" is correct for SOAP runs. No truncation is used or treated as the target. The one explanation in the result (the F1b MSE abrupt-failure reading) is marked open, and nothing is built on it.
R-H4: N/A — not scored by the theory role (see the R-H1 note).
R-H5: N/A — not scored by the theory role.
R-H6: PASS (with note) — Stage 0 is not a design. Its reason is charter §3 ("Prerequisite of stage 1: the baseline is tuned") plus F1 (one seed, and values with no log). The rate grid is a sweep, not a design constant. The tie rule ("within one paired standard error → the lower rate, labelled preliminary") is a disclosed decision rule. It did not fire: CE 0.025 leads by 2.8 SE over 0.02 and 2.1 SE over 0.03; MSE 0.015 leads by 1.8 SE over 0.01 and 1.3 SE over 0.02. Recomputed from the F1b tables, all four match the stated "about 3 / 2 / 1.8 / 1.3".
R-H7: PASS (with note) — Stage 0 is a measurement that settles an open fact (F1's non-monotone MSE), not a new method. Its predictions held, so no stop is triggered. Note for the stage-1 contract: the F1b interpretation stays open ("SOAP fails abruptly and seed-dependently above about 0.02 ... not explained"). It bears on the MSE states stage 1 will use, since 0.015 is one grid step below that region. The stage-1 contract has to say how this open result is handled before stage 1 runs.
R-H8: FAIL — (a) The flop cost was not written before the run. The checklist says so itself: "*(Flop figure added after the run, 2026-11-28, at the theory auditor's calibration finding.)*" The rubric requires the cost in flops and wall time before the run. Only the wall time (15–20 min) was there. The flop figure as now written checks out: 42 × 3.75e11 = 1.575e13 ≈ 1.6e13, with 42 = 6×3 CE + 8×3 MSE arms. Its 3.75e11 per run is consistent with bso.py's analytic count (3·F_FWD per step ≈ 4.5e8 × 600 ≈ 2.7e11, plus SOAP rotations and eigendecompositions). (b) The predictions are numbers, but the reasoning that produced them is not written. Charter §7 requires "the number and the reasoning that produces it", and §9 requires the theory auditor to write the prediction and record PASS before work starts. The only pre-run verdict recorded is an "Alignment audit". The text says "The run predates charter §9; the verdict is recorded here afterwards." No theory-auditor prediction or PASS was recorded before the run. The second bullet of R-H8 is met: "What would change the next step" names the stage-1 rate.
R-H9: N/A — not scored by the theory role (nothing closed).
R-H10: N/A — not scored by the theory role.
R-H11: PASS (with note) — 3 seeds (5, 6, 7) at every rate. The MSE tuned rate is labelled preliminary in the result section, in F1b and in STATUS.json. Note: the header line "**Stage 0 done** (knowledge F1b): tuned rates CE 0.025, MSE 0.015." drops that label (a soft inconsistency, R-S2). The result is a training-end quantity on one bench, not a single-state claim.
R-H12: N/A — not scored by the theory role. Observation for the knowledge auditor: F1b says series.py's md5 and sweep0.sh's md5 were not recorded at run time. MSE 0.003, 0.1 and 0.3 remain untraceable.
R-H13: N/A — not scored by the theory role. F1b states the run predates runq.sh; the seed-5 reproduction below is evidence of determinism but is not a check_repro.sh REPRO OK.
R-S1: N/A — not scored by the theory role (no vocabulary issue seen).
R-S2: N/A — not scored by the theory role. See the R-H11 note on the header line.
R-S3: N/A — not scored by the theory role.
Required fixes (for BLOCK):
1. In the Stage 0 checklist, mark R-H8 as not met before the run, in place of the parenthetical: the flop cost was written after the run, and no theory-auditor prediction or PASS was recorded before it. Record this in AUDIT_LOG.md. Do not rerun. The measurements in F1b are unaffected; this concerns only the contract's compliance.
2. Add, labelled as written after the run, the reasoning behind each Stage 0 prediction. As far as the files show, each comes from F1 seed 5, not from BEST_STEP: CE band from F1's 1.3642/1.3680 at 0.02/0.03; MSE band and spread from F1's non-monotone row. Say that no BEST_STEP statement was used.
3. (Soft, recommended) Add "(MSE preliminary)" to the "Stage 0 done" header line.
```

## Did the predictions hold?

Yes, every Stage 0 prediction held, checked against F1b.

| Prediction (A1 checklist) | Measured (F1b) | Held? |
|---|---|---|
| CE best mean rate in [0.015, 0.03] | 0.025 | yes |
| CE mean end ÷ floor 1.36 ± 0.03, i.e. [1.33, 1.39] | 1.3419 (recomputed: (1.3604+1.3168+1.3486)/3) | yes, in the lower half of the band |
| MSE seed-to-seed SD ≥ 1 in end ÷ floor at some rate | at 0.025: 23.21 / 8.70 / 27.11 (SD about 9.7); at 0.03: 10.95 / 25.57 / 36.99 | yes |
| MSE best mean rate in [0.01, 0.03] | 0.015 | yes |
| MSE mean end ÷ floor in [9, 13] | 10.88 (recomputed: (12.33+9.27+11.03)/3 = 10.877) | yes |
| Falsifier: CE best outside the range, or MSE spread < 0.3 at every rate | neither | not triggered |
| Seed 5 reproduces F1 exactly (CE 0.01 1.4157, 0.03 1.3680, 0.04 1.4699; MSE 0.015 12.33, 0.02 14.53, 0.025 23.21, 0.03 10.95) | all seven identical in F1b's seed-5 row; also CE 0.02 1.3642, MSE 0.01 12.34 and 0.05 65.31 match F1's session-only values | yes |
| Edge rule (extend if the best rate is at an end) | CE best 0.025 is not at 0.01/0.04; MSE best 0.015 is not at 0.005/0.05 | not triggered, correctly |

All F1b means were recomputed from the per-seed rows and match the table to the last digit.

Caveats on what "held" shows:
- The bands discriminate little. The CE rate band covers 4 of 6 grid rates, and the MSE band covers 5 of 8.
- The MSE spread prediction (SD ≥ 1 at some rate) and its falsifier (< 0.3 at every rate) leave a gap. A spread between 0.3 and 1 at every rate would have failed the prediction without declaring F1's reading wrong. The outcome was far outside that gap, so it does not matter here.
- The per-seed best MSE rates differ (seed 5: 0.03; seed 6: 0.025; seed 7: 0.015). The "tuned rate" is the best mean, and the mean is heavy-tailed because of the abrupt-failure runs. This is consistent with the "preliminary" label and with the open F1b interpretation (R-H7 note).

No prediction failed, so the theory role opens no "why the theory missed" task.
