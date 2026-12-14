# Closed propose_next: record the answer on the one closed debt line left, TG-a6497d971d (job 20261214-022416_NONE_propose_next_a065, HEAD c7c8684)

Unaudited. No run, no GPU. Nothing closed, reopened or moved by this file.

## Why (decision value)
Next decision: whether G5 (every on-hold result is on one bench width) still needs a task from closed, or waits on a stated trigger. Precision: exact, one line. Effort: small (one closed follow-up, one line). Charter §9: debt comes before other new work.

## Observed
- `$SCRATCH/hn_logs/node/debt/DEBT_closed.txt` (2026-12-14T02:08:22, HEAD f08c678) lists `TG-a6497d971d`, the one item of the closed backlog.
- Active has answered: `active/inbox/2026-12-14_0230_closed_G5-bench-size-request.md` (commit d28a736, unaudited). No second width now; the first contract that would adopt a design or make a per-flop claim from it, after DERIV, owes it; its trigger is task DERIV state DONE.
- That file's FOLLOW-UP line does not clear the closed line: a FOLLOW-UP counts only in a file of the role that owns the hit (`node/FORMAT_DEBT.md` §4), here `closed/**` or `*_closed.md`. The debt run above is later than the commit and still lists the id.
- `STATUS.json`: DERIV is running, so the trigger has not fired.

## What the follow-up should do
Write into this file, at column 0, and repeat in its reply (the form check reads the reply):

    FOLLOW-UP: TG-a6497d971d -> trigger: task DERIV state DONE
    TRIGGER: task DERIV state DONE

Check at its HEAD that DERIV is not yet DONE and that active's answer is unchanged. If DERIV is DONE, the line points to the contract that carries the second width, or a request for one goes to active.

## Open items of this role: nothing new
- A1: already followed up; the closed audit comes with its contract.
- OH6: held on the owner's condition (`closed/INDEX.md`); I saw no fact that meets it.

## Follow-up recorded (job 20261214-022648_TG-a6497d971d_followup_235c)
Checked: DERIV is not DONE in STATUS.json (its status is the running main line), and active's answer is unchanged. The second bench width stays owed by the first contract, after DERIV, that would adopt a design or make a per-flop claim from it; until then results are labelled one width.

FOLLOW-UP: TG-a6497d971d -> trigger: task DERIV state DONE
TRIGGER: task DERIV state DONE
