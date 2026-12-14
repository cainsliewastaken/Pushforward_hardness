# BENCH2.u1: why published SOAP takes 2.4–2.6 times Adam's wall time per step when the counted F/step are within 6 %

Drafted by the theory expert's dispatcher fork (job 20261214-104248_BENCH2.u1_draft_3e28). Opened by difference 1 of `bs_optimizer/records/facts/b2_timing.json` (fact F26). Decided from saved output and the code: no run, no code. SOAP, Adam and Muon are reference points; no ranking. HEAD 97ac3a7e.

RULINGS (BEST_STEP, verbatim, the one this task touches):
- "Anything about more than one step or about the final loss." (§8, not proved)

## Restatement
Goal: the highest accuracy per flop, no bar. F26 reads s/step of SOAP / Adam / Muon as 0.0336 / 0.0129 / 0.0195 (cls), 0.1425 / 0.0587 / 0.0940 (lm) and 0.0468 / 0.0189 / 0.0250 (dyn): SOAP ÷ Adam 2.60, 2.43, 2.48 and SOAP ÷ Muon 1.72, 1.52, 1.87. This task asks why, and whether the answer is worth a measurement.

## Decision (R-H00)
Next decision: whether a GPU profile is run to attribute SOAP's wall-time gap, or not.
Precision: yes or no; no new number is needed.
Effort: small (arithmetic on the saved log and a reading of `soap.py`; no run).
Result: **not run.** Designs are judged per flop (matrix products), wall time is not a flop count, and no current decision reads the cause. The one use of the seconds (the BENCH2 sweep-time rule) reads them as measured and needs no breakdown.

## Needed? (R-H0a–c)
R-H0a theory: partly. THEORY §5.11b gives the matrix-product count of the published SOAP step, including what FL1 leaves out (bs_optimizer/theory/THEORY.md:633, bs_optimizer/theory/THEORY.md:634). No statement gives seconds.
R-H0b knowledge: partly. F26 measures the seconds and records that no fact explains the gap (bs_optimizer/knowledge/facts/F26.md:21). No fact times a part of a step.
R-H0c closed: not_tried. No closed direction asks it.

## The premise (R-H0p)
The ratios hold as readings: one 50-step run per cell, seed 5, on a GPU another user's process held at 97 % utilisation (F26). They are not established for an unshared GPU. "Within 6 %" is of the counted F/step; SOAP's uncounted factor update adds 0.0147 / 0.0409 / 0.0028 F/step.

## What the saved output and the code settle
F and F/step are the log's (`$SCRATCH/hn_logs/node/b2_timing.log`, md5 3f1fb765).

**1. The extra matrix-product volume does not set the gap [arithmetic on the log].**

| | cls | lm | dyn |
|---|---|---|---|
| SOAP − Adam, ms/step | 20.7 | 83.8 | 27.9 |
| SOAP's matmuls above 3 F, counted + factor update, F/step | 0.075 | 0.216 | 0.019 |
| rate those would need to fill the gap, GFLOP/s | 9.6 | 155 | 1.4 |
| Adam's whole-step rate, 3 F ÷ s/step, GFLOP/s | 615 | 3080 | 336 |

At Adam's whole-step rate the extra products would take 0.3, 4 and 0.1 ms: 1.6 %, 5 % and 0.4 % of the gap. The other uncounted products (2 of the 6 cubic products of a refresh, §5.11b) are smaller still. This does not say what a small product costs, only that the gap does not follow flop volume.

**2. SOAP issues many separate GPU operations [count from `soap.py` md5 d90c23e2].** Per step each preconditioned side makes 5 `tensordot` calls (4 rotations and 1 Gram). Sides: cls 14 (each conv kernel has 4), lm 51, dyn 10; so 70, 255 and 50 calls per step, one tensor after another, and every 10 steps one QR per side with its index selections and three products. Step 1 runs one `eigh` per side, inside the 50-step average. If the whole gap were these calls it would be 0.30, 0.33 and 0.56 ms per call.

**3. The cause is not identified [open].** Per-launch overhead, the factorisations and their host synchronisation, elementwise work, the step-1 `eigh` and time-slicing against the other process are all inside `s/step`, which is the only time the log records. Items 1 and 2 are consistent with a fixed cost per operation; they do not show it. No output on disk separates them.

## Why it is not measured
A profile would name the slow operations of this implementation on this GPU. It changes no flop count and no accuracy-per-flop comparison, and nothing about a design's step. Revive: (T1) a contract or an owner ruling compares designs by wall time; or (T2) a run cannot be fitted into its time or allocation and the proposed remedy is in SOAP's execution. Then the measurement is one profiled 50-step line per optimizer and problem on an unshared GPU, with step 1 reported apart; it needs a changed harness and a code audit. Not authorised by this note.

## Done means
This note is signed; BENCH2.u1 closes as decided, without an explanation, from the saved log. The difference stays recorded as open with revive T1–T2, so that it opens no further task without a new fact. No theory statement changes.

## Predictions
None: no run.

## Lookups
Theory relied on: §5.11b (rows 7a–7c, "The published SOAP step"), Proposition 5.11a. Facts: F26 (preliminary), F24, F25 (timing fields only, no breakdown). Code read: `bench/bench2.py` md5 9a052031, `bench/sweepB2.sh`, published `soap.py` md5 d90c23e2. Tried before: none in `closed/`.
