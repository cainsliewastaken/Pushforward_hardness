# Closed propose_next: follow-ups that point at assignments never written (job 20261213-233256_NONE_propose_next_b01b, HEAD 9cf5fff)

This proposes one follow-up. It reopens nothing, runs nothing and edits no canonical file. It widens the R15 case (job 20261213-232842), which covers E23 only.

## The gap (proper closure, charter §7)
- `active/gates/FOLLOWUP_2026-12-01.md` has 42 `FOLLOW-UP: <id> -> assignment: E<n>` lines whose number is not among the entries first read from `active/gates/ASSIGNMENTS.json` as "E1".."E13" (open and done; "E9/E10" is one entry).
- After counting E10 (inside that joint entry): 40 lines, 19 numbers (E14–E32) with no entry in `open` or `done`. Commit 8375ac8 wrote "ASSIGNMENTS E1-E12"; E13 was closed later.
- Leaving out E23 (request already sent, FU-K15b): **39 lines, 18 numbers**.

| E | FOLLOW-UP ids |
|---|---|
| E14 | FU-A40, FU-T1, FU-N1 |
| E15 | FU-T3, FU-T4 |
| E16 | FU-A45, FU-A50, FU-T5, FU-CR4 |
| E17 | FU-A44, FU-T2, FU-T6, FU-T7, FU-T8 |
| E18 | FU-T9 |
| E19 | FU-T10, FU-N4 |
| E20 | FU-T14 |
| E21 | FU-CR1 |
| E22 | FU-CR5, FU-CR6 |
| E24 | FU-K18, FU-K19 |
| E25 | FU-K20 |
| E26 | FU-N3 |
| E27 | FU-A21, FU-A22, FU-A23, FU-A24, FU-A25, FU-A29, FU-A33, FU-A35 |
| E28 | FU-A13, FU-A51 |
| E29 | FU-A30 |
| E30 | FU-T7b |
| E31 | FU-T6b |
| E32 | FU-D4G2 |

- E21–E32 are written out as proposed entries in that file, above its section H; they are not in `ASSIGNMENTS.json`.

## Why the debt check does not show it
- `node/debt_extra.py:167` accepts `assignment` only when followed by a space or tab. `assignment: E23` has a colon, so the line is not parsed as a FOLLOW-UP and the dangling-target check (C5, `:196-198`) never sees it. Read from the code; not run. This is a swarm-code matter for the coordinator.

## Not checked
- Whether a number's content has since been taken up elsewhere (a contract, a task record, an owner answer). Some may have been: E21 became C-R1 and task A4; E22, E26, E28, E29 name tasks that have since moved. A missing entry alone does not show the result is unfollowed.

## What the follow-up should do
1. For each of the 18 numbers: find whether a task record, contract, fact or owner decision now carries it (R-H5); cite it.
2. For each one with none: an outbound request to the role that owns it (active, theory or knowledge) to give it a contract or open assignment, or decline it with a reason, weighing R-H00.
3. An outbound request to the coordinator: the colon form is not parsed by the debt check.

PROPOSE: followup | NONE | 39 FOLLOW-UP lines in FOLLOWUP_2026-12-01.md point at E14-E22 and E24-E32, which have no ASSIGNMENTS.json entry, and the debt check cannot see it (colon form): for each, cite what carries it now or send the owning role a request; tell the coordinator about the parser | bs_optimizer/closed/inbox/2026-12-13_2332_propose-next_closed.md
