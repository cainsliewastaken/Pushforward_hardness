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
