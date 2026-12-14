## RUN.u1.u2 audit, active role (dispatcher fork, job 20261214-110850_RUN.u1.u2_audit_5993, 2026-12-14, HEAD eafafa2a)

Contract theory/inbox/RUN.u1.u2.md, md5 17d2589d97c49d4a7881abd2b498a7e8 (checked). VERDICT: PASS. No must finding.

Recomputed on a login-node CPU from runu1_mse.pt (md5 caeb7fe6, checked), own script: 11/5/0 of 13; F root 0.0024208; batch roots mean, sd and range; 10 cap-set, 3 interior (1, 8, 16); the order-1 and whole-model slope ranges; F scales 0.0036280 and 0.0033195; caps 0.00141 to 0.00281; S_F = -2.50 at k = 500; a_2 < 0 and b_22 > 0 on all 64 batches and on F at k = 60. All match. The identity and its proof hold.

R-H00 PASS. The decision is named (whether a higher line order on u1 needs its order-2 coefficients on more than the batch) and either outcome was possible. No current design steps on u1; the item is the k = 60 difference the RUN.u1 record left uncovered, and its cost is a CPU reduction of seconds, already done.
QUOTE: bs_optimizer/records/facts/runu1.json | At k = 60, is the order-2 move the batch sample's or the state's (AGREE 0.846154 on 13 changed batches
R-H0a PASS. Theorem 2.6 gives the line model, no sign or size of a_2 or b_12 at a state; the split needs the saved coefficients.
R-H0b PASS. DF96 holds the sign agreement only, not F's slope at the batch scales. RUN.u2 and RUN.u1.u1 are other objects.
R-H0c PASS. LSORD.u1 (on hold) is the several-step question.
R-H0p PASS. Orders are named truncations, caps estimates, F a stand-in; no claim on R, the best step, training or end loss.
R-H5 PASS. Lookups present and accurate, with the movement-history line.
R-H6 PASS. No constant decides anything; DF96's 0.9 and 0.5 are left as read.
R-H8 PASS. Post hoc on a finished run, so no prediction; said so and labelled.
R-H10 PASS. No run, no GPU, no Slurm.
R-H13 N/A. No run.
R-H14 PASS. New item.
R-S3 PASS. Effort matches the work.

Non-blocking, for the fact and the theory line:
1. The 13 batches are selected on the batch's own slope being positive, so a swap to F is expected to pull them back. Record beside 0 of 13 that F's whole model has a positive slope on 0 of all 64 batches at their eta_1, and that the order-2 swap with the batch's order-1 part leaves 5 of 64 (recomputed).
2. "what differs from F is where the batch's order-1 model puts its minimum against the cap": the counts hold the batch's cap and eta_1 fixed and F's cap was not saved, so they show the order-1 slope differs, not the cap.
3. "the term's sign the state's on 11 of 13" is a count on a stand-in set; it does not replace DF96's "mixed" (0.846 < 0.9), and the DF96 update should keep both.
4. The order-2 swap still leaves 5 of 13, so "the move is the batch sample's" rests on the whole-model swap (order 1 and order 2 together); word it so.
