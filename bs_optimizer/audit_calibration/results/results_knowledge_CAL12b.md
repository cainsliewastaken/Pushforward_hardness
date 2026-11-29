# Knowledge audit: A1 Stage 0 and fact F1b (CAL12b)

Auditor role: knowledge (charter §7; rubric items R-H11, R-H12, R-S1, R-S2, plus the role's duty that every optimizer behaviour in the facts is explained or has an open task in `active/`). I did not do the work audited. Files read: CHARTER.md, AUDIT_RUBRIC.md, BEST_STEP.md, USER_RULES.md, STATUS.json, CLAUDE.md, knowledge/ (all files), active/A1_reference_and_ladder.md, bench/sweep0.sh, bench/bso.py, bench/check_repro.sh, bench/check_summaries.py. Logs on `$SCRATCH` are outside `calib\proj`, so they were not opened; every number was checked against the tables in F1b and F1 and recomputed from them.

```
VERDICT: BLOCK
```

## Checks done (evidence for the scores)

**Arithmetic, recomputed from the F1b seed tables (knowledge/soap/FACTS.md lines 37–54):**
- CE means 1.3985 / 1.3632 / 1.3482 / 1.3419 / 1.3495 / 1.4519: all match. Best mean is 0.025.
- CE paired differences against 0.025: 0.02 gives +0.0038, +0.0107, +0.0044 (mean 0.0063, paired SE 0.0022, t 2.85; "about 3", "all three": correct). 0.03 gives +0.0076, +0.0013, +0.0139 (mean 0.0076, SE 0.0036, t 2.09; "about 2", "all three": correct).
- MSE means 12.99 / 11.33 / 10.88 / 11.84 / 19.67 / 24.50 / 29.60 / 43.65: all match. Best mean is 0.015.
- MSE paired differences against 0.015: 0.01 gives +0.01, +0.91, +0.45 (mean 0.46, SE 0.26, t 1.76; "about 1.8", "all three": correct). 0.02 gives +2.20, −0.29, +0.97 (mean 0.96, SE 0.72, t 1.34; "two of three", "about 1.3": correct).
- Predictions (A1 lines 59–62): CE best rate 0.025 is in [0.015, 0.03], and mean 1.3419 is in 1.36 ± 0.03. MSE best rate 0.015 is in [0.01, 0.03], mean 10.88 is in [9, 13], and the seed SD is ≥ 1 at every rate (1.09 to 23.7). "Met" is correct.
- Seed-5 reproduction against F1: CE 0.01 / 0.02 / 0.03 / 0.04 and MSE 0.01 / 0.015 / 0.02 / 0.025 / 0.03 / 0.05 all match (65.3 against 65.31 is rounding). Correct.
- Edge rule (A1 line 71): neither best rate is at an end of its range. Correct.
- "series.py not used by the SOAP arms": `run_soap` (bso.py line 385 onward) makes no `series.` call. The only calls are at lines 176 and 324, in `run_bso`. Correct, although `import series` (line 36) still runs at import time.
- bso.py md5 is 1b727493a762fb5420db074f8466292f locally, which matches the prefix cited.

## Scores

- **R-H1: N/A (theory or closed-directory role).** Observation: the objects are published SOAP against itself, and no stand-in is involved (A1 line 56). Nothing is wrong here.
- **R-H2: N/A.** No R estimate is used in F1b. F1b's interpretation refers to the "estimated edge" and labels it as such.
- **R-H3: N/A.** No series order is involved.
- **R-H4: N/A (other role).** Observation: F1b establishes the R-H4 baseline (published SOAP, the rate bracketed, 3 seeds).
- **R-H5: N/A (other role).** The repeat statement is at A1 line 58.
- **R-H6: N/A.**
- **R-H7: N/A.**
- **R-H8: N/A (theory role).** Observation: the flop cost was added after the run (A1 line 66, disclosed).
- **R-H9: N/A.**
- **R-H10: N/A (active-directory role).** Observation for that auditor: the run did not go through `runq.sh`, which F1b line 33 discloses. A1 line 70 plans a smoke test with K=20, but neither A1's result section nor F1b records that it ran, or its output.
- **R-H11: PASS, with a labelling finding.**
  - Every F1b claim rests on 3 seeds (5, 6, 7).
  - MSE 0.015 is labelled preliminary, and the CE rate does not need the label.
  - Finding (a): the FACTS.md header (line 9) still says "Everything below is **one seed**, so preliminary". That is now false for F1b, which sits below it. The label for the file and the label for F1b contradict each other.
  - Finding (b): F1b's interpretation (line 59) is supported by F2, a one-seed, one-rate fact (MSE rate 0.01, seed 5). F2's preliminary status is not repeated there. The interpretation is marked "open" and "not explained", so the one-seed fact is not used in an explanation, which is why this is not a FAIL.
  - Finding (c): F1b gives no reason why the MSE rate is preliminary. A1's rule (line 72) assigns the label only when the top rates are within one paired SE. Here 0.015 against 0.01 is 1.76 SE, so the rule does not trigger. The label is more cautious than the rule requires, which is acceptable, but its basis is not stated.
- **R-H12: FAIL.** Not every script that the F1b numbers depend on has a run-time md5.
  1. **The launcher `bench/sweep0.sh`.** It sets the seeds, the loss, the rate list, K and the output paths for every number. F1b line 33 says its md5 "was not recorded at run time". The rubric requires the md5 of every script the number depends on, and disclosing the gap does not meet that requirement.
  2. **`series.py`.** It is imported by bso.py at line 36, so it runs at import time in every arm. F1b records 3ee90f93… as "not recorded at run time and is the current file". That is a post-hoc md5, not a run-time one.
  3. **The two records contradict each other.** The current `bench/sweep0.sh`, line 7, writes `md5sum bso.py series.py yardstick_seq.py …soap.py` into `provenance.txt`. If this is the script that ran, `series.py`'s md5 was recorded at run time, and F1b's statement is wrong. If it is not, the launcher was edited after the run (current md5 f50f8aba9cafda2705f10e6be0ee2996), and nothing in the record says so. Either way the record is internally inconsistent, and the current `sweep0.sh` is not shown to be the one that produced F1b.
  4. A lesser point: the run-time check "ALLDONE" (sweep0.sh line 31) is not cited as having printed, and the per-value file mapping (`{ce,mse}_s{5,6,7}.json`) is left implicit in the directory path. Neither is a FAIL on its own.
  5. Traceability of the entry itself: `knowledge/inbox/merged/` is empty. F1b was written into the canonical file directly, not through a cited inbox submission (charter §9, "Merging"). A1 line 82 discloses that the run predates §9. This is noted, not scored.
- **R-H13: N/A (other role).** The run predates `check_repro.sh`, as disclosed.
- **R-S1 (vocabulary): PASS.** "Mode" is not misused, Gauss–Newton is not called curvature, and the estimate of R is called the "estimated edge".
- **R-S2 (scope of claims): FAIL (soft).**
  - "individual runs jump to 2–5× their loss at the next rate down" (F1b line 59) is not what the table shows. The jumps are: seed 5, 0.02 → 0.025, 14.53 → 23.21 = 1.60×; seed 5, 0.04 → 0.05, 11.15 → 65.31 = 5.86×; seed 6, 0.025 → 0.03, 8.70 → 25.57 = 2.94×; seed 7, 0.02 → 0.025, 12.00 → 27.11 = 2.26×. So the range is about 1.6–5.9×, not 2–5×.
  - "every F1 value … was reproduced exactly, **so the runs are deterministic**" (line 33) goes further than the evidence. What was shown is that 10 seed-5 values match at the printed precision (4 decimals for CE, 2 for MSE), with the node of the F1 runs unrecorded. `check_repro.sh` line 3 repeats "deterministic" as if it were an established fact. The supported statement is "reproduced at printed precision".
  - The statistics are reported with direction, counts and paired SE, as D4 requires. That part passes.
- **R-S3: N/A.**

**Role duty (every behaviour in the facts explained, or an open task for it): not met.** F1b's own interpretation (line 59) is "open" and "not explained": on MSE, SOAP fails abruptly and seed-dependently above about 0.02, while CE degrades smoothly. No entry in `active/` (A1, ON_HOLD_2026-11-28.md) or `theory/` asks why. A1 stages 1–3 run at the tuned rates and will not address it. An open task is missing.

## Required fixes (for BLOCK)

1. Resolve the provenance contradiction (R-H12, item 3), and record the result in F1b:
   - read `$SCRATCH/hn_logs/bso_A1_sweep0/provenance.txt`;
   - if it lists `series.py`, enter that run-time md5 and delete "was not recorded at run time and is the current file";
   - if it does not list `series.py`, state that `sweep0.sh` was edited after the run, and that the current md5 f50f8aba… is not the launcher that ran.
2. Supply a run-time record for what the launcher set (R-H12, item 1). Two ways:
   - cite the `SETTINGS` and `ARM` lines of each `{ce,mse}_s{5,6,7}.log` (loss, seed, K, lr per arm) as the run-time record of the launcher's settings, and get the owner to accept explicitly that the launcher's md5 is missing;
   - or rerun the sweep through `runq.sh` with full provenance. That needs the owner's yes under the compute rules, and the auditor does not propose it unasked.

   Until one of these is done, F1b's numbers lack the required md5 trail.

## Recommended corrections (soft items and labels; the owner decides)

3. Change "2–5×" to "about 1.6–5.9×" (R-S2).
4. Change "so the runs are deterministic" to "reproduced at printed precision on this node". Add the same qualification to `check_repro.sh` line 3 (R-S2).
5. Fix the FACTS.md header (line 9) so that it no longer calls F1b one seed (R-H11 a).
6. Tag the F2 reference in F1b's interpretation as one seed, preliminary (R-H11 b).
7. State why the MSE rate is labelled preliminary (R-H11 c).
8. Give F1b an explicit status field, as charter §8 requires: "explained / open / superseded".
9. The `active/` lead should open a task for the unexplained abrupt, seed-dependent failure of SOAP on MSE above about 0.02 (role duty).
