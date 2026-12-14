# LSORD.u1: knowledge audit of theory/inbox/LSORD.u1.md (md5 2884688990d65decfc1e4c80b5370846), dispatcher fork of the knowledge expert, job 20261214-032656_LSORD.u1_audit_bcc7, HEAD 7109ecf

CPU read of the saved run folders, the run json and `bench/oh1.py` at 8b899a1. No GPU, no run.

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: order 2 is named a truncation of the scale rule.
L191 (not proved): "Anything about more than one step or about the final loss." Obeyed: the several-step reading is labelled a measurement.

## First item, R-H0b: MEASURED
Searched: knowledge/INDEX.md and knowledge/ASSETS.md (read whole earlier; the rows added since, to DF70), DF49, DF50, DF69, the R23 request, closed/INDEX.md L16, knowledge/SUMMARY.md L96.
- The several-step effect of the order-2 line scale against the order-1 scale on OH1 v2's own MSE trajectories is in DF49 (seeds 5, 6, 7, one run per cell, preliminary). No new run or product is needed. The draft is right that no chain should be queued.
- DF69 reads one step at OH1 v4 states (other states, one seed); it does not replace DF49 and is not contradicted by it.
- Checked: the end table (L30-34) equals DF49 and the summary.txt files; the ratios at L38 recompute (below 1 at every checkpoint from k = 70 at all three seeds); 60 logged steps per arm and seed, none negative; the three folders' provenance names commit 8b899a1.

## Findings

**K1 (must). The reading gives one of DF49's two comparisons (R-H2, R-H12; CHARTER §1, accuracy per flop).**
The line arm spends 4.58 SOAP flops against 3.88 over the same 600 steps. L26-36 report the equal-step end loss only and call it "the effect". The same DF49 table holds the equal-flop reading (@Fsoap, at SOAP's total 3.75e11 flops), line against jvp: 25.0708 / 23.0247 (seed 5, line higher), 13.6129 / 22.0220 (seed 6, line lower), 18.1510 / 16.0514 (seed 7, line higher). F->soap agrees: line needs more flops than jvp at seeds 5 and 7 (1.53 / 1.49, 1.68 / 1.55) and fewer at seed 6 (1.30 / 2.46). So at SOAP's flop total order 2 is lower at 1 of 3 seeds. A record that says only "order 2 ends lower at 3 of 3" would be read as support for order 2, which the per-flop column does not give.
Fix: state both comparisons with the budget named, in the Decision's precision line (L12) and in the reading. The decision (no chain) does not change.

**K2 (not blocking here; knowledge records it). New readings have no knowledge record.**
The per-checkpoint ratios, the zero negative logged jvp scales and the code reading of the two arms' difference are in no fact, and "Done means" (L50) submits nothing. They come from DF49's saved folders, so they belong in DF49.
OWED: add to DF49 the LSORD.u1 readings of the saved folders (per-checkpoint hl ratios line/jvp, logged jvp scale signs, post hoc) once the reading passes | knowledge | none
OWED: extend the ASSETS row of bso_OH1_v2_mse_s{5,6,7} with the per-arm json (hl with flops, diag every 10 steps) | knowledge | none

## Wording (non-blocking)
W1. L18 "MEASURED" may also cite DF50 (CE: order 2 against order 1 has no consistent sign at seeds 5, 6, 7), so the MSE statement is not read as general.
W2. L40 "the unlogged steps were not read": their scales were not saved; say "not saved".

## Row
R-H0b+: N/A. No estimator is designed or run.
R-H2: FAIL (K1).
R-H11: PASS. Three seeds, one run per cell, labelled preliminary (L18).
R-H12: PASS. Run folders (L19) and commit 8b899a1 (L40) named; numbers trace to DF49 and the folders.
R-H14: PASS. No move back to a directory; new content on R23 (a) (lsord_mse, DF69).
R-H15: PASS. No new optimizer difference. The R23 bullet of knowledge/SUMMARY.md L96 stays REQUESTED; knowledge rewrites "the several-step effect has no contract" when this task closes.
R-S1: PASS. "Mode" is not used.
R-S2: FAIL with K1 (scope of the 3-of-3 statement: equal steps only). L42 keeps the cause "not explained", which is right.
R-H0p on this row: PASS. No order is called the best step, no reference is a bar.

QUOTE: bs_optimizer/theory/inbox/LSORD.u1.md | So on v2's own trajectories the order-2 arm ends lower at 3 of 3 seeds. This is the effect LSORD did not test.
QUOTE: bs_optimizer/knowledge/facts/DF49.md | Per flop: at SOAP's budget every design arm is above SOAP's end at every seed
QUOTE: bs_optimizer/knowledge/facts/DF49.md | | 3: eta=line, k=2 | 4.3353 / 3.6367 / 4.9297 | 25.0708 / 13.6129 / 18.1510 |
R-H0b: MEASURED
ROW: FAIL
VERDICT: BLOCK (K1)

## Re-audit of the revised draft (md5 c4c9d5f546cba8f222d8bfbf78b59ca2), dispatcher fork of the knowledge expert, job 20261214-035204_LSORD.u1_audit_fc29, HEAD 3d5dd19

CPU read of the saved run folders, the run json and `bench/oh1.py` at 8b899a1. No GPU, no run.

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: order 2 is named a truncation of the scale rule.
L191 (not proved): "Anything about more than one step or about the final loss." Obeyed: the several-step reading is labelled a measurement.

## First item, R-H0b: MEASURED
As in the section above: DF49 holds the answer (MSE, seeds 5, 6, 7, one run per cell, preliminary). DF69 and the rows added since (DF70, DF71: published Muon group split) do not hold or replace it. No run or product is needed; no chain should be queued.

## K1 of the section above: met
The Decision's precision line and the reading now give both comparisons with the budget named: equal steps (order 2 lower at 3 of 3) and SOAP's flop total (lower at 1 of 3), and say the per-step reading is no accuracy-per-flop result.

## Checked
- Both end tables equal DF49 and the three summary.txt files; the differences 0.9527 / 3.9332 / 0.7420 and 4.58 / 3.88 = 1.18 recompute.
- hl ratios line/jvp at k = 50 / 100 / 600 recompute from the json; below 1 at every checkpoint from k = 70 at all three seeds.
- 60 logged steps per arm and seed, none with a negative scale.
- oh1.py at 8b899a1: jvp arm eta = c es dec, clipped at top; line arm line_min on (0, top) with 0 when no decrease; `capped` thresholds differ as the draft says.
- closed/INDEX.md OH1 line: scope and "no revive condition" as quoted.
- The readings with no fact yet are listed for DF49 with an OWED line; knowledge adds them after the pass and rewrites the "several-step effect has no contract" clause of the knowledge/SUMMARY.md R23 bullet when the task closes.

## Wording (non-blocking)
W1. "saved arm times 40-46 s each": the summary.txt s/100st values give 39-46 s.
W2. "the unlogged steps were not read": their scales were not saved.
W3. DF50 (CE: order 2 against order 1 has no consistent sign over seeds) may be cited so the MSE statement is not read as general.

## Row
R-H0b+: N/A. No estimator is designed or run.
R-H2: PASS. Both comparisons stated.
R-H11: PASS. Three seeds, one run per cell, labelled preliminary.
R-H12: PASS. Run folders and commit 8b899a1 named; numbers trace to DF49 and the folders.
R-H14: PASS. No move back to a directory; new content on R23 (a).
R-H15: PASS. No new optimizer difference; the R23 bullet stays REQUESTED.
R-S1: PASS. "Mode" is not used.
R-S2: PASS. The 3-of-3 statement carries its budget; the cause is left unexplained.
R-H0p on this row: PASS. No order is called the best step, no reference is a bar.

QUOTE: bs_optimizer/theory/inbox/LSORD.u1.md | So on v2's own trajectories the order-2 arm ends lower at 3 of 3 seeds per step (600 steps each, at 1.18 times the jvp arm's flops) and at 1 of 3 seeds at SOAP's total flops.
QUOTE: bs_optimizer/knowledge/facts/DF49.md | Per flop: at SOAP's budget every design arm is above SOAP's end at every seed
R-H0b: MEASURED
ROW: PASS
VERDICT: PASS
