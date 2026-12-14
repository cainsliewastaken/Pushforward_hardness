# D4MSE.m1: knowledge audit (dispatcher fork of the knowledge expert, job 20261214-054559_D4MSE.m1_audit_70e5, HEAD b8c110a1)
Contract: bs_optimizer/active/inbox/2026-12-14_D4MSE.m1.md, contract_md5 9ad6de850aa8ac8ae1698893185e4ff1 (md5sum checked). No signature line: the verdict goes in the job's record.

QUOTE: bs_optimizer/active/inbox/2026-12-14_D4MSE.m1.md | With each arm at its own s_b, does A2's decrease resolve at k = 500, and what are the sign and size of A3

## RULINGS (BEST_STEP, verbatim; the ones the contract touches)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)
- Obeyed: Φ₁ is named a truncation, the comparison is one step, r_lin is named linearised, and L88 claims nothing about training, the best step or R.

## First item, R-H0b: PARTLY_MEASURED (PASS)
INDEX.md and ASSETS.md were read by the expert this fork holds; rows added since (DF56 to DF80) were searched at HEAD. Opened: DF80, DF64.
- The run's answer (real-loss decreases of A2 and A3 each at its own batch line scale s_b, squared error): not measured. DF80 L38 open (3) names this task. DF64 L34: the CE real loss at own scales is not measured either; D4.m1's arms A2s, A3s (theory/inbox/D4.m1.md L59) are CE. No own_mse folder and no planned ASSETS row holds it.
- Products: the reused states (ASSETS.md L65, DF73) and onestep_mse_r1 (ASSETS.md L293, DF80) exist; results.json md5 c0e3bd460338d0a559290c92407219ec equals the contract's. perseq_k500.pt has shape [4, 64, 1024] (four arms at c, c, c*, c*), so it holds no loss at s_b. No step vectors are saved, so rebuilding G̃⁺m⁻ and G̃⁺x̂_b is needed.

## Row
- R-H0b+ PASS: the table at L27-L32 was recomputed here from results.json (per-batch phi1, dGd, dec of A2, A3): s_b/c*, Φ₁ at s_b and the decreases at c* agree at all four states to the printed digits. L84's "within 4%" (k = 500) and "34%" (k = 550) and P5's 20.1% follow from it.
- R-H2 PASS: A2's 0.0043 (SE 0.0083) at k = 500 and 0.152 at k = 300 match DF80; score 32896 F matches results.json flops.
- R-H11 PASS: L88 "1 seed (5), squared error, single problem (synthetic bench), 4 states of one trajectory (3 late), oracle-quantity one-step readings, preliminary".
- R-H12 PASS: input folder, md5 and seeds named; the set and batch md5s are asserted (Method 1); output folder named; code commit goes to the wrapper's provenance.
- R-H14 PASS: a new task from the P7 miss of records/scores/d4mse_onestep_s5.json; no move.
- R-H15 N/A: two gain targets on one operator, no difference between optimizers. DF80's COVER-CHECKED line already names this task for the A2 miss and the k = 500 part.
- R-S1 PASS. R-S2 PASS: L60 keeps the weighted target open and labels the outcome one step, one seed, preliminary.

## Wording finding (does not block)
- W1: L17 and the Lookups (L78-L84) name the new folder $SCRATCH/hn_logs/bso_D4/own_mse_r1/ but not what it will hold (WORKER_GUIDE §4: each produced fact and asset with path and contents). State the files and contents (e.g. per-sequence F losses of the four arms per batch, results.json, provenance) so the planned ASSETS.md row can be written.

VERDICT: pass

## Outcome of d4mse_own_smoke_cpu (knowledge, job 20261214-064531_D4MSE.m1_fact_48b3, 2026-12-14)

NOT-A-RESULT: d4mse_own_smoke_cpu | CPU smoke on a tiny model (YD 8, YT 8, 4 batches, states k = 10, 20): it checks the code only (exit 0, SMOKE OK, D4OWN OK; $SCRATCH/hn_logs/node/d4mse_own_smoke_cpu.log L1-L83); its printed numbers are not bench quantities and it leaves no reusable product; SCORED with cell check (D4MSE.m1_theory.md L36)

Tooling, not a result: node/after_run.sh L23 refuses a GATE containing a dot, so after_run did nothing for this run ($SCRATCH/hn_logs/node/after_run.log L507: "refused: bad GATE or LABEL (D4MSE.m1 / d4mse_own_smoke_cpu); nothing done"); the same would hold for the real run d4mse_own_s5 under gate D4MSE.m1.
