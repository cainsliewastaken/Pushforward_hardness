# Tb.u1.u1.u1: closed audit (dispatcher fork of the closed expert, job 20261214-051047_Tb.u1.u1.u1_audit_3724, job HEAD 79b225cb)
CONTRACT: bs_optimizer/theory/inbox/Tb.u1.u1.u1.md
contract_md5 2e79d96791c04f332a4479d6b5a579c2 (md5sum checked). Not the author. No signature line: the verdict goes in the job's record.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1): obeyed; the order-2 parabola is labelled a truncation and the reading post hoc.
- "Anything about more than one step or about the final loss." (§8, not proved): obeyed; the fall over steps is read, not derived.

DECISION: whether SOAP's MSE level, or what its fall is made of, needs a measurement or changes a design's scale rule, or neither

## First item, R-H0c: the MSE slope/curvature split has not been done before (PASS with N1)
closed/INDEX.md checked: no row splits a published step's line-optimal level into slope and curvature; A3 (closed by the owner 2026-12-13, Adam) asks something else. Prior work: Tb.u7 (signed; the MSE levels by the same identity, no split), Tb.u1.u1 (the split on CE), Tb.u5 (`theory/THEORY.md` Proposition 5.12b: level and fall not derived, no measurement or design change, trigger T1). No knowledge fact or merged submission splits SOAP's MSE line optimum. The opening difference (record of Tb.u7, difference 1) names exactly this as uncovered. Nothing is rerun.
QUOTE: bs_optimizer/theory/inbox/Tb.u1.u1.u1.md | R-H0c closed: not_tried. A3, the nearest closed row
QUOTE: bs_optimizer/theory/THEORY.md | Not derived **[open]**: the level of $\eta^\dagger_k/\eta_0$ for either optimizer, why it differs between them, and why it falls over the run

## Row
- R-H9: PASS (N3). Ended from saved output with "neither shown to carry it"; level and cause stay [open] with triggers T1, T2. No direction, optimizer or schedule moves to closed/. No decision reads the split, so no follow-up run is owed.
- R-H14: PASS. First contract of this task, child of Tb.u1.u1; no directory move.
- R-H5: PASS (N1). Lookups present; "Tried before" names Tb.u1.u1, Tb.u7 and A3, and the new reading is stated. T1 and T2 are not fired: no design contract in active/ multiplies its scale by a schedule factor or carries a scale across steps (RUN.u2 and LSORD.u2 cite Proposition 5.12a for a scale's estimate from the batch, not as a design that carries one).
- R-H1: PASS (N2). `bench/diag.py` with `opt=soap` imports the third_party published SOAP (log line `DIAG opt=soap lr=0.01 loss=mse`; commit not recorded, as the note says). Both JSON md5s match (e73ed5be, 2e2e68ee). Both tables recomputed with the note's recipe: they reproduce to the last digit or one off.
- R-H3: PASS. The parabola is named as a truncation; no truncation is a target.
- R-H4: PASS. Published SOAP, both rates said to be untuned; nothing re-implemented; no ranking.
- R-H11: PASS. 1 seed per rate, labelled preliminary and post hoc.

## Findings (all WORDING; none blocks)
N1. L20, L66: parts of the premise (level and fall not derived, trigger T1) are Tb.u5's (Proposition 5.12b). Name Tb.u5 in "Tried before".
N2. L32-L48: A and C are fitted, A = 2D/level and C = 2D/level^2, not the -g.w and w^T H w of L27; head them "fitted slope", "fitted curvature".
N3. L58-L60: "Done means" sends only the tables to the knowledge record. The theory merge should also put T1, T2 and "neither" in the Proposition 5.12b bullet, as for Tb.u1.u1, so the triggers can be checked there.
N4. L32-L50: the tables skip usable bands (305-385 at both rates, 505-585 at rate 0.01). At rate 0.01, 405-485 to 505-585, the level falls 1.38 with fitted slope flat (1.04) and curvature up 1.24. "Neither" stands; "the slope falls" holds for the listed comparisons, not for this late one. The knowledge record should carry it (also active finding 1).

## Verdict
R-H0c: NOT_DONE_BEFORE
VERDICT: PASS
