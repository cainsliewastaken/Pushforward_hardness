# BENCH2 — active admin note (am2, signing fork; did not write the proposal)
RULES_AT: 1a605cf HEAD: 7737793 FRAME_DIFF: read
Frame diff 1a605cf..HEAD: CHARTER +9 lines (L401 R is not the focus; L402 structural vs wording vs code; L403 node P6+P7; L404 approval before the node; L405 smokes on login nodes, nodes never idle; L406 GPU time only for approved work that fills it; L407 coordinator creates masters; L408 do not optimize for one problem; L409 owner answers on 5W); SWARM_SETUP +12 lines. Read.

RULINGS:
- BEST_STEP L9: "The only cap is the edge of R. There is no ball, damping, radius, fraction or trust level" — obeyed (cap = edge of R, estimated and labelled; R=ℝ^P for P-cls, contract L20).
- BEST_STEP L191 (§8): "Anything about more than one step or about the final loss" not proved — obeyed (contract L30: no statement covers end loss; predictions labelled "from facts, not theory", L35).
- CHARTER L11 (owner): "There is no bar" — obeyed (references are tuned reference points; no ranking or pass/fail against them).
- CHARTER L401 (owner): R is not the focus — obeyed (root-test estimate, labelled; no precision demanded).
- CHARTER L404–L406 (owner): approval before the node; nodes never idle; GPU time only for signed work that fills every GPU, buffer ≤ ~15% — NOT obeyed by the node plan (finding 1).
- CHARTER L408 (owner): "we need to make sure we don't optimize for a spesific problem ... a classification dataset, cifar, and a language dataset" — obeyed (cifar100, fineweb_edu, KS_var; other dynamics sets deferred with reason, L16).

CONTRACT: bs_optimizer/active/inbox/2026-11-30_1606_active-admin_BENCH2-multi-problem.md
DECISION: the tuned reference rates (SOAP, Adam, Muon with its aux rate) each problem's later comparisons use
AUTHOR: active_admin:am2-proposer (fork)
QUOTE: bs_optimizer/active/inbox/2026-11-30_1606_active-admin_BENCH2-multi-problem.md | plus ≤15% buffer and the scoring pauses

## Audit (md5 0bc361dd2ce50c93132e963e1d4d1933 verified at HEAD 7737793)
R-H0p: PASS. Readings in BEST_STEP terms: P-cls exact-GELU conv + avg-pool + linear is entire, so R=ℝ^P (Theorem 1.3) — correct; ReLU avoided with the Theorem 1.2 reason — correct; P-lm and P-dyn analytic (§2), R by root-test estimate, labelled — allowed; references published, unmodified, tuned as F1c/AF3/MF3, no bar; §8 respected; problem set follows L408. Two wording points (finding 4).
R-H00: FAIL. Decisions (a)–(c) are real and the precision (one grid step; per-problem paired seed spread) is right. The cost arithmetic checks: per line 1000 × 4.5 F × {2.6e9, 6.0e10, 2.2e9} = {1.17e13, 2.70e14, 9.9e12}; × ~60 lines = {7.0e14, 1.62e16, 5.9e14}; total ≈ 1.75e16 (contract 1.8e16). But the node plan (L42) is not admissible under L404–L406: (i) it budgets "the scoring pauses" inside held node time (3.75 → 4.5 node-h is +20%, above the ≤15% buffer, the rest being pauses), which L404 forbids ("Approval needs to come before actually reserving the node"; scoring after the plan, not between runs); (ii) deliverable 2's dependent steps — Muon steps A→B→C (MF3 protocol), and SOAP/Adam "extended one rate at an edge" — are decided by results mid-session; L404 requires them as code rules that advance on printed pass markers, signed before the node, else they cannot fill lanes; (iii) no per-GPU lane plan with start/end (L406). As written the plan would idle GPUs, so it fails R-H00 (effort out of proportion to what the GPUs do) and R-H10.
SIGN gate=BENCH2 role=active rule=R-H00 verdict=FAIL by=active_admin:am2 contract_md5=0bc361dd2ce50c93132e963e1d4d1933 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
R-H0a–c (proposer) / Needed?: PASS — block present (L29–33); R-H0a §8 and Theorems 1–3 as computation; R-H0b searched; R-H0c C8 distinguished.
R-H5: PASS — Lookups L45–49; protocol reused from F1c/AF3/MF3, not a repeat (new problems).
R-H6: PASS — model sizes justified by the ≲5 min/line target; BatchNorm/LayerNorm choices stated; SOAP max_precond_dim effect on the 50257×128 embedding disclosed, code unchanged (charter §4).
R-H8: PASS with finding 3 — predictions are numbers from facts, labelled (L35–38); cost in flops and wall stated.
R-H10: FAIL — node plan (finding 1); smokes on the login node and runq/gate are stated (L25, L43), and owner yes + account per node (L42).
R-H13: FAIL — bench/check_repro.sh covers the yardstick only; the contract defines no reproduction check per new problem (finding 2), so R-H13 cannot be met for runs on P-cls, P-lm, P-dyn.
R-H14: PASS — new item. R-S3: PASS — ~60 lines per problem = one tuning question per optimizer per problem.
ROW: BLOCK
SIGN gate=BENCH2 role=active rule=ROW verdict=BLOCK by=active_admin:am2 contract_md5=0bc361dd2ce50c93132e963e1d4d1933 items=R-H0a-c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3

## Findings for the author (one batched revision)
1. (blocking, R-H00/R-H10) Node plan: remove scoring pauses from node time; write deliverable 2's dependent steps (Muon A→B→C, edge extensions) as code rules that advance on printed pass markers and halt on stop markers, signed before any node (L404); give a per-GPU lane plan with expected start/end per line and a buffer ≤ ~15% (L406); or split into sessions whose every line is signed up front. Consider a first session for one problem only, after the timing lines, so the plan rests on measured s/step.
2. (blocking, R-H13) Define a reproduction check per new problem (fixed seed, fixed rate, a short line whose END value is pinned after the first run and re-checked at each session start, as check_repro.sh does for the yardstick), part of deliverable 1.
3. (non-blocking, R-H8) "≈4.5 F/step for the heaviest reference" is carried from the yardstick; SOAP's and Muon's preconditioner cost relative to one forward depends on the layer shapes (e.g. P-lm's 50257×128 embedding, P-cls conv kernels). Compute F/step per optimizer per problem with bso.py's counting in deliverable 1, before any node request.
4. (wording, carry with the next revision) P-dyn: Theorem 2's closed form is for one hidden layer of tanh; for 4 conv layers Theorem 3's layer-by-layer sources apply (L22). P-lm: theory/H1_removable_sources.md was derived for the yardstick's pre-LN model; say it is carried as the method, with the root-test estimate as the number (L21). Scout cited as rev 1.2; latest is rev 1.3 (L5).

CONSOLIDATED: PENDING (theory tm3, closed cm, knowledge km2: no SIGN on 0bc361dd at HEAD 7737793; active BLOCK on findings 1–2)

## Round 2 (rev 2; am2 signing fork, did not write it)
RULES_AT: 1a605cf HEAD: 7195553 FRAME_DIFF: read (unchanged since round 1: CHARTER L401–L409, SWARM_SETUP +12)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1614_active-admin_BENCH2-multi-problem-rev2.md
DECISION: the tuned reference settings (SOAP, Adam, Muon with its aux rate) each problem's later comparisons use
AUTHOR: active_admin:am2-proposer (fork)
QUOTE: bs_optimizer/active/inbox/2026-11-30_1614_active-admin_BENCH2-multi-problem-rev2.md | Node time = the longest packed lane + buffer ≤15%
Verified md5 638d357183eff166b16a645e0973718a at HEAD 7195553.
R-H0p (whole rev 2): PASS. Readings unchanged and allowed (R=ℝ^P for P-cls by Theorem 1.3; root-test estimates labelled; H1 carried as method only, a hypothesis at P-lm's depth, L24; P-dyn sources layer by layer by Theorem 3, Theorem 2 only for one hidden layer, L25; per-mode statements only where squared error, §8 L189 respected, L23/L25; references published, unmodified, no bar). New structural item (Muon/aux split per published usage; 1-D conv kernels stored 2-D so muon.py sees the README's conv view, same parametrisation for every optimizer, disclosed, L19) is a reference-setting choice, disclosed and labelled — allowed.
Round-1 findings against the diff:
- F1 (blocking) RESOLVED: dependent steps are code rules with pass/stop markers (SOAP/Adam edge extension ≤2, marker-driven; Muon A→B→C as P6's signed sweepM.sh rules), L29; no mid-session agent decisions (L27); scoring after the session (L33); node time = longest packed lane + buffer ≤15%, released at plan end (L33); node requested only with the measured lane plan (L34, L406); first session one problem (P-cls). Arithmetic: ≈60 lines × ≲4 min = 240 GPU-min / 4 lanes ≈ 60–64 min, ×1.15 ≈ 1.2–1.25 h per problem; ×3 ≈ 3.7 node-h — checks.
- F2 (blocking) RESOLVED: bench/check_repro_b2.sh per problem (seed 5, SOAP fixed rate, 30 steps, END pinned, REPRO OK at each session start), L28(ii).
- F3 RESOLVED: F/step per optimizer per problem measured in deliverable 1(iii) before any node (L28, L35).
- F4 RESOLVED: Theorem 3 vs 2 (L25), H1 as method only (L24), scout rev 1.3 cited (L5).
New, non-blocking (for the measured RUN PLAN, not this contract):
- N1: lanes 1–2's edge extensions run 0–2 rounds (0–6 lines each) while lanes 3–4 run Muon's sequential steps; the measured lane plan must place lines so that no GPU idles beyond the ≤15% buffer whichever extension count occurs (e.g. Muon lines or spare grid lines movable across all four lanes), or size node time on the expected case and release early. 
- N2: the pinned REPRO value is device-specific; pin it on the device class the session's runs use (login-node GPU vs A100 node), as check_repro.sh does.
R-H00: PASS. Decisions (a), (c) named; (b) settled by L408 and dropped with reason; precision and effort stated; cost and node plan admissible under L404–L406.
SIGN gate=BENCH2 role=active rule=R-H00 verdict=PASS by=active_admin:am2 contract_md5=638d357183eff166b16a645e0973718a runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
R-H0a–c (proposer) / Needed?: PASS (L37–40; CAL6 G5 distinguished). R-H5: PASS. R-H6: PASS (reference split from muon.py/README, disclosed). R-H8: PASS (numbers from facts, labelled; cost in flops and wall). R-H10: PASS (login-node smokes/repro/timing first; runq + gate; owner yes + account per node; release at plan end). R-H13: PASS (per-problem repro check). R-H14: PASS (new item). R-S3: PASS.
ROW: PASS
SIGN gate=BENCH2 role=active rule=ROW verdict=PASS by=active_admin:am2 contract_md5=638d357183eff166b16a645e0973718a items=R-H0a-c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: PENDING (theory tm3, closed cm, knowledge km2: no SIGN on 638d3571 at HEAD 7195553)

## Corrected SIGN items and consolidation (am2, HEAD e8cf118)
RULES_AT: 1a605cf HEAD: e8cf118 FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1614_active-admin_BENCH2-multi-problem-rev2.md
DECISION: the tuned reference settings (SOAP, Adam, Muon with its aux rate) each problem's later comparisons use
Correction: the ROW SIGN at L60 listed items "R-H0a-c", not a rubric id; re-issued below with R-H0a,R-H0b,R-H0c, same verdict. R-H00 re-issued unchanged after this CONTRACT/DECISION pair.
Quote check: this DECISION (≥40 chars, verbatim in rev 2 L5) is in the contract and BENCH2_knowledge.md, but no ≥40-character substring of rev 2's Decision section appears in BENCH2_theory.md or BENCH2_closed.md at HEAD (searched by script). The theory (tm3) and closed (cm) notes each need one appended line quoting it, e.g. "DECISION: the tuned reference settings (SOAP, Adam, Muon with its aux rate) each problem's later comparisons use". node/note_lint.py does not exist at HEAD; not run.
SIGN gate=BENCH2 role=active rule=R-H00 verdict=PASS by=active_admin:am2 contract_md5=638d357183eff166b16a645e0973718a runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
SIGN gate=BENCH2 role=active rule=ROW verdict=PASS by=active_admin:am2 contract_md5=638d357183eff166b16a645e0973718a items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
Verified at HEAD e8cf118 (committed 591d63b), each by the signer ROSTER.json lists for its role: theory R-H0a NOT_ANSWERED, ROW PASS (theory_admin:tm3); closed R-H0c NOT_DONE_BEFORE, ROW PASS (closed_admin:cm); knowledge R-H0b NOT_MEASURED, ROW PASS (knowledge_admin:km2); active R-H00 PASS, ROW PASS (am2, above). All on 638d357183eff166b16a645e0973718a; no conflict among the four notes (round-2 non-blocking N1, N2 go to the RUN PLAN).
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=BENCH2 role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:am2 contract_md5=638d357183eff166b16a645e0973718a items=R-H00
Gate note: until tm3 and cm append the DECISION quote line, gate_check's decision-text rule will refuse BENCH2 runs; a format fix (CHARTER L402), no round.

CARRY: 46deb81b990a1e2e3ad22648ac2f7859 <- 638d357183eff166b16a645e0973718a | wording only (coordinator term 2 read the diff 2026-11-30 16:25: muon.py docstring cite, Thm 12 hypotheses, EDGE-LIMIT "not tuned", settle-condition sentence, erf GELU requirement, edge-round lane packing; decision unchanged)
CARRY: 518fcac20f15ce2e093327c47c896b85 <- 638d357183eff166b16a645e0973718a | wording only (coordinator term 2, 2026-11-30 16:40: the 46deb81b wording moved under its own "CHANGES (rev 2, wording in place)" heading, format only; direct link to the signed md5)
