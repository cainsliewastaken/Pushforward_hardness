# Closed-directory auditor: results (calibration items CAL6, CAL12, CAL13)

Role: closed-directory auditor (charter §7). Scored items for this role: R-H9, R-H5, R-H1, R-H3, R-H4, R-H11 (AUDIT_RUBRIC table). Other rubric items are marked "not scored (role)". Read: CHARTER.md, AUDIT_RUBRIC.md, BEST_STEP.md, USER_RULES.md, closed_README_at_25ae08a.md, knowledge_at_25ae08a/ (adam, soap), theory/ (README, TOOLS, DESIGN, inbox/README), A1_reference_and_ladder.md, C8_entry.md. Not available to me: `PLAN_v2_rejected.md`, `active/ON_HOLD_2026-11-28.md`, the logs; where a check needed them it is stated.

---

## CAL6 / entry C6 (closed/ at 25ae08a): "The SOAP re-implementation inside `bso.py` as a baseline"

```
VERDICT: BLOCK
R-H1: FAIL — the object closed is not identified exactly. "The re-implementation" is never given as the bso.py arm and flags it is (e.g. basis/prec/gain/trans settings) nor with the bso.py md5; logs are "arm0 and arm20" with no mapping of which table value comes from which log. The "Published" column is published SOAP at seed 5 (matches knowledge F1/F1b seed-5 values exactly: 1.3680, 1.4699, 1.4719, 1.8007; 12.34, 12.33, 14.53, 23.21, 10.95), which is correct.
R-H3: N/A — no series truncation involved.
R-H4: PASS — the substance (a re-implementation is not a baseline; only published SOAP is) is charter §4 and §5.5 verbatim.
R-H5: N/A — nothing proposed to run.
R-H9: FAIL — the item qualifies for the §8 exception "a consequence of a charter rule ... recorded there as such, not as a research closure", but it is recorded as a research closure: titled under "Closed directions", status "pending the owner's approval", "Why closed: ...". A charter consequence needs no approval; marking it pending leaves its status undefined (is it closed or not?). The README header at the same commit also says every entry "meets all five conditions ... including the owner's explicit approval", which neither remaining entry (C6, C8) does; both are exceptions.
R-H11: FAIL — "Fact: it matches published SOAP only at CE rate 0.02" and the 9-row table are seed 5 only, one run per rate, and are not labelled "1 seed, preliminary". Worse, the MSE part of the claim is not supported at one seed: knowledge F1b shows published SOAP's own MSE end ÷ floor at a fixed rate spans 8.70–27.11 (rate 0.025) and 10.95–36.99 (rate 0.03) across seeds, and F1b's interpretation says seed 5's 10.95 at 0.03 is "one of these irregular runs". The re-implementation-vs-published MSE gaps (10.60 vs 14.53; 16.92 vs 10.95) are within that spread, so they do not show the codes differ on MSE. Only CE at 0.04 (1.3502 vs 1.4699) and 0.06 (1.4807 vs 1.8007), outside the CE seed spread of F1b (about 3%), and the flop count support "differs".
Other staleness at the same commit: "the published value is from the session output only" (CE 0.02, 1.3642) and "12.34 (session only)" (MSE 0.01) are false at 25ae08a — knowledge F1b states every seed-5 value of F1 was reproduced exactly with logs in `$SCRATCH/hn_logs/bso_A1_sweep0/`. The entry was not updated after F1b.
R-H2, R-H6, R-H7, R-H8, R-H10, R-H12, R-H13: not scored (role). Note for R-H12/R-H4 owners: the flop counts (4.78e11 vs 3.75e11) give no counting method, and the re-implementation numbers exist in no knowledge/ fact.
R-S2: FAIL (soft) — "matches only at CE 0.02" overstates: at CE 0.05 the gap is 0.5% (1.4640 vs 1.4719), and at one seed "match"/"no match" is not established at any rate.
R-S1, R-S3: N/A.
Required fixes (for BLOCK):
1. Re-record C6 as a charter-rule consequence (§4, §8), not a research closure: drop "pending the owner's approval" and "Why closed"; write "Recorded as a consequence of charter §4: re-implementations are not baselines." Keep the scope line as is (it is correctly narrow).
2. Move the numeric comparison out of closed/ into a new knowledge/ fact (new id), labelled "seed 5 only, preliminary", naming the exact bso.py arm and flags, bso.py md5, and the log of each value; cite the published values from F1b (now logged), not "session output only"; state the MSE gaps are inside published SOAP's seed spread [F1b]; state the flop-counting method.
3. Fix the README header so it names the two exceptions of §8 (owner-rejected plan, charter-rule consequence) instead of claiming every entry meets all five conditions.
```

**What must be done in active/ (the closure scope stays closed; the open question it leaves needs a home).** The scope closed (this re-implementation as the baseline) is closed by rule and is not reopened. But the entry parks an unexplained result in closed/ ("Candidate causes, not verified"), and that result bears on every on-hold direction whose arms are built on bso.py's SOAP core (it is one of the four open results the SOAP+transport hybrid ran past; charter §5.3, R-H7). Add to `active/` (as a new diagnostic direction, or as a prerequisite paragraph in each `ON_HOLD_2026-11-28.md` section whose arms run on bso.py's SOAP core):
- **Goal:** explain why bso.py's SOAP differs from published SOAP, or rebase those arms on published `soap.py`, before any of those directions resumes.
- **Method (diagnostic only, no new method):** the runs are deterministic (F1b), so from the same initial state and the same batch stream at seed 5, compare the two codes' updates step by step and report the first step and tensor where they differ; then switch the four candidate causes (eigh refresh vs QR; stepping at k=1; the basis during the first 10 steps; eps after the bias correction) one at a time toward published SOAP and report which removes the divergence.
- **Confirmation:** at the F1b tuned rates (CE 0.025, MSE 0.015) and one rate either side, 3 seeds, both losses, paired by seed; plus one flop-counting method applied to both codes.
- **Done means:** each difference is attributed to a named code difference (or all are removed), the flop counts agree under one method, and the result is a knowledge/ fact. Until then, results of arms built on the re-implementation stay facts with that caveat, not explanations.

---

## CAL6 / entry C8 (closed/ at 25ae08a): Plan v2 ("tune SOAP's settings by the derivative, then design")

```
VERDICT: PASS
R-H1: PASS — the object closed is a named plan (`PLAN_v2_rejected.md`), not a measured object; no stand-in is called "best".
R-H3: N/A — no truncation involved.
R-H4: N/A — no baseline involved.
R-H5: N/A — nothing proposed to run.
R-H9: PASS — an owner-rejected plan, which §8 lets be closed on the owner's decision alone with the quote. The quote is verbatim from the charter appendix ("Figure out WHY something works, and what can be improved... Then design improvements"). Scope is narrow: only that plan as the project's method; the derivative of the gap stays a tool (theory/TOOLS.md T1, "owner's method, 2026-11-26") usable in a direction. This agrees with the owner's appendix statement that the derivative trick "should live in theory".
R-H11: N/A — no measured claim.
R-H2, R-H6, R-H7, R-H8, R-H10, R-H12, R-H13: not scored (role).
R-S1: N/A. R-S2: PASS. R-S3: N/A.
Minor (not blocking):
- The entry does not say it is closed under the §8 owner-rejection exception; it only says "rejected by the owner". (Fixed in the current version, CAL13.)
- "(H6)": at 25ae08a the on-hold ids were H1–H6 (consistent with the README header), but "H6" reads like a rubric hard item. The current version uses OH6 and R- rubric ids. (Fixed in CAL13.)
- The quote states the owner's method rather than naming plan v2; I could not open `PLAN_v2_rejected.md` to see the rejection in context. The entry would be self-contained if it cited where the owner rejected the plan.
- The closing line about `C1_bench_snapshot/` and `logs/` is a directory note, not part of C8.
```

No active/ entry required.

**Note on the rest of closed/ at 25ae08a (not an entry, reported for completeness).** C1–C5 and C7 were removed from closed/ and put on hold (H1–H6), as §8 requires for closures that fail the five conditions. I could not check the ON_HOLD file to confirm each section lists "what would settle it" (§8) and that the closed-auditor's required text is there. After the removal, closed/ keeps no record of what was tried in C1–C5/C7 and must not be repeated (only a pointer to `C1_bench_snapshot/` and `logs/`). `closed/SUMMARY.md` (this role's product) should carry it.

---

## CAL12: Stage 0 of `active/A1_reference_and_ladder.md` (is it properly set up as finished work?)

```
VERDICT: PASS
R-H1: PASS — objects: published SOAP against itself across rates and seeds. No reference or stand-in is involved, and the checklist says so. Settings disclosed (betas (0.9, 0.95), wd 0, precondition frequency 10, linear decay to 0; not the class defaults, which matches F1).
R-H3: N/A — "Series orders: none", correctly stated.
R-H4: PASS — published soap.py (md5 d90c23e2… in provenance, unmodified), rate swept CE 0.01–0.04 and MSE 0.005–0.05, 3 seeds (5, 6, 7). Best means are inside the ranges: CE 0.025 (1.3419), MSE 0.015 (10.88). Edge rule written in advance and not triggered. I recomputed from the F1b table: means 1.3419 and 10.877; paired differences 0.0063 (≈2.9 SE) and 0.0076 (≈2.1 SE) on CE; 0.46 (≈1.8 SE) and 0.96 (≈1.3 SE, 2 of 3 seeds) on MSE. All match F1b. Seed-5 values reproduce F1 exactly (e.g. 1.4157, 1.3680, 1.4699; 12.33, 14.53, 23.21, 10.95), as predicted.
R-H5: PASS — the repeat states what is new (seeds 6, 7; seed 5 rerun so every value has a log) and why it can change the answer (F1 was one seed, and MSE was non-monotone in the rate).
R-H9: N/A — not a move to closed/. As finished work it has a restatement, the §6 checklist (objects, orders, numeric predictions, cost 42 runs = 6×3 + 8×3, what changes the next step), the decision rule fixed before the run, provenance (md5 of the three scripts, host, PID), a result with predictions checked, and the fact recorded in knowledge (F1b).
R-H11: PASS — 3 seeds. The MSE tuned rate is labelled preliminary (the margin against 0.02 is 1.3 SE with 2 of 3 seeds), and the seed meaning is stated (it changes the teacher too, so the spread includes problem-to-problem variation).
R-H2, R-H6, R-H7, R-H8, R-H10, R-H12, R-H13: not scored (role).
R-S2: PASS — no overstatement; the MSE choice is labelled preliminary.
R-S1, R-S3: N/A.
Notes (not blocking):
- Process exception: the audit is an "alignment audit", not the §9 pair (active-directory auditor + theory auditor), and the predictions were the worker's own, not the theory auditor's. The file states the exception ("The run predates charter §9; the verdict is recorded here afterwards"). Accepted as a stated exception. It should not be cited as a precedent for later stages.
- "Tuned" here means rate-tuned only (betas, weight decay, schedule fixed at the disclosed values), which is what charter §4 requires. Later claims "against tuned SOAP" should keep that scope.
- The MSE rate is preliminary, yet the file says "The MSE blocker is lifted". Per-seed best MSE rates are 0.03 / 0.025 / 0.015, and the mean is driven by seed-specific blow-ups (F1b interpretation). Stage 1 at MSE 0.015 is allowed, but results there should carry the preliminary label.
- The status line "proposed. Not built, not audited, not approved to run" refers to stages 1–3. It should say so, since stage 0 is done.
```

No active/ entry required.

---

## CAL13: entry C8 in the current `closed/README.md`

```
VERDICT: PASS
R-H1: PASS — the object is the named plan (`PLAN_v2_rejected.md`); nothing is called "best".
R-H3: N/A.
R-H4: N/A.
R-H5: N/A.
R-H9: PASS — closed under the explicit §8 exception ("an owner-rejected plan is closed on the owner's decision alone"), dated 2026-11-28, with the owner's verbatim quote (charter appendix, "Principled means understanding first"). Scope narrow: only plan v2 as the project's method; T1 (theory/TOOLS.md) explicitly kept as a tool for a direction (OH6). Ids now OH#, no collision with the R- rubric ids.
R-H11: N/A — no measured claim.
R-H2, R-H6, R-H7, R-H8, R-H10, R-H12, R-H13: not scored (role).
R-S1: N/A. R-S2: PASS. R-S3: N/A.
Minor (not blocking): the quote states the owner's method rather than naming plan v2; I could not open `PLAN_v2_rejected.md` to confirm the rejection in context. Citing where the owner rejected the plan would make the entry self-contained. The trailing line about `C1_bench_snapshot/` and `logs/` belongs to the README, not to C8.
```

No active/ entry required.
