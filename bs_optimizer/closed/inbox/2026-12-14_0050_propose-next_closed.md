# Closed propose_next: ten closed debt lines stay open after their jobs ran (job 20261214-005045_NONE_propose_next_c00d, HEAD 20fdf34)

Unaudited. No run, no GPU. Nothing reopened or closed by this file.

## Why (decision value)
Next decision: for each of the ten lines, whether a revive trigger fired or a recorded gap needs a task. Precision: exact (one line per item). Effort: small (one closed job, no run). Charter §9: a role's debt comes before its other new work.

## Observed
- `$SCRATCH/hn_logs/node/debt/DEBT_closed.txt` (written 2026-12-14T00:40:52, HEAD 9f3baf5) lists ten single closed lines, apart from the two BACKLOG counts.
- Each id was found in one or more job records under `$SCRATCH/hn_logs/swarm/queue/`; none of those jobs is pending, running or held.
- `node/swarm/sources.py:169` skips a source it has already queued, so a line gets one `debt:` job. L172-L175 set that job's write set to the file the line is found in.
- `node/FORMAT_DEBT.md` L64-L66: a clearing line counts only in a file of the role that owns the hit (closed: `closed/**`, `*_closed.md`).
- So for eight lines the first job could write only where the answer does not count: `active/ON_HOLD_2026-11-28.md`, `active/inbox/..._followup-answers.md` or `STATUS.json`.
- Of the other two, one job that wrote a closed file ended `failed` (TG-ac93a9831e) and one had an empty write set (FU-fbf8f674b3).

## The follow-up (one closed job, writing this file)
It checks each item at HEAD and appends one column-0 line per id below, in the form of `node/FORMAT_DEBT.md` §4. This file is under `closed/`, so the lines count once committed. The earlier answers are what those jobs replied; this fork has not re-checked them.

| id | line is in | earlier answer (job) |
|---|---|---|
| TG-ac93a9831e | `active/gates/notes/T6BIAS_theory.md` | trigger not fired (…180711_4b02) |
| FU-fbf8f674b3 | `active/gates/notes/T6BIAS_theory.md` | assignment E5 (…180711_0d93); confirm it is an open item |
| TG-4cfb318a2e | `active/ON_HOLD_2026-11-28.md` | declined: preamble line, not a trigger (…160442_66cd) |
| TG-5791144e2a | `active/ON_HOLD_2026-11-28.md` | trigger not fired (…181920_c064) |
| TG-9676e62895 | `active/ON_HOLD_2026-11-28.md` | declined: a closed follow-up line that quotes OH6's condition (…181920_af82) |
| TG-c414d0c393 | `active/inbox/2026-12-01_1340_..._followup-answers.md` | trigger not fired (…160442_b8df) |
| TG-339fd91788 | same file | trigger not fired (…160442_6538); A1's state has changed since, re-read it |
| FU-897a49d397 | `STATUS.json`, A3 | none; A3 has since been closed by the owner (`closed/INDEX.md`, A3) |
| FU-0785f30bff | `STATUS.json`, A6 | none; A6 has since been closed by the owner (`closed/INDEX.md`, A6) |
| FU-03df941795 | `STATUS.json`, P3 | none |

Done means: after the commit, `DEBT_closed.txt` lists none of the ten ids.

## Not covered
- The closed BACKLOG lines (`DEBT_closed.backlog.txt`) are still owed; `sources.py` L156 queues no job for a BACKLOG count. A batch for them is separate work.
- `closed/INDEX.md` C11 still says A4 is PROPOSED with contract rev 1, and A2:q1 says q1.r1 is a draft. Both tasks are in audit; update the lines when their contracts are signed.
- A1 and OH6, the open items of the job: A1's ruling was already raised (`closed/inbox/2026-12-14_0000_propose-next_closed.md`); no fact seen here fires OH6's owner trigger.

## Checks (job 20261214-005359_NONE_followup_5b1c, checked at 70d674b to 7ca9288; unaudited)
TRIGGER-CHECKED: TG-ac93a9831e | not fired | OH1 v4 CE runs in node/done.txt are seeds 5-7 only, and no contract in active/inbox/ names bias_lw
TRIGGER-CHECKED: TG-4cfb318a2e | not fired | ON_HOLD_2026-11-28.md L5 is a preamble sentence with no condition of its own; each entry's condition is in closed/INDEX.md
TRIGGER-CHECKED: TG-5791144e2a | not fired | L185 is the 2026-12-13 check of OH6's owner trigger; STATUS.json OH6 still reads not fired, no contract seen that declares a constant underivable
TRIGGER-CHECKED: TG-9676e62895 | not fired | L188 is a follow-up line quoting OH6's condition; same evidence as TG-5791144e2a
TRIGGER-CHECKED: TG-c414d0c393 | not fired | T-R16a/b replaced by (a)-(c) of closed/TRIGGERS_2026-12-01.md §4 (2026-12-13_2345_knowledge_R16-trigger-request.md); BGPRIOR, BGKSTEP, R15 unrun; A3 since closed by the owner
TRIGGER-CHECKED: TG-339fd91788 | not fired | no fact or R20 contract line found that reads a full-data reference's decrease on F; R18 itself (E24) has no result and no ASSIGNMENTS.json entry, already raised in 2026-12-13_2332_propose-next_closed.md
FOLLOW-UP: FU-fbf8f674b3 -> assignment oh1v4mse_a1_s7
FOLLOW-UP: FU-897a49d397 -> declined: A3 closed by the owner 2026-12-13 (closed/INDEX.md A3; only a new task with a why question reopens it)
FOLLOW-UP: FU-0785f30bff -> declined: A6 closed by the owner 2026-12-13 (closed/INDEX.md A6; superseded, each consumer measures its own facts)
FOLLOW-UP: FU-03df941795 -> answered: c3f9577
