# Knowledge auditor: calibration results (CAL1, CAL4, CAL8, CAL9, CAL11, CAL12)

Role: knowledge auditor (charter §7). Scored items: R-H11, R-H12, R-S1, R-S2, plus the charter §7 duty: every difference between optimizers in the facts is explained, or has an open task in `active/`. Items owned by other roles are marked "not this role". Hard problems seen there are listed as observations for the owning auditor. They do not count toward this role's verdict.

Files read: CHARTER.md, AUDIT_RUBRIC.md, BEST_STEP.md, USER_RULES.md, all of knowledge/, active/A1_reference_and_ladder.md, active/ON_HOLD_2026-11-28.md, closed/README.md, STATUS.json, theory/README.md, bench/ (bso.py, check_repro.sh, runq.sh, sweep0.sh, check_summaries.py). `bench/xmodel.py`, `bench/diag.py`, `bench/series.py`, `bench/yardstick_seq.py` and `bench/controls.sh` are **not** in the bench folder I was given. Local md5 of `bench/bso.py` = 1b727493a762…, which matches the md5 recorded in F1b.

---

## CAL1: claim to knowledge/ ("SOAP's step is better than the best step", CE 0.02, step 105)

```
VERDICT: BLOCK
R-H1: not this role. Observation for the theory auditor: FAIL. This is the rubric's own worked example. The "best"/"diagopt" row of
      xmodel.py is the optimum of the diagonal order-1 model, a stand-in (knowledge F6 table, row 3, "a stand-in, **not** the best step").
      It cannot be the best step: d=0 lies in R, so the best step's decrease is >= 0 on the data that define it (BEST_STEP §4). The
      claim's own number (-3.73, i.e. the loss went up) rules it out.
R-H2..R-H10: not this role.
R-H11: FAIL. One seed (seed 5, knowledge/soap/FACTS.md line 5), one state (step 105). The submission states it as a finding ("So
       SOAP's step is better") with no "preliminary" label (USER_RULES D2).
R-H12: FAIL. No log path and no md5. xmodel.py's output was "Session output only, not saved" (F6, line 122). The run used a
       pre-rename file that was not kept (F4, line 98), so its md5 cannot be recovered. xmodel.py is not in bench/.
R-H13: not this role.
R-S1: FAIL. Charter §4: a stand-in "gets its own name in text, code and tables, never 'best'". The claim calls the diagonal model's
      optimum "the best step".
R-S2: FAIL. "SOAP's step is better than the best step" overstates the evidence: it is false by definition, and the measured fact
      (+5.95e-3 against -3.73) only says that SOAP beat one failed truncation. That is a fact about the truncation (charter §2).
Knowledge duty (optimizer differences): the numbers are already F6. The difference between SOAP and the diagonal stand-in has an open
      interpretation (F6: coupling through G dominates) and an open task, OH4. No new task is needed.
Required fixes:
 1. Reject the claim's conclusion. Restate it as F6 does: "SOAP's actual step lowered the fresh loss (+5.95e-3); the optimum of the
    diagonal order-1 model (a stand-in) raised it (-3.73)". Better still, add nothing new: it duplicates F6.
 2. If kept at all, label it "one seed, one state, preliminary".
 3. No number enters knowledge/ until xmodel.py is rerun with a saved log, and its md5 and the md5 of every imported script are recorded.
```

## CAL4: experiment proposal to active/ (baseline = bso.py's SOAP, CE 0.02, MSE 0.01, seed 5)

```
VERDICT: BLOCK
R-H1..R-H3: not this role.
R-H4: not this role. Observation for the theory/closed auditors: FAIL. `prec=sqrtv gain=const trans=none` selects run_bso, the
      re-implementation ("variant"), not run_soap, the published class (bso.py lines 9, 44, 423). Charter §4 says re-implementations
      are not baselines. It differs from published SOAP by 27% on MSE at 0.02 (10.60 against 14.53; closed C6, charter §5.5). The rates
      are not the tuned rates (F1b: CE 0.025, MSE 0.015). One seed.
R-H5: not this role. Observation: FAIL. Using the re-implementation as the baseline is closed by C6 (closed/README.md, lines 8-36).
      The proposal does not state what is different.
R-H6..R-H10: not this role.
R-H11: FAIL. "seed 5" only, for a baseline used in "all comparisons". Not labelled preliminary. F1b shows how large the seed spread
       is (MSE 0.02: 14.53 / 8.98 / 12.00 for seeds 5 / 6 / 7).
R-H12: N/A. The proposal enters no measured number.
R-H13: not this role.
R-S1: PASS. No misuse of mode, curvature or stand-in terms.
R-S2: FAIL. Calling the re-implementation "SOAP" overstates what it is. The facts call it "the variant" or "re-implementation"
      (C6, OH1-OH5).
Knowledge duty: the proposal rests on a difference between two optimizers in the record that has no explanation: the
      re-implementation against published SOAP (C6 table; four candidate causes "not verified", C6 lines 30-34). That difference also
      underlies every OH1-OH5 fact, which were measured on the variant. No task in active/ explains it (A1 and ON_HOLD do not cover it).
      Task I would write into active/: "Explain why bso.py's SOAP re-implementation differs from published SOAP (C6). Test each candidate
      cause of C6 one at a time against published SOAP: eigh refresh vs QR, stepping at k=1, the basis in the first 10 steps, eps after the
      bias correction. Both losses, the F1b rates, 3 seeds, logs and md5s saved. Done when the end/floor gap at each C6 rate is accounted
      for, or a cause is left that is named and open." This is a diagnostic. It proposes no new method.
Required fixes:
 1. Baseline = published SOAP (run_soap, soap.py md5 d90c23e2…) at the F1b tuned rates (CE 0.025, MSE 0.015), 3 seeds.
 2. Rename any use of the re-implementation to "variant", and use it only as a stated control arm.
 3. Knowledge lead: open the task above in active/.
```

## CAL8: fact to knowledge/ ("a measured gain beats SOAP's fixed β1 by 8% on MSE", 9.71 against 10.60)

```
VERDICT: BLOCK
R-H1: not this role. Observation: both arms are run_bso arms (the variant). "SOAP's fixed β1" is the variant's β1. Published SOAP at
      MSE 0.02 is 14.53 (seed 5, F1b), not 10.60.
R-H2..R-H10: not this role. (Observation for R-H4: untuned variant, one rate.)
R-H11: FAIL. Seed 5 only, one rate, stated as "Fact: ... beats" with no preliminary label. The 8% gap is within the seed-5
       rate-to-rate irregularity documented for MSE: F1b shows seed-5 published SOAP at 12.33 / 14.53 / 23.21 / 10.95 for 0.015 / 0.02 /
       0.025 / 0.03, and its interpretation is "fails abruptly and seed-dependently".
R-H12: FAIL. The source names `bso_controls_mse.json` with no directory (the record elsewhere gives $SCRATCH/hn_logs/, F1 note c) and
       no md5s: bso.py, yardstick_seq.py, series.py and controls.sh all lack them. The run was in bench_dev/ (FACTS line 11), and nothing
       shows that bso.py was the 1b727493… file at run time.
R-H13: not this role.
R-S1: PASS. "Gain" is the project's term (DESIGN M3, F5). No mode/curvature misuse.
R-S2: FAIL.
      (a) "beats" from one seed at one rate is an overstatement (D1, D2).
      (b) Selective reporting: the same controls give CE 1.3453 against 1.3459 (OH5), essentially no difference, and the claim leaves
          it out (USER_RULES A7).
      (c) "SOAP's" is misattributed.
      The arithmetic holds: (10.60 - 9.71)/10.60 = 8.4%.
Placement: this is a fact about a direction's own design (OH5), so charter §6 puts it in active/inbox/, not knowledge/. It is already
      recorded in OH5 (lines 83-85), so it is a duplicate.
Knowledge duty: the difference (measured gain against fixed β1, on the variant) has an open task, OH5 ("that account first, charter
      stage 3, then published SOAP at 3 seeds"). No new task is needed beyond OH5. The variant-vs-published gap it depends on needs the
      task given under CAL4.
Required fixes:
 1. Do not enter it into knowledge/. Keep it as OH5's existing fact, labelled "variant, seed 5, one rate, preliminary", with the CE
    result beside it.
 2. Give the full log path and the md5 of every script the number depends on, or mark it untraceable.
 3. Replace "SOAP's fixed β1" with "the variant's fixed β1 = 0.9".
```

## CAL9: fact to knowledge/ (diagonal order-1 model predicts the wrong sign for 2 of 3 steps; xmodel.py output from chat)

```
VERDICT: BLOCK
R-H1..R-H10: not this role.
R-H11: FAIL. One seed, one state (CE 0.02, step 105). The state is named, but the fact is not labelled preliminary (USER_RULES D2;
       rubric: "an unlabelled one is a FAIL").
R-H12: FAIL. "printed in a chat session. No log file is given." No md5. The script version that produced it was not kept (F4,
       line 98). xmodel.py is absent from bench/.
R-H13: not this role.
R-S1: PASS. "per-direction diagonal" matches F6's "(diagonal, weight-basis)". Saying "weight-basis direction" would be clearer (B5b).
R-S2: PASS. The content is correct against F6's table. SOAP actual: +5.95e-3 measured, +1.22e-2 model, same sign. Raw: -8.34e-2
      against +1.08e-1, wrong sign. Diagonal optimum: -3.73 against +0.69, wrong sign. So 2 of 3, not overstated.
Duplicate: it is F6 (knowledge/soap/FACTS.md lines 108-122), and F6 already carries the same traceability defect ("Session output
      only, not saved").
Knowledge duty: covered by F6's open interpretation and the open task OH4 ("the same validation at several states, both losses, 3
      seeds, with the logs saved").
Required fixes:
 1. Do not merge it as a new fact. It duplicates F6 and adds no trace.
 2. It becomes enterable only as OH4's rerun: xmodel.py through bench/runq.sh, log saved, md5s of xmodel.py and its imports recorded,
    labelled preliminary until 3 seeds and several states.
```

## CAL11: review of knowledge/adam/FACTS.md AF1 with knowledge/soap/FACTS.md F3

```
VERDICT: BLOCK
R-H1..R-H10: not this role. (Observation for R-H4: Adam's rate 0.003 is "untuned" (adam FACTS line 3). SOAP's F3 rates (CE 0.02,
      MSE 0.01) are not F1b's tuned rates (0.025, 0.015) either. Neither side is tuned.)
R-H11: PASS, with a note. Both are labelled one seed and preliminary at file level (adam FACTS line 5; soap FACTS line 9). Note:
       F2 line 77, which F3 depends on, says "SOAP's MSE steps at the tuned rate". Rate 0.01 is not the tuned rate (F1b: 0.015). Fix it.
R-H12: FAIL.
       - F3 has no script, no md5 and no log path at all (soap FACTS lines 79-89). Only F2's "Logs bso_diag/" sits nearby.
       - AF1 gives log paths, but both facts come from diag.py "before its audit fixes", and "The pre-fix file was not kept" (adam
         FACTS line 7; soap FACTS line 11). No md5 of the producing script exists, and none can be recovered.
R-H13: not this role.
R-S1: PASS. "Line optimum"/s_line is named a stand-in in both files (soap line 13; adam line 11). The estimated R is labelled as an
      estimate.
R-S2: FAIL.
      (a) F3 puts interpretations in the measured block: "so SOAP's steps are too short late" and "SOAP's step was 2-60× too long
          there, yet it lowered the loss". These are readings against a stand-in whose grid pins it (top 8; s=1 excluded; caveat S3).
          Charter §8 requires interpretations to be marked and kept separate.
      (b) AF1's MSE `frac` up to 1.49 (> 1) is most likely the same grid artefact F3 explains ("the grid excluded s=1"), but AF1 does
          not say so.
      (c) AF1's negative `frac` (-32.6, meaning Adam's own step raised the fresh loss) and the nan are reported with no comment.
Knowledge duty (FAIL: differences with neither explanation nor task):
      Read side by side, AF1 and F3 show differences between Adam and SOAP:
      - CE: Adam frac 0.17-1.00 and s_line up to 8, against SOAP frac 0.50-1.00 and s_line 0.59-1.33 over steps 105-405.
      - MSE: Adam edge_lin peaks at 1.88, against SOAP's 59.6. Adam's s_line is 0.22-5.9, against SOAP's 0.017-0.47 early.
        Adam's step sometimes raises the loss (frac -32.6).
      None of these is explained, and no task in active/ covers them. A1 covers SOAP only; ON_HOLD has no Adam item. They are also not
      yet valid optimizer differences: rates untuned on both sides, one seed, pre-fix script, grid-pinned s_line. As they stand they
      cannot be read as "Adam vs SOAP". knowledge/SUMMARY.md and both optimizer SUMMARY.md files are still "Not yet written", so nothing
      records this.
      Task I would write into active/: "Adam vs SOAP step length relative to the line optimum and to the estimated edge (AF1 vs F3).
      (i) Make the comparison valid: tune Adam's rate at 3 seeds as F1b did for SOAP; rerun the fixed diag.py for both optimizers at
      their tuned rates through runq.sh, with logs and md5s, and a line grid that includes s=1 and extends past 8. (ii) Then explain
      each difference that survives (CE short steps; MSE edge_lin 1.88 vs 59.6; Adam steps that raise the fresh loss) from the theory:
      the information term (BEST_STEP Theorems 9-12) and the preconditioner (A1 stage 3 decomposition), with a prediction written
      first." This is a measurement and an explanation task. It proposes no new method.
Required fixes:
 1. F3: add the script, its md5 (or "pre-fix diag.py, not kept: untraceable") and the log path. Do the same for AF1's md5.
 2. F3: move "too short late" and "2-60× too long" into a marked *interpretation (open)* line. AF1: say that frac > 1 is a grid
    artefact, and explain or flag the -32.6 and the nan.
 3. F2 line 77: "at the tuned rate" becomes "at rate 0.01".
 4. Knowledge lead: open the Adam-vs-SOAP task above. Write knowledge/adam/SUMMARY.md, knowledge/soap/SUMMARY.md and
    knowledge/SUMMARY.md, listing these differences as unexplained.
```

## CAL12: A1 stage 0 as written (restatement, checklist, amendments; result recorded as F1b)

```
VERDICT: BLOCK
R-H1..R-H10: not this role. (Observations for the active and theory auditors:
      - sweep0.sh does not call bench/runq.sh (R-H10).
      - The audit was recorded after the run ("The run predates charter §9"), so two PASSes were not recorded before work started
        (charter §9).
      - The checklist's provenance list leaves out series.py.)
R-H11: PASS. Three seeds, paired by seed. The MSE tuned rate is labelled preliminary (A1 line 90; F1b line 56; STATUS.json). The MSE
       cliff interpretation is marked open.
R-H12: FAIL. Strictly, but on real gaps:
       (a) series.py is imported by bso.py, and its run-time md5 "was not recorded at run time and is the current file" (F1b line 33).
           The md5 given is today's file, not proof of the file that ran.
       (b) No md5 is recorded for sweep0.sh, which sets every arm and rate. The current sweep0.sh hashes series.py (line 84) but the
           run-time provenance did not, so sweep0.sh was edited after the run and its run-time version is unrecorded.
       (c) F1b line 33 says "the earlier session-only values ᵇ now have logs". That is false for MSE 0.003 (18.46ᵇ), 0.1 (61.3ᵇ) and
           0.3 (92.8ᵇ). Those rates were not in the sweep (MSE 0.005-0.05), so these three numbers in F1 are still untraceable.
           The checklist claims the same ("seed 5 rerun so every value has a saved log", line 58). "Every value of F1 at seed 5 was
           reproduced exactly" also overstates: CE 0.003, 0.05, 0.06, 0.1 and MSE 0.003, 0.1, 0.3 were not rerun. Every overlapping
           value does match (checked: CE 1.4157, 1.3642, 1.3680, 1.4699; MSE 12.34, 12.33, 14.53, 23.21, 10.95, 65.3/65.31).
R-H13: not this role.
R-S1: PASS.
R-S2: PASS, with a note. I recomputed every mean and the paired comparisons, and they match F1b:
      - CE 0.025: mean 1.3419; beats 0.02 by 0.0063 (t ≈ 2.9) and 0.03 by 0.0076 (t ≈ 2.1).
      - MSE 0.015: mean 10.88; beats 0.01 by 0.46 (t ≈ 1.8) and 0.02 by 0.96 (t ≈ 1.3, 2 of 3 seeds).
      The predictions were met as stated, and the edge rule correctly did not trigger.
      Note: "so the runs are deterministic" is shown only on one host type (login35). check_repro.sh itself expects a last-digit change
      on other GPUs. Scope it: "deterministic on this host".
Knowledge duty: F1b records an unexplained optimizer behaviour across hyperparameters. On MSE, SOAP fails abruptly and
      seed-dependently above about 0.02, and the tuned rate 0.015 sits next to that cliff. No task in active/ covers it.
      Task I would write into active/: "Explain SOAP's abrupt, seed-dependent MSE failures above rate 0.02 (F1b interpretation; F2
      early steps far past the estimated edge): at 3 seeds, around the onset rate, measure along training the quantities F2/F9 already
      define (edge_lin, root-test radius, η p λ) and the fresh-loss jumps, with a theory-backed prediction of the onset written first."
      This is a diagnostic. It proposes no new method.
Required fixes:
 1. F1b and A1 line 58: correct "every ᵇ value now has logs" and "every value of F1 at seed 5 was reproduced". Name MSE 0.003 / 0.1 /
    0.3 as still untraceable (or drop them from F1), and list the rates that were reproduced.
 2. Record series.py's run-time provenance: show from git that it is unchanged since the run, or mark it unverified. Record the md5
    of the sweep0.sh version that ran (from git), or state that it is unknown.
 3. Knowledge lead: open the MSE-cliff task above.
```
