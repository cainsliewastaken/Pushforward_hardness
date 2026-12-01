# DSCOUT (design scout rev 1.3) — closed admin master fork (closed_admin:cm), 2026-11-30, structural review, first round
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1609_active-admin_design-scout-rev1.3.md, md5 437e061ab98567867ff9146bf0f28f71 (checked, 56 lines). Brief: COORD term 2 (socket 1946880, checked against ROSTER.json at HEAD ce42e02).
RULES_AT: 1919c28 HEAD: 5589c3b FRAME_DIFF: read
(Frame diff 1919c28..HEAD read in full: CHARTER appendix +12 (incl. L401 "R is not the focus", L409 owner answers on the design scout, "Structural vs wording vs code", "Do not optimize for one problem"); SWARM_SETUP §0c and §0 "Who starts masters". Applied here: findings are marked STRUCTURAL (blocks) or WORDING (never blocks). node/note_lint.py does not exist at HEAD, so it was not run.)

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim; source $SCRATCH/hn_logs/held/masters/closed/RULINGS.md)
- L9: - **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
- L21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
- L23: - Batch: the step is computed from the batch; the full dataset is used only by the theory, to judge a step once it is fixed. The full kernel and the uncertainty on each true kernel mode are taken as known ("left as an infinite series on the moments"). No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data.
- L24: - Status: the best step is "a theoretical object that can't ever be computed. its just the guide for design decisions". The infinite series fits the whole space; practical optimizers are compared with the expansion truncated where appropriate, since no momentum or preconditioner models all the higher-order terms. That is a limit of computation, not of the theory.
- L189: - The per-mode form of the expected residual for cross-entropy.
- L191: - Anything about more than one step or about the final loss.
- L9 OBEYED: "Cap: always the edge of R by a rough labelled estimate (E10; L401)" (scout L15); no fraction, ball or damping is an input.
- L21 OBEYED as labels, with WORDING W4: order-1, kernel-at-θ objects (Thm 5W target, O4, M2 transport) are design truncations, not theory results; two are marked "[exact]" without their truncation labels.
- L23 OBEYED: the 5W per-direction weighting is "a design choice, not the theory's step" (L14, L21–22, L56), the owner's answer CHARTER L409; per-direction / single-reading gains are removed and their per-mode-trust use is left as OWNER QUESTION 3 (L30, L43); Gaussian constants as OWNER QUESTION 4 (L43).
- L24 OBEYED: candidates are practical truncations ranked by predicted one-step share ÷ cost; none is called the best step.
- L189 OBEYED: cited in Lookups (L46); the CE gain columns are tm3's facts-based one-step predictions, not a CE per-mode theorem.
- L191 OBEYED: "end loss (§8 L191)" left open (L9); D3 "end loss not predicted (F17, L191)" (L24).
- Owner decisions: no bar (MF3 "references, not a bar", L10) OBEYED; "Do not optimize for one problem" (L2 single-problem label, BENCH2 re-rank) OBEYED; R not the focus (L15 rough R, order-32 test not used; L401) OBEYED; lagged reuse labelled (L15; L393) OBEYED.

## R-H0p (whole document): PASS
1. Why question (L2): which cheap combination of memory × operator × refresh × scale comes closest to the batch best step (Theorem 10) per flop. A design-prioritisation question; no theory object is offered as an option. Allowed.
2. Decision (L5–6): which 2–3 designs get contracts next; ordering "contract now / after an owner answer / not cheap / not at scale". A priority judgement, no runs (L2 "No runs are proposed here"). Allowed.
3. Ranking rule (L33): tm3's predicted one-step share ÷ cost with the cap carried; labelled single-problem and facts-based (L18, L32). Not a bar, not a theory claim about end loss. Allowed.
4. Cap (L15): the edge of R by a rough labelled estimate, carried between refreshes as a labelled lagged stand-in with its lag error measured (L393, L401). The cap is not an option. Allowed.
5. Memory axis M-c (L14, L21–22): the 5W weighting is a labelled design choice under the owner's yes (CHARTER L409). Allowed. M-b, M-d: theory-backed truncations (Thm 5, DESIGN M2). Allowed.
6. Removed items (L30): per-direction or single-reading gains, removed because the theory decides against them (MEMORY_GAIN Thm 1, Prop 2, Cor 4); not presented as a measured failure. Allowed.
7. "Owner hold dropped" (L36, L40, L56): the hold was the OWNER QUESTION on the 5W per-direction weighting (scout rev 1.2 "D4, D2 (held)", L52). The owner's answer is on record and committed: CHARTER L409 "(1) "yes": a design may use MEMORY_GAIN Theorem 5W's per-direction (curvature-weighted) weighting of the gain, labelled as a design choice and not as the theory's step ... unblocks scout candidates D2, D4". Theorem 5W is merged (theory/MEMORY_GAIN.md L22, §10, commit f7ce376). PASS.

## R-H0c per candidate: NOT_DONE_BEFORE (the scout itself proposes no runs; each candidate becomes its own contract with its own R-H0c)
| id | touches | verdict | note |
|---|---|---|---|
| D4 (M-c × SOAP × 10 × O4) | OH5 (measured per-tensor gain, on hold); OH1v4 derived gain; OH1v5 (on hold; STATUS next: "settle: MSEgap result; theory ruling on whether Theorem 5W changes the gain target; then a redesigned item-0 statistic") | not a repeat: the 5W loss-target gain was never run (5W merged 2026-11-30) | WORDING W3: D4's first measurement (Thm 5 vs 5W targets) is the theory ruling OH1v5's settle condition waits on; cross-reference so the two are not run twice |
| D2 (M-c × polar × O4) | MF3 (Muon tuned), Tb (group split), R9 | not a repeat: no Muon run with a derived gain | — |
| D6 (GN-diagonal transport × SOAP × O4) | OH2, OH3 (transport, on hold); OH1 v5's full-GN transport arm (on hold) | not a repeat: published SOAP, bug fixed, O4 scale, GN-diagonal estimator (L37 "Differs from OH2/OH3: published SOAP, bug fixed, O4 scale, GN-diagonal transport (no extra pass).") | WORDING W2: also state how D6 differs from OH1 v5's full-GN transport arm, and that a one-step D6 does not settle OH2/OH3 (their settle condition: "the bug fixed, on published SOAP, and a stability prediction from the coupled picture, tested at 3 seeds", ON_HOLD L84; closed notes OH2 items 2–3: bug vs instability, unit check against M2) |
| D3 (M-a × SOAP × 10 × O4) | A5 (done; F16, F17: SOAP late CE steps short of the line optimum; tail oracle worse end loss), F3, OH6 (derivative-of-gap solve of SOAP's settings, on hold) | not a repeat: O4's order-1 closed-form η* along SOAP's direction, early and late, against the fixed rate (A5 measured the real-loss line optimum; OH6 solves SOAP's settings by T1) | WORDING W1: Lookups "Tried before" (L46) omit A5 and do not state D3's difference from A5 and OH6; F17 is cited only in the gain column (L24) |
| D1 (M-a × polar × O4) | MF3, R9, Tb | not a repeat | — |
| D7 (M-b × SOAP × O4) | OH1 v4 CE (pooled gain, tie +0.0043), OH5 | "after MSEgap" (L26): waits on the open why-task; no repeat proposed now | — |
| D5 (K CG × SOAP) | F20 corner b/c (CG), E9 | "after a memory row" | — |
| D8 (OH1 line) | OH1 / OH1 v1–v5 (on hold) | not contracted ("not cheap") | WORDING W5: say this is a priority judgement only; OH1 and OH1 v5 stay on hold with their settle conditions (closed/SUMMARY: OH1's old closure reason was a cost argument, not a theory explanation); also reconcile "≈ 80× (CE)" (L28) with L5's "~250 F/step CE" on the stated cost basis |
| D9 (low-rank GN) | none | not at LLM scale (charter: memory per parameter) | — |
| removed: per-direction / single-reading gains | OH1-r3 pi1 miss; MEMORY_GAIN §7 item 4 | removed because the theory decides against them, not closed by a run | — |
Also checked: closed/README.md C6, C8–C11 and closed/SUMMARY.md "What must not be repeated": no candidate uses bso.py's SOAP as a baseline (C6), tunes SOAP's settings by the derivative as the method (C8), studies the root test's stability (C9) or certifies R's edge (C10; L15 "the order-32 test ... is not used"). C11 D1 (published SOAP's v re-sorted, not rotated) bears on D4/D3/D6's SOAP-basis readouts at contract time, not on the scout. P5 (on hold for want of a "why"): every recommended candidate states its why (L37–39; D4/D2 via L36). P4 merged into P7: P7 items cited (L10, L46).

## Row
- R-H9 (closing): no closure language. Removed and "not cheap"/"not at scale" items are priorities, not moves to closed/ (see W5). PASS.
- R-H14 (loops): DSCOUT is a new item (STATUS.json "proposed"; L46 "Movement: new item; stuck loop: no"); no item is moved between directories. PASS.
- R-H5 (Lookups present and accurate): present (L45–46). Held items' differences stated for OH2/OH3 and OH5 (L11, L37). Gaps W1–W3 are citations and cross-references; under the owner's "Structural vs wording vs code" rule they are WORDING. PASS.
- R-H1 (object identity): M-c labelled "a design choice, not the theory's step" (L14); E11's ê "a readout, not a prediction" (L14); candidates are never called the best step; tm3's predictions cited as an inbox file, not theory/ (L9, L46). PASS.
- R-H3 (truncations): orders, refresh and lag are parameters (L14–15); WORDING W4: "M-c is the order-1 loss target [exact, Thm 5W]" (L21) should carry MEMORY_GAIN L22's label "[exact for the stated weighted objective; truncation: order 1, R dropped, kernel at θ; scalar gain per tensor]", and D6's "[exact]" (L23) the order-1 transport label (M2 gives the order-k form). PASS (labels only).
- R-H4 (baseline/reference): costs relative to published SOAP (6.255e8 flops/step = 1×), Muon and Adam as references (L16); MF3 "references, not a bar" (L10). PASS.
- R-H11 (seeds/states): F20 labelled "CE, 1 seed, preliminary" (L10); gain column "CE, 1 seed" (L18); "Single-problem" (L2, L32). The ranking is a priority order, not an explanation or a closure. PASS.

## Findings
STRUCTURAL: none.
WORDING (non-blocking; apply at the next revision or in each candidate's contract):
- W1. D3: add A5 (F16, F17) to "Tried before" (L46) and state D3's difference from A5 (real-loss line optimum) and OH6 (T1 settings solve).
- W2. D6: state its difference from OH1 v5's full-GN transport arm, and that a one-step D6 does not settle OH2/OH3 (ON_HOLD L84 settle condition; closed notes OH2 items 2–3).
- W3. D4: cross-reference OH1v5's settle condition (STATUS "theory ruling on whether Theorem 5W changes the gain target") so the Thm 5 vs 5W measurement is done once.
- W4. Labels: L21 "[exact, Thm 5W]" → MEMORY_GAIN L22's full label (order 1, R dropped, kernel at θ, scalar per tensor); L23 D6 "[exact]" → order-1 transport label.
- W5. D8: say "not cheap" is a priority judgement only (OH1, OH1 v5 stay on hold); reconcile "≈ 80× (CE)" with L5's "~250 F/step CE" on the stated cost basis.

VERDICT: PASS
QUOTE: bs_optimizer/active/inbox/2026-11-30_1609_active-admin_design-scout-rev1.3.md | No runs are proposed here
QUOTE: bs_optimizer/active/inbox/2026-11-30_1609_active-admin_design-scout-rev1.3.md | Differs from OH2/OH3: published SOAP, bug fixed, O4 scale, GN-diagonal transport (no extra pass).
QUOTE: bs_optimizer/closed/SUMMARY.md | No closure from one seed, an untuned or re-implemented baseline, or a setup with an open bug.
R-H0c: NOT_DONE_BEFORE
SIGN gate=DSCOUT role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=437e061ab98567867ff9146bf0f28f71 items=R-H0c
ROW: PASS
SIGN gate=DSCOUT role=closed rule=ROW verdict=PASS by=closed_admin:cm contract_md5=437e061ab98567867ff9146bf0f28f71 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11

## Rev 2 re-sign (closed admin cm fork, 2026-11-30): design-scout-rev2.md, md5 4f1013dc4a5c9e6634bb2ebad749e387 (diff from rev 1.3, 437e061a)
RULES_AT: 1919c28 HEAD: 6e70ddf FRAME_DIFF: read
Frame diff read (CHARTER +12, SWARM_SETUP +29): incl. "Structural vs wording vs code", CHARTER L409 owner answers (5W weighting a labelled design choice), §0c standing jobs. No change to BEST_STEP, AUDIT_RUBRIC, WORKER_GUIDE.

Changes (classified by the owner's rule, CHARTER appendix "Structural vs wording vs code"):
- C1 STRUCTURAL (rev 2 CHANGES 1): D2 moved to "needs a statement first" — "**no target:** Thm 5W assumes d̃ = −G̃⁺m linear in m; the polar step is not" with the condition "needs a statement first (theory/inbox: e.g. the polar map linearised about m, with its error)". R-H9 PASS: held with a stated revive condition, no closure language, still in the table and in the order (last). R-H0c PASS: no new repeat. R-H0p PASS: a theory statement's hypothesis (linearity in m) checked against the design, not a theory object made an option.
- C2 STRUCTURAL (rev 2 CHANGES 2): ranking rule replaced (rule (i)–(v)); F20's 0.954 restated "an upper limit with full-data information, not a gain"; per-candidate gain [open]; new order D4, D6, D3, D1, D7, D5, D2; recommended now D4, D6, D3. R-H0p PASS: no estimate stated as a gain, no bar (MF3 "references, not a bar"), no §8 claim (end loss "not predicted (F17, L191)"). R-H9 PASS: D8 "not cheap (priority only; OH1, OH1 v5 stay on hold with their settle conditions)"; D9 "not at LLM scale" is a scope class, not a closure; nothing moved to closed/. R-H11 PASS: F20 "CE, 1 seed, preliminary"; M-b MSE "2 seeds"; MF2 rows "not yet a fact" (RUNS L448–449 checked). R-H0c PASS: D4's first measurement is cited as the same as OH1 v5's settle condition, "done once, cited by both" (STATUS OH1v5 "theory ruling on whether Theorem 5W changes the gain target" checked) — no duplicate measurement.
- C3–C5 WORDING (truncation labels, cost restatement F = 1.51e8, SOAP 4.14 F, r_lin error rows, MF2/R10/R11, L = 10 a default, seed counts, cross-references): no audit needed; checked for R-H0p only — PASS. Cost ratios consistent: 250 F / 4.14 F ≈ 60×, 1075 F / 4.14 F ≈ 260×. MF3 commit 890dc90 exists.

Rev 1.3 WORDING items:
- W1 addressed: D3 "Differs from A5 (an oracle on 1024 fresh sequences; F17: its end loss rose) and OH6 (T1 settings solve)"; A5 (F16, F17) in Lookups.
- W2 addressed: D6 differs from OH1 v5's full-GN transport arm; "A one-step D6 does not settle OH2/OH3, whose settle condition is ... (ON_HOLD L84, L97)" — L84/L97 checked at HEAD; the child contract must address the stability prediction.
- W3 addressed: D4 cross-referenced to OH1 v5's settle condition.
- W4 addressed: D4, D6 "[exact for Φ₁; truncation: ...]".
- W5 addressed: D8 "priority only"; 80× replaced by ≈ 60× CE, ≈ 260× MSE, consistent with L5.
rho_of overflow-fix proposal: not in this document (code; the code auditor's).

R-H0p (changed lines): PASS. R-H0c: NOT_DONE_BEFORE. Row R-H9, R-H14 (new item, no move), R-H5 (Lookups now cite A5, R9–R11, MF2 rows), R-H1, R-H3, R-H4 (no baseline claim), R-H11: PASS. STRUCTURAL findings: none. WORDING: none new.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1614_active-admin_design-scout-rev2.md | No runs are proposed here
QUOTE: bs_optimizer/active/inbox/2026-11-30_1614_active-admin_design-scout-rev2.md | A one-step D6 does not settle OH2/OH3
QUOTE: bs_optimizer/active/inbox/2026-11-30_1614_active-admin_design-scout-rev2.md | not cheap (priority only; OH1, OH1 v5 stay on hold with their settle conditions)
QUOTE: bs_optimizer/closed/SUMMARY.md | No closure from one seed, an untuned or re-implemented baseline, or a setup with an open bug.
R-H0c: NOT_DONE_BEFORE
SIGN gate=DSCOUT role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=4f1013dc4a5c9e6634bb2ebad749e387 items=R-H0c
ROW: PASS
SIGN gate=DSCOUT role=closed rule=ROW verdict=PASS by=closed_admin:cm contract_md5=4f1013dc4a5c9e6634bb2ebad749e387 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
# format: DECISION from DSCOUT_active.md (no verdict change; contract carried 4f1013dc -> 9f78d681 wording only, 4305bbc), 2026-11-30
DECISION: which 2–3 designs get contracts next, after OH1 (~250 F/step CE ≈ 60× SOAP, ~1075 F/step MSE
