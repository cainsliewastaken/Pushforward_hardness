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
