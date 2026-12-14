# Knowledge requests: follow-ups found during the knowledge rework (main session, 2026-12-07; filed 2026-12-08)

Found while building `knowledge/ASSETS.md` and `knowledge/INDEX.md`; none was acted on then.

1. **OH1 v4 MSE T6 runs have no fact.** The runs in `$SCRATCH/hn_logs/bso_OH1_v4_mse_T6/` finished and left products, but no fact records their result. Archive the result (fact file, INDEX line, ASSETS rows) or answer each label with NOT-A-RESULT / NOT-NEW.
2. **KG2 is out of date.** `knowledge/facts/KG2.md` (two code paths give different losses at the same state) still calls the TF32 flag only the "probable cause, from reading the code"; `knowledge/SUMMARY.md` says the cause was found by the D1 diagnostic `d1_gpu_replay_diag`. Update KG2 from that run.
3. **The run backlog.** About 209 finished runs owe a fact (debt backlog, kind `knowledge run`). Theory marks the smoke and check runs among them with the SCORED cell `check` (they owe none); the rest are real results that need facts.

## Merged (knowledge, 2026-12-13, HEAD c3a3c9e)
- Item 1 (OH1 v4 MSE T6 runs): each label has its own debt line and job; the run-fact lines `oh1v4mse_T6_a1`, `oh1v4mse_T6_a2`, `oh1v4mse_T6_a3` (done.txt L121, L117, L118) and the cover lines DC-374ca594, DC-6830e318, DC-7c310622, DC-65e9d73e (`$SCRATCH/hn_logs/node/debt/DEBT_knowledge.check.txt`). They clear when the fact jobs archive the outcomes; this file adds nothing to them.
- Item 2 (KG2): done. `knowledge/facts/KG2.md` corrected in place (cause: the TF32 flag at the GPU draw, shown on `ys.draw` by d1_gpu_replay_diag, pool md5 18eb45c8… at TF32 off vs 718b0b1b… at on; the token count at seeds 31001/31002 and the ρ̂-agreement reason stay open); INDEX.md line updated; old text in `knowledge/history/KG2_before_cause_confirmed_2026-12-13.md`.
- Item 3 (run backlog): owned by the debt line `DEBT knowledge: BACKLOG run 202 (was 210 at baseline)`, list `$SCRATCH/hn_logs/node/debt/DEBT_knowledge.backlog.txt`; each item clears as a new one does.
FOLLOW-UP: DC-034d8a4d -> answered: bs_optimizer/knowledge/facts/KG2.md
