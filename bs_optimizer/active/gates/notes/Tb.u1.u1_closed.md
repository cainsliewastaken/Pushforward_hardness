# Tb.u1.u1: closed audit (dispatcher fork of the closed expert, job 20261214-050144_Tb.u1.u1_audit_760b, HEAD 763ab69)
CONTRACT: bs_optimizer/theory/inbox/Tb.u1.u1.md
contract_md5 b81b3b57d66947a06aa315fd524f749c (md5sum checked). Not the author. No signature line: the verdict goes in the job's record.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1): obeyed; the parabola is labelled a truncation at order 2 and a post hoc reading.
- "Anything about more than one step or about the final loss." (§8, not proved): obeyed; the fall over steps is read, not derived, and nothing is said about end loss.

DECISION: whether the level, the Muon–SOAP difference and the fall of the line-optimal level need a measurement or change a design's scale rule, or neither

## First item, R-H0c: parts (1), (2) answered before by Tb.u5; the slope/curvature split of part (3) has not been done (PASS with N1)
closed/INDEX.md read whole. No row splits a published step's line-optimal level into slope and curvature. Nearest rows: A5:q1 (kept closed: seed 6 of A5 stage 2), R15 (on hold: end loss under SOAP's tail line optima), A3 (closed, Adam). None asks this; R15's trigger (BGKSTEP INSTALLED, or a contract proposing a late-step rescale) is not fired by this note.
- Tb.u5 (signed; `theory/THEORY.md` Proposition 5.12b) already records the level and the fall as not derived, decides that no measurement or design change follows, and has trigger T1. Tb.u3 was closed as its duplicate. This note is not a duplicate in the same way: it adds the slope/curvature table and trigger T2, and asks no run.
- F16, F17, F20, DF70, DF75 read for the quantities: none splits the fall.
- T1/T2 not fired today: no active/ contract cites Proposition 5.12a.
- Not flawed by design: theory does not give the change over steps (`theory/THEORY.md` Proposition 5.12b, **[open]**).
QUOTE: bs_optimizer/theory/inbox/Tb.u1.u1.md | R-H0c closed: not_tried. A3, the nearest closed row
QUOTE: bs_optimizer/theory/THEORY.md | Not derived **[open]**: the level of $\eta^\dagger_k/\eta_0$ for either optimizer, why it differs between them, and why it falls over the run

## Row
- R-H9: PASS. A why-task ended from saved output with "neither"; no direction moves to closed/, no optimizer or schedule line is closed. Parts (1), (2) stay [open] in THEORY.md with no revive trigger, on the stated ground that they are not one-step objects and no design reads them.
- R-H14: PASS. First contract of this task, child of Tb.u1; no directory move.
- R-H5: PASS (N1). Lookups section present; Tried before names Tb.u5 and A3, and the new reading is stated.
- R-H1: PASS (N2). `eta_line`, `s_A`, `LB0`, `LB1`, `LB_sA`, `dnorm`, `eta` exist in the three files (md5 85436eb1, 0ab8f6ba, 32c2adc6). Table recomputed with the note's recipe: levels, slopes and ranges reproduce; three cells differ in the last digit (N4). "Published SOAP" is A5's run (F16).
- R-H3: PASS. The order-2 parabola is named as a truncation at each place it is read; no truncation is a target.
- R-H4: PASS. Published SOAP at its tuned rate 0.025; nothing re-implemented; no ranking.
- R-H11: PASS. 3 seeds, CE only, labelled preliminary and post hoc.

## Findings (all WORDING; none blocks)
N1. L19, L60: say that parts (1), (2) and the "no decision reads the fall" answer are Tb.u5's (Proposition 5.12b), that T1 is Tb.u5's trigger, and that what is new is the table and T2. "Tried before" should also name A5 (its data; contract v2 already reads that the line-optimal rate falls), R15 (on hold) and Tb.u7; A5:q1 and R15 are nearer rows than A3.
N2. L32-L36: the tabled A and C are fit quantities, A = 2D/level and C = 2D/level^2 (so A/C = level on every row by construction), not −g·w and wᵀHw of L26. Head them "fitted slope", "fitted curvature".
N3. L17, L45-L46: the stated precision is "a factor 1.5 between their changes"; fitted slope change over curvature change is 1.35, 1.37, 1.77 (seeds 5, 6, 7), so two of three seeds are below it. No decision reads the sentence; record it with these three ratios. (R-H00 is the active row.)
N4. Table: the recompute gives check 1.08 (note 1.09, seed 5, 205–295), C 0.0317 (0.0318, seed 5, 405–495), ‖w‖ 1.74 (1.75, seed 7, 505–595).

## Verdict
R-H0c: NOT_DONE_BEFORE for the slope/curvature split; DONE_BEFORE (Tb.u5) for parts (1), (2), which the note leaves open and reruns nothing
VERDICT: PASS
