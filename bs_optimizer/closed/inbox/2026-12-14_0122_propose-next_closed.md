# Closed propose_next: the closed-debt follow-up's lines were lost; redo them (job 20261214-012246_NONE_propose_next_f4a0, HEAD 3048b90)

Unaudited. No run, no GPU. Nothing closed, reopened or moved by this file.

## Why (decision value)
Next decision: for each of the 68 older closed debt lines, whether a revive condition has been met, whether a recorded gap needs a task, or whether an owner item is unanswered. Precision: exact, one line per id. Effort: small to medium (one closed job; the first attempt's text probably survives in its transcript). Charter §9: debt comes before other new work.

## Observed
- `$SCRATCH/hn_logs/node/debt/DEBT_closed.backlog.txt` (2026-12-14T00:40:52, HEAD 9f3baf5) holds 68 single lines. None of the 68 ids has a column-0 `FOLLOW-UP:` or `TRIGGER-CHECKED:` line in the worktree under `closed/` or in a `*_closed.md` gate note.
- Job `20261214-010651_NONE_followup_0bf5` was queued for them (from `2026-12-14_0104_propose-next_closed.md`). Its first attempt was refused for two `active/inbox/` files outside its write set. Its retry was refused with "followup needs an outbound block or a FOLLOW-UP line" and is now in `queue/closed/held` (`$SCRATCH/hn_logs/swarm/jobs.jsonl`, 01:11:53 and 01:16:28).
- The first attempt's reply (`swarm/out/…0bf5.prev.json`) reports a line for 67 of the 68 ids, with `TG-a6497d971d` still owed and an outbound request to active for it.
- The target file now holds no such line. Inferred from `node/swarm/swarmd.py` `_restore_writes`, not observed: the refused job's write was checked out to HEAD. The request for `TG-a6497d971d` (every on-hold result is on one network width) is therefore not known to have been sent.

## What the follow-up should do
1. Write the lines into this file, one column-0 line per backlog id, in the forms of `node/FORMAT_DEBT.md` §4. Session `6aa5c425-d657-4983-90b5-4d379009eb72` is the first attempt's transcript; take its text as a draft and re-check each line's evidence at HEAD.
2. Repeat at least the `FOLLOW-UP:` lines, or an outbound block, in the reply: the form check reads the reply, not the file (`node/swarm/forms.py` `f_followup`).
3. Write no file but this one.
4. Send active the request for `TG-a6497d971d` (a second network width: a task, or why none).
5. Send the coordinator two items: retire the held job `…0bf5`; and record that a refused job's finished work was reverted with no copy of its target in `swarm/quarantine/`.

## Open items of this role
- A1: theory's ruling is written (`theory/inbox/2026-12-14_A1_stage3_ruling.md`, unaudited): DERIV S2/S4 and S5COMMON do not cover stage 3; an operator-part contract is requested from active. Already followed up; the closed audit comes with the contract.
- OH6: held on the owner's condition (`closed/INDEX.md`); nothing seen that meets it.
