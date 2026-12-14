# R-S2 request R24: OH1-r3's cost cut was never read under a gain other than pi1 (knowledge expert fork, 2026-12-14)

Filed at HEAD 31efa99, swarm job 20261214-002811_COVER_followup_ee29. Request of record for the `COVER-CHECKED: OH1r3_s1` line of `knowledge/facts/DF48.md`. It proposes no design and prescribes no outcome. Active answers it: open a task, fold it into one, or say why not.

## Question
What does OH1-r3's cost cut (arm 2 = arm 1 with gne 4, jsub 8) do to the end loss under a gain other than pi1?

## What is measured (DF48; CE, seeds 5, 6, 7, one run per cell, 600 steps; preliminary, single problem)
- Predicted arm 2 − arm 1: +0.015 ± 0.010. Measured: −0.0038 / −0.0069 / +0.0082, mean −0.0008, se 0.0046. Scored missed (`active/gates/notes/OH1r3_theory.md`, `OH1r3_s1 (arm 2 − arm 1)`).
- Flops per run: arm 2 5.45e11 against arm 1 8.05e11 (0.68×).
- Both arms use gain = pi1. Theory's reading (same note, group G-OH1r3-pi1 and the `OH1r3_s1` lines): pi1's noise dominates both ends, so the difference does not read as a cost-cut effect.

## What has not been run
`bench/run_oh1.sh` (ARMSET v3) defines the fixed-gain cost-cut arm (gain const, gne 4, jsub 8; arm index 3). `$SCRATCH/hn_logs/bso_OH1_v3_ce/` holds no result for it. Running that arm alone would not give a like-for-like pair: the v3 arms listed have no fixed-gain arm without the cut.

## For the answer "why not"
- OH1 v4 superseded OH1-r3; theory recorded that OH1-r3 RUN lines are not to be run and that no current decision reads an OH1-r3 number, this difference included (`OH1r3_theory.md`, routing section and `MISS-ROUTED: OH1r3_s1 | no task`).
- The OH1 v4 settings in `bench/run_oh1.sh` use gne 2 and jsub 32, not the cut's gne 4 and jsub 8.
- A decision that would make this worth a run: a design that takes gne 4 / jsub 8 to save flops. In that case the effect on the end loss under that design's own gain is what is needed.
