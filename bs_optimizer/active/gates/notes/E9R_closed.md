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

## Delta round on the revision (dispatcher fork of the closed expert, job 20261214-015621_E9R_audit_0243, HEAD 7ac3cc2)
Contract: bs_optimizer/active/inbox/2026-12-14_E9R.md, contract_md5 88d141ac0d4fa4fa5bf97c4f5c5bd17a (md5sum checked). This section applies to that md5; the section above stays as written for 9428a04a. Verdict in the job's record.

### RULINGS (best_step/BEST_STEP.md)
- §1: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
- §8: "Anything about more than one step or about the final loss."
- Obeyed: rounds are a labelled truncation; P_inf is the limit object, not a partial sum; no claim about the best step, R or training.

### First item, R-H0c: not tried (PASS)
No closed or on-hold entry and no saved output measures the distance of P_6 to the limit. q1r1_parts records the share P_6 removes (m_outside_range_share), not that distance.

### Earlier findings
- M1 fixed: Decision, stop condition and caller rows name d1_ehat (c²_op, Q_op); d1_scale is stated unaffected. Checked in bench/d1_scale.py: make_project is built only at L714-L715 (readout2_state), reached in modes smoke/ehat.
- W1 open (wording): items 2 and 3 of the request are still dropped with no route; cite theory/THEORY.md §2.8 (item 2) and knowledge/facts/F23.md L10 (item 3, with its trigger).

### Changed text, checked
- SOAP arm inputs (theta_k, m from SOAP_FILES) and the Muon memory 0.9025 buf + 0.0975 g match readout2_state (L702-L711) and muon_step (L329-L362).

### Row
- R-H0p PASS: end states choose a code action; no theory object is a choice; no optimizer is a bar.
- R-H0 PASS. R-H9 N/A. R-H3 PASS: rounds swept, limit solved. R-H4 N/A. R-H11 PASS: 1 seed, CE, two states, preliminary. R-H14 PASS: first version audited and revised, no directory move.
- R-H5 FAIL and R-H1 FAIL (M2): the caller table is not the set of installed callers.

### Finding
- M2 (must), "Callers and what each decides": bench/q1r1_parts.py is an installed caller and is not listed. It was installed by 5b10459 (2026-12-14 01:50), after the first round began (01:46), so it is new since the section above. It copies make_project with the hb and head dim-0 removals dropped, runs the default 6 rounds (L186-L191), and solves corner c on P_6 m (mP = project(m), L404; cg_solve(th, xD, mP), L413) on MSE. q1.r1's reading of O, I and f uses c, and only its CPU smoke has run (node/done.txt, q1r1_smoke_cpu). So the why question ("any installed readout") has a live reader that the table leaves out. E9R's CE rows with lin_proj do not measure that projector. Fix, minimal: add a q1.r1 row saying whether this task's end states cover or hold it. Either measure its own projector on its own right-hand side (saved corners, with q1.r1's owner sharing one product), or say it is not covered and not held, why, and route the check to q1.r1. No change to the D1 arms or predictions is needed.

DECISION: whether d1_ehat launches with the installed 6 rounds or D1 is revised first
QUOTE: bs_optimizer/active/inbox/2026-12-14_E9R.md | Does any installed readout's decision quantity depend on the projection beyond a tenth of that readout's stated precision?
VERDICT: BLOCK (M2; W1 wording)
R-H0c: not_tried
ROW: FAIL (R-H1, R-H5: M2)

## Delta round on the second revision (dispatcher fork of the closed expert, job 20261214-020736_E9R_audit_fe01, HEAD 58d89ac)
Contract: bs_optimizer/active/inbox/2026-12-14_E9R.md, contract_md5 137c7da16cf97b1633e34942b2129e7a (md5sum checked). This section applies to that md5; the sections above stay as written. Verdict in the job's record.

### RULINGS (best_step/BEST_STEP.md)
- §1: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
- §8: "Anything about more than one step or about the final loss."
- Obeyed: rounds are a labelled truncation; P_inf is the limit object; the q1.r1 paragraph claims no bound on corner c's decrease; no claim about the best step, R or training.

### First item, R-H0c: not tried (PASS)
No closed or on-hold entry and no saved output measures the distance of P_6 to the limit. q1.r1's only run is q1r1_smoke_cpu (node/done.txt), and q1r1_parts records the share P_6 removes (m_outside_range_share), not that distance. No bso_E9R folder exists.

### Earlier findings
- M2 fixed: the q1.r1 row and paragraph are in "Callers and what each decides". Checked in bench/q1r1_parts.py (md5 08d00e33…): project at L186-L191 (6 rounds), mP = project(m) L404, cg_solve on mP L409, CG_ACCEPT 0.2 on the true residual (L78, L382), states saved with th, pre, gB (L275-L279). A grep of bench/ for make_project / nl_null finds no other installed caller (the other .project calls are SOAP's basis projection).
- "Not covered, not held" is acceptable for this contract: its end states concern D1 only, and the check is routed to q1.r1 on the CPU from saves q1.r1 makes anyway, so no product is made twice.
- W1 fixed (items 2 and 3 routed: theory/THEORY.md §2.8 L207; knowledge/facts/F23.md L10 with its trigger).

### Row
- R-H0p PASS: end states choose a code action; no theory object is a choice; no optimizer is a bar.
- R-H0 PASS. R-H1 PASS (caller table matches the installed callers). R-H3 PASS. R-H4 N/A. R-H5 PASS. R-H9 N/A: nothing moves to closed/. R-H11 PASS: 1 seed, CE, two states, preliminary. R-H14 PASS: each revision answers a finding; no directory move.

### Wording (non-blocking)
- W2: the Verification section's done-means names only the P7i2 request; add the q1.r1 request (and the THEORY §2.8 sentence for the theory role) so neither is dropped when E31 closes.

DECISION: whether d1_ehat launches with the installed 6 rounds or D1 is revised first
QUOTE: bs_optimizer/active/inbox/2026-12-14_E9R.md | **q1.r1: not covered and not held.**
VERDICT: PASS (W2 wording)
R-H0c: not_tried
ROW: PASS
