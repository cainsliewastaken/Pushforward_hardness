# DEBTROUTE — code audit (MACHINERY review before install): node/debt_check.py, theory-route block

Auditor: code_auditor:cam (fork of the calibrated code expert), 2026-11-30, dispatched by the code master (COORD term 2).
RULES_AT: 1919c28 HEAD: b5bc753 FRAME_DIFF: read
(Frame diff 1919c28..b5bc753: CHARTER appendix and SWARM_SETUP §0c additions. All of them were read before this audit. None changes the code row. The relevant text is CHARTER L421 "Mechanical lines by script", L427 "Every open why gets a test at once", L435 "Self-dependent estimates", and SWARM_SETUP §0c "A miss is routed by the theory admin".)
Note: the real HEAD moved to ec70af2 during this audit (tm5's triage commit routes these labels). All counts below are at b5bc753, as briefed.

Scope: staged `$SCRATCH/hn_logs/held/machinery/debt_theory_route/debt_check.py`, md5 eda0b32ade15c36022726ff685781a44, compared with `debt_check.py.orig`, md5 51b8b7731d3fa278a5e8412941b9a4c4. The .orig is byte-identical to the installed `bs_optimizer/node/debt_check.py` (diff empty, same md5).

## (1) md5s, diff, ruling
- Both md5s are as briefed. The diff is one inserted block, staged L130–L139, placed before the WHY-OPEN section (staged L140ff). Nothing else changed.
- The block:
  - concatenates every `active/gates/notes/*_theory.md` (L133–L135);
  - for each label in `re.findall(r"^SCORED: (\S+) \|[^\n]*\|\s*missed\b", _notes_txt)` over ALL notes (L136), requires `^(WHY-OPEN|MISS-ROUTED): <label> \|` in the theory text (L137);
  - otherwise appends `("theory", "missed prediction … has no theory-admin WHY-OPEN or MISS-ROUTED line")` (L138).
- The owner's ruling (audit_calibration/LOG.md at 2a10fdf, L77): "key settled by the owner | PS12 | owner: "B" (the PASS key is stale under the WHY-OPEN rule; BLOCK, with R-H2b + WHY-OPEN/TEST owed by the theory admin, then the active admin's contract)".
- CHARTER L421 (Mechanical lines by script): node scripts write "SCORED … missed + MISS-ROUTED lines only for runs that never produced a result"; "Every such line starts its last cell with "auto:""; "Diagnosis of a miss … stay[s] with the theory admin".
- CHARTER L427: the WHY-OPEN line is defined as "`WHY-OPEN: <label> | <leading per-step cause> | TEST: <active/inbox file>`".

## (2) Does the block implement the ruling exactly?
- **How "from the theory admin" is established.** Only by file path: a line counts if it sits in a `*_theory.md` note (L134). There is no signer or role check, and WHY-OPEN/MISS-ROUTED lines carry no signer to check. So a line pasted into a theory note by another role would count. That is acceptable only because each role writes only its own notes (SWARM_SETUP §2: "one per role and task"). This is a known limit, not a defect. It should be stated in the block's comment.
- **Auto lines.** `score_aborted.py` writes `MISS-ROUTED: <label> | auto: score_aborted.py; no task: …` into `<ID>_theory.md` (score_aborted.py L12, L51, L66). Those lines satisfy the block. That matches CHARTER L421: for runs that produced no result, the owner lets a script write the routing line.
- **MUST 1: missed labels are not identified as the gate identifies them.**
  - The gate reads `SCOREDLINE = re.compile(r"SCORED[ \t]*:[ \t]*([A-Za-z0-9][A-Za-z0-9_.-]*)[^|\n]*\|(.*)\Z")` (bench/gate_check.py L503; node/mech_common.py L26). The label is the first word, any qualifier may follow before the first `|`, and the verdict is a whole cell `\|[ \t]*(held|missed)[ \t]*(?:\||\Z)`.
  - L136 instead requires `SCORED: <label> |` with exactly one space and no qualifier, and matches any cell that merely starts with the word "missed".
  - Result at b5bc753: the gate counts 63 missed labels; L136 finds 59. These 4 are missed for the gate, are invisible to the new block (and to the coordinator check at L124), and have no theory WHY-OPEN/MISS-ROUTED line:
    - **OH1_T6** (OH1r3_theory.md L114, "SCORED: OH1_T6 (printed chi) | … | missed");
    - **OH1r3_s1** (OH1r3_theory.md L133, "(arm 2 − arm 1)");
    - **P3** (P3_theory.md L150–L152, "SCORED: P3 derivation | …");
    - **a1s3** (P2_theory.md L118, L121, L122).
  - Fix: parse with SCOREDLINE (import mech_common or copy the regex) and the gate's whole-cell rule.
- **Decorated lines.** Column-0 parsing of WHY-OPEN/MISS-ROUTED (L137, re.M with `^`) is like the gate's key lines. Decorated or indented prose (e.g. "- R-H7 … MISS-ROUTED FL20") correctly does not count.
- **Labels with dots or dashes.** They are safe (re.escape at L137).
- **No false positives on "held" lines.** None at b5bc753: every label L136 calls missed is also missed for the gate.
- **Missed, then a later line says held.** 6 labels have a missed line followed by a later held line for the same label (OH1r3_diag_a9_s5, OH1r3_s1_a7_s5, OH1r3_s1_a8_s5, d6_replay_ce_s5, msegap_A_s5, s5c_replay_ce_s5).
  - The block flags a label with any missed line; the gate's run check uses the last line.
  - For the ruling ("every missed SCORED label needs …") flagging any missed line is the right reading: a miss stays a miss. The three aborted-run labels are already routed (auto MISS-ROUTED); the OH1r3 ones are in the 27.
  - Keep this behaviour and state it in the comment.
- **MUST 2: a WHY-OPEN without a TEST is accepted.**
  - The comment (L131) says `"WHY-OPEN: <label> |" (with its TEST)`, but L137 accepts a bare `WHY-OPEN: <label> |`.
  - The ruling asks for "WHY-OPEN/TEST", and CHARTER L427 defines the WHY-OPEN line with `| TEST: <active/inbox file>`.
  - Fix: count a WHY-OPEN as routing only when its own line carries `| TEST: <path>` and that file exists. Otherwise emit a theory debt line "WHY-OPEN <label> has no TEST file" (see (4)).

## (3) Execution, read-only, in a scratch clone
- Setup: `git clone --shared` of the repo at b5bc753 into `$SCRATCH/hn_logs/held/masters/experts/code/forks/debtroute/clone`. Both versions were copied into the clone's `node/` with only the REPO line pointed at the clone, then run with `python3 -I`. Both exited 0. The real repo, notes and node files were not written.
- **New-block lines: 27, not 29.** My independent parse of the clone's notes gives the same 27:
  - OH1_v3_rev3_pi1_vs_const
  - OH1r3_diag_a9_s5
  - OH1r3_s1_a1_s5, OH1r3_s1_a1_s5_r2, OH1r3_s1_a1_s6, OH1r3_s1_a1_s7
  - OH1r3_s1_a2_s5, OH1r3_s1_a2_s5_r2, OH1r3_s1_a2_s6, OH1r3_s1_a2_s7
  - OH1r3_s1_a7_s5, OH1r3_s1_a8_s5
  - P1_rough, P1_rough_choice
  - oh1v4_ce_a1_s5_Neff, oh1v4_ce_a1_s5_T, oh1v4_ce_paired_s5, oh1v4_ce_paired_s6
  - oh1v4mse_T6_a2, oh1v4mse_T6_a3
  - oh1v4mse_a2_s5, oh1v4mse_a2_s6
  - p7_item2, p7_item3_dec1_150, p7_item3_shape
  - p7i2_solve_k500
  - p7r5_item2
- **Matches tm5's triage.** Commit ec70af2 routes exactly these 27 labels (23 MISS-ROUTED and 4 WHY-OPEN+TEST), although its message says "29".
- **The 4 labels of MUST 1** (OH1_T6, OH1r3_s1, P3, a1s3) are the only further gate-counted misses without routing. With MUST 1 applied, the count at b5bc753 is 31.
- **Installed version.** It reports none of the 27 (the regression is intended).
- **Other output differences:** bestgain_replay_ce has no SCORED line, no RUNS.md row, and no runs_rows line. That is timing, not the diff: done.txt L208 shows the run ended 21:16:39 PST, between the two script runs (the old one took 4 min 29 s). Nothing else differs.

## (4) TEST-line format. Ruling: fix the format in node/FORMAT.md; do not accept the two-line form as routing
- tm5's lines have two forms, neither matching CHARTER L427:
  - P6_theory.md (06c8c5f): `WHY-OPEN: P6_aux_ce | Tb rev 2.2 (active/inbox/…rev2.2.md, …) | <why>` and, on a separate line, `TEST: P6_aux_ce | read Tb's tb_ce output …`;
  - the same shape in ec70af2 (OH1v4MSE_theory.md L225–L226, P7i2_theory.md L428–L429).
- The existing TEST-file check (staged L143) needs `| TEST: <file>` on the WHY-OPEN line, so it skips these lines. No file check runs on them.
- CHARTER L427 is the owner-approved one-line form. A separate `TEST: <label> | <text>` line has free text where the rule needs a file. It also does not bind unambiguously when a label has several WHY-OPEN lines (p7i2_solve_k500 and p7i2_solve_k500_side are distinct labels today, but nothing enforces one WHY-OPEN per label).
- So:
  - FORMAT.md gets the canonical line `WHY-OPEN: <label> | <leading per-step cause> | TEST: <repo-relative active/inbox file>`;
  - an optional following `TEST-READ: <label> | <what to read>` detail line is allowed, as prose for the reader, never counted;
  - debt_check counts routing only from the one-line form with an existing file (MUST 2);
  - tm5's 6 lines (P6_aux_ce, P6_aux_mse; oh1v4mse_a2_s5, oh1v4mse_a2_s6, p7i2_solve_k500, p7r5_item2) are rewritten to the one-line form. That is a wording fix by the theory admin: the task file goes into the TEST cell and the cause into the middle cell.

## (5) Read-only tooling
- The script only reads files. `open()` is used for reading only.
- Its subprocesses are `git log`/`git blame` (read), `squeue` (read), and `runs_rows.py`, `score_aborted.py` and `auditlog_sync.py` without `--apply` (dry runs that print).
- No writes, commits or network. Exit is always 0; findings go only to stdout (`DEBT …`, `DEBT NONE|FOUND`). Confirmed for both versions.
- Wall time on the $SCRATCH clone was ~4.5 min (dominated by sys time in the subprocesses and git on the shared FS). It is seconds on the home repo. CPU only, run on login05.

QUOTE: bs_optimizer/bench/gate_check.py | SCOREDLINE = re.compile(r"SCORED[ \t]*:[ \t]*([A-Za-z0-9][A-Za-z0-9_.-]*)[^|\n]*\|(.*)\Z")

Musts:
1. Identify missed labels exactly as the gate does: SCOREDLINE (gate_check.py L503 / mech_common.SCOREDLINE) plus the whole-cell `| missed |` rule. At b5bc753 this adds OH1_T6, OH1r3_s1, P3 and a1s3 (31 in all). Apply the same parse to the coordinator check at L124.
2. A WHY-OPEN counts only in CHARTER L427's one-line form with `| TEST: <file>`, and the file must exist. A WHY-OPEN without it gives a theory debt line. Write the canonical form into node/FORMAT.md (see (4)), and state in the block's comment that "from the theory admin" is established by file path only, and that auto MISS-ROUTED lines for no-result runs count (CHARTER L421).
3. After the fix, rerun both versions in a clone and attach the diff of outputs, showing only the intended theory lines.

CODE: FAIL

## r2 delta review — 2026-11-30 (code_auditor:cam expert fork; brief COORD term 2, HEAD 12faefa)
RULES_AT: 1919c28 HEAD: 12faefa FRAME_DIFF: read
Scope: staged $SCRATCH/hn_logs/held/machinery/debt_theory_route/debt_check.py md5 36aac1ca2fec7673f61d3f32ba19d42b against debt_check.py.orig md5 51b8b7731d3fa278a5e8412941b9a4c4 (= installed bs_optimizer/node/debt_check.py, verified). Rule: SWARM_SETUP L51 "The theory admin routes every miss" (01df7ea) and CHARTER L427 (one-line WHY-OPEN with TEST).
Frame diff 1919c28..HEAD: CHARTER (+40) and SWARM_SETUP (+37/−2) read; only SWARM_SETUP L51 bears on this audit.

### (a) md5s and diff
- Both md5s verified. The diff against .orig is one new block, staged L130–L158. The coordinator block (L113–L128) and the WHY-OPEN TEST-file block (L160 on) are unchanged.
- Against r1 (eda0b32a):
  - the r1 block is replaced;
  - SCOREDLINE is imported from node/mech_common.py (L136–L137);
  - only *_theory.md notes are parsed (L141);
  - the last counting line per label decides missed (L146, L151);
  - routing counts only MISS-ROUTED or the one-line WHY-OPEN … | TEST: <file> with an existing file (L154–L157).

### (b) Parse against the gate
- **Pattern.** mech_common.py L26 SCOREDLINE is byte-identical to bench/gate_check.py L503. The label is the first word, normalised the same way.
- **Cells.** The held/missed whole-cell test at staged L145 and L151 is the gate's (gate_check.py L796).
- **Notes read.** The gate reads SCORED lines only from the task's own `_theory.md` (gate_check.py L794, texts["theory"]). At 12faefa no counting SCORED line sits in a non-theory note (0 found), and no label appears in two theory notes. Reading `*_theory.md` only is therefore consistent with the gate.
- **FAIL: last line wins.** The gate's `scored[label] = l` (gate_check.py L797) keeps the last line only to answer "is this run scored": a held line and a missed line both satisfy it. The gate has no "missed" rule, so last-line-wins is not the gate's rule for misses.
  - Because the label is the first word, several distinct predictions can share one label. P3_theory.md L147–L153 holds seven "SCORED: P3 derivation | …" lines, H H H M M M H.
  - L150 (item 3 second dropped term), L151 (item-1 Gaussian table) and L152 (T ≳ 130) are three distinct missed predictions. L153 ("t3: pooling forced; item 3 | held") is another prediction, not a re-score of them.
  - P3 has no MISS-ROUTED or WHY-OPEN line in any theory note. r2 drops it, so a real unrouted miss goes unreported.
  - SWARM_SETUP L51: "Every `SCORED: … | missed` label needs … either `WHY-OPEN` with its TEST or `MISS-ROUTED`". A label with any missed counting line needs routing. That is r1's "a miss stays a miss", which r1 said to keep.
  - The other 6 missed-then-held labels (OH1r3_diag_a9_s5, OH1r3_s1_a7_s5, OH1r3_s1_a8_s5, d6_replay_ce_s5, msegap_A_s5, s5c_replay_ce_s5) are all routed, so P3 is the only difference.

### (c) Routing-line rule
- **MISS-ROUTED** (staged L154): counted when it is column-0 in any *_theory.md. "By the theory admin" is established by file path only.
  - A coordinator or other-role MISS-ROUTED line written into a _theory.md note would count. Example of such text in a theory note today: "MISS-ROUTED: msegap_A_s5 | no task: launch error, logged as coordinator failure FL19".
  - Auto lines for runs with no result are allowed by CHARTER L423. Notes carry no per-line signer, so this residual is stated, not a must.
- **WHY-OPEN** (staged L156): `^WHY-OPEN: <label> \|[^\n]*\|\s*TEST:\s*(\S+)`.
  - `\s*` matches newlines, so a WHY-OPEN line ending in "|" followed by a separate "TEST: <path>" line would count. That contradicts the block's own comment ("a separate TEST line never counts", L135) and SWARM_SETUP L51/CHARTER L427.
  - No current note does this; the P6_aux and p7 two-line forms do not end in "|", and are correctly flagged.
  - Must: use `[ \t]*`.
- **TEST path** (staged L147–L149): resolved from the repo root, or taken as-is if absolute, with no realpath check.
  - Any existing file discharges the debt, e.g. `TEST: bs_optimizer/CHARTER.md`, `/etc/hosts` or `../x`. CHARTER L427 says `TEST: <active/inbox file>`.
  - Read-only, so this is not a safety risk, but it is a rule hole.
  - Must: accept only a path whose realpath lies under <repo>/bs_optimizer/active/inbox/. That includes inbox/merged/, and every current TEST is under bs_optimizer/active/inbox/.
- **R-H2b diagnosis.** debt_check does not check it, which is consistent with §0c. L51's "debt_check flags missing lines" is applied to the lines with a defined format: WHY-OPEN with TEST, and MISS-ROUTED. The diagnosis has no line format and stays with the theory/closed audit. The block comment should say so (should, not must).
- **Search scope.** WHY-OPEN and MISS-ROUTED are searched across all theory notes, not "its task's _theory.md note". Labels are unique across notes today, so this is harmless (should).

### (d) Execution, read-only
- Setup: `git clone --shared` at 12faefa into $SCRATCH/hn_logs/held/masters/experts/code/forks/debtroute2/clone. Both versions were run with only the REPO line repointed, `python3 -I`, on CPU on login05, 4 min 43 s each on the scratch FS.
- Both exited 0 with "DEBT FOUND (coordinator, theory)". The real repo, notes and node files were not written.
- My own parse of the committed theory notes gives 143 labels and 56 missed by the last line (63 labels with any missed line).
- The diff of the outputs is exactly the 13 new theory lines; nothing else differs. Found:
  - OH1_T6, OH1r3_s1, a1s3 (gate-parsed misses, no routing line);
  - P6_aux_ce, P6_aux_mse (two-line WHY-OPEN plus TEST form);
  - oh1v4mse_a1_s5, oh1v4mse_a1_s6, oh1v4mse_a2_s5, oh1v4mse_a2_s6, oh1v4mse_paired_s5, oh1v4mse_paired_s6, p7i2_solve_k500, p7r5_item2 (the WHY-OPEN middle cell names a file, but the TEST cell is absent or is not an existing file).
- P3 is not flagged (its last line is held), which is wrong per (b). Under the any-missed rule the count is 14 (13 + P3).
- Coordinator block (L113–L128, unchanged): still uses `^SCORED: (\S+) \|…\|\s*missed\b` over all notes. That is not the gate's parse; r1 must 1 asked for the same parse there too. It is not done.

### (e) Read-only tooling
- The new block only reads files (open() for reading, glob) and imports mech_common, read-only.
- It makes no writes, no commits, no network calls and starts no subprocess of its own.
- The exit code is unchanged (always 0; findings on stdout). An import failure would exit 1, which is sane.

QUOTE: bs_optimizer/bench/gate_check.py | if m and re.search(r"\|[ \t]*(held|missed)[ \t]*(?:\||\Z)", "|" + m.group(2)):

Musts (staged debt_check.py 36aac1ca):
1. A label is a miss when ANY counting SCORED line for it (SCOREDLINE plus the whole-cell rule, *_theory.md) has a `| missed |` cell, not only the last one. The gate's last-wins only answers "scored at all" (gate_check.py L797). P3_theory.md L150–L152 are three unrouted distinct misses under label P3. Expected count at 12faefa: 14.
2. In the WHY-OPEN pattern (staged L156), replace `\s*` with `[ \t]*` around `TEST:`, so a separate TEST line can never count.
3. A TEST file counts only if its realpath lies under <repo>/bs_optimizer/active/inbox/ (CHARTER L427 "TEST: <active/inbox file>"); otherwise it gives a theory debt line.
4. Apply the gate's parse (SCOREDLINE plus the whole-cell rule) to the coordinator block at L124 as well, as r1 must 1 asked.
Shoulds: state in the comment that "by the theory admin" = written in a *_theory.md note (auto lines per CHARTER L423 count), and that the R-H2b diagnosis line has no format and is left to the audit.
CODE: FAIL
