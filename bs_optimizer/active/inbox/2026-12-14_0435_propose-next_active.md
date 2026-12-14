# OH1v4MSE: close its three open RUN lines as not to be rerun (active role; job 20261214-043529_NONE_propose_next_3374, HEAD fb826f1)

Unaudited. A hold condition goes to the closed role, cost to the active role. No run, no training, no GPU.

## What is open
- `oh1v4mse_a1_s7`: ran 02:15–03:07 on 12-14, exit 5, no result file; scored missed, nothing measured (`active/gates/notes/OH1v4MSE_theory.md`, "Score of oh1v4mse_a1_s7"). Its MISS-ROUTED line leaves a rerun to the active role.
- `oh1v4mse_a2_s7`: ran 03:45–04:35 on 12-14, exit 5 (arm exit 124), no `mse_s7_a2.json` (`$SCRATCH/hn_logs/node/oh1v4mse_a2_s7.log`).
- `oh1v4mse_a3_s5`: not run. The driver stopped the OH1v4MSE chain at `a2_s7` (`$SCRATCH/hn_logs/swarm/drivers/tb_oh1v4mse_2.log`), so it will not launch it.
- The task still reads "run or drop each of the 3 runs", with `a1_s7` "awaits the owner".

## This was already decided
The signed MSEgap contract (rev 5.2, md5 090e6bf1, ALL_FOUR_PASS: `active/gates/notes/MSEgap_active.md` L411, L467), decision (2), L21: drop `a1_s7` / `a2_s7` ("a hold, not an adoption") and do not run `a3_s5`. That was not carried into the OH1v4MSE task. The two seed-7 runs were then put to the owner with `a3_s5` (yes, prompt 95) and launched: about 100 minutes of login GPU over the two, with nothing measured.

## Ruling
- **`a1_s7`, `a2_s7`: no rerun.** Arm 1 against arm 2 is read at seeds 5 and 6 (+7.36, +6.69; paired SE 0.34; single problem, preliminary). A third seed changes no decision (R-H00; theory, "R-H7 ruling").
- **`a3_s5`: not run.** It differs from ppool in three ways (MSEgap rev 5.2 L15). Theory's earlier "It should run" (`OH1v4MSE_theory.md`, R-H7 ruling) predates MSEgap. Since then arm A found the gap carried by the gain's level, not by per-step estimation noise (DF26; 1 seed, preliminary).
- **No owner question is left for this task.** The owner's yes allowed the runs; not running one spends nothing.
- **Revive:** a design contract proposes a per-step pooled gain (no window) on MSE, or needs a third seed of arm 1 against arm 2.
- **If revived, the signed lines cannot be reused as they are** [estimate]. `a3_s5`'s limit is 1.5 × 600 × 3.091 = 2782 s. On login13 the `a1_s7` smoke ran at 722 s per 100 steps, about 4300 s for 600 steps (theory's score note). A revived line needs its step time measured on the card it will run on.

## To record
- Task OH1v4MSE: no run is pending; the three lines are closed as above. `a2_s7` is still to be scored by theory.
- The closed role's OH1 index correction (`closed/inbox/2026-12-14_0435_propose-next_closed.md`) can cite this note once audited: no rerun is wanted.

PROPOSE: ruling | OH1v4MSE | record that oh1v4mse a1_s7, a2_s7 and a3_s5 are not to be (re)run, per signed MSEgap rev 5.2 decision 2; clears the owner wait on a1_s7 | bs_optimizer/active/inbox/2026-12-14_0435_propose-next_active.md
