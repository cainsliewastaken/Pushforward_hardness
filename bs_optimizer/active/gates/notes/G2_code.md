# G2 — code audit of gate v6 (staged by the coordinator), code_auditor:cam fork, 2026-11-30

RULES_AT: 1919c28 HEAD: d6bd4f7 FRAME_DIFF: read

Frame diff read: CHARTER appendix adds "Structural vs wording vs code" (L402) and "Approval before the node" (L404), and SWARM_SETUP §0c gives the procedure (CARRY written by the coordinator after reading the diff; code signatures bound to the files the RUN lines use; RUN PLAN with pass and stop markers; scoring after the plan, before the next node; note_lint). The audit checks that v6 does what these say and opens nothing else.

Scope: staged `$SCRATCH/hn_logs/held/gate_v6/bs_optimizer/bench/gate_check.py` md5 b46c4691250747fc2d9a5f1c0f5d5d5e (base: installed f892bad1bbe07bc40c0c12bc44609eb9, confirmed), `node/note_lint.py` md5 c216990ecfe4f7c4f0dbe6b980a52b52; MD5SUMS verified (all four OK). Tests and outputs: `$SCRATCH/hn_logs/held/gate_v6/code_audit/` (README there). All tests in scratch clones; the real repo, bench, node files, done.txt and runq.log were not written.

## What still holds (regression)
- Installed v5.1 vs staged v6 on all 79 RUN labels of the committed active notes at d6bd4f7: identical verdicts, 79/79, including 30+ labels that open (regress_fair.out).
- 18 mutations of an opening label (P7 p7r5_item2): signer not in AUDITORS.json, AUTHOR listed as a signer, near-copy notes, DECISION not in the contract, QUOTE not found, indented SIGN, RUN-set mismatch (runs=), SCORED removed, RUNS row removed, used bench file changed, uncommitted extra bench file, committed bench/json.py shadowing a stdlib import, EXTERNAL.json pin changed, `;` in the command, column-0 CODE: FAIL, VERDICT: BLOCK after ROW: all refused by v6 exactly as by v5.1. Unused bench file changed, and a new committed unused subdir file: open under v6 (intended by L402), refused by v5.1 (mutate_test.out).
- note_lint.py only reads and prints (no write call); it imports the installed gate_check for its patterns.

## Holes found
1. **File-scoped signatures miss files a run executes** (L402: "Code signatures bind to the md5s of the files the task's RUN lines use"). `used_files` (staged gate_check.py, new function after line 266) follows only `^\s*(from|import) <name>` in .py files and literal bench file names in shell text after stripping ` #…`. On 21 synthetic bench folders it misses 13 constructs (usedfiles_test.out): `import os, helper` (second module), `import os; import helper`, importlib.import_module, `__import__`, `exec(open(...))`, runpy, subprocess from a .py, a bench data file read by a .py, a script name built from a variable (`./${S}per.sh`), a script named by an env var, a name after ` #` inside a quoted string, a glob, a bench subdirectory script. End to end (e2e_hole.out): a used file with `import os, zz_helper`, signed; later `zz_helper.py` changed: v5.1 refuses, **v6 opens**; a wrapper running `bash ./${H}hook.sh`, signed; later the hook changed: **v6 opens**. Under v5.1 the whole tree was bound, so these were covered; v6 opens a way for unsigned code to run. No live bench file uses these constructs today (checked), so nothing signed now is affected, but nothing stops the next code from using them.
2. **The RUN PLAN is not signed.** PLAN and PASSMARK are read from any column-0 lines in the active note; runs= covers RUN lines only, so appending `PLAN:`/`PASSMARK:` needs no re-sign. With the smoke's SCORED line and RUNS row removed: no PLAN → refused (R-H2b0); one appended unsigned PLAN line → **opens** (plan_unscored_test.out U0/U1). L404 says "a signed run plan".
3. **Stop markers miss non-finite values and FAIL variants** (L404: "halts automatically on a stop marker (INVESTIGATE, FAIL, non-finite)"). The pattern is `INVESTIGATE|\bFAIL\b|NONFINITE [1-9]|REPRODUCTION FAIL|REPRO NOT OK`. A log with the pass marker and then `loss nan`, `loss -inf`, `check FAILED` or `reproduction check: fail` → **opens** (carry_plan_test.out P2–P4, P11; U3 with the smoke unscored). INVESTIGATE, exit=124 and a missing log are refused (P5, P7, P8). Also only `$SCRATCH/hn_logs/node/<label>.log` is scanned, while most wrappers send the python output to `$YOUT/run.log` (e.g. run_a1s1a.sh:50, run_tb.sh:102), so a stop marker printed there is never seen unless the wrapper echoes it.
4. **Any earlier exit=0 counts.** `okexit` accepts any `<prev> exit=0` line in done.txt; with an earlier exit=0 and a later failed attempt (exit=1, runq-direct, so the old log with its pass marker stays) → **opens** (P6).
5. **The scoring exemption has no end.** An earlier planned run from 10 days before, unscored, still exempts (U2). L404: SCORED lines and RUNS rows are due "after the plan, before the next node".
6. **The pass marker is a substring match** (`mark not in logt`): a line that merely quotes the marker (e.g. a config echo) counts (P9).
7. **CARRY binds nothing but the line.** `accepted` follows every `CARRY: <new> <- <old> | wording only` line with no check on `old`: an old md5 that is another task's contract (P6 rev 7.1) is accepted (C4); a contract revision whose own CHANGES section says `STRUCTURAL: decision threshold q95 -> q50` plus a CARRY line → **opens** with every old signature (C3). The gate cannot judge "wording only", and the owner's backstop is R-H0p at the next round (SWARM_SETUP §0c), but the classification the owner rule requires ("Every revision's CHANGES list classifies each change as STRUCTURAL or WORDING") is machine-readable and unused. CARRY to a non-committed contract is still refused (the contract must be committed); a wording carry works as intended (C1/C2).
8. **note_lint false failure** (format only, fails safe): items in range form (`R-H0a-c`), which the gate accepts (`item_ok`), are reported as non-rubric ids (30 lines in a whole-note lint of P7_active); new active-note SIGNs written that way would fail lint.

QUOTE: bs_optimizer/bench/gate_check.py | rubric_ids = set(re.findall(r"\bR-[HS][0-9][0-9A-Za-z]*\+?", read(RUBRIC)))

## Practical notes for the coordinator (not blocking)
- Installing v6 changes bench/gate_check.py, which many wrappers name in their text, so their code signatures need a re-sign at the new tree (as under v5.1).
- A wording-only contract revision still changes YCONMD5 in RUN lines that pin the contract md5 (run_a1late.sh, run_oh1.sh): the RUN lines and runs= change, so the active R-H00 and CODE signs must be re-signed anyway; CARRY saves the closed/theory/knowledge signs only.
- Not in v6 (TRACE): the light gate for low-risk tasks and ROSTER signer validity by commit time.

CODE: FAIL
Required fixes (minimal):
1. used_files fails closed: parse every module in `import a, b` and `;`-joined imports; in .py files also count any bench file name that appears in the text (as for shell); if a used file has a dynamic reference (importlib, `__import__`, `exec(`, runpy, subprocess / os.system in .py; in shell a script path whose file name is not a literal, or a glob), or a RUN-line env word names a bench file, bind that task to the whole bench tree (the v5.1 rule); scan shell text without stripping ` #…` (over-inclusion is safe).
2. Bind PLAN and PASSMARK lines to the signatures: when a PLAN exists, include the PLAN and PASSMARK lines in the digest the active R-H00 and CODE SIGNs carry (runs=), so an unsigned plan line opens nothing (without a PLAN the digest is unchanged, so existing signs stay valid).
3. Stop markers: add non-finite values in any case (`nan`, `inf`, `-inf`, `NaN`, `Infinity` as words) and FAIL in any case and form (fail, FAILED, FAILURE); scan the logs the run writes (e.g. PASSMARK lines name the log path(s) under $SCRATCH/hn_logs to scan, in addition to node/<label>.log).
4. Use the LAST done.txt line (gate=<ID>) of each earlier planned label: it must be exit=0, and the scanned log must be newer than that run's start.
5. End the exemption: it holds only for earlier planned runs that ended within one allocation window before this start (e.g. 4 h, the interactive QOS ceiling); after that SCORED lines and RUNS rows are required as in v5.1.
6. A PASSMARK must match a whole log line (stripped), not a substring.
7. CARRY: accept a link only if `old` is the md5 of a committed earlier version of a contract file the active note's CONTRACT lines name, and the new contract's latest CHANGES section lists only WORDING items (no STRUCTURAL).
8. note_lint: accept range items as gate_check.item_ok does.
After the fixes: a delta check of gate_check.py and note_lint.py against these eight items and the tests in code_audit/ (rerun regress, mutate, usedfiles, e2e, carry/plan).

## Delta audit of gate v6 rev2 (code_auditor:cam fork, 2026-11-30 ~17:00)
RULES_AT: 1919c28 HEAD: f682e7c FRAME_DIFF: read
Scope: staged `$SCRATCH/hn_logs/held/gate_v6/rev2/`: bench/gate_check.py a1011d1d6dd9e111c994f32f9d4896eb, node/note_lint.py a043e2ec5629e62f06d4a701840ae244 (MD5SUMS verified). Diffed against the round-1 staged pair and the installed gate_check.py f892bad1. Frame read in full since 1919c28, including CHARTER appendix "Structural vs wording vs code", "Approval before the node", "One pass per directory per task", "Login-node GPUs", and SWARM_SETUP §0c. Tests were rerun in scratch clones at HEAD 5063fd7 (`git clone --shared`; REPO pointed at the clone; fake SCRATCH for done.txt, runq.log and node logs). Nothing was written to the real repo bench, node/, done.txt or runq.log, and the clones are deleted. Artefacts: `$SCRATCH/hn_logs/held/gate_v6/code_audit/rev2/` (README.md).

### The eight round-1 fixes
1. **used_files fails closed: PARTLY fixed.**
   - All 21 round-1 cases are now caught (usedfiles_test.out). This includes `import os, helper`, `;`-joined imports, importlib, `__import__`, exec(open()), runpy, subprocess, os.system, `./${S}per.sh`, a script name from an env var, a glob, and a bench subdirectory. Most of these bind the whole tree.
   - The end-to-end holes E1 and E2 now refuse (e2e_hole.out).
   - 13 of 16 new cases are still missed (same file):
     - .py code execution: `eval(compile(open(...)))` and `getattr(builtins, 'exec')`.
     - Shell: `eval`, `python -c 'import helper'`, `python -m helper` and `xargs`.
     - Bench data files named dynamically (`%`-format, `+`, `.format()`, an env var, `glob('*.json')`, a dynamically named pickle) and a relative import. The relative import cannot run outside a package.
   - No live bench file uses these constructs. The only bench data files today, `mse_gap_sched_s5/s6.json`, are named literally in run_oh1.sh:165.
   - **Defect, fail-safe: the file scoping applies to no current task.**
     - The interpreter rule `\b(?:bash|sh|source|python…)\s+…\$` matches the shell variable `$sh` in `git -C $GITDIR diff --quiet $sh $eh` (run_a1late.sh:50, run_oh1.sh:155 and the other wrappers).
     - With that guarded (scratch test copy, whole_tree_check_patched.out), every wrapper still reaches runq.sh (`python3 -I "$BENCH/gate_check.py"`) and gate_check.py (`subprocess`), and run_oh1.sh has `python -u $CODE/…`.
     - So MSEgap, OH1v4, OH1v4MSE, P1, P6, P7 and Tb all bind the whole bench tree (whole_tree_check.out). Mutation M11 (an unused file changed) and M18 (a new unused subdir file) refuse under rev2 as under v5.1 (mutate_test.out).
     - Safe, but the owner's L402 rule ("Code signatures bind to the md5s of the files the task's RUN lines use") is not delivered: every install will still need every task re-signed.
2. **Plan lines bound by runs=: FIXED.**
   - PLAN, PASSMARK and PLANLOG lines join the digest (runs_md5 with plan_lines).
   - An appended, unsigned PLAN refuses on the R-H00 and CODE runs= (F2a). A PASSMARK changed after signing refuses (F2c). A re-signed plan opens (F2b).
   - Without a plan the digest equals v5.1's, so existing signs stay valid (93/93 regression below).
3. **Stop markers and PLANLOG: FIXED.** All refuse:
   - nan, -inf, NaN, Infinity, FAILED, lowercase fail, INVESTIGATE, REPRO NOT OK and NONFINITE 3.
   - A stop marker only in a PLANLOG log.
   - A PLANLOG that is named but missing, outside $SCRATCH/hn_logs, or escaping it through `..` (realpath).
   - A node log older than the run's start.
   - PLANLOG can only add logs: node/<label>.log is always scanned, so a PLANLOG pointing elsewhere cannot hide a stop marker.
   - False stops, which fail safe and are listed for the coordinator: a legitimate `rho_hat inf` print (the rho_of fix keeps an infinite radius as a real value) and a `0 failures` summary both halt a plan. Wrappers that print these should reword them, or the plan halts.
4. **Last done.txt line: FIXED.** Refused: a later exit=1 after an earlier exit=0; exit=124; an exit=0 line without a gate= tag, or tagged for another gate; a missing log (F4).
5. **Exemption window: FIXED.** A planned run that ended 5 h ago needs its SCORED line and RUNS row (F5; PLAN_WINDOW 4 h). The exemption covers only the prefix of the plan before the requested label (X).
6. **Whole-line PASSMARK: FIXED.** A substring refuses; surrounding whitespace is accepted (F6).
7. **CARRY: FIXED as written, but moot.** A CARRY whose old md5 is P6's contract is ignored with a warning (C4). However, the owner rule below accepts every committed version of the named contract files anyway, so a STRUCTURAL revision with a CARRY line opens on the old signs (C3). The STRUCTURAL check in changes_only_wording therefore protects nothing.
8. **note_lint range items: FIXED.** A SIGN with `items=R-H00,R-H0a-c,R-H5`: rev1 printed "LINT FAIL", rev2 prints "LINT OK" (note_lint_test.out). note_lint only reads and prints; it has no write call.

### Owner rule "a SIGN on any committed version of the task's contract counts" (CHARTER L410, SWARM_SETUP §0c)
- **O1.** A committed STRUCTURAL revision (a new arm and a changed stop condition, with its CHANGES section saying STRUCTURAL), with no CARRY and no new SIGN by anyone, opens p7r5_item2 on the old signatures (rev2_O1.out).
  - §0c says this is intended: "an admin whose row PASSed on any earlier revision of the task is not re-briefed and does not re-sign; its PASS stands for later revisions".
  - L402 says: "structural changes should go through all 4 admins".
  - With all four rows passed, nothing in the gate makes anyone read a structural revision. R-H0p "at the next round" never comes, because there is no next round.
  - The active note's DECISION text must still appear in the new contract and in every role note (O5), so swapping in a contract with a different decision sentence refuses.

OWNER QUESTION: CHARTER L402 ("structural changes should go through all 4 admins") against L410 and SWARM_SETUP §0c ("its PASS stands for later revisions"). As coded, a STRUCTURAL revision of a task whose four rows all passed runs on the old signatures with no admin reading it. Should a STRUCTURAL revision (its CHANGES section names STRUCTURAL) require at least one fresh signature, for example the active admin's R-H00 on the new md5, or the theory admin's when the prediction or theory relied on changes? Or does the owner intend no re-audit? What depends on it: whether the gate requires a SIGN on the current md5 whenever the newest CHANGES section lists a STRUCTURAL item.

- **O4: not bound to the task (a hole).**
  - Accepted versions are all committed versions of every file named in any column-0 CONTRACT line of the active note, at any position.
  - Test: one CONTRACT line naming P6's contract was inserted mid-note, and P7's theory note R-H0a and ROW SIGNs were changed to P6's contract md5. Result: p7r5_item2 opens.
  - So a role's signature on a different task's contract counts once that file is named anywhere in the active note, for example by a copy or citation slip.
  - O2 (contract edited but not committed) and O3 (a SIGN on an md5 that was never committed) refuse.

### PLAN / PLANLOG / runs=
PLAN, PASSMARK and PLANLOG lines are in runs=, which binds them to both the code auditor's and the active admin's SIGNs (F2a/F2c). A plan cannot be changed after signing without breaking runs=. A PLANLOG cannot point outside $SCRATCH/hn_logs, and it can only add logs to the stop-marker scan.

### Regressions
- Installed v5.1 against rev2 on all 93 RUN labels of the committed active notes at HEAD 5063fd7, with the real done.txt and runq.log read only: **93/93 identical verdicts** (regress_rev2.out). No verdict changed under the owner rule, because no current note carries an earlier-version signature that v5.1 refused.
- All 18 v5.1 refusal reasons still refuse (mutate_test.out). M11 and M18 also refuse, because of the defect under fix 1.
- Under both gates, the withdrawn P6_eq_ce/P6_eq_mse lines and the old P7 rev-3 lines (p7_item1..3 and their smokes) open. This was recorded earlier: the coordinator never queues them.

QUOTE: bs_optimizer/bench/gate_check.py | rubric_ids = set(re.findall(r"\bR-[HS][0-9][0-9A-Za-z]*\+?", read(RUBRIC)))

CODE: FAIL
Required fixes (minimal):
1. used_files fail-closed list. In .py, add `\beval\s*\(`, `\bcompile\s*\(` and `\bbuiltins\b`. In shell, add `\beval\b`, `python[0-9.]*\s+(?:-\S+\s+)*-[cm]\b` and `\bxargs\b`. Count every bench file that is neither .py nor .sh as used by every run (data files are few, and over-inclusion is safe).
2. Make file scoping reachable:
   - Guard the interpreter rule against variable names: `(?<![\w${.-])(?:bash|sh|…)`.
   - Treat `$VAR/<literal bench file name>` as a literal reference to that file, not as a dynamic path.
   - Do not walk into the machinery: gate_check.py, runq.sh, node/runner_v4.sh, repro_ok.sh and check_repro.sh are bound by the machinery-equals-HEAD check, or kept as used files without scanning their text for dynamic constructs.
   - Re-run whole_tree_check.py: the current tasks should come out file-scoped.
3. Bind accepted contract versions to this task: a contract file's committed versions count only if the current CONTRACT is that file, or if some version of it is the contract_md5 of an R-H00 SIGN by the active admin in this gate's own active note (O4).
The OWNER QUESTION above is not a FAIL; its answer decides whether a fourth fix is needed. After these fixes, a delta check against tests O1–O5 and F2–F6, usedfiles, whole_tree_check, regress and mutate in code_audit/rev2/.

## Audit of gate v6 rev3 (code_auditor:cam fork, 2026-11-30 ~17:40)
RULES_AT: 1919c28 HEAD: 4a237c6 FRAME_DIFF: read
Scope: staged `$SCRATCH/hn_logs/held/gate_v6/rev3/`: bench/gate_check.py 62818e615b280fe5aa51e3cf381cf86f, node/note_lint.py f0cb74f4620ced4e9816dd9d5b409815 (MD5SUMS verified), read against the rev2→rev3 and installed→rev3 diffs and TRACE.md dd92658e. Frame read: CHARTER L402, L404, L410, L419 ("Structural changes after a pass": the active admin decides which areas a change touches and records it in a column-0 CARRIED line; gate v6 counts an earlier-version signature only for the roles listed there), L420, L421, and the SWARM_SETUP §0c additions. Tests and outputs: `$SCRATCH/hn_logs/held/gate_v6/code_audit/rev3/` (README.md); all in scratch clones, deleted after.

### Rev2 musts and the plan review
- O4 (contract binding): PASS. carried_ok (rev3 L948–952) needs the md5 to be a committed version of a CONTRACT-named file, the role to be listed in a CARRIED line on the current md5, and some column-0 active SIGN of this gate on that md5 by an allowed active signer who is not the AUTHOR (every active SIGN line is scanned). `accepted` is shrunk to the current md5. Tests: the coordinator's C1a–C1d and my rev2 O3, O4, O5 refuse.
- CARRY and changes_only_wording removed: PASS (a leftover CARRY line only warns). My rev2 O1 (STRUCTURAL revision, no new SIGN) now refuses.
- USES bound by uses= in the CODE SIGN: PASS (C2e, C2f refuse). Plain bench-relative paths, committed, no symlink, no machinery: PASS (L866). The entry must be in USES: PASS. VAR=bench-file and argument words: PASS. A USES file changed since the signed tree: refuses (C2c). No USES line: the whole tree stays bound (C2g; my mutate M11/M18).
- Literal walk maps every import name, stdlib names included, to bench/<name>.py: PASS (C2h, bench/json.py shadow). It follows literal bash/./. calls, -m and `import a, b`: PASS (my E1 and E2 refuse).
- Placeholder lint (note_lint L69–79): the gate's parse_cmd already refuses `<…>` in RUN lines (metacharacters), and the lint flags {name}-style templates. PASS.

### New holes (attacks_rev3.out)
- **H1 (must). CARRIED is unsigned and can carry the active role.** A STRUCTURAL revision was committed, then a column-0 `CARRIED: <new md5> roles=closed,theory,knowledge,active,code` line was added to the active note. The gate opened (H1 open; the coordinator's own C1b' shows the same thing). No signer looked at the new version: every SIGN in all five notes is on the old md5. The gate cannot tell who wrote a line, so CARRIED must be bound by a signature on the new md5. L419 says the active admin decides and records it, so the active admin must sign that version. With the active role left out, H1b refuses, as it should.
- **H2 (must). repro_ok.sh and check_repro.sh are bound by nothing once USES is present.** MACH_BENCH keeps them out of the walk and out of USES (L866), and the HEAD check in MACHINERY lists only gate_check.py, runq.sh and node/runner_v4.sh. A committed change to either file after the code sign opens (H2 ×2), while v5.1 refused it through the whole-tree bind. Every wrapper runs repro_ok.sh to decide REPRO OK, so it is run code, and nobody would audit a change to it.
- **H3 (must). MACH_BENCH matches basenames.** A file in a bench subdirectory named repro_ok.sh (or runq.sh, gate_check.py, check_repro.sh) is never walked and never needs declaring, so it can change after the sign and the gate still opens (H3).
- **H4 / H5 (must). Bench subdirectories reached by basename.** A module in bench/lib imported by its bare name after a `sys.path.insert(...dirname(__file__), 'lib')` (H4), or a lib script called after `cd lib` (H5), is missed by the walk, which looks for names relative to bench/, and both changes then open. import_state classifies that sys.path line as "bench", so it is allowed. No subdirectory exists in the bench today.
- H6 (should; dynamic, by design R-H1): `importlib.import_module('helper6')` is neither walked nor WARNed, because string_literal_names only matches full file names (helper6.py), not module stems.
- used_files on the 37 synthetic cases: 18 caught, 19 missed. All 19 are dynamic constructs (declared via USES by design) except `python -c 'import helper'` and `from .helper import`, which are literal (should).

### Regressions
- Installed v5.1 against rev3 on all 93 RUN labels of the committed active notes: 93/93 identical (regress_rev3.out).
- All 18 v5.1 refusal reasons still refuse (mutate_test.out; M15's first line is a test placeholder, and its real check refuses in both). M11/M18 refuse through the whole-tree rule until USES lines are committed.
- E1 and E2 refuse. The plan and stop-marker tests fail safe. The CARRY tests are obsolete: C3 now refuses without CARRIED, and C4 is moot because CARRY lines are no longer read.

QUOTE: bs_optimizer/bench/gate_check.py | None if path is a plain repo-relative path with no '..', no symlink anywhere on it; else the reason.
CODE: FAIL
Required fixes (minimal):
1. (H1) Never carry the active role (`carried_ok(md5, "active")` is False). Count a CARRIED line only if it is covered by an active SIGN on the CURRENT md5 by an allowed active signer who is not the AUTHOR: for example, the CARRIED line sits above that SIGN in the active note, or the SIGN carries `carried=<sorted roles>`. A CARRIED line written after the last active SIGN on the current md5 is ignored, with a WARN.
2. (H2) Keep repro_ok.sh and check_repro.sh bound when USES is present: refuse if either differs between the signed tree and HEAD (as v5.1 does), or add them to MACHINERY under a code-audited machinery signature. Never let them change silently.
3. (H3) Match MACH_BENCH by exact top-level path (`bench/<name>`), not by basename.
4. (H4/H5) Refuse committed bench subdirectories in bench_state (none exist; the simplest rule), or let the walk match subdirectory files by basename and module stem.
5. (should) Have string_literal_names also match .py module stems and literal `python -c` imports, and flag relative imports.
After the fixes: a delta check of the five items, plus attacks_rev3.py, regress, mutate and e2e rerun.
Install notes for a later PASS: commit bench/gate_check.py and node/note_lint.py together, between runs. Every tree-bound task (P1, P6, P7, Tb, OH1v4, OH1v4MSE, MSEgap, D3) needs a code re-sign at the new tree, with its USES line and uses=. The active admin rewrites the DSCOUT and BENCH2 CARRY lines as CARRIED lines.
