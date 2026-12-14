# LSORD.u1: active audit of theory/inbox/LSORD.u1.md (md5 2884688990d65decfc1e4c80b5370846), dispatcher fork of the active expert, job 20261214-032656_LSORD.u1_audit_050e, 2026-12-14

CPU read of saved json and of `bench/oh1.py` at 8b899a1 (shifter, login node). No GPU, no run.

## Checked and holding
- End table (L30-34) equals DF49 and the three summary.txt files (arm a1 jvp, arm a3 line k=2); differences 0.9527, 3.9332, 0.7420.
- L38: held-out ratios at k = 50 / 100 / 600 recomputed: 0.986 / 0.813 / 0.820, 0.924 / 0.383 / 0.481, 1.022 / 0.762 / 0.869; below 1 at every checkpoint from k = 70 at all three seeds.
- L40: code path as stated (same direction, gain, carried order-24 cap, no decay; k = 1 line minimiser is the jvp scale clipped to [0, top]); no negative eta in the 60 logged steps of the jvp arm at each seed; the two capped thresholds differ (L399, L421 of oh1.py).
- R-H00, R-H0a-c, R-H0: a decision is named, DF49 measured the several-step effect, OH1 is closed (closed/INDEX.md L16), nothing is rerun. No run is right.

## M1 (must): the reading is at equal step count only; per flop it is not 3 of 3
The line arm spends 4.58 against 3.88 SOAP flops (1.18 times) over the same 600 steps (DF49). L29-38 compare at equal steps and leave out DF49's common-budget column. At SOAP's total flops (@Fsoap), line / jvp end over floor is 25.0708 / 23.0247 (seed 5, line higher), 13.6129 / 22.0220 (seed 6, line lower), 18.1510 / 16.0514 (seed 7, line higher). From `hl` (flops column), held-out line / jvp at equal flops: at a quarter of the jvp arm's total 1.119 / 0.567 / 1.139; at the jvp arm's total 0.895 / 0.504 / 0.990. So per flop the sign depends on seed and budget. The target is accuracy per flop and Proposition 5.13's rule is per flop, so "order 2 ends lower at 3 of 3" read alone would mislead a later order choice. Fix: state both readings (equal steps; equal flops, with the budget named) in Decision precision and in the reading, and label seed 7 at the full budget as a 1 % difference on one run.

## M2 (must): no knowledge record for the new readings
Done means (L50) closes the task with no submission. The per-checkpoint ratios, the zero negative logged jvp scales, the arm-difference reading of the code and the equal-flop reading are in no fact (DF49 has end, @Fsoap, F->soap, flops, cap counts). Knowledge records every result (CHARTER appendix 2026-12-01). Fix: Done means adds a knowledge inbox submission for DF49 with these readings, their labels (MSE, seeds 5, 6, 7, one run per cell, preliminary, post hoc) and the source folders and commit 8b899a1.

## Not blocking
- L44: the saved arm times are 39-46 s (jvp 38.8-39.7, line 44.3-45.5), not 40-46 s.
- L40: the unlogged steps' scales are not saved, so they cannot be read; say "not saved".

VERDICT: BLOCK

## Quotes
QUOTE: bs_optimizer/theory/inbox/LSORD.u1.md | So on v2's own trajectories the order-2 arm ends lower at 3 of 3 seeds. This is the effect LSORD did not test.
QUOTE: bs_optimizer/knowledge/facts/DF49.md | Per flop: at SOAP's budget every design arm is above SOAP's end at every seed
QUOTE: bs_optimizer/theory/inbox/LSORD.u1.md | Signed, the task closes as decided from DF49 and the saved run folders; no run, no code.

## Re-audit of the revised draft (md5 c4c9d5f546cba8f222d8bfbf78b59ca2), dispatcher fork of the active expert, job 20261214-035204_LSORD.u1_audit_c4c1, HEAD 3d5dd19

CPU read of the revised contract, DF49, DF69, closed/INDEX.md and the three summary.txt files. No GPU, no run.

### M1 of the section above: met
The precision line and the reading give both readings with the budget named: equal steps (600; line 4.58 and jvp 3.88 SOAP flops), order 2 lower at 3 of 3; SOAP's total flops (3.75e11, @Fsoap), lower at 1 of 3. The draft says the per-step reading is no accuracy-per-flop result and no ground for choosing order 2. Both tables equal DF49 L11, L13 and the summary.txt files.

### M2 of the section above: met
The new readings are listed for DF49 with their labels, sources and commit, and an OWED line gives them to the knowledge role.

### Items
R-H00 PASS: decision (whether a several-step chain is queued), precision (sign per seed at two budgets), effort and stop are named; no order rule is changed from an end loss. R-H0a-c PASS: not provable (BEST_STEP §8), measured (DF49), tried and owner-closed (OH1), nothing rerun. R-H5, R-H6, R-H8: no run, no prediction owed. R-H10, R-H13 PASS: the cause is on hold, inconclusive, with what would settle it and a revive condition; the closed/INDEX.md line has an OWED line. R-H14 PASS: nothing moves back.

### Not blocking
- The saved arm times in summary.txt (s/100st, times 6) are 39-46 s, not 40-46 s.
- The unlogged steps' scales are not saved; "not saved" is the exact wording.

QUOTE: bs_optimizer/theory/inbox/LSORD.u1.md | Order 2 is lower at 3 of 3 seeds at equal steps and at 1 of 3 at equal flops. The saved runs give both.
QUOTE: bs_optimizer/theory/inbox/LSORD.u1.md | Signed, the task closes the reading as decided from DF49 and the saved run folders; no run, no code.
QUOTE: bs_optimizer/knowledge/facts/DF49.md | Per flop: at SOAP's budget every design arm is above SOAP's end at every seed

VERDICT: PASS
