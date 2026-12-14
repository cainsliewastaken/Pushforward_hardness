# BGKSTEP.u1: whether the arms' several-step difference past k = 100 needs its own test now

Drafted by the theory expert's dispatcher fork (job 20261214-055725_BGKSTEP.u1_draft_3070). Opened by difference 2 of `bs_optimizer/records/facts/bgprior_align.json`: BGKSTEP reads several steps only to k = 100, MSE past k = 100 is in no task, and CE past k = 100 has only the one-step reading at arm 1 k = 300. Decided from saved records: no run, no code. Unaudited.

RULINGS (BEST_STEP, verbatim, the ones this task touches):
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)

Arm 1 = OH1 v4 derived gain (ppool); arm 2 = fixed gain 0.1. Both gains are stand-ins for the per-step best gain.

## Decision (R-H00)
Next decision: whether a test of the arms' difference past k = 100 is run now, for CE and for MSE, or held until a later result or design needs it.
Precision: yes or no per loss: whether a current choice depends on the gain past k = 100, or (CE) the logged seeds give a resolved paired difference there.
Effort: small (reading saved output; no run).
Result: **no run now, CE and MSE; both held with the triggers below.** Both questions past k = 100 stay open, including R10 (CE).

## Needed? (R-H0a–c)
R-H0a theory: not answered. Every statement is one step at one state (bs_optimizer/theory/THEORY.md:9, bs_optimizer/theory/THEORY.md:900), and two steps built on different priors are not a reading of one objective (bs_optimizer/theory/THEORY.md:425). No statement says how a one-step rank carries over an arm's run.
R-H0b knowledge: partly. The logged differences to k = 600 are recorded (bs_optimizer/knowledge/facts/DF35.md:8, bs_optimizer/knowledge/facts/DF42.md:1, bs_optimizer/knowledge/facts/DF39.md:15). One step at arm 1's states past k = 100 is measured (bs_optimizer/knowledge/facts/DF2.md:11, bs_optimizer/knowledge/facts/DF24.md:8). The MSE part past k = 100 is recorded as uncovered (bs_optimizer/knowledge/facts/DF39.md:29). For CE, R10 (why the derived-minus-fixed end difference changes sign across seeds) is recorded open (bs_optimizer/knowledge/SUMMARY.md:87, bs_optimizer/knowledge/facts/DF42.md:27). Planned and not yet run: BGPRIOR's unconditional label `bgprior_align_mse` (bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md:147).
R-H0c closed: not tried. No several-step test past k = 100 has been run, and none is closed. R10 was once answered "not needed now"; its trigger then fired (bs_optimizer/closed/FOLLOWUP_2026-12-01.md:93). OH5 (on hold) waits on BGPRIOR; MSEgap:q2 concerns k = 60; CR56 concerns the prior's alignment.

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

- **CE.** The absolute difference does not grow after k = 100 at seeds 6 and 7, and changes sign at seed 5. The sign split forms after k = 100: the fixed gain is lower at 3 of 3 seeds at k = 100; over the 50 logged points past k = 100, L₁ − L₂ is positive at all 50 at seed 6, positive at 44 at seed 7 and negative at 40 at seed 5 (one run per (seed, arm); the points within a run are not independent; preliminary). At k = 600 the paired mean is +0.0043 (SE 0.0163) (DF42). That unresolved mean supports no run now. It does not say why the seeds differ.
- **R10 (open).** R10 asks why the CE derived-minus-fixed end difference changes sign across seeds (`knowledge/SUMMARY.md` R10; DF42 "Open"). Its trigger fired and the answer of record was BGKSTEP's CE leg (`active/inbox/2026-12-01_1340_active-admin-am4_followup-answers.md` L52–L54). BGKSTEP reads CE only to k = 100, before the split forms, so it does not by itself answer R10. This note holds the part past k = 100 under C1–C3.
- **MSE.** The absolute difference shrinks after k = 100, but the excess ratio rises from k = 200 to 600 at both seeds: arm 1 also descends more slowly late. This is not covered by reading k ≤ 100. At arm 1's states at k = 300 one step favours the derived gain at a shared prior (DF2), and at k = 300 and 500 against a fixed-gain shadow with its own memory (DF24), 1 seed each. `bgprior_align_mse` (planned, unrun, unconditional) will read, at the saved arm-1 states k = 100 and 300, the free-sign against the same-sign step, J̄(0.1) − J̄(0.5), J̄(0.1) − J̄(1.0) and the carried prior's alignment. No reading exists or is planned at arm 2's own MSE states past k = 100 (BGPRIOR's conditional arm-2 label reads k = 100). So the late part has no measured per-step cause yet and no reading that excludes one.

## Why no run now
BGKSTEP has recorded no MSE outcome row yet. That row (sign handling, gain range, gain target or estimator, carried prior, path, or indeterminate) says which contrast, if any, is worth reading later than k = 100, and `bgprior_align_mse` already covers the arm-1 sign, range and prior readings at k = 300. Arm 1's MSE k = 300 state is saved (`$SCRATCH/hn_logs/bso_BESTGAIN/states_mse/state_k300.pt`, seed 5, DF4), so a reading at both arms would need only arm 2's replay: about 26 min of GPU (300 steps × 5.1 s, BGKSTEP contract §"Cost") before the readout. No current design contract sets a CE or an MSE memory gain for steps past k = 100.

## Revive conditions (any one, per loss)
CE (R10):
- C1: a design contract sets a CE memory gain for steps past k = 100, or its decision depends on the CE derived-vs-fixed difference there.
- C2: a resolved difference appears on another problem (BENCH2) or with more seeds (R10's earlier trigger). Seeds are then added where the decision needs them.
- C3: BGKSTEP is dropped or held or ends with no CE row, or its CE row is one that a design takes past k = 100 (a per-step row, or path).

MSE:
- T1: BGKSTEP records a per-step MSE row (its rows 2–5) and a design takes that item past k = 100. Then take arm 1's reading from `bgprior_align_mse` if it prints that contrast. Read only what is missing, one step: arm 2's own state at k = 300 (replayed exactly), and arm 1's saved `state_k300.pt` for a contrast the label lacks; scored on F (§8(a), (d)).
- T2: BGKSTEP's MSE row is path (row 6). The part past k = 100 goes to theory with it; a chain longer than 100 steps is asked for there.
- T3: BGKSTEP is dropped or held, or ends with no MSE row (a fault or indeterminate with no seed-6 run).
- T4: a design contract sets an MSE memory gain for steps past k = 100, or takes its gain rule from a several-step or end-loss reading there.

## Done means
This note is signed; BGKSTEP.u1 closes as decided from saved output. CE past k = 100, with R10, is recorded open under C1–C3. MSE past k = 100 is recorded open under T1–T4. The knowledge record's difference and R10 should point here as their cover. The table's excess ratios and the CE sign counts go to knowledge as preliminary post hoc arithmetic. No theory change.

## Predictions
None: no run.

## Lookups
Theory relied on: Scope; Theorem 4.10's location note; §8(a), (d); §9. Facts: DF2, DF4, DF24, DF26, DF35, DF39, DF42, DF82 (all preliminary). Knowledge request: R10. Assets: `bso_BESTGAIN/states_mse/state_k300.pt`. Contracts: BGKSTEP (`active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md`), BGPRIOR (`active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md`, label `bgprior_align_mse`). Closed: C-R3 (`closed/FOLLOWUP_2026-12-01.md`). Tried before: none past k = 100. Movement history: a new item.
