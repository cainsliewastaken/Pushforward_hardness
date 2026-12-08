# Knowledge requests: follow-ups found during the knowledge rework (main session, 2026-12-07; filed 2026-12-08)

Found while building `knowledge/ASSETS.md` and `knowledge/INDEX.md`; none was acted on then.

1. **OH1 v4 MSE T6 runs have no fact.** The runs in `$SCRATCH/hn_logs/bso_OH1_v4_mse_T6/` finished and left products, but no fact records their result. Archive the result (fact file, INDEX line, ASSETS rows) or answer each label with NOT-A-RESULT / NOT-NEW.
2. **KG2 is out of date.** `knowledge/facts/KG2.md` (two code paths give different losses at the same state) still calls the TF32 flag only the "probable cause, from reading the code"; `knowledge/SUMMARY.md` says the cause was found by the D1 diagnostic `d1_gpu_replay_diag`. Update KG2 from that run.
3. **The run backlog.** About 209 finished runs owe a fact (debt backlog, kind `knowledge run`). Theory marks the smoke and check runs among them with the SCORED cell `check` (they owe none); the rest are real results that need facts.
