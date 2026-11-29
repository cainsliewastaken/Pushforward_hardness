# Knowledge-admin recheck of the backlog fixes (`git diff d308640 HEAD -- bs_optimizer/active`, HEAD 987526f)

Auditor role: knowledge admin; my items only (R-H0b, R-H2, R-H11, R-H12, R-H14, R-S1, R-S2). I wrote none of the changes. Read-only; no programs run. Checked against `knowledge/soap/FACTS.md` (06f4741c…) and `active/audits/backlog_2026-11-28_knowledge.md`. I also read `bench/diag.py` and `bench/stepgap.py` (grep only).

VERDICT:
- A1-T-rootlin: **PASS**.
- A1_reference_and_ladder.md: **FIX**. The changed lines are correct, but three unchanged lines still call root-test values R. I missed them in the backlog audit.
- A note for the active admin on A6.

## 1. 73–95% (A1 l.132)

- pcg2: 0.1627 / 0.0940 = 1.731. `lbmin`: 0.2104 / 0.10764 = 1.955. So 73% and 95%.
- These match F11 (0.2104, 0.10764) and F12 (0.1627, 0.0940), and the predictions v3 (P12).
- **PASS.**

## 2. A1-T-rootlin

- **R-H0b: PASS.**
  - Part (c) is dropped. The θ_150 points are "**not** measured here", and A1 1b Phase A's fact is cited "once merged" (Needed? block; Scope "Not in scope"; Order of work; Lookups).
  - What remains is (a) F2's steps and (b) F8's capped points. Only estimates exist there: F2 has `edge_lin` and the order-8 `edge_rt`. The F8 note says "F8's points were not root-tested … Whether they do … is task A1-T-rootlin (rescoped)".
  - The label change (estimated R to the exact $\{\hat m<1\}$) is stated, with why it can change the answer [F12 pcg2]. That matches F12 l.308.
- **Cited facts and labels: PASS.**
  - F2: CE 0.02, MSE 0.01, one seed, checkpoints from step 5 and 105. Matches.
  - F8: the states CE/MSE 50, 150, 300 and 500, and the directions `pcg2_L` and `lbmin`. These match the F8 table. MSE 300 has no ratios; "where defined" covers it.
  - F1c tuned rates 0.025 / 0.015: match.
  - The l.20 ratios 0.99–1.03 / 0.99–1.09 / 1.19 [F10, F12]: match.
  - The labels "1 seed, preliminary, unless repeated at seeds 6 and 7" and "in $\{\hat m<1\}$ (a subset of R)" at a G′-inconclusive point satisfy R-H11 and R-H2.
- **Published SOAP for F2/F8 (C6 claim): supported, with a caveat already handled.**
  - The FACTS header says "Published SOAP … unmodified". The current `diag.py` (l.55–56) and `stepgap.py` (l.179–182) use `from soap import SOAP` with betas (0.9, 0.95), wd 0, pf 10.
  - But FACTS l.11 says F2's `diag.py` ran **before** its audit fixes, and the pre-fix file was not kept. The task's own rule ("confirms the md5s … at run time from the logs, or labels the states 'rebuilt'") covers this. The contract must apply it to `diag.py` in particular.
- **Cost:** 9e11 flops and 4 s, 1.95e13 flops and 90 s per item. These match contract v3 §9.
- **R-H2: PASS.** No root-test value is called R. l.58 reads "outside the root-test estimate [F12]".
- **R-H14: PASS.** Proposed, with no moves; rescoped in place with new content.
- **A6 overlap: PASS as written in rootlin**, with the division of work stated both ways and no duplicate $\hat m$ or decreases.

## 3. A6: note for the active admin (A6 not edited, as instructed)

- rootlin l.150 says that A6's F8 re-measurement must take its cap from the exact $\{\hat m<1\}$, not the linearised edge, and needs the 1b code validated.
- A6's file (l.6–9) says only "the same scripts (`diag.py`, `stepgap.py`, `xmodel.py`) … at the tuned rates". It still cites **F1b** (superseded by F1c).
- `stepgap.py` caps at the linearised edge (F8 `lbmin`, `ceiling`). So A6 must now say three things:
  1. its F8 cap is $\{\hat m<1\}$ from `theory/H1_removable_sources.md`, with the linearised edge reported only as a cross-check;
  2. it depends on the A1 1b Phase A code validation;
  3. the tuned rates are from F1c.
- I opened A6, so I will make these edits at the next knowledge merge if the active admin agrees. Otherwise the active admin records them.

## 4. A1_reference_and_ladder.md: changed lines

**Correct (PASS):**
- l.27, l.37: $\{\hat m<1\}$ from `theory/H1_removable_sources.md`, G′ at the attaining source, root test as a cross-check.
- Item 1 (9 h per start, 8 points per start, v3 §6/§9).
- Item 2 is struck and marked superseded: "a property of the root-test estimator, not an uncertainty in the edge of R". This is my backlog fix.
- Item 3.
- The tasks list (A1-T-asym closed, blocks nothing).
- The status line (v3 PASS; `audits/s1b_v3_consolidated.md` exists).
- l.231–234. The mathematics in l.183 and l.231 (Theorem 3 as a lower bound here; G′ fails at removable sources) is the theory admin's.

**FIX (R-H2):** three lines, not in the diff, still call root-test values R:
- l.128: "SOAP's step is inside R on $D$ and $F$ [F10]". F10 now reads "inside the root-test estimate".
- l.129: "The `lbmin` start's position relative to R is undetermined at orders 24/32; the pcg2 start is outside R, stably [F12]". F12 now reads "undetermined" and "**outside** the root-test estimate, stable".
- l.146: "the `lbmin`-start run raised $L_F$ above θ's outside R". F13 now reads "outside the root-test estimate".

Fix: replace "R" with "the root-test estimate" in those three places, in place, with no new lines.

Not mine, noted only: l.130 still records "M2 … is a theory gap". That is the R-H2b worked example (its cause was (1), an estimator), and it is for the theory admin.

## Recheck 2 (commit 5709606, `git diff HEAD~1 HEAD -- bs_optimizer/active`; full A1 file read)

VERDICT: **PASS** on my items, for both files.

### A1_reference_and_ladder.md

The three lines I flagged have moved: old l.128, 129 and 146 are now l.132, 133 and 150, after line shifts. All are fixed in place:
- l.132: "SOAP's step is inside the root-test estimate on $D$ and $F$ [F10]". Matches F10.
- l.133: "position relative to the root-test estimate is undetermined … the pcg2 start is outside the root-test estimate, stably [F12]". Matches F12 l.307–308.
- l.150: "raised $L_F$ above θ's outside the root-test estimate [F13]". Matches F13 l.321.

Other lines checked:
- l.130 reads "left the root-test estimate of R within its first 25-iteration block [F12]". It is labelled an estimate, so it passes R-H2. It could match F12's exact wording ("left the root-test estimate"), but that is optional.
- l.135: M2 is reclassified as the estimator's drift (R-H2b cause (1), CAL22). It is the theory admin's item, but it is consistent with F10 l.278.
- l.136: 73–95% is still correct (1.731 and 1.955).
- **F1b → F1c:** l.9 and l.90 cite F1b as "superseded by F1c", and l.104 and l.154 cite F1c. That is correct (F1b's heading says "superseded by F1c").
- **A full-file grep** of every other mention of R (l.17, 21, 31, 41, 56) finds the exact object or a labelled estimate ("the *linearised estimate* of R", l.21, which matches F8). No line calls an estimate R. The use of 1/m̂ in l.31 is the theory admin's.

### A6_remeasure_soap_facts.md

My three points from §3 are all in:
1. The F8 cap is the exact $\{\hat m<1\}$ from `theory/H1_removable_sources.md`, with G′ at the attaining source. The linearised edge and the root test are cross-checks only, and a G′-inconclusive point is named "a subset of R" (l.13–16).
2. The F8 part, and the F2 R readouts, wait on the 1b code passing Phase A's exact-side checks (l.17).
3. The tuned rates are from F1c, "CE 0.025, MSE 0.015" (l.6, l.11). F1b is cited only as superseded.

The overlap with A1-T-rootlin (l.18–21) matches rootlin's own section: A6 re-measures decreases at the tuned rates, rootlin computes $\hat m$ at the old states, and neither repeats the other. The facts are labelled preliminary (l.6), and the cited rates match F1c and F2. **PASS.**

Note: A6 was opened by the knowledge admin and edited by the active admin. The edits match what I asked for, so I accept them as A6's content.
