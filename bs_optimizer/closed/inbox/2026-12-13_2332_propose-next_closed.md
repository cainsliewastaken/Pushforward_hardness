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

## Follow-up: where each number stands (closed expert fork, job 20261213-233515_NONE_followup_bc6c, HEAD d5d361b, 2026-12-13)
Paths are under `bs_optimizer/`. "Carried" means a task, contract, fact, answer or revive trigger holds it today. "Open" means I found none; it goes to the owning role below. Nothing was run.

| E | state | what carries it, or what is missing |
|---|---|---|
| E14 | carried | BGKSTEP rev 2 (task AUDITING); theory's line `FU-6d521e7964 -> contract` (`active/gates/notes/MSEgap_theory.md:909-911`) |
| E15 | open | No seed-6 BESTGAIN grid (`bso_BESTGAIN/grid_ce` holds k = 60, 100, 300 of the one run; BESTGAIN is DONE); `bench/bestgain_grid.py` saves no per-batch J table (BGPRIOR rev 5 L52 notes no level SE and reads none) |
| E16 | carried (declined with a trigger) | theory's MISS-ROUTED lines with trigger, `active/gates/notes/T6BIAS_theory.md:310-320`; the MSE third seed is under assignment E5. My own C-R4 (ppool early bias) goes with it: no next decision reads bias_lw, so no new request |
| E17 | done | `knowledge/facts/DF38.md`: entries 2, 6, 8 answered in the theory files; entry 7 part left is E30 |
| E18 | carried | knowledge's TF32 label: D6 compares only within D6 (`knowledge/facts/DF38.md`, entry 9). The F hash itself is not measured |
| E19 | open | No pool-md5 assertion in the listed replay callers (`knowledge/facts/DF38.md`, entry 10: missing for future replays). D4's part is in the D4 contract (FU-D4G3) |
| E20 | done | D1 wording corrected on disk (`active/gates/notes/D1_theory.md:534`); the P7i2 item is non-blocking wording for its next revision (`P7i2_theory.md:455`) |
| E21 | carried | A4 contract `active/inbox/2026-12-13_A4.md` (C-R1) |
| E22 | open | C-R5 / C-R6: BGPRIOR rev 4/5 leave them out and name them only as a path-reading condition; no contract (`active/inbox/INDEX.md:227`) |
| E24 | open | R18 and R19 are still REQUESTED in `knowledge/SUMMARY.md:103-104`; no task |
| E25 | open | R20 still REQUESTED in `knowledge/SUMMARY.md:111`; no task |
| E26 | done | code review of code_r25 (`active/gates/notes/D4_code.md:156`), theory trace (`D4_theory.md:387`) |
| E27 | carried | R2 -> A1-T-rootlin (held, owner prompt 64); R3 = P5 (held); R4 -> `records/closed/A2-q2.json`; R5, R7 -> `closed/TRIGGERS_2026-12-01.md`; R6 / C11 -> A4; OH6 held |
| E28 | open | No D4 MSE arm: the D4 contract names "MSE after MSEgap" and MSEgap is DONE |
| E29 | carried | OH2 / OH3 are held with their revive condition (`closed/INDEX.md:17-18`). THEORY Theorem 3.7 gives stability of the frozen transported recursion (model); the 3-seed CE run is not done |
| E30 | open | request `active/inbox/2026-12-01_1345_theory-admin_E6-RW-s-vs-r.md`: contract owed (`INDEX.md:263`); s' against r still [open] (`theory/THEORY.md:489`) |
| E31 | open | request `active/inbox/2026-12-01_1346_theory-admin_E9-open-items.md`: CPU checks owed (`INDEX.md:264`) |
| E32 | open | no "refused before start" class in `node/` for a GPU-busy exit, so such a run can be scored missed |

The parser claim holds: `node/debt_extra.py:168` needs a space after `assignment`, so `assignment: E<n>` is never read.
