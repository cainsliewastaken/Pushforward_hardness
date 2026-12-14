# propose-next, role active (job 20261214-010933_NONE_propose_next_974a)

## Proposed: answer the two knowledge requests to active that have no FOLLOW-UP line

A search of `active/`, `theory/`, `closed/` and `PROGRESS.md` (this job) finds no answer to these two. The batch-radius and R24 requests (0016, 0027) are declined in the 0035 file, and the G5 bench-size request (0230) carries its own answer.

1. `active/inbox/2026-12-14_0050_knowledge_R-H15-T6-batch-pool-request.md`: why the batch-to-pool root-test ratio along the steps of oh1v4mse_T6_a2 and oh1v4mse_T6_a3 was smaller than the fact-based guess (DF39; MSE, seed 5, preliminary).
2. `active/inbox/2026-12-14_0105_knowledge_R-H15-closed-covers-request.md`: for each of the gaps (a) A3, (b) OH1, (c) A6, a task or "not needed, owner's closure" on record. It also reports that `STATUS.json` reads `on_hold_inconclusive` for those three while `closed/INDEX.md` marks them closed (owner, 2026-12-13); status is written by code, so that part goes to the code role, not a hand edit.

- **Work:** text only. No GPU, no run, no new fact. For each request and each of (a)-(c): a task, a fold-in, a trigger, or a decline with its reason, as a FOLLOW-UP line.
- **Decision value:** without these lines both results stay improperly closed (CHARTER §7).
- **Audit:** none (a record of answers, not a claim).

## Answers (job 20261214-015951_R-H15-requests_followup_b550, HEAD 79a4860)

**Batch-to-pool ratio (0050): not needed.** The missed parts are fact-based size guesses of a reported diagnostic (`active/gates/notes/OH1v4MSE_theory.md` L221-L224). The signed cap is the pool cap, so no step and no decision reads the ratio. No cause is claimed for the smaller ratio. Revive when a contract's step or decision uses a batch-only radius estimate on MSE (the same condition as the batch-radius decline in the 0035 file).

**Closed-task covers (0105): not needed, owner's closure (2026-12-13), for all three.**
- (a) Adam against its line optimum (A3). No pending decision reads it: our designs take their scale from the line model inside the cap. Revive only as the closed row says, a new task with a why question tied to a design decision (triggers (a)-(c), `closed/TRIGGERS_2026-12-01.md` §4).
- (b) The 2026-11-28 grid (OH1). Superseded by OH1v4 and its successors; the arms are confounded and no current design reads them. The NaN arms stay class undetermined and their losses are not used (THEORY §6.1: a non-finite loss is a software or arithmetic fault of that code). Revive when a design takes trans=none or prec=emp, or reuses that grid's code; it then tests this under its own contract. The line-order result stays in R23.
- (c) F4 has no saved log (A6). No consumer is named in the closed row. A task that needs F4 states so as a new task. Related, not a re-test: MCOS rev 2 (`active/inbox/2026-12-13_2354_propose-next_active.md`, unsigned, in audit) prints E/σ² beside F4's reading with a saved record, at step 105 but at rate 0.025, seed 5, while F4 is at rate 0.02.

**STATUS.json mismatch:** sent to the code role (status is written by code).

FOLLOW-UP: R-H15-requests -> answered: bs_optimizer/active/inbox/2026-12-14_0109_propose-next_active.md
FOLLOW-UP: T6-batch-pool -> declined: no step or decision reads the ratio; revive when one uses a batch-only radius on MSE
FOLLOW-UP: A3-cover -> declined: owner's closure; no pending decision reads it; revive as a new task with a why question tied to a design decision
FOLLOW-UP: OH1-grid-cover -> declined: owner's closure; superseded and confounded; revive when a design takes trans=none or prec=emp or reuses the grid code
FOLLOW-UP: F4-cover -> declined: owner's closure; no consumer named; a task that needs F4 re-measured states so as a new task
