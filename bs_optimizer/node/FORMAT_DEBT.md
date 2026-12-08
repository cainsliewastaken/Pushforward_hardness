# Debt line forms (node/debt_extra.py, bench/gate_check.py rev8; debt increment 2, 2026-12-01)

Owner, 2026-12-01: "Everything new is a knowledge fact" (read on 2026-12-07 as every new result, not every new object).  "I want debt to be tracked via code, not just with agents. All
debt is to be removed the second it is detected".  "Not following up on a result is the same thing as improperly closing
it."  Every form below is a column-0 line.  Nothing is cleared by silence.

## 1. The knowledge record (knowledge defines it; one definition: bench/gate_check.py `knowledge_cites`)

An item `<id>` (a run label, a note-line id, a file name) is recorded by knowledge when, in the files committed at HEAD:
- a knowledge FACT file names it as a whole token. Fact files = `bs_optimizer/knowledge/**/*.md` except `knowledge/inbox/**`,
  `knowledge/history/**`, `knowledge/RUNS.md` (the ledger), the `SUMMARY.md` files (summaries cite facts) and
  `INDEX.md`, `ASSETS.md`, `CONVENTIONS.md` (lists, not facts). Whole token: not preceded by a letter,
  digit, `_`, `.` or `-`; not followed by a letter, digit, `_` or `-`, nor by `.` + a letter/digit (a sentence-ending `.`
  is fine). Labels must be written out in full (`oh1v4_ce_a{1,2}_s5` names neither label); or
- a knowledge LINE file (a fact file, or a knowledge gate note `active/gates/notes/<ID>_knowledge.md`) has an explicit answer:

      NOT-A-RESULT: <id> | <reason>        (a run that produced no result: smoke, refusal, crash, check)
      NOT-NEW: <id> | <reason>             (anything else that adds nothing new: a contract, a re-run, a wording line)

  `<id>` has no spaces or `|`; `<reason>` is not empty. Indented, bulleted or reasonless lines do not count.

The gate (rev8) refuses a run on task `<ID>` while any earlier run of that task in done.txt (any exit but 77; the same set
as its SCORED and RUNS-row checks; planned runs inside their PLAN window, and runs whose counting SCORED lines all carry the cell `check`, excepted) is not recorded:

    run <label> of task <ID> is in done.txt but no knowledge fact names it and no column-0 'NOT-A-RESULT: <label> | <reason>'
    or 'NOT-NEW: <label> | <reason>' line answers it (owner 2026-12-01, 2026-12-07: every result is a knowledge fact)

## 2. What is "new", and the backlog (node/DEBT_BASELINE)

    BASELINE: <commit> | <ISO time of that commit> | <reason>
    BACKLOG_AT_BASELINE: <role> <kind> <n>

- A line is new when its normalised text was not in the same file at BASELINE; a file is new when its name was not in the
  tree at BASELINE; a done.txt run is new when it started at or after the baseline time; a RUNS.md row is new when its line
  was not in RUNS.md at BASELINE. One `git ls-tree` per commit and one `git cat-file --batch`; no per-file git call.
- New items print one line each. Older items are BACKLOG: one counted line per role and kind, listed in full in
  `$SCRATCH/hn_logs/node/debt/DEBT_<role>.backlog.txt` (or `--backlog` on stdout). Each is still owed and clears exactly as a
  new one does; the count can only fall. A count above its BACKLOG_AT_BASELINE value is itself reported (to the coordinator).
- BASELINE = 38ae9e5, the commit that recorded "knowledge records every result" (2026-12-01 12:53). It is never moved.

## 3. Debt lines (what debt_extra prints)

    DEBT <role>: <id> | <what is owed> | <where>
    DEBT <role>: BACKLOG <kind> <n> (was <m> at baseline) | ... | list: <file>
    DEBT_EXTRA NONE | DEBT_EXTRA FOUND <role>=<n> ...      (last line, with run time, HEAD and baseline)

Ids: run labels and SCORED / WHY-OPEN / MISS-ROUTED labels as written; file names for files; otherwise `<kind>-<10 hex>`,
the sha1 of the file's base name and the whitespace-normalised line (it survives a line moving or a file moving to
`merged/`, and changes when the text changes). Kinds: FU (follow-up phrase or
no-task line), RT (routing), TG (trigger), OQ (owner question), CN (code finding note).

## 4. Clearing a follow-up hit (Part C)

    FOLLOW-UP: <id> -> contract <active/inbox file>
    FOLLOW-UP: <id> -> assignment <ASSIGNMENTS.json open item>
    FOLLOW-UP: <id> -> declined: <reason>
    FOLLOW-UP: <id> -> answered: <committed file or commit>    (M1: the item has a recorded answer)
    FOLLOW-UP: <id> -> trigger: <machine TRIGGER form>         (M1: held with a revive trigger, SPEC_r2 §2d.3)
    TRIGGER-CHECKED: <TG id> | not fired | <evidence>          (closed's proposal, FOLLOWUP_PATTERNS (c))

Machine TRIGGER forms: `label <L> exists` | `file <p> exists` | `task <ID> state <S>` | `date <YYYY-MM-DD>` |
`fact <F#> exists`. An `answered:` target that is neither a committed file nor a commit is a dangling follow-up (C5).

A FOLLOW-UP counts only in a file of the role that owns the hit: theory = `theory/**`, `*_theory.md`; closed = `closed/**`,
`*_closed.md`; active = `active/**` outside the gate notes, `*_active.md`; knowledge = `knowledge/**`, `*_knowledge.md`;
coordinator = `PROGRESS.md`. A `contract` target must be a committed file and an `assignment` target an open item, else
the active role gets a dangling-follow-up line (C5). A routing hit (RT) also clears when the line itself is fixed (its text
changes, so its id goes away) or when another note routes the label to a live TEST.

## 4b. M1 rows (SPEC_r3 §2h; current-state checks, never backlog)

| id prefix | role | debt |
|---|---|---|
| D32 `STATUS-nofield-`, `STATUS-badvalue-` | coordinator | a STATUS.json entry with no status field, or a value outside proposed / contract_pending_audit / approved_to_run / running / done / on_hold_inconclusive / closed |
| D33 `TRIG-` | coordinator (ALARM) | a debt trigger missing or unwired at HEAD: after_run.sh and commit_own.sh must call debt_run.sh, runner_v4.sh and login_run.sh must call after_run.sh, debt_run.sh must be mode 100755, debt_check.py and debt_extra.py committed |
| D34 `D34-` | knowledge | a runs_rows.py RUNS.md row of a run started at or after `D34_SINCE` (node/DEBT_BASELINE) without `md5 <8 hex>` in its log cell |
| D35 `D35-` | coordinator | since BASELINE, two big GPU runs (over 5 min; GPU per mech_common.gpu_of) overlapping on two hosts; once `$SCRATCH/hn_logs/swarm/gpu_node` exists, a big GPU run on another host |
| D36 `D36-` | coordinator | a ROSTER expert's own transcript holds a prompt after its first that is not an `UPDATE:` prompt (the expert was worked in, not forked) |
| D38 `D38-FL<n>`, `D38-key-<case>` | coordinator | a FAILURES entry with `Case: none`; a calibration key with status UNCHECKED (only the status and case id are read) |
| MK `CT-`, `OW-` | theory / the OWED line's role | node/FORMAT.md marker lines: a CONTRADICTS line naming a missing line range, or with neither a FOLLOW: to a live contract / open assignment nor a SCOPE-NOTED: commit that touches that file; an OWED line with no `DONE: <same what> \| ...` line and no FOLLOW: that passes |

node/DEBT_BASELINE also holds `D34_SINCE: <ISO time>`, written at the M1 install (the time from which runs_rows.py writes
the log md5).

## 5. Where each role reads its debt (Part D)

- `$SCRATCH/hn_logs/node/debt/DEBT_<role>.txt` (+ `.backlog.txt`), rewritten atomically by `debt_extra.py --write`, which
  runs inside every `node/debt_check.py [--role <role>]` call. debt_check.py runs through node/debt_run.sh at the end of
  every run (node/after_run.sh) and after every commit through node/commit_own.sh (M1), and from the dispatcher's cycle
  once it exists. The state of the newest check is `$SCRATCH/hn_logs/node/debt_status.txt`; read it with
  node/debt_status_ok.sh, which turns a STARTED line that never finished into DID NOT RUN. Each file starts with its time
  and HEAD.
- Optional, needs the owner's yes (it lives in ~/.claude, outside the swarm's directory): node/debt_hook.py as a
  UserPromptSubmit hook, which puts the role's DEBT lines at the top of every turn of a session registered in a held
  folder's LEAN_SESSION_ID.

## Timer (M1 install, SPEC_r2 §2h timer rule, SPEC_r3 §2h.1 item 5)
- Three timed `debt_run.sh` runs on the real repo at 8ae0faf (login23, 2026-12-04, outputs to a scratch dir): 18.2 s, 13.2 s, 12.6 s (debt_check WALL 18.0, 12.9, 12.4 s).
- 3 × median = 39.6 s; the slowest measured run of this version (clone, 2026-12-04) is 70.7 s, so `DEBT_CHECK_LIMIT` (soft, SLOW line) = **71 s**.
- `DEBT_CHECK_HARD` (debt_check watchdog) = 180 s and `DEBT_RUN_TIMEOUT` = 200 s, unchanged (above every measurement).
- The dispatcher's `SW/limits.json: DEBT_LIMIT` takes the same 71 s with these measurements.
