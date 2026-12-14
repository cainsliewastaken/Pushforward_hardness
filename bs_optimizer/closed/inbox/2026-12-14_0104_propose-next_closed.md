# Closed propose_next: clear the 68 older closed debt lines that no job is queued for (job 20261214-010426_NONE_propose_next_d432, HEAD 207ace8)

Unaudited. No run, no GPU. Nothing closed or moved by this file.

## Why (decision value)
Next decision: for each line, whether a condition that revives a held item has been met, whether a recorded gap needs a task, or whether an owner item is still unanswered. Precision: exact, one line per id. Effort: medium (one closed job, 68 ids from 25 files, no run). Charter §9: a role's debt comes before its other new work.

## Observed
- `$SCRATCH/hn_logs/node/debt/DEBT_closed.backlog.txt` (written 2026-12-14T00:40:52, HEAD 9f3baf5) holds 68 single lines: 41 FU, 18 TG, 9 OQ.
- They come from 25 files. The largest: `active/inbox/2026-11-30_1301_active-admin-am_routing-proposals.md` (21), `active/ON_HOLD_2026-11-28.md` (7), `active/gates/notes/P6_theory.md` (4), `active/inbox/2026-11-30_1612_active-admin-am2_R10-R11-answer.md` (4).
- I found none of the 68 ids in a column-0 FOLLOW-UP or TRIGGER-CHECKED line under `closed/` or in a `*_closed.md` gate note.
- I found none of them in any job record under `$SCRATCH/hn_logs/swarm/queue/` (pending, running, held, done, failed).
- `node/swarm/sources.py` L156 queues no job for a BACKLOG count, so no code path will raise these lines. `2026-12-14_0050_propose-next_closed.md` left them as separate work; its ten lines are not among the 68.

## The follow-up (one closed job, writing this file)
1. Read the backlog file at HEAD and take its ids as the list.
2. For each id, read the source line and what has changed since (task records, `closed/INDEX.md`, `knowledge/INDEX.md`), then append one column-0 line below in the forms of `node/FORMAT_DEBT.md` §4. A line under `closed/` counts once committed.
3. TG ids: check the stated condition itself. A met condition gets a contract or assignment, not a `declined`.
4. OQ ids: find the owner's answer in `PROGRESS.md`, the CHARTER or the owner log. With no answer, leave the line owed and name it for the owner queue.
5. FU ids: an `assignment` target must be an open item; a `contract` target must be committed.
6. Lines of one source file may share their evidence, but each id gets its own line.

Done means: after the commit, `DEBT_closed.backlog.txt` lists only ids that this file names as still owed, each with the reason.

## Open items of this role: nothing new
- A1: its blocking ruling was raised in `2026-12-14_0000_propose-next_closed.md`.
- OH6: held on the owner's condition (`closed/INDEX.md`); I saw no fact that meets it.
