# closed review: does p7i2m1_dproj (DF100) reopen P7? Keep closed

closed dispatcher fork, job 20261214-112914_NONE_closed_review_3c83. Job HEAD e2ef4b35.
Read: records/facts/p7i2m1_dproj.json, knowledge/facts/DF100.md, closed/INDEX.md (P7 line),
active/inbox/2026-12-14_P7.md (L1-50), active/gates/notes/P7_theory.md (L708-715),
theory/inbox/P7i2.m1.m1.md, swarm task files P7, P7i2, P7i2.m1, P7i2.m1.m1, P7i2.m1.m1.u1,
P7i2.u1, P7i2.u2, closed/inbox/p7i2-solve-k400-t6_P7.md.

**State of P7.** The INDEX line still says "on hold", revived when P7i2 reaches DONE. That has
happened: the trigger fired, and task P7 is now DONE, decided from saved output by the contract
`active/inbox/2026-12-14_P7.md` (no run; L = 10 withdrawn as a design input).

**What DF100 says** (CE, seed 5, theta_400, one state, stand-in, preliminary): with a direct
projection, e-hat of the lagged full Gauss-Newton solve is 0.294 at L = 5 and 0.707 at L = 10
(L = 30: 0.939, unchecked). DF72's 6-round values were 0.688 / 0.887.

**Does it move P7? No.**

1. It does not contradict the closure. P7 withdrew L = 10 as a design input because it was never
   measured and because lagging a matrix-free full Gauss-Newton solve saves no matrix product.
   DF100 gives no cost saving. A large e-hat(10) at theta_400 agrees with not using L = 10.
2. The closure assigned e-hat(L) to P7i2.m1 and P7i2.u2, not to P7. DF100 is P7i2.m1's result.
   e-hat is also not the quantity P7's rule used (rev 5.1: "e-hat does not set L"), and k = 400
   was reported, not used for L.
3. P7's reopening condition (a design contract sets a refresh interval other than 10, or reuses an
   operator built at earlier steps) is not shown met by this result: DF100 is a readout, not a
   design contract.
4. Nothing is left unfollowed: the miss (E5, E10, E30) is explained in theory/inbox/P7i2.m1.m1.md
   item "The miss that opened this task" (ranges extrapolated from DF72's ladder; not a theory
   miss); the drift question is P7i2.m1.m1 (DONE); the split by tensor is P7i2.m1.m1.u1
   (PROPOSED); the second state is P7i2.u2 (at CODE); the decrease lost by a reused operator is
   theory's open row O3-a. A reopened P7 would duplicate these (R-H5).
5. R-H14: no move is proposed.

**For the closed index writer.** closed/INDEX.md's P7 line is out of date (says "on hold" and
"L = 10 kept as an interim fallback"). It should read: finished 2026-12-14 from saved output
(`active/inbox/2026-12-14_P7.md`); L = 10 withdrawn as a design input; e-hat(L) is followed by
P7i2.m1 (DF100) and P7i2.u2; reopens when a design contract sets a refresh interval other than the
published 10 or reuses an operator built at earlier steps. This is a finished task, not a closure
of the lag or reuse avenue.
