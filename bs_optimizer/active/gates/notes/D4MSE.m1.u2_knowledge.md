# D4MSE.m1.u2: knowledge audit (dispatcher fork of the knowledge expert, job 20261214-055035_D4MSE.m1.u2_audit_c5f9, HEAD f47409a4)
Submission: bs_optimizer/theory/inbox/D4MSE.m1.u2.md, contract_md5 46e2153b63715e2a172d012ace9a6d10 (md5sum checked).

QUOTE: bs_optimizer/theory/inbox/D4MSE.m1.u2.md | The sign of the Φ₁ contrast equals the sign of the real-loss contrast at 4 of 4 states.

## RULINGS (BEST_STEP, verbatim; the ones the submission touches)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)
- Obeyed: Φ₁ is named a truncation (L25), the reading is one step on the kernel at θ, the k = 150 steps are "left R or unclassified" (L40), and L68 claims nothing about training, the best step or R.

## First item, R-H0b: PARTLY_MEASURED (PASS)
INDEX.md and ASSETS.md were read by the expert this fork holds; rows added since (DF56 to DF80) were searched at HEAD. Opened: DF80, DF64.
- The run's answer (sign of the Φ₁ contrast c* against c on squared error, set beside the saved real-loss A2 − A1): not in knowledge/. DF80 L38 open (2) records that no scale or spread reading exists for squared error; DF64 is cross-entropy only.
- Partly made elsewhere: theory/inbox/D4MSE.u1.md (drafted in the same batch, unaudited, no fact yet) already tabulates s_b/c, c_u/c and V for arm A1 at the four states, with the same values as L29-L32 here. It does not set c* against c (arm A2). See W1.
- Products: onestep_mse_r1 (ASSETS.md row, DF80) reused; md5 c0e3bd460338d0a559290c92407219ec matches. Nothing new is made.

## Row
- R-H0b+ PASS: recomputed on the login node from results.json (per-batch dGd, phi1, dec of A1, A2; cstar.uGu_D): r, V, s_b/c, c/s_b, c*/s_b, the Φ₁ contrast and A2 − A1 at all four states, the thresholds 0.033 and 0.353, Q and L equal between A1 and A2, and the identity's value all agree with L19-L36 (one rounding, W2). SEs and the r_lin counts (2 and 24 of 64) match DF80 L12, L23-L26.
- R-H2 PASS: the cross-entropy figures at L38 (r > 1, V 1.23 to 0.10) match DF64.
- R-H11 PASS: L68 "Preliminary, single-problem; squared error; 1 seed (5); four states of one trajectory of published SOAP; oracle quantities".
- R-H12 PASS: run folder and md5 named, the reproducing script is inline; the producing commit is DF80's (1a38a5f1 to 6f787701).
- R-H14 PASS: a new task from difference 3 of records/facts/d4mse_onestep_s5.json; no move.
- R-H15 N/A: two scales of one design, no difference between optimizers; no new bullet owed.
- R-S1 PASS. R-S2 PASS: L40 keeps V, r and the size agreement as not derived.

## Wording findings (do not block)
- W1: L15 and the Lookups (L62-L64) do not name theory/inbox/D4MSE.u1.md, whose table already holds s_b/c and V of arm A1 at the four states. The added content here is the arm-A2 comparison (r, c*/s_b, the contrast and its sign). When archived, V and s_b/c are recorded once.
- W2: L35 "2.39 times s_b": (c + c*)/(2 s_b) at k = 300 is 2.3849, so 2.38.
- W3: the Lookups do not say which fact the reading becomes (WORKER_GUIDE §4). Owed on signing: a preliminary fact holding the L27-L32 table.

VERDICT: pass
