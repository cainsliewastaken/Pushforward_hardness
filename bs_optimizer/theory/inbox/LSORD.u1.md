# LSORD.u1: the several-step and end-loss MSE effect of the order-2 line scale on OH1 v2's own trajectories (decided from saved output, no run)

Drafted by the theory role (dispatcher fork, job 20261214-032000_LSORD.u1_draft_3f4f). Unsigned draft for audit. Nothing was run; the readings below are a CPU read of saved json and code at 8b899a1.

## RULINGS (verbatim, BEST_STEP)
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
- L191 (§8, not proved): "Anything about more than one step or about the final loss."
Both obeyed: order 2 is a truncation of the scale rule, not the best step; every several-step reading here is a measurement, not a theory result.

## Decision (R-H00)
- Next decision this changes: whether a new paired several-step MSE chain (order-1 against order-2 line scale) is queued, or the effect is taken from the saved runs and no run is queued.
- Precision: the sign of the end-loss difference at each of seeds 5, 6, 7, at two budgets: equal steps (600; the line arm spends 4.58 and the jvp arm 3.88 times SOAP's total flops) and equal flops (SOAP's total, 3.75e11; DF49 column @Fsoap). Order 2 is lower at 3 of 3 seeds at equal steps and at 1 of 3 at equal flops. The saved runs give both.
- Effort: small, because no run and no code are needed.
- Stop: the reading below. It changes no order rule: LSORD's per-loss rule (Proposition 5.13, one step) is unchanged, and it is not revised from an end loss.

## Needed? (R-H0)
- R-H0a theory: NOT ANSWERED. BEST_STEP §8 (L191) proves nothing about more than one step or the final loss; Proposition 5.13 is a one-step rule. So the several-step effect can only be measured.
- R-H0b knowledge: MEASURED. DF49 (knowledge/facts/DF49.md L4, L11, L13, L16): OH1 v2 on MSE, seeds 5, 6, 7, 600 steps, on the arms' own trajectories; one run per cell, preliminary.
- R-H0b products: reused: `$SCRATCH/hn_logs/bso_OH1_v2_mse_s{5,6,7}/` (summary.txt; mse_s*_a1.json, a3.json with `hl` and `diag`). Made: nothing.
- R-H0c closed: TRIED. These runs belong to OH1, closed by the owner (closed/INDEX.md L16; scope "this task only, no research avenue", no revive condition). Nothing is rerun.

## Lookups
- Theory: BEST_STEP §8; Proposition 5.13; Lemma 3.5(1) (a scale read on the next training batch is outside the theory's setting; both arms do this). No new mathematics.
- Facts: DF49 (end losses), DF69 (one step at OH1 v4 states: order 2 not ahead under either cap). Both preliminary.
- Request: R23 (a) (`active/inbox/2026-12-01_1315_knowledge-admin-km3_R-S2-request-R23.md`).

## The reading
**End loss** (end ÷ floor, DF49; lower is better).

| seed | jvp (order 1) | line, order 2 | difference |
|---|---|---|---|
| 5 | 5.2880 | 4.3353 | 0.9527 |
| 6 | 7.5699 | 3.6367 | 3.9332 |
| 7 | 5.6717 | 4.9297 | 0.7420 |

**Equal flops** (SOAP's total, 3.75e11; DF49 @Fsoap, held-out ÷ floor).

| seed | jvp (order 1) | line, order 2 | lower |
|---|---|---|---|
| 5 | 23.0247 | 25.0708 | jvp |
| 6 | 22.0220 | 13.6129 | line |
| 7 | 16.0514 | 18.1510 | jvp |

So on v2's own trajectories the order-2 arm ends lower at 3 of 3 seeds per step (600 steps each, at 1.18 times the jvp arm's flops) and at 1 of 3 seeds at SOAP's total flops. The per-step reading is not an accuracy-per-flop result and is not a ground for choosing order 2. The several-step effect of these arms is what LSORD did not test.

**Along the run** (post hoc; `hl` column 2, order-2 arm ÷ jvp arm, 60 checkpoints every 10 steps). The ratio is below 1 at every checkpoint from k = 70 to 600 at all three seeds. At k = 50 / 100 / 600: seed 5 0.986 / 0.813 / 0.820; seed 6 0.924 / 0.383 / 0.481; seed 7 1.022 / 0.762 / 0.869.

**What differs between the two arms** (`bench/oh1.py` at 8b899a1, by inspection). Both read the scale on the same kind of batch, with the same direction rule, gain and order-24 cap rule, and no decay. On MSE the order-1 line minimiser on [0, top] is the jvp scale clipped below at 0. So the arms differ by the order, and by negative jvp steps, of which there are none at the 60 logged steps (every 10th) of each seed; the unlogged steps were not read. The two `capped` counts use different thresholds (line: η > 0.98·top; jvp: η > top) and are not compared.

**Not explained.** Why order 2 ends lower over many steps while one step at four OH1 v4 states is not ahead (DF69). The two readings are on different states (v4 against v2) and different horizons, so they do not contradict each other. v2 saved no states and logs one scale per step, so the per-step pair on v2's own states has not been read. This contract does not read it: no open decision uses it (OH1 is closed; the current order rule is LSORD's). R23 (a) stays recorded as unexplained on MSE.

**State of the cause.** This task closes the reading only. The cause (R23 (a): why the order-2 arm ends lower per step on MSE over several steps) is on hold, inconclusive, not closed. What would settle it: first the per-step pair at v2's own states (a replay of the two arms at the three seeds that reads both scales at the same state; saved arm times 40–46 s each), then, if that does not account for the end difference, a paired several-step chain.

**Revive.** A design contract that needs the cause of this gap, or whose order choice depends on the several-step MSE effect.

## Predictions
None: no run.

## Done means
Signed, the task closes the reading as decided from DF49 and the saved run folders; no run, no code. The cause stays on hold, inconclusive (above). In the commit that changes the task's state, the closed role writes that line, with the revive condition, into closed/INDEX.md.

## New readings for DF49 (for the knowledge role; theory does not write knowledge/inbox)
Labels oh1_v2_mse_s5, oh1_v2_mse_s6, oh1_v2_mse_s7. MSE; seeds 5, 6, 7; one run per cell; preliminary; post hoc. Sources: `$SCRATCH/hn_logs/bso_OH1_v2_mse_s{5,6,7}/`, code at 8b899a1, DF49.
- Held-out line ÷ jvp at equal steps is below 1 at every checkpoint from k = 70 to 600 at all three seeds; at k = 50 / 100 / 600: seed 5 0.986 / 0.813 / 0.820, seed 6 0.924 / 0.383 / 0.481, seed 7 1.022 / 0.762 / 0.869.
- No negative jvp scale at the 60 logged steps of any seed (unlogged steps not read).
- By inspection of `bench/oh1.py`, on MSE the two arms differ by the order of the line scale and by negative jvp steps.
- End ÷ floor, line against jvp: lower at 3 of 3 seeds at equal steps (line 4.58, jvp 3.88 SOAP flops); at SOAP's total flops (@Fsoap) 25.0708 / 23.0247, 13.6129 / 22.0220, 18.1510 / 16.0514, lower at 1 of 3.

OWED: add the LSORD.u1 readings to DF49 (section "New readings for DF49") | knowledge | none
OWED: closed/INDEX.md line for the LSORD.u1 cause, on hold inconclusive, with its revive condition | closed | none
