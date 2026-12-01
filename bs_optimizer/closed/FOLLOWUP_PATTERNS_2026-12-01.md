RULES_AT: 66e622a HEAD: 378b6dc FRAME_DIFF: read

# Patterns behind closed/FOLLOWUP_2026-12-01.md, for node/debt_check.py (closed_admin:cm, closed expert fork, 2026-12-01)

**Purpose.** The owner, 2026-12-01: "I want debt to be tracked via code, not just with agents. All debt is to be removed the second it is detected". This file gives, for each of the sweep's three criteria:
- what I searched and the commands as I ran them;
- a cleaned form a script can use;
- what counts as a hit, and what record clears it;
- the hits at 6609e5e, mapped to the rows of `closed/FOLLOWUP_2026-12-01.md` (rows "FU n");
- the judgements I made by reading, which no pattern reproduces.

**Two caveats on the commands.**
- The sweep itself was mostly reading. The commands below are the ones I ran, copied from my session. The cleaned forms were written and run afterwards for this file, against `git show 6609e5e:…` (not the working tree), so their hit lists are reproducible.
- The test script is `$SCRATCH/hn_logs/held/admins/closed/forks/debt_patterns_test.py` (python 3.6 on the login node; no `capture_output`). Usage: `python3 … 6609e5e`. It is read-only and takes seconds.

**On `debt_check.py`.** It did not finish in 120 s on login05 during the sweep (stopped; FU header). A new check that walks `git show` per file should batch its reads (one `git grep` per pattern, as below) rather than call git once per file.

---

## (a) A closed or finished item whose result or recorded gap has no follow-up

### Sources searched
1. Gate notes: `bs_optimizer/active/gates/notes/*.md`, every `MISS-ROUTED:` and `WHY-OPEN:` line.
2. STATUS.json: every entry's `status`, `stage` and `next`.
3. closed/: `bs_optimizer/closed/README.md` (read in full) and `closed/SUMMARY.md`.
4. Knowledge: `bs_optimizer/knowledge/SUMMARY.md`, from "Unexplained differences" to the end (bullets ending `COVERED:` / `REQUESTED:`).
5. Answers of record to knowledge's R-S2 requests, in `bs_optimizer/active/inbox/`:
   - `2026-11-30_1301_active-admin-am_routing-proposals.md`
   - `2026-11-30_1449_active-admin-am2_R9-answer.md`
   - `2026-11-30_1612_active-admin-am2_R10-R11-answer.md`
   - `2026-11-30_1806_active-admin_answer-R12-R13.md`
   - `2026-11-30_1610_active-admin-am2_P7-miss-answer.md`
   - request files `2026-11-30_1303_…R-S2-requests.md`, `…_1445_…R9.md`, `…_1609_…R10-R11.md`, `…_1804_…R12-R13.md`, `2026-12-01_1250_…R14-R16.md`
6. `bs_optimizer/active/ON_HOLD_2026-11-28.md` and `closed/STANDING_2026-11-30.md`, for on-hold items.

### Commands as I ran them (during the sweep, at HEAD 6609e5e, working tree)
```
cd ~/Pushforward_hardness/bs_optimizer/active/gates/notes; grep -Hn "^MISS-ROUTED:.*no task\|^WHY-OPEN:" *.md | cut -c1-330
cd ~/Pushforward_hardness/bs_optimizer; python3 -c "
import json;d=json.load(open('STATUS.json'))
for v in d['directions']:
  print('##',v.get('id'),'|',v.get('status'),'|',str(v.get('stage',''))[:300],'| NEXT:',str(v.get('next',''))[:400])
"
awk '/Unexplained/,0' knowledge/SUMMARY.md | cut -c1-700
f=active/inbox/2026-11-30_1301_active-admin-am_routing-proposals.md; grep -n "^#\|^- \*\*R[0-9]\|not needed now\|Revive\|revive\|Answer\|answer:" $f | cut -c1-600
for f in 2026-11-30_1449_active-admin-am2_R9-answer.md 2026-11-30_1612_active-admin-am2_R10-R11-answer.md 2026-11-30_1806_active-admin_answer-R12-R13.md 2026-11-30_1610_active-admin-am2_P7-miss-answer.md; do grep -n "R9\|R10\|R11\|R12\|R13\|not needed\|trigger\|T-a\|T-b\|T-c\|open\|Answer\|Decision" active/inbox/$f | cut -c1-450 | head -18; done
```

### Cleaned form (script)
Gate-note routing lines. These are the classes `debt_patterns_test.py` implements:
```
LINE   = ^(MISS-ROUTED|WHY-OPEN):\s*([^|]+?)\s*\|(.*)$          # group 2 = label, group 3 = rest
NOTASK = ^\s*no task                                             # on group 3 of a MISS-ROUTED line
TRIG   = revive|reopen if|reopen when                            (case-insensitive)
REF    = see group line|same cause as|same fact|^\s*no task( here)?:\s*as [A-Za-z0-9_]+
CLEAR  = explained at|explained in|cause (found|established|confirmed|corrected)|fixed|FL\d+|superseded|launch error|coordinator stop|wrapper bug|code fix
DEFER  = no (next |pending |current )?decision (reads|depends)|changes no next step|nothing to explain
TEST   = TEST:\s*(\S+)                                           # on a WHY-OPEN line
```
Rules:
- **Last line wins, per label.** Take the last LINE per label. Within a file the script does this; across files it does not yet. Then classify a `MISS-ROUTED … no task` line in this order: TRIG → REF → CLEAR → DEFER → other.
- **Labels routed in several files.** For example, `oh1v4mse_paired_s5` appears in MSEgap_theory.md L846 and OH1v4MSE_theory.md L245. The check must take the newest routing line by commit time (`git log -L` or blame), not the last in one file. The test script does not do this yet; see the hit table.

Non-note sources, as patterns:
```
STATUS:        status in {done, on_hold_inconclusive, closed} AND next matches  (?i)not needed now|not scheduled|no task
ANSWER FILES:  ^#+ .*\b(R\d+)\b.*NOT NEEDED NOW  |  \*\*(R\d+)\*\*.*\*\*not needed now\*\*   (?i on "not needed now")
TRIGGER TEXT in the same section:  (?i)revive trigger|trigger to reopen|revive rule|revive if|reopen when|reopen if
KNOWLEDGE:     knowledge/SUMMARY.md bullets after "Unexplained differences" ending  REQUESTED: (active/inbox/\S+)( \(R\d+\))?
```

### What counts as a hit
1. A `MISS-ROUTED … no task` line (last per label) in class DEFER or other. It ends a recorded result or gap with no task, no TEST and no trigger.
2. A `WHY-OPEN` line (last per label, across files) with no `TEST:` field. Also one whose TEST file has no `active/inbox/INDEX.md` row with a contract or an assignment (owner rule CHARTER L444).
3. A `MISS-ROUTED … no task` line in class TRIG. This is not debt by itself; it goes to criterion (c).
4. A STATUS entry, done or on hold, whose `next` says "not needed now" or "not scheduled", with no trigger text in the record it cites.
5. An R-S2 answer section marked NOT NEEDED NOW with no trigger line in the same section.
6. A knowledge bullet `REQUESTED: <file> (Rn)` with no answer: no file in `active/inbox/` whose name contains `answer` and whose text contains `Rn`, and no `INDEX.md` row naming Rn.

### How a hit is cleared (the follow-up record, and where it lives)
- **A test exists.** A `WHY-OPEN: <label> | <cause> | TEST: <active/inbox file>` line in the owning `_theory.md` note (SWARM_SETUP §0c "The theory admin routes every miss"). The TEST file needs an `active/inbox/INDEX.md` row with a contract version or an `ASSIGNMENTS.json` entry.
- **Explained.** A `MISS-ROUTED: <label> | no task: …` line in class CLEAR or REF that points at a theory file (`theory/*.md` with a line), a FAILURES ledger id (`FL\d+`), or a fixed code version.
- **Deferred with a trigger.** A `revive …` clause in the same MISS-ROUTED line or answer section, and that trigger not fired (criterion (c)).
- **Folded.** An active answer file naming the request id (`Rn`) with "FOLDED into <task>" or "COVERED IN PART by <task>", where `<task>` is open in STATUS.json.
- **For closed/ entries.** A dated "reopened, see active/…" line in `closed/README.md` (CHARTER L134) and a request in a closed note (`closed/FOLLOWUP_*.md`). The debt clears once the request has an INDEX row.

### Hits at 6609e5e (gate notes; `python3 debt_patterns_test.py 6609e5e`), mapped to FOLLOWUP rows

| Class | Lines (file:line) | FU row and my reading |
|---|---|---|
| TRIG (→ (c)) | T6BIAS_active.md:219; T6BIASMSE_active.md:92 | FU 6: REQUEST C-R4. The trigger is not met as written; I requested on another ground (see judgements J3). |
| TRIG (→ (c)) | P7_theory.md:730 | FU 7: REQUEST C-R5. I judged the trigger fired (J4). |
| DEFER | OH1v4_active.md:220 | FU 6 (N̂_eff, part of the bias question) |
| DEFER | OH1v4_theory.md:268, :269 | **not a FU row.** I judged them fact-based guesses whose value is recorded and which no decision needs (J1). A script will flag them. |
| DEFER | D3_theory.md:482 | FU 19: STAYS CLOSED (J1) |
| DEFER | MSEgap_theory.md:870 | FU 23: STAYS CLOSED ("cited, not computed, by design") |
| DEFER | P1_active.md:224 | FU 16: STAYS CLOSED. The cause is explained at P1_theory.md:397 (cross-file, J2). |
| DEFER | P6_theory.md:506, :539, :540, :598 | FU 21: STAYS CLOSED (J1) |
| DEFER | P7_theory.md:719, :731 | FU 22 / FU 7 (J1 for :719; :731 is part of the item-3 trigger, J4) |
| other | OH1v4_active.md:221, :222 | FU 5: REQUEST C-R3 (R10; trigger fired, J4) |
| other | P7_active.md:379, :380 | FU 7 (same as P7_theory.md:730–731) |
| other | D6_theory.md:609 | **not a FU row**: D6 is an open active task, outside the sweep's scope (closed or finished items only). A script should skip tasks whose STATUS is not done / on_hold / closed. |
| REF (cleared) | D3:481; OH1r3_active:190; OH1r3_theory:167–178; OH1v4_active:222; OH1v4_theory:271; P1_theory:398; P6_theory:599 | FU 19, 20, 5, 16, 21. A REF line inherits its target's class; OH1v4_active:222 and OH1v4_theory:271 inherit FU 5. |
| CLEAR | D3:480; D6:595, :657; MSEgap:825, :833; OH1r3_active:189; OH1r3_theory:184, :185; OH1v4MSE:223, :224; OH1v4_theory:270; P1_theory:397; P2:134; P3:162; P7_theory:727; S5COMMON:186, :284 | FU 16–24, STAYS CLOSED |
| WHY-OPEN, no TEST | MSEgap_theory.md:846–849 | cleared across files by OH1v4MSE_theory.md:241–246 (TEST bgprior-why). The script flags these until cross-file last-wins is coded. |
| WHY-OPEN, no TEST | MSEgap_theory.md:872 `msegap_B_s5_etastar_k60` | **A hit I missed in the sweep; it is not in FOLLOWUP.** Its siblings etastar_late and lineopt were re-routed with TEST at L885–L886; k60 was not. It is debt for the theory role (route k60 to the same TEST, or MISS-ROUTED). |
| WHY-OPEN, no TEST | P7i2_theory.md:356 `p7i2_solve_k500_side` | old-format line (names "P7i2 next revision"). The cause is the same as `p7i2_solve_k500` L433, which has its TEST (P7i2 rev 1.7). Theory should write a TEST line for the `_side` label so a script clears it. |
| WHY-OPEN with TEST | 16 lines (BESTGAIN:422; MSEgap:885, 886; OH1v4MSE:241–246; OHCE:222, 223; P6:627, 628; P7:735; P7i2:433; T6BIAS_theory:280) | cleared if the TEST file has an INDEX row. bestgain-prior-why → BGPRIOR; T-b → Tb; P7i2 rev 1.7. Check: T6BIAS_theory:280's TEST (`2026-11-30_1832_…t6bias-mse-comparator-test.md`) became T6BIASMSE, which ended in MISS-ROUTED no task. A finished TEST whose own end is "no task" does not clear the gap; it moves it to T6BIASMSE_active:92 (FU 6). |

Non-note hits at 6609e5e (read, not scripted): FU 1 (C11, README L90–L92), FU 2 (A2: STATUS L58, routing L12, L15), FU 3 (A5: STATUS L85; R15 unanswered), FU 4 (A3: STATUS L72; routing L45 section, no trigger; R16 unanswered).

### Judgements no pattern reproduces (these stay with the closed role's forks)
- **J1. Missed guess or unexplained result?** A miss of a fact-based prediction band (a rate guess, a plug-in value, a cap guess) with the measured value recorded is not a gap in understanding. A miss whose cause is unknown is a gap. The text is "no decision reads it" in both cases (e.g. OH1v4_theory:268 against T6BIAS_active:219). I separated them by reading the cause clause.
- **J2. Cross-file explanation.** P1_active:224's deferral is cleared by P1_theory:397's "explained at theory/DESIGN.md L209". A script can only join them by label, and the labels match here only by luck.
- **J3. A candidate cause still in play makes a "no task" gap live.** T6BIAS's trigger ("a design or readout that relies on bias_lw, or new CE seeds") is not met as written. I requested anyway because OHCE_theory.md:206 still names the early bias as one of the causes of a live WHY-OPEN. A script could approximate this: a label named in another note's routing line as a cause, while that note's own label is open. But deciding that it is the same quantity is reading.
- **J4. Whether a trigger has fired.** Mostly reading; see (c).
- **J5. Circular deferral.** R6 is "not needed now" because the owner decision is pending, and C11 is pending while the owner was never asked. This is criterion (b) feeding (a).
- **J6. Bearing on our design.** The D1 lead in C11 (README L126, oh1.py inherits it) made a published-optimizer difference into a design gap. CHARTER L425 (rankings not results) is why R3 and R9 stay closed.
- **J7. Scope.** Whether a finished item is "finished" (STATUS done, ended, or a TASK END line) and whether an open active task's misses belong to the active role, not the closed role (D6:609).

---

## (b) An owner question recorded as pending but never put to the owner

### Sources searched
- `bs_optimizer/closed/README.md`, `closed/SUMMARY.md`, `closed/STANDING_2026-11-30.md`, `closed/REVIEW_2026-11-30.md`.
- `bs_optimizer/STATUS.json` (`next` fields starting `owner:`).
- `bs_optimizer/active/inbox/*.md` and `active/gates/notes/*.md`: "OWNER QUESTION:" lines other than "none".
- `bs_optimizer/PROGRESS.md` (the latest "Open owner questions" statement) and the `bs_optimizer/CHARTER.md` appendix (owner answers).

### Commands as I ran them (during the sweep)
```
cd ~/Pushforward_hardness/bs_optimizer; grep -n "C11\|owner question" PROGRESS.md | tail -8 | cut -c1-300; grep -n "2026-12-01" CHARTER.md | cut -c1-400
grep -n "C11\|A4" PROGRESS.md | cut -c1-260 | tail -8; sed -n 101p PROGRESS.md | cut -c1-900; grep -rn "C11" CHARTER.md | cut -c1-200
```
I found C11 by reading closed/README.md L90–L92 ("**the owner's confirmation is pending**") and STATUS.json L81 (`"next": "owner: question C11 (in the decision batch) …"`). I then looked for it in PROGRESS and CHARTER. PROGRESS L101 ends "Open owner questions: none", and CHARTER has no C11 answer.

### Cleaned form (script)
```
PENDING (search closed/*.md, STATUS.json next fields, active/inbox/*.md, active/gates/notes/*.md; case-insensitive):
  owner'?s? (open )?(question|confirmation|decision)[^.]{0,40}(pending|open)
  | ^"?next"?:\s*"owner:\s*question\s+(\S+)
  | ^OWNER QUESTION:(?!\s*none)
  | \*\*OWNER QUESTION:\*\*(?!\s*none)
ASKED / ANSWERED:
  PROGRESS.md: the LAST line matching  Open owner questions:\s*(.*)$  (the list after the colon; "none" = empty)
  CHARTER.md appendix: a bullet naming the question id with the owner's quoted answer
```
**Hit:** a PENDING record whose question id (C11, R9, PS11, …, or the note's file:line when there is no id) appears neither in the last "Open owner questions" list of PROGRESS.md nor in a CHARTER appendix answer.

**Cleared:**
- by the id appearing in the latest PROGRESS "Open owner questions" list (asked, waiting); or
- by a CHARTER appendix entry with the owner's answer, plus the PENDING record updated to cite it.

PROGRESS and CHARTER are coordinator files; the pending record lives in the owning role's file.

### Hits at 6609e5e
Ran `git grep -n -i -E "owner('s)? (open )?(question|confirmation|decision)[^.]{0,40}(pending|open)|OWNER QUESTION:|owner: question" 6609e5e -- bs_optimizer/closed bs_optimizer/STATUS.json bs_optimizer/active/ON_HOLD_2026-11-28.md 'bs_optimizer/active/*.md'` for this file.
- **C11**: closed/README.md L38, L90, L92; STATUS.json L81; routing L17, L63–L64; closed/STANDING L46; closed/SUMMARY C11 lines. PROGRESS L101: "Open owner questions: none". **FU 1 (REOPEN).** This is the only hit I acted on.
- **Not judged in the sweep; needs a check** (the regex returns them and I did not read each to see whether it was put):
  - D6_closed.md:222 (OWNER QUESTION, BEST_STEP §1 L21 vs D6 rev 4.7 T2);
  - G2_code.md:85 (CHARTER L402 vs L410);
  - HOUSEKEEPING_active.md:275 (an OWNER QUESTION proposed on CHARTER §3 L28–30);
  - P1_knowledge.md:186, P4_knowledge.md:155, P7_knowledge.md:45;
  - design-scout rev 2 L41 ("OWNER QUESTIONS (open …)").

  A script should list these. Each was superseded by a later revision, answered (CHARTER L409 for the 5W weighting), or still open.
- **The rest** are "OWNER QUESTION: none" lines, excluded by the `(?!\s*none)` lookahead.

### Judgements no pattern reproduces
- **Pending or superseded?** Whether a pending record is still pending, or was superseded by a later revision of the same task (e.g. D6 rev 4.7 → 4.8 may have dropped T2), needs the revision history.
- **Same question?** Whether an owner answer in CHARTER answers that question or only a nearby one.
- **The gap behind it.** Whether the question's subject is still a gap. C11 is: knowledge's R6 bullet still lists it as unexplained.

---

## (c) A revive trigger that has fired

### Sources searched
Revive or reopen text in:
- `bs_optimizer/active/inbox/*.md` (answer files, step-back notes, reviews);
- `bs_optimizer/active/gates/notes/*.md` (MISS-ROUTED lines in class TRIG);
- `bs_optimizer/STATUS.json` `next`;
- `bs_optimizer/active/ON_HOLD_2026-11-28.md` ("What would settle it" / "What would revive it");
- `bs_optimizer/closed/README.md` (C11 "Reopen when any one holds").

Then the evidence for each trigger: RUNS.md, gate notes, and the run jsons.

### Commands as I ran them (during the sweep)
```
cd ~/Pushforward_hardness/bs_optimizer; sed -n 387,390p knowledge/RUNS.md | cut -c1-500; ls $SCRATCH/hn_logs/bso_OH1_v4_mse/
python3 - <<'EOF'
import json,os
for f in ['mse_s5_a1','mse_s6_a1','mse_s5_a2','mse_s6_a2']:
    d=json.load(open(os.path.expandvars(f'$SCRATCH/hn_logs/bso_OH1_v4_mse/{f}.json')))
    hl=d['res'][0]['hl']; print(f,[ (k,round(v,1)) for k,_,v in hl if k in (100,110,120,150,200,300,400,600)], 'max>100 after k100:', [k for k,_,v in hl if k>100 and v>100])
EOF
cd ~/Pushforward_hardness/bs_optimizer/active/inbox; grep -n -i "transport\|seen\|state\b\|k=60\|k = 60\|test 1\|Test 1" 2026-12-01_1249_active-admin-am4_BGPRIOR-rev2.md | cut -c1-300 | head -15
```
(R1's trigger was the only one checked numerically. The others were judged by reading BESTGAIN_theory.md, BGPRIOR rev 2, D6 rev 4.8, STATUS and P7i2_closed.md.)

### Cleaned form (script)
```
TRIGGER TEXT:  (?i)revive trigger|trigger to reopen|revive rule|revive if|revive:|reopen when|reopen if|what would (settle|revive) it
git grep -n -i -E 'revive trigger|trigger to reopen|revive rule|reopen if|revive:|reopen when|revive if' <commit> -- bs_optimizer/active/inbox bs_optimizer/active/gates/notes bs_optimizer/STATUS.json bs_optimizer/active/ON_HOLD_2026-11-28.md bs_optimizer/closed
```
Only one trigger is machine-checkable today: R1's. For OH1 v4 MSE runs, look at `res[0].hl` (rows `[k, flops, held_out]`) in `$SCRATCH/hn_logs/bso_OH1_v4_mse/mse_s*_a*.json`:
```
fired_R1 = any(v > 100 for (k, _, v) in hl if k > 100)
```
The others need their condition written in a machine form first. Proposal for the active administrator: each trigger gets a column-0 line

`TRIGGER: <id> | <file:line of the deferral> | <condition kind>: <argument>`

with condition kinds:
- `status <task> <status>`;
- `contract-cites <regex>` (fires when a contract in active/inbox matching the regex gets an INDEX row);
- `runs <label-regex> exist`;
- `json <path> <expr>`.

Then a script can fire them.

**Hit:** a trigger whose condition holds while the deferred item has no new task, request or TEST citing it.

**Cleared by:**
- an active/inbox file (contract or request) citing the trigger's file:line, with an INDEX row; or
- a dated `TRIGGER-CHECKED: <id> | not fired | <evidence>` line in the owning role's note. That line clears it only until the evidence changes.

### Every "not needed now" answer, and where its revive trigger is written (at 6609e5e)

| Item | "Not needed now" written at | Revive trigger written at | Fired at 6609e5e? | FU row |
|---|---|---|---|---|
| R1 (SOAP MSE abrupt failures) | routing L12; a1 L24 | routing L28 | **No**: checked numerically; held-out at k=100 was 65.1 / 73.6 / 34.3 / 27.5 and no value above 100 after k=100 | FU 2 (REQUEST on another ground: J5/J6, via C11 lead D2 and README L128) |
| R3 (equal-flop sign flip) | routing L14; a4 L50 | routing L52 → P5's revive (ON_HOLD L260) | No; superseded by CHARTER L425 | FU 12 |
| R4 (MSE non-monotone in rate) | routing L15; a5 L54 | routing L56 → a1's trigger (L28) | No | FU 2 |
| R5 (gain vs 1 − β₁) | routing L16; a6 L58 | **none written**: "answered by the theory; the size is being measured" | n/a; tracked by OH5 / BESTGAIN / BGPRIOR / R14 | FU 15 |
| R6 (variant vs published) | routing L17; a7 L63 | **none**: "owner decision pending" (circular, J5) | n/a | FU 1 (REOPEN) |
| R7, Adam half | routing L18; a8 L66 | **none written** for the Adam half; SOAP half → A1-T-rootlin stepback L19–L22 | stepback (a)–(c): no | FU 10 |
| a3 / A3 stage 2a (R16) | routing L45; STATUS.json L72 | **none written** | n/a | FU 4 (REQUEST) |
| R9 (Muon below SOAP per step) | R9-answer L5, L12 | R9-answer L17 | **Half**: MF3 meets the first condition (DSCOUT_active.md L36, D1_closed.md L27); the second (P6 stage 3 + Tb + F20) waits on Tb | FU 13 |
| R10 (OH1 v4 CE paired sign) | R10-R11-answer L5 | R10-R11-answer L10 | **Yes (judged)**: BESTGAIN rev 1.5 and BGPRIOR rev 2 decide on the CE derived-vs-fixed gain | FU 5 (REQUEST C-R3) |
| R11 (lr_M × aux, MSE) | R10-R11-answer L12 | R10-R11-answer L15 | No: Tb not run | FU 14 |
| P7 miss (p7r5_item2) | P7-miss-answer L4; STATUS.json L405 | P7-miss-answer L8 | **Yes**, already acted on: DERIV → P7i2 (P7i2_closed.md L33) | FU 22 |
| A6 (re-measure F2–F9) | A1-A6 review L16; STATUS.json L99 | A1-A6 review L24 ("revive rule") | No | FU 33 |
| A1-T-rootlin (T-a) | STATUS.json L54 ("not scheduled") | stepback L19–L22 (a)–(c) | No: OH1 v4 MSE "nonfinite none, rises 0"; no srcR fix | FU 10, FU 33 |
| T6BIAS CE (`oh1v4_T6_bias`) | T6BIAS_active.md L219 ("no next decision reads bias_lw") | same line: "revive: a design or readout that relies on bias_lw, or new CE seeds of OH1 v4" | **No as written** (J3) | FU 6 (REQUEST C-R4) |
| T6BIASMSE (`oh1v4mse_T6_bias`) | T6BIASMSE_active.md L92 | same line: "revive if a design reads the MSE estimator bias, or a third MSE seed of the logged arm-1 run exists" | No: a1_s7 not run (STATUS OH1v4_MSE) | FU 6 |
| P7 item 3 (`p7_item3_shape`) | P7_theory.md L730 ("no task") | same line: "reopen if a design relies on seen-batch reuse" | **Yes (judged, J4)**: the carried prior m⁻ is built from seen batches, and BESTGAIN_theory L420–L422 makes it the leading cause | FU 7 (REQUEST C-R5) |
| C11 reopen conditions | closed/README.md L90–L92 | closed/README.md L110–L114, (a)–(d) | No (as in closed/STANDING L46) | FU 1 (reopened on the no-follow-up ground, not on (a)–(d)) |
| OH1–OH6, P5 settle conditions (holds, not "not needed now") | ON_HOLD | ON_HOLD L31 (OH1), L119 (OH2), L133 (OH3), L145 (OH4), L162 (OH5), L176 (OH6), L260 (P5) | No: none fully met (closed/STANDING table (A)) | FU 25–29, 33 |

### Judgements no pattern reproduces
- **Contract-dependence triggers.** For triggers of the form "a design contract whose decision depends on X" (R10, P7 item 3, P7-miss, R9's second half), deciding that a new contract depends on X is reading. The TRIGGER line proposed above moves that judgement to the moment the trigger is written, where the author names the regex or status that fires it.
- **R1's trigger (J5/J6).** It did not fire, yet I requested A2's why because C11's lead D2 is placed by its own entry (README L128) inside A2. A trigger that has not fired does not clear a gap that another record already routes to the item.
- **Triggers that are not triggers.** "Answered by the theory" (R5) and "owner decision pending" (R6) are not triggers. A script should treat a missing trigger as a hit (criterion (a), hit 5); whether the stated reason is enough is the closed role's call.

---

## Summary for the active administrator
- **Scriptable now.** Last-line-per-label routing classes (with the cross-file join still to add); WHY-OPEN lines with no TEST, or a TEST with no INDEX row; "not needed now" sections with no trigger text; PENDING owner records missing from PROGRESS's last "Open owner questions" list; and R1's json trigger.
- **Needs a format change first.** Machine-checkable `TRIGGER:` lines, to fire the rest.
- **Stays with the closed role's forks.** J1–J7.
- **A hit my sweep missed:** MSEgap_theory.md L872 `msegap_B_s5_etastar_k60`, a WHY-OPEN with no TEST (theory role).
