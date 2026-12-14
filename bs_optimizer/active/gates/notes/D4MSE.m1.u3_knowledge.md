# D4MSE.m1.u3: knowledge audit (dispatcher fork of the knowledge expert, job 20261214-104558_D4MSE.m1.u3_audit_2439, HEAD 11869a0e)
Submission: bs_optimizer/theory/inbox/D4MSE.m1.u3.md, contract_md5 6b036bab0ed3dc6ac5a5575f57815d0f (md5sum checked). The active audit (D4MSE.m1.u3_active.md, BLOCK) was read; its M1 was re-checked here from the code and the saved results.

QUOTE: bs_optimizer/theory/inbox/D4MSE.m1.u3.md | A2 takes g*_I, not the pooled gain solved jointly with s

## RULINGS (BEST_STEP, verbatim; the ones the submission touches)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)
- Obeyed: Φ₁ is named a truncation and item 2 is stated as about Φ₁ only; nothing is claimed about training, the best step or R. See W2 for the k = 150 label.

## First item, R-H0b: PARTLY_MEASURED (PASS)
INDEX.md and ASSETS.md were read by the expert this fork holds; rows added since were searched at HEAD. Opened: DF93, DF63 (index line), DF80 (targets line), DF64.
- The margin on squared error at each arm's own scale: DF93 only (1 seed, undecided). No other seed, state set or D has it. Cross-entropy own-scale real loss is not measured (D4.m1: d4m1_smoke_cpu refused, done.txt L229; no later D4.m1 arm run).
- Products: own_mse_r1 results.json (md5 f024ffe71fc3bee904d8049193388246, ASSETS.md DF93 row) reused. Nothing new is made. No run.

## Row
- R-H0b+ N/A (no estimator is built).
- R-H2 FAIL (M1): the statement about the arms of d4mse_onestep_s5 / d4mse_own_s5 is wrong. The other numbers agree: ratios 0.23 / 0.08 / 0.28 with DF93 L37, "2.3 SE" at k = 500, and the cited lines (DF93 L6, L39, L43; THEORY L407-L408, L418, L563, L655; D4MSE.m1 L87).
- R-H11 PASS: "Preliminary, single-problem; squared error; 1 seed (5); three late states of one trajectory".
- R-H12 PASS: results.json path and md5 named; no new number is produced.
- R-H14 PASS: opened from difference 1 of records/facts/d4mse_own_s5.json; no move.
- R-H15 N/A: two gain targets of one design; no difference between optimizers; no new bullet owed.
- R-S1 PASS. R-S2 FAIL, inside M1 ("not of the two families").

## Finding (blocks)
M1. L25-L26, L37: A2's pooled gain is one value per tensor (20 tensors), not one gain for all tensors. bench/d4_onestep.py L1213-L1214 gives gI_loo of shape (batches, tensors), and L1373 hands it to A2. In onestep_mse_r1/results.json (md5 c0e3bd460338d0a559290c92407219ec) every A2 batch has 20 gains; their batch means run 0.142-0.650, 0.170-0.702, 0.114-0.608, 0.086-0.271 at k = 150, 300, 500, 550. A3's gains are also per tensor. So A2 is not in the subspace z = (s, sg·1): both arms are points of the same per-tensor family, the inclusion of item 2 says nothing about them, and T2's "both families" has one family. Merged as written, theory/ would hold a false statement about what DF93 compared. Minimal fix: state A2 as per-tensor pooled gains, drop the family inclusion, and reword T2 as a comparison of the two gain targets, each at its own scale. The answer (no further measurement now) rests on items 1 and 3 and does not depend on item 2.

## Wording findings (do not block)
- W1: L25 takes gains common to the batches; the arms' gains are leave-one-batch-out per batch.
- W2: "positive beyond 2 SE at all four states" includes k = 150, where all 64 A3s batches and 31 A2s batches are "left R or unclassified" (DF93 scales table). Say so there.
- W3: on merge, DF93 open item (1) and the line of knowledge/designs/SUMMARY.md on it ("to be settled by more states or a larger D") stay open and should also say that no measurement is run now, with T1-T3. DF93 and DF80 do not say that "pooled" means per tensor; the knowledge role adds that to the facts.

VERDICT: block
