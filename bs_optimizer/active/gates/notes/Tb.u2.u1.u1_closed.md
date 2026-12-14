# Tb.u2.u1.u1: closed audit (dispatcher fork of the closed expert, job 20261214-120833_Tb.u2.u1.u1_audit_fe68, HEAD b131b43b)
CONTRACT: bs_optimizer/theory/inbox/Tb.u2.u1.u1.md, contract_md5 79df05e47012db32dc4e72789434a711 (md5sum checked, 64 lines). Not the author. No signature line: the verdict goes in the job's record.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1): obeyed; order-1 readings are labelled a stand-in and a Ritz value at degree k a truncation.
- "Anything about more than one step or about the final loss." (§8, not proved): obeyed; nothing about training or the final loss.

DECISION: Tb.u2.u1.u1 closes from saved output with no test of its own; audit row PASS

## First item, R-H0c: NOT_DONE_BEFORE (pass)
- closed/INDEX.md: no closed, held or retired item asks whether the split of h into the theta_max and theta50 factors holds beyond N = 64, or why the theta50 ratios differ between the groups. Row Tb (group split of Muon's decrease) and row Tb.u2.m1 (what the CG count must make stable) are other questions.
- Nearby work, none the same question: Tb.u2.u1 split h at N = 64 and left the cause open; DF104 records the split at N = 1024, k = 250 only; Tb.u2.u2 splits q (CE against MSE), not h; Tb.u2.u3 asks why the decrease falls with N.
- What is new and why it can change the answer: the saved N = 1024 output at k = 32, 64, 128 (tb_u2_ce1024, not available to Tb.u2.u1), which decides whether item 4's reading is one of N = 64.
- Run already made: none proposed; arithmetic on the two logs that DF86 and DF104 and their ASSETS.md rows hold.
- Not flawed by design: the question is read from saved output, and what no statement decides is recorded [open].

## Row
- R-H0p PASS (closed row): the k = 250 premise is checked against the other counts; a theta50 ratio at degree 250 is called a number against its own solve and count.
- R-H9 PASS: nothing moves to closed/ and no direction closes. Why theta50 differs between the groups stays [open] with revive triggers T1 and T2, not as answered.
- R-H14 PASS: STATUS.json and AUDIT_LOG.md hold no earlier entry for this item; third task on the cause, with new output.
- R-H5 PASS: Lookups present; "Tried before" holds against the search above.
- R-H1 PASS: recomputed from the RITZ lines of both logs, all ten rows of item 1 agree (T50_a/T50_mu, h_a/h_mu), Tmax ratios 4.60 and 4.33 at every k, and item 2's T50 values (347 to 335, 441 to 1536) agree. Hc is named another problem, never a step.
- R-H3 PASS: order 1 and Krylov degree k stated as truncations; no stand-in is called best.
- R-H4 N/A: no comparison between optimizers, no baseline.
- R-H11 PASS: 1 seed, one state, preliminary and post hoc.

## Not blocking
- N1, L18: "item 4 is a reading at (N = 64, k)" is narrower than the Reading rule (L53), which also has it holding at (1024, 32 to 128). The knowledge record and any index line should carry L53's wording.
- Closed role's upkeep (not a fault of this contract): closed/INDEX.md has no line for Tb.u2.u1, whose cause was recorded open with revive triggers. One line should carry that scope and this task's (no test of its own; T1, T2; why H moves the blocks differently and why theta50 differs both open).

QUOTE: bs_optimizer/theory/inbox/Tb.u2.u1.u1.md | It is not carried forward as a property of the blocks.
QUOTE: bs_optimizer/closed/INDEX.md | CE is from an exit-5 run and its k = 300 state was not run, since no third state can change (c).

R-H0c: NOT_DONE_BEFORE
VERDICT: PASS
