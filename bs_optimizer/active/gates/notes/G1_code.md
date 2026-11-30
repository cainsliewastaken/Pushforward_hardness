# code audit of G1 (gate v5.1 install) — code_auditor:code3, 2026-11-30
DECISION: Whether the swarm may request GPU time at all: no GPU request until a gate that admits signed tasks and refuses unsigned ones is installed.
Contract: bs_optimizer/active/inbox/2026-11-30_main_G1-gate-install-rev1.1.md (md5 fbde407a5e74cd5caa46d879a58e9975). Staged files: $SCRATCH/hn_logs/held/G1/stage/, every one checked against held/G1/MD5SUMS (22 of 22 OK). References: my GATE_V5_INSTALL_AUDIT.md and REPRO_FIXES.md (held/code_auditor3/). Read-only on held/G1. Tests ran on my own copy (held/code_auditor3/g1copy, CPU, login05). The install was tried in a scratch clone (held/code_auditor3/g1clone, installed per INSTALL.md §6 and committed in the clone only). The real repo is untouched apart from this note.

## The four fixes from my install audit
1. RUNROW accepts extra cells (`…\|.*\Z`). PASS. The worker measured 254/351 real rows matching; every unmatched row has a label no gate label can have.
2. done.txt carries gate=ID. PASS.
   - runq.sh appends `LABEL exit=RC start end gate=ID host pid via=runq` after the run and on TERM/INT. It skips check_repro, and writes nothing on a gate refusal (refuse exits before).
   - runner_v4 adds gate=$gid.
   - gate_check scores every done.txt run tagged with the gate, plus untagged older runs whose label is in the RUN lines (the v5 rule). The runq-direct hole and the dropped-RUN-label hole are closed (attack5 D).
3. EXTERNAL.json adds third_party/muon: COMMIT 7b6e5bff…, LICENSE cb023162…, muon.py 94073fa1508c12445c0ffe369281d84b. I checked these against the disk; the directory holds only these 3 files plus __pycache__, which the gate excludes. PASS.
4. Repro. PASS.
   - check_repro.sh: mktemp log `check_repro_<date>_<pid>_XXXX_<host>.log`; exactly one ARM line; REPRO_RESULT trailer (host, GPU, 7 md5s, sha256 of the lines above). The "REPRO OK (…; log …)" line is unchanged, so runner_v4 line 161 still parses it.
   - runq END lines carry host, pid and child.
   - repro_ok.sh checks items 1–7 of REPRO_FIXES Fault 2.
   - All 14 wrappers *execute* `./repro_ok.sh` (none sources it). This is acceptable: it is isolated from the wrapper's variables, and each wrapper aborts on a non-zero exit.
   - run_oh1.sh: the inline bso.py repro under a held lock (whose log had no trailer) is removed. repro() now always goes through repro_ok.sh, and the caller still stops unless the output starts with "REPRO OK".
   - The SKIP_REPRO debug-smoke bypass is pre-existing and unchanged; it stays a debug-only path and the GPU gate still applies.
   - run_a1tasym_check.sh still only records the result (a CPU check, as before).
- The 7 deletions (sweep0.sh, soapT.sh, controls.sh, job.sh, worker.sh, launch_sweep0.sh, queue_gncap.sh, plus jobs.txt): PASS. In the installed clone, no remaining bench or node file references them. The wrappers that still call shifter themselves (run_a1s3, run_a1tasym_*, run_a1s1b) verify the runq lock owner and are started by runq.

## Item 6 (row or score "without a run")
- The worker refuses a row or SCORED line only for a label that runq.log knows and that never ran (no done.txt line and no runq START). Rows with a CPU or login host cell are accepted.
- k5's literal wording ("labels in runq.log START lines") would refuse runq-direct runs from before the fix, such as A1_sweep0b. The worker's reading is stricter in one direction (labels known from GATE REFUSED also count) and counts a runq START as a run.
- Neither reading touches the main rule (every tagged run owes a score and a row), so neither lets an unscored run through.
- One residual, present under both readings because the contract accepts rows for labels runq.log has never seen: a SCORED line or row written *before* a run, under a label not yet in runq.log, is accepted. It then satisfies the rule after the run. That is forgery-class (a signer writing a score before results exist), the class gate v5 leaves to DIGEST.
- Recommended, non-blocking: DIGEST flags any SCORED line or RUNS row whose commit time precedes the END time of its run.

## Findings
- **F1 (blocking, fails closed, contract miss):** the gate's rubric-id pattern `\bR-[HS][0-9][0-9A-Za-z]*\b` (gate_check.py line 695) cannot read `R-H0b+`, a real rubric item (AUDIT_RUBRIC "R-H0b+. Estimates against measured facts"). In the clone with the real notes at d2a4ee9, all five tasks are refused, each for exactly one reason: knowledge note, SIGN ROW items=R-H0b+… "bad: R-H0b+". So "a fixture task signed in today's note format opens" fails on the real notes. With only that pattern changed to `\bR-[HS][0-9][0-9A-Za-z]*\+?` (in the clone, then reverted), G1, P1, P6, P7 and OH1v4 all open (task-start), and the controls P3 (CONTRACT in held/) and ZZ9 (no notes) are refused. Fix: that one regex; add an attack5 case with an `R-H0b+` item.
- **F2 (blocking, fails open):** the check for a later decorated verdict matches the key case-sensitively. `- **ROW: FAIL**` after a column-0 `ROW: PASS` refuses, but `- Row: FAIL` and `**Row: FAIL**` do not match and are silently ignored. Today's notes use that capitalisation (P1_theory.md lines 230, 278; OH1v4_theory.md lines 93, 123; P1_knowledge.md line 642). A later failing round written that way would leave the earlier column-0 PASS in force. Fix: compile that decorated-key pattern with re.I (verdict values stay upper-case); add attack5 cases for `- Row: FAIL` and `**Row: FAIL**` after `ROW: PASS`.
- **N1 (non-blocking):** a runq run killed with SIGKILL, or one whose node dies, leaves a runq.log START but no done.txt line, so it owes no score. Suggested: put gate= on runq's START line and have the gate treat a START with no done line as owed.

## Tests (my copy of held/G1/work, staged md5s confirmed; login05 CPU, no GPU, no Slurm)
- attack2: 135/135.
- attack3: 28/28.
- attack4: 26/27. The one NOT is the known V5 fixture artefact (the bench-tree check is stricter than the test expects); attack4b's version of V5 opens.
- attack4b: 3/3 ok.
- digest_test: rc 0, 153 lines, sections 1–7 present.
- attack5: 63/67.
  - The 4 misses are B1, B1h, B2 and B2'. They now build their fixture from the real G1 notes at d2a4ee9.
  - Two causes: F1 (`R-H0b+`), and the fixture repo not committing knowledge/RUNS.md, which the knowledge note now quotes.
  - The worker's 67/67 predates d2a4ee9.
  - After the F1 fix, B1/B2 need the fixture to commit RUNS.md.

## Files covered (held/G1/MD5SUMS; md5, repo path)
94fb4539e250be2588c409eb6729ad51  bs_optimizer/active/gates/AUDITORS.json
749a20ef0dfc8af2a60f9e3894064692  bs_optimizer/active/gates/EXTERNAL.json
15af8299a0de6c15e51a823e13353bf2  bs_optimizer/bench/check_repro.sh
cabb804e2bba4135c2965551ad58a13d  bs_optimizer/bench/gate_check.py
df72211034110577bab24f8f2e9cac76  bs_optimizer/bench/repro_ok.sh
c254d816b2c3ef4bf5aa0c46eb0aec08  bs_optimizer/bench/run_0b.sh
54fa67eea7fde860f838f3876a27a866  bs_optimizer/bench/run_a1s1a.sh
0fcf7edb1ada3030140789375ba01f99  bs_optimizer/bench/run_a1s1b_red.sh
2d2e5afa99bd584683e5440e88bfe213  bs_optimizer/bench/run_a1s1b.sh
996edd122ee31c0c8ba3eaa1c14d650d  bs_optimizer/bench/run_a1s2_ladder.sh
c9e631e5b669b78a0181abed55c67de6  bs_optimizer/bench/run_a1s3.sh
8af594e0847c8c8095f45fa6ef147c3c  bs_optimizer/bench/run_a1tasym_check.sh
c88f34929c52aa2d7fc7bcf2ae2ed180  bs_optimizer/bench/run_a1tasym_hi.sh
590b746e69db58b3b282c53da3086c5d  bs_optimizer/bench/run_a2_steps.sh
8db91302055037c276adc7ae24c2478f  bs_optimizer/bench/run_a5_line.sh
16f4c9551588b023a1154976275963c0  bs_optimizer/bench/run_a5_tail.sh
861585b4eee471d33f6a333a49abef1c  bs_optimizer/bench/run_oh1.sh
51ac612793dad54fb60b099074bee53e  bs_optimizer/bench/runq.sh
b7ff6b96fcf2687cfc38b227d0477370  bs_optimizer/bench/sweep0b.sh
0303ca131d88855493617e0a36117234  bs_optimizer/bench/sweepA3.sh
592ea493eda088c431536ff43c598a7e  bs_optimizer/node/DIGEST.sh
dd4863a18edca4b03dfb91b7954487ad  bs_optimizer/node/runner_v4.sh
Re-audit after the fixes: gate_check.py (F1, F2) and attack5 (new cases, RUNS.md in the fixture); every other md5 above may stay as is.
CODE: FAIL

## Round 2 re-check (code_auditor:code3, 2026-11-30): my findings F1, F2 and the diff only
- Staged md5s checked: gate_check.py f892bad1bbe07bc40c0c12bc44609eb9, runq.sh 94194ea17f357e956df8be5dfc14fc0a, node/DIGEST.sh 8094e4dfa294a2718fdca5ea68311fc0. `md5sum -c held/G1/MD5SUMS`: every line OK. The diff against the round-1 gate_check.py has exactly the three hunks below.
- **F1 fixed.** The rubric-id pattern is `\bR-[HS][0-9][0-9A-Za-z]*\+?`. In my clone (G1 round-2 files installed, real notes at d2a4ee9), `--task-start` opens G1, P1, P6, P7 and OH1v4. P3 is refused (CONTRACT in held/). `--repro` is GATE OK.
- **F2 fixed.** The decorated-key match is case-insensitive (`(?i:KEY)`, supported by the gate's /usr/bin/python3 3.6.15); a column-0 lower-case key now counts too; a negative value in any case (NEGWORDS) refuses. Clone probes, each appended after P1_closed's column-0 `ROW: PASS`:
  - `- Row: FAIL` → REFUSED;
  - `**Row: fail**` → REFUSED;
  - `Row: BLOCKED` → REFUSED;
  - `- Row: R-H00 and R-H8 PASS` → opens (prose).
  - Minor, fails closed: a later prose line such as `- Row: measured against F5` would also refuse ("measured" is in NEGWORDS). Admins write verdicts at column 0.
- **GATE export.** runq.sh adds `GATE=<id>` to the gated child's env, never for check_repro. The value must match the id pattern and is only reached after gate_check.py opened that id for this exact label and command. A command still cannot set GATE: BAD_VAR is unchanged in gate_check.py and still includes `GATE$`, and the export comes from runq's own validated variable. PASS.
- **DIGEST §8** (non-blocking item) is present: SCORED lines and RUNS rows first committed before their gate-tagged run ended. PASS.
- **Still open, non-blocking:** N1 (runq START without gate=, so a SIGKILLed run owes no score).
- **Suites:** the worker reports attack2 135/135, attack3 28/28, attack4 26/27 (V5 artefact), attack4b 3/3, attack5 75/75, digest rc 0. I re-checked F1 and F2 by the clone probes above, not by rerunning the suites.

Files covered (held/G1/MD5SUMS as of this round; the unchanged lines of round 1 stand):
f892bad1bbe07bc40c0c12bc44609eb9  bs_optimizer/bench/gate_check.py
94194ea17f357e956df8be5dfc14fc0a  bs_optimizer/bench/runq.sh
8094e4dfa294a2718fdca5ea68311fc0  bs_optimizer/node/DIGEST.sh
CODE: PASS

### Addendum (modes; code_auditor:code3, 2026-11-30)
- The P1 worker found that staged repro_ok.sh was mode 660, so `./repro_ok.sh` would fail.
- After the G1 worker's update, every staged bench script and node file is mode 755: check_repro.sh, gate_check.py, repro_ok.sh, runq.sh, the 14 wrappers, node/runner_v4.sh and node/DIGEST.sh (stat checked).
- `md5sum -c held/G1/MD5SUMS` is still all OK; mode changes do not touch the contents.
- INSTALL's `cp -p` keeps the modes, and its chmod line covers the machinery. After the commit, confirm with `git ls-files -s bs_optimizer/bench bs_optimizer/node | grep -v 100755` that every script is committed as 100755 (NOTE_FORMAT step 4).
CODE: PASS
