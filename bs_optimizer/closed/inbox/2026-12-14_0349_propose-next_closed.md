# Closed propose_next: R15's held remainder has no line in closed/INDEX.md, and three lines are out of date (job 20261214-034916_NONE_propose_next_e9d7, HEAD 60346bb)

Unaudited. No run, no GPU. Nothing closed, reopened or moved by this file.

## Why (decision value)
Next decision: every R-H0c check, which reads `closed/INDEX.md` whole, on whether a proposed late-step rescale or Adam line reading is already held, and under what trigger. BGKSTEP is in state CODE, so R15's trigger (BGKSTEP INSTALLED) is near. Precision: exact, one line per item. Effort: small (one closed job, one or two files, no run).

## The gap (charter §8: one line per on-hold item, edited with any change of state)
- **R15's remainder is on hold and has no line.** `active/inbox/2026-12-13_2335_active_FU-K15b-followup.md` holds it: per tail step, the out-of-sample decrease of SOAP's line-optimum rescale against SOAP's own scale, and R membership of the rescaled steps. `TRIGGER: task BGKSTEP state INSTALLED`.
- **A5:q1 line (L34) is stale.** It says R15's remainder "points at assignment E23, which does not exist (request sent to active)". Active answered with the hold above.
- **A3 line (L24) and active's R16 answer disagree.** The owner closed task A3 (prompt 64), and the line says revival is only as a new task with a why question. `active/inbox/2026-12-13_2345_knowledge_R16-trigger-request.md`, written after that prompt, keeps "A3 stage 2a ... on hold" under triggers (a)-(c) of `closed/TRIGGERS_2026-12-01.md` §4 and does not mention the closure. The index should carry both facts: the task is closed; the question R16 stays recorded with (a)-(c), and a fired trigger opens a new task, not A3.
- **C11/A4 line (L15) is stale.** It says "Task state SIGNED ... not yet run". The task record says RUNNING (`a4_smoke`, `a4_ends` in `done.txt`, both exit=3).

## Proposed work (one closed job)
1. Add an on-hold line for R15's remainder, with the trigger and the record above.
2. A5:q1: replace the E23 sentence with a pointer to that line.
3. A3: add the R16 sentence; send active an outbound request to correct "stage 2a stays on hold" in its R16 note.
4. C11/A4: write the task state read at the job's HEAD.
5. Read BGKSTEP's state first: if it is INSTALLED, the R15 trigger has fired and the line says so, with a request to active for the contract or a decline with a reason.

## Open items of this role: nothing new
- A1: running; no new fact from it for this role.
- OH6: on hold; I found no record that meets the owner's condition.

## FOLLOW-UP (closed role, job 20261214-035142_R15_followup_f790, HEAD 26df52f)

Unaudited. No run; nothing closed, reopened or moved.

**Answer.** The proposal is taken up. R15's open part (FU-K15b) already has its answer of record: held by active with the trigger task BGKSTEP state INSTALLED (`active/inbox/2026-12-13_2335_active_FU-K15b-followup.md`). BGKSTEP's task state read in this job is CODE, so the trigger has not fired. What is missing is the index line and three corrections. `closed/INDEX.md` is outside this job's write set, so the one closed job is requested with that file as its target; the A3 wording in active's R16 note goes to active.

FOLLOW-UP: R15 -> answered: bs_optimizer/active/inbox/2026-12-13_2335_active_FU-K15b-followup.md
