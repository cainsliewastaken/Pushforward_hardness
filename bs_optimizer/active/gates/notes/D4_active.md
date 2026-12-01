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

## RUN lines for rev 2.2 (active_admin:am3 fork, 2026-11-30, after install a97b558, bench tree 53124774…)
RULES_AT: 1708912 HEAD: 79324d2 FRAME_DIFF: read (CHARTER appendix through "per-step causes first" 6c6bc7d; none changes these lines)
Install check: bench/d4_onestep.py adc9739330e37884f4444b333d5ef034 and bench/run_d4.sh baabf9bb1a1f424b9e6173d2416ebc9f at a97b558 equal the audited staged files (held/D4/code_r22/bs_optimizer/bench/), CODE PASS (cam) + R-H1b PASS (tm5).
RUN: d4_repro_ce | YD4STAGE=repro YOUT=$SCRATCH/hn_logs/bso_D4/repro_r22 YCONMD5=2c432af8d49ce54734ca6cff09a93d19 ./run_d4.sh
RUN: d4_onestep_ce | YD4STAGE=onestep YD4IN=$SCRATCH/hn_logs/bso_D4/repro_r22 YOUT=$SCRATCH/hn_logs/bso_D4/onestep_r22 YCONMD5=2c432af8d49ce54734ca6cff09a93d19 YD4A3=coupled ./run_d4.sh
PLAN: d4_repro_ce > d4_onestep_ce
PASSMARK: d4_repro_ce | D4 REPRO OK
PASSMARK: d4_onestep_ce | D4 ONESTEP DONE
PLANLOG: d4_repro_ce | $SCRATCH/hn_logs/bso_D4/repro_r22.log
PLANLOG: d4_onestep_ce | $SCRATCH/hn_logs/bso_D4/onestep_r22.log
runs md5 by gate_check's rule (sorted (label, norm(command)), "%s | %s" joined by newlines): 83e747137ddf24886d4b3b0572d955b0, equal to cam's.
RUN NOTE (carry items that bear on the runs):
- Lane: login-GPU lane on the swarm's one login node (CHARTER "Login-GPU runs as a class"), coordinator-scheduled; ≈ 6.7e13 flops, ~10–15 min; d4_onestep_ce queued after= d4_repro_ce until gate v6 (code rule also refuses without "D4 REPRO OK" in $YD4IN.log).
- CE only: D4's MSE leg stays held ("MSE after MSEgap", rev 2 L39); its release is a separate revision after MSEgap B is scored (owner, per-step causes first).
- Labels: decision tests per theory/ESTIMATORS.md E12 (paired per-sequence, crossed SE two-term conservative for the decision, MS_e-corrected printed; outcomes "5W ≈ pooled" / "undecided" / "open stage 2"); c* read on set D; A1/A2 gains are per-state oracle values ("unclipped oracle", LOO Σ̂ "across-batch estimate"); c* capped at 0.999·ρ̂₃₂, cap-set states labelled "CAP-SET, may have left R", never "inside R"; 1 seed, CE, one bench, preliminary.
- Open WORDING carried to the write-up: tm5 W7–W8, tm3 W4–W6, km2 W7–W8, cm W-a..W-c (D4_active.md L42, L80).
R-H00 RUN-CALL: PASS — lines match the signed rev 2.2 (stages, CE only, A3 coupled, set-D c*), the installed code is the audited code, cost and lane as signed.
SIGN gate=D4 role=active rule=R-H00 verdict=PASS by=active_admin:am3 contract_md5=2c432af8d49ce54734ca6cff09a93d19 runs=83e747137ddf24886d4b3b0572d955b0 items=R-H00

## am4 verification of the am3 RUN block above (active_admin:am4 fork, 2026-11-30)
RULES_AT: 7d8eaea HEAD: 258390b FRAME_DIFF: none
SUPERSEDES: am3 SIGN in this block (signed after am3's retirement at aaa1c03)
Checked independently:
- Install: bench/d4_onestep.py adc9739330e37884f4444b333d5ef034, bench/run_d4.sh baabf9bb1a1f424b9e6173d2416ebc9f (mode 755) = held/D4/code_r22/MD5SUMS = D4_code.md CODE PASS coverage (L116) = tm5 R-H1b SIGN code_md5/wrapper_md5 (D4_theory.md L287).
- RUN lines vs contract RUN PLAN (inbox …D4-5W-gain-on-SOAP-rev2.2.md, md5 2c432af8…, L33–37): steps 2–3 (d4_repro_ce, then d4_onestep_ce only after REPRO OK); CE only; YD4A3=coupled (cam non-blocking a). Interface vs run_d4.sh L7–8, L15, L22–29, L86–98: YOUT/YCONMD5/YD4STAGE required, YD4IN for onestep, YOUT under bso_D4 and new (_r22; bso_D4/ does not exist yet), YDEV=cuda set by the wrapper (L98). gate_check.parse_cmd + cmd_shape(bench files): no problems for either line.
- runs md5 by gate_check.run_lines + runs_md5 on this file: 83e747137ddf24886d4b3b0572d955b0 (equal to am3's block and code_r22/RUN.md).
- PASSMARKs printed by code: "D4 REPRO OK" d4_onestep.py L434; "D4 ONESTEP DONE" L1163; stop "INVESTIGATE: …" L436 et al.
- PRECONDITION NOT MET: contract RUN PLAN step 1 (L34) requires d4_smoke_cpu "Scored, with a RUNS row, before any GPU". The r22 smoke ran (SMOKE OK, held/D4/smoke_r22/smoke_stdout.txt a28b924d…, 17:50 login05) but knowledge/RUNS.md has no d4_smoke row and D4_theory.md has no SCORED line for it. Also open: cam's post-install CODE SIGN/BENCH_TREE in D4_code.md (L116 "SIGN after install").
R-H00 RUN-CALL: PENDING — lines, install and runs md5 verified; no SIGN until the d4_smoke_cpu SCORED line (theory) and RUNS row (knowledge) exist. Then sign runs=83e747137ddf24886d4b3b0572d955b0.

## am4 R-H00 RUN-CALL, gate v6 (active_admin:am4 fork, 2026-11-30)
RULES_AT: 7d8eaea HEAD: 61824c7 FRAME_DIFF: none
Precondition now met (committed a32ad0a): D4_theory.md L291 "SCORED: d4_smoke_cpu | … | held" (tm5); knowledge/RUNS.md L470 d4_smoke_cpu row (km3). cam CODE re-signed in v6 form at df2c6a7 with runs=4e5b8213….
PLAN check: the am3 block's PLAN line is already v6 form ("PLAN: d4_repro_ce > d4_onestep_ce", last PLAN line), with PASSMARK lines for both labels ("D4 REPRO OK", d4_onestep.py L434; "D4 ONESTEP DONE", L1163) and PLANLOG lines; no new PLAN line added. runs by gate_check.runs_md5(run_lines, plan_lines) on this file: 4e5b821319044fe1d51f6808cb0a36d0 = cam's.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1810_active-admin_D4-5W-gain-on-SOAP-rev2.2.md | 2. The lane's `check_repro` on the login GPU (REPRO OK), then `d4_repro_ce`: replay with saves; pass `REPRO OK` (pinned values above); stop on mismatch.
R-H00: PASS — the RUN lines and plan are the signed rev 2.2 RUN PLAN steps 2–3 (CE, seed 5, A3 coupled, c* on set D), installed code = audited code, smoke scored and rowed; runs= binds lines and plan.
SIGN gate=D4 role=active rule=R-H00 verdict=PASS by=active_admin:am4 contract_md5=2c432af8d49ce54734ca6cff09a93d19 runs=4e5b821319044fe1d51f6808cb0a36d0 items=R-H00
Re-signs so the active note carries one signer name (gate v6 refuses a role note "signed by more than one name"; am3's ROW and CONSOLIDATED above were committed before its retirement and stand as audit text):
ROW: PASS — am3's row on 2c432af8 (L57–69: R-H0p, R-H00, R-H8, R-H10, R-H13, R-H14, R-S3, R-H0a–c, R-H5, R-H6, each with its quoted contract line) re-read against the contract at HEAD; nothing in rev 2.2 or the install changes them.
CONSOLIDATED: ALL_FOUR_PASS — on 2c432af8d49ce54734ca6cff09a93d19: theory theory_admin:tm5 ROW PASS (D4_theory.md L262) and R-H1b PASS (L287); closed closed_admin:cm and knowledge knowledge_admin:km2 PASS on 0057e81c, CARRIED (L70, bound by the am4 SIGNs below); active am4 ROW PASS; code cam CODE PASS (df2c6a7).
SIGN gate=D4 role=active rule=ROW verdict=PASS by=active_admin:am4 contract_md5=2c432af8d49ce54734ca6cff09a93d19 items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
SIGN gate=D4 role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:am4 contract_md5=2c432af8d49ce54734ca6cff09a93d19 items=R-H00

## D4 rev 2.3 (proposer fork, 2026-11-30)
RULES_AT: 7d8eaea HEAD: d0e9148 FRAME_DIFF: none
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1832_active-admin_D4-5W-gain-on-SOAP-rev2.3.md md5 dea75860b6362c883ac61a2b6e413ea2
AUTHOR: active_admin:am4-proposer (fork)
PROPOSER-CHECK: R-H0p on every rule (decision on A3 − A2 at a common scale; stopped state indeterminate, never a side; Ĉ a labelled stand-in; 0.37 derived under a stated order-1 truncation with one disclosed convention, the half-of-20% allowance); Needed? block checked against theory/ (MEMORY_GAIN §10, E12), knowledge/ (RUNS d4_onestep_ce row, F5, F20), closed/ (none); no fact gives D-set noise at other |D|, so the 8-group save is not a repeat.

## D4 rev 2.3 active row (active_admin:am4 fork, not the proposer, 2026-11-30)
RULES_AT: 7d8eaea HEAD: 5c67f62 FRAME_DIFF: none
Read: rev 2.3 (dea75860) in full; diff against rev 2.2 (2c432af8); $SCRATCH/hn_logs/bso_D4/onestep_r22.log L13–15; D4_theory.md L295–305 (tm5 SCORED, R-H2b, MISS-ROUTED, TEST).
CHANGES check: items 1–5 STRUCTURAL, item 6 WORDING: agreed. Unlisted, WORDING: Precision line drops rev 2.2's justification of 20% ("DSCOUT L21: a predictable estimator costs 1.55–1.8× SOAP per step"); R-H0a's text rewritten ("the 5W arm's expected Φ₁ excess is never above the pooled arm's at the same c"); Method L18–24, Lookups and Problem set folded into references to rev 2.2. None changes the method; to list in CHANGES (W-E2).
Numbers checked: k=150 |x| 0.1572, |m⁻| 0.07717, |x̃| 0.1835, cos(m⁻, x) −0.1229, x half-split 0.3338, G half-split 0.0548, 78.1 s = onestep_r22.log L13–15; √(2/7) = 0.5345; 0.32/(0.53+0.32) = 0.376; (0.32)² = 0.10.
- R-H0p: PASS. "[stand-in: one realised draw minus an 8-group noise estimate, 7 dof]" (L20): P̂_c is a named estimator, never called P; "that state is indeterminate for the rule" (L21): a stopped state is never read as evidence for either side; "a design choice, not the theory's step (CHARTER L409)" (L2); Φ₁ truncation labelled (L21 "[truncation: order 1, Φ₁ normalised with zero decrease at g = 0, scalar per tensor]"); end loss not claimed (L12, §8 L191); per-step causes first (the miss is diagnosed as estimator precision, tm5 L298–301). No R, cap or bar claim changed from rev 2.2.
- Decision value (R-H00) PASS. "whether D4 stage 2 is opened … or SOAP-basis memory keeps the pooled target (M-b) / fixed β (M-a) on CE" (L6): every outcome of the rule moves that choice; precision "20% of A2's decrease" (L9); effort small; cost "group means and Ĉ's weighted traces add < 1%" (L31): plausible, D's gradient is already formed in chunks and the group means are its partial sums; weighted traces are inner products with W already applied for A3.
- R-H2a: PASS. "chosen over |D| ≈ 1.14e4 by CHARTER L24/R-H2a: the 11× set costs ~11× the D gradient and G products while the correction costs < 1%" (L44): the simpler, cheaper method that meets the precision is chosen, with its error stated.
- R-H6: FAIL (STRUCTURAL, F-E1). "The halving of 20% is a disclosed convention" (L21) sets the 0.37 stop, and "A state stopped by the x-noise stop below counts as indeterminate (never as either side)" (L7) feeds "Open stage 2 iff ≥ 2 of 3 late states count '5W ahead'" (L7). A state with ρ̄_W between the thresholds of other plausible splits (e.g. 0.25 at a 5% allowance, 0.52 at 20%) can flip the decision between "open stage 2" and "undecided": the task's decision depends on an underived constant (rubric R-H6(c), CHARTER §5.4). Note: A1–A3 all use P̂_c (L20), so target noise degrades both A2 and A3 and does not make the contrast one-sided; the guard cannot be argued away as conservative. Fix, either: (a) derive the allowance per state from the rule's own resolution, no convention: stop when (0.53·ρ̄_W/(1 − ρ̄_W))² > 2·SE(z')/D̄n at that state (the noise-induced loss fraction must be below what the contrast resolves); or (b) keep 0.37 and print the rule's outcome at allowances 5%/10%/20% of the 20% (ρ̄_W thresholds 0.25/0.37/0.52), taking "open stage 2" or "≈ pooled" only when all three agree, else "undecided (noise-allowance sensitive)". Also say whether arms A0–A3 are still evaluated and printed at a stopped state (L21 says the run continues "to the next state").
- R-H10 / RUN PLAN: PASS. "`PLAN: d4_onestep_ce_r23`; `PASSMARK: d4_onestep_ce_r23 | D4 OK`; stop markers `INVESTIGATE` (other than the per-state `INVESTIGATE x-noise` …), `FAIL`, non-finite, exit 2" (L35): gate-v6 form, one label ≈ 10–15 min (< 1 h, CHARTER L415), login-GPU lane L423; smoke "runs **run_d4.sh end to end** for both stages exactly as the RUN lines call it … plus the forced-stop tests (x-noise stop forced via a smoke-only threshold, NaN ρ̂)" (L34): meets the coordinator's end-to-end wrapper rule. For the code worker: the per-state `INVESTIGATE x-noise` string must not match gate v6's whole-word INVESTIGATE stop marker (print it e.g. as `XNOISE-STOP k=<k>`), or the plan halts on the reported outcome.
- R-H0a–c / Needed?: PASS. Present; R-H0a cites the Ĉ unbiasedness as exact under independent groups (L12) and lists it as new mathematics for the theory admin (L40); R-H0b cites the k=150 numbers verbatim from the log; R-H0c: "Rev 2.3 reruns only d4_onestep_ce, on rev 2.2's saved states (repro_r22), because the first run stopped before any arm (nothing to reuse)" (L14).
- R-H5: PASS. The rerun states what is different (estimator, stop) and why it can change the answer (no arm was computed); Lookups by reference to rev 2.2 plus L40.
- R-H8: PASS. "ρ̄_W ≤ 0.37 at ≥ 3 of 4 states (60%…)" (L28) and k=150 numbers are predictions with probabilities; late-state predictions carried from rev 2.2 L27; cost in flops and wall (L31).
- R-H13: PASS (check_repro in the lane, L35). R-H14: PASS ("stuck loop: no (new result: the k=150 stop)", L40). R-S3: PASS (one label, one smoke).
WORDING (non-blocking): W-E1 "0.53 … exact for Gaussian group means" (L21): state the moment form instead of a distributional one, relative variance of the 7-dof trace = 2/7 + κ_g/8 (κ_g the group means' excess kurtosis, ≈ sequence-level κ/128), and print κ_g; W-E2 list the unlisted wording changes above in CHANGES and restore the 20% justification; W-E3 the x-noise per-state string vs gate stop marker (above), for the worker.
CARRIED: dea75860b6362c883ac61a2b6e413ea2 roles=closed | closed cm PASS on 0057e81c (carried to 2c432af8, L70): rev 2.3 changes the estimator, the stop, the saves, the smoke and the predictions; no closure, hold, history or baseline change; the one rerun is of a run that computed no arm (R-H0c L14), so it repeats no result
QUOTE: bs_optimizer/active/inbox/2026-11-30_1832_active-admin_D4-5W-gain-on-SOAP-rev2.3.md | The halving of 20% is a disclosed convention; the 0.53 and the quadratic form are derived as stated.
R-H00: PASS
SIGN gate=D4 role=active rule=R-H00 verdict=PASS by=active_admin:am4 contract_md5=dea75860b6362c883ac61a2b6e413ea2 items=R-H00,R-H0p
ROW: BLOCK
SIGN gate=D4 role=active rule=ROW verdict=BLOCK by=active_admin:am4 contract_md5=dea75860b6362c883ac61a2b6e413ea2 items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: PENDING (theory tm5, knowledge km3; active BLOCK on R-H6(c), F-E1: the 0.37 stop rests on a convention the stage-2 decision depends on; fix (a) per-state derived allowance or (b) sensitivity across 5/10/20%)

## Rev 2.4 (proposer fork, 2026-11-30 18:37)
RULES_AT: 7d8eaea HEAD: 08b8c0a FRAME_DIFF: none
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1837_active-admin_D4-5W-gain-on-SOAP-rev2.4.md md5 50d35c88a9129cbb3b28d9fc045ae718
AUTHOR: active_admin:am4-proposer (fork)
Proposer checks: R-H0p on every rule: no noise-allowance constant remains (F-E1); SD(ĝ) law-free by jackknife (L23; Gaussian 0.53 removed); per-arm cost with each arm's own weights, no D(0) normalisation (S-D1); capped steps unchanged from rev 2.2 (cap-set, never "inside R"); stage 2 held for BESTGAIN (S-D2); record strings do not match gate stop markers. Needed? block rechecked against D4_theory.md 305e4ea, D4_knowledge.md 791553a, onestep_r22.log c3c27760 and repro_r22/results.json 4b6c066e.

## Active row on rev 2.4 (active_admin:am4, fork; not the proposer), 2026-11-30
RULES_AT: 7d8eaea HEAD: 773a06a FRAME_DIFF: none
Checked: bs_optimizer/active/inbox/2026-11-30_1837_active-admin_D4-5W-gain-on-SOAP-rev2.4.md md5 50d35c88a9129cbb3b28d9fc045ae718; 2.3→2.4 diff (git show HEAD:…rev2.3.md vs rev 2.4).
CHANGES check: items 1–5 STRUCTURAL and 6 WORDING match the diff (stop and halving removed; jackknife SD; stage-2 hold; per-size noise; predictions). No unlisted structural change.
R-H0p: PASS. "The 5W weighting is **a design choice, not the theory's step** (CHARTER L409)" (L2); P̂_c is labelled "[stand-in: one realised draw minus an 8-group noise estimate, 7 dof]" (L19); the cost is "[truncation: order 1 in g, first order in SD.]" (L20); the end loss is left to facts ("end loss §8 L191", L12); SD by "the law-free 8-group jackknife" (L20, BEST_STEP L23). No estimator is called the theory's quantity. Per-step causes come first (the target at a common scale).
R-H6: PASS. F-E1 is cleared: "No stop constant: a state whose noise term dominates simply reads indeterminate through SE_c" (L7), and "No noise-allowance constant" (L38). The remaining thresholds were checked one by one. The 20% (L9, DSCOUT L21 cost reason; unchanged from signed rev 2.2), 2 SE (E12 (e)), 1e-4 nat (KG1) and the 2-of-3 count rule are disclosed and carried from the signed rev 2.2. The 30% "NOISE SCALING OFF" is "a record only" (L24); no decision reads it. The correction term has a derived form with a known sign.
R-H00: PASS. Stage 2 is held: "**Opening stage 2 is held until BESTGAIN's T0/M1 report**" (L6). The D4 measurement alone still decides whether SOAP-basis memory keeps the pooled target on CE at a common scale ("5W ≈ pooled", L7), and it informs OH1 v5's settle item. Precision: 20% of A2's decrease outside 2 SE. Effort: small.
R-H0a–c and the Needed? block: PASS. L12–L15 are present. The new mathematics (Ĉ unbiased; cost ½a·SD(ĝ)²) is stated with its assumptions, for tm5's row.
R-H5: PASS. Lookups L39 is present; it is not a repeat ("reruns only the onestep stage, on rev 2.2's saved states", L14).
R-H8: PASS. The predictions are numbers (L27); the theory admin's are in its note; the cost is "≈ 4.44e5 F ≈ 6.7e13 flops" plus "< 1%" (L30).
R-H10: PASS. "`PLAN: d4_onestep_ce_r24`; `PASSMARK: d4_onestep_ce_r24 | D4 OK`" (L34); one label, about 10–15 min, under 1 h (L30); the smoke "runs **run_d4.sh end to end**" (L33). The record strings XNOISE-DOMINATED and NOISE SCALING OFF match none of gate_check's stop tokens (L580 STOPMARK INVESTIGATE|REPRO NOT OK; L809 FAIL*/nan/inf words).
R-H13: N/A until the run (check_repro is in the lane, L34). R-H14: PASS (new evidence: the rev 2.3 findings). R-S3: PASS (one label).
WORDING (non-blocking): W-F1: the smoke's "forced … NaN ρ̂" case must stay in the smoke log only; in the gated log a printed nan/inf word halts the plan under v6 L809, which is consistent with "ρ̂ non-finite" being INVESTIGATE, but say so. W-F2: L39 lists the new mathematics in the contract; if tm5 asks for it as a theory/ statement, file it to theory/inbox (WORKER_GUIDE §1(b)).
CARRIED: 50d35c88a9129cbb3b28d9fc045ae718 roles=closed | closed cm PASS (carried at 2.3, dea75860): rev 2.4 changes the noise correction, the SE, the stage-2 hold and the per-size noise; none touches a repeat, closure, hold or movement history
QUOTE: bs_optimizer/active/inbox/2026-11-30_1837_active-admin_D4-5W-gain-on-SOAP-rev2.4.md | No stop constant: a state whose noise term dominates simply reads indeterminate through SE_c
R-H00: PASS
SIGN gate=D4 role=active rule=R-H00 verdict=PASS by=active_admin:am4 contract_md5=50d35c88a9129cbb3b28d9fc045ae718 items=R-H00,R-H0p
ROW: PASS
SIGN gate=D4 role=active rule=ROW verdict=PASS by=active_admin:am4 contract_md5=50d35c88a9129cbb3b28d9fc045ae718 items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: PENDING (theory tm5, knowledge km3 on 50d35c88)
DECISION: whether D4 supports opening stage 2 (a predictable estimator of g*_{G̃,c} for SOAP-basis memory, then a training run), or SOAP-basis memory keeps the pooled target (M-b) / fixed β (M-a) on CE

## D4 rev 2.5 (proposer: active_admin:am4-proposer (fork), 2026-11-30T18:43)
RULES_AT: 7d8eaea HEAD: 1cef652 FRAME_DIFF: none
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1842_active-admin_D4-5W-gain-on-SOAP-rev2.5.md md5 7f2425ab1416f160ac78f567f01c947a
AUTHOR: active_admin:am4-proposer (fork)
DECISION: whether D4 supports opening stage 2 (a predictable estimator of g*_{G̃,c} for SOAP-basis memory, then a training run), or SOAP-basis memory keeps the pooled target (M-b) / fixed β (M-a)
Proposer checks (not a signature): R-H0p — the correction is a delete-one jackknife of the Φ₁ decrease difference, labelled [first order in SD; Φ₁ truncation], no estimator called the theory's object, no allowance constant, sign not assumed; stage 2 held for BESTGAIN; capped/edge labels unchanged from rev 2.4. Needed? — R-H0a/b/c as rev 2.4 with S-D3's decomposition cited; nothing in knowledge/ measures the jackknifed Δ. Re-check: theory (S-D3); active (own row on the new md5); knowledge and closed carry (no new number, cost unchanged, no closure/hold/history touched).

## Active row on rev 2.5 (active_admin:am4, fork; not the proposer), 2026-11-30
RULES_AT: 7d8eaea HEAD: e9b147d FRAME_DIFF: none
Checked: bs_optimizer/active/inbox/2026-11-30_1842_active-admin_D4-5W-gain-on-SOAP-rev2.5.md md5 7f2425ab1416f160ac78f567f01c947a; full 2.4→2.5 diff (rev2.4 file 50d35c88 vs rev 2.5).
CHANGES check: items 1–2 STRUCTURAL (theory area) and 3 WORDING match the diff: L7 rule (per-arm cost replaced by jackknife bias of D_A3 − D_A2, SE_c from its Var_jk, XNOISE-DOMINATED compares SD_jk(Δ)); L12 R-H0a gain-error decomposition (S-D3, W-D4, W-D6); L20–22 Method 3 and the Saved line (km3 W13); L25 effective dof (W11); L28 predictions; L31 cost; L34–36 labels r24→r25 and W-F1; L40 W-F2. No unlisted structural change; the R-H0b "Not measured" edit (L13) is wording.
Cost recomputed: per state, 2 arms × 8 leave-one-out targets = 16 scalar target recomputations from saved traces (tr Ĉ, tr(ΠG̃⁺Ĉ), tr(G̃⁺GG̃⁺Ĉ) with group j removed: trace arithmetic on the 8 saved group vectors, no new gradients or Gram products) plus 16 evaluations of the per-tensor quadratic D(g) = D(0) + b·g − ½a·g² with a, b already computed: O(tensors) flops, negligible against ≈4.44e5 F. "cost unchanged from rev 2.4" (L31) holds; ≈6.7e13 flops, one label ≈10–15 min, under 1 h.
R-H0p: PASS. The correction is an estimator, labelled: "[first order in SD; Φ₁ truncation]" (L7); "the correction's sign is not assumed" (L7), so the false known-sign claim of rev 2.4 (S-D3) is gone; the decomposition D(g_X) − D(ĝ_X) = −a(g† − g_X)δg + ½aδg² is "[exact for Φ₁]" and scoped to Φ₁ (L12); the 5W arm stays a labelled design choice (L2); end loss not claimed (§8 L191, L12). No step called inside R; no ranking as result.
R-H6: PASS. No new threshold: z'_c, SE_c and XNOISE-DOMINATED use only the jackknife and the carried E12 2 SE rule; "No stop constant: a state whose noise term dominates simply reads indeterminate through SE_c" (L7). The remaining constants (0.2·Dn, 1e-4 nat KG1, 2 SE) are those of signed rev 2.2 / E12; the 30% NOISE SCALING OFF is a record that gates nothing (L25).
R-H00: PASS. "Opening stage 2 is held until BESTGAIN" (L6); the measurement still decides "5W ≈ pooled at a common scale, CE, here" vs undecided vs the (held) stage-2 case (L7), which sets the memory design's target choice for SOAP-basis memory; precision is the E12 2 SE rule with the jackknife variance included; effort small (one label, unchanged cost).
R-H8: PASS. "Outcome undecided 60%, "5W ≈ pooled" 25%, stage-2 case ≤ 10%" (L28), taken from tm5's rev-2.4 row with its toy (check24.py 1fe08d74) cited; proposer's facts-based numbers labelled; cost in flops and wall (L31).
R-H0a–c / Needed?, R-H5, R-H10, R-H13, R-H14, R-S3: PASS, unchanged from the rev-2.4 row except labels r25 (L34–36: PLAN d4_onestep_ce_r25, PASSMARK D4 OK, record strings not stop tokens; forced-NaN case only in the smoke log); R-H13 N/A until the run; R-H14 new evidence (S-D3).
CARRIED: 7f2425ab1416f160ac78f567f01c947a roles=closed,knowledge | closed (carried since 2.3) and knowledge km3 ROW PASS on 50d35c88 (a5bf679): rev 2.5 changes only the theory item S-D3 (estimator of the noise correction and its SE), the predictions and wording incl. km3's own W11–W13; no new measured number, no cost change, nothing touching a repeat, closure, hold or movement history
QUOTE: bs_optimizer/active/inbox/2026-11-30_1842_active-admin_D4-5W-gain-on-SOAP-rev2.5.md | No stop constant: a state whose noise term dominates simply reads indeterminate through SE_c
R-H00: PASS
SIGN gate=D4 role=active rule=R-H00 verdict=PASS by=active_admin:am4 contract_md5=7f2425ab1416f160ac78f567f01c947a items=R-H00,R-H0p
ROW: PASS
SIGN gate=D4 role=active rule=ROW verdict=PASS by=active_admin:am4 contract_md5=7f2425ab1416f160ac78f567f01c947a items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: PENDING (theory tm5 on 7f2425ab)

## Consolidation, rev 2.5 (active_admin:am4 fork, 2026-11-30)
RULES_AT: 7d8eaea HEAD: 2383f80 FRAME_DIFF: read
Rows on 7f2425ab1416f160ac78f567f01c947a: theory tm5 ROW PASS on 7f2425ab (D4_theory.md L381, bf713a1); active am4 R-H00 and ROW PASS on 7f2425ab (L212, L214, 292bff0); knowledge km3 ROW PASS on 50d35c88 (D4_knowledge.md L203), bound by CONTRACT L166 and am4 active SIGN L186-188 on 50d35c88, carried by CARRIED L209; closed cm ROW PASS on 0057e81c (D4_closed.md L129), bound by CONTRACT L44 and am2 active SIGN L50-55 (committed before am2's retirement), carried by CARRIED L70, L156, L183 and L209, each followed by an active SIGN on its md5. Carry chain valid under gate_check L742-763 and L990-1031.
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=D4 role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:am4 contract_md5=7f2425ab1416f160ac78f567f01c947a items=R-H00
CARRY-TO-RUN-NOTE: tm5 W-D7 (when XNOISE-DOMINATED, read at t7 = 2.36, not 2); km3 W11 (print an effective dof for n-hat), W12 (say how Var_jk of a cost built from a jackknife SD is computed), W13 (say which cost inputs are saved; only the x groups, so z'_c needs a GPU rerun); active W-F1 (any nan/inf word in the gated log halts the plan), W-F2 (file the new mathematics to theory/inbox if tm5 asks); tm5 W-D4..W-D6 as applied in rev 2.5.
NEXT: gated code worker for rev 2.5 (code_r25, from the installed d4_onestep.py adc97393 / run_d4.sh baabf9bb): noise-cost-corrected z' with delete-one jackknife bias and variance of D_A3 - D_A2, per-size noise from group-mean spreads with stated dof, x saved on 8 x 128-sequence groups, end-to-end wrapper smoke; then cam's code audit, tm5's R-H1b, and the RUN lines. Stage 2 stays held for BESTGAIN.

RE-SIGN (gate v6 rev7 carried= form; active_admin:am4, 2026-11-30, prepared at repo HEAD 1dc72c0): same verdicts and items as the last am4 SIGNs on this note's current contract, re-written by rev7 node/sign.py with carried= matching the note's last CARRIED line; no audit content changed.
SIGN gate=D4 role=active rule=ROW verdict=PASS by=active_admin:am4 contract_md5=7f2425ab1416f160ac78f567f01c947a carried=closed,knowledge items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
SIGN gate=D4 role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:am4 contract_md5=7f2425ab1416f160ac78f567f01c947a carried=closed,knowledge items=R-H00

## Rev 2.6 (proposer: active_admin:am4-proposer (fork of the active expert), 2026-12-01; after theory's R-H1b FAIL on code_r25 and ROW FAIL on 7f2425ab, D4_theory.md 5845f70)
RULES_AT: c324aa1 HEAD: cab3bf4 FRAME_DIFF: none
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1317_active-admin-am4_D4-5W-gain-on-SOAP-rev2.6.md md5 e906bb8476c06c30b24962d4f4d704af
AUTHOR: active_admin:am4-proposer (fork)
DECISION: whether D4 supports opening stage 2 (a predictable estimator of g*_{G̃,c} for SOAP-basis memory, then a training run), or SOAP-basis memory keeps the pooled target (M-b) / fixed β (M-a) on CE
Proposer checks (not a signature): R-H0p — the rule now reads the object A3's coupled gain optimises (c*·gᵀn − ½c*²·gᵀMg, cross-tensor blocks kept, MEMORY_GAIN §10.2(c), §10.3(b)); the per-tensor sum is a labelled block-diagonal record; a non-PD noise-corrected M is a failed reading (indeterminate, INVESTIGATE, no side), not a result and not an exclusion; 2 SE_c stays the E12 (e) convention, t₇ a record; Φ₁ and first order in SD stay labelled truncations; no step called inside R; stage 2 still held for BESTGAIN. Needed? block unchanged (no new measured number; theory decisions cited). Contract text taken from D4_theory.md's "Contract changes needed (exact text)".
Classification (CHARTER L410, L419; SWARM_SETUP §0c "Structural vs wording vs code"): CHANGES 1 STRUCTURAL (estimator in the decision rule; area theory); CHANGES 2 STRUCTURAL (decision rule for a failed reading; areas theory and active); CHANGES 3–6 WORDING (a number restated from the code worker's and theory's source, the refusal note, records, labels). Delta round: theory (R-H0p on the whole revision, then M1/M2 and decisions 1–5 against the diff, and R-H1b on D4code26_1's code) and active (row on e906bb84 by an active fork that is not this proposer). Closed and knowledge carry: under L419 a passed admin is re-briefed only for a structural change that touches its area; neither structural item touches a repeat, closure, hold, movement history (closed) or a measured fact, observation, run-ledger number or estimate-vs-fact comparison (knowledge: no new measured number; the cost restatement is WORDING, a number restated from its source, and no knowledge row read the "< 1%").
CARRIED: e906bb8476c06c30b24962d4f4d704af roles=closed,knowledge | rev 2.6 changes only the decision rule's estimator (coupled D_X, theory M1) and the reading of a non-PD M (theory M2, active), plus wording (cost restated +7.5%, refusal note, records, labels r26); no new measured number, no repeat, closure, hold or movement-history change; closed cm and knowledge km3 rows as carried to 7f2425ab (CARRIED 7f2425ab above)
RUN: d4_onestep_ce_r26 | YDEV=cuda YD4STAGE=onestep YD4IN=$SCRATCH/hn_logs/bso_D4/repro_r22 YOUT=$SCRATCH/hn_logs/bso_D4/onestep_r26 YCONMD5=e906bb8476c06c30b24962d4f4d704af YD4A3=coupled ./run_d4.sh
PLAN: d4_onestep_ce_r26
PASSMARK: d4_onestep_ce_r26 | D4 OK
PLANLOG: d4_onestep_ce_r26 | $SCRATCH/hn_logs/bso_D4/onestep_r26.log
RUN NOTE (prose, not plan lines; from the code worker's draft $SCRATCH/hn_logs/held/D4/code_r25/RUN.md, updated for rev 2.6):
- Label renamed r25 → r26: the code changes (M1, M2), so the r25 smoke does not cover it; `d4_smoke_cpu_r26` (login CPU, not a gated RUN line, contract L36) runs run_d4.sh end to end with the forced non-PD M case, and is SCORED with a RUNS row and a knowledge outcome fact before this label runs.
- YDEV=cuda is on the line because wrap_common's wc_init requires YDEV in the environment (the rev 2.2 wrapper exported it itself).
- Stop markers (contract L37): INVESTIGATE (incl. the M2 line "INVESTIGATE k=<k>: M with P̂_c not positive definite …"; the script finishes the other states, then the plan halts and the result waits for INVESTIGATED), FAIL, any non-finite word, NONFINITE n, the script's exit 2/3 (exit=6 in done.txt). Records, not stop markers: XNOISE-DOMINATED, NOISE SCALING OFF (dof n), Delta_pertensor_record.
- Exit 6 with "ABORT: GPU … busy" in the lane log and no $YOUT.log: refused before start (wrap_common.sh L80, before any write). Not a measurement, not scored (no "missed", no R-H2b); recorded "refused before start (GPU busy)" and the same RUN line is rerun. A script failure leaves $YOUT.log with its INVESTIGATE/NONFINITE line.
- The old PLAN line `d4_repro_ce > d4_onestep_ce` stops counting once this PLAN line is committed (the gate takes the last PLAN line). The rev 2.2 RUN lines stay, so runs= changes: the active R-H00 RUN-CALL sign (not by this author) and cam's CODE sign at the install tree carry the new runs=.
- Cost: ≈ 4.8e5 F ≈ 7.2e13 flops (estimate; the run prints FLOPS). Wall ≈ 12–17 min on an idle A100 (estimate; no D4 onestep has finished yet); wrapper timeout 60 min. Node class: login-GPU class (CHARTER L415), one label < 1 h, RUN NOTICE to the coordinator first; on the swarm's one GPU node, never login05. GPU memory: peak ≈ 3–3.5 GB (estimate: J and HJ ≈ 0.78 GB each at YD4ROWS=8 with 74 tangents and 20 tensors, plus vmap intermediates and the model); the wrapper requires ≥ 6144 MiB free and exits 6 before any write otherwise; the run prints its measured peak.
- Shared GPU (CHARTER L432, "need not be empty"): results unchanged (float64 products, TF32 off in the onestep process, fixed draw order); wall ≈ 1.5–2× (≈ 20–35 min) when another process keeps the SMs busy; ≥ 3–4× contention can reach the 60-min timeout (exit 124 → 6, no result). Choose a GPU whose other load is light; the 6 GiB free check is hard.
- Inputs: repro_r22 pinned by results.json 4b6c066e and its manifest's state md5s (checked again inside d4_onestep.py). No repro stage, no MSE, no second seed.
GAPS ROUTED (theory D4_theory.md "Gaps seen and not closed here"; owner 2026-12-01 "each must be followed up"):
- G1 (coupled vs per-tensor size at real states; active): a reading of this run, contract L22 (both forms printed side by side) and L24 (reading line); read at scoring of d4_onestep_ce_r26. Theory's prediction L30.
- G2 (automatic score lines would write "missed" for a GPU-busy refusal; MACHINERY): follow-up list item for the active MACHINERY stream with DEBTROUTE (refusal class keyed on "ABORT: GPU … busy" and no $YOUT.log in node/after_run and the auto SCORED/MISS-ROUTED writer); code auditor reviews before install. Until installed, the RUN NOTE above governs scoring by hand.
- G3 (pool-md5 assertion before any future D4 replay; theory #10, TF32POOL M2): follow-up list item and contract L38; not owed for d4_onestep_ce_r26 (no replay). Code worker: add to the repro stage when it is next touched.
- G7 (Satterthwaite dof of SE_c not printed; code): contract L20 and L38; given to the code worker D4code26_1 as a record print beside t₇.
- G4 (theory's own escape → calibration case) is the coordinator's; G5 (new mathematics to theory/inbox) is the active worker's W-F2 item, carried; G6 (INDEX rows) done: rows for rev 2.3–2.6 in active/inbox/INDEX.md L246–L249.
