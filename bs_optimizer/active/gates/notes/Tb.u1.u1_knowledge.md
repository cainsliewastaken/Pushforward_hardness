# Tb.u1.u1: knowledge audit (dispatcher fork of the knowledge expert, job 20261214-050144_Tb.u1.u1_audit_429a)
CONTRACT: bs_optimizer/theory/inbox/Tb.u1.u1.md, contract_md5 b81b3b57d66947a06aa315fd524f749c (md5sum checked). Not the author. No signature line: the verdict goes in the job's record.
DECISION: whether the level, the Muon-SOAP difference or the fall needs a measurement or changes a design's scale rule, or neither

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1): obeyed, the order-2 line cut is labelled a truncation and no result of it enters a design.
- "Anything about more than one step or about the final loss." (§8, not proved): obeyed, the fall over steps is read, not derived.

## First item, R-H0b: the CE slope/curvature split is not on record (PASS)
- INDEX.md and ASSETS.md read whole by the expert this fork holds; later rows read at HEAD. Opened: DF75, DF70, F16, the RUN.u3 inbox submission, Tb.u1.u1.u1's and Tb.u1's knowledge notes.
- DF75: the level by band (SOAP, 3 seeds) and at two states (Muon); no split into slope and curvature. RUN.u3: median s_A by band from the same three files; no split. Tb.u1.u1.u1: the split on MSE only. Tb.u1 reads a and c along Muon's step at states 150 and 500, not SOAP's by band; the contract leaves that reading to it.
- Products: none new; the three bso_A5_line_r2 JSON files (ASSETS row) are reused.

## Numbers checked
- md5 of ce_s{5,6,7}.json (85436eb1, 0ab8f6ba, 32c2adc6) match.
- Table recomputed from the rows by the L59 recipe: every cell matches. All D > 0. Level fall 2.37 / 1.96 / 2.56, A fall 1.69 / 1.67 / 2.11, C rise 1.24 / 1.22 / 1.20; check medians 0.94-1.21; single-checkpoint range -0.88 to 7.27.
- DF70 parabola at state 150 (s 0.3522, decrease 1.8107e-2): predicts -4.31e-2 at s = 1 against -1.50e-2 measured, as stated.
- THEORY.md L157, L675 and L885 hold at the draft HEAD 47ddf1f (the file has grown since); closed/INDEX.md L24 holds.

## Row
- R-H0p PASS (whole contract): the level in units of eta0 is kept apart from one-step objects; the Muon-SOAP difference is not read as a ranking; nothing about R or the best step.
- R-H0b PASS. R-H0b+ N/A: no estimator in a design.
- R-H2 PASS: line optima are stand-ins, order 2 named a truncation, R membership stated unchecked.
- R-H11 PASS: "parabola; 3 seeds; preliminary", CE only, post hoc stated. R-H12 PASS: JSON paths, md5s, commit ac220ff, recompute recipe.
- R-H14 PASS: first contract for this reading.
- R-H15 PASS: the fall gets a preliminary reading; the level and the Muon-SOAP difference stay [open] in Proposition 5.12b and in knowledge/SUMMARY.md, with the stated revive triggers T1 / T2. See W1.
- R-S1 PASS. R-S2 PASS: "Why the slope falls is not decided" is stated.

## Findings (none must)
- W1. At the merge, knowledge/SUMMARY.md's bullet on the late CE steps (it ends REQUESTED: R16, which asks about Adam only) says for the SOAP-Muon level difference that Tb.u1.u1 closed it as not needed for a decision, unexplained, with triggers T1 / T2, so that the R16 ending is not read as its cover.
- W2. The factors are of band medians, which do not multiply: A fall times C rise is 2.09 / 2.04 / 2.53 against level falls 2.37 / 1.96 / 2.56. The knowledge record states the split for CE, steps 105-495, as a reading of band medians.

QUOTE: bs_optimizer/theory/inbox/Tb.u1.u1.md | most of SOAP's fall is the slope along its own step getting smaller
QUOTE: bs_optimizer/theory/inbox/Tb.u1.u1.md | **Why the slope falls is not decided.**

## Verdict
VERDICT: PASS

The active note names the same decision:
DECISION: whether the three things Tb.u1 does not read need a measurement or change a design's scale rule, or neither
