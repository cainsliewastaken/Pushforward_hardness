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

## Re-audit of held/mech/wire (code_auditor:cam fork, 2026-11-30 17:22)
RULES_AT: 1919c28 HEAD: d2dbd5d FRAME_DIFF: read
Frame read: CHARTER appendix additions since 1919c28 (L402 structural/wording/code, L404 approval before the node, L410 one pass per directory, L419 structural changes after a pass, L420 MACHINERY workers, L421 Mechanical lines by script, the single-login-node and login-GPU rules) and SWARM_SETUP §0c.
Scope (MD5SUMS verified OK): after_run.sh 600c2661, mech_common.py 774b6c38, runs_rows.py 24a60c94, score_aborted.py 1a646445, predict_score.py 4cf30236, FORMAT.md a64e5baa, debt_check.py c2f94d43, auditlog_sync.py 1f0beec8, cost_check.py 9db22c29, runner_v4.sh c91d1d43 (installed dd4863a1), login_run.sh 0e11296e, post-commit 9dbcd866, TRACE.md f90d457b. Tests: $SCRATCH/hn_logs/held/mech/wire/code_audit/README.md.

Scope against L421: PASS. runs_rows.py writes RUNS rows only for done.txt runs (exit=\d+, not 77, valid gate tag); score_aborted.py writes "SCORED ... | missed |" and "MISS-ROUTED" only when outcome() finds no output; predict_score.py writes SCORED held/missed only from committed PREDICT ranges. Every line's last cell starts "auto:". No script writes a SIGN, CODE/ROW/R-H/CONSOLIDATED verdict, CONTRACT, DECISION, AUTHOR or RUN line, or uses an admin signer id. The rows match the installed gate's RUNROW (host in cell 7, as CPUHOST reads it) and the score lines its SCOREDLINE with a "| missed |" or "| held |" cell. debt_check.py and cost_check.py only read; auditlog_sync.py appends to AUDIT_LOG.md only (the coordinator's record, SWARM_SETUP §0c).

Earlier fixes, each with a test:
- 1 (scope): PASS (above).
- 2 (no result only with no output at all): PARTLY. Results in node/<label>.log or in a declared output folder are refused, whatever the exit code; tested for exit 1 with end/floor and for real MSEgap runs. Two holes remain, M1 and M2 below.
- 3 (exit=\d+, not 77): PASS. SKIP, FAIL, 77 and a "../evil" label give no row and no score.
- 4 (non-finite value never held): PASS for values (inf, NaN unscored). Bounds are not checked, see M3.
- 5 (logs written during the run): PASS. A stale log= file is ignored.
- 6 (PREDICT committed before the start): PASS. A later PREDICT is reported post-hoc and not scored.
- 7 (token boundary): PARTLY, see M4.
- 8 (validate labels and ids before building paths): PASS. --label ../evil exits 2.
- 9 (missing inputs exit non-zero): PASS. A missing done.txt exits 2.
- 10 (locked appends): PASS. Per-file flock, re-read under the lock, retry; TRACE T4.

runner_v4.sh c91d1d43 (gate machinery): the diff from the installed dd4863a1 is one line after the done.txt line: `"$REPO/bs_optimizer/node/after_run.sh" "$gid" "$label" > /dev/null 2>&1 || true`. Every gate check still runs before the step starts: self_ok, label and gate-id patterns, runq=0 notify-only, gate_check --cmdstr, env -i, per-lane check_repro, runq. after_run runs only after a step ends and only appends to finished.txt; it cannot change the done.txt line already written. If it fails, the lines it should write are missing, so the gate refuses the task's next run (fails closed). It is called from the working tree without a HEAD check (M5), with no timeout (S2), and every commit it makes moves HEAD, which makes each lane rerun check_repro before its next job (S1). No weakening of an existing check. FAIL only through M5.
login_run.sh 0e11296e: adds only the after_run call. The script as already installed runs `bash -p -c "./runq.sh $L env $C"` with C read from the committed active note and no gate_check --cmdstr first (M6). It follows the login-GPU rule otherwise (the lane's check_repro, then runq with a lane lock). It cannot enforce the single-login-node rule: the caller must run it on the swarm's current node.
post-commit 9dbcd866: skips "auto:" commits, never fails a commit, commits only AUDIT_LOG.md, and lives in .git/hooks inside ~/Pushforward_hardness (inside the swarm's directories). But .git/hooks is shared by every worktree of the repo: ~/Pushforward_hardness_xfold (another project, outside the swarm directory; the hook exits there today only because auditlog_sync.py is absent) and a detached worktree in another session's scratchpad. auditlog_sync.py takes 18.4 s on the real repo, so every commit by every session waits about 18 s (S3, S4).

QUOTE: bs_optimizer/bench/gate_check.py | every earlier run of this task is scored by the theory admin
CODE: FAIL
Required fixes:
M1. score_aborted.py: refuse (leave to the theory admin) any (label, gate) with more than one done.txt run. The gate counts SCORED per label, so an auto "missed" line on an aborted rerun also satisfies the gate for an earlier run of the same label that had results. Test: fixture X (exit 0 with results and a PREDICT line, then exit 1 with only a traceback) is scored "missed / no output" and the gate counts X as scored.
M2. mech_common.out_dirs(): count only absolute paths after $SCRATCH expansion, and never walk a parent of the declared path. When the declared folder does not exist yet there are no files. Relative VAR values (ARMSET=gap, YSEEDS=5, YCONMD5=...) are resolved against the caller's cwd, and their dirname is walked. Test: fixture Z is scored with cwd=/ and refused with cwd = the node dir; the real msegap_B_s5 walks all of $SCRATCH/hn_logs (55k files, 5 s). After a run, after_run's own RUNS.md or done.txt append then reads as output, and the runs_rows result cell wrongly says "output files in <cwd>". Also have after_run.sh cd to a fixed directory.
M3. predict_score.py: a PREDICT line with a NaN bound or low > high is a bad line, reported and not scored (±inf allowed as a one-sided bound). Test: bounds "nan 1.35" and "1.40 1.30" were each written "missed".
M4. predict_score.py: the key must be preceded by the line start or whitespace and followed by whitespace, ':' or '='. Test: key "loss" took "val-loss 9.0" (a different metric) and wrote "missed"; with another range it would have written "held".
M5. runner_v4.sh and login_run.sh: call after_run.sh only if after_run.sh, mech_common.py, runs_rows.py and score_aborted.py equal HEAD (the same content check as self_ok and same_as_head); else log it and skip. The run itself is unaffected. These scripts write and commit lines the gate counts, so an uncommitted edit must not run (alternatively, add them to gate_check's MACHINERY list).
M6. login_run.sh (also in the copy installed at $SCRATCH/hn_logs/node/login_run.sh): run `gate_check.py "$G" "$L" --cmdstr "$C"` and refuse on non-zero before the `bash -p -c` line, as runner_v4.sh L192 does. Otherwise a committed RUN line containing ;, $( ) or backticks is executed by bash outside runq and the gate. Also validate G, L and LANE against the gate's patterns before any path is built, and fix PATH, HOME and SCRATCH as the runner does.
Should:
S1. runner_v4.sh: decide the per-lane check_repro on HEAD:bs_optimizer/bench plus the machinery files, not on HEAD; repro_ok.sh rule 7 already uses the bench commit. Otherwise every after_run commit costs each lane a check_repro (median 21 s) before its next job, and a transient REPRO NOT OK stops the lane.
S2. runner_v4.sh and login_run.sh: a 120 s timeout around after_run.sh, so a hung git or flock cannot stall a lane.
S3. post-commit: act only when the branch is bs-optimizer and the toplevel is ~/Pushforward_hardness, and run the 18 s sync detached in the background or only when the commit touched active/gates/notes/.
S4. post-commit: retry the commit as after_run does. If the commit fails, AUDIT_LOG.md stays dirty and the hook skips from then on.
S5. after_run.sh: a master's line written between the dirty check and `git commit -- <file>` is swept into the auto commit; document that window, or recheck the diff just before committing.
S6. runs_rows.py and predict_score.py act on the last run per label; earlier runs of the same label are covered silently, since the gate also keys by label. List them in the output for the admins.

## Delta audit of held/mech/wire2 (code_auditor:cam fork, 2026-11-30)
RULES_AT: 1919c28 HEAD: df0b631 FRAME_DIFF: read
Frame read: the CHARTER and SWARM_SETUP additions since 1919c28 (L402–L421, incl. "Mechanical lines by script" and "Local git needs no approval").
Scope (MD5SUMS verified OK): after_run.sh 5b8db8ba, auditlog_commit.sh 7907e20f (new), mech_common.py d744b6e4, score_aborted.py 6f69df11, predict_score.py d2211966, FORMAT.md 105124d6, runner_v4.sh d0d49dae (installed dd4863a1), login_run.sh 00241d28, TRACE.md 61cd2a6d; runs_rows.py 24a60c94, debt_check.py c2f94d43, auditlog_sync.py 1f0beec8, cost_check.py 9db22c29 byte-identical to wire/. Tests: $SCRATCH/hn_logs/held/mech/wire2/code_audit/README.md.

Fixes, each with a test:
- M1 (auto line covering an earlier run): PASS. runs_of() merges done.txt lines of one run (starts within 10 s, offsets parsed) and earlier_unscored() refuses a label with more than one run and no counting SCORED line, in score_aborted.py and predict_score.py. Test: X (exit 0 with results, then exit 1 traceback) refused; Q (runq UTC line and runner local line 3 s apart) scored once with "(run <start>)". Lines more than 10 s apart count as two runs, which refuses: fail-safe.
- M2 (output folders, = earlier fix 2): PARTLY. Relative values no longer depend on the cwd (same result from / and from node/), but two holes remain (N1, N2).
- M3 (NaN bound or inverted range): PASS. f "nan 1.35" and g "1.40 1.30" -> ERROR, no line, rc 1.
- M4 (key token, = earlier fix 7): PASS. d (key loss, log train_loss 7.0 / val-loss 9.0) -> no value; the worker's p_tok takes "loss: 2.0". The match is now case-sensitive.
- M5 (after_run only when its scripts equal HEAD): PARTLY. The guard (runner_v4.sh, login_run.sh) skips on a plain edit and on an untracked script, and lists every script after_run.sh runs (predict_score.py is not called by after_run). Two holes remain (N3, N4).
- M6 (login_run.sh gate_check first): PASS. login_run.sh validates G/L/LANE, runs `gate_check.py G L --cmdstr "$C"` before anything else and on refusal writes the exit=77 line and exits 77 (the worker's real-gate test, tests/fixes_1b_5_6.out L18–21); runq.sh then re-checks the gate against the argv it actually starts, so a shlex/bash parsing difference cannot slip through.

runner_v4.sh d0d49dae (gate machinery), diffed line by line against the installed dd4863a1: the only change is the guard block around the existing after_run call, after the done.txt line. No existing check is weakened (self_ok, label and gate-id patterns, runq=0 notify-only, gate_check --cmdstr, env -i, per-lane check_repro, runq all unchanged). after_run only appends to RUNS.md / the theory note / AUDIT_LOG.md / finished.txt and cannot change the done.txt line the gate reads; a failure leaves lines missing, so the gate refuses the task's next run (fails closed). Still no timeout around after_run (S2), and locked_append takes a blocking LOCK_EX, so a hung holder can stall the lane.
login_run.sh 00241d28: gate_check --cmdstr first (M6), then the lane's check_repro, then runq with a lane lock under env -i: no bypass. Shoulds S8, S9 below.
auditlog_commit.sh 7907e20f (new): commits only bs_optimizer/AUDIT_LOG.md with `git commit -- <file>` (pathspec, so a staged RUNS.md stayed staged in the test), never pushes, amends or forces, skips when AUDIT_LOG.md has pending edits, retries 5 x 3 s on index.lock, always exits 0. The real repo has no active git hooks, so nothing recurses. auditlog_sync.py --apply is idempotent (test: 1 line appended, then 0). The AUDIT_LOG sync inside after_run.sh runs only when AUDIT_LOG.md had no pending edits and is committed with the row/score in one `git commit -- <files>`. Local commits are allowed (CHARTER appendix "Local git needs no approval").

QUOTE: bs_optimizer/bench/gate_check.py | every earlier run of this task is scored by the theory admin
CODE: FAIL
Required fixes:
N1. mech_common.out_dirs(): a declared output path outside $SCRATCH/hn_logs and the repo is dropped by confined(), so the run is judged on its node log alone. Test B: YOUT pointing outside, results.json written there, exit 1, log "Killed" -> scored "SCORED ... | missed | auto: ... exit=1 with no output", which the gate counts. A declared path that cannot be checked must make outcome() report "output unknown" and refuse (leave it to the theory admin), never "no output".
N2. mech_common.out_dirs() (my earlier M2, second half, still open): VAR values that are not paths (ARMSET=gap, YSEEDS=5, YLOSS=mse) are now joined onto bench/, and for any declared path that does not exist yet its parent is walked. Test Z: scored "no output" while bench files were older than the run; after one bench file was touched (any install or checkout does this) it was refused, and runs_rows wrote "exit=1; output files in .../bench" into the RUNS row. Test C (YOUT=$SCRATCH/hn/notyet): the parent, all of the fake hn_logs, was walked and the run refused for an unrelated file. Scoring fails safe, but the auto RUNS row (gate-counted, read by the knowledge admin) states output that does not exist. Take only path-like values (containing '/' or starting with $SCRATCH), and never walk the parent of a path that does not exist (a missing folder has no files).
N3. Guard in runner_v4.sh and login_run.sh: `git diff --quiet HEAD -- $AR` is fooled by index flags. Test: an edit to mech_common.py under `git update-index --assume-unchanged`, or to runs_rows.py under `--skip-worktree`, still ran. Compare `git rev-parse HEAD:<f>` with `git hash-object --no-filters <f>` per file, as self_ok and runq.sh's same_as_head already do ("index flags cannot hide edits").
N4. The same guard ignores untracked files in bs_optimizer/node/. The scripts run with their own directory first on sys.path and import fcntl, subprocess and time. Test: an untracked node/fcntl.py passed the guard and ran when runs_rows.py was started ("shadow ran"). Refuse when node/ holds any .py file that is not tracked (as gate_check's bench_state does for bench), or run the scripts with `python3 -I` and load mech_common by explicit path.
Should:
S1 (open). Every after_run commit moves HEAD, so every lane reruns check_repro (median 21 s) before its next job; decide it on HEAD:bs_optimizer/bench plus the machinery files instead.
S2 (open). A 120 s timeout around after_run.sh in runner_v4.sh and login_run.sh, and a bounded wait (LOCK_EX | LOCK_NB with retries) in locked_append.
S6 (open, now tested). runs_rows.py keys by label: with a row already present for X from its first run, X's rerun got no row, though SWARM_SETUP §2b asks for a row for every run. finished.txt still tells the coordinator. Write one row per run (by start time), or list the unrowed reruns for the knowledge admin.
S7. The auto commits (after_run.sh, auditlog_commit.sh) carry no Co-Authored-By trailer; every other swarm commit does.
S8. login_run.sh takes PATH, HOME and SCRATCH from its caller (runq.sh fixes its own; the done.txt and node-log paths do not); fix them as runner_v4.sh does.
S9. login_run.sh's `sed -n "s/^RUN: $L | //p"` reads '.' in a label as any character, so it can pick another label's line. gate_check's exact RUN-line match then refuses it, so this is not a hole, but escape the label.
Install (once N1–N4 are fixed and pass the delta check): bs_optimizer/node/{mech_common.py, runs_rows.py, score_aborted.py, predict_score.py, FORMAT.md, cost_check.py, debt_check.py, after_run.sh, auditlog_sync.py, auditlog_commit.sh, runner_v4.sh} and $SCRATCH/hn_logs/node/login_run.sh. runner_v4.sh is gate machinery: runq.sh and the runner's self_ok refuse unless it equals HEAD, so commit it before the next lane starts, and restart the runner from the committed copy between node sessions.

## Delta audit, wire3 (code_auditor:cam fork, 2026-11-30)
RULES_AT: 1919c28 HEAD: 1ce06e3 FRAME_DIFF: read
Frame diff since 1919c28 read (CHARTER appendix: login-node rules incl. "Where code runs", "Mechanical lines by script" L421, MACHINERY workers L420; SWARM_SETUP §0c). Nothing in it changes this audit's scope: L421 still bounds what the scripts may write.
Scope: held/mech/wire3/ (MD5SUMS verified): node/ mech_common.py b6e3e013, runs_rows.py ad8c9f23, score_aborted.py 6c095476, predict_score.py b3f19342, debt_check.py 07d94fe3, after_run.sh dc066a62, auditlog_commit.sh c57b35af, runner_v4.sh e4d5fb03; login_run.sh 5b49a1b1; TRACE.md 03490f05; auditlog_sync.py 1f0beec8, cost_check.py 9db22c29 and FORMAT.md 105124d6 are equal to wire2's. Diffs against wire2 were read in full. Apart from the guard and import changes listed below, runs_rows.py, score_aborted.py, predict_score.py, debt_check.py, after_run.sh and auditlog_commit.sh change only from importing mech_common through sys.path to loading it by explicit path (importlib) and running python3 -I.
Tests (held/mech/wire3/code_audit/, README there): a scratch git repo with copies of the wire3 scripts, fake SCRATCH and MECH_* env, /usr/bin/python3 3.6.15 with -I, CPU, seconds. The real repo, runner, notes, RUNS.md, done.txt and runq.log were not touched; the scratch copies are deleted.

Per item:
- M2 (cwd): CONFIRMED. mech_common.out_paths resolves a relative value against bs_optimizer/bench, never the cwd, and counts only path-like values (containing '/' or starting with '$'). score_aborted gives identical output from cwd=/ and cwd=node/ (out/score_aborted_cwd_root.out == _cwd_node.out). n2bare (ARMSET=gap YSEEDS=5, bench/bso.py touched after the start) is now scored no-output, correctly; wire2 refused it on the bench file.
- M5 (HEAD check before after_run.sh): CONFIRMED with N3. runner_v4.sh and login_run.sh check after_run.sh, mech_common.py, runs_rows.py, score_aborted.py and auditlog_sync.py, the files after_run.sh runs, blob by blob against HEAD.
- N1 (output outside hn_logs/repo): CONFIRMED. A declared path outside $SCRATCH/hn_logs and the repo, an unexpanded $VAR, or a root folder (hn_logs, repo, bench) makes outcome() return "output unknown", so score_aborted refuses and runs_rows writes "output unknown". Test cases n1out (YOUT=/tmp/...), n1var (YOUT=$HOME/out) and rootp were all refused.
- N2 (parent walk): CONFIRMED. A declared path that does not exist holds no output, and no parent folder is walked: n2miss, with an unrelated new file in hn_logs/other, was scored no-output, and wire2 had refused it on that file. An existing file is checked alone, an existing dir is walked, and n2abs (a new results.json under its OUT_V4) was refused.
- N3 (index flags): CONFIRMED. The guard compares `git hash-object --no-filters <f>` with `git rev-parse HEAD:<f>`, as runq.sh same_as_head and gate_check.committed do. An edit hidden by assume-unchanged, and one hidden by skip-worktree (`git diff --quiet` reports clean for both), each make it skip. The clean case runs.
- N4 (shadow modules): CONFIRMED. The guard skips when node/ holds any untracked .py. That covers node/fcntl.py, node/sub/y.py, and a git-ignored node/*.py, because ls-files --others without --exclude-standard lists ignored files too. Every script now runs with python3 -I, which keeps the script's directory off sys.path, and loads mech_common by explicit path. runs_rows.py under -I next to fcntl.py printed "SHADOW RAN" 0 times; the old sys.path form printed it once.

Regressions, all unchanged:
- Re-audit fix 1: xtwice, with an exit-0 run 3 h earlier and then an exit-1 traceback, is refused ("an earlier run of this label is unscored").
- predict_score (wire2 fx_hn2 cases, rerun):
  - inf is unscored; NaN has no value.
  - A nan bound or an inverted range gives an ERROR and no line (rc 1).
  - The key 'loss' takes no value from train_loss/val-loss.
  - Post-hoc and stale logs are ignored; c and e are held.
- SKIP, FAIL, 77 and ../evil done.txt lines are ignored, and after_run.sh refuses '../evil'.
- after_run.sh end to end:
  - It commits only the files it touched, with `git commit -- <files>`; a staged bench/other.txt stayed staged.
  - With the theory note pre-dirty, it commits RUNS.md only and logs "left uncommitted".
  - It writes finished.txt.

Machinery:
- runner_v4.sh e4d5fb03: lines 1–203 are byte-identical to the installed runner. The only change is the after_run block, which runs after the run's done.txt line is written, so it cannot change any exit code or line the gate reads. Every existing check (self_ok, gate_check --cmdstr, runq, env -i, label rules, runq=0, per-lane check_repro) is untouched. The guard is now by blob hash; `|| true` means a failing after_run cannot fail the lane. bash -n passes.
- login_run.sh 5b49a1b1: unchanged except the guard. gate_check --cmdstr runs before anything (wire2 fix 6), then check_repro for the lane, then env -i through runq.sh with a lane lock; the guard is the same as the runner's.
- auditlog_commit.sh: unchanged in logic. It commits only AUDIT_LOG.md (`git commit -- <file>`), never pushes, amends or forces, and retries on index.lock.
  QUOTE: bs_optimizer/bench/gate_check.py | MACHINERY = [BENCH + "/gate_check.py", BENCH + "/runq.sh", B + "/node/runner_v4.sh"] (stale since 258390b: the quoted text was replaced; kept for history)

Observation, not a fix: out_paths ignores a bare relative output name (YOUT=outrel). Test barerel, whose results were written into bench/outrel and whose node log held only boilerplate, was scored no-output. A run cannot do this in practice, because gate_check refuses every later run while bench holds an uncommitted extra file (bench_state). All 56 output-path values in today's RUN lines are absolute $SCRATCH/hn_logs paths.
Should:
- S10: after_run.sh is called with no time bound. A hung git or python step would hold the lane. It typically takes ≈20–30 s (auditlog_sync.py alone took 18 s on the real repo). Wrap the call in `timeout 300` in runner_v4.sh and login_run.sh.
- S11: between after_run.sh's pre-dirty check and its commit (seconds), an edit another agent makes to RUNS.md or the theory note would be swept into the auto commit. Re-check `git diff` just before committing: only the lines appended by this run's scripts should differ.
- S12: login_run.sh lives in $SCRATCH/hn_logs/node, uncommitted, so no HEAD check covers it. This is not a bypass, because runq.sh re-checks the gate on the argv. Commit it under bs_optimizer/node.
- S6–S9 from the wire2 delta still apply.
CODE: PASS
No item above blocks. All six open items (M2, M5, N1, N2, N3, N4) are confirmed, nothing regressed, and the scope stays within CHARTER L421.
Install (between node sessions, when no lane runs):
- Into bs_optimizer/node/: mech_common.py, runs_rows.py, score_aborted.py, predict_score.py, FORMAT.md, cost_check.py, debt_check.py, after_run.sh (755), auditlog_sync.py, auditlog_commit.sh (755) and runner_v4.sh (755). Do not copy wire3's node/__pycache__.
- Commit all of them in one commit before the next lane starts: runq.sh's same_as_head, gate_check's MACHINERY check and the runner's self_ok refuse unless runner_v4.sh equals HEAD, and the after_run guard runs only when its five files equal HEAD.
- Restart the runner from the committed copy.
- login_run.sh goes to $SCRATCH/hn_logs/node/login_run.sh (755), or into bs_optimizer/node per S12.
