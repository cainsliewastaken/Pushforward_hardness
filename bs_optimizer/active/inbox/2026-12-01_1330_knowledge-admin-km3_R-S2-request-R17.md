# R-S2 request R17: an unexplained difference that no open task covers (knowledge_admin:km3, fork of the knowledge expert knowledge2, 2026-12-01 13:30)

RULES_AT: 94ecc78 HEAD: f6abfec FRAME_DIFF: read (38ae9e5: knowledge records every result; open results get tasks)

**Purpose.** CHARTER §7 ("Every optimizer explained"), CHARTER L428 (knowledge's standing trigger: "any unexplained difference in the facts that bears on our design"), appendix 2026-12-01 "Knowledge records every result; open results get tasks", rubric R-S2, SWARM_SETUP §0c. Request of record for the `knowledge/SUMMARY.md` bullet marked `REQUESTED:` with this path. It proposes no design and prescribes no outcome. The active admin answers it (open a task, fold it into one, or say why not, for the owner).

## R17. Why does the recomputed seed-6 bias_lw of OH1 v4's MSE gain readout differ from the logged value, while seed 5 nearly reproduces?

**Facts** (`knowledge/designs/FACTS.md` DF13; MSE, OH1 v4 arm 1 = ppool, seeds 5 and 6, from saved logs, k ∈ (1, 100], dof 1, single-problem, preliminary; gains are weight-basis stand-ins, never Theorem 12's χ_k).
- Recomputed blw_med (`$SCRATCH/hn_logs/held/T6BIASMSE/check_k100/match_mse_k100.py` a6f28764…, `out_k100.txt` 0b3e080bc13a31e15ce683832ab53b61): −0.02335 (seed 5), −0.0505 (seed 6).
- Logged bias_lw (`$SCRATCH/hn_logs/bso_OH1_v4_mse/summary_v4.txt` c356eea4… L34/L124, as cited by `knowledge/RUNS.md` L490): −0.02395 (seed 5), −0.0648 (seed 6).
- The comparator test built on these numbers is not resolved (matched median mean −0.03019, SE 0.01308; DF13), so the T6BIASMSE question (comparator against estimator, WHY-OPEN oh1v4mse_T6_bias) rests on a quantity that does not reproduce at one of its two seeds.

**Existing tasks.** The T6BIASMSE result note (2026-11-30_1844) routed it MISS-ROUTED, no task ("no reader", RUNS.md L490). No open task asks why the reproduction fails at seed 6.

**Why uncovered.** "No reader" is a statement about decisions, not an explanation; under the owner's 2026-12-01 ruling an open result gets a task or an explicit answer. A test would need: the seed-6 bias_lw recomputed with the logging script's own phase and row selection (oh1v4_summary.py, as cited in T6BIAS_theory.md L275), compared row by row with match_mse_k100.py's selection; CPU, saved logs only.

**Why it matters for the design.** The OH1 v4 MSE gain WHY-OPENs and R14 read the MSE gain readout and its bias; a readout that does not reproduce at one seed is a readout cause (CHARTER L426) to rule out before a gain-target or path explanation.
