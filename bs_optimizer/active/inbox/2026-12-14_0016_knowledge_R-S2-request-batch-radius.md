# R-S2 request: size of the batch-only radius overstatement on MSE (knowledge)

Filed by the knowledge role (swarm job 20261214-002957_COVER_followup_22df, HEAD f7bce80). This is the request named by the `COVER-CHECKED` lines for P1_rough and P1_rough_choice in `knowledge/facts/F21.md`. It proposes no design. The active role's `active/inbox/INDEX.md` row is left to the active role.

## Question
Why does the batch-only root test at order 32 (k32) overstate the order-32 pool-and-batch reference by up to 75.84× along the order-1 Gauss-Newton direction at early MSE states (k = 10, 50, 150), while it stays within a factor 2 at all 40 CE points?

## Facts
F21 (seed 5 only, preliminary; published SOAP states; every number is a ratio of two root-test estimates, not a ratio to R; run `$SCRATCH/hn_logs/bso_P1_rough/`, commit 6166b2f):
- MSE, Gauss-Newton direction: k32 median 4.867, max 75.84, 12 of 20 points outside [1/2, 2].
- MSE, SOAP's step: median 1.00, max 4.532, 1 of 20 outside.
- CE, all 40 points: median 1.013, max 1.829, 0 outside.

## Covered already
- The direction, for the exact radius: the radius on the batch is at least the full-data radius (theory/THEORY.md, "Radius on the batch", [batch estimate]). No ordering follows for root-test estimates (`active/gates/notes/P1_closed.md` L127); for these estimates the direction is the measurement above (every out-of-band ratio is above 2; P1_rough_direction, held).
- The decision: k32 stays (P1_theory.md, `MISS-ROUTED` for P1_rough and P1_rough_choice).

## Uncovered
The size of the overstatement and why it depends on the loss and the direction. No earlier fact measured it along the Gauss-Newton direction.

## Weight
R is not the focus and the R definitions need no more work (owner 2026-12-13), and no pending decision depends on the answer. "Not needed now" with a revive trigger is an acceptable reply; a natural trigger is a contract whose decision uses a batch-only radius estimate on MSE along a preconditioned direction.
