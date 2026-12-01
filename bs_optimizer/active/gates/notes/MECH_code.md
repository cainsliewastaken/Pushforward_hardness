# MECH — code audit of the MACHINERY mechanical-check scripts (code auditor cam, fork), 2026-11-30

RULES_AT: 1919c28 HEAD: d28eaca FRAME_DIFF: read
(Frame diff read: CHARTER appendix additions incl. L402 structural/wording/code, L404 approval before the node, L410 one pass per directory, L419 CARRIED lines, L420 MACHINERY workers; SWARM_SETUP §0c standing jobs, §2b per-run jobs. No owner rule found that lets a script write SCORED lines or RUNS rows: `grep -i "score_aborted|predict_score|runs_rows|mechanical|hard coded"` over CHARTER.md, SWARM_SETUP.md, AUDIT_RUBRIC.md finds nothing; the quote "make as many of the checks as possible hard coded" appears only in the staged files' docstrings, FORMAT.md and TRACE.md.)

Scope: staged at $SCRATCH/hn_logs/held/mech/ (MD5SUMS verified, all OK): node/runs_rows.py dfe5691d, node/score_aborted.py ff94fdec, node/predict_score.py db71f607, node/FORMAT.md 0fb7ccf8, node/cost_check.py 9db22c29, node/debt_check.py bf9c7770 (staged over installed 29b1b183), node/mech_common.py c1e8dc17; TRACE.md b32a6e0e. Tests: synthetic fixture in held/mech/code_audit/fixture/ (README there); dry runs only, never --apply; scripts run from a copy (deleted).

## 1. Scope against the owner's rules — FAIL
- The scripts do not only propose: with --apply, runs_rows.py appends rows to knowledge/RUNS.md (runs_rows.py L46–L50) and score_aborted.py / predict_score.py append SCORED lines (and MISS-ROUTED lines) to <ID>_theory.md (score_aborted.py L54–L61, predict_score.py L76–L79). These lines carry no signer, and the gate counts any column-0 SCORED line with a held/missed cell and any RUNROW row (gate_check.py SCOREDLINE/RUNROW; mech_common.py L18–L19 copies them verbatim). So the gate's R-H2b0 checks (SCORED line and RUNS row before a task's next run) are met without the theory or knowledge admin looking at the run.
- Owner rules this contradicts, as committed: SWARM_SETUP §2b "The knowledge admin sees every run's output, every time" (owner: "we need to make sure that the knowledge admin actually views the results of the experiments, every time"); §2b "the theory admin writes `SCORED: ...` in the task's theory note"; §0c "A miss is routed by the theory admin, in the scoring fork ... after its R-H2b diagnosis" — score_aborted.py writes `MISS-ROUTED: <label> | no task: ...` itself (L43) with no diagnosis. predict_score.py writes held/missed for any PREDICT line, including misses, and leaves R-H2b to a later agent while the gate already opens.
- The debt_check.py block (staged L238–L253) says "so no agent is needed for these items": the same scope change.
- Verdict: (b), write, not propose, with no committed owner rule. The owner quote cited in the docstrings must be committed to the charter appendix with its scope before any --apply path is installed. Within today's rules the scripts may only print drafts; an admin fork reads the run and writes or applies the line.

## 2. Format against the gate — PASS (with two shoulds)
- RUNROW and SCOREDLINE patterns are byte-identical to the installed gate_check.py (checked by import; md5 f892bad1). Every emitted row matched RUNROW (11 cells, task in cell 2, host in cell 7 as the gate reads it); every emitted SCORED line matched SCOREDLINE and counts (a `| held |` or `| missed |` cell). Labels with dots and dashes match.
- Should: host cells are "login05" or "lane N". The gate's CPUHOST regex reads "login05" as CPU/login, so a login-node GPU run's row is treated as a CPU row by the "log without a run" check. Write "login05 GPU <uuid>" or the lane.

## 3. score_aborted.py — FAIL (it scores runs that produced results)
Heuristic (mech_common.py L21, L65–L80): RESULT = `\bEND\b|\bALLDONE\b|\bDONE\b|end/floor|SWEEPM OK|SUMMARY|\bRESULT\b`. The result lines are consulted only when exit == "0" (L70). For exit != 0 the function returns "no result" whatever the log holds (L72–L79), and score_aborted.py skips only exit "0" runs (L31). Fixture results (fixture/sa.out):
- t_res_noall, exit 1, log has `end/floor 1.3642`: scored `missed, no prediction tested` and MISS-ROUTED. Wrong: a result exists.
- t_endfloor_crash, exit 1, `result: q_hat 0.107` then a Traceback in cleanup: scored aborted. Wrong.
- t_timeout, exit 124, k=500 and k=550 results printed (the P7 timeout case): scored aborted. Wrong; the contract reads those states.
- t_yout, exit 1, results only in a YOUT file (most wrappers write python output outside node/<label>.log): scored aborted. Wrong.
- t_skip (exit=SKIP) and t_fail (exit=FAIL): scored, and runs_rows gives them rows. Wrong: these never ran. mech_common.done_runs accepts `exit=\S+` (L39); the gate accepts only `exit=\d+` (gate_check.py done_runs).
- t_ok (exit 0, ALLDONE): not scored (correct). t_refused (exit 77): ignored (correct).

## 4. predict_score.py — FAIL (held on a non-finite value; stale and post-hoc values)
- Missing value: absent key → reported, not scored, and a label with any missing PREDICT is skipped whole (L58–L65). Correct.
- NUM accepts `inf` and `nan` (L30). `end/floor inf` with PREDICT `1.0 inf` was scored **held** (fixture/ps.out, t_inf). A non-finite value must never be held: it is a stop marker (charter L404) and, inside R, a software bug (ESTIMATORS E10.5 class ii). `nan` gave `missed` (NaN comparisons are False); that is safe for "held" but should be "unscored: non-finite" and routed, not a miss of the prediction.
- Stale value: log= paths are read with no check that the file was written by this run. t_stale took `end/floor 1.10` from a file dated 11-29 for a run started 11-30 12:00 and scored held.
- Post-hoc predictions: a PREDICT line appended after the run is scored like one written before. Nothing checks that the line was committed before the run's start time (R-H8: predictions are written before the run).
- Key match is a substring (L57): key `loss` also matches `train_loss 7.0`. It took the last match here by luck.
- It also writes misses directly (§1).

## 5. runs_rows / cost_check / debt_check / mech_common — append and robustness
- Append-only with --apply, dry by default: yes (plain `open(path, "a")`); no git, no network.
- No lock: an admin fork rewriting RUNS.md or a theory note with the Edit tool at the same moment can lose lines either way. Must flock or write via a temp file and rename, or be run only by the committer.
- Path traversal: label and gate id come straight from done.txt tokens and are joined into paths (mech_common.py L61, score_aborted.py L56, predict_score.py L34). Fixture done_trav.txt (`../../x ... gate=../../evil`) produced targets `../../evil_theory.md` and a row with that task. Validate both with the gate's own id and label patterns (`[A-Za-z0-9][A-Za-z0-9_-]{0,63}` and `[A-Za-z0-9][A-Za-z0-9_.-]{0,127}`).
- Errors exit 0: a missing done.txt or RUNS.md reads as empty, so the scripts report "0 missing" or "0 run(s)" (rr=0, ps=0 on nonexistent paths). debt_check would then show no debt from a misconfigured path. Must exit non-zero when an input file is missing.
- cost_check.py: read-only, exit 1 on a mismatch; no issue found within this scope.
- debt_check.py staged block: runs the two scripts dry (read-only): fine once their scope is fixed; drop the "no agent is needed" wording and the `--apply` fix hints until the owner rule exists.

QUOTE: bs_optimizer/bench/gate_check.py | the five fixed cells, then any extra cells (knowledge/RUNS.md has 11-cell rows; a '|' inside a cell is allowed)

CODE: FAIL
Required fixes:
1. Scope: no --apply path writes counting SCORED lines, MISS-ROUTED lines or RUNS rows until the owner rule ("make as many of the checks as possible hard coded") is committed with its scope. Until then the scripts print drafts that the theory and knowledge admin forks apply after reading the run. If the owner allows auto lines, limit them to what the rule names, and mark each line so it is recognisably the script's (the gate could require a signer).
2. score_aborted / outcome(): treat any RESULT or value line in node/<label>.log or the run's output files as "has a result", whatever the exit code. Score as aborted only exit != 0 runs with no output at all. Otherwise refuse and leave the run to the theory admin.
3. Accept only `exit=\d+`, exit != 77, as the gate does, so SKIP and FAIL lines are never rows or scores.
4. predict_score: a non-finite value (inf, -inf, nan, any case) is never held; report it as "non-finite, unscored", which the theory admin routes.
5. predict_score: read a log only if its mtime lies within the run's [start, end] from done.txt, or the value follows a run marker.
6. predict_score: score a PREDICT line only if it was committed before the run's start (git log of the note); else report "post-hoc prediction".
7. predict_score: the key must match at a token boundary, not as a substring.
8. Validate label and gate id against the gate's patterns before building any path.
9. Exit non-zero when done.txt, RUNS.md or the theory note is missing or unreadable.
10. Use flock or atomic temp-file-and-rename for every append, or document that only the committing coordinator runs --apply.
