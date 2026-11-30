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

---
## Check of routing proposals 2026-11-30_1301 (active_admin:am, separate fork, did not write them), HEAD 59a27a2
File: bs_optimizer/active/inbox/2026-11-30_1301_active-admin-am_routing-proposals.md (92 lines, uncommitted). A check of proposals before they go to the owner, not a four-admin task audit.
RULES_AT: 1919c28 HEAD: 59a27a2 FRAME_DIFF: read
(Frame diff read: CHARTER node rule (new allocations need the owner's yes; release when idle); SWARM_SETUP §0c, incl. "The active admin answers each request (open a task, or say why not, for the owner)". The §0c line is what makes the proposal's "not needed now" entries a valid answer form, provided they go to the owner.)

### 1. R-H0p on every proposal and every "not needed now" entry — FAIL (one item, (b))
- **(b) / T-c misstates the cause and attributes it to the theory.** L79: "The theory already says why e(L) and the realised decreases part ways ... (ESTIMATORS E10 item 3). Late, the steps are edge-bound, so an excess measured on the unconstrained order-1 ray beyond R is not the loss the capped step gives up." The measurements say otherwise for the lagged directions: SCORED p7_item2 (P7_theory.md L245, 71664c4) "(ref) edge-bound at 400/500/550, (o) interior at 500/550"; P7_theory.md L227–L235 at k = 550: "Neither direction is capped (cap_set false ...)", and the theory note's reading is "The excess is dominated by low-curvature components that the line scale removes. So e(L) bounds the error of the operator's object, not the realized one-step decrease" — the line scale (O4), not the cap. So the gap is not explained by E10 item 3 at the states where L is decided (500, 550), and "the theory already says why" presents an interpretation (and the wrong mechanism) as a theory result. T-c's why question at L81 ("small because the cap binds, or because the CG stand-in hides it?") omits that third, measured-consistent reading.
- L80 "a measure that is 10× too conservative" is stated as a fact; the factor is the hypothesis T-c would test.
- Other entries PASS: no bar or ranking (a4 cites CHARTER L392 and declines a ranking); the cap is never an option (T-a keeps "the owner's factor 2 on ρ", L24; T-c "the cap stays the edge-of-R estimate", L87); estimates labelled (L21 "an estimate without an error bound against R"; T-c label L82); spreads not bounds (L26); no end-loss theory claim (L15, L38, L63); a7 defers to the pending owner decision (L50); P5 hold respected (L38). Minor label: T-a L22 "the root-test estimate puts 40–480× outside R" reads as a statement about R; L21 itself says it is not established (text fix).

### 2. R-H00 for T-a, T-b, T-c — FAIL (text)
- Each names a decision, a precision and an effort with a reason (T-a L23–L28; T-b L61–L66; T-c L84–L86) and a why question (L22, L60, L81). **None states a stop condition** (WORKER_GUIDE §4 Decision block: "Stop condition: the result that is good enough for that decision").
- T-c L84 "up to 30 if the capped error stays under the contract's 0.2" replaces the signed L rule (contract ecec34f6 "L is the largest lag with e(L) < 0.2", e(L) "[theory: O3; Φ₁, R dropped]"); that is a P7 contract revision for the four admins and should say so.

### 3. R-H0a–c answers — T-a PASS (text), T-b PASS (text), T-c FAIL
- **T-a:** rescope of A1-T-rootlin (L27) is right: active/A1-T-rootlin.md L1 asks for F2's and F8's points against $\hat m$ and STATUS.json's entry says "rescope ... compare the linearised edge with exact source zeros". Not answered elsewhere: F21 (knowledge/soap/FACTS.md L496) is "Estimate-relative ... ρ̂_ref ... is never R" — no 1/m̂ comparison; no $\hat m$ fact at MSE states (grep). Text fixes: cite F21 in R-H0b; say the rescope drops A1-T-rootlin's certification (argument-principle counts, monodromy, A1-T-rootlin L34) because factor 2 is the needed precision (R-H2a). Facts quoted check: F15 L369–371 medians 40.9 (fine) to 484 (failing); m_P/m_B 0.458–1.720 (L375); OH1 v4 rev 3.1 L55 "328 / 217 / 100 of 600 on MSE".
- **T-b:** MF1 label checks (knowledge/muon/FACTS.md L24: 1.4028/1.2581/1.2105; 13.4774/7.0011/3.4709; "MF1 is not a tuned Muon"); lr_M range 1.3314–1.4359 (L53, L55). Timing after MF2 (P6 rev 7 BLOCKED) right. Text fix: label "the full-information order-1 ray restricted to that group" (L60) as a stand-in [truncation: order 1; cap as used].
- **T-c:** numbers check against bso_P7_item2/out/results.json item2.<k>.L: k=500 e(10)=0.180, e(30)=2.298, e(100)=88.6; dec_F avg 0.001446/0.001604/0.001684/0.001349; per flop 3.83e-13 vs 1.34e-13 = 2.85×, L=100 5.7×; k=400 e(5)=0.234, e(30)=30.9; k=550 e(30)=0.444. One wrong: L76 "residual 0.12–0.25 (0.6–0.8 at L = 100)" — at L=100 the residual is 0.71/0.63/0.41 at k=400/500/550 and 2.03 at k=150. The proposal does not cite the theory master's held identity (held/masters/theory/housekeeping_2026-11-30.md L44: scaled excess ½ d_GNᵀGd_GN(1 − cos²_G(u, d_GN)), "to be submitted to theory/inbox and audited before use") — correct not to rest on it (WORKER_GUIDE §1(b)), but T-c's quantity ("capped excess") follows the cap reading of fix 1; the measured-consistent quantity is the excess after O4's line scale, measured directly under G_k (the identity may be cited only once merged).

### 4. "Not needed now" against charter §6 — PASS
- knowledge/SUMMARY.md L47–L55 has 9 bullets; the proposal covers each once (a1–a9). Under §0c the active admin may "say why not, for the owner".
- a1 (L15–L16: no design decision sets a rate; reruns would re-measure; a checkable revive trigger), a3 (L34: scale from O4/O5, stage 2a re-measures without a why), a4 (L38: a ranking, P5 hold, CHARTER L392/L396), a5 (L42: labels already carry "preliminary"), a6 (L46–L47: Theorem 12 gives a state-dependent gain, CE per-mode form not proved §8 L189; F5's exponent note checked, knowledge/soap/FACTS.md L116, "F5's numbers are not materially affected"; size measured by OH1 v4 arms 1–2), a7 (L50: owner decision pending): each names why no plausible outcome changes a current decision. Stale: L33 and L92 say STATUS.json marks A3 done; corrected in f41b581.

VERDICT: FIX
1. (b) L79–L81 and T-c: drop "The theory already says why ... edge-bound"; state the measured facts ((o) interior at 500/550, cap_set false at 550; (ref) edge-bound) and the theory note's line-scale reading (P7_theory.md L230–L235) as an interpretation; recast T-c's why question and quantity as the excess after the line scale under G_k (measured), cap check secondary, the held identity cited only after it is merged into theory/; drop "10× too conservative" as fact.
2. Stop conditions for T-a, T-b, T-c; T-c says that a capped/scaled L rule is a P7 contract revision for the four admins.
3. T-a: L22 "beyond the root-test estimate of the edge" (not "outside R"); cite F21 (estimate-relative, no 1/m̂) in R-H0b; the rescope drops the old certification (R-H2a, factor 2).
4. L76: CG residual at L = 100 is 0.41–0.71 late (2.03 at k = 150); T-b L60: label the per-group order-1 ray a stand-in; L33/L92: A3's STATUS already corrected (f41b581).
SIGN gate=HOUSEKEEPING role=active rule=DELTA verdict=FIX by=active_admin:am items=1,2,3

## Check of routing proposals rev 2 (active_admin:am, separate fork, did not write it), HEAD e8fbc4b
File: bs_optimizer/active/inbox/2026-11-30_1301_active-admin-am_routing-proposals.md, rev 2 (119 lines, untracked). Fix list checked against: the section "Check of routing proposals 2026-11-30_1301" above (items 1–4). A check of proposals before they go to the owner, not a four-admin audit.
RULES_AT: 1919c28 HEAD: e8fbc4b FRAME_DIFF: read
(Frame diff read: CHARTER node rule; SWARM_SETUP §0c, standing jobs by forks, incl. "The active admin answers each request (open a task, or say why not, for the owner)" and the knowledge R-S2 coverage rule (COVERED:/REQUESTED:).)

### 1. R-H0p on the whole revision — PASS
- No bar or ranking: a4 (L50–L52) declines the ranking (CHARTER L392); T-b is framed as a design question (L75).
- The cap is never an option: T-a works at the owner's factor 2 (L36, CHARTER L397); T-c "the cap stays the edge-of-R estimate (not an option)" (L107).
- Estimates are labelled: T-a L33 "an estimate without an error bound against R"; L34 "beyond the root-test estimate of the edge" (fix 3 applied); T-c's quantity is "[truncation: order 1; Φ₁, R dropped]" (L101).
- No spread is called a bound (L39 "spreads, not errors").
- Nothing about more than one step or the end loss is stated as theory (L12, L52, L77).
- The owner decisions hold: a7 does not pre-empt C11 (L63–L64); P5's hold is respected (L52).
- The held e(L)/scaled-excess identity is explicitly not relied on and "may be cited only after it is merged into theory/" (L101).
- The theory master's line-scale reading is given as "an **interpretation**, not a theory result" (L95). Fix 1's R-H0p item is resolved.

### 2. Full check of T-c — FAIL (text; method sound)
- **Premise against the data.** I checked against $SCRATCH/hn_logs/bso_P7_item2/out/results.json (RUNS.md L382) and P7_theory.md L219–L235.
  - (ref) is cap-set at 400/500/550, with m32 0.983/0.986/0.987.
  - (o) is interior at every L at 500 (m32 0.670/0.675/0.674/0.449/0.310) and at 550 (0.458/0.456/0.452/0.454/0.209); cap_set is false at every L at 550.
  - L91 and L95 state this correctly.
  - **Omission at k = 400:** (o) L = 0, 5 and 10 are all cap-set there (m32 0.989/0.981/0.983, "cap-set (at 0.999 rho_hat_32)"), and only L = 30 and 100 are interior (0.672/0.308). L91 names only L = 0. T-c puts k = 400 in its solver grid (L102), where the cap does change across L, so a scaled excess "R dropped" is not the realised step there.
- **Numbers.** All match results.json item2.<k>.L:
  - k=500: e 0.0369/0.1798/2.2982/88.61; dec_F avg 0.001446/0.001604/0.001684/0.001349; per flop 3.83e-13/1.34e-13 = 2.86× (written 2.85×); L=100 5.73×.
  - k=400: e(5) 0.2343, e(30) 30.86; avg 0.002469/0.002665/0.002899.
  - k=550: e(30) 0.4439; avg 0.000708/0.000722/0.000779.
  - CG residuals: late 0.117–0.253 at L ≤ 10; 0.178–0.399 at L = 30; 0.407–0.712 at L = 100; 2.031 at k = 150, L = 100.
  - dec_F at k = 500: L=30 1.646e-3 ± 2.4e-4 against L=0 1.446e-3 ± 2.9e-4.
  - L105 "≈ 1.8e13 flops of solves per state, contract L138": correct as the contract's figure for 5 × 250 products.
- **R-H00.** Present:
  - decision: L for the late-phase design (L103);
  - precision: ±20%, contract L19 (L104);
  - effort: small (L105);
  - stop condition (L106);
  - why question: three readings (L100).
  - Defects:
    - (a) The solver line (L102: k = 400 and 500; L ∈ {0, 10, 30}) and the stop condition (L106: k = 500, 550 and 400; L ∈ {0, 5, 10, 30}) disagree. L102 also omits L = 5 at k = 400, which is the marginal lag there (e(5) = 0.234).
    - (b) "Effort: small … It may need the (o) directions recomputed" understates it. out/tensors/ is empty (u_L not saved), so they must be recomputed. Reaching residual < 0.05 from 0.12–0.25 at 250 iterations needs more CG iterations than the contract's 250-product figure, and that cost is not estimated.
- **Needed? (R-H0a–c): missing for T-c.** T-a (L38–L40) and T-b (L77–L79) have one; T-c has none. Checked:
  - R-H0a: DESIGN O3 + O4 give the scaled excess as a computation. The held identity (held/masters/theory/housekeeping_2026-11-30.md L44, ½ d_GNᵀGd_GN(1 − cos²_G)) would make it closed-form once merged. So T-c is a computation of what O3/O4 give, not an experiment, and it should say so.
  - R-H0b: results.json records e(L), dec_F, s, m32 and O3_excess (unscaled), not Φ₁ at the scaled point. RUNS.md L382 is the row.
  - R-H0c: none in closed/; the P7 items are the predecessors.
- **Framing.** Correctly a P7 contract revision (rev 4) for the four admins: L99 cites the signed rule "L is the largest lag with e(L) < 0.2" (contract ecec34f6 L19, checked; md5 matches).

### 3. Other fixes, text-only — PASS with one new text item
- Fix 3:
  - T-a L34 "beyond the root-test estimate of the edge";
  - F21 cited (L39; knowledge/soap/FACTS.md L496, "against the order-32 pool-and-batch root test"; estimate-relative, no 1/m̂);
  - certification dropped (L37, A1-T-rootlin L34). All applied.
- Fix 2: stop conditions are present for T-a (L42) and T-b (L81).
- Fix 4:
  - CG residuals corrected (L92; values above);
  - T-b's ray labelled "[stand-in: order 1; restriction to one parameter group's block; …]" (L74);
  - A3 line updated to "proposed, stage 2a NOT run (f41b581)" (L47; STATUS.json A3 matches).
- **New, T-a stop condition (L42) against its method (L41):**
  - The stop condition requires "each of F2, F8 and AF1 is marked stands or falls", but the method lists only "F2's and F8's points" (L41) and no Adam states.
  - R7's Adam half is "not needed now" (L18), and whether AF1's Adam states exist is not said.
  - "Stop when that verdict holds" reads as stopping only on "within factor 2"; it should stop when the verdict is recorded, either way.

### 4. R1–R8 mapping — PASS
- I read each R# in 2026-11-30_1303_knowledge-admin-km_R-S2-requests.md (L9–L47).
  - R2 → T-a covers its design-relevant part; the optimizer comparison is declined with reasons (L13).
  - R7 → T-a for the SOAP half and the old linearised facts; the Adam half is declined (L18).
  - R8 → T-b answers its "which parameters ... make its rate dominate, or why" (L74).
  - R1, R3, R4, R5 and R6 are "not needed now", each with a §6 reason: no decision sets a rate; a ranking with P5 on hold; labels already preliminary; Theorem 12 gives a state-dependent gain with F5/AF2 as stand-ins; owner decision C11 pending. Each names why no plausible outcome changes a current decision.
- Counts L20 are right: 2 + 1 + 0 + 5 = 8.
- The request file's L7 confirms a3 is "COVERED: A3", not requested.
- **A4 records (for the coordinator):** confirmed.
  - STATUS.json A4 has status "proposed", while its stage reads "not created (no contract)".
  - active/A4_variant_vs_published.md L3 says "not created (charter §6 ...; supersedes the line below)" and L5 still says "proposed".
  - The STATUS **status field** is the remaining disagreement.
- Minor: L8 cites knowledge/SUMMARY.md "L45–55"; the earlier check found the 9 bullets at L47–L55.

### 5. INDEX.md — FAIL (text)
- The two new rows (INDEX diff +2 lines) are right: file, task, version, "proposals for the owner, unopened", not pinned, cited-by.
- The header count is stale. active/inbox/ now holds 25 contract/errata/proposal/request files plus README.md and INDEX.md (27 files; `ls`: 28 entries including merged/). L2 still says 25 files.

VERDICT: FIX
1. T-c: add a Needed? block.
   - R-H0a: the scaled excess is a computation from DESIGN O3 + O4; the held identity is not relied on until merged.
   - R-H0b: results.json (RUNS.md L382) has e(L), dec_F, s and m32 but not Φ₁ at the scaled point, and out/tensors/ is empty, so u_L must be recomputed.
   - R-H0c: none.
2. T-c: make the solver grid (L102) and the stop condition (L106) name the same states and lags, and include L = 5 at k = 400. State the cost of solving to residual < 0.05: more than 250 CG iterations, and the u_L recompute; not the 250-product figure alone.
3. (b) L91 / T-c: at k = 400, (o) L = 0, 5 and 10 are all cap-set (m32 0.989/0.981/0.983) and L = 30 and 100 interior. Say so, and say how the scaled excess is read at 400: with the capped scale, or 400 kept out of the cap-free reading.
4. T-a: reconcile the stop condition (L42, "F2, F8 and AF1") with the method (L41, F2's and F8's points only) and with R7's Adam half being "not needed now". Either add AF1's Adam states (and say whether they are saved) or drop AF1. Reword to stop when the factor-2 verdict is recorded, either way.
5. INDEX.md L2: recount (27 files: 25 contracts/errata/proposals/requests, README.md, INDEX.md).
Non-blocking:
- per flop 2.86× rather than 2.85×;
- SUMMARY line range L47–L55;
- A4's STATUS.json status field, for the coordinator.
SIGN gate=HOUSEKEEPING role=active rule=DELTA verdict=FIX by=active_admin:am items=2,3,5

## Check of routing proposals rev 3 (active_admin:am, separate fork, did not write it), HEAD a5300f5
File: bs_optimizer/active/inbox/2026-11-30_1301_active-admin-am_routing-proposals.md, rev 3 (136 lines, untracked). Fix list: section "Check of routing proposals rev 2" above (items 1–5). Text-only check, except T-c's Needed? block and cost, which are checked in full. A check of proposals before they go to the owner, not a four-admin audit.
RULES_AT: 1919c28 HEAD: a5300f5 FRAME_DIFF: read
(Frame diff read: CHARTER node rule; SWARM_SETUP §0c, the standing jobs and R-S2 coverage. Nothing in it touches this check beyond §0c's "the active admin answers each request".)

### R-H0p on the changed lines — PASS
- L101–L102: the scaled excess is "[truncation: order 1; Φ₁, R dropped]", measured against the current kernel (CHARTER L393). At k = 400 the capped scale is labelled "cap-set" and reported apart from the cap-free reading.
- L104: the held identity is "not relied on until merged into theory/" (WORKER_GUIDE §1(b)).
- L117: the cap stays the edge-of-R estimate. L118: L = 10 is labelled preliminary. No end-loss or multi-step claim; no bar.

### Fix 1, T-c Needed? block (full) — PASS
- R-H0a (L104): DESIGN O3 (the G-norm error equals the excess of the order-1 objective) plus O4 (the closed-form scale along u) give Φ₁(η*u) at any u, so the scaled excess is a computation, as stated. What the theory does not decide, which of readings (i)–(iii) holds, is said.
- R-H0b (L105): results.json item2 holds, per lag, e, O3_excess (unscaled), cg_residuals at 64/250, caps.{24,32}.{m32,cap_set} and dec_F. No Φ₁ at the scaled point is stored. RUNS.md L382 is the row.
- `$SCRATCH/hn_logs/bso_P7_item2/out/tensors/` exists and is empty (`ls -A`: nothing), so u_L must be recomputed, as stated.
- R-H0c (L106): none in closed/ or on hold; predecessors P7 items 1–3. Correct.

### Fix 2, grid, stop condition and cost (full) — PASS
- L108 and L116 now name the same grid: k ∈ {400, 500, 550} × L ∈ {0, 5, 10, 30}, 12 solves, with L = 5 at 400 included.
- Unit costs, from contract ecec34f6 L136–L138:
  - a G product on 1024 sequences ≈ 1.45e10 flops; the file's 1.44e10 = 1.8e13 / (5 × 250) agrees;
  - fixed cost per direction 1.2e11 + 1.65e12 = 1.77e12; × 12 = 2.1e13.
- Flops: 12 × 800 × 1.44e10 + 2.1e13 = 1.59e14 (written 1.6e14). At the 2000-iteration cap: 12 × 2000 × 1.44e10 + 2.1e13 = 3.67e14 (written 3.7e14).
- Wall: results.json item2 seconds 229.6 / 238.1 / 225.1 at k = 400 / 500 / 550 for ≈ 4.1e13 each gives 5.6e-12 s per flop. So 1.59e14 → 890 s ≈ 15 min, and 3.67e14 → 2060 s ≈ 34 min (written 35). Item 2's total 4 × 4.1e13 = 1.64e14, so the ratio is 1–2.3×. All correct.
- Iteration count (L109): recomputed from cg_residuals.64/.250.
  - Geometric: k = 500, L = 5: 0.5564 → 0.2526 gives 633 iterations to 0.05. k = 400, L = 30: 0.8275 → 0.3985 gives 780.
  - Power law: the same pairs give ≈ 4100 and ≈ 12000.
  - Both ranges match "630–800" and "4000–12000". The uncertainty is stated, not resolved, and the 2000-iteration cap bounds the cost.
- A solve that hits the cap is reported with its residual as "not resolved", and nothing is tightened past the cap (L109, L116). Honest.
- Non-blocking: under the power-law case most solves end "not resolved"; the file leaves what follows to L118 (L = 10 stands). One clause in the stop condition ("if no (k, L) at 500/550 resolves, L = 10 stands and the rule is unchanged") would make it explicit.
- Non-blocking: L99 says "T-c (small)" and L115 "small to medium"; one wording.

### Fix 3, k = 400 — PASS
- results.json item2.400.dirs, "o L=0/5/10": caps.32.cap_set True, m32 0.9893 / 0.9811 / 0.9827. "o L=30/100": False, 0.6724 / 0.3077. L91 and L102 match.
- At 500 and 550 every "o L" is cap_set False (m32 0.670–0.675 and 0.449 at 500; 0.452–0.458 and 0.209 at 550), and (ref) is True. L91 matches.

### Fix 4, T-a — PASS
- L42: AF1 is out of scope ("no Adam states are saved"). `$SCRATCH/hn_logs/bso_diag/` holds only the 0.003 Adam logs/jsons and SOAP logs/jsons, no states.
- The stop condition fires "when that verdict is recorded, either way"; F2 and F8 are each marked stands or falls. It matches the method (L41).

### Fix 5, INDEX.md — PASS at rev 3; one count is now stale (not this revision's)
- At rev 3, the header (L2, recounted at 47aa61e) said 27 files.
- Since then the Job 3 fork added `2026-11-30_1313_active-admin-am_A1-A6-review.md` (13:14) with its own INDEX row, so the directory now holds 28 files (26 + README.md + INDEX.md). Every file has exactly one row.
- The header needs 28 when Job 3's work is checked. That is the Job 3 checker's item, not a fix to rev 3.
- The rev 3 row (L30) is right.

### Nothing else changed
- No rev-2 copy was kept (untracked file), so this was checked against the CHANGES list (L131–L136) and the rev-2 check's line references. Every line rev 2's check cited outside the five fixes reads as that check quoted it (L34, L36, L39, L42–L43, L74, L81, L91–L93, L95, L99–L101). No other change was found.

### Index line set (on CONFIRMED, as briefed)
- active/inbox/INDEX.md L31: `2026-11-30_1303_knowledge-admin-km_R-S2-requests.md` status set to "answered by 2026-11-30_1301_active-admin-am_routing-proposals.md (rev 3)", replacing "proposals for the owner, unopened; answered of record by …".

VERDICT: CONFIRMED
Non-blocking:
1. T-c stop condition: one clause for the all-"not resolved" case (L = 10 stands).
2. T-c effort: "small" (L99) vs "small to medium" (L115).
3. INDEX.md header count 27 → 28, after Job 3's file (for the Job 3 check).
SIGN gate=HOUSEKEEPING role=active rule=DELTA verdict=CONFIRMED by=active_admin:am items=1,2,3,4,5
