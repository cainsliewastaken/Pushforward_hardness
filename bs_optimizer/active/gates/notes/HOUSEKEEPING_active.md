# Delta audit of active/ housekeeping (uncommitted, HEAD b8ea95f) by active_admin:am (separate fork, did not write it), 2026-11-30
Brief: COORD term 2 (socket 1946880, the only open term in ROSTER.json at HEAD). Charter §9: a change written by the active admin is checked by a separate calibrated instance of the role. Scope: `git status`/`git diff` of bs_optimizer/active, new active/inbox/INDEX.md, the two files moved to active/inbox/merged/. Out of scope: the PRE-line gate proposal and the P6/P7 direction-file proposal (owner/coordinator).
RULES_AT: 1919c28 HEAD: b8ea95f FRAME_DIFF: read
(Frame diff read: CHARTER appendix "Node 62316800 and future nodes" (every new allocation needs the owner's yes; release when idle); SWARM_SETUP §0c (standing jobs by housekeeping forks; active: INDEX.md, never move a pinned file; housekeeping changes audited like any change). Neither changes this audit's items.)

Changes under audit (git status): M active/ON_HOLD_2026-11-28.md; D active/inbox/2026-11-29_1633_closed-admin4_onhold-relabels.md and D …_active-admin_P3-memory-estimator-rev2.2.md; ?? active/inbox/INDEX.md; ?? the two files in active/inbox/merged/.

## 1. R-H0p on what the changed text claims — PASS
- Relabels R2 (ON_HOLD OH1-r3 step 1, diagnostics): 600-step end-loss "theory predictions" relabelled "fact-based model predictions (not theory)", citing BEST_STEP §8 L191 and charter L388. Correct.
- R3 (R-H2b of the miss): "conditional on E3's model" (BEST_STEP §1 L23; ESTIMATORS E3 is [model]). Correct.
- R4 (v2 rule): SOAP-as-bar rule withdrawn, numbers side by side (charter L11, L363). Correct.
- R5 (OH1-r3, P1 rev 6.2): "no cap" arms are uncapped stand-ins outside the target (charter L386, E10). Correct.
- R6 (OH6 settle, notes item 6, OH6 items 1 and 3): exact source zeros superseded by charter §2 / R-H2a (precision the decision needs, root test by default). Correct.
- R7, R8: per-direction 1-dof reading replaced by MEMORY_GAIN + E1; F5 labelled a pooled stand-in (E4). Correct.
- New OH1 status (ON_HOLD L36–L38 new text): "T3c reproduces v2 exactly", "same bench md5 set", "breach is of the contract's order, not of a gate rule": factual claims, checked in item 5; no theory object treated as a design choice, no end-loss claim as theory.
- P3 section: "derived and merged as theory/MEMORY_GAIN.md ... The theory admin owns that file and its marks" — no theory claim made by the active admin. PASS.

## 2. INDEX.md lines against the files — FAIL (two text items)
- Count: active/inbox/ holds 25 files (23 pinned contracts/errata, README.md, INDEX.md); INDEX has exactly one line per file (L7–L31). PASS on coverage.
- md5 column: all 23 eight-hex prefixes match `md5sum` of the files (checked each). PASS.
- Pinned: every one of the 23 is listed PINNED, and `debt_check.py` lists exactly those 23 as "active-pinned" (its output lines 1–23). PASS.
- Cited-by: spot-checked by grep (OH1-revive-v1 → ON_HOLD, README, bench/run_oh1.sh, P1_knowledge, P3_knowledge; OH1-v4-ERRATA → bench/oh1.py, OH1v4_code; P1-mse-scale-vs-cap → P1_code, README, ON_HOLD, RUNS.md; stage1b-predictions-v3 → A1, audits/s1b_v3_*, bench/run_a1s1b.sh). Columns are partial lists (e.g. ON_HOLD/README omitted for some) but nothing wrong was listed. PASS.
- **FAIL (text): header L2 says "25 contracts plus README.md".** It is 23 contracts/errata plus README.md and INDEX.md = 25 files (debt_check's 23 pinned; L7–L29 are 23 rows).
- **FAIL (text, stale at HEAD): P7 lines L29 and L39 say item 2 is "awaiting its SCORED line and RUNS.md row".** The RUNS.md row for p7_item2 is committed (b8ea95f, "RUNS row p7_item2 (km fork)"); only the SCORED line is pending (debt_check: "DEBT theory: run p7_item2 (task P7) has no SCORED line"; no knowledge debt for it).

## 3. No pinned file moved or edited — PASS
git status shows deletions only of the two files debt_check does not list; no pinned file appears as M or D. The two moved files are byte-identical to HEAD (md5 b848cf3a… and d1e93444… for both copies). debt_check at HEAD b8ea95f flags no active/ unmerged debt and exempts INDEX.md (0cfb562).

## 4. ON_HOLD relabels keep the original text and match R2–R9 — PASS
- Script check: every one of the 210 original lines survives in the new file, either unchanged or as a prefix of the new line with a bracketed relabel appended (14 lines: 40–46, 122, 147, 181, 183, 189, 191), except old L36 ("**Current status: on hold ...**"), which is kept verbatim after the label "**Earlier status (2026-11-29): ...**". No other text changed.
- Mapping to the submission (inbox/merged/2026-11-29_1633_closed-admin4_onhold-relabels.md): R2 → OH1-r3 step 1 and Diagnostics (its L43, L45) ✓; R3 → R-H2b (L44) ✓; R4 → v2 contract and results (L40–41) ✓; R5 → OH1-r3 contract (L42) and P1 (L46) ✓; R6 → OH6 settle (L122), notes item 6 (L147), OH6 notes items 1 and 3 (L189, L191) ✓; R7 → OH5 item 3 (L183) ✓; R8 → OH5 item 1 (L181) ✓; R9 → OWNER QUESTION inside the R6 bracket at OH6 ✓. R1 and the CHARTER L24 flag are outside active/ and correctly not applied.
- Beyond the submission (non-blocking, see notes): R3's bracket adds that c4's OWNER QUESTION "is moot for OH1 v4"; R5 (P1) adds "P1 was rewritten (rev 12.2, rough R) and ran as P1_rough" (verified: RUNS.md L358, L367; P1_theory SCORED L390–393; done.txt P1_rough exit 0 12:06:29–12:12:31).

## 5. OH1 v4 status and T3c record — FAIL (one text item)
- Verified: 7 CE design runs (a1 s5/s6/s7, a2 s5/s6/s7, a3 s5), the smoke, T6 a1–a3 and T3c all exit 0 in node/done.txt (L53, L72–L75, L86–L114); each has an exact-label SCORED line in OH1v4_theory.md (L213–L216, L224–L225, L227–L229, L231–L232, L247) and a RUNS.md row (L360–L381). "7, not 6" is correct.
- T3c: done.txt L114 "oh1v4_T3c exit=0 12:46:38 … 12:47:46"; last CE run ended 12:41:30 (L112). Correct. "Reproduces v2 exactly": OH1v4_theory.md L247 (end 1.3320612174480473 = v2's; 60/60 held-out points equal; capped 37 = 37). Correct. "Same bench md5 set in all eight provenance files": checked — the 24 md5 lines (by file basename) hash to the same set (008ac75f) in provenance_a{1,2}_s{5,6,7}, a3_s5 and T3c's a4_s5. Correct. Contract order L206–L211 quoted correctly (gate+check_repro; T3c; T6; pre-run check; smoke; CE).
- **FAIL (text): the record names only T3c as out of order.** done.txt shows the smoke ran first (12:02:32–12:03:14, L53), before T6 (12:06:19–12:08:20, L72–L75), whereas the contract puts T6 and "the pre-run check" (L208–L209) before the smoke (L210). No run or note line shows the L209 "pre-run check" as a separate step. The record should state the executed order of all pre-run steps (smoke, T6, CE runs, T3c) and whether L209 ran, so it is not narrower than the facts.

## 6. R-H14 for P3's move to done — PASS
P3 has no STATUS.json entry or history (STATUS.json L144, L156, L382 mention it only through OH1); this is its first move, to done, so no cycle. Evidence it changed: P3_active.md L74–L78 CONSOLIDATED: ALL_FOUR_PASS (active_admin:a3, md5 d1e93444…, the moved file's md5); commits 7bf6368, 6dc6e3d, c2c0439 merge and fix theory/MEMORY_GAIN.md; STATUS owner_decisions L382 "OH1 hold condition met". OH1 itself moves on hold → active with new evidence (P3 done, OH1 v4 signed): not a stuck loop (R-H14 PASS).

## 7. Merge citations and "unaudited" labels — PASS
ON_HOLD L39 (relabels) and L49 (P3) carry "_Merged by the active admin (am), 2026-11-30, from `inbox/merged/<file>` … unaudited, pending delta audit by a separate active-admin instance._". Every bracketed relabel and the new status line carry "unaudited, pending delta audit"; most brackets also cite the merged file.

## Notes (non-blocking)
- R3's "moot for OH1 v4" is the active admin's reading, not c4's: true on the record (OH1 v4 rev 3.1 L1 uses MEMORY_GAIN §7, distribution-free), but c4's OWNER QUESTION and R9's OWNER QUESTION should both be listed for the owner's next report (coordinator).
- STATUS.json has no history record for OH1's on hold → active move (OH1 v4); coordinator's file.
- theory/MEMORY_GAIN.md L3 at HEAD still cites the old inbox path, but the working tree already has an uncommitted fix to `…/inbox/merged/…` (git status: M bs_optimizer/theory/MEMORY_GAIN.md). Once that is committed, the "Citation to update" bullet in ON_HOLD #p3 (L47) is stale and should be dropped.

VERDICT: FIX
1. ON_HOLD OH1 status, T3c record: state the executed order of every pre-run step (smoke 12:02 before T6 12:06–12:08, contrary to contract L208–L210; T3c 12:46 after the CE runs) and whether the L209 "pre-run check" ran; the CE reading is unchanged either way.
2. INDEX.md L2: "25 contracts plus README.md" → "23 contracts/errata, README.md and INDEX.md (25 files)".
3. INDEX.md L29 and L39: p7_item2's RUNS.md row is committed (b8ea95f); only its SCORED line is pending.
SIGN gate=HOUSEKEEPING role=active rule=DELTA verdict=FIX by=active_admin:am items=2,5

## Fix check (active_admin:am, separate fork, did not write the fixes), HEAD c4ca41b
RULES_AT: 1919c28 HEAD: c4ca41b FRAME_DIFF: read
(Frame diff read: CHARTER +1 line, node 62316800 approval record; SWARM_SETUP §0c, standing jobs by housekeeping forks. Neither changes this check.) Text-only check per SWARM_SETUP §2a; R-H0p on the changed lines: PASS (dates, order and file facts only; no theory object, estimate or end-loss claim).
- Fix 1, ON_HOLD L37 executed order: CONFIRMED. Every time matches node/done.txt: smoke L53 12:02:32–12:03:14; T6/T3c refused exit 77 at 12:03:44–47 (L61–63, L69; reason: smoke unscored); T6 a1–a3 L72–75 12:06:19–12:08:20; CE a1_s5 L87, a2_s5 L89, a3_s5 L91, a1_s6 L96, a2_s6 L102, a2_s7 L110, a1_s7 L112 (7 runs, last 12:41:30); T3c L114 12:46:38–12:47:46. "L209 pre-run check: no record" holds: bso_OH1_v4_T6/ce_s5_a*.log and bso_OH1_v4_ce_smoke/smoke_a1_s5.log are 9-line logs whose only gain mention is the ARM config line (gain=ppool); nothing prints g_t against the contract's bands (rev 3.1 L105–107: arm 9 0.033–0.270, F5 0.046–0.224). Non-blocking: the T6 JSONs (res[0].diag, 10 entries: k, eta, chi, rho_hat_rt, capped) hold a chi series, so the comparison can still be made after the fact; the text's "no record" refers to the check, not the values, which is correct.
- Fix 2, INDEX.md L2: CONFIRMED. active/inbox has 25 files: 23 contracts/errata, README.md, INDEX.md.
- Fix 3, INDEX.md L29/L39: CONFIRMED. RUNS row for p7_item2 at knowledge/RUNS.md L382 (b8ea95f); SCORED line at P7_theory.md L245 (71664c4): "(o) edge-bound late missed" with R-H2b cause (1) not ruled out (CG iterate); INDEX's "(o) interior late" is the measured outcome, consistent.
- Scope: git status shows only ON_HOLD (M), the two moves (byte-identical, b848cf3a…, d1e93444…) and INDEX.md (new); no pinned file touched. Every non-empty line of HEAD's ON_HOLD survives in the new file (script; old L36 kept verbatim after the "Earlier status" label, as audited). debt_check lists no non-pinned active debt.
VERDICT: CONFIRMED
SIGN gate=HOUSEKEEPING role=active rule=DELTA verdict=CONFIRMED by=active_admin:am items=fix1,fix2,fix3
