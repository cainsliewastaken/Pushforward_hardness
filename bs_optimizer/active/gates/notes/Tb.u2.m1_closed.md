# Tb.u2.m1: closed audit (dispatcher fork of the closed expert, job 20261214-063854_Tb.u2.m1_audit_5ab8, HEAD 197422d4)
CONTRACT: bs_optimizer/theory/inbox/Tb.u2.m1.md, contract_md5 f175ac498402c8cbb4a6bf40f291e6e0 (md5sum checked, 54 lines). Not the author. No signature line: the verdict goes in the job's record.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)
- Obeyed: order-1 identities about CG iterates and a reading rule; the iterate and the capped line are labelled stand-ins and truncations; no run, nothing about the best step, R or training.

DECISION: whether Tb.u2 C3's outcome (i) is carried into a revision of Tb

## First item, R-H0c: NOT_DONE_BEFORE (pass)
- closed/INDEX.md and closed/SUMMARY.md read whole in this expert, Tb lines re-read at HEAD: no closed, held or retired item asks which quantity must be stable in the CG count for a fraction to be readable. THEORY.md §2.8b (A1.u1) states what a CG-k object is and derives no rule for k. Tb.u2.u1 (cause of the small Ritz values) and Tb.m1 (operator against information) are other questions.
- Not a run, not a repeat. Not flawed by design: the theory gives no D(k), and the note says so (L19, L38).

## Row
- R-H9 PASS: no direction is closed; D(k) stability is kept [open] (L38) with a revive condition (L45). See N3.
- R-H14 PASS: new item from a missed prediction (records/scores/tb_u2_ce64.json, P3); no earlier move.
- R-H5 PASS: Lookups present. See N1.
- R-H1 PASS: the fraction is dec_F(d_x at its line optimum) / dec_F(ray at its line optimum), as DF70 and the run's results.json state it. Checked: results.json md5 03f44fd9, afd2ca76 and log md5 3dbc3164; s_line_r 0.077 to 0.235, all four cap-set; ray norms 64 to 250 grow 3.0 to 4.1 times; theta_min 500 to 1000 falls 4.0 (mu) and 3.5 (a); Delta change 0.114, 0.071 is relative to Delta_1000, so L31's cos^2 >= 0.8 is the rule C3 used.
- R-H0p PASS (closed row): no rule reads the estimate as R or an iterate as the converged ray.
- R-H3 PASS: order 1, 25-point grid, finite-order root test and k are stated. R-H4 N/A. R-H11 PASS: facts labelled 1 seed, preliminary (L54).
- The premise (L25) holds: DF70 L14 state 150 share_a 0.5412 [0.4533, 0.6043] contains 0.5, so CE is (c) whatever the fraction.

## Not blocking
- N1, L39 and L54: item 5 is not new. active/gates/notes/Tb_theory.md L43 already says the upward bias is "an upper bound at order 1; not guaranteed on the capped real loss". Cite it in Lookups in place of "Tried before: none" for that item.
- N2, L39: the contract line corrected in item 5 applies to MSE too, and Tb's MSE (c) rests on it: DF71 reads "(a) fails on the fraction of r_a" (0.2269 at state 150, cap-set ray; 0.1103 at 500). Say that this is a reading against the 250th iterate (relative residual 0.0033 and 0.0020) and that the MSE outcome stands as the contract's verdict, not a statement about the converged ray. No decision changes: (c) opens no task and closes no direction.
- N3, L45 and L51: at closing, closed/INDEX.md gets the revive condition of L45 (a line of its own or in the Tb row), so the open D(k) question is findable there. This also covers DF28's gap G2 (projected-tail or preconditioned solve), which stays open.

QUOTE: bs_optimizer/theory/inbox/Tb.u2.m1.md | No Tb revision, no run.
QUOTE: bs_optimizer/closed/SUMMARY.md | Tb, done at (c) on both losses (not a research closure)
DECISION: Tb.u2's C3 outcome (i) is not carried into Tb; audit row PASS
