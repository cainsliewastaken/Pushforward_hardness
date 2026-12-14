# Closed propose_next: the OH1 index line says three OH1v4MSE runs await the owner's yes; two of them have since run and measured nothing (job 20261214-043529_NONE_propose_next_2ae4, HEAD fb826f1)

Unaudited. No run, no GPU. Nothing closed, reopened or moved by this file.

## Why (decision value)
Next decision: what an R-H0c check reads about the MSE leg of the derived gain (whether seed 7 is still pending). `closed/INDEX.md` is read whole by those checks. No design decision changes. Precision: exact. Effort: small (one closed job, one cell, no run); it can go with the next edit of `closed/INDEX.md`.

## The gap
- `closed/INDEX.md`, OH1, revive cell: "3 further signed runs in OH1v4MSE await the owner's yes".
- `$SCRATCH/hn_logs/node/done.txt`: `oh1v4mse_a1_s7` and `oh1v4mse_a2_s7` ran on login13 and ended exit=5. There is no `oh1v4mse_a3_s5` line.
- Arm 1 at seed 7 hit its time limit with no result file (`active/gates/notes/OH1v4MSE_theory.md` L275-L278, scored `check`).
- Arm 2 at seed 7: its log reads "seed 7 arm 2 exit 124" and "COMPLETION FAILED", and no `mse_s7_a2.json` exists. It is not scored yet (the run had just ended); theory's scoring job owns that.

## Proposed edit (one closed job, target `closed/INDEX.md`, OH1 row, revive cell)
Replace "3 further signed runs in OH1v4MSE await the owner's yes and the why is BGPRIOR" by:

    Of the 3 further signed runs in OH1v4MSE, the two at seed 7 hit their time limit and wrote no result (`$SCRATCH/hn_logs/node/done.txt`, exit=5); arm 3 at seed 5 has not run; a rerun is the active role's call (`active/gates/notes/OH1v4MSE_theory.md` L278); the why is BGPRIOR

All other cells and `closed/SUMMARY.md` are unchanged (its MSE reading at seeds 5 and 6 still stands).

## Open items of this role: nothing new
- A1: the M-op contract (rev 2) is in audit or build; I found no new result from it for this role.
- OH6: on hold; I found no record that meets the owner's trigger.
- OH2, OH3, OH5, OH1v5, P7: their trigger tasks (D6, BGPRIOR, P7i2) are not DONE.

PROPOSE: closed_index | OH1 | correct the OH1 revive cell, which still says the two seed-7 MSE runs await the owner's yes | bs_optimizer/closed/inbox/2026-12-14_0435_propose-next_closed.md

## Follow-up (job 20261214-043749_OH1_followup_765e, HEAD 3f86f56)
Checked: the node logs read "seed 7 arm 1 exit 124" (`node/oh1v4mse_a1_s7.log` L19) and "seed 7 arm 2 exit 124" (`node/oh1v4mse_a2_s7.log` L24), both then "COMPLETION FAILED"; `bso_OH1_v4_mse/` has no `mse_s7_a1.json`, `mse_s7_a2.json` or arm-3 file. The proposed edit stands. This job writes only this file, so the edit to the OH1 row is sent to a closed job with `closed/INDEX.md` as its target (outbound item of the reply).
