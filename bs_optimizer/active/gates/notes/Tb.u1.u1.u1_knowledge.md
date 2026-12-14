# Tb.u1.u1.u1: knowledge audit (dispatcher fork of the knowledge expert, job 20261214-051047_Tb.u1.u1.u1_audit_7a66)
CONTRACT: bs_optimizer/theory/inbox/Tb.u1.u1.u1.md, contract_md5 2e79d96791c04f332a4479d6b5a579c2 (md5sum checked). Not the author. No signature line: the verdict goes in the job's record.
DECISION: whether SOAP's MSE level, or what its fall is made of, needs a measurement or changes a design's scale rule, or neither

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1): obeyed, the order-2 line cut is labelled a truncation and no result of it enters a design.
- "Anything about more than one step or about the final loss." (§8, not proved): obeyed, the fall over steps is read, not derived.

## First item, R-H0b: the split is not on record (PASS)
- INDEX.md and ASSETS.md read whole by the expert this fork holds; later lines read at HEAD. Opened: DF75, DF77, DF78, F3, the Tb.u7 fact record, q1.r1.m1, SUMMARY L103 and L105, Tb.u1.u1.
- DF77: SOAP's MSE level at single steps 125-505 (rate 0.01, same JSON) and the fall listed as open. No split into slope and curvature, no rate-0.03 level.
- DF68 (q1.r1, seed 6, rates 0.025 and 0.03): SOAP's MSE s_A at calls up to 97 only; none of the bands read here (step 145 on).
- DF78: operator classes on CE; not this.
- q1.r1.m1 (run q1m1_line_s5, not run: no done.txt line, no bso_q1m1 folder): uncapped line optima at steps 25-105, rate 0.01; the contract reads step 145 on, so it duplicates nothing.
- Products: none new; the two bso_diag JSON files are the ASSETS row, reused.

## Numbers checked
- md5 of mse-soap-0.01.json (e73ed5be) and mse-soap-0.03.json (2e2e68ee) match.
- Both tables recomputed from the JSON rows: match to rounding (h 0.553 against 0.554 and a 0.133 against 0.134 in the rate-0.03 bands). Capped rows are exactly steps 5-125 (rate 0.01) and 5-225 (rate 0.03).
- The level/A/C change factors match; the rate-0.03 A against C factor is 1.27 and 1.29 unrounded, per unit length 1.19 to 1.45.
- Cited lines THEORY.md L157, L677, L887, DF77 L26, closed/INDEX.md L24: hold.

## Row
- R-H0p PASS (whole contract): the level in units of eta0 is kept apart from one-step objects; reference point, no ranking; nothing about R or the best step.
- R-H0b PASS. R-H0b+ N/A: no estimator in a design.
- R-H2 PASS: line optima are stand-ins, the grid's edge is named a truncation and not R's membership, capped rows excluded.
- R-H11 PASS: one seed per rate, untuned rates, preliminary, stated. R-H12 PASS: JSON paths and md5, commit stated not recorded (F3).
- R-H14 PASS: first contract for this reading.
- R-H15 PASS: it takes the MSE part the Tb.u7 fact record left uncovered; knowledge/SUMMARY.md L105 is updated at the merge.
- R-S1 PASS. R-S2 reported, soft: W1.

## Findings (none must)
- W1. The headline bullet's "On MSE both change: the slope along SOAP's step falls and the curvature along it rises" holds for the listed bands, not for every late step: at rate 0.01, from 405-485 to 505-585 the level falls 1.38 while A stays flat (0.139 to 0.134) and C rises 1.24 (1.050 to 1.298). The band medians of 305-385 (both rates) and 505-585 (rate 0.01) are not tabled. "Neither shown to carry the fall" stands. The knowledge record names the bands and carries this comparison.
- W2. "This differs from Tb.u1.u1's CE reading ... curvature rose 1.22-1.24": Tb.u1.u1 states 1.24 / 1.22 / 1.20, so 1.20-1.24.
- W3. The parabola check's "band medians 0.82-1.07" is over all bands; the tabled bands give 0.89-0.98.

QUOTE: bs_optimizer/theory/inbox/Tb.u1.u1.u1.md | So at the stated precision **neither is shown to carry the fall**
QUOTE: bs_optimizer/theory/inbox/Tb.u1.u1.u1.md | the knowledge record takes the two tables and the sentence "both change, neither shown to carry the fall"

## Verdict
VERDICT: PASS
