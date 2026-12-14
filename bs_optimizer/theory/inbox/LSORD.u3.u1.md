# LSORD.u3.u1: the several-step and end-loss CE effect of the order-2 line scale on OH1 v2's own trajectories (decided from saved output, no run)

Drafted by the theory role (dispatcher fork, job 20261214-105257_LSORD.u3.u1_draft_b730). Unsigned draft for audit. Nothing was run; the readings below are a CPU read of saved json and of `bench/oh1.py` at 8b899a1 (HEAD 3ed6ae0a). Opened from DF95's difference 1 (`records/facts/lsord_ce_r2.json`).

## RULINGS (verbatim, BEST_STEP)
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
- L191 (§8, not proved): "Anything about more than one step or about the final loss."
Both obeyed: order 2 is a truncation of the scale rule, not the best step; every several-step reading here is a measurement, not a theory result.

## Decision (R-H00)
- Next decision this changes: whether a new paired several-step CE chain (order-1 against order-2 line scale) is queued, or the effect is taken from the saved runs and no run is queued. Taken: no run.
- Precision: per seed (5, 6, 7), the sign of arm 3 minus arm 1 at equal steps (600) and at equal flops (SOAP's total, 3.75e11); and whether the equal-steps mean is 2 SE from zero over the three seeds (a convention, §8(e); n = 3).
- Effort: small, because no run and no code are needed.
- Stop: the reading below. It changes no order rule: the one-step rule stays (Proposition 5.13; DF95 reads keep order 1 on CE), and it is not revised from an end loss.

## Needed? (R-H0)
- R-H0a theory: NOT ANSWERED. BEST_STEP §8 proves nothing about more than one step or the final loss; `theory/THEORY.md` L740 states the same scope for Proposition 5.13.
- R-H0b knowledge: PARTLY. DF50 (`knowledge/facts/DF50.md` L11, L13, L17) measures the two arms on their own trajectories, seeds 5, 6, 7, one run per cell, preliminary. It does not test the difference against the seed spread. DF95 (L21) records that the sign is not consistent and is not tested there. The reading below adds the test from the same saved output.
- R-H0b products: reused: `$SCRATCH/hn_logs/bso_OH1_v2_ce/`, `bso_OH1_v2_ce_s6_r3/`, `bso_OH1_v2_ce_s7_r3/` (summary.txt; ce_s*_a1.json, a3.json with `hl` and `diag`). Made: nothing.
- R-H0c closed: TRIED. These runs belong to OH1, closed by the owner (`closed/INDEX.md` L16). The MSE side of the question is LSORD.u1, on hold inconclusive (`closed/INDEX.md` L37). Nothing is rerun.

## Lookups
- Theory relied on: BEST_STEP §8 (L191: nothing about more than one step or the final loss); `theory/THEORY.md` "Scope of 5.13 over several steps" (L740), Proposition 5.13 (L731, one step) and §8(e) (L905, "2 SE" is a convention). New mathematics submitted: none.
- Facts used, all preliminary: DF49 (MSE, seeds 5, 6, 7), DF50 (CE, seeds 5, 6, 7), DF95 (CE, 1 seed, one step), DF69 (MSE, 1 seed, one step), DF54 (re-implementation era, pi1, seed 5; its line-order grid is prior work only). Assets reused: the `knowledge/ASSETS.md` rows of `bso_OH1_v2_ce`, `bso_OH1_v2_ce_s6_r3`, `bso_OH1_v2_ce_s7_r3` (L29, L135); `bench/oh1.py` at 8b899a1 (seed 5 ran at 5b3ebbe; the file is the same at both commits). Facts and assets this task produces: no new fact id (readings for DF50 below); no asset.
- Tried before: OH1, closed (`closed/INDEX.md` L16); LSORD.u1, on hold (`closed/INDEX.md` L37), and RUN.u5, on hold under it (`theory/THEORY.md` L743); LSORD.u2 (one-step, pooled-gain direction, MSE); LSORD.u3 (one step, CE, DF95); DF54's grid. What is different: the CE several-step difference of DF50 is read against the three-seed spread.
- Movement history checked: opened from DF95 difference 1 (stuck loop: no).

## The reading (post hoc; CE; one run per (arm, seed); preliminary)
Arm 1 = jvp (order-1 quadratic scale), arm 3 = line, k = 2. Values are end over floor (DF50); lower is better; difference = arm 3 minus arm 1.

| seed | equal steps: jvp / line | difference | equal flops (@Fsoap): jvp / line | difference |
|---|---|---|---|---|
| 5 | 1.3321 / 1.3309 | -0.0012 | 1.6000 / 1.6467 | +0.0467 |
| 6 | 1.2900 / 1.2964 | +0.0064 | 1.5270 / 1.5649 | +0.0379 |
| 7 | 1.3016 / 1.3281 | +0.0265 | 1.5660 / 1.6052 | +0.0392 |

- **Equal steps** (arm 3 spends 4.58 and arm 1 3.88 times SOAP's total flops): mean difference +0.0106, SE 0.0083 (sd over the three seeds / √3), 1.28 SE from zero. **Not resolved**: seed variation alone is not excluded, and a zero effect is not shown. The order-2 arm is lower at 1 of 3 seeds.
- **Equal flops**: the order-2 arm is higher at 3 of 3 seeds (mean difference +0.0413, SE 0.0027 over three seeds). This is the arms' end at one flop total, not a per-step or a theory result.
- **Along the run** (`hl` column 2, arm 3 over arm 1, 60 checkpoints every 10 steps; checkpoints of one run are not independent): seed 5 is below 1 at 31 of 60, changing side repeatedly, within 0.45 % at the listed k (10, 50, 100, 200, 300, 400, 500, 550, 590, 600); seed 6 below 1 at 1 of 60 (1.0048 at k = 600); seed 7 at 0 of 60 (1.0207 at k = 600).
- **The two arms do not differ by the order alone on CE** (by inspection of `bench/oh1.py` at 8b899a1): (a) the jvp scale is the minimiser of a quadratic model of the loss (softmax curvature, order 1 in the outputs), while the k = 2 line arm minimises the batch cross-entropy of the order-2 output series; (b) the jvp arm takes negative scales (5 / 8 / 5 of 60 logged steps at seeds 5 / 6 / 7), where the line arm, searching positive scales, took 0 at 5 / 6 / 5 of its 60 logged steps. The two runs' trajectories part, so these are not the same steps. So arm 3 minus arm 1 is not an order-2 minus order-1 line effect; DF95's one-step pair (line k = 2 against line k = 1) is.
- Cap counts use different thresholds (line: scale > 0.98 · top; jvp: scale > top) and are not compared.

**Answer to the opened question.** At equal steps the end-loss difference is within the seed spread of three seeds. At equal flops the order-2 line arm ends behind the jvp arm at all three. Neither isolates the order, because of (a) and (b).

**Not explained.** Why the difference has these values, and why the per-step CE result differs from MSE, where the order-2 arm ends lower at every seed (DF49). On MSE the two arms differ by the order and by negative steps only (LSORD.u1).

**State of the cause.** This task closes the reading. The cause of the several-step difference on CE is on hold, inconclusive, not closed. What would settle it: a paired several-step chain of line k = 1 against line k = 2 (same scale rule otherwise, same seeds and data), with seeds enough for the difference's 2 SE; no open decision uses it (OH1 is closed; the current order rule is Proposition 5.13 with DF95 and DF69).

**Revive.** A design contract that needs the several-step CE order effect or its cause, or whose order choice depends on it.

## Predictions
None: no run.

## Done means
Signed, the task closes as decided from DF50 and the saved run folders; no run, no code. The closed role records the cause as on hold, inconclusive, with the revive condition, in `closed/INDEX.md`, in the commit that changes the task's state.

## New readings for DF50 (for the knowledge role; theory does not write knowledge/inbox)
The reading section above (table, equal-steps mean and SE, equal-flops count, along-run counts, the two extra differences between the arms (a), (b)). Sources: the three run folders above; code `bench/oh1.py` at 8b899a1.

OWED: add the LSORD.u3.u1 readings to DF50 (section "New readings for DF50") | knowledge | none
OWED: closed/INDEX.md line for the LSORD.u3.u1 cause, on hold inconclusive, with its revive condition | closed | none
