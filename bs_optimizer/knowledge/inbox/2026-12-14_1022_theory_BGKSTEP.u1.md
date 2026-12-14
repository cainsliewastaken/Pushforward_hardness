# BGKSTEP.u1: OH1 v4 derived-gain against fixed-gain arms past k = 100, read from the logged runs

Fact submission (task BGKSTEP.u1; signed derivation `theory/inbox/BGKSTEP.u1.md`, md5 7ea44bf55e87b01b07436ca34b33f181; audits active, closed, knowledge PASS). Statement in THEORY, after Theorem 4.10. Decided from saved output: no run, no code change.

**Labels:** preliminary, single problem, one run per (seed, arm), post hoc (not a prediction); the points within a run are not independent; a training-run reading, not a theory statement; no ranking of optimizers. Arm 1 = OH1 v4 derived gain (ppool), arm 2 = fixed gain 0.1; both gains are stand-ins for the per-step best gain.

## Definitions

L = held-out ÷ the seed's floor. Excess ratio = (L1 − 1)/(L2 − 1).

## Table

| loss, seed | L1 − L2 at k = 100 / 200 / 300 / 600 | excess ratio at k = 100 / 200 / 300 / 600 |
|---|---|---|
| MSE 5 | +24.01 / +8.11 / +7.92 / +7.34 | 1.93 / 1.98 / 2.58 / 3.47 |
| MSE 6 | +36.04 / +8.37 / +7.07 / +6.68 | 2.76 / 2.15 / 2.46 / 3.30 |
| CE 5 | +0.018 / +0.001 / −0.012 / −0.025 | 1.03 / 1.00 / 0.98 / 0.93 |
| CE 6 | +0.052 / +0.028 / +0.033 / +0.033 | 1.08 / 1.06 / 1.09 / 1.12 |
| CE 7 | +0.036 / +0.011 / +0.015 / +0.003 | 1.05 / 1.02 / 1.04 / 1.01 |

Logged points past k = 100 (50 per seed): CE L1 − L2 is positive at 50 (seed 6), positive at 44 (seed 7), negative at 40 (seed 5). MSE L1 − L2 is positive at 50 of 50 at seeds 5 and 6.

## Reading

- CE: the fixed gain is lower at 3 of 3 seeds at k = 100; the sign split over seeds forms after k = 100. The end difference is unresolved (DF42); that does not say why the seeds differ (R10, still open).
- MSE: the absolute difference shrinks after k = 100 while the excess ratio rises from k = 200 to 600 at both seeds: arm 1 also descends more slowly late. No per-step cause of the late part is measured, and none is excluded. Beside this: DF26 (seed 5, 1 seed) carries the end gap by the gain's level, not by ppool's per-step noise.
- One step at CE k = 300 favours the larger gain (DF82, J(0.1) − J(0.5), 1 seed): one state, not the run.

## Sources

- `$SCRATCH/hn_logs/bso_OH1_v4_{mse,ce}/{mse,ce}_s<seed>_a{1,2}.json`, `res[0].hl` ÷ `floor`. Commits: MSE d079e83 (DF39); CE a1_s5 199fa2f, a1_s6 e3a7e8f, a1_s7 8e1151e, a2_s5 6c3faca, a2_s6 d601223, a2_s7 8e1151e (DF42). MSE seed 7 has no run output.
- The table and counts were recomputed at the merge from those files (login node, read only) and match the derivation.
- Assets reused: the OH1 v4 logs; none made.

## Open

- CE past k = 100, with R10 (stays REQUESTED): held under C1–C3. MSE past k = 100 (the R14 part, stays REQUESTED): held under T1–T4. The triggers are written in the THEORY bullet; the hold needs a `closed/INDEX.md` line (closed role; audits of the note, wording).
