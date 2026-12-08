# PREDICT lines (read by node/predict_score.py)

CHARTER appendix "Mechanical lines by script" (owner, 2026-11-30): SCORED lines from PREDICT ranges may be written by a script; every such line's last cell starts with "auto:". A numeric prediction written in this form is scored by node/predict_score.py. The theory admin still writes the prediction (with its theory or facts basis, as now) and still diagnoses every miss (R-H2b) and routes it (miss-routing rule).

## Form

One column-0 line per predicted quantity, in `<ID>_theory.md`, written before the run:

    PREDICT: <label> | <metric key> | <low> <high> | <prediction ref> [| log=<path> ...]

- `<label>`: the RUN label exactly.
- `<metric key>`: text exactly as the run prints it before the number, e.g. `end/floor`, `paired u_c - u1 (1024 pool): (i)`, `REPRO OK (`. The script takes the LAST number after the key (separators: spaces, `:` or `=`).
- `<low> <high>`: the interval that counts as held, inclusive, low <= high. One-sided: use `-inf` or `inf`; never `nan`.
- `<prediction ref>`: where the prediction and its basis are written (note line, theory statement, fact id).
- `log=<path>`: further logs to search beyond `$SCRATCH/hn_logs/node/<label>.log`, e.g. `log=$SCRATCH/hn_logs/bso_MSEgap_A/mse_s5_gapA.log`.

Several PREDICT lines for one label: the label is `held` only if every one holds; each value is listed.

## What the script writes

    SCORED: <label> | <refs> | <key> = <value>; ... | held|missed | auto: predict_score.py; <key> in/out of [low, high]

It scores only labels whose last done.txt run (gate=<ID>) ended exit=0 and that have no counting SCORED line yet, and only:
- PREDICT lines committed before that run's start (git history of the note); a later line is reported "post-hoc", never scored;
- values from logs written during the run (mtime in [start, end + 10 min]); a stale or later log is ignored;
- the exact key as a whole token: preceded by line start, whitespace or ( [ , ; | and followed by whitespace or : = , ; ) ] (`loss` matches neither `train_loss`, `val-loss` nor `loss_ema`; case matters);
- a NaN bound or low > high is an error: no line, exit 1;
- no line while an earlier run of the label is unscored (its results would be covered by the label's SCORED line);
- finite values: nan / inf / -inf are reported "non-finite, unscored" for the theory admin to route.
A value it cannot find is reported, never guessed. Aborted or stopped runs are scored by `score_aborted.py`.

## What stays with the theory admin

Predictions that are not a number in an interval (a sign pattern across states, a ranking, "the cap binds"), every R-H2b diagnosis of a `missed` line, MISS-ROUTED / why-task requests, and checking that the key really is the quantity the prediction names.

# Marker lines CONTRADICTS, OWED, DONE (owner "yes", 2026-12-01; CHARTER appendix "Marker lines CONTRADICTS and OWED"; accepted by note_lint once installed)

Column 0, in gate notes (`active/gates/notes/*.md`) and in `theory/` files; tracked by the debt check until resolved. Source: held/admins/theory5/forks/debt_criteria_1.spec.md L34-51.

    CONTRADICTS: <bs_optimizer/theory/FILE.md|best_step/BEST_STEP.md> L<n>[-L<m>] | <label> | <one-clause what> | <FOLLOW: request or contract path | SCOPE-NOTED: <commit>>

- Debt if the file or line range does not exist, or if neither `FOLLOW:` (a path that passes the follow-up check) nor `SCOPE-NOTED: <commit>` (a commit that touches that theory file) is present.

    OWED: <what, one clause> | <who: role or task id> | <FOLLOW: active/inbox path or ASSIGNMENTS item or 'none'>
    DONE: <same what> | <commit or file:line>

- Discharged by a later `DONE:` line with the same what (exact text, whitespace normalised) or by a FOLLOW that passes the follow-up check; otherwise debt `<who>: OWED <what> (<file:line>) has no follow-up`. In theory/ an OWED line replaces a "[pending]" label.

# Routing and follow-up lines (read by node/debt_check.py; DEBTROUTE r3, 2026-12-01)

Owner, 2026-12-01: "If we don't record gaps in our understanding, and if we don't follow up, this whole swarm becomes useless. Not following up on a result is the same thing as improperly closing it." Every line below is column 0, one line, `|`-separated. debt_check reads only these forms; prose that is decorated, indented or split over lines never counts.

## SCORED (theory admin, `<ID>_theory.md`)

    SCORED: <label>[ <qualifier>] | ... | held|missed | [check |] <reason>

Parsed exactly as the gate parses it (`SCOREDLINE`, bench/gate_check.py = node/mech_common.py): the label is the first word, a qualifier may follow before the first `|`, and the verdict is a whole cell. A whole cell `check` after the verdict marks a run that measured nothing (a smoke test, a check, a crash, a run with no output): it owes no knowledge fact (owner, 2026-12-07). A line without it is a result, and its run owes a fact (gate rev8, node/debt_extra.py B1). A label is **missed** if ANY of its counting lines has a `missed` cell; a later `held` line for the same label does not undo it (several predictions may share a label).

## Routing a miss (theory admin, `<ID>_theory.md`)

    MISS-ROUTED: <label> | <task id, or 'no task: <reason>'>
    WHY-OPEN: <label> | <leading per-step cause> | TEST: <repo-relative file under bs_optimizer/active/inbox/>
    TEST-READ: <label> | <what to read>            (optional prose under a WHY-OPEN; never counted)

- Theory routing counts only from a `*_theory.md` note (by file path; auto `MISS-ROUTED` lines from score_aborted.py count).
- The WHY-OPEN must carry `| TEST: <file>` on the same line; the file's realpath must lie under `bs_optimizer/active/inbox/` (merged/ included). A separate `TEST:` line never counts.
- The R-H2b diagnosis has no line form; it stays with the audits.

## The follow-up of a TEST (active admin, `active/inbox/INDEX.md`)

Each TEST file has its own INDEX row (its file name is the row's first cell):

    <file> | <task> | <version> | <status> | <cited by>

and the status cell names its follow-up: a contract file in `active/inbox/` (e.g. `contract: 2026-12-01_1249_active-admin-am4_BGPRIOR-rev2.md`), or `<task id> contract` for a task in STATUS.json, or an open ASSIGNMENTS.json item. A TEST file that is itself a contract counts through its own row. Otherwise it is active debt.

- A **request** is recognised by its content (its first line has `request` or `requests` among the first three words of the heading, e.g. `# Test request`, `# Why-task request`, `# R-S2 requests`) or by its INDEX row (task or version cell says request; not an answer), never by its file name.
- A **contract** is an `active/inbox` file (or `merged/`) that is not a request and not an answer (heading or task cell starting "Answer"), whose name says `contract`, `-rev<n>` / `_rev<n>` or `-v<n>` / `_v<n>`, or whose INDEX version cell starts `rev<n>` / `v<n>`.
- The coordinator check counts a missed label as routed only through a contract citing it, ASSIGNMENTS.json, or a `MISS-ROUTED` line; never through a request or a TEST file.

## Knowledge: outcome facts and covers (knowledge admin, `knowledge/**/*.md` or `<ID>_knowledge.md`)

    NOT-A-RESULT: <label> | <reason>
    COVER-CHECKED: <label> | <file> | covers: <parts> | uncovered: <parts or none>[ | REQUESTED: active/inbox/<file>][ | DEFERRED (L426)]

- **Outcome fact:** every finished (done.txt `exit=0 ... gate=<ID>`), scored label needs a knowledge fact that cites the label as a whole word, a sentence's period or a log name `<label>.log|.txt|.json|.out|.csv|.md` after it allowed (any `knowledge/**/*.md` except RUNS.md, the SUMMARY.md files, INDEX.md, ASSETS.md, CONVENTIONS.md, `knowledge/inbox/` and `knowledge/history/`), or a `NOT-A-RESULT` line. A run whose SCORED lines all carry the cell `check` owes none. Otherwise `DEBT knowledge: no outcome fact <label>`.
- **Cover:** every missed label and every WHY-OPEN label needs a bullet of the `## Unexplained differences` section of `knowledge/SUMMARY.md` that names the label and ends `COVERED: <open task id>` or `REQUESTED: active/inbox/<existing file>`, or a `COVER-CHECKED` line whose `<file>` exists. When `uncovered` is not `none`, the same line names an existing `REQUESTED:` file or says `DEFERRED (L426)` (a fixed token; L426 was the CHARTER line of the appendix entry "Rankings of published optimizers are not results" when the token was made). Otherwise `DEBT knowledge: cover not checked <label>`.
