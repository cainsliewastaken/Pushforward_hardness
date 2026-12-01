# D4 — active admin note (am2, signing fork; not the author)

RULES_AT: 1a605cf HEAD: 39c32e0 FRAME_DIFF: read (CHARTER +9: L401–L409 incl. owner's 5W "yes" L409, node/login rules L404–L406; SWARM_SETUP +12: L49–52 structural/wording, RUN PLAN, smokes on login node, lane plan)

RULINGS:
- BEST_STEP L21 "No damping value, radius or fraction as an input ... The infinite series is the result; no partial sum is a result." — obeyed: Φ₁ is labelled a truncation (order 1, R dropped) and is a validation readout, not a result; no fraction of R; R enters only as a labelled rough estimate r_lin for classification (L21 of contract).
- BEST_STEP L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels." — the 5W per-direction weighting is a design choice the owner allowed (CHARTER L409), labelled so at contract L2; moments only, no distributional model.
- BEST_STEP L22 "the kernel is the one at the end of the step" — not touched: the contract makes no claim about the theory's step; Φ₁ with the kernel at θ is labelled a truncation.
- BEST_STEP §8 L189 (per-mode form for CE not proved), L191 (nothing about more than one step or the final loss) — obeyed: one-step only; contract L11 cites L191; MEMORY_GAIN 5W is "not a CE per-mode statement" and the contract does not claim one.

CONTRACT: bs_optimizer/active/inbox/2026-11-30_1622_active-admin_D4-5W-gain-on-SOAP-rev1.md
DECISION: whether D4 stage 2 is opened (a predictable estimator of
AUTHOR: active_admin:am2-proposer (fork)
QUOTE: bs_optimizer/active/inbox/2026-11-30_1622_active-admin_D4-5W-gain-on-SOAP-rev1.md | design choice, not the theory

## Audit (active row), md5 abf9c96228fba2e4319affd473ebde99 verified at HEAD 39c32e0
- R-H0p: PASS. Readings in BEST_STEP terms: the two targets are MEMORY_GAIN Thm 5 (g*_I = tr P/tr S) and Thm 5W §10.3(b) (tr(ΠG̃⁺P)/tr(G̃⁺GG̃⁺S)), formulas checked against MEMORY_GAIN L22 and §10 (L389ff); both are order-1, scalar-per-tensor objects, not χ_k, and the contract does not call them χ (L11, L18 label stand-ins: x on set F, P̂ = x̃x̃ᵀ oracle, G-products on 256 sequences, each with a half-split error). 5W weighting labelled a design choice (L2, CHARTER L409). No reference optimizer as a bar; SOAP is the operator under study. No end-loss claim (§8 L191 cited, L11). Single-problem label (L2, L38). R: rough estimate, labelled, "left R or unclassified" rule, non-finite = classified (L21; CHARTER L387, L390, L401).
- R-H00: PASS. Decision named (L6), precision 20% of the pooled arm's one-step decrease with a reason (L8: a smaller gain cannot pay for an estimator's added error at DSCOUT's 1.55–1.8× cost), effort small with reason, stop condition (L8). Also answers OH1 v5's settle item once. MSE leg deferred to after MSEgap (L7, L37) — correct dependence.
- R-H0a–c as proposer / Needed?: PASS. Block present (L10–14); theory-decided parts cited, not measured (formulas, Φ₁ excess, sign condition §10.4(a)); open part (size of Cov_S(w, χ) at G̃; what it buys on the real loss) correctly "not decided". R-H0b NOT_MEASURED for 5W with related facts labelled. R-H0c: OH5, OH1 v5, OH1-r3 distinguished.
- R-H5: PASS. Lookups L40–42; differences from OH5 (theory target, one-step, before any run), OH1 v5 (its settle item), OH1-r3 (pi1 excluded), OH1 v4 (CE tie with the pooled gain; D4 compares targets at oracle quantities) stated.
- R-H6: PASS. Theory statements cited with hypotheses checked (G̃ predictable given 𝓘_{t−1}: m⁻, v̂, Q saved at end of k−1, L17). Constants disclosed (L38); the 20% threshold sets the decision and is argued from cost (interim rule, CHARTER §5.4: disclosed, labelled).
- R-H8: PASS. Predictions as numbers (L24–25). Cost checked: replay 550 × 4.14 F = 2.28e3 F; per state 192 + 500 + 64 × 94 = 6.7e3 F; three states 2.01e4 F; total 2.24e4 F × 1.51e8 = 3.4e12 flops; wall ≈ 2.24e4 F / (2484 F per 50 s) ≈ 7.5 min — consistent with "8–10 min".
- R-H10: PASS with a WORDING finding (W1). RUN PLAN (L30–34): CPU smoke on the login node first, scored and RUNS row before any GPU; GPU steps advance on printed pass markers, stop markers listed; dependencies are code rules; code audit and R-H1b trace before any GPU.
- R-H13: PASS. d4_repro_ce prints REPRO OK against pinned values (L17, L32).
- R-H14: PASS. New item, child of DSCOUT; no move proposed.
- R-S3: PASS. One replay, one one-step script, three states.

Findings (none blocks):
- W1 (WORDING): L28 "or login05's GPU through runq" reads as a free option. Any GPU run, on a node or on the login node's GPU, needs the owner's yes and belongs in the coordinator's node/run plan (coordinator term 2, 2026-11-30; CHARTER L404–L406). Restate in the RUN-line note or next revision.
- W2 (WORDING): L38 "an upper limit on what any estimator of either target can buy" is not proved; P̂ = x̃x̃ᵀ is a realised-draw oracle. Say "expected to bound", or drop the claim.
- W3 (WORDING): d4_repro_ce is the replay's own pass marker on the GPU lane; SWARM_SETUP L51 asks that reproduction checks run on the login node before the node. Either add a CPU reproduction of k = 10/20 to d4_smoke_cpu (it nearly does) or label REPRO OK as the replay's pass marker. Not blocking: the marker is automatic and needs no scoring pause.

R-H00: PASS
SIGN gate=D4 role=active rule=R-H00 verdict=PASS by=active_admin:am2 contract_md5=abf9c96228fba2e4319affd473ebde99 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: PASS
SIGN gate=D4 role=active rule=ROW verdict=PASS by=active_admin:am2 contract_md5=abf9c96228fba2e4319affd473ebde99 items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: PENDING (theory tm3, closed cm, knowledge km2: no D4 notes at HEAD 39c32e0)

## Pooled-gain window T, and consolidation on rev 2 (am2 signing fork, bb85056)
RULES_AT: 1a605cf HEAD: bb85056 FRAME_DIFF: read (CHARTER L410–L412 incl. login-GPU rule L412; one pass per directory per task, bddc960)
T finding (tm3 D6 S3): D4 rev 2 uses no time window. Its pooled arms A1/A2 use g*_I = tr P̂/tr Σ̂ at oracle quantities of the state (rev 2 L20: P̂ = x̃x̃ᵀ from set D; Σ̂ from the spread of the 64 readings at fixed θ), not OH1's ppool estimator; so T does not enter D4. The window question belongs to D6's w_D ("the replay's last T readings"): the only coded pooled-gain window is OH1's ppool (bench/oh1.py L110–117 header, ppool_gain L336–377): boxcar over steps t−T..t−1, the current reading EXCLUDED (window updated after g_t is used, L434, L530), T = T* = (2(1−g)²v_pool/ġ²)^{1/3} plug-in, re-set every 'tre' steps, clipped to the steps available (L348–355; before the first re-set, all steps), i.e. MEMORY_GAIN §7 item 1–2's adaptive window (MSE-optimal T*, §4 L235; drift condition A3 L232).
CARRY-TO-RUN-NOTE: T = not applicable to D4 (no window: g*_I is the per-state oracle tr P̂/tr Σ̂ from the 64 readings at fixed θ, rev 2 L20); the pooled gain excludes the current reading — not exactly: Σ̂ includes batch b's own reading at weight 1/64, so state it or use the leave-one-out Σ̂_{−b} (WORDING); for D6's w_D the T rule must be stated (OH1 ppool's adaptive T* with current reading excluded, bench/oh1.py L336–377, or a fixed T with source); tm3 W4–W6 and km2 W7–W8 also go to the RUN-line note; cm W-a (label c* "[truncation: R dropped]"; print c* vs r_lin per state; "inside the r_lin estimate", not "inside R"), W-b (cite D3 and P7 under Tried before), W-c (the login-GPU rule is L412; L411 is the pipeline rule) also go to the RUN-line note.

CONTRACT: bs_optimizer/active/inbox/2026-11-30_1639_active-admin_D4-5W-gain-on-SOAP-rev2.md
DECISION: whether D4 stage 2 is opened (a predictable estimator of
AUTHOR: active_admin:am2-proposer (fork)
QUOTE: bs_optimizer/active/inbox/2026-11-30_1639_active-admin_D4-5W-gain-on-SOAP-rev2.md | design choice, not the theory
R-H0p on the whole rev 2 (md5 0057e81cf2247db5c0a9e52ea8215b8a, verified): PASS. Targets now carry the scale c (§10.3(c)); §10.4(a) restricted to diagonal W; the rule reads A3 − A2 at a common oracle scale c* labelled [truncation: first order]; Φ₁ statements labelled truncation; end loss §8; 5W a design choice (L409); single-problem; R a rough labelled estimate with classification; login-GPU run after the owner's yes. My rev-1 W1–W3 are fixed (CHANGES 6). Cost re-checked: 4 × (96 + 2.4e4 + 64 × 231) + 2.3e3 ≈ 1.6e5 F ≈ 2.4e13 flops. The one-pass rule (bddc960) keeps my rev-1 PASS; gate_check at HEAD has no v6 any-version rule, so I re-sign on 0057e81c.
R-H00: PASS
SIGN gate=D4 role=active rule=R-H00 verdict=PASS by=active_admin:am2 contract_md5=0057e81cf2247db5c0a9e52ea8215b8a runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: PASS
SIGN gate=D4 role=active rule=ROW verdict=PASS by=active_admin:am2 contract_md5=0057e81cf2247db5c0a9e52ea8215b8a items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
Consolidation, verified at HEAD bb85056 (committed, gate-format, on 0057e81c): theory tm3 R-H0a PARTLY_ANSWERED + ROW PASS (e55e985); knowledge km2 R-H0b PARTLY_MEASURED + ROW PASS (17abf9b); closed cm R-H0c NOT_DONE_BEFORE + ROW PASS (bb85056); active am2 (this block). DECISION substring present in all four D4 notes. No conflict. Preconditions before GPU: bench/d4_onestep.py written, code-audited, theory R-H1b trace; RUN lines from the code note; the owner's yes for the login-GPU run (L412).
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=D4 role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:am2 contract_md5=0057e81cf2247db5c0a9e52ea8215b8a items=R-H00

## Active row, delta on rev 2.2 (am3 signer fork, 2026-11-30; S-T1 and adoption of E12)
RULES_AT: 1708912 HEAD: cd747be FRAME_DIFF: read (CHARTER appendix through "structural changes after a pass")
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1810_active-admin_D4-5W-gain-on-SOAP-rev2.2.md
DECISION: whether D4 stage 2 is opened (a predictable estimator of
- R-H0p: PASS on the whole revision. Checked: "The 5W weighting is **a design choice, not the theory's step** (CHARTER L409)" (L2); gains "unclipped oracle values"; "a step not shown inside by it is \"left R or unclassified\"" (L24); end loss §8 L191 (L12); no bar.
- R-H00: PASS. Rule (L7): resolvability first, then z' = (loss_A2 − loss_A3) − 0.2·(L0 − loss_A2) against ±2 SE by E12; the 20% threshold now sits inside the contrast, so the decision is read at its stated precision (L9) with an error. New outcome "undecided" (CHANGES 2.2 b): "stage 2 not opened now; the per-state table is reported" (L7): what happens next is stated. Resolved-negative A2 decrease: reported, does not count. c* moved to set D (CHANGES 2.2 c): it changes the A2/A3 arms but not the question or the 20% threshold; it is required by E12's independence setting, and is the theory row's call for correctness.
- R-H8: PASS. Cost restated from the staged code: "≈ 4.44e5 F ≈ 6.7e13 flops ... Wall ≈ 10–15 min" (L30); moving c* to D adds no scores (x, G already from D); per-sequence logging "adds no flops".
- R-H10: PASS. "login-GPU lane (CHARTER L415 ...)", no node (L31); CPU smoke first, scored with a RUNS row (L34).
- R-H13: PASS (lane check_repro, d4_repro_ce, L35). R-H14: PASS. R-S3: PASS.
- R-H0a–c, R-H5, R-H6: PASS; Needed? and Lookups present (L11–15, L43–45); constants disclosed (L41).
ROW: PASS
SIGN gate=D4 role=active rule=R-H00 verdict=PASS by=active_admin:am3 contract_md5=2c432af8d49ce54734ca6cff09a93d19 items=R-H00,R-H0p
SIGN gate=D4 role=active rule=ROW verdict=PASS by=active_admin:am3 contract_md5=2c432af8d49ce54734ca6cff09a93d19 items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CARRIED: 2c432af8d49ce54734ca6cff09a93d19 roles=closed,knowledge | closed cm and knowledge km2 (PASS 0057e81c): revs 2.1–2.2 change the test SE (crossed design, E12), the rule's contrast and outcomes, and where c* is read (set D); none touches repeat/closure/history, and moving c* to D relies on no fact (it follows E12's independence setting; F5/OH1 v4 comparisons unchanged, L13, L23)
CONSOLIDATED: PENDING (theory tm5 delta on 2c432af8)

## Consolidation, rev 2.2 (active_admin:am3, consolidator fork; not the proposer), 2026-11-30
RULES_AT: 1708912 HEAD: 0eaed22 FRAME_DIFF: read (CHARTER appendix rules since 1708912; none touches D4's rows)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1810_active-admin_D4-5W-gain-on-SOAP-rev2.2.md
DECISION: whether D4 stage 2 is opened (a predictable estimator of g*_{G̃,c} for SOAP-basis memory, then a training run)
Rows on 2c432af8d49ce54734ca6cff09a93d19: theory theory_admin:tm5 ROW PASS (D4_theory.md L258–262, "no STRUCTURAL"); active active_admin:am3 ROW PASS (this note L67–69); closed closed_admin:cm and knowledge knowledge_admin:km2 PASS on 0057e81c, CARRIED (this note L70). No STRUCTURAL finding open in any row; tm4's S-T1 resolved (tm5).
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=D4 role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:am3 contract_md5=2c432af8d49ce54734ca6cff09a93d19 items=R-H00
CARRY-TO-RUN-NOTE:
1. tm5 W7: L8 "exact identity" -> E12 (b) exact for the A-sequence component; batch units share LOO Sigma-hat, c*, P-hat, x, so the instance is read conditional on them (across-batch part conservative, theory5/D4_22_check/loo_dep.py).
2. tm5 W8: say why E12 (c)'s band rule is not used (question at the realised common c*, not the O4 optimum).
3. tm3 W4–W6 (still open): W4 c* is A2's own optimum, residual lean toward "not opened" (weaker on D), say so; W5 state c*'s cap (0.999·rho-hat guard, cap-set); W6 as in D4_theory.md.
4. Cost: ≈4.44e5 F ≈ 6.7e13 flops, 10–15 min, login-GPU lane (CHARTER "Login-GPU runs as a class"), coordinator-scheduled.
5. Code (cam): repro-complete check; NaN or <=0 rho-hat -> INVESTIGATE; cap-set labels ("cap-set, may have left R").
6. Code: RHOFIX variant B's norm in rho32_on.
7. Code (tm5 K2): c* (uGu and root test) read on set D, not A.
8. Code: crossed SE via the shared bench_measerr module (theory/ESTIMATORS.md E12, C1–C4), per-sequence losses logged.
9. Code: R-H1b trace of the rev 2.1/2.2 changed lines (per-sequence logging, crossed SE, K1, K2) before any GPU run.
CODE-WORKER NOTE: the coordinator's staged D4 code (held/D4/code/, d4_onestep.py f48984b0, pre-2.2) is updated to rev 2.2 into a NEW folder held/D4/code_r22/ (items 5–9); code/ stays unchanged.
