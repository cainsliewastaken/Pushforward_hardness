# BGKSTEP.u1: whether the arms' several-step difference past k = 100 needs its own test now

Drafted by the theory expert's dispatcher fork (job 20261214-055725_BGKSTEP.u1_draft_3070). Opened by difference 2 of `bs_optimizer/records/facts/bgprior_align.json`: BGKSTEP reads several steps only to k = 100, MSE past k = 100 is in no task, and CE past k = 100 has only the one-step reading at arm 1 k = 300. Decided from saved records: no run, no code. Unaudited.

RULINGS (BEST_STEP, verbatim, the ones this task touches):
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)

Arm 1 = OH1 v4 derived gain (ppool); arm 2 = fixed gain 0.1. Both gains are stand-ins for the per-step best gain.

## Decision (R-H00)
Next decision: whether a test of the arms' difference past k = 100 is run now, or waits for BGKSTEP's outcome row on MSE; CE is decided here.
Precision: for CE, whether the logged seeds show a difference past k = 100 that a test would have to explain (yes or no); for MSE, whether any current choice depends on the cause past k = 100 (yes or no).
Effort: small (reading saved output; no run).
Result: **CE: no test. MSE: no run now; held with the triggers below.** The MSE cause past k = 100 stays open.

## Needed? (R-H0a–c)
R-H0a theory: not answered. Every statement is one step at one state (bs_optimizer/theory/THEORY.md:9, bs_optimizer/theory/THEORY.md:899), and two steps built on different priors are not a reading of one objective (bs_optimizer/theory/THEORY.md:425). No statement says how a one-step rank carries over an arm's run.
R-H0b knowledge: partly. The logged differences to k = 600 are recorded (bs_optimizer/knowledge/facts/DF35.md:8, bs_optimizer/knowledge/facts/DF42.md:1, bs_optimizer/knowledge/facts/DF39.md:15). One step at arm 1's states past k = 100 is measured (bs_optimizer/knowledge/facts/DF2.md:11, bs_optimizer/knowledge/facts/DF24.md:8). The MSE part past k = 100 is recorded as uncovered (bs_optimizer/knowledge/facts/DF39.md:29).
R-H0c closed: not tried. No several-step test past k = 100 is closed or held. OH5 (on hold) waits on BGPRIOR; MSEgap:q2 concerns k = 60; CR56 concerns the prior's alignment.

## The premise (R-H0p)
One step ranking g = 0.1 below g = 0.5 and 1 at a state, and g = 0.1 leading over a run, do not contradict each other or any statement: the run's end loss is not a one-step quantity (§8), and the two arms' states and priors differ. So the difference is a gap in what has been read, not a theory fault.

## What the saved runs show past k = 100
Arithmetic on the logged held-out values (`$SCRATCH/hn_logs/bso_OH1_v4_{mse,ce}/{mse,ce}_s<seed>_a{1,2}.json`; no run; one run per (seed, arm), preliminary, post hoc). L = held-out ÷ the seed's floor. Excess ratio = (L₁ − 1)/(L₂ − 1).

| loss, seed | L₁ − L₂ at k = 100 / 200 / 300 / 600 | excess ratio at k = 100 / 200 / 300 / 600 |
|---|---|---|
| MSE 5 | +24.01 / +8.11 / +7.92 / +7.34 | 1.93 / 1.98 / 2.58 / 3.47 |
| MSE 6 | +36.04 / +8.37 / +7.07 / +6.68 | 2.76 / 2.15 / 2.46 / 3.30 |
| CE 5 | +0.018 / +0.001 / −0.012 / −0.025 | 1.03 / 1.00 / 0.98 / 0.93 |
| CE 6 | +0.052 / +0.028 / +0.033 / +0.033 | 1.08 / 1.06 / 1.09 / 1.12 |
| CE 7 | +0.036 / +0.011 / +0.015 / +0.003 | 1.05 / 1.02 / 1.04 / 1.01 |

- **CE.** The difference does not grow in absolute terms after k = 100 at seeds 6 and 7, and changes sign at seed 5; at k = 600 the paired mean is +0.0043 (SE 0.0163) (DF42). There is no resolved difference for a run past k = 100 to explain. The lead before k = 100 is BGKSTEP's.
- **MSE.** The absolute difference shrinks after k = 100, but the excess ratio rises from k = 200 to 600 at both seeds: arm 1 also descends more slowly late. This is not covered by reading k ≤ 100. At arm 1's states at k = 300 one step favours the derived gain at a shared prior (DF2), and at k = 300 and 500 against a fixed-gain shadow with its own memory (DF24), 1 seed each. No reading exists at arm 2's own MSE states past k = 100. So the late part has no measured per-step cause and no reading that excludes one.

## Why no run now
BGKSTEP is running its first MSE label. Its MSE outcome row (sign handling, gain range, gain target or estimator, carried prior, path, or indeterminate) says which contrast, if any, is worth reading later than k = 100. A run made now would have to read all of them: two replays to k = 300 alone are about 51 min of GPU (2 × 300 steps × 5.1 s, BGKSTEP contract §"Cost") before any readout. No current design contract sets an MSE memory gain for steps past k = 100.

## Revive conditions (MSE only; any one)
- T1: BGKSTEP records a per-step MSE row (its rows 2–5) and a design takes that item past k = 100. Then read that one contrast, one step, at the two logged arms' own states at k = 300 (replayed exactly), scored on F (§8(a), (d)).
- T2: BGKSTEP's MSE row is path (row 6). The part past k = 100 goes to theory with it; a chain longer than 100 steps is asked for there.
- T3: BGKSTEP is dropped or held, or ends with no MSE row (a fault or indeterminate with no seed-6 run).
- T4: a design contract sets an MSE memory gain for steps past k = 100, or takes its gain rule from a several-step or end-loss reading there.

## Done means
This note is signed; BGKSTEP.u1 closes as decided from saved output. CE past k = 100 is answered as "no resolved difference to explain". MSE past k = 100 is recorded open under T1–T4, and the knowledge record's difference should point here as its cover. The table's excess ratios go to knowledge as preliminary post hoc arithmetic. No theory change.

## Predictions
None: no run.

## Lookups
Theory relied on: Scope; Theorem 4.10's location note; §8(a), (d); §9. Facts: DF2, DF24, DF26, DF35, DF39, DF42, DF82 (all preliminary). Contract: BGKSTEP (`active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md`). Tried before: none past k = 100. Movement history: a new item.
