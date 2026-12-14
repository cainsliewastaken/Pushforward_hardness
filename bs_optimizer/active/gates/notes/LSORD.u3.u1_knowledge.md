# LSORD.u3.u1: knowledge audit (knowledge role, dispatcher fork, job 20261214-105922_LSORD.u3.u1_audit_b5ef, 2026-12-14)
CONTRACT: bs_optimizer/theory/inbox/LSORD.u3.u1.md md5 501a79f665dc26025ced7197deaa9937 (verified)
HEAD: 3095a914 (job); files read at 3d65f235

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: order 2 is named a truncation of the scale rule; neither arm is called the best step.
L191 (not proved): "Anything about more than one step or about the final loss." Obeyed: every several-step reading is stated as a measurement, and no order rule is revised from it.

## First item, R-H0b: PARTLY_MEASURED
INDEX and ASSETS read for line-scale order comparisons: DF49 (MSE, not this leg), DF50 (the two CE arms at seeds 5, 6, 7), DF95 and DF69 (one step, other states), DF54 (variant grid, seed 5, pi1: line k = 2 / 4 / 8 and jvp arms, no order-1 line arm). DF50 holds the end values and differences; the SE over seeds, the along-run counts and the two further differences between the arms are new readings of the same saved output. Nothing is rerun and no product is remade.

## Numbers checked against the saved files (CPU read, shifter)
- Table: equal to DF50 rows 1 and 3 and to the three summary.txt files. Equal steps mean +0.0106, SE 0.0083, 1.28 SE; equal flops mean +0.0413, SE 0.0027: recomputed.
- Held-out column of `hl`, arm 3 below arm 1: 31 / 1 / 0 of 60; ratio at k = 600 is 1.0048 (seed 6), 1.0207 (seed 7); seed 5 at the listed k within 0.45 %: recomputed.
- Negative jvp scales 5 / 8 / 5 and zero line scales 5 / 6 / 5 of the logged steps; flops 3.88 and 4.58 times 3.75e11: recomputed.
- Code: seed 5 ran at 5b3ebbe, seeds 6 and 7 at 8b899a1. `bench/oh1.py` is the same at both (md5 79edf874 at 8b899a1 and in all three provenance.txt), so differences (a) and (b) hold for all three seeds.

## Findings
K1 (must). No `## Lookups` section (WORKER_GUIDE section 4; SWARM_SETUP: a missing Lookups section is a FAIL; the same finding blocked LSORD.u3 v1). Facts are cited in the text without a Lookups list of their labels, assets and prior tries. No reading, number or decision changes.
Fix: add `## Lookups`: theory relied on (THEORY.md "Scope of 5.13 over several steps", Proposition 5.13; BEST_STEP section 8); facts with labels DF49, DF50, DF95, DF69, DF54 (all preliminary; DF54 also re-implementation, pi1); assets reused: the ASSETS rows of bso_OH1_v2_ce, _s6_r3, _s7_r3, with bench/oh1.py at 5b3ebbe / 8b899a1; assets produced: none; tried before (OH1 closed; LSORD.u1, RUN.u5 on hold; LSORD.u2, LSORD.u3); movement history (DF95 difference 1; no loop).

Notes (not blocking):
- N1: "New readings for DF50" names only 8b899a1; name 5b3ebbe for seed 5.
- N2 (knowledge role, with the DF50 addition): the ASSETS row of these folders lists summary tables only; add the per-arm json (`hl`, `diag`), which this reading used.

## Row
R-H0b+: PASS. No estimate of a measured quantity enters a decision.
R-H2: PASS. No estimate is stated as a theory quantity; the jvp and line models are labelled.
R-H11: PASS. 3 seeds, one run per cell, labelled preliminary and post hoc.
R-H12: PASS. Run folders and the code commit are named (seed 5's commit: N1).
R-H14: PASS. Opened from DF95 difference 1; no move back.
R-H15: PASS. No new difference between optimizers; the CE order difference between our arms stays on hold with what would settle it, and R23 stays in knowledge/SUMMARY.md.
R-S1: PASS. R-S2: PASS. "Not resolved" is stated with "a zero effect is not shown".
R-H0p on this row: PASS. No order is called the best step, no reference is a bar.

QUOTE: bs_optimizer/theory/inbox/LSORD.u3.u1.md | R-H0b products: reused:
QUOTE: bs_optimizer/theory/inbox/LSORD.u3.u1.md | DF95 (L21) records that the sign is not consistent and is not tested there
QUOTE: bs_optimizer/theory/inbox/LSORD.u3.u1.md | **Not resolved**: seed variation alone is not excluded, and a zero effect is not shown

R-H0b: PARTLY_MEASURED
ROW: FAIL
VERDICT: BLOCK (K1)

# LSORD.u3.u1: knowledge audit, revised contract (knowledge role, dispatcher fork, job 20261214-112528_LSORD.u3.u1_audit_e080, 2026-12-14)
CONTRACT: bs_optimizer/theory/inbox/LSORD.u3.u1.md md5 6947d8649b2248171ff4ab00a0942cf3 (verified)
HEAD: b75f25be

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: order 2 is named a truncation of the scale rule; neither arm is called the best step.
L191 (not proved): "Anything about more than one step or about the final loss." Obeyed: every several-step reading is stated as a measurement, and no order rule is revised from it.

## First item, R-H0b: PARTLY_MEASURED
The diff from md5 501a79f6 (96b981d1 to e9cdd015) adds the `## Lookups` section and changes one THEORY.md line number; no reading, number or decision changes. INDEX rows since that audit's HEAD (to DF101) hold no several-step or end-loss CE comparison of line-scale orders. DF50 holds the end values; the seed-spread SE, the along-run counts and the two further differences between the arms are new readings of the same saved output. Nothing is rerun and no product is remade. The numbers checked in the first section carry.

## Earlier findings
K1: met. The `## Lookups` section gives the theory relied on, facts with labels (DF49, DF50, DF95, DF69, DF54; all preliminary; DF54 re-implementation era, pi1), the reused assets (ASSETS rows L29 and L135, bench/oh1.py), what is produced (no fact id, no asset), tried before (OH1, LSORD.u1, RUN.u5, LSORD.u2, LSORD.u3, DF54's grid) and movement history.
N1: met (seed 5 at 5b3ebbe, the file the same at both commits).
N2: stays with the knowledge role at the DF50 addition: the ASSETS rows of these folders list summary tables only; add the per-arm json (`hl`, `diag`).

## Row
R-H0b+: PASS. No estimate of a measured quantity enters a decision.
R-H2: PASS. No estimate is stated as a theory quantity; the jvp and line models are labelled.
R-H11: PASS. 3 seeds, one run per cell, labelled preliminary and post hoc.
R-H12: PASS. Run folders and both code commits are named.
R-H14: PASS. Opened from DF95 difference 1; no move back.
R-H15: PASS. No new difference between optimizers; the CE order difference between our arms stays on hold with what would settle it, and R23 stays in knowledge/SUMMARY.md.
R-S1: PASS. R-S2: PASS. "Not resolved" is stated with "a zero effect is not shown".
R-H0p on this row (whole contract): PASS. No order is called the best step, no reference is a bar, no cap is removed.

QUOTE: bs_optimizer/theory/inbox/LSORD.u3.u1.md | Facts used, all preliminary: DF49 (MSE, seeds 5, 6, 7)
QUOTE: bs_optimizer/theory/inbox/LSORD.u3.u1.md | R-H0b products: reused:
QUOTE: bs_optimizer/theory/inbox/LSORD.u3.u1.md | **Not resolved**: seed variation alone is not excluded, and a zero effect is not shown
R-H0b: PARTLY_MEASURED
ROW: PASS
VERDICT: PASS
