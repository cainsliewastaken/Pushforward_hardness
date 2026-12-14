# closed review: does p7i2_solve_k400_t6 reopen P7? Keep on hold (no reopen)

Job 20261214-040257_NONE_closed_review_939c, closed fork, HEAD f999667.
Inputs: records/facts/p7i2_solve_k400_t6.json, knowledge/facts/DF72.md, closed/INDEX.md (P7 line),
STATUS.json (P7i2), swarm tasks P7i2.u1 and P7i2.u2, knowledge/facts/DF27.md.

P7 is on hold (inconclusive), not closed. "keep_closed" here means this result does not move it.

1. Revive condition not met. closed/INDEX.md: P7 revives when task P7i2 reaches DONE (item 2, why the
   lag rule does not converge, is P7i2). STATUS.json has P7i2 as running.
2. No premise of the hold is contradicted. DF72 (CE theta_400, seed 5, 1 state, stand-in, preliminary)
   reads no e-hat(L) at L = 5, 10 or 30: no lagged leg is projection-admitted, and the 200-round
   values are neither limits nor bounds. P7's own lag result was also unresolved (DF27), and its
   L = 10 is a labelled interim fallback, not a measured choice. DF72 does not show L = 10 to be
   right or wrong. The 6-round e-hat(10) = 0.887 is not e-hat(10) and cannot be held against it.
3. The two gaps the result leaves are already followed up, so nothing is left unfollowed under P7:
   - P7i2.u1 (PROPOSED, theory): e-hat(L) by a direct orthogonal projection onto range(G_{k-L}) from
     the saved u_6, gbar_6, gbar_200.
   - P7i2.u2 (PROPOSED, theory): why the 6-round e-hat at L = 5, 10 differs between theta_400 and
     theta_500.
   A P7 reopen now would duplicate P7i2.u1 (R-H5).
4. Movement history (R-H14): no move is proposed.

Note for the next P7 review: P7i2 reaching DONE fires the revive condition whether or not e-hat(L)
has been resolved. If P7i2.u1 is still open then, the item-2 question is not yet answered, and the
review should say so rather than treat the condition as settling the lag rule.
