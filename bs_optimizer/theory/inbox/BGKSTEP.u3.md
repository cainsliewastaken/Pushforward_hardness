# BGKSTEP.u3: whether the squared-error states past k = 100 need their own test now

Drafted by the theory expert's dispatcher fork (job 20261214-110321_BGKSTEP.u3_draft_b618). Opened by difference 2 of `bs_optimizer/records/facts/bgprior_align_mse.json`: one step at a shared prior ranks g = 0.1 below g = 0.5 and 1 on MSE (DF97, DF2) while the fixed gain 0.1 ends far lower on the arms' own runs (DF39); BGKSTEP runs from θ_0 to t = 100 only. Decided from saved records: no run, no code. Unaudited.

RULINGS (BEST_STEP, verbatim, the ones this task touches):
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)

Arm 1 = OH1 v4 derived gain (ppool); arm 2 = fixed gain 0.1. Both gains are stand-ins for the per-step best gain.

This is the squared-error half of BGKSTEP.u1 (signed, `theory/inbox/BGKSTEP.u1.md`, md5 7ea44bf5), opened again from a newer record. Its decision and its triggers T1–T4 stand. What is added here is what has been read since.

## Decision (R-H00)
Next decision: whether a test of the two arms' MSE states past k = 100 (arm 2's own state and prior at k = 300, or a chain longer than 100 steps) is run now, or stays held under BGKSTEP.u1's T1–T4.
Precision: yes or no: whether a trigger T1–T4 has fired, or DF97 or DF88 changes what a later reading would be used for.
Effort: small (reading saved records; no run).
Result: **no run now. The difference past k = 100 stays open, held under T1–T4 as in BGKSTEP.u1.** No new trigger.

## Needed? (R-H0a–c)
R-H0a theory: not answered. Every statement is one step at one state (theory/THEORY.md L9), and two steps built on different priors are not a reading of one objective (L439). No statement carries a one-step rank over a run (L443).
R-H0b knowledge: partly. Arm 1's states past k = 100 have one-step readings at a shared prior (knowledge/facts/DF2.md L11; knowledge/facts/DF97.md L30). The arms' own-run difference to k = 600 is logged, and its part past k = 100 is recorded uncovered (knowledge/facts/DF39.md L29). Arm 2's own state and prior past k = 100 are not read.
R-H0c closed: not tried. No several-step test past k = 100 has been run. BGKSTEP.u1 decided on 2026-12-14 not to run one now and left the question open with triggers (theory/THEORY.md L443).

## The premise (R-H0p)
A one-step rank at a state and a different ordering of the two arms' end losses contradict no statement: the end loss is not a one-step quantity, and the arms' states and priors differ. The difference is a gap in what has been read, not a theory fault. The 600-step end difference stays outside any one-step reading; no reading at a saved state closes it.

## What has been read since BGKSTEP.u1's records
- **DF97** (`bgprior_align_mse`, seed 5, 1 seed, preliminary; arm 1's states). At k = 300 the carried prior is downhill on F (α = 1.33, SE 0.097), J̄(0.1) − J̄(0.5) = 0.0184 (SE 0.0020), J̄(0.1) − J̄(1) = 0.0139 (SE 0.0022), and one signed scale suffices. So at arm 1's own prior at k = 300, neither the sign handling nor the gain range reverses the one-step rank. This is the arm-1 reading that BGKSTEP.u1's T1 names: if T1 fires, only arm 2's state is missing.
- **DF88** (`bgkstep_mse_a12`, 1 seed, preliminary). Both arms replayed to t = 100 with states saved. No state past t = 100.
- **Not yet read:** BGPRIOR part 3 (arm 2's own prior at k = 100, `bgprior_align_mse_a2`) and BGKSTEP's MSE readouts and rows. Part 3 is owed under BGPRIOR's contract (its condition, outcome (a) at every resolved MSE state, is met by DF97) and is not part of this task. It reads k = 100, not past it.

## The triggers, checked
| trigger (BGKSTEP.u1) | state on 2026-12-14 |
|---|---|
| T1: BGKSTEP records a per-step MSE row and a design takes that item past k = 100 | not met: no MSE row recorded |
| T2: BGKSTEP's MSE row is path | not met: no row |
| T3: BGKSTEP is dropped or held, or ends with no MSE row | not met: its MSE readout labels are still to run |
| T4: a design contract sets an MSE memory gain for steps past k = 100, or takes its gain rule from a several-step or end-loss reading there | not met: D4MSE.m1 reads one step at k = 150–550 to choose the gain target of a later design; it sets no gain over a run. The design contract that does would fire T4 |

## Why not read arm 2 at k = 300 now
It needs a replay of arm 2 to k = 300 (about 15 min of GPU at 3.09 s/step, BGPRIOR rev 5 run table) and a readout (about 4 min). The result would be one more one-step reading at one seed, at a state and prior arm 1 does not share. It cannot say why the run's end differs, and no current choice reads it. BGKSTEP's MSE row decides which contrast, if any, is worth reading there.

## Done means
Signed, BGKSTEP.u3 closes as decided from saved output. The difference past k = 100 is recorded open under BGKSTEP.u1's T1–T4; the knowledge record of difference 2 points to BGKSTEP.u1 and this note as its cover. No theory change.

## Predictions
None: no run.

## Lookups
Theory relied on: Scope (L9); Theorem 4.10's location note (L439); the BGKSTEP.u1 entry (L443). Facts: DF2, DF39, DF88, DF97 (all preliminary). Contracts: BGKSTEP rev 6 (`active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md`), BGPRIOR (`active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md`), D4MSE.m1 (`active/inbox/2026-12-14_D4MSE.m1.md`), BGKSTEP.u1. Tried before: none past k = 100.
