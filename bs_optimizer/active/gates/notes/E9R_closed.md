# E9R: closed audit (dispatcher fork of the closed expert, job 20261214-014655_E9R_audit_822c, HEAD 9124f99)
Contract: bs_optimizer/active/inbox/2026-12-14_E9R.md, contract_md5 9428a04a690cccafe95024cbcb2904d8 (md5sum checked). Verdict in the job's record.

## RULINGS (best_step/BEST_STEP.md, the ones the contract touches)
- §1: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
- §8: "Anything about more than one step or about the final loss."
- Obeyed: the 6-round projection is labelled a truncation; the 200-round reference is used only as a numerical reference with lower-bound labelling; δ is P7i2's solve setting, read back and not made a theory input; nothing is claimed about the best step, R or training.

## First item, R-H0c: not tried (PASS)
closed/INDEX.md and closed/SUMMARY.md hold no entry on the range projection. Searched closed/, active/, knowledge/, theory/ and the debug folders held/D1, held/P2, held/admins/theory5.
- E9_spotcheck applied the projector twice to m at θ_150 only (output L16: 0.002678508407651945, matches L44's 2.68e-3; F23).
- P7i2's solve_k500 (results.json md5 a601192a…) holds 6/20/50 rounds for ḡ at L = 0, 5, 10, 30; the contract's table matches it (ḡ differences, f_δ, ê) and reuses it.
- No saved run has 1, 2, 12 rounds, D1's block projector, or a rate. No on-hold item asks it.
- Not flawed by design: theory/THEORY.md §2.8 states the truncation and gives no error bound.

## Row
- R-H0p FAIL with M1: the decision and stop condition gate a run (d1_scale) on an object that run does not compute. No theory object is otherwise treated as a choice; no optimizer is a bar.
- R-H0 PASS: Decision block and Needed? present.
- R-H9 N/A: nothing moves to closed/.
- R-H14 PASS: E31 / FU-T6b, open and assigned (active/inbox/INDEX.md L264); no earlier move, no run under the label.
- R-H5 PASS: Lookups present; F23 and P7i2's saves cited and reused; what is new is stated.
- R-H1 FAIL (M1): the caller table and Decision misstate which D1 readouts depend on the projection.
- R-H3 PASS: 6 rounds and the 200-round reference stated with their parameter.
- R-H4 N/A: no comparison between optimizers.
- R-H11 PASS: 1 seed, CE, two states, preliminary (L42).

## Findings
- M1 (must), L5, L8, L31: `d1_scale` does not call the projector. In bench/d1_scale.py (md5 ac3bb8cf…) the only projector built and applied is in readout2_state (L714 on), reached only in modes smoke/ehat (L884–L889). Mode scale (L871–L883) runs readout1 (L473) and rule1: η*_B, η*_m, η*_D and s_A use the raw m. So no outcome of E9R can change d1_scale's η scales, yet L5 makes its launch depend on the result and end state (b) holds "D1 ... before `d1_scale`". Fix: the decision, stop condition and caller row name `d1_ehat` only (c²_op, Q_op); say d1_scale is unaffected and is not held by this task; end state (b) revises D1 before `d1_ehat`.
- W1, L67: items 2 and 3 of the request file are dropped from this task with no route, while L65 says "to be routed" and L47 requires only the P7i2 request. Item 2 is recorded in theory/THEORY.md §2.8, item 3 in knowledge/facts/F23.md L10 ("Not re-checked"). Cite those two places, and state item 3's trigger (a contract that re-reads F20's operator effect), so that closing E31 does not lose it.

DECISION: whether D1's projected readouts launch with the installed 6 rounds or D1 is revised first
QUOTE: bs_optimizer/active/inbox/2026-12-14_E9R.md | whether D1's `d1_scale` / `d1_ehat` launch with the installed 6 rounds, or D1 is revised first
VERDICT: BLOCK (M1; W1 wording)
R-H0c: not_tried
ROW: FAIL (R-H1, R-H0p: M1)
