# Tb.u1: closed audit (dispatcher fork of the closed expert, job 20261214-022915_Tb.u1_audit_17e2, HEAD 0f4d18a)
CONTRACT: bs_optimizer/theory/inbox/Tb.u1.md, contract_md5 7a66ed13181818599b51f2cba8f4d6b9 (md5sum checked). Not the author. No signature line: the verdict goes in the job's record.

## RULINGS (BEST_STEP, verbatim as quoted in the contract)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1): obeyed; order 1 is named as a truncation and compared against the real-loss line.
- "Status: the best step is \"a theoretical object that can't ever be computed. its just the guide for design decisions\"." (§1): obeyed; no object is called the best step.
- "Anything about more than one step or about the final loss." (§8, not proved): obeyed; the rate readout is reported only (L46).

## R-H0c (first): NOT_DONE_BEFORE, PASS
closed/INDEX.md read for every entry. No closed, held or retired item splits a step's line scale by parameter group. Nearest, and why each differs:
- OH1 (closed): one line scale along the design's whole step. OH4 (hold): a per-direction diagonal weight-basis model of SOAP. OH5 (hold): a per-tensor memory gain, not a step scale.
- OH6 (hold): the derivative-of-the-gap solve of SOAP's settings. The two-scale step here is Theorem 2.4's order-1 solve on two fixed directions at one state, not that solve; no constant is declared underivable, so OH6's revive trigger does not fire. C8 (rejected): tuning-first design; this measures why first.
- F17 / A5 (line optimum along SOAP's whole step, oracle): whole step, another optimizer; the contract claims nothing about training.
- DF28, DF65 (Tb smoke): s_line of d, d_mu, d_a at state 150, smoke sizes, one seed; no slope, curvature, cross term or two-scale step. Tb and D1 (active): overlap below.
QUOTE: bs_optimizer/theory/inbox/Tb.u1.md | R-H0c closed: not_tried. No closed direction splits a step's line scale by parameter group.

## R-H0p: PASS
The options are "a per-group scale is a design candidate for Proposition 5.11's marginal test" or "one scale". Neither offers the cap, R or a reference optimizer as a choice; cap-set s_line is not read; rho_hat_32 is a labelled estimate; Muon is a reference point.

## Row
- R-H9: PASS. Nothing is closed or held. Outcome B (L44) is a negative from 1 seed; it keeps the current designs and says no closure. Wording finding 2.
- R-H14: PASS. New item from a fact difference (DF65); no directory move.
- R-H5: PASS. Lookups present; "Tried before" names Tb (shares and s_line only) and D1 (not run), and what differs (slopes, curvatures, two-scale step, per-group reading). Tb's planned full runs will compute s_line of d, d_mu, d_a at the same states (knowledge/ASSETS.md planned row bso_Tb/ce, mse); Tb.u1 recomputes them as the paired partner of W and reports any difference over 1 % (L66-L67). Small cost. Wording finding 1.
QUOTE: bs_optimizer/theory/inbox/Tb.u1.md | Tried before: Tb (shares and s_line only), D1 (whole-step scale on CE, not run).
- R-H1: PASS. d_mu, d_a by bso.muon_split; s*_GN, s*_H, s_line and u2 are each defined; none is called the best step. The smoke replay directories: results.json md5 9e87595f (MSE) and 8e64ebbc (CE) match, usable True, smoke False (checked). Wording finding 3.
- R-H3: PASS. Order 1 and the root-test cap are named; higher orders are what the reading rule's third class tests.
- R-H4: PASS. Published Muon's replayed trajectory at MF3's tuned pair; nothing re-implemented as a baseline.
- R-H11: PASS. "1 seed, 2 states per loss, preliminary" (L47).

## Findings (WORDING, none blocks)
1. L19, L74: name the planned products too: Tb's full-run rows (s_line per part at k = 150, 500, both losses) and D1's d1_scale row (CE whole-step line optimum, k = 150, 500).
2. L44: outcome B reads better as "no per-group scale candidate now (1 seed; a fact with caveats, not a closure)".
3. L46: "one-step-best multiplier" names a stand-in (the order-1 ratio scaled by s_two) "best"; "one-step multiplier" (L35's name) is enough.
4. If outcome A leads to a design contract with two rates, R11's revive trigger (active/inbox/2026-11-30_1612_active-admin-am2_R10-R11-answer.md L15) applies: that contract carries the lr_M x aux-rate interaction question.

## Verdict
R-H0c: NOT_DONE_BEFORE
VERDICT: PASS
