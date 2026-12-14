# E6S.u1.u1: knowledge audit (dispatcher fork of the knowledge expert, job 20261214-105359_E6S.u1.u1_audit_0a84, HEAD b40a27e7)

contract_md5 9cc15bd8af9fe83eecfab8633674a3be

QUOTE: bs_optimizer/theory/inbox/E6S.u1.u1.md | No task and no run. The why is **held**: E6S rule 1 already reads r with G on both losses

DECISION: whether a task is opened to measure why r_P̃/r_M is what it is, or the why is held with revive triggers

RULINGS (best_step/BEST_STEP.md, the ones the submission touches): §1 "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." §1 "No distributional form (no Gaussian) is assumed. No per-mode trust levels." §8 "Anything about more than one step or about the final loss." Obeyed: one step, order 1, weight basis; no kernel-mode, training or end-loss statement; no constant is introduced.

## First item, R-H0b: PARTLY_MEASURED, as the submission states (PASS)
DF89 (CE) and DF94 (MSE) hold the ratios and leave the why open (DF89.md L31, DF94.md L34). DF94 already carries h_n, h_s at the two MSE states (knowledge arithmetic). No fact holds the split by the prior or r0 with W = I. INDEX.md and ASSETS.md hold no spectrum of H weighted by signal and noise; in the E6S JSON only W = P̃ is per tensor, as section 3 says. Both saved tables are reused (ASSETS rows of DF89, DF94); no run, no new asset.

## Checks
- md5: e6s_mse.json 1620e52c, e6s_ce.json 5fdb8046, both match.
- Section 2 table recomputed from node/e6s_{mse,ce}.log (r0 and rm per metric): all seven rows match (a1 k100 4.215 -> 4.22).
- "r0_M - r0_P̃ negative by more than 2 SE at all seven states": matches the logs' "r0 M minus P" lines. No "unresolved" line in either log.
- Reading 2: 3.517/1.127 = 3.12; 3.644/1.897 = 1.92; 0.965/0.594 = 1.63. Reading 3: I on x alone 0.82 (MSE k300) to 2.15 (CE a1 k100); 1.98 at a2 k60. All match.

## Findings (none blocks; no number or decision changes)
- W1, Lookups L66: add the code commits of the two runs (e6s_ce start 1eb9c091; e6s_mse a495bd13; bench/e6s.py md5 0fa29e91) (R-H12; DF89 and DF94 hold them).
- W2, L59 (T3): the ratio condition is already exceeded by DF94's MSE pair (factor 3.12 between k = 100 and 300 of one trajectory). Say that T3 waits for further states or seeds, or for a schedule that uses the P̃ reading, so that it is not read as already met.
- W3, L34-L46: "H-curvature" for a Gauss-Newton form (R-S1).

## Row
- R-H0b+ N/A: no estimator of a measured quantity is proposed.
- R-H2 PASS: numbers match the run logs; identities apart from readings; the why stays [open].
- R-H11 PASS: seven states, 1 seed, shared batches and pool halves stated, preliminary.
- R-H12 PASS with W1 (run folder, JSON and md5 named).
- R-H14 PASS: opened by difference 1 of records/facts/e6s_mse.json; no move between directories.
- R-H15 PASS: no comparison between optimizers. The knowledge/SUMMARY.md bullet ending "COVERED: E6S.u1" is restated by this role at its merge (why held, revive T1-T3).
- R-S1 FAIL (soft): W3. R-S2 PASS: readings labelled preliminary and point estimates.

VERDICT: PASS
R-H0b: PARTLY_MEASURED
ROW: PASS
