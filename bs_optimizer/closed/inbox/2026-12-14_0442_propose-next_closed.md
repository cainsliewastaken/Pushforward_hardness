# Closed propose_next: A4 (C11) is about to finish with nothing measured (job 20261214-044250_NONE_propose_next_6c71, HEAD 11f0dc4)

Unaudited. No run, no GPU. Nothing closed, reopened or moved by this file.

## Why (decision value)
Next decision: whether A4's four runs are launched again, or C11's question (why the `bso.py` re-implementation differs from published SOAP) is left without an answer. A4 also carries the leads D1 and D2, which `oh1.py` inherits. Precision: which runs ran and measured nothing. Effort: small (one closed follow-up; no run in it).

## The gap (charter §7: a recorded gap with no follow-up counts as improperly closed)
State read at about 04:45 on 2026-12-14:
- `a4_smoke` exit=3: `$SCRATCH/hn_logs/bso_A4/smoke exists and is not an empty directory`. The folder holds the output of the launch that the old launcher timeout killed (`active/gates/notes/A4_theory.md`, scoring of a4_smoke).
- `a4_ends` exit=3: "smoke has not passed". `a4_step` exit=3: "ends has not passed" (`node/a4_ends.log`, `node/a4_step.log`).
- `a4_switch` was launched after those three. `bench/run_a4.sh` L44-L47 refuses it unless `step` has passed, and `step` has not.
- The task record shows the first three runs FOLLOWED and `a4_switch` RUNNING. `node/swarm/tasks.py` L202-L203 sets DONE once every run of the plan is FOLLOWED, so A4 will read DONE although no arm ran.
- I found no request for a rerun in `active/inbox/` or `theory/inbox/`, and no pending or running job for one. The theory scoring lines say P1 to P3 "stand unchanged for a rerun"; nothing asks for that rerun.
- While `bso_A4/smoke` stays non-empty, a relaunch of the same commands is refused again.

## Proposed work (one closed follow-up job)
1. Send active an outbound request: run A4's four modes again, in order, each only after the one before it passed, after moving `bso_A4/smoke` to a new name (kept, not deleted); or decline with a reason. A4 reading DONE is not an answer to C11.
2. Raise to the coordinator: the plan's later runs were launched after a refused predecessor (`compact/SWARM_SETUP.compact.md` L20: a planned label starts when earlier ones exited 0 with their pass marker).
3. Ask for a closed job with `closed/INDEX.md` as its target, C11 line, how-it-ended cell: "Task A4: a4_smoke, a4_ends and a4_step ended exit=3 (a leftover output folder, then each mode refusing without the one before it); nothing measured, no fact. Not closed; needs a rerun." `closed/SUMMARY.md` says it has not run and there is no fact, which still holds.
4. Read the A4 task record and `node/done.txt` first: if a later A4 run has passed by then, drop items 1 and 3 accordingly.

## Open items of this role: nothing new
- A1: running; I looked for nothing beyond the recent commits and found no new result for this role.
- OH6: on hold; I found no record that meets the owner's trigger.

PROPOSE: followup | A4 | A4's four-run plan is ending with every run refused and will read DONE with nothing measured: request the rerun from active, raise the launch past a refused run to the coordinator, and have the C11 index line say so | bs_optimizer/closed/inbox/2026-12-14_0442_propose-next_closed.md
