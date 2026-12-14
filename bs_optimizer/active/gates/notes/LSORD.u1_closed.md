# LSORD.u1 — closed audit (closed dispatcher fork, job 20261214-032656_LSORD.u1_audit_47d9, 2026-12-14)

HEAD: 7109ecf (job)
CONTRACT: bs_optimizer/theory/inbox/LSORD.u1.md md5 2884688990d65decfc1e4c80b5370846 (verified)
VERDICT: BLOCK (M1 the reading is at equal steps, not equal flops; M2 the open why has no hold record)
Read: the contract whole; closed/INDEX.md OH1 row and closed/SUMMARY.md; DF49, DF69; request R23; the R23 line of knowledge/SUMMARY.md; active/gates/notes/LSORD.u1_active.md and LSORD.u2_knowledge.md; `bench/oh1.py` at 8b899a1; the a1 and a3 json of bso_OH1_v2_mse_s{5,6,7} (CPU read). No run, no GPU, no commit.

## RULINGS
BEST_STEP L21, "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: order 2 is named a truncation of the scale rule (contract L8).
BEST_STEP §8 L191, "Anything about more than one step or about the final loss." Obeyed: the several-step reading is called a measurement (contract L8, L17).

QUOTE: bs_optimizer/theory/inbox/LSORD.u1.md | So on v2's own trajectories the order-2 arm ends lower at 3 of 3 seeds. This is the effect LSORD did not test.
QUOTE: bs_optimizer/theory/inbox/LSORD.u1.md | Signed, the task closes as decided from DF49 and the saved run folders; no run, no code.
QUOTE: bs_optimizer/knowledge/facts/DF49.md | Per flop: at SOAP's budget every design arm is above SOAP's end at every seed

## First item: R-H0c, already tried?
PASS. Tried, and the contract says so: the runs are OH1 v2's, OH1 is closed by the owner (closed/INDEX.md OH1 row: this task only, no research avenue, no revive condition), DF49 holds the end losses. Nothing is rerun. No closed or held item asks why the two scale orders end differently.

## Checked
The three differences (0.9527, 3.9332, 0.7420) match DF49. Recomputed from the saved json: line / jvp held-out ratio 0.986 / 0.813 / 0.820, 0.924 / 0.383 / 0.481, 1.022 / 0.762 / 0.869 at k = 50 / 100 / 600, below 1 at every checkpoint from k = 70; no negative eta in the 60 logged steps of either arm; arm times 38.8 to 45.5 s. The code difference stated at L40 is what `oh1.py` at 8b899a1 does.

## Row
R-H9 FAIL (M2). R-H14 PASS (new item; nothing moves back). R-H5 PASS (no repeat; no run). R-H1 PASS (on MSE the k = 1 line minimiser is the jvp scale clipped to the interval). R-H3 PASS (order stated). R-H4 FAIL (M1). R-H11 PASS (seeds 5, 6, 7, one run per cell, labelled preliminary at L18).

## Findings
M1 (must, L36). The arms are compared at the same 600 steps, not the same flops: the line arm spends 4.58 against 3.88 SOAP flops (DF49; 1.18 times at each seed in the saved `hl`). DF49's common-budget column gives line / jvp = 25.0708 / 23.0247 (seed 5, line higher), 13.6129 / 22.0220 (seed 6), 18.1510 / 16.0514 (seed 7, line higher). "Order 2 ends lower at 3 of 3" holds per step only. Fix: state both readings, with the budget named, in the Decision precision and in the reading.
M2 (must, L50). The task ends with the cause unread: L42 says the per-step pair on v2's own states has not been read, DF69 says one step does not explain the end losses, and its cover line leaves the several-step effect uncovered. The revive condition at L44 sits only in this inbox file, where no standing trigger reads it, and its first branch (choosing order 2 from an end loss) is what L14 says is not done. Fix: Done means states that the task closes the reading only; the why (R23 (a), MSE, several steps) is not closed but on hold, inconclusive; what would settle it is the per-step pair at v2's own states and, if that does not settle it, a paired several-step chain (R23's order); closed/INDEX.md gets that line with the revive condition in the commit that changes the state (the closed role writes it).

Not blocking: L44 "40–46 s" is 38.8 to 45.5 s in the saved json.

# LSORD.u1 — closed delta audit of the revision (closed dispatcher fork, job 20261214-035204_LSORD.u1_audit_8a59, 2026-12-14)

HEAD: 3d5dd19 (job)
CONTRACT: bs_optimizer/theory/inbox/LSORD.u1.md md5 c4c9d5f546cba8f222d8bfbf78b59ca2 (verified)
VERDICT: PASS (M1 and M2 of the block on md5 2884688990d65decfc1e4c80b5370846 are fixed; two wording points, not blocking)
Read: the revised contract whole and its diff from 7109ecf; closed/INDEX.md OH1 row; DF49, DF69; request R23 and its follow-up lines in active/inbox/2026-12-14_0015_propose-next_active.md; LSORD.u2's draft head. No run, no GPU, no commit.

## RULINGS
BEST_STEP L21, "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: order 2 is named a truncation of the scale rule (contract L8).
BEST_STEP §8 L191, "Anything about more than one step or about the final loss." Obeyed: the several-step reading is called a measurement (contract L8, L17).

QUOTE: bs_optimizer/theory/inbox/LSORD.u1.md | Order 2 is lower at 3 of 3 seeds at equal steps and at 1 of 3 at equal flops. The saved runs give both.
QUOTE: bs_optimizer/theory/inbox/LSORD.u1.md | This task closes the reading only.
QUOTE: bs_optimizer/theory/inbox/LSORD.u1.md | The per-step reading is not an accuracy-per-flop result and is not a ground for choosing order 2.

## First item: R-H0c, already tried?
PASS. The contract says tried: the runs are OH1 v2's, OH1 is closed by the owner (closed/INDEX.md OH1 row: this task only, no research avenue, no revive condition); nothing is rerun. The several-step part of R23 (a) has no other live task: LSORD covered one step, LSORD.u2 reads the u1 direction at one step.

## Row
R-H9 PASS (M2 fixed: the task closes the reading only, contract L52, L60; the cause is on hold, inconclusive, with what would settle it, L52, and a revive condition, L54; OWED line L70 files the closed/INDEX.md line; R23 stays in active/inbox as the open request). R-H14 PASS (new item, nothing moves back). R-H5 PASS (no repeat, no run). R-H1 PASS (arm difference as read in oh1.py at 8b899a1, checked in the first audit, text unchanged). R-H3 PASS (order stated). R-H4 PASS (M1 fixed: both budgets named, L12 and L36-L44; @Fsoap 25.0708/23.0247, 13.6129/22.0220, 18.1510/16.0514 and flops 4.58 / 3.88 match DF49). R-H11 PASS (seeds 5, 6, 7, one run per cell, preliminary). R-H0p on the whole: no theory object made a design choice; no several-step reading called theory.

## Findings (wording, not blocking)
W1 (L52). "40–46 s" is 38.8 to 45.5 s in the saved json.
W2 (L60, L70). The closed/INDEX.md line is a closed job of its own, so it cannot be promised for the state-change commit; its record column should name a path that survives the theory inbox merge, with the R23 request beside it.
