# Tb.u6 theory note: scoring of tbu6_ce

DECISION: whether tbu6_ce is run as written

QUOTE: bs_optimizer/theory/inbox/Tb.u6.md | Predictions (fact-based from DF70, not theory)
QUOTE: bs_optimizer/theory/inbox/Tb.u6.md | **Up** (Δ̂ ≥ 2 SE): item 1's sign holds for the batch population at this state.

Run: tbu6_ce, login13, HEAD dbbe9abb, contract md5 369c2e2e; all gated code checks pass at both states; PROVENANCE UNCHANGED. Numbers: `$SCRATCH/hn_logs/node/tbu6_ce.log` and `$SCRATCH/hn_logs/bso_Tb/u6_ce/results.json`. CE, 1 seed (5), 2 states, one step, preliminary; F is a stand-in for the full-data loss.

SCORED: tbu6_ce | fact-based: auxs1_k150 in [0.003, 0.06] | 0.0187, two-term SE 0.0017 (pool batch 0.0282) | held | reading Up: item 1's sign holds for the batch population at state 150, the deciding state
SCORED: tbu6_ce | fact-based: auxs1_frac_k150 in [0.7, 1.0] | 1.000 of 64 fresh batches | held | share above 0.5, so it is the sign of a typical batch
SCORED: tbu6_ce | fact-based: auxs1_k500 in [-0.001, 0.003] | 3.8e-4, two-term SE 3.4e-4 (pool batch 5.4e-4) | held | reading Indeterminate: at state 500 item 1 is stated for the pool batch only

No prediction was made for auxs1_frac_k500 (measured 0.609); it is not scored.

Consequences under the contract's reading rule:
- State 150 is not Indeterminate and not Down: T5 does not fire and no fresh-batch line read is owed before Tb.u1's outcome is used.
- The pool batch is not representative in size at state 150: Δ̂ 0.0187 against its 0.0282, and the fresh-batch mean of dec(d) is -3.6e-3 against its -1.5e-2 (no SE printed for the dec means). DF70's values there are one batch's sizes.
- No statement of `theory/THEORY.md` predicts a sign or size of Δ, so none is contradicted. Nothing is read about the loss after more than one step.
