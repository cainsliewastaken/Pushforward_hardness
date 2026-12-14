# D4MSE.m1: closed audit

## First audit (dispatcher fork of the closed expert, job 20261214-054559_D4MSE.m1_audit_1316)
Contract: bs_optimizer/active/inbox/2026-12-14_D4MSE.m1.md, contract_md5 9ad6de850aa8ac8ae1698893185e4ff1 (md5sum checked), HEAD b8c110a1. No signature line: the verdict goes in the job's record.

### RULINGS (best_step/BEST_STEP.md, the ones the contract touches)
- §1: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
- §8: "Anything about more than one step or about the final loss."
- Obeyed: order 1, R dropped and kernel at θ are labelled on every Φ₁ number; one step; the label block claims nothing about training, the best step or R.

### First item, R-H0c: not tried (PASS)
- The reading asked for (real-loss one-step decrease of the pooled and the weighted gain on squared error, each at its own batch line scale) is in no fact and no closed or held line. DF80 L38 open item (3) names it as not made. results.json (md5 c0e3bd460338d0a559290c92407219ec) holds losses at c and c* only.
- D4.u1 / DF64 is the same split on cross-entropy, Φ₁ only. D4.m1 (theory/inbox/D4.m1.md L59) has own-scale arms A2s, A3s on cross-entropy, not squared error. RUN.u2 and DF74 read line scales on MSE along the pooled-gain direction, with no weighted arm: a different question.
- closed/INDEX.md OH5 (a measured gain over several steps) is not this one-step contrast; its revive condition is not used here.
- Not flawed by design: the theory gives Φ₁ at s_b by arithmetic (done in the contract, labelled) and no real-loss decrease there.

### Row
- The contract's table was recomputed from results.json: s_b/c* and Φ₁ at s_b for A2 and A3 and the decreases at c* agree at k = 150, 300, 500, 550; A1 and A2 carry equal gains in all batches, so "A2s is also A1 at its own scale" holds.
- R-H0p PASS on the whole contract: both arms are stand-in gains at one step; no outcome reads R, the best step or training; no training run follows.
- Needed? R-H0a–c PASS. R-H9 N/A (nothing moves to closed/). R-H14 PASS (new task, no directory move). R-H5 PASS (differences to D4MSE and D4.m1 stated, with why they can change the answer). R-H1 PASS (s_b is the corollary of Proposition 5.10: L/Q from the arm records). R-H3 PASS. R-H4 N/A (no baseline is run or compared; the states are those of D4MSE). R-H11 PASS (1 seed, preliminary, labelled).

### Findings (wording; none blocks)
- D1, the "not ahead" outcome bullet (L60): A3's gains were solved for c* (L23), and the weighted target depends on the scale it is solved for; the record of that outcome should say the weighted target at A3's own scale was not tested, and should call the pooled default a stand-in (theory/THEORY.md §5.14(d)2; D4MSE_closed.md D1, carried over).
- D2, Lookups (L81): the fact and the own_mse_r1/ contents this task will produce are not listed (WORKER_GUIDE §4).

DECISION: the memory gain target of the next derived design on squared error, pooled g*_I or curvature-weighted g*_{G̃,c*}, each arm at its own batch line scale
QUOTE: bs_optimizer/active/inbox/2026-12-14_D4MSE.m1.md | R-H0c closed: not_tried. closed/INDEX.md L20 (OH5) is a hold on several-step runs with a measured gain, not this one-step contrast.
VERDICT: PASS (no must finding; D1, D2 wording)
R-H0c: not_tried
ROW: PASS
