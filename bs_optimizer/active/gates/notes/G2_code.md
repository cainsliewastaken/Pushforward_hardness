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

## Rev4 delta audit — code_auditor:cam fork, 2026-11-30
RULES_AT: 1919c28 HEAD: a97b558 FRAME_DIFF: read
Frame read since 1919c28: CHARTER appendix L402 (structural vs wording vs code), L404 (approval before the node), L410 (one pass per directory), L419 (structural changes after a pass; CARRIED by the active admin), L420 (MACHINERY workers), L421 (mechanical lines by script); SWARM_SETUP §0c and the later sections. Nothing in them changes the gate items below beyond what rev4 implements.

Scope: staged $SCRATCH/hn_logs/held/gate_v6/rev4/: bs_optimizer/bench/gate_check.py ae51ac1be39ba259bcf8209da3155173, bs_optimizer/node/note_lint.py de567b89108ccff0993c4c971f15a8b5, TRACE.md aac61208; MD5SUMS verified (md5sum -c: all OK). Base of the diff: rev3 62818e61 / f0cb74f4; installed gate_check.py f892bad1 (v5.1). Tests: $SCRATCH/hn_logs/held/gate_v6/code_audit/rev4/ (README there), run in four scratch clones (git clone --shared at 22f4b8c) in the session scratchpad; no real file, done.txt, runq.log or node/ file was touched; clones deleted.

### Must 1 (rev3 H1): CARRIED bound by a later active SIGN on the current md5; never lists active — FIXED
- gate_check.py L746–763 collects CARRIED lines for the current md5 with their line index and refuses one that lists active; L988–1001 counts a CARRIED line only if a column-0 active SIGN of this gate on the CURRENT md5 by an allowed active signer who is not the AUTHOR comes after it; carried_ok also requires role != active, the old md5 a committed version of the contract, and an allowed active SIGN on that old md5 (O4).
- Tests (attacks_rev4.out): A0 STRUCTURAL revision + CARRIED(closed,theory,knowledge,code) + later active SIGNs on the new md5 → open (intended). A3 CARRIED omitting theory → refuse (theory's SIGN on the old md5 does not count). A4 CARRIED naming the old (non-current) md5 → refuse. A2 CARRIED(code) with a used bench file changed after the code SIGN → refuse (bench tree). rev3 attacks H1 (CARRIED incl. active, no active SIGN on the new md5) and H1b (no active SIGN after) → refuse.
- Residual, should S1: "later" is line order in the committed note. A CARRIED line inserted ABOVE an existing active SIGN on the current md5 (A1) or at the top of the note (A1b) carries → open. This needs an edit (not an append) of a committed note by an agent with write access, the same class as appending a forged SIGN line, which the gate's own scope statement puts out of scope ("Deliberate forgery by an agent with write access ... goes to DIGEST and the canary loop"); so not a gate hole under the stated threat model. Cheap hardening: let the active R-H00 SIGN carry carried=<md5 of the sorted CARRIED lines for the current md5> (as runs= binds RUN lines), or have DIGEST flag any committed note change that is not a pure append.

### Must 2 (rev3 H2): repro_ok.sh and check_repro.sh bound — FIXED
- L80: MACHINERY now includes bench/repro_ok.sh and bench/check_repro.sh, so each must be committed and equal HEAD (content hash) for every gated run; L938–939: with USES they must also equal the signed tree.
- Tests: rev3 H2 rerun — a committed change to repro_ok.sh, then to check_repro.sh, after the code SIGN with USES in force → refuse ("USES files changed since the code audit ... repro_ok.sh" / "check_repro.sh").

### Must 3 (rev3 H3–H5): bench subdirectories — FIXED
- L894–910: any bench subdirectory other than __pycache__ makes the gate ignore USES (WARN) and bind the whole tree; a file named like a machinery file in any subdirectory refuses. Symlinked directories were already refused by bench_state ("extra symlink").
- Tests: rev3 H3 (lib/repro_ok.sh) now refuses outright, also at sign time (the rev3 "pre" case flips to refuse, which is the intended behaviour); H4 (lib/helper2.py via sys.path) and H5 (cd lib; bash hook5.sh) changed after the sign → refuse (whole tree). A5/A5b symlinked dir, committed or not → refuse.
- Residual, should S2 (A6): the __pycache__ exemption covers every file in bench/__pycache__, not only .pyc. A committed bench/__pycache__/helper7.py imported as a namespace package (from __pycache__ import helper7) and changed after the sign → open with USES in force. Reaching it needs git add -f (the directory is git-ignored, .gitignore:7) and an import of __pycache__ in a signed file, which my R-H1 trace would see; so a deliberate act, same class as S1. Fix: exempt only *.pyc under __pycache__; any other file there counts as a subdirectory (whole tree) or refuses.

### Should 5 — DONE
- L333–345: imports inside a literal python -c "..." and relative imports are walked; L359–361: a string literal equal to a .py module stem WARNs when that module is not in USES. Rerun: usedfiles_test 37 cases, 20 caught / 17 missed (all missed ones are dynamic constructs: eval, xargs, $S exec, importlib — declared via USES by R-H1 design); rev3 H6 importlib('helper6') now WARNs (gate opens, by design).

### Regressions
- regress.py (installed v5.1 vs rev4 on every RUN line of every active note at 22f4b8c): 93 pairs, 93 identical, 0 changed.
- mutate_test / m14: all 18 v5.1 refusal reasons still refuse under rev4; M11/M18 refuse through the whole-tree rule (no USES lines committed yet; expected); M15's first line is the test's own placeholder (its real ';' check refuses in both).
- e2e_hole: E1, E2 refuse. rev2_O1 and rev2_plan_owner_test: O1–O5 refuse; F3–F5, FP refuse (fail safe), F6 open on exact marker, X open; plan_unscored_test: U0, U2, U3 refuse; U1 refuses until the plan lines are signed (runs=), as bound. C3/C4 (CARRY) are obsolete: CARRY is not read.
- Mechanical lines (L421; MECH installed in f452ecf): SCOREDLINE, RUNROW and done_runs are unchanged from v5.1, so auto: SCORED lines and RUNS rows written by node/ scripts count exactly as admin-written ones, which L421 allows (missed for no-result runs, PREDICT-range scores, RUNS rows); nothing in rev4 lets an auto line stand in for a SIGN or a verdict.

QUOTE: bs_optimizer/bench/gate_check.py | Deliberate forgery by an agent with write access (edit and re-commit a note, AUDITORS.json,

CODE: PASS
Install notes: commit bench/gate_check.py (ae51ac1b) and node/note_lint.py (de567b89) together, between runs, when nothing runs. gate_check.py is machinery: runq.sh's and runner_v4.sh's same_as_head checks cover it (and runner_v4.sh/runq.sh themselves), so the install commit must land before any lane starts. After install every tree-bound task's CODE sign needs a re-sign at the new bench tree; add a column-0 USES line and uses=<md5 of the sorted USES set> to each re-sign (without USES the whole tree stays bound, as today). CARRIED lines must never list active; after a CARRIED line the active admin appends its own SIGNs on the current md5. Shoulds S1 (carried= binding or DIGEST pure-append check) and S2 (only *.pyc exempt under bench/__pycache__) can go in the next gate change.

## Rev5 delta (S1 carried=, S2 __pycache__), code_auditor:cam fork, 2026-11-30
RULES_AT: 1919c28 HEAD: b080f0a FRAME_DIFF: read
Frame diff 1919c28..HEAD read (CHARTER appendix and SWARM_SETUP §0c additions of 2026-11-30, incl. L419 "Structural changes after a pass" and the login-node rules); nothing in it changes what rev5 must do.
Scope: staged $SCRATCH/hn_logs/held/gate_v6/rev5/: bench/gate_check.py 71e82c6a839d82806313aa2a187529f9, node/note_lint.py f67becfcfb582aa6dc743d9984c10a3a (MD5SUMS verified; diffs against the installed rev4 ae51ac1b / de567b89 read in full). Tests: $SCRATCH/hn_logs/held/gate_v6/code_audit/rev5/ (README.md).

S1 (carried= in the active SIGN): FIXED. SIGN4 gains an optional carried=<roles> field after uses=, before items= (groups: carried 10, items 11; every s_[] index checked: uses s_[8], carried s_[9], items s_[10], all consistent at L1019–1053; note_lint reads group 10 the same way; auditlog_sync's prefix match is unaffected). A CARRIED line carries its roles only through a LATER active SIGN on the current md5 by an allowed active signer (not the AUTHOR) whose carried= set equals the line's role set (L994–1000). attacks_rev5.py, 15 cases, all as wanted: positive (4 roles, matching carried=) open; same roles in another order open; my rev4 holes A1 (CARRIED(theory) inserted above the active SIGN block) and A1b (inserted at the top of the file) now REFUSE; carried= a subset, a superset, upper case, only on SIGNs for the old md5, with no CARRIED line, by a non-active signer, by the AUTHOR, or with an unknown role: all refuse; a CARRIED line with an unknown role (filtered to ROLES) plus carried= the real four: open (harmless). Old SIGN lines without carried= still parse (T0 open).

S2 (bench/__pycache__): NOT FIXED. Rev5 adds only a comment at bench_state L210; behaviour is unchanged. Uncommitted non-.pyc files, nested dirs and symlinks in __pycache__ were already refused (re-tested: refuse), and a .pyc there is harmless for gated runs (runq.sh sets PYTHONPYCACHEPREFIX for the child, so bench/__pycache__ is never read; and a sourceless .pyc in __pycache__ is never imported). But my rev4 case A6 still OPENS: a .py committed into bench/__pycache__ with git add -f, imported as a namespace package by a USES file, changed after the code sign. Fix (should, as before): treat any tracked bench/__pycache__/ path that is not *.pyc as a subdirectory file (bind the whole tree) or refuse it. It needs a deliberate git add -f plus a signed import, the class the docstring puts out of scope, so it does not block install.

Regression (regress_rev5.py, installed rev4 vs rev5 on all 100 RUN labels at HEAD bc7c819, real SCRATCH read-only): 93/100 identical. The 7 that differ are every label of D1 (d1_repro, d1_scale, d1_ehat), D4 (d4_repro_ce, d4_onestep_ce) and D6 (d6_replay_ce_s5, d6_onestep_ce_s5): each active note has a CARRIED line (D1 L102 roles=closed,knowledge; D4 L70 roles=closed,knowledge; D6 L112 roles=knowledge,closed) and no later active SIGN with carried=, so under rev5 the closed and knowledge SIGNs on the older md5s stop counting. Not only D6: D1 and D4 need the same re-sign. Nothing opens at HEAD under either revision at the time of the test (plan order, SCORED/RUNS rows), so no queued run changes status except through these 7.

QUOTE: bs_optimizer/bench/gate_check.py | # rev4: the roles carried = those of CARRIED lines (current md5) followed by an active SIGN on the current md5

CODE: PASS
S1 fixed; S2 still open as a should (fix above); no regression beyond the intended CARRIED change.
Install prerequisites: install only between runs (D1, D4, D6 are running under rev4). Before the install commit the active master re-signs, in D1_active.md, D4_active.md and D6_active.md, every active row it signs on the current md5 (R-H00 with its runs=, ROW, CONSOLIDATED) AFTER the CARRIED line, adding carried=<exactly the CARRIED line's roles> (D1 and D4: carried=closed,knowledge; D6: carried=closed,knowledge), with nothing else changed; otherwise every D1/D4/D6 label is refused after install. Then commit bench/gate_check.py 71e82c6a and node/note_lint.py f67becfc together; gate_check.py is machinery (runq.sh and runner_v4.sh same_as_head), so commit before any lane starts. Code signs need no re-sign: the bench tree moves only by gate_check.py, which is machinery, not in any USES.

## Gate v6 rev6 code audit (HEAD-only reads, sign.py, latest-line rules, plan stop-scan filter) — code_auditor:cam (fork), 2026-11-30
RULES_AT: 1919c28 HEAD: 8061848 FRAME_DIFF: read
Scope: staged $SCRATCH/hn_logs/held/gate_v6/rev6/ on rev5: bench/gate_check.py 628897b37f3e816570b42c1dfbcb3db0, node/sign.py 43b256f998fff309df4abfbf2fe9a5b3 (new), node/note_lint.py 407c6b48f626aadee5b7b9737210cb75; MD5SUMS verified; the rev5->rev6 diffs, sign.py and TRACE.md read in full. Brief on the coordinator's term-2 queue, relayed by am4; the coordinator's note on (d): the filter must match exactly the gate/runq echo lines and never swallow a run's own output. Frame read since 1919c28 (CHARTER appendix and SWARM_SETUP §0c additions); none changes what the gate must enforce here. Tests in $SCRATCH/hn_logs/held/gate_v6/code_audit/rev6/ (README there), scratch clones A (HEAD 46a3db0) and M (3bf22b5, the rev5 attack base), deleted after.

(a) HEAD-only reads: PASS. Notes, the contract's text and md5, RUNS.md, AUDITORS.json, the rubric and quoted files come from `git show HEAD:` (head_read/head_md5); machinery (committed()), the whole bench (bench_state), the contract working copy (committed(contract), the wrapper pins it) and EXTERNAL.json are still checked live. Tests (attacks_rev6.out): a1 an uncommitted `CODE: FAIL` appended to the code note is ignored (opens; HEAD is the record); a2 an uncommitted edit of a used bench file refuses; a3 an uncommitted contract edit refuses; a4 an uncommitted AUDITORS.json edit is ignored; a5 a note deleted in the working tree but committed reads from HEAD; a6 a committed bench edit refuses (tree moved). Nothing that runs is read from HEAD in place of the working tree.

(b) sign.py: PASS as a formatter. Refuses (sign_tests.out B1–B9): a rule not keyed for the role, a lower-case or missing verdict, non-rubric items, a quote not found at HEAD, CARRIED from a non-active role or listing active, the AUTHOR as signer, a gate id outside [A-Za-z0-9_-], a quote path outside the repo (git show refuses). --append writes only <ID>_<role>.md, appends (no earlier line removed: B13), never commits. It is not an authenticator: B10 it formats a SIGN with another role's signer id, B11 a verdict the rule does not accept (PASS for R-H0a), B12 a quote outside the role's quote set; the gate still decides all three (AUDITORS/ROSTER, NOTE_REQ, ALLOWED_Q). Shoulds: SB1 warn (not refuse) on those three so a fork sees the gate's verdict before committing; SB2 the append is not locked (two forks appending to one note at once could interleave): flock the note; SB3 SIGN_GATE/SIGN_REPO env overrides load and run any file: accept them only under a test flag.

(c) Latest lines: PASS. c1 two signers across rules of one role (closed R-H0c by c4, ROW by cm) still refuses ("signed by more than one name"); c2 a malformed ROW FAIL followed by a later valid ROW PASS opens with a warning (the later line binds, as intended); c3 a valid ROW followed by a later malformed FAIL still refuses (not superseded); c4 a malformed SIGN for another gate followed by a valid SIGN of this gate opens (the malformed line binds nothing); c5 a stale QUOTE of file X with a later QUOTE of a different file still refuses (supersession is per file); c6 a stale QUOTE of X superseded by a later valid QUOTE of X opens. Reordering lines in a committed edit stays in the docstring's out-of-scope class (deliberate forgery).

(d) Plan stop-scan filter run_output(): FAIL (must-fix 1). Prefixes dropped anywhere in the log: 'GATE OK ', 'GATE EXEMPT', '  warn: ', 'runq: ', and a 'GATE REFUSED' line with the '  - ' lines directly under it (the block ends at the first other line, so the refused-block end is exact: attacks d "own after REFUSED" sees a later '  - nan'). Real logs: all 369 node/*.log files scanned; 142 stop-marker lines, 135 dropped, and every dropped line sits in the leading gate/runq header (before the run's first own line; the runner's 'node lane ...' line allowed) — 0 dropped lines after a run's own output began. But the filter is global, so a run's own line that starts with one of the prefixes is swallowed with its stop marker: attacks d "own warn nan" (`  warn: loss nan at step 11` after the run's output) → no stop; "own runq: INVESTIGATE" → no stop; "own GATE OK prefix" (`GATE OK but loss nan`) → no stop. No bench or node script prints such a line today (grep: only runq.sh L39/L108 print 'runq:'), and a Python warning ('file:line: XWarning: ...') is not matched, but the stop scan fails open for any future run line of that shape. Fix: drop gate/runq lines only in the leading header (lines before the first line that is neither a machine line nor the runner's 'node lane ' line), plus a GATE REFUSED block wherever it occurs; this keeps the d3_states case (the WARN lines are in the header) and matches all 369 real logs.

(e) note_lint: PASS. Signer ids from AUDITORS.json are normalised with the gate's signer() on both sides (fixes the tmB vs tmb false refusal); items still checked against the rubric with the gate's range rule; it reads the working tree on purpose (pre-commit check).

S2 (my rev5 should, __pycache__): NOT fixed in rev6 (no change to bench_state). attacks S2-A6: a committed bench/__pycache__/helper7.py imported as a namespace package and changed after the sign still OPENS. Still a should (needs a deliberate `git add -f`); fix as before: exempt only *.pyc under bench/__pycache__.

Regressions: rev5 attack suite on rev6: S1 15/15 as wanted; S2 cases as in rev5. 106 RUN labels at HEAD 46a3db0 (regress_rev6.out/.json): rev5 == rev6 on 106/106; rev4 vs rev6 differ on 13. Installed rev4 OPENS d1_repro, d3_repro, d3_states, d3_onestep and p7i2_solve_k500; rev5 and rev6 open none of them: every one of the 13 changes is an earlier-version SIGN (closed and/or knowledge) whose CARRIED line has no matching carried= in a later active SIGN (rev5's rule), in D1, D3, D4, D6, P7i2 and S5COMMON.

QUOTE: bs_optimizer/bench/gate_check.py | """None if path is a plain repo-relative path with no '..', no symlink anywhere on it; else the reason."""
CODE: FAIL
Required fix before install: 1. run_output(): drop the gate/runq prefixes only in the log's leading header (and GATE REFUSED blocks), not anywhere in the run's own output; add the three swallow cases above as tests. Shoulds: S2 (__pycache__ *.pyc only), SB1–SB3 (sign.py).
Install prerequisites (unchanged from rev5, wider than am4's prepared set): between runs, the active master re-signs with carried= every active note whose CARRIED lines carry another role — D1, D3, D4, D6, P7i2 and S5COMMON on today's HEAD (am4's prepared rev5 re-signs cover D1, D6 and optionally D4 only); otherwise rev5/rev6 refuse d1_repro and p7i2_solve_k500, which open under rev4 now. Commit gate_check.py, node/note_lint.py and node/sign.py together. sign.py and note_lint.py are helpers, not gate machinery: they need not be in MACHINERY/same_as_head, since the gate re-checks every line they write.
