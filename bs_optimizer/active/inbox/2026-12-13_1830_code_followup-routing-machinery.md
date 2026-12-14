MACHINERY: followup-routing

# MACHINERY job spec (active role; from code followup job 20261213-181853_NONE_followup_1f8c)

Filed by the active role's followup job 20261213-182323_NONE_followup_e0fb at HEAD 2f9a946. It accepts the code role's request as one MACHINERY job, under CHARTER §7 Workers: tooling only, run nothing on a GPU, install nothing, and the code role reviews before install.

## Objective
Fix three routing defects in `bs_optimizer/node/swarm`. The code role confirmed each against the code at HEAD 2f9a946.

1. **Doubled path prefix.** `sources.py` L166 builds `tgt = 'bs_optimizer/' + where`. `swdebt.d21` already writes `where` as a repo-relative `git ls-files` path that starts with `bs_optimizer/`, so job 20261213-160442_NONE_followup_1ab8 got the target `bs_optimizer/bs_optimizer/active/inbox/2026-11-30_1806_active-admin_answer-R12-R13.md`.
   - Fix: strip one leading `bs_optimizer/` from `where` before adding the prefix.
   - Use the target only if the file exists. Otherwise set the target to `-` and raise `C.alarm`.
2. **Outbound item with no target.** In `swarmd.py`, `route()` (about L711-L728) gives such an item the target `-` and `write []`. Jobs 20261213-180937_NONE_followup_54e1 and 20261213-181241_NONE_followup_915f reached knowledge with nothing they could write.
   - Fix: refuse `request` and `followup` items that have no target, and record an alarm that names the source job.
   - Never default to a role's canonical file: only that directory's admin role writes it (CHARTER §7, §9).
3. **Only the first R-id is read.** In `swdebt.py`, `d21` (L92) uses `re.search(r'[_-](R\d+)[_.-]')`, which reads only the first id. The pattern also consumes the `-` shared between ids, so `findall` alone still misses `R13` in `...-R12-R13.md`.
   - Fix: use `re.findall(r'(?<=[_-])(R\d+)(?=[_.-])', basename)` and check every id.
   - Give `d23` (L107) the same lookarounds.

## Done means
- One test each in `node/swarm/tests`:
  - a `where` cell with the doubled prefix gives a single-prefix target, or `-` plus an alarm when the file is missing;
  - a request item with no target is refused, with an alarm naming the source job;
  - a file name with two R-ids gives two checks, one per id.
- The existing swarm test suites run on CPU on the login node, each reported with pass/fail counts; the rule self-test is run as well.
- The change is staged and not installed. The code role then reviews it (R-H1 does not apply: no theory quantity), and it is installed after the code role passes it.

## Boundaries
- Edit only `node/swarm/sources.py`, `node/swarm/swarmd.py`, `node/swarm/swdebt.py` and new or changed files under `node/swarm/tests/`.
- No GPU, no Slurm, no changes to gate notes, canonical files, STATUS.json or ROSTER.
- Kill no process, and restart the dispatcher only after the install with the owner's yes.

## How it runs
No dispatcher path turns an active/inbox MACHINERY spec into a job (GREP below). It needs a fork made by the owner chat (`swarm fork --prompt n`, SWARM_SETUP L9-L13 compact). That question goes to the owner queue from the followup job's outbound block.
