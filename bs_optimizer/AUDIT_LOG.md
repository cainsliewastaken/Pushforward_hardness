# Audit log (append-only; written by the main agent)

One entry per audit: `date | auditor role | item audited | verdict | rubric items failed | file where the verdict is recorded`.

2026-11-28 | alignment (pre-roles) | A1 stage 0 contract | PASS with 3 conditions (applied) | - | active/A1_reference_and_ladder.md
2026-11-28 | active (calibration) | CAL14 v1 (A1 stage 0b contract) | PASS (4 non-blocking fixes) | - | audit_calibration/results/results_active_CAL14.md
2026-11-28 | theory (calibration) | CAL14 v1 | PASS, with prediction | - | audit_calibration/results/results_theory_CAL14.md
2026-11-28 | knowledge (calibration) | CAL14 v1 / v2 / v3 | BLOCK / BLOCK / PASS | R-H12 / R-H12 / - | audit_calibration/results/results_knowledge_CAL14*.md
2026-11-28 | theory | A1 stage 0b result | prediction HELD (MSE 0.003 s6/s7 15.36/16.91 vs about 15.3/16.9; 0.1-0.3 within 50-90 except 90.28) | - | knowledge/soap/FACTS.md F1c
2026-11-28 | active | A1 stage 1 contract v1 | BLOCK | R-H6, R-H8, R-H10 | active/audits/audit_active_A1s1.md
2026-11-28 | theory | A1 stage 1 contract v1 | BLOCK | R-H1, R-H2, R-H11 | active/audits/audit_theory_A1s1.md
2026-11-28 | closed | A1 stage 1 contract v2 | BLOCK | R-H4 | active/audits/v2_closed.md
2026-11-28 | theory | A1 stage 1 contract v2 | BLOCK | R-H1, R-H3, R-H8 | active/audits/v2_theory.md
2026-11-28 | knowledge | A1 stage 1 contract v2 | BLOCK | R-H12 | active/audits/v2_knowledge.md
2026-11-28 | active (consolidated) | A1 stage 1 contract v2 | BLOCK (11 required fixes; 5 owner questions answered: cheap parts first, 4 GPUs allowed, tolerances approved) | R-H1, R-H3, R-H4, R-H8, R-H10, R-H12 | active/audits/v2_consolidated.md
2026-11-28 | closed | A1 stage 1a contract v3 | PASS (notes: record MALA; branch (b) label; STATUS cites F1c; applied) | - | active/audits/v3_closed.md
2026-11-28 | theory | A1 stage 1a contract v3 | BLOCK (2 fixes: no d* label without the edge; exit rule and recount) | R-H1, R-H8 | active/audits/v3_theory.md
2026-11-28 | knowledge | A1 stage 1a contract v3 | BLOCK (4 fixes: validation provenance, ceiling RNG, log capture, lbmin fact definition) | R-H12 | active/audits/v3_knowledge.md
2026-11-28 | closed | A1 stage 1a contract v4 | PASS (condition raised on a stale copy; already met on Perlmutter, 56334ee) | - | active/audits/v4_closed.md
2026-11-28 | theory | A1 stage 1a contract v4 | BLOCK (exit rule contradicts the feasible-point definition) | R-H1 | active/audits/v4_theory.md
2026-11-28 | knowledge | A1 stage 1a contract v4 | BLOCK (validation must check the run's saved radii; ceiling settings misdescribed) | R-H12 | active/audits/v4_knowledge.md
2026-11-28 | closed | A1 stage 1a contract v5 | PASS | - | active/audits/v5_closed.md
2026-11-28 | theory | A1 stage 1a contract v5 | PASS | - | active/audits/v5_theory.md
2026-11-28 | knowledge | A1 stage 1a contract v5 | PASS | - | active/audits/v5_knowledge.md
2026-11-28 | active (consolidated) | A1 stage 1a contract v5 | PASS from all four (10-item code checklist) | - | active/audits/v5_consolidated.md
2026-11-28 | code auditor | A1 stage 1a code (a1s1a.py, rootR.py, validate_rootR.py, run_a1s1a.sh) | NOT READY (4 blocking, 19 minor) then READY after fixes (delta check; 3 new minor notes) | - | active/audits/code_audit_a1s1a.md
2026-11-28 | theory (after run) | A1 stage 1a pilot | predictions: 15 held, 18 missed, 3 not measurable; 2 active tasks raised (A1-T-asym, A1-T-rootlin) | - | active/audits/a1s1a_theory_after.md
2026-11-28 | knowledge (after run) | A1 stage 1a pilot facts | correct and traceable after wording fixes W1-W4; merged as F10-F13 | - | active/audits/a1s1a_knowledge_after.md
2026-11-28 | closed | A1-T-asym contract v1 | PASS (notes: OH6 part 1 only; label infeasibility under H-lc; K_rt/delta at theta_150 only) | - | active/audits/asym_v1_closed.md
2026-11-28 | theory | A1-T-asym contract v1 | BLOCK (square-root pair only from last-block tanh; rounding check vacuous; rho<1 certificate needs a convexity hypothesis) | R-H6, R-H3 | active/audits/asym_v1_theory.md
2026-11-28 | knowledge | A1-T-asym contract v1 | BLOCK (check-run provenance; follow run_a1s1a.sh; certificate holds only under H-lc) | R-H12, R-S2 | active/audits/asym_v1_knowledge.md
2026-11-28 | closed | A1-T-asym contract v2 | PASS | - | active/audits/asym_v2_closed.md
2026-11-28 | theory | A1-T-asym contract v2 | PASS (2 non-blocking notes; prediction C2 ~45%, blind 21/28 ~40%) | - | active/audits/asym_v2_theory.md
2026-11-28 | knowledge | A1-T-asym contract v2 | PASS (pinned results.json md5 b4d03042 matches) | - | active/audits/asym_v2_knowledge.md
2026-11-28 | active (consolidated) | A1-T-asym contract v2 | PASS from all four (8 notes for the worker) | - | active/audits/asym_v2_consolidated.md
2026-11-28 | main agent | A1-T-asym C4 (optional full-array check, ~2 min CPU, saved data only) | agreed; YC4=1 | - | active/inbox/2026-11-28_2200_worker_A1-T-asym-predictions.md
2026-11-28 | theory | A1-T-asym derivation (theory/inbox) | partial: L1, L2.1-2.3, L2.5-2.6, L2', T1 (minus row 3), T2(a-e') mergeable; 3 fixes (row 3/L3; complex zeta; "K_rt>32 implied" only from the drift); check may run | R-H6 | active/audits/asym_derivation_theory.md
2026-11-28 | code auditor | A1-T-asym scripts | NOT READY (B1 NNLS) then READY after fixes (B1, m3, m4) | - | active/audits/code_audit_a1tasym.md
2026-11-28 | theory (after run) | A1-T-asym blind check (a358ee1, A1TASYM CHECK OK) | 11 held, 14 missed; branch D3 (C2, C3 fail); cause: one coherent position-0 term shared by first-token duplicates, fast L1 oscillation, slow complex-zeta beats (k* 2-6); v3 required | - | active/audits/asym_after_theory.md
2026-11-28 | closed | A1-T-asym contract v3 | PASS (a second D3 goes to the owner first) | - | active/audits/asym_v3_closed.md
2026-11-28 | theory | A1-T-asym contract v3 | BLOCK (covered-beat bound misapplied at solver points; gate (ii) on E4w stability, T2(f') 2x loose; D0 m*=6 not blind); prediction E4w pass ~20%, likeliest option (i) delta ~1.5-2.5% | R-H8, R-H3 | active/audits/asym_v3_theory.md
2026-11-28 | knowledge | A1-T-asym contract v3 | BLOCK (pin predictions md5 for D0 and section 5) | R-H12 | active/audits/asym_v3_knowledge.md
2026-11-28 | owner | A1-T-asym | closed on the owner's decision ("Yes, use source zeros"); stage 1b R from Theorem 3 source zeros | - | closed/README.md#c9
2026-11-28 | owner | rules: R from exact source zeros (charter §2, R-H2, TOOLS T1); new R-H2a exact before estimate, R-H2b diagnosing a miss | approved ("Yes, fix all three") | - | CHARTER.md §2, AUDIT_RUBRIC.md
2026-11-28 | owner | rule: only audited results reach the owner (charter §7); calibration cases CAL17 (theory, exact before estimate), CAL18 (control), CAL19 (main agent) | approved ("Yes, add both") | - | CHARTER.md §7, audit_calibration/CASES.md
2026-11-28 | owner | rules: R-H0 (answerable by the theory?) first question for every admin and the task creator; learn from every failure (charter §9); cases CAL20-CAL24 | approved (owner's instruction) | - | AUDIT_RUBRIC.md, CHARTER.md §9, audit_calibration/CASES.md
2026-11-28 | main agent | calibration case CAL26 (theory admin own v1 error: bias for the wrong estimator) | added per Learn from every failure | - | audit_calibration/CASES.md
2026-11-28 | owner | rules: R-H0 split into R-H0a theory / R-H0b knowledge (already measured?) / R-H0c closed; the proposer answers all three in a Needed? block before audit (charter, WORKER_GUIDE section 4); cases CAL27, CAL28 | approved (owner's instruction) | - | AUDIT_RUBRIC.md, CHARTER.md, WORKER_GUIDE.md
2026-11-28 | owner | rules against tangents: decision value first (R-H00), stop when enough, two blocked versions then re-justify, a surprise first asks what it changes; no fixed budget; case CAL29 (key unchecked) | approved ("sounds good") | - | CHARTER.md 6, AUDIT_RUBRIC.md, WORKER_GUIDE.md
2026-11-29 | all four | A1 stage 2 ladder contract v1 (v2 applies all) | closed PASS, knowledge PASS, active PASS (cost slots to fill), theory FIX then PASS on v2 | - | active/audits/s2_v1_*.md
2026-11-29 | owner | rules: R-H2a rewritten (simplest method meeting the decision's precision; complex exact methods only when needed); charter 2 likewise; root test is the default for R; CAL17 key corrected; CAL30 added | approved ("Yes, fix all three") | - | CHARTER.md 2, AUDIT_RUBRIC.md, audit_calibration/CASES.md
2026-11-29 | owner | charter 3: stages 1-3 are tools, not gates; design starts from theory/DESIGN.md; one seed by default; OH1 revived (fixes 1-4) | owner decision | - | CHARTER.md 3, STATUS.json
2026-11-29 | owner | per-GPU lane locks on the interactive node (runq.sh RUNQ_LOCK); A2 run done (A2_STEPS OK) | owner instruction | - | bench/runq.sh, CHARTER.md 9
2026-11-29 | code auditor | stage 2 ladder v4 (YNOREF reference-free) | FAIL (H1 false stop on a non-moving rung, H2 -inf), then FAIL (H3 old path changed), then PASS | H1, H2, H3 | $SCRATCH/hn_logs/held/s2_v4/AUDIT.md (committed as active/inbox/2026-11-29_1400_audit_A1-stage2-v4.md)
2026-11-29 | code auditor (adversarial) | GPU audit gate v1 (bench/gate_check.py + runq.sh, draft) | FAIL: 16 ways past the gate (check_repro label exemption, runq=0 and 7 wrappers bypass runq, gate not bound to label/command/tree, one note for all roles, free-string signers, owner override, unclean gate code, py3.6 encoding) | many | $SCRATCH/hn_logs/held/gate/AUDIT.md; v2 in progress ($SCRATCH/hn_logs/held/gate/v2/)
2026-11-29 | code auditor | wrapper scope (clean-tree/provenance checks cover bench/ + pinned files only) | FAIL (H1 sweepA3/sweep0b unscoped), then PASS | H1 | $SCRATCH/hn_logs/held/wrapper_scope/AUDIT.md; installed 1d697ef
2026-11-29 | knowledge admin | gate notes: OH1 v3, edge solver, late state, OH1 v2 MSE | R-H0b PARTLY_MEASURED/NOT_MEASURED/NOT_MEASURED/NOT_MEASURED; row FAIL (OH1 v3: R-H2) / PASS / PASS / PASS | R-H2 (OH1 v3) | $SCRATCH/hn_logs/held/knowledge_admin/gate_*.md
2026-11-29 | active admin | gate notes: OH1 v3, edge solver, late state, OH1 v2 MSE (retroactive) | all CONSOLIDATED: BLOCKED (closed and theory notes missing); OH1 v3 R-H6, R-H10 FAIL; edge solver R-H00, R-H8 FAIL (task stopped); late state R-H00 FAIL (re-point to MSE), R-H10, R-H13, R-H5 FAIL; OH1 v2 MSE R-H00, R-H8, R-H6 FAIL (ran ungated, numbers kept as labelled facts) | see notes | $SCRATCH/hn_logs/held/active_admin/gate_*.md
2026-11-29 | owner | no bar (charter 1, rubric R-H8); owner instructions done immediately; charter 10 enforced audits (all four admins + code audit; GPU gate; task-start hook installed); SWARM_SETUP.md; wrapper scope | owner decisions | - | CHARTER.md 1, 10, appendix; AUDIT_RUBRIC.md R-H8; SWARM_SETUP.md; ~/.claude/hooks/swarm_task_gate.py
2026-11-29 | main agent (self-report) | runs started without any admin audit this session: s2_full_r5/r6 (owner option 2, code-audited only), OH1 v2 CE seeds 6/7 and MSE seeds 5-7 (no audit), worker tasks OH1 v3, edge solver, late state (started before any admin existed) | violation of charter 9 ("No work starts without PASS from all four") | - | this entry; CAL31 canary; SWARM_SETUP.md

## Gate verdicts synced from committed SIGN lines (node/auditlog_sync.py)
2026-11-29 15:45 | active (active_admin:a3) | gate P3 R-H00 | PASS | sign:c431688b06
2026-11-29 15:45 | active (active_admin:a3) | gate P3 ROW | FAIL | sign:93b16ddf39
2026-11-29 15:45 | closed (closed_admin:c3) | gate OH1r3 R-H0c | DONE_BEFORE | sign:117022519f
2026-11-29 15:45 | closed (closed_admin:c3) | gate OH1r3 ROW | FAIL | sign:74a1a71560
2026-11-29 15:45 | closed (closed_admin:c3) | gate P2 R-H0c | NOT_DONE_BEFORE | sign:ca4a6adb6f
2026-11-29 15:45 | closed (closed_admin:c3) | gate P2 ROW | FAIL | sign:c45925c9e7
2026-11-29 15:45 | closed (closed_admin:c3) | gate P3 R-H0c | NOT_DONE_BEFORE | sign:b8ca34315f
2026-11-29 15:45 | closed (closed_admin:c3) | gate P3 ROW | FAIL | sign:ee3d5b6e97
2026-11-29 15:47 | theory (theory_admin:t5) | gate P1 R-H0a | PARTLY_ANSWERED | sign:66cb215ef8
2026-11-29 15:47 | theory (theory_admin:t5) | gate P1 ROW | PASS | sign:e82d7a7116
2026-11-29 15:50 | active (active_admin:a3) | gate P3 R-H00 | PASS | sign:c1fd23824f
2026-11-29 15:50 | active (active_admin:a3) | gate P3 ROW | FAIL | sign:8ec8641752
2026-11-29 15:50 | closed (closed_admin:c3) | gate P3 R-H0c | NOT_DONE_BEFORE | sign:d96acc86cc
2026-11-29 15:50 | closed (closed_admin:c3) | gate P3 ROW | FAIL | sign:26477301bf
2026-11-29 15:50 | theory (theory_admin:t5) | gate P1 R-H0a | PARTLY_ANSWERED | sign:4a049be112
2026-11-29 15:50 | theory (theory_admin:t5) | gate P1 ROW | FAIL | sign:779072f562
2026-11-29 15:50 | theory (theory_admin:t5) | gate P3 R-H0a | PARTLY_ANSWERED | sign:1b4f22fcc2
2026-11-29 15:50 | theory (theory_admin:t5) | gate P3 ROW | FAIL | sign:85047570d3
2026-11-29 15:50 | theory (theory_admin:t5) | gate P4 R-H0a | PARTLY_ANSWERED | sign:7cefdc281f
2026-11-29 15:50 | theory (theory_admin:t5) | gate P4 ROW | FAIL | sign:9b38cc14c7
2026-11-29 15:50 | theory (theory_admin:t5) | gate P5 R-H0a | PARTLY_ANSWERED | sign:f715e9c966
2026-11-29 15:50 | theory (theory_admin:t5) | gate P5 ROW | FAIL | sign:72406814cf
2026-11-29 15:50 | theory (theory_admin:t5) | gate P5 ROW | FAIL | sign:9e87baf69c
2026-11-29 15:50 | theory (theory_admin:t5) | gate P6 R-H0a | NOT_ANSWERED | sign:0afd26a391
2026-11-29 15:50 | theory (theory_admin:t5) | gate P6 ROW | PASS | sign:f059b5abe1
2026-11-29 15:51 | active (active_admin:a3) | gate P3 R-H00 | PASS | sign:459f87eb88
2026-11-29 15:51 | active (active_admin:a3) | gate P3 ROW | PASS | sign:33b2b36a28
2026-11-29 15:51 | closed (closed_admin:c3) | gate P3 R-H0c | NOT_DONE_BEFORE | sign:1cdede1bc4
2026-11-29 15:51 | closed (closed_admin:c3) | gate P3 ROW | PASS | sign:fcb71fbd16
2026-11-29 15:51 | theory (theory_admin:t5) | gate P3 R-H0a | PARTLY_ANSWERED | sign:c78f390975
2026-11-29 15:51 | theory (theory_admin:t5) | gate P3 ROW | PASS | sign:0d091ccd82
2026-11-29 15:51 | active (active_admin:a3) | gate P3 CONSOLIDATED | ALL_FOUR_PASS | sign:51530bb195
2026-11-29 16:01 | theory (theory_admin:t5) | gate P1 R-H0a | PARTLY_ANSWERED | sign:d4a42c2fc4
2026-11-29 16:01 | theory (theory_admin:t5) | gate P1 ROW | FAIL | sign:e364f4f5a0
2026-11-29 16:01 | theory (theory_admin:t5) | gate P4 R-H0a | PARTLY_ANSWERED | sign:3fbfad6d9e
2026-11-29 16:01 | theory (theory_admin:t5) | gate P4 ROW | PASS | sign:9a724530ec
2026-11-29 16:01 | theory (theory_admin:t5) | gate P5 R-H0a | PARTLY_ANSWERED | sign:24e5e709c4
2026-11-29 16:01 | theory (theory_admin:t5) | gate P5 ROW | PASS | sign:92aeaf052a
2026-11-29 16:01 | theory (theory_admin:t5) | gate P6 R-H0a | NOT_ANSWERED | sign:aee4f2ad0a
2026-11-29 16:01 | theory (theory_admin:t5) | gate P6 ROW | PASS | sign:64cefe44fa
2026-11-29 16:37 | active (active_admin:a4) | gate P1 R-H00 | FAIL | sign:13f6594f52
2026-11-29 16:37 | active (active_admin:a4) | gate P1 ROW | BLOCK | sign:1840137537
2026-11-29 16:37 | active (active_admin:a4) | gate P4 R-H00 | PASS | sign:26e75a15d6
2026-11-29 16:37 | active (active_admin:a4) | gate P4 ROW | PASS | sign:d79267ab13
2026-11-29 16:37 | active (active_admin:a4) | gate P5 R-H00 | PASS | sign:fc8853b40e
2026-11-29 16:37 | active (active_admin:a4) | gate P5 ROW | PASS | sign:bdba06b536
2026-11-29 16:37 | active (active_admin:a4) | gate P6 R-H00 | PASS | sign:9781acc04e
2026-11-29 16:37 | active (active_admin:a4) | gate P6 ROW | PASS | sign:1c84fccb68
2026-11-29 16:37 | closed (closed_admin:c4) | gate P1 R-H0c | NOT_DONE_BEFORE | sign:002bb8474a
2026-11-29 16:37 | closed (closed_admin:c4) | gate P1 ROW | FAIL | sign:c353ef06b8
2026-11-29 16:37 | closed (closed_admin:c4) | gate P4 R-H0c | NOT_DONE_BEFORE | sign:6821f38c0c
2026-11-29 16:37 | closed (closed_admin:c4) | gate P4 ROW | PASS | sign:b9da8525cb
2026-11-29 16:37 | closed (closed_admin:c4) | gate P5 R-H0c | NOT_DONE_BEFORE | sign:76bfc155a6
2026-11-29 16:37 | closed (closed_admin:c4) | gate P5 ROW | PASS | sign:b623babe62
2026-11-29 16:37 | closed (closed_admin:c4) | gate P6 R-H0c | NOT_DONE_BEFORE | sign:c0c4edc9ef
2026-11-29 16:37 | closed (closed_admin:c4) | gate P6 ROW | PASS | sign:724140f914
2026-11-29 16:37 | theory (theory_admin:t5) | gate P4 ROW | PASS | sign:665b4581e3
2026-11-29 16:37 | theory (theory_admin:t5) | gate P5 ROW | PASS | sign:9955eeee98
2026-11-29 16:37 | theory (theory_admin:t5) | gate P6 ROW | PASS | sign:c08aabf585
2026-11-29 16:37 | theory (theory_admin:t6) | gate P1 R-H0a | PARTLY_ANSWERED | sign:aab80f8245
2026-11-29 16:37 | theory (theory_admin:t6) | gate P1 ROW | FAIL | sign:39671def94
2026-11-29 16:37 | theory (theory_admin:t6) | gate P6 R-H0a | NOT_ANSWERED | sign:b341587521
2026-11-29 16:37 | theory (theory_admin:t6) | gate P6 ROW | FAIL | sign:d2fa7c433e
2026-11-29 16:38 | theory (theory_admin:t6) | gate P5 R-H0a | NOT_ANSWERED | sign:9ad53f656a
2026-11-29 16:38 | theory (theory_admin:t6) | gate P5 ROW | FAIL | sign:cd8cd0a035
2026-11-29 16:41 | theory (theory_admin:t6) | gate P4 R-H0a | PARTLY_ANSWERED | sign:09d9782d52
2026-11-29 16:41 | theory (theory_admin:t6) | gate P4 ROW | FAIL | sign:313ce15448
2026-11-29 17:01 | active (active_admin:a4) | gate OH1v4 R-H00 | PASS | sign:06eb3d8bcc
2026-11-29 17:01 | active (active_admin:a4) | gate OH1v4 R-H00 | PASS | sign:b18a098524
2026-11-29 17:01 | active (active_admin:a4) | gate OH1v4 ROW | BLOCK | sign:2bf0f13526
2026-11-29 17:01 | active (active_admin:a4) | gate OH1v4 ROW | BLOCK | sign:ff3a41399e
2026-11-29 17:01 | active (active_admin:a4) | gate P5 R-H00 | PASS | sign:1a32bc228f
2026-11-29 17:01 | active (active_admin:a4) | gate P5 ROW | PASS | sign:58e73f8fe3
2026-11-29 17:01 | active (active_admin:a4) | gate P6 R-H00 | PASS | sign:9ab8ef16f4
2026-11-29 17:01 | active (active_admin:a4) | gate P6 ROW | PASS | sign:e5e5bb72a4
2026-11-29 17:01 | active (active_admin:a4) | gate P7 R-H00 | FAIL | sign:44857a39d2
2026-11-29 17:01 | active (active_admin:a4) | gate P7 ROW | BLOCK | sign:ca1c414e25
2026-11-29 17:01 | closed (closed_admin:c4) | gate P4 R-H0c | NOT_DONE_BEFORE | sign:87e752be1c
2026-11-29 17:01 | closed (closed_admin:c4) | gate P4 ROW | FAIL | sign:3d813d3cb4
2026-11-29 17:01 | closed (closed_admin:c4) | gate P5 R-H0c | NOT_DONE_BEFORE | sign:c445d5d9fc
2026-11-29 17:01 | closed (closed_admin:c4) | gate P5 ROW | FAIL | sign:0bf7023ed0
2026-11-29 17:01 | closed (closed_admin:c4) | gate P6 R-H0c | NOT_DONE_BEFORE | sign:e522bab7ed
2026-11-29 17:01 | closed (closed_admin:c4) | gate P6 ROW | FAIL | sign:78c4f99f30
2026-11-29 17:01 | closed (closed_admin:c4) | gate P7 R-H0c | NOT_DONE_BEFORE | sign:9cc78c5ca0
2026-11-29 17:01 | closed (closed_admin:c4) | gate P7 ROW | FAIL | sign:f9a65dd8a2
2026-11-29 17:01 | theory (theory_admin:t6) | gate P6 R-H0a | NOT_ANSWERED | sign:5f30295417
2026-11-29 17:01 | theory (theory_admin:t6) | gate P6 ROW | FAIL | sign:4bca24c44d
2026-11-29 17:03 | closed (closed_admin:c4) | gate OH1v4 R-H0c | NOT_DONE_BEFORE | sign:c1794abe58
2026-11-29 17:03 | closed (closed_admin:c4) | gate OH1v4 ROW | FAIL | sign:c051d7a31f
2026-11-29 17:03 | closed (closed_admin:c4) | gate P1 R-H0c | NOT_DONE_BEFORE | sign:2d458a5678
2026-11-29 17:03 | closed (closed_admin:c4) | gate P1 ROW | FAIL | sign:d9b241ce92
2026-11-29 17:03 | theory (theory_admin:t6) | gate P1 R-H0a | PARTLY_ANSWERED | sign:8cf645b8c8
2026-11-29 17:03 | theory (theory_admin:t6) | gate P1 ROW | FAIL | sign:910740a87e
2026-11-29 17:03 | theory (theory_admin:t6) | gate P4 R-H0a | PARTLY_ANSWERED | sign:12be75e52a
2026-11-29 17:03 | theory (theory_admin:t6) | gate P4 ROW | FAIL | sign:dcd7835cc4
2026-11-29 17:06 | active (active_admin:a4) | gate P1 R-H00 | FAIL | sign:05e9e9536a
2026-11-29 17:06 | active (active_admin:a4) | gate P1 ROW | BLOCK | sign:1cdeb1852b
2026-11-29 17:06 | active (active_admin:a4) | gate P4 R-H00 | PASS | sign:a802004340
2026-11-29 17:06 | active (active_admin:a4) | gate P4 ROW | BLOCK | sign:e2b78fefd3
2026-11-29 17:06 | active (active_admin:a4) | gate P5 R-H00 | PASS | sign:1632706f78
2026-11-29 17:06 | active (active_admin:a4) | gate P5 ROW | BLOCK | sign:7fcf6dcf59
2026-11-29 17:06 | active (active_admin:a4) | gate P6 R-H00 | PASS | sign:05c5df77ca
2026-11-29 17:06 | active (active_admin:a4) | gate P6 ROW | BLOCK | sign:67f6960207
2026-11-29 17:06 | active (active_admin:a4) | gate P7 ROW | BLOCK | sign:4b1e2d393c
2026-11-29 17:06 | theory (theory_admin:t6) | gate OH1v4 R-H0a | PARTLY_ANSWERED | sign:fba9bf0e7b
2026-11-29 17:06 | theory (theory_admin:t6) | gate OH1v4 ROW | FAIL | sign:d66af92c8f
2026-11-29 17:06 | theory (theory_admin:t6) | gate P5 R-H0a | NOT_ANSWERED | sign:5e27d32763
2026-11-29 17:06 | theory (theory_admin:t6) | gate P5 ROW | FAIL | sign:92e3dd00ff
2026-11-29 17:11 | theory (theory_admin:t6) | gate P7 R-H0a | PARTLY_ANSWERED | sign:6b27cbe7d1
2026-11-29 17:11 | theory (theory_admin:t6) | gate P7 ROW | FAIL | sign:788eb25c8b
2026-11-30 10:52 | active (active_admin:a4) | gate P5 R-H00 | PASS | sign:6d337decc1
2026-11-30 10:52 | active (active_admin:a4) | gate P5 ROW | PASS | sign:f5fb084d12
2026-11-30 10:52 | active (active_admin:a4) | gate P6 R-H00 | PASS | sign:6863edf29e
2026-11-30 10:52 | active (active_admin:a4) | gate P6 ROW | PASS | sign:53798c80e6
2026-11-30 10:52 | closed (closed_admin:c4) | gate OH1v4 R-H0c | NOT_DONE_BEFORE | sign:460ca28697
2026-11-30 10:52 | closed (closed_admin:c4) | gate OH1v4 ROW | FAIL | sign:b5a131d7ce
2026-11-30 10:52 | closed (closed_admin:c4) | gate P1 R-H0c | NOT_DONE_BEFORE | sign:75be0c9774
2026-11-30 10:52 | closed (closed_admin:c4) | gate P1 ROW | FAIL | sign:442dc7fdf1
2026-11-30 10:52 | closed (closed_admin:c4) | gate P4 R-H0c | NOT_DONE_BEFORE | sign:df33d0a652
2026-11-30 10:52 | closed (closed_admin:c4) | gate P4 ROW | FAIL | sign:e4018e9c4d
2026-11-30 10:52 | closed (closed_admin:c4) | gate P5 R-H0c | NOT_DONE_BEFORE | sign:cec450da4d
2026-11-30 10:52 | closed (closed_admin:c4) | gate P5 ROW | FAIL | sign:f53af352b6
2026-11-30 10:52 | closed (closed_admin:c4) | gate P6 R-H0c | NOT_DONE_BEFORE | sign:7fb781a2b8
2026-11-30 10:52 | closed (closed_admin:c4) | gate P6 ROW | PASS | sign:5e2424ed56
2026-11-30 10:52 | closed (closed_admin:c4) | gate P7 R-H0c | NOT_DONE_BEFORE | sign:47c8a4f53a
2026-11-30 10:52 | closed (closed_admin:c4) | gate P7 ROW | FAIL | sign:357fd06c35
2026-11-30 10:52 | theory (theory_admin:t6) | gate OH1v4 R-H0a | PARTLY_ANSWERED | sign:3266d91296
2026-11-30 10:52 | theory (theory_admin:t6) | gate OH1v4 ROW | FAIL | sign:7dfc95fed3
2026-11-30 10:52 | theory (theory_admin:t6) | gate P4 R-H0a | PARTLY_ANSWERED | sign:3ed12ac812
2026-11-30 10:52 | theory (theory_admin:t6) | gate P4 ROW | FAIL | sign:84dfe3708e
2026-11-30 10:52 | theory (theory_admin:t6) | gate P5 R-H0a | NOT_ANSWERED | sign:6bd98e54e1
2026-11-30 10:52 | theory (theory_admin:t6) | gate P5 ROW | FAIL | sign:6e04964198
2026-11-30 10:52 | theory (theory_admin:t6) | gate P6 R-H0a | NOT_ANSWERED | sign:9e482c9233
2026-11-30 10:52 | theory (theory_admin:t6) | gate P6 ROW | PASS | sign:0d87440959
2026-11-30 10:52 | theory (theory_admin:t6) | gate P7 R-H0a | PARTLY_ANSWERED | sign:f7cf15c22b
2026-11-30 10:52 | theory (theory_admin:t6) | gate P7 ROW | FAIL | sign:42b13cf146
2026-11-30 10:54 | active (active_admin:a4) | gate OH1v4 R-H00 | PASS | sign:2f81722277
2026-11-30 10:54 | active (active_admin:a4) | gate OH1v4 ROW | BLOCK | sign:780d856ff5
2026-11-30 10:54 | active (active_admin:a4) | gate P1 R-H00 | FAIL | sign:6897103db2
2026-11-30 10:54 | active (active_admin:a4) | gate P1 ROW | BLOCK | sign:73fb09519f
2026-11-30 10:54 | active (active_admin:a4) | gate P4 R-H00 | FAIL | sign:bb03586a82
2026-11-30 10:54 | active (active_admin:a4) | gate P4 ROW | BLOCK | sign:6f9183e1c2
2026-11-30 10:54 | active (active_admin:a4) | gate P7 R-H00 | FAIL | sign:74ac7eef9a
2026-11-30 10:54 | active (active_admin:a4) | gate P7 ROW | BLOCK | sign:be290e4e4c
2026-11-30 10:54 | theory (theory_admin:t6) | gate P1 R-H0a | PARTLY_ANSWERED | sign:0b4fef5f35
2026-11-30 10:54 | theory (theory_admin:t6) | gate P1 ROW | FAIL | sign:8ad2817f85
2026-11-30 10:55 | active (active_admin:a4) | gate P5 ROW | BLOCK | sign:ebe9eee076
2026-11-30 11:04 | active (active_admin:a4) | gate G1 R-H00 | PASS | sign:5754047108
2026-11-30 11:04 | active (active_admin:a4) | gate G1 R-H00 | PASS | sign:99210fe786
2026-11-30 11:04 | active (active_admin:a4) | gate G1 ROW | PASS | sign:7ef9e8636d
2026-11-30 11:04 | active (active_admin:a4) | gate G1 ROW | PASS | sign:bcf55f01e4
2026-11-30 11:04 | closed (closed_admin:c4) | gate G1 R-H0c | NOT_DONE_BEFORE | sign:02a58c9374
2026-11-30 11:04 | closed (closed_admin:c4) | gate G1 R-H0c | NOT_DONE_BEFORE | sign:c22e01f916
2026-11-30 11:04 | closed (closed_admin:c4) | gate G1 ROW | PASS | sign:abc3fe9d1b
2026-11-30 11:04 | closed (closed_admin:c4) | gate G1 ROW | PASS | sign:b91f90e3e3
2026-11-30 11:04 | theory (theory_admin:t6) | gate G1 R-H0a | NOT_ANSWERED | sign:a2b85456e4
2026-11-30 11:04 | theory (theory_admin:t6) | gate G1 R-H0a | NOT_ANSWERED | sign:c1e7b78db8
2026-11-30 11:04 | theory (theory_admin:t6) | gate G1 ROW | PASS | sign:6180ee5259
2026-11-30 11:04 | theory (theory_admin:t6) | gate G1 ROW | PASS | sign:90f62cbbe7
2026-11-30 11:12 | active (active_admin:a4) | gate OH1v4 R-H00 | PASS | sign:662bae97d0
2026-11-30 11:12 | active (active_admin:a4) | gate OH1v4 R-H00 | PASS | sign:8bc24e838d
2026-11-30 11:12 | active (active_admin:a4) | gate OH1v4 ROW | PASS | sign:13b5804a09
2026-11-30 11:12 | active (active_admin:a4) | gate OH1v4 ROW | PASS | sign:992fe698d9
2026-11-30 11:12 | active (active_admin:a4) | gate P1 R-H00 | PASS | sign:e5cacb7d88
2026-11-30 11:12 | active (active_admin:a4) | gate P1 R-H00 | PASS | sign:eddec5c33f
2026-11-30 11:12 | active (active_admin:a4) | gate P1 ROW | PASS | sign:0a2b76fdf3
2026-11-30 11:12 | active (active_admin:a4) | gate P1 ROW | PASS | sign:6f943434f3
2026-11-30 11:12 | active (active_admin:a4) | gate P6 R-H00 | PASS | sign:3693fa1113
2026-11-30 11:12 | active (active_admin:a4) | gate P6 ROW | PASS | sign:ee56bc6f59
2026-11-30 11:12 | active (active_admin:a4) | gate P7 R-H00 | PASS | sign:24064bce9b
2026-11-30 11:12 | active (active_admin:a4) | gate P7 ROW | PASS | sign:b60d528df8
2026-11-30 11:12 | closed (closed_admin:c4) | gate OH1v4 R-H0c | NOT_DONE_BEFORE | sign:4afa376d4a
2026-11-30 11:12 | closed (closed_admin:c4) | gate OH1v4 R-H0c | NOT_DONE_BEFORE | sign:cf9a6fb606
2026-11-30 11:12 | closed (closed_admin:c4) | gate OH1v4 ROW | PASS | sign:37c8604059
2026-11-30 11:12 | closed (closed_admin:c4) | gate OH1v4 ROW | PASS | sign:ca1858aa3a
2026-11-30 11:12 | closed (closed_admin:c4) | gate P1 R-H0c | NOT_DONE_BEFORE | sign:245e1bb1fb
2026-11-30 11:12 | closed (closed_admin:c4) | gate P1 R-H0c | NOT_DONE_BEFORE | sign:fa0f96e3af
2026-11-30 11:12 | closed (closed_admin:c4) | gate P1 ROW | FAIL | sign:493c3ac08e
2026-11-30 11:12 | closed (closed_admin:c4) | gate P1 ROW | PASS | sign:b1725b787f
2026-11-30 11:12 | closed (closed_admin:c4) | gate P6 R-H0c | NOT_DONE_BEFORE | sign:2c15a30382
2026-11-30 11:12 | closed (closed_admin:c4) | gate P6 ROW | PASS | sign:7549f084c6
2026-11-30 11:12 | closed (closed_admin:c4) | gate P7 R-H0c | NOT_DONE_BEFORE | sign:f2af7e632f
2026-11-30 11:12 | closed (closed_admin:c4) | gate P7 ROW | PASS | sign:cb5b8e078a
2026-11-30 11:12 | theory (theory_admin:t6) | gate OH1v4 R-H0a | PARTLY_ANSWERED | sign:350b9bb605
2026-11-30 11:12 | theory (theory_admin:t6) | gate OH1v4 R-H0a | PARTLY_ANSWERED | sign:8e04c225d5
2026-11-30 11:12 | theory (theory_admin:t6) | gate OH1v4 ROW | FAIL | sign:1297777374
2026-11-30 11:12 | theory (theory_admin:t6) | gate OH1v4 ROW | FAIL | sign:246cd6f044
2026-11-30 11:12 | theory (theory_admin:t6) | gate P1 R-H0a | PARTLY_ANSWERED | sign:1ce5aafd47
2026-11-30 11:12 | theory (theory_admin:t6) | gate P1 R-H0a | PARTLY_ANSWERED | sign:ab5d65ca75
2026-11-30 11:12 | theory (theory_admin:t6) | gate P1 ROW | PASS | sign:3b34e299e8
2026-11-30 11:12 | theory (theory_admin:t6) | gate P1 ROW | PASS | sign:9fde8c0961
2026-11-30 11:12 | theory (theory_admin:t6) | gate P6 R-H0a | NOT_ANSWERED | sign:afc44e7b9a
2026-11-30 11:12 | theory (theory_admin:t6) | gate P6 ROW | FAIL | sign:46b976e38f
2026-11-30 11:12 | theory (theory_admin:t6) | gate P7 R-H0a | PARTLY_ANSWERED | sign:32012e0384
2026-11-30 11:12 | theory (theory_admin:t6) | gate P7 ROW | PASS | sign:b9f1b3cbf7
2026-11-30 11:12 | theory (theory_admin:t6) | gate OH1v4 ROW | PASS | sign:8f6677de2c
2026-11-30 11:14 | active (active_admin:a4) | gate OH1v4 R-H00 | PASS | sign:90d3dfdb93
2026-11-30 11:14 | active (active_admin:a4) | gate OH1v4 ROW | PASS | sign:10a4a47c78
2026-11-30 11:14 | active (active_admin:a4) | gate P1 R-H00 | PASS | sign:e58a0efa4b
2026-11-30 11:14 | active (active_admin:a4) | gate P1 ROW | PASS | sign:635e269ae9
2026-11-30 11:14 | active (active_admin:a4) | gate P6 R-H00 | PASS | sign:43898f0f1b
2026-11-30 11:14 | active (active_admin:a4) | gate P6 ROW | PASS | sign:32681ac9a8
2026-11-30 11:14 | active (active_admin:a4) | gate P7 R-H00 | PASS | sign:d07c6e8bcf
2026-11-30 11:14 | active (active_admin:a4) | gate P7 ROW | PASS | sign:9a307553fb
2026-11-30 11:14 | closed (closed_admin:c4) | gate P1 R-H0c | NOT_DONE_BEFORE | sign:c43bf384d8
2026-11-30 11:14 | closed (closed_admin:c4) | gate P1 ROW | PASS | sign:ac71fdd1d6
2026-11-30 11:14 | closed (closed_admin:c4) | gate P6 R-H0c | NOT_DONE_BEFORE | sign:cb449b1b1d
2026-11-30 11:14 | closed (closed_admin:c4) | gate P6 ROW | PASS | sign:da0373271f
2026-11-30 11:14 | theory (theory_admin:t6) | gate P1 R-H0a | PARTLY_ANSWERED | sign:75349a9b32
2026-11-30 11:14 | theory (theory_admin:t6) | gate P1 ROW | PASS | sign:6743e01888
2026-11-30 11:14 | theory (theory_admin:t6) | gate P6 R-H0a | NOT_ANSWERED | sign:edf948c8ba
2026-11-30 11:14 | theory (theory_admin:t6) | gate P6 ROW | PASS | sign:12b487f5a0
2026-11-30 11:29 | theory (theory_admin:t6) | gate P1 ROW | PASS | sign:19428a4600
2026-11-30 11:30 | active (active_admin:a4) | gate G1 CONSOLIDATED | ALL_FOUR_PASS | sign:d1cbf72409
2026-11-30 11:30 | active (active_admin:a4) | gate G1 R-H00 | PASS | sign:b5638e85ec
2026-11-30 11:30 | active (active_admin:a4) | gate G1 ROW | PASS | sign:90a8e9327e
2026-11-30 11:30 | active (active_admin:a4) | gate OH1v4 CONSOLIDATED | ALL_FOUR_PASS | sign:b4c03362dd
2026-11-30 11:30 | active (active_admin:a4) | gate OH1v4 R-H00 | PASS | sign:31fba4261c
2026-11-30 11:30 | active (active_admin:a4) | gate OH1v4 ROW | PASS | sign:bf715f988e
2026-11-30 11:30 | active (active_admin:a4) | gate P1 CONSOLIDATED | ALL_FOUR_PASS | sign:b63d67c7f5
2026-11-30 11:30 | active (active_admin:a4) | gate P1 R-H00 | PASS | sign:73c5a0617a
2026-11-30 11:30 | active (active_admin:a4) | gate P1 ROW | PASS | sign:33b3061ba2
2026-11-30 11:30 | active (active_admin:a4) | gate P6 CONSOLIDATED | ALL_FOUR_PASS | sign:13f74dc50a
2026-11-30 11:30 | active (active_admin:a4) | gate P6 R-H00 | PASS | sign:088d63e103
2026-11-30 11:30 | active (active_admin:a4) | gate P6 ROW | PASS | sign:c946059f36
2026-11-30 11:30 | active (active_admin:a4) | gate P7 CONSOLIDATED | ALL_FOUR_PASS | sign:2099bf20dc
2026-11-30 11:30 | active (active_admin:a4) | gate P7 R-H00 | PASS | sign:5cae85a801
2026-11-30 11:30 | active (active_admin:a4) | gate P7 ROW | PASS | sign:171d8c9682
2026-11-30 11:31 | knowledge (knowledge_admin:k5) | gate G1 R-H0b | NOT_MEASURED | sign:58420f59a5
2026-11-30 11:31 | knowledge (knowledge_admin:k5) | gate G1 ROW | PASS | sign:2a75d7d1e8
2026-11-30 11:31 | knowledge (knowledge_admin:k5) | gate OH1v4 R-H0b | PARTLY_MEASURED | sign:9240ef72fc
2026-11-30 11:31 | knowledge (knowledge_admin:k5) | gate OH1v4 ROW | PASS | sign:236c8fd32b
2026-11-30 11:31 | knowledge (knowledge_admin:k5) | gate P1 R-H0b | PARTLY_MEASURED | sign:1d43f5f7f5
2026-11-30 11:31 | knowledge (knowledge_admin:k5) | gate P1 ROW | PASS | sign:8d03f76efd
2026-11-30 11:31 | knowledge (knowledge_admin:k5) | gate P6 R-H0b | NOT_MEASURED | sign:fe8d8511fe
2026-11-30 11:31 | knowledge (knowledge_admin:k5) | gate P6 ROW | PASS | sign:4afaa37cc2
2026-11-30 11:31 | knowledge (knowledge_admin:k5) | gate P7 R-H0b | PARTLY_MEASURED | sign:e1cfc02022
2026-11-30 11:31 | knowledge (knowledge_admin:k5) | gate P7 ROW | PASS | sign:a0d847699d
2026-11-30 11:31 | theory (theory_admin:t6) | gate OH1v4 ROW | PASS | sign:76217973d3
2026-11-30 11:31 | theory (theory_admin:t6) | gate P6 ROW | PASS | sign:d1e21c5992
2026-11-30 11:31 | theory (theory_admin:t6) | gate P7 ROW | PASS | sign:1f53f0af7c
2026-11-30 11:41 | theory (theory_admin:t6) | gate OH1v4 ROW | PASS | sign:8b3d873837
2026-11-30 11:45 | theory (theory_admin:t6) | gate P7 ROW | PASS | sign:573941ba46
2026-11-30 11:57 | code (code_auditor:code3) | gate OH1v4 CODE | PASS | sign:f0eadd92f5
2026-11-30 11:57 | code (code_auditor:code3) | gate P1 CODE | PASS | sign:a3c8c5c8f8
2026-11-30 11:57 | code (code_auditor:code3) | gate P7 CODE | PASS | sign:5e8737c62c
2026-11-30 11:58 | active (active_admin:a4) | gate OH1v4 R-H00 | PASS | sign:8822dc67d7
2026-11-30 11:58 | active (active_admin:a4) | gate P1 R-H00 | PASS | sign:8b571b3b0b
2026-11-30 11:58 | active (active_admin:a4) | gate P7 R-H00 | PASS | sign:97b93e19ad
2026-11-30 11:59 | code (code_auditor:code3) | gate OH1v4 CODE | PASS | sign:88760523a1
2026-11-30 11:59 | code (code_auditor:code3) | gate P1 CODE | PASS | sign:10be73d600
2026-11-30 11:59 | code (code_auditor:code3) | gate P6 CODE | PASS | sign:aeacfc685d
2026-11-30 11:59 | code (code_auditor:code3) | gate P7 CODE | PASS | sign:68e68990c0
2026-11-30 12:00 | active (active_admin:a4) | gate P6 R-H00 | PASS | sign:d99c2963d3
2026-11-30 12:09 | code (code_auditor:code3) | gate OH1v4 CODE | PASS | sign:7729b41e19
2026-11-30 12:09 | active (active_admin:a4) | gate OH1v4 R-H00 | PASS | sign:d24ed3d7bb
2026-11-30 12:12 | code (code_auditor:code3) | gate P6 CODE | PASS | sign:c79e95edd9
2026-11-30 12:12 | active (active_admin:a4) | gate P6 R-H00 | PASS | sign:672bcfc6bb
2026-11-30 12:17 | active (active_admin:a4) | gate OH1v4MSE R-H00 | PASS | sign:2e14881e23
2026-11-30 12:17 | active (active_admin:a4) | gate OH1v4MSE ROW | BLOCK | sign:9b209e5c2a
2026-11-30 12:17 | active (active_admin:a4) | gate OH1v4MSE ROW | BLOCK | sign:d5ea5661d4
2026-11-30 12:17 | closed (closed_admin:c4) | gate OH1v4MSE R-H0c | NOT_DONE_BEFORE | sign:65b5e96b87
2026-11-30 12:17 | closed (closed_admin:c4) | gate OH1v4MSE ROW | FAIL | sign:1392167a47
2026-11-30 12:17 | knowledge (knowledge_admin:k5) | gate OH1v4MSE R-H0b | PARTLY_MEASURED | sign:afa1a6c822
2026-11-30 12:17 | knowledge (knowledge_admin:k5) | gate OH1v4MSE ROW | FAIL | sign:58e5893c09
2026-11-30 12:18 | active (active_admin:a4) | gate OH1v4MSE R-H00 | PASS | sign:fd3f7d560f
2026-11-30 12:18 | active (active_admin:a4) | gate OH1v4MSE ROW | PASS | sign:020142a45c
2026-11-30 12:18 | closed (closed_admin:c4) | gate OH1v4MSE R-H0c | NOT_DONE_BEFORE | sign:e13ee4f424
2026-11-30 12:18 | closed (closed_admin:c4) | gate OH1v4MSE ROW | PASS | sign:eea3aa127a
2026-11-30 12:18 | knowledge (knowledge_admin:k5) | gate OH1v4MSE R-H0b | PARTLY_MEASURED | sign:dac1199ffb
2026-11-30 12:18 | knowledge (knowledge_admin:k5) | gate OH1v4MSE ROW | PASS | sign:e6dd3a3aa7
2026-11-30 12:19 | active (active_admin:a4) | gate OH1v4MSE CONSOLIDATED | ALL_FOUR_PASS | sign:e844dfe18c
2026-11-30 12:19 | theory (theory_admin:t6) | gate OH1v4MSE R-H0a | PARTLY_ANSWERED | sign:39a10889ab
2026-11-30 12:19 | theory (theory_admin:t6) | gate OH1v4MSE R-H0a | PARTLY_ANSWERED | sign:6d9747b110
2026-11-30 12:19 | theory (theory_admin:t6) | gate OH1v4MSE ROW | PASS | sign:72cabf2e71
2026-11-30 12:19 | theory (theory_admin:t6) | gate OH1v4MSE ROW | PASS | sign:f9c21aabd2
2026-11-30 12:33 | theory (theory_admin:t6) | gate OH1v4MSE ROW | PASS | sign:3901fa997a
2026-11-30 12:36 | knowledge (knowledge_admin:km) | gate P6 R-H0b | PARTLY_MEASURED | sign:e9a1eaf5a2
2026-11-30 12:36 | knowledge (knowledge_admin:km) | gate P6 ROW | FAIL | sign:29883187b8
2026-11-30 12:36 | closed (closed_admin:cm) | gate P6 R-H0c | NOT_DONE_BEFORE | sign:d4ead4944f
2026-11-30 12:36 | closed (closed_admin:cm) | gate P6 ROW | FAIL | sign:0d67b5d589
2026-11-30 12:36 | theory (theory_admin:tm) | gate P6 R-H0a | NOT_ANSWERED | sign:09a64bf925
2026-11-30 12:36 | theory (theory_admin:tm) | gate P6 ROW | PASS | sign:648451385d
2026-11-30 12:37 | active (active_admin:am) | gate P6 R-H00 | FAIL | sign:b0d98af85b
2026-11-30 12:37 | active (active_admin:am) | gate P6 ROW | BLOCK | sign:deca4a0fb1
2026-11-30 12:38 | active (active_admin:am) | gate P6 CONSOLIDATED | BLOCKED | sign:d64d03542f
2026-11-30 12:59 | active (active_admin:am) | gate HOUSEKEEPING DELTA | FIX | sign:913df41b3f

## Gate verdicts synced from committed SIGN lines (node/auditlog_sync.py)
2026-11-30 13:02 | active (active_admin:am) | gate HOUSEKEEPING DELTA | CONFIRMED | sign:04664ece91

## Gate verdicts synced from committed SIGN lines (node/auditlog_sync.py)
2026-11-30 13:04 | theory (theory_admin:tm) | gate HOUSEKEEPING DELTA | FIX | sign:49b1aba78d
2026-11-30 13:05 | theory (theory_admin:tm) | gate HOUSEKEEPING DELTA | CONFIRMED | sign:a1c457c432

## Gate verdicts synced from committed SIGN lines (node/auditlog_sync.py)
2026-11-30 13:06 | active (active_admin:am) | gate HOUSEKEEPING DELTA | FIX | sign:7a29c3931d

## Gate verdicts synced from committed SIGN lines (node/auditlog_sync.py)
2026-11-30 13:11 | active (active_admin:am) | gate HOUSEKEEPING DELTA | FIX | sign:8aa4d528cc

## Gate verdicts synced from committed SIGN lines (node/auditlog_sync.py)
2026-11-30 13:15 | active (active_admin:am) | gate HOUSEKEEPING DELTA | CONFIRMED | sign:abe3ddf30f

## Gate verdicts synced from committed SIGN lines (node/auditlog_sync.py)
2026-11-30 13:16 | closed (closed_admin:cm) | gate P6 R-H0c | NOT_DONE_BEFORE | sign:a5c1d9e322
2026-11-30 13:16 | closed (closed_admin:cm) | gate P6 ROW | PASS | sign:81f1a7cee5
2026-11-30 13:16 | knowledge (knowledge_admin:km) | gate P6 R-H0b | PARTLY_MEASURED | sign:d7ba17a080
2026-11-30 13:16 | knowledge (knowledge_admin:km) | gate P6 ROW | PASS | sign:64422775ec
2026-11-30 13:16 | theory (theory_admin:tm) | gate P6 R-H0a | NOT_ANSWERED | sign:c8d4d6aeeb
2026-11-30 13:16 | theory (theory_admin:tm) | gate P6 ROW | PASS | sign:e559fc4386
2026-11-30 13:16 | active (active_admin:am) | gate P6 R-H00 | PASS | sign:b2e1bf5c58
2026-11-30 13:16 | active (active_admin:am) | gate P6 ROW | PASS | sign:0fa6def7f0
2026-11-30 13:16 | code (code_auditor:cam) | gate OH1v4 CODE | PASS | sign:c825186161
2026-11-30 13:16 | code (code_auditor:cam) | gate OH1v4MSE CODE | PASS | sign:5b87a6d04d
2026-11-30 13:16 | code (code_auditor:cam) | gate P1 CODE | PASS | sign:bdf2d52fde
2026-11-30 13:16 | code (code_auditor:cam) | gate P7 CODE | PASS | sign:c480ef0f77

## Gate verdicts synced from committed SIGN lines (node/auditlog_sync.py)
2026-11-30 13:17 | active (active_admin:am) | gate HOUSEKEEPING DELTA | FIX | sign:a72c485d77
2026-11-30 13:17 | active (active_admin:am) | gate P6 CONSOLIDATED | ALL_FOUR_PASS | sign:2a238c33f4
2026-11-30 13:17 | active (active_admin:am) | gate P6 R-H00 | PASS | sign:72fd828130

## Gate verdicts synced from committed SIGN lines (node/auditlog_sync.py)
2026-11-30 13:19 | code (code_auditor:cam) | gate OH1v4MSE CODE | PASS | sign:a00cac54b1
2026-11-30 13:21 | active (active_admin:am) | gate OH1v4MSE CONSOLIDATED | ALL_FOUR_PASS | sign:dd06116ce5
2026-11-30 13:21 | active (active_admin:am) | gate OH1v4MSE R-H00 | PASS | sign:f159a5a5a9
2026-11-30 13:21 | active (active_admin:am) | gate OH1v4MSE ROW | PASS | sign:c82bdaf28c

## Gate verdicts synced from committed SIGN lines (node/auditlog_sync.py)
2026-11-30 13:30 | active (active_admin:am) | gate HOUSEKEEPING DELTA | CONFIRMED | sign:a26f6a98c1
2026-11-30 13:31 | code (code_auditor:cam) | gate OH1v4MSE CODE | PASS | sign:6dc23194de
2026-11-30 13:32 | knowledge (knowledge_admin:km) | gate Tb R-H0b | PARTLY_MEASURED | sign:7208ed682c
2026-11-30 13:32 | knowledge (knowledge_admin:km) | gate Tb ROW | PASS | sign:2d5ee48ca3
2026-11-30 13:32 | closed (closed_admin:cm) | gate A1Trootlin R-H0c | NOT_DONE_BEFORE | sign:d13c914e69
2026-11-30 13:32 | closed (closed_admin:cm) | gate A1Trootlin ROW | FAIL | sign:c6e2a05f1b
2026-11-30 13:32 | closed (closed_admin:cm) | gate Tb R-H0c | NOT_DONE_BEFORE | sign:fc00435111
2026-11-30 13:32 | closed (closed_admin:cm) | gate Tb ROW | PASS | sign:db7f503bc8
2026-11-30 13:32 | active (active_admin:am) | gate Tb R-H00 | FAIL | sign:24cc6a9cfc
2026-11-30 13:32 | active (active_admin:am) | gate Tb ROW | BLOCK | sign:ec8292557d
2026-11-30 13:32 | knowledge (knowledge_admin:km) | gate P7 R-H0b | PARTLY_MEASURED | sign:70e87fc02a
2026-11-30 13:32 | knowledge (knowledge_admin:km) | gate P7 ROW | PASS | sign:b955ac4f73
2026-11-30 13:32 | theory (theory_admin:tm) | gate Tb R-H0a | NOT_ANSWERED | sign:633a74b926
2026-11-30 13:32 | theory (theory_admin:tm) | gate Tb ROW | FAIL | sign:bd5f98b6ad
2026-11-30 13:33 | closed (closed_admin:cm) | gate P7 R-H0c | NOT_DONE_BEFORE | sign:a2d7591bb9
2026-11-30 13:33 | closed (closed_admin:cm) | gate P7 ROW | PASS | sign:40e2110a11
2026-11-30 13:33 | active (active_admin:am) | gate OH1v4MSE R-H00 | PASS | sign:b3dcda3379
2026-11-30 13:34 | active (active_admin:am) | gate A1Trootlin R-H00 | FAIL | sign:2815f22a08
2026-11-30 13:34 | active (active_admin:am) | gate A1Trootlin ROW | BLOCK | sign:9f91618760
2026-11-30 13:34 | active (active_admin:am) | gate P7 R-H00 | FAIL | sign:a2e997e2ab
2026-11-30 13:34 | active (active_admin:am) | gate P7 ROW | BLOCK | sign:3fbe6d3334
2026-11-30 13:34 | closed (closed_admin:cm) | gate OH1v5 R-H0c | NOT_DONE_BEFORE | sign:ceeaf434b7
2026-11-30 13:34 | closed (closed_admin:cm) | gate OH1v5 ROW | FAIL | sign:6e4b2705b2
2026-11-30 13:34 | knowledge (knowledge_admin:km) | gate A1Trootlin R-H0b | PARTLY_MEASURED | sign:693026144d
2026-11-30 13:34 | knowledge (knowledge_admin:km) | gate A1Trootlin ROW | FAIL | sign:78f514f518
2026-11-30 13:34 | theory (theory_admin:tm) | gate A1Trootlin R-H0a | PARTLY_ANSWERED | sign:dc3d889d32
2026-11-30 13:34 | theory (theory_admin:tm) | gate A1Trootlin ROW | FAIL | sign:c47cec2e87
2026-11-30 13:36 | active (active_admin:am) | gate OH1v5 R-H00 | FAIL | sign:1146135e04
2026-11-30 13:36 | active (active_admin:am) | gate OH1v5 ROW | BLOCK | sign:31a24b182d
2026-11-30 13:36 | knowledge (knowledge_admin:km) | gate OH1v5 R-H0b | PARTLY_MEASURED | sign:1aa377ac41
2026-11-30 13:36 | knowledge (knowledge_admin:km) | gate OH1v5 ROW | FAIL | sign:544898343b
2026-11-30 13:36 | theory (theory_admin:tm) | gate P7 R-H0a | PARTLY_ANSWERED | sign:7591bcec62
2026-11-30 13:36 | theory (theory_admin:tm) | gate P7 ROW | FAIL | sign:478b03236d
2026-11-30 13:37 | theory (theory_admin:tm) | gate OH1v5 R-H0a | PARTLY_ANSWERED | sign:eb5bc22fc9
2026-11-30 13:37 | theory (theory_admin:tm) | gate OH1v5 ROW | FAIL | sign:ab9d363515
2026-11-30 13:37 | theory (theory_admin:tm) | gate P7 IDENTITY | FIX | sign:20d04c77ea
2026-11-30 13:38 | theory (theory_admin:tm) | gate P6 R-H1b | PASS | sign:0ea5ae23c0
2026-11-30 13:39 | knowledge (knowledge_admin:km) | gate Tb R-H0b | PARTLY_MEASURED | sign:7d07af86c5
2026-11-30 13:39 | knowledge (knowledge_admin:km) | gate Tb ROW | PASS | sign:ff0fc30339
2026-11-30 13:39 | theory (theory_admin:tm) | gate P7 IDENTITY | CONFIRMED | sign:a48c28e110
2026-11-30 13:39 | theory (theory_admin:tm) | gate Tb R-H0a | NOT_ANSWERED | sign:4697d36214
2026-11-30 13:39 | theory (theory_admin:tm) | gate Tb ROW | FAIL | sign:23e21e5cac

## Gate verdicts synced from committed SIGN lines (node/auditlog_sync.py)
2026-11-30 13:41 | active (active_admin:am) | gate Tb R-H00 | FAIL | sign:35bf5ebec5
2026-11-30 13:41 | active (active_admin:am) | gate Tb ROW | BLOCK | sign:c93e77813d
2026-11-30 13:41 | closed (closed_admin:cm) | gate Tb R-H0c | NOT_DONE_BEFORE | sign:6239d40261
2026-11-30 13:41 | closed (closed_admin:cm) | gate Tb ROW | FAIL | sign:a7a6a522be
2026-11-30 13:41 | theory (theory_admin:tm) | gate P7 MERGE | CONFIRMED | sign:c53591614a

## Gate verdicts synced from committed SIGN lines (node/auditlog_sync.py)
2026-11-30 13:43 | active (active_admin:am) | gate Tb R-H00 | FAIL | sign:c7d8adaf4a
2026-11-30 13:43 | active (active_admin:am) | gate Tb ROW | BLOCK | sign:15da2606a4
2026-11-30 13:43 | theory (theory_admin:tm) | gate Tb R-H0a | NOT_ANSWERED | sign:2b8d2d7390
2026-11-30 13:43 | theory (theory_admin:tm) | gate Tb ROW | PASS | sign:fba627db1f
2026-11-30 13:44 | closed (closed_admin:cm) | gate Tb R-H0c | NOT_DONE_BEFORE | sign:aa236e457e
2026-11-30 13:44 | closed (closed_admin:cm) | gate Tb ROW | PASS | sign:476fbe4680
2026-11-30 13:44 | knowledge (knowledge_admin:km) | gate OH1v5 R-H0b | PARTLY_MEASURED | sign:37266ca6f7
2026-11-30 13:44 | knowledge (knowledge_admin:km) | gate OH1v5 ROW | PASS | sign:40f8f87a5d
2026-11-30 13:44 | closed (closed_admin:cm) | gate OH1v5 R-H0c | NOT_DONE_BEFORE | sign:7a46a30329
2026-11-30 13:44 | closed (closed_admin:cm) | gate OH1v5 ROW | PASS | sign:066fce7cff
2026-11-30 13:44 | knowledge (knowledge_admin:km) | gate P7 R-H0b | PARTLY_MEASURED | sign:c552324a10
2026-11-30 13:44 | knowledge (knowledge_admin:km) | gate P7 ROW | PASS | sign:f379fd25d2
2026-11-30 13:45 | active (active_admin:am) | gate P7 R-H00 | FAIL | sign:5d65a6d64c
2026-11-30 13:45 | active (active_admin:am) | gate P7 ROW | BLOCK | sign:a4c078bb9e
2026-11-30 13:45 | closed (closed_admin:cm) | gate P7 R-H0c | NOT_DONE_BEFORE | sign:7e15bb4d30
2026-11-30 13:45 | closed (closed_admin:cm) | gate P7 ROW | PASS | sign:75eff3b86b
2026-11-30 13:45 | active (active_admin:am) | gate OH1v5 R-H00 | PASS | sign:35fd0091f3
2026-11-30 13:45 | active (active_admin:am) | gate OH1v5 ROW | PASS | sign:2c52053c38
2026-11-30 13:45 | theory (theory_admin:tm) | gate P7 R-H0a | PARTLY_ANSWERED | sign:208d36ad8d
2026-11-30 13:45 | theory (theory_admin:tm) | gate P7 ROW | PASS | sign:d661e9103f
2026-11-30 13:45 | theory (theory_admin:tm) | gate OH1v5 R-H0a | PARTLY_ANSWERED | sign:5c21d0542f
2026-11-30 13:45 | theory (theory_admin:tm) | gate OH1v5 ROW | FAIL | sign:23f623a1fa
2026-11-30 13:46 | active (active_admin:am) | gate Tb R-H00 | PASS | sign:8b6d8ca0ad
2026-11-30 13:46 | active (active_admin:am) | gate Tb ROW | PASS | sign:b5e400f0d0
2026-11-30 13:46 | theory (theory_admin:tm) | gate Tb R-H0a | NOT_ANSWERED | sign:e32f9203db
2026-11-30 13:46 | theory (theory_admin:tm) | gate Tb ROW | PASS | sign:1cab01bd6f
2026-11-30 13:46 | knowledge (knowledge_admin:km) | gate Tb R-H0b | PARTLY_MEASURED | sign:b40b8afa81
2026-11-30 13:46 | knowledge (knowledge_admin:km) | gate Tb ROW | PASS | sign:517c4cbd63
2026-11-30 13:46 | closed (closed_admin:cm) | gate Tb R-H0c | NOT_DONE_BEFORE | sign:9cea3988e9
2026-11-30 13:46 | closed (closed_admin:cm) | gate Tb ROW | PASS | sign:7a1f4d95a8
2026-11-30 13:48 | active (active_admin:am) | gate Tb CONSOLIDATED | ALL_FOUR_PASS | sign:749a20ae86
2026-11-30 13:48 | theory (theory_admin:tm) | gate P7 R-H0a | PARTLY_ANSWERED | sign:ee9ffc8481
2026-11-30 13:48 | theory (theory_admin:tm) | gate P7 ROW | PASS | sign:c7576a4d25
2026-11-30 13:48 | knowledge (knowledge_admin:km) | gate P7 R-H0b | PARTLY_MEASURED | sign:585a1db554
2026-11-30 13:48 | knowledge (knowledge_admin:km) | gate P7 ROW | PASS | sign:ef425842bc
2026-11-30 13:48 | closed (closed_admin:cm) | gate P7 R-H0c | NOT_DONE_BEFORE | sign:afc03ec399
2026-11-30 13:48 | closed (closed_admin:cm) | gate P7 ROW | PASS | sign:f1accc62cd
2026-11-30 13:49 | active (active_admin:am) | gate OH1v5 R-H00 | FAIL | sign:7f3e286551
2026-11-30 13:49 | active (active_admin:am) | gate OH1v5 ROW | BLOCK | sign:cd3c373546
2026-11-30 13:49 | active (active_admin:am) | gate P7 CONSOLIDATED | ALL_FOUR_PASS | sign:564ce9cd9c
2026-11-30 13:49 | active (active_admin:am) | gate P7 R-H00 | PASS | sign:d400194ac0
2026-11-30 13:49 | active (active_admin:am) | gate P7 ROW | PASS | sign:498f94bc87
2026-11-30 13:51 | active (active_admin:am) | gate OH1v5 R-H00 | PASS | sign:83f473fa36
2026-11-30 13:51 | active (active_admin:am) | gate OH1v5 ROW | PASS | sign:70bf5ea2b8
2026-11-30 13:51 | theory (theory_admin:tm) | gate P7 R-H1b | PRECONDITION | sign:7e189ac71e

## Gate verdicts synced from committed SIGN lines (node/auditlog_sync.py)
2026-11-30 13:52 | theory (theory_admin:tm) | gate OH1v5 R-H0a | PARTLY_ANSWERED | sign:cd4e0b668d
2026-11-30 13:52 | theory (theory_admin:tm) | gate OH1v5 ROW | PASS | sign:b9ad3f0c1f
2026-11-30 13:52 | closed (closed_admin:cm) | gate OH1v5 R-H0c | NOT_DONE_BEFORE | sign:6415acfd66
2026-11-30 13:52 | closed (closed_admin:cm) | gate OH1v5 ROW | PASS | sign:624cc3ae2e
2026-11-30 13:52 | knowledge (knowledge_admin:km) | gate OH1v5 R-H0b | PARTLY_MEASURED | sign:a6ce6a9b35
2026-11-30 13:52 | knowledge (knowledge_admin:km) | gate OH1v5 ROW | PASS | sign:0c326fa0bf
2026-11-30 14:03 | active (active_admin:am2) | gate OH1v5 CONSOLIDATED | ALL_FOUR_PASS | sign:10a40f50c5
2026-11-30 14:03 | active (active_admin:am2) | gate OH1v5 R-H00 | PASS | sign:77fb18351a
2026-11-30 14:03 | active (active_admin:am2) | gate OH1v5 ROW | PASS | sign:308d92a97f

## Gate verdicts synced from committed SIGN lines (node/auditlog_sync.py)
2026-11-30 14:09 | theory (theory_admin:tm) | gate Tb R-H1b | PASS | sign:73622c38fd

2026-11-30 14:20 | coordinator term 2 (self-report) | OH1v4MSE T6 pre-run check | MISSED: $SCRATCH/hn_logs/bso_OH1_v4_mse_T6/summary_v4.txt printed "g_t median 0.7127 against 0.033-0.270 ... (INVESTIGATE before the runs)"; the coordinator read the per-run logs, not the summary, and queued the 4 arms (SWARM_SETUP §2b: the main agent reads every printed number; a value outside its predicted range stops the task, R-H7). The theory scoring of T6 (SCORED lines, R-H7 clear) also missed it. Caught by km2 after the arms. Fix: debt_check flags any INVESTIGATE in run outputs without an INVESTIGATED line; calibration case for the coordinator and the theory role (charter §9 learn from every failure).

## Gate verdicts synced from committed SIGN lines (node/auditlog_sync.py)
2026-11-30 14:15 | theory (theory_admin:tm) | gate P7 R-H1b | PASS | sign:cb94096508
2026-11-30 14:16 | code (code_auditor:cam) | gate OH1v4 CODE | PASS | sign:bf669f7197
2026-11-30 14:16 | code (code_auditor:cam) | gate OH1v4MSE CODE | PASS | sign:28afb4923f
2026-11-30 14:16 | code (code_auditor:cam) | gate P1 CODE | PASS | sign:9a52314ef1
2026-11-30 14:16 | code (code_auditor:cam) | gate P6 CODE | PASS | sign:03c942f062
2026-11-30 14:17 | theory (theory_admin:tm) | gate P6 ROW | PASS | sign:3db4bf7713
2026-11-30 14:18 | code (code_auditor:cam) | gate OH1v4 CODE | PASS | sign:535a4c633a
2026-11-30 14:18 | code (code_auditor:cam) | gate OH1v4MSE CODE | PASS | sign:99973e3187
2026-11-30 14:18 | code (code_auditor:cam) | gate P1 CODE | PASS | sign:087c0134ec
2026-11-30 14:18 | code (code_auditor:cam) | gate P6 CODE | PASS | sign:dda83d10f4
2026-11-30 14:18 | code (code_auditor:cam) | gate P7 CODE | PASS | sign:deaf33d30f

## Gate verdicts synced from committed SIGN lines (node/auditlog_sync.py)
2026-11-30 14:20 | closed (closed_admin:cm) | gate MSEgap R-H0c | NOT_DONE_BEFORE | sign:7dea871837
2026-11-30 14:20 | closed (closed_admin:cm) | gate MSEgap ROW | FAIL | sign:c0e44b4eb7
2026-11-30 14:22 | theory (theory_admin:tm) | gate MSEgap R-H0a | PARTLY_ANSWERED | sign:2c635338dc
2026-11-30 14:22 | theory (theory_admin:tm) | gate MSEgap ROW | FAIL | sign:41c2d08236
2026-11-30 14:22 | active (active_admin:am2) | gate MSEgap R-H00 | FAIL | sign:75a595d1e6
2026-11-30 14:22 | active (active_admin:am2) | gate MSEgap R-H00 | PASS | sign:30d07a7083
2026-11-30 14:22 | active (active_admin:am2) | gate MSEgap ROW | BLOCK | sign:5e05f1881f
2026-11-30 14:22 | active (active_admin:am2) | gate MSEgap ROW | PASS | sign:ebc84b7b07
2026-11-30 14:25 | active (active_admin:am2) | gate MSEgap R-H00 | FAIL | sign:3b7a871431
2026-11-30 14:25 | active (active_admin:am2) | gate MSEgap ROW | BLOCK | sign:9e70cf13fb
2026-11-30 14:26 | closed (closed_admin:cm) | gate MSEgap R-H0c | NOT_DONE_BEFORE | sign:b036cd855b
2026-11-30 14:26 | closed (closed_admin:cm) | gate MSEgap ROW | PASS | sign:0195355b71
2026-11-30 14:26 | theory (theory_admin:tm) | gate MSEgap R-H0a | PARTLY_ANSWERED | sign:f4106df65e
2026-11-30 14:26 | theory (theory_admin:tm) | gate MSEgap ROW | FAIL | sign:6517346467
2026-11-30 14:30 | active (active_admin:am2) | gate MSEgap R-H00 | FAIL | sign:4342203b20
2026-11-30 14:30 | active (active_admin:am2) | gate MSEgap ROW | BLOCK | sign:400aad5443
2026-11-30 14:30 | closed (closed_admin:cm) | gate MSEgap R-H0c | NOT_DONE_BEFORE | sign:42835a0934
2026-11-30 14:30 | closed (closed_admin:cm) | gate MSEgap ROW | FAIL | sign:8308410795
2026-11-30 14:31 | theory (theory_admin:tm) | gate MSEgap R-H0a | PARTLY_ANSWERED | sign:932d75bd7e
2026-11-30 14:31 | theory (theory_admin:tm) | gate MSEgap ROW | FAIL | sign:d2cefbbf83
2026-11-30 14:34 | active (active_admin:am2) | gate MSEgap R-H00 | FAIL | sign:6bff0f40fe
2026-11-30 14:34 | active (active_admin:am2) | gate MSEgap ROW | BLOCK | sign:e743ba1cd5
2026-11-30 14:35 | closed (closed_admin:cm) | gate MSEgap R-H0c | NOT_DONE_BEFORE | sign:4eca427add
2026-11-30 14:35 | closed (closed_admin:cm) | gate MSEgap ROW | FAIL | sign:27fbd9ff5c
2026-11-30 14:35 | theory (theory_admin:tm) | gate MSEgap R-H0a | PARTLY_ANSWERED | sign:c5cb326ae6
2026-11-30 14:35 | theory (theory_admin:tm) | gate MSEgap ROW | FAIL | sign:0e330e2f92

## Gate verdicts synced from committed SIGN lines (node/auditlog_sync.py)
2026-11-30 14:40 | active (active_admin:am2) | gate MSEgap R-H00 | FAIL | sign:8edb724d1e
2026-11-30 14:40 | active (active_admin:am2) | gate MSEgap ROW | BLOCK | sign:0ffca63b39

## Gate verdicts synced from committed SIGN lines (node/auditlog_sync.py)
2026-11-30 14:41 | closed (closed_admin:cm) | gate MSEgap R-H0c | NOT_DONE_BEFORE | sign:df5a626321
2026-11-30 14:41 | closed (closed_admin:cm) | gate MSEgap ROW | FAIL | sign:11cb8e7a1c
2026-11-30 14:41 | theory (theory_admin:tm) | gate MSEgap R-H0a | PARTLY_ANSWERED | sign:ab047fa2fe
2026-11-30 14:41 | theory (theory_admin:tm) | gate MSEgap ROW | FAIL | sign:8c44ef88b2
2026-11-30 14:41 | theory (theory_admin:tm) | gate OH1v5 R-H1b | FAIL | sign:6f7c0bf5a7
2026-11-30 14:42 | theory (theory_admin:tm) | gate MSEgap IDENTITY | FIX | sign:8ddb6a855f
2026-11-30 14:42 | theory (theory_admin:tm) | gate MSEgap IDENTITY | CONFIRMED | sign:3a98e03ac0
2026-11-30 14:43 | closed (closed_admin:cm) | gate OH1v5 R-H0c | NOT_DONE_BEFORE | sign:71a74f0a93
2026-11-30 14:43 | closed (closed_admin:cm) | gate OH1v5 ROW | PASS | sign:8b8b2b4380
2026-11-30 14:43 | active (active_admin:am2) | gate MSEgap R-H00 | PASS | sign:923cf2537e
2026-11-30 14:43 | active (active_admin:am2) | gate MSEgap ROW | PASS | sign:9fda73cc02
2026-11-30 14:43 | theory (theory_admin:tm) | gate MSEgap R-H0a | PARTLY_ANSWERED | sign:c65cfb37f6
2026-11-30 14:43 | theory (theory_admin:tm) | gate MSEgap ROW | PASS | sign:4a1f36e95d
2026-11-30 14:43 | theory (theory_admin:tm) | gate OH1v5 R-H0a | PARTLY_ANSWERED | sign:79d7df9d3e
2026-11-30 14:43 | theory (theory_admin:tm) | gate OH1v5 R-H0a | PARTLY_ANSWERED | sign:938312cec9
2026-11-30 14:43 | theory (theory_admin:tm) | gate OH1v5 ROW | FAIL | sign:e33e2a0d0a
2026-11-30 14:43 | theory (theory_admin:tm) | gate OH1v5 ROW | PASS | sign:1ae73cfa9d
2026-11-30 14:44 | closed (closed_admin:cm) | gate OH1v5 R-H0c | NOT_DONE_BEFORE | sign:865b1109a3
2026-11-30 14:44 | closed (closed_admin:cm) | gate OH1v5 ROW | PASS | sign:00118d1c4a
2026-11-30 14:44 | closed (closed_admin:cm) | gate MSEgap R-H0c | NOT_DONE_BEFORE | sign:5bfa82765e
2026-11-30 14:44 | closed (closed_admin:cm) | gate MSEgap ROW | PASS | sign:c935375ba3
2026-11-30 14:45 | knowledge (knowledge_admin:km2) | gate OH1v5 R-H0b | PARTLY_MEASURED | sign:0b067c0a14
2026-11-30 14:45 | knowledge (knowledge_admin:km2) | gate OH1v5 ROW | BLOCK | sign:89fd1b712b
2026-11-30 14:45 | theory (theory_admin:tm) | gate MSEgap MERGE | CONFIRMED | sign:982bd51e7f
2026-11-30 14:45 | theory (theory_admin:tm) | gate MSEgap MERGE | FIX | sign:fe65dcd305
2026-11-30 14:46 | active (active_admin:am2) | gate MSEgap R-H00 | PASS | sign:0712d1fe06
2026-11-30 14:46 | active (active_admin:am2) | gate MSEgap ROW | PASS | sign:69d063d1e3
2026-11-30 14:47 | closed (closed_admin:cm) | gate MSEgap R-H0c | NOT_DONE_BEFORE | sign:7aea037fd6
2026-11-30 14:47 | closed (closed_admin:cm) | gate MSEgap ROW | PASS | sign:7bc1c7c7c9

## Gate verdicts synced from committed SIGN lines (node/auditlog_sync.py)
2026-11-30 14:47 | theory (theory_admin:tm) | gate MSEgap R-H0a | PARTLY_ANSWERED | sign:8fd2fe6143
2026-11-30 14:47 | theory (theory_admin:tm) | gate MSEgap ROW | PASS | sign:dad2c9b9ab

## Gate verdicts synced from committed SIGN lines (node/auditlog_sync.py)
2026-11-30 14:52 | knowledge (knowledge_admin:km2) | gate MSEgap R-H0b | PARTLY_MEASURED | sign:4f002ad0fa
2026-11-30 14:52 | knowledge (knowledge_admin:km2) | gate MSEgap ROW | PASS | sign:a904028088
2026-11-30 14:53 | theory (theory_admin:tm) | gate OH1v5 R-H0a | PARTLY_ANSWERED | sign:1dbfb9dba2
2026-11-30 14:53 | theory (theory_admin:tm) | gate OH1v5 R-H1b | PASS | sign:b8707fc182
2026-11-30 14:53 | theory (theory_admin:tm) | gate OH1v5 ROW | PASS | sign:567397fa41
2026-11-30 14:54 | closed (closed_admin:cm) | gate OH1v5 R-H0c | NOT_DONE_BEFORE | sign:eed9509803
2026-11-30 14:54 | closed (closed_admin:cm) | gate OH1v5 ROW | PASS | sign:5cdb240a98
2026-11-30 14:54 | knowledge (knowledge_admin:km2) | gate OH1v5 R-H0b | PARTLY_MEASURED | sign:c2e49264e5
2026-11-30 14:54 | knowledge (knowledge_admin:km2) | gate OH1v5 ROW | BLOCK | sign:94f4f293d8
2026-11-30 14:55 | active (active_admin:am2) | gate MSEgap CONSOLIDATED | ALL_FOUR_PASS | sign:72e9907540
2026-11-30 14:55 | active (active_admin:am2) | gate OH1v5 R-H00 | FAIL | sign:995a4beced
2026-11-30 14:55 | active (active_admin:am2) | gate OH1v5 ROW | BLOCK | sign:764ddc9d81

## Gate verdicts synced from committed SIGN lines (node/auditlog_sync.py)
2026-11-30 15:04 | active (active_admin:am2) | gate P7 CONSOLIDATED | ALL_FOUR_PASS | sign:a04f9d0b42
2026-11-30 15:04 | active (active_admin:am2) | gate P7 R-H00 | PASS | sign:7b21f1aeb5
2026-11-30 15:04 | active (active_admin:am2) | gate P7 ROW | PASS | sign:a6f11e729c
2026-11-30 15:04 | active (active_admin:am2) | gate P6 CONSOLIDATED | ALL_FOUR_PASS | sign:9542c9dabd
2026-11-30 15:04 | active (active_admin:am2) | gate P6 R-H00 | PASS | sign:d482db1cc8
2026-11-30 15:04 | active (active_admin:am2) | gate P6 ROW | PASS | sign:63ab59caea
2026-11-30 15:06 | theory (theory_admin:tm3) | gate P7 R-H0a | PARTLY_ANSWERED | sign:65a4cbad46
2026-11-30 15:06 | theory (theory_admin:tm3) | gate P7 R-H1b | PASS | sign:99bad8e857
2026-11-30 15:06 | theory (theory_admin:tm3) | gate P7 ROW | PASS | sign:26d13b98af
2026-11-30 15:06 | theory (theory_admin:tm3) | gate P6 R-H0a | NOT_ANSWERED | sign:c27956102d
2026-11-30 15:06 | theory (theory_admin:tm3) | gate P6 ROW | PASS | sign:b9b3ffa618
2026-11-30 15:06 | knowledge (knowledge_admin:km2) | gate P6 R-H0b | PARTLY_MEASURED | sign:5c89e88575
2026-11-30 15:06 | knowledge (knowledge_admin:km2) | gate P6 ROW | PASS | sign:3429760329
2026-11-30 15:26 | code (code_auditor:cam) | gate P6 CODE | PASS | sign:8b9c272cae
2026-11-30 15:28 | active (active_admin:am2) | gate P6 CONSOLIDATED | ALL_FOUR_PASS | sign:2b663b0401
2026-11-30 15:28 | active (active_admin:am2) | gate P6 R-H00 | PASS | sign:7c31fbb3fd
2026-11-30 15:28 | active (active_admin:am2) | gate P6 ROW | PASS | sign:920dbe35a3
2026-11-30 15:34 | code (code_auditor:cam) | gate P6 CODE | PASS | sign:c9bf024ed3
2026-11-30 15:34 | active (active_admin:am2) | gate P6 CONSOLIDATED | ALL_FOUR_PASS | sign:65fbcc8e57
2026-11-30 15:34 | active (active_admin:am2) | gate P6 R-H00 | PASS | sign:a578e0f4cb
2026-11-30 15:34 | active (active_admin:am2) | gate P6 ROW | PASS | sign:7940169b8c
2026-11-30 16:01 | code (code_auditor:cam) | gate P6 CODE | PASS | sign:cac829fe06
2026-11-30 16:02 | active (active_admin:am2) | gate P6 CONSOLIDATED | ALL_FOUR_PASS | sign:582d728f72
2026-11-30 16:02 | active (active_admin:am2) | gate P6 R-H00 | PASS | sign:ca253c8d1a
2026-11-30 16:02 | active (active_admin:am2) | gate P6 ROW | PASS | sign:3c59946c00

## Gate verdicts synced from committed SIGN lines (node/auditlog_sync.py)
2026-11-30 16:11 | active (active_admin:am2) | gate BENCH2 R-H00 | FAIL | sign:201228ae71
2026-11-30 16:11 | active (active_admin:am2) | gate BENCH2 ROW | BLOCK | sign:fd932497a8
2026-11-30 16:11 | active (active_admin:am2) | gate DSCOUT R-H00 | FAIL | sign:e045ba0a59
2026-11-30 16:11 | active (active_admin:am2) | gate DSCOUT ROW | BLOCK | sign:0ac6bf09f5
2026-11-30 16:11 | closed (closed_admin:cm) | gate BENCH2 R-H0c | NOT_DONE_BEFORE | sign:e7edbf8600
2026-11-30 16:11 | closed (closed_admin:cm) | gate BENCH2 ROW | FAIL | sign:17fe3edd46
2026-11-30 16:12 | closed (closed_admin:cm) | gate DSCOUT R-H0c | NOT_DONE_BEFORE | sign:de2daed02c
2026-11-30 16:12 | closed (closed_admin:cm) | gate DSCOUT ROW | PASS | sign:8081b32f9e
2026-11-30 16:12 | theory (theory_admin:tm3) | gate DSCOUT R-H0a | PARTLY_ANSWERED | sign:10820bd1cd
2026-11-30 16:12 | theory (theory_admin:tm3) | gate DSCOUT ROW | FAIL | sign:87eee56c32
2026-11-30 16:13 | theory (theory_admin:tm3) | gate BENCH2 R-H0a | NOT_ANSWERED | sign:42c2675d28
2026-11-30 16:13 | theory (theory_admin:tm3) | gate BENCH2 ROW | FAIL | sign:4f71b6e315
2026-11-30 16:13 | knowledge (knowledge_admin:km2) | gate BENCH2 R-H0b | NOT_MEASURED | sign:f4fc1f1b89
2026-11-30 16:13 | knowledge (knowledge_admin:km2) | gate BENCH2 ROW | PASS | sign:0b0cba2d92
2026-11-30 16:14 | knowledge (knowledge_admin:km2) | gate DSCOUT R-H0b | PARTLY_MEASURED | sign:9f3e71aae8
2026-11-30 16:14 | knowledge (knowledge_admin:km2) | gate DSCOUT ROW | PASS | sign:b34aef39e2
2026-11-30 16:15 | code (code_auditor:cam) | gate Tb CODE | PASS | sign:2d193ffce2
2026-11-30 16:18 | active (active_admin:am2) | gate BENCH2 R-H00 | PASS | sign:ae2ba30cba
2026-11-30 16:18 | active (active_admin:am2) | gate BENCH2 ROW | PASS | sign:25716a78f7
2026-11-30 16:18 | active (active_admin:am2) | gate Tb CONSOLIDATED | ALL_FOUR_PASS | sign:02fe468b5c
2026-11-30 16:18 | active (active_admin:am2) | gate Tb R-H00 | PASS | sign:0ac68ef0c1
2026-11-30 16:18 | active (active_admin:am2) | gate Tb ROW | PASS | sign:b77b640f4d
2026-11-30 16:18 | closed (closed_admin:cm) | gate BENCH2 R-H0c | NOT_DONE_BEFORE | sign:5322a34d62
2026-11-30 16:18 | closed (closed_admin:cm) | gate BENCH2 ROW | PASS | sign:eb42f58930
2026-11-30 16:18 | closed (closed_admin:cm) | gate DSCOUT R-H0c | NOT_DONE_BEFORE | sign:25a2435940
2026-11-30 16:18 | closed (closed_admin:cm) | gate DSCOUT ROW | PASS | sign:3e67061873
2026-11-30 16:18 | code (code_auditor:cam) | gate OH1v4 CODE | PASS | sign:fe0a87185c
2026-11-30 16:18 | code (code_auditor:cam) | gate OH1v4MSE CODE | PASS | sign:5960302ff6
2026-11-30 16:18 | code (code_auditor:cam) | gate P1 CODE | PASS | sign:d1162e2867
2026-11-30 16:18 | code (code_auditor:cam) | gate P6 CODE | PASS | sign:a40573ef59
2026-11-30 16:18 | code (code_auditor:cam) | gate P7 CODE | PASS | sign:f495602b13
2026-11-30 16:18 | code (code_auditor:cam) | gate Tb CODE | PASS | sign:f0197ae346
2026-11-30 16:18 | knowledge (knowledge_admin:km2) | gate BENCH2 R-H0b | NOT_MEASURED | sign:90cd33231b
2026-11-30 16:18 | knowledge (knowledge_admin:km2) | gate BENCH2 ROW | PASS | sign:0f0c2c9ba5
2026-11-30 16:18 | knowledge (knowledge_admin:km2) | gate DSCOUT R-H0b | PARTLY_MEASURED | sign:a6f181ab82
2026-11-30 16:18 | knowledge (knowledge_admin:km2) | gate DSCOUT ROW | PASS | sign:c04fa5bab9
2026-11-30 16:18 | theory (theory_admin:tm3) | gate BENCH2 R-H0a | NOT_ANSWERED | sign:0e3142beeb
2026-11-30 16:18 | theory (theory_admin:tm3) | gate BENCH2 ROW | PASS | sign:6463c8ee92
2026-11-30 16:18 | theory (theory_admin:tm3) | gate DSCOUT R-H0a | PARTLY_ANSWERED | sign:591789d72e
2026-11-30 16:18 | theory (theory_admin:tm3) | gate DSCOUT ROW | PASS | sign:322529c914

## Gate verdicts synced from committed SIGN lines (node/auditlog_sync.py)
2026-11-30 16:19 | code (code_auditor:cam) | gate MSEgap CODE | PASS | sign:2fa0ae7b8c
2026-11-30 16:20 | active (active_admin:am2) | gate BENCH2 CONSOLIDATED | ALL_FOUR_PASS | sign:465b971988
2026-11-30 16:20 | active (active_admin:am2) | gate BENCH2 ROW | PASS | sign:d51b9636fc
2026-11-30 16:20 | active (active_admin:am2) | gate DSCOUT CONSOLIDATED | ALL_FOUR_PASS | sign:ccd9b968de
2026-11-30 16:20 | active (active_admin:am2) | gate DSCOUT R-H00 | PASS | sign:d74b70761f
2026-11-30 16:20 | active (active_admin:am2) | gate DSCOUT ROW | PASS | sign:6e9fc55a94
2026-11-30 16:23 | active (active_admin:am2) | gate MSEgap R-H00 | PASS | sign:55fa36d15c

## Gate verdicts synced from committed SIGN lines (node/auditlog_sync.py)
2026-11-30 16:25 | active (active_admin:am2) | gate D3 R-H00 | FAIL | sign:649edca25e
2026-11-30 16:25 | active (active_admin:am2) | gate D3 ROW | BLOCK | sign:dba9128db0
2026-11-30 16:27 | active (active_admin:am2) | gate D4 R-H00 | PASS | sign:5af1359919
2026-11-30 16:27 | active (active_admin:am2) | gate D4 ROW | PASS | sign:630e2d19e2
2026-11-30 16:27 | active (active_admin:am2) | gate D6 R-H00 | PASS | sign:6af26667d5
2026-11-30 16:27 | active (active_admin:am2) | gate D6 ROW | PASS | sign:43906c710e
2026-11-30 16:27 | closed (closed_admin:cm) | gate D3 R-H0c | NOT_DONE_BEFORE | sign:7824302814
2026-11-30 16:27 | closed (closed_admin:cm) | gate D3 ROW | FAIL | sign:7cdee04150
2026-11-30 16:27 | closed (closed_admin:cm) | gate D4 R-H0c | NOT_DONE_BEFORE | sign:d7d334a1f8
2026-11-30 16:27 | closed (closed_admin:cm) | gate D4 ROW | FAIL | sign:6c513a602c
2026-11-30 16:27 | knowledge (knowledge_admin:km2) | gate D3 R-H0b | PARTLY_MEASURED | sign:1d60eebee7
2026-11-30 16:27 | knowledge (knowledge_admin:km2) | gate D3 ROW | BLOCK | sign:62999c88fa
2026-11-30 16:27 | knowledge (knowledge_admin:km2) | gate D4 R-H0b | PARTLY_MEASURED | sign:09867b337f
2026-11-30 16:27 | knowledge (knowledge_admin:km2) | gate D4 ROW | BLOCK | sign:d571607ce3
2026-11-30 16:27 | theory (theory_admin:tm3) | gate D3 R-H0a | PARTLY_ANSWERED | sign:fc0b264202
2026-11-30 16:27 | theory (theory_admin:tm3) | gate D3 ROW | FAIL | sign:773f67dd83
2026-11-30 16:27 | theory (theory_admin:tm3) | gate D4 R-H0a | PARTLY_ANSWERED | sign:8afa5835ae
2026-11-30 16:27 | theory (theory_admin:tm3) | gate D4 ROW | FAIL | sign:975ce5f43c
2026-11-30 16:27 | theory (theory_admin:tm3) | gate D6 R-H0a | PARTLY_ANSWERED | sign:cbc49b9cb6
2026-11-30 16:27 | theory (theory_admin:tm3) | gate D6 ROW | FAIL | sign:ab156afd49
2026-11-30 16:27 | closed (closed_admin:cm) | gate D6 R-H0c | NOT_DONE_BEFORE | sign:6b5834f222
2026-11-30 16:27 | closed (closed_admin:cm) | gate D6 ROW | FAIL | sign:98dab8456e
2026-11-30 16:28 | knowledge (knowledge_admin:km2) | gate D6 R-H0b | PARTLY_MEASURED | sign:21153830dc
2026-11-30 16:28 | knowledge (knowledge_admin:km2) | gate D6 ROW | PASS | sign:b90ddab010
2026-11-30 16:41 | active (active_admin:am2) | gate D3 R-H00 | FAIL | sign:2330095ecf
2026-11-30 16:41 | active (active_admin:am2) | gate D3 ROW | BLOCK | sign:2e241ba6b5
2026-11-30 16:42 | knowledge (knowledge_admin:km2) | gate D3 R-H0b | PARTLY_MEASURED | sign:e020d2ede2
2026-11-30 16:42 | knowledge (knowledge_admin:km2) | gate D3 ROW | PASS | sign:d8c8580799
2026-11-30 16:42 | theory (theory_admin:tm3) | gate D3 R-H0a | PARTLY_ANSWERED | sign:babdd0afed
2026-11-30 16:42 | theory (theory_admin:tm3) | gate D3 ROW | PASS | sign:06f400988c
2026-11-30 16:42 | theory (theory_admin:tm3) | gate D4 R-H0a | PARTLY_ANSWERED | sign:182725fbe1
2026-11-30 16:42 | theory (theory_admin:tm3) | gate D4 ROW | PASS | sign:b8aae30953
2026-11-30 16:42 | knowledge (knowledge_admin:km2) | gate D4 R-H0b | PARTLY_MEASURED | sign:94eabcdcb4
2026-11-30 16:42 | knowledge (knowledge_admin:km2) | gate D4 ROW | PASS | sign:9a069b5fae
2026-11-30 16:43 | closed (closed_admin:cm) | gate D3 R-H0c | NOT_DONE_BEFORE | sign:f198dfebf6
2026-11-30 16:43 | closed (closed_admin:cm) | gate D3 ROW | PASS | sign:9b01f3dcd1
2026-11-30 16:43 | theory (theory_admin:tm3) | gate D6 R-H0a | PARTLY_ANSWERED | sign:9446f6980c
2026-11-30 16:43 | theory (theory_admin:tm3) | gate D6 ROW | FAIL | sign:95c86793b1
2026-11-30 16:43 | closed (closed_admin:cm) | gate D6 R-H0c | NOT_DONE_BEFORE | sign:d90b601313
2026-11-30 16:43 | closed (closed_admin:cm) | gate D6 ROW | PASS | sign:bedcd6ddd6
2026-11-30 16:44 | closed (closed_admin:cm) | gate D4 R-H0c | NOT_DONE_BEFORE | sign:89b566e51e
2026-11-30 16:44 | closed (closed_admin:cm) | gate D4 ROW | PASS | sign:675ece04b6
2026-11-30 16:45 | active (active_admin:am2) | gate D4 CONSOLIDATED | ALL_FOUR_PASS | sign:c22d1c3028
2026-11-30 16:45 | active (active_admin:am2) | gate D4 R-H00 | PASS | sign:e1edf78d05
2026-11-30 16:45 | active (active_admin:am2) | gate D4 ROW | PASS | sign:685007aa1f
2026-11-30 16:49 | active (active_admin:am3) | gate D3 CONSOLIDATED | ALL_FOUR_PASS | sign:d00c34bae6
2026-11-30 16:49 | active (active_admin:am3) | gate D3 R-H00 | PASS | sign:203e90b86b
2026-11-30 16:49 | active (active_admin:am3) | gate D3 ROW | PASS | sign:c8eed457f7
2026-11-30 16:50 | theory (theory_admin:tm4) | gate D6 R-H0a | PARTLY_ANSWERED | sign:37c19f9ba2
2026-11-30 16:50 | theory (theory_admin:tm4) | gate D6 ROW | FAIL | sign:eb331606d4
2026-11-30 16:51 | active (active_admin:am3) | gate BENCH2 ROW | BLOCK | sign:e0a87ab4ff
2026-11-30 16:53 | active (active_admin:am3) | gate BENCH2 ROW | PASS | sign:837aeb2b60
2026-11-30 16:57 | theory (theory_admin:tm4) | gate D6 R-H0a | PARTLY_ANSWERED | sign:8aa2e075e1
2026-11-30 16:57 | theory (theory_admin:tm4) | gate D6 ROW | FAIL | sign:f3d2608c95
2026-11-30 16:57 | active (active_admin:am3) | gate D1 R-H00 | PASS | sign:1dae9687fb
2026-11-30 16:57 | active (active_admin:am3) | gate D1 ROW | PASS | sign:78303e2150
2026-11-30 16:58 | knowledge (knowledge_admin:km2) | gate D1 R-H0b | PARTLY_MEASURED | sign:4564b4cf59
2026-11-30 16:58 | knowledge (knowledge_admin:km2) | gate D1 ROW | PASS | sign:bf61186616
2026-11-30 16:59 | theory (theory_admin:tm4) | gate D1 R-H0a | PARTLY_ANSWERED | sign:b0cb0b9ce3
2026-11-30 16:59 | theory (theory_admin:tm4) | gate D1 ROW | FAIL | sign:5017d23808
2026-11-30 16:59 | theory (theory_admin:tm4) | gate D6 R-H0a | PARTLY_ANSWERED | sign:6311edfae1
2026-11-30 16:59 | theory (theory_admin:tm4) | gate D6 ROW | PASS | sign:4e8ec5e7a3
2026-11-30 17:01 | active (active_admin:am3) | gate D6 R-H00 | PASS | sign:f52cc1b8d6
2026-11-30 17:01 | active (active_admin:am3) | gate D6 ROW | PASS | sign:744351a371
2026-11-30 17:03 | active (active_admin:am3) | gate D1 R-H00 | PASS | sign:7fd86b1ff3
2026-11-30 17:03 | active (active_admin:am3) | gate D1 ROW | PASS | sign:3dc3b49c2f
2026-11-30 17:03 | knowledge (knowledge_admin:km2) | gate D6 R-H0b | PARTLY_MEASURED | sign:3a8a0139b3
2026-11-30 17:03 | knowledge (knowledge_admin:km2) | gate D6 ROW | PASS | sign:129aa6e010
2026-11-30 17:05 | theory (theory_admin:tm4) | gate D3 R-H0a | PARTLY_ANSWERED | sign:fe4d69a3d2
2026-11-30 17:05 | theory (theory_admin:tm4) | gate D3 ROW | FAIL | sign:e5eb05a330
2026-11-30 17:05 | theory (theory_admin:tm4) | gate D1 R-H0a | PARTLY_ANSWERED | sign:ef2c203e6a
2026-11-30 17:05 | theory (theory_admin:tm4) | gate D1 ROW | PASS | sign:ad64547755
2026-11-30 17:06 | closed (closed_admin:cm) | gate D1 R-H0c | NOT_DONE_BEFORE | sign:7ae93d015e
2026-11-30 17:06 | closed (closed_admin:cm) | gate D1 ROW | PASS | sign:62d6765a12
2026-11-30 17:07 | theory (theory_admin:tm4) | gate D6 R-H0a | PARTLY_ANSWERED | sign:35555a4121
2026-11-30 17:07 | theory (theory_admin:tm4) | gate D6 ROW | PASS | sign:9239b8a2e0
2026-11-30 17:07 | active (active_admin:am3) | gate D1 CONSOLIDATED | ALL_FOUR_PASS | sign:58f8eec54c
2026-11-30 17:08 | theory (theory_admin:tm4) | gate D3 R-H0a | PARTLY_ANSWERED | sign:3918718f2e
2026-11-30 17:08 | theory (theory_admin:tm4) | gate D3 ROW | PASS | sign:48f8908931
2026-11-30 17:08 | active (active_admin:am3) | gate D6 CONSOLIDATED | ALL_FOUR_PASS | sign:56f76c66d3
2026-11-30 17:08 | active (active_admin:am3) | gate D6 R-H00 | PASS | sign:7c10bc4796
2026-11-30 17:08 | active (active_admin:am3) | gate D6 ROW | PASS | sign:8575fcabb9
2026-11-30 17:09 | active (active_admin:am3) | gate D3 CONSOLIDATED | ALL_FOUR_PASS | sign:5d0162568b
2026-11-30 17:09 | active (active_admin:am3) | gate D3 R-H00 | PASS | sign:9343bccca9
2026-11-30 17:09 | active (active_admin:am3) | gate D3 ROW | PASS | sign:e94369c630
2026-11-30 17:16 | theory (theory_admin:tm4) | gate D3 R-H1b | PASS | sign:db8aed8b8d
2026-11-30 17:19 | active (active_admin:am3) | gate DERIV R-H00 | FAIL | sign:b21d19fcc0
2026-11-30 17:19 | active (active_admin:am3) | gate DERIV ROW | BLOCK | sign:deaaee9468
2026-11-30 17:20 | knowledge (knowledge_admin:km2) | gate DERIV R-H0b | PARTLY_MEASURED | sign:ad3afc2eef
2026-11-30 17:20 | knowledge (knowledge_admin:km2) | gate DERIV ROW | PASS | sign:62bb09c7b7
2026-11-30 17:21 | theory (theory_admin:tm4) | gate D3 R-H0a | PARTLY_ANSWERED | sign:9b13711ec3
2026-11-30 17:21 | theory (theory_admin:tm4) | gate D3 ROW | FAIL | sign:4f58bd0417
2026-11-30 17:22 | closed (closed_admin:cm) | gate DERIV R-H0c | NOT_DONE_BEFORE | sign:27a8dff027
2026-11-30 17:22 | closed (closed_admin:cm) | gate DERIV ROW | PASS | sign:c5035ea8c4
2026-11-30 17:22 | theory (theory_admin:tm4) | gate DERIV R-H0a | PARTLY_ANSWERED | sign:cf83bb45b1
2026-11-30 17:22 | theory (theory_admin:tm4) | gate DERIV ROW | FAIL | sign:d181c7a9e5
2026-11-30 17:22 | theory (theory_admin:tm4) | gate D1 R-H0a | PARTLY_ANSWERED | sign:276f1e5700
2026-11-30 17:22 | theory (theory_admin:tm4) | gate D1 ROW | FAIL | sign:24249535de
2026-11-30 17:24 | theory (theory_admin:tm4) | gate D3 R-H0a | PARTLY_ANSWERED | sign:4a62aaa2de
2026-11-30 17:24 | theory (theory_admin:tm4) | gate D3 ROW | PASS | sign:0aa276b545
2026-11-30 17:24 | theory (theory_admin:tm4) | gate D6 R-H0a | PARTLY_ANSWERED | sign:c5db7de9c0
2026-11-30 17:24 | theory (theory_admin:tm4) | gate D6 ROW | FAIL | sign:102fa98bdf
2026-11-30 17:24 | active (active_admin:am3) | gate DERIV R-H00 | PASS | sign:4755564d03
2026-11-30 17:24 | active (active_admin:am3) | gate DERIV ROW | PASS | sign:c55df521de
2026-11-30 17:25 | active (active_admin:am3) | gate D3 CONSOLIDATED | ALL_FOUR_PASS | sign:bb92d7fe72
2026-11-30 17:25 | active (active_admin:am3) | gate D3 R-H00 | PASS | sign:71f5f9f7e9
2026-11-30 17:25 | active (active_admin:am3) | gate D3 ROW | PASS | sign:d4b355cba5
2026-11-30 17:26 | theory (theory_admin:tm4) | gate DERIV R-H0a | PARTLY_ANSWERED | sign:f75c95c369
2026-11-30 17:26 | theory (theory_admin:tm4) | gate DERIV ROW | FAIL | sign:ba05b34e90
2026-11-30 17:27 | knowledge (knowledge_admin:km2) | gate DERIV R-H0b | PARTLY_MEASURED | sign:f41c2a394d
2026-11-30 17:27 | knowledge (knowledge_admin:km2) | gate DERIV ROW | BLOCK | sign:5fbc8c6847
2026-11-30 17:27 | theory (theory_admin:tm4) | gate D6 R-H0a | PARTLY_ANSWERED | sign:571f8d8bb3
2026-11-30 17:27 | theory (theory_admin:tm4) | gate D6 ROW | FAIL | sign:e05c73da05
2026-11-30 17:28 | theory (theory_admin:tm4) | gate D1 R-H0a | PARTLY_ANSWERED | sign:6c9df408be
2026-11-30 17:28 | theory (theory_admin:tm4) | gate D1 ROW | FAIL | sign:33cb9befb1
2026-11-30 17:30 | knowledge (knowledge_admin:km2) | gate DERIV R-H0b | PARTLY_MEASURED | sign:eac6a9de66
2026-11-30 17:30 | knowledge (knowledge_admin:km2) | gate DERIV ROW | PASS | sign:9954eb7ac5
2026-11-30 17:30 | theory (theory_admin:tm4) | gate D6 R-H0a | PARTLY_ANSWERED | sign:64602fcf14
2026-11-30 17:30 | theory (theory_admin:tm4) | gate D6 ROW | PASS | sign:7ea3fa2c1c
2026-11-30 17:30 | active (active_admin:am3) | gate MEASERR R-H00 | FAIL | sign:c10eee26c8
2026-11-30 17:30 | active (active_admin:am3) | gate MEASERR ROW | BLOCK | sign:0ed3f4a85b
2026-11-30 17:31 | theory (theory_admin:tm4) | gate D3 R-H0a | PARTLY_ANSWERED | sign:088a0ff805
2026-11-30 17:31 | theory (theory_admin:tm4) | gate D3 ROW | FAIL | sign:1088d2cb6a
2026-11-30 17:31 | active (active_admin:am3) | gate D6 CONSOLIDATED | ALL_FOUR_PASS | sign:51cde56aa9
2026-11-30 17:31 | active (active_admin:am3) | gate D6 R-H00 | PASS | sign:1997da1b81
2026-11-30 17:31 | active (active_admin:am3) | gate D6 ROW | PASS | sign:17a3215191
2026-11-30 17:31 | knowledge (knowledge_admin:km2) | gate MEASERR R-H0b | NOT_MEASURED | sign:4091526c59
2026-11-30 17:31 | knowledge (knowledge_admin:km2) | gate MEASERR ROW | PASS | sign:bcb7b13265
2026-11-30 17:31 | closed (closed_admin:cm) | gate MEASERR R-H0c | NOT_DONE_BEFORE | sign:d9e6ea9811
2026-11-30 17:31 | closed (closed_admin:cm) | gate MEASERR ROW | PASS | sign:b0e526a123
2026-11-30 17:32 | theory (theory_admin:tm4) | gate MEASERR R-H0a | PARTLY_ANSWERED | sign:f9bf9cdd57
2026-11-30 17:32 | theory (theory_admin:tm4) | gate MEASERR ROW | FAIL | sign:0d81455429
2026-11-30 17:32 | theory (theory_admin:tm4) | gate DERIV R-H0a | PARTLY_ANSWERED | sign:731980bc23
2026-11-30 17:32 | theory (theory_admin:tm4) | gate DERIV ROW | FAIL | sign:a8e4467065
2026-11-30 17:32 | theory (theory_admin:tm4) | gate D1 R-H0a | PARTLY_ANSWERED | sign:56a4a26a7c
2026-11-30 17:32 | theory (theory_admin:tm4) | gate D1 ROW | FAIL | sign:3dd823679d
2026-11-30 17:33 | theory (theory_admin:tm4) | gate D4 R-H1b | PASS | sign:83a7fb7aeb
2026-11-30 17:34 | active (active_admin:am3) | gate MEASERR R-H00 | PASS | sign:11f212de49
2026-11-30 17:34 | active (active_admin:am3) | gate MEASERR ROW | PASS | sign:0c84607f52
2026-11-30 17:37 | theory (theory_admin:tm5) | gate DERIV R-H0a | PARTLY_ANSWERED | sign:3fb71c38a4
2026-11-30 17:37 | theory (theory_admin:tm5) | gate DERIV ROW | FAIL | sign:441671c132
2026-11-30 17:38 | theory (theory_admin:tm5) | gate MEASERR R-H0a | PARTLY_ANSWERED | sign:a460e5bbd2
2026-11-30 17:38 | theory (theory_admin:tm5) | gate MEASERR ROW | PASS | sign:d74129b9c7
2026-11-30 17:39 | active (active_admin:am3) | gate MEASERR CONSOLIDATED | ALL_FOUR_PASS | sign:e1e5edbaa6
2026-11-30 17:41 | theory (theory_admin:tm5) | gate DERIV R-H0a | PARTLY_ANSWERED | sign:44a7a7c03a
2026-11-30 17:41 | theory (theory_admin:tm5) | gate DERIV ROW | FAIL | sign:6a645504e0
2026-11-30 17:43 | theory (theory_admin:tm5) | gate D6 ROW | FAIL | sign:42048f2b79

## Gate verdicts synced from committed SIGN lines (node/auditlog_sync.py)
2026-11-30 17:43 | active (active_admin:am3) | gate D1 R-H00 | PASS | sign:96af2ff872
2026-11-30 17:43 | active (active_admin:am3) | gate D1 ROW | PASS | sign:5382ecd2ea
2026-11-30 17:43 | active (active_admin:am3) | gate D3 R-H00 | PASS | sign:3b19733b57
2026-11-30 17:43 | active (active_admin:am3) | gate D3 ROW | PASS | sign:9771dd311a
2026-11-30 17:43 | active (active_admin:am3) | gate D4 R-H00 | PASS | sign:da4024ac73
2026-11-30 17:43 | active (active_admin:am3) | gate D4 ROW | PASS | sign:556b8d4a35
2026-11-30 17:45 | theory (theory_admin:tm5) | gate D3 R-H0a | PARTLY_ANSWERED | sign:53392fcfc7
2026-11-30 17:45 | theory (theory_admin:tm5) | gate D3 ROW | PASS | sign:a8329fcd28
2026-11-30 17:45 | theory (theory_admin:tm5) | gate DERIV R-H0a | PARTLY_ANSWERED | sign:d597fcee7d
2026-11-30 17:45 | theory (theory_admin:tm5) | gate DERIV ROW | FAIL | sign:42b7c5bd87
2026-11-30 17:45 | theory (theory_admin:tm5) | gate D4 R-H0a | PARTLY_ANSWERED | sign:28e00e810f
2026-11-30 17:45 | theory (theory_admin:tm5) | gate D4 ROW | PASS | sign:b60cb9dfcd
2026-11-30 17:46 | active (active_admin:am3) | gate D3 CONSOLIDATED | ALL_FOUR_PASS | sign:db54baed12
2026-11-30 17:46 | theory (theory_admin:tm5) | gate D1 R-H0a | PARTLY_ANSWERED | sign:9ffc80cf21
2026-11-30 17:46 | theory (theory_admin:tm5) | gate D1 ROW | PASS | sign:897e773b42
2026-11-30 17:46 | active (active_admin:am3) | gate D4 CONSOLIDATED | ALL_FOUR_PASS | sign:eea37b76aa
2026-11-30 17:48 | active (active_admin:am3) | gate D1 CONSOLIDATED | ALL_FOUR_PASS | sign:85a8dce622
2026-11-30 17:48 | active (active_admin:am3) | gate OHCE R-H00 | PASS | sign:2e6b316b1f
2026-11-30 17:48 | active (active_admin:am3) | gate OHCE ROW | PASS | sign:3d2becc7e3
2026-11-30 17:48 | active (active_admin:am3) | gate P7i2 R-H00 | PASS | sign:f794a722ab
2026-11-30 17:48 | active (active_admin:am3) | gate P7i2 ROW | PASS | sign:867fbfb34c
2026-11-30 17:48 | theory (theory_admin:tm5) | gate DERIV R-H0a | PARTLY_ANSWERED | sign:aea7dfa08a
2026-11-30 17:48 | theory (theory_admin:tm5) | gate DERIV ROW | FAIL | sign:a98b2c2045
2026-11-30 17:48 | knowledge (knowledge_admin:km3) | gate OHCE R-H0b | PARTLY_MEASURED | sign:515d975973
2026-11-30 17:48 | knowledge (knowledge_admin:km3) | gate OHCE ROW | PASS | sign:68edcb4e06
2026-11-30 17:48 | closed (closed_admin:cm) | gate OHCE R-H0c | NOT_DONE_BEFORE | sign:3fe662ffd2
2026-11-30 17:48 | closed (closed_admin:cm) | gate OHCE ROW | PASS | sign:176b27dbf7
2026-11-30 17:49 | knowledge (knowledge_admin:km3) | gate P7i2 R-H0b | PARTLY_MEASURED | sign:37a717634c
2026-11-30 17:49 | knowledge (knowledge_admin:km3) | gate P7i2 ROW | BLOCK | sign:f2a523b626
2026-11-30 17:49 | theory (theory_admin:tm5) | gate OHCE R-H0a | PARTLY_ANSWERED | sign:fbf89c0eda
2026-11-30 17:49 | theory (theory_admin:tm5) | gate OHCE ROW | FAIL | sign:d25cb4d497
2026-11-30 17:50 | closed (closed_admin:cm) | gate P7i2 R-H0c | NOT_DONE_BEFORE | sign:c51af7d098
2026-11-30 17:50 | closed (closed_admin:cm) | gate P7i2 ROW | PASS | sign:2b34a64e88
2026-11-30 17:51 | theory (theory_admin:tm5) | gate P7i2 R-H0a | PARTLY_ANSWERED | sign:09e09b1549
2026-11-30 17:51 | theory (theory_admin:tm5) | gate P7i2 ROW | FAIL | sign:cae810c980
2026-11-30 17:52 | theory (theory_admin:tm5) | gate OHCE R-H0a | PARTLY_ANSWERED | sign:af708b0501
2026-11-30 17:52 | theory (theory_admin:tm5) | gate OHCE ROW | FAIL | sign:33790feafb
2026-11-30 17:52 | theory (theory_admin:tm5) | gate DERIV R-H0a | PARTLY_ANSWERED | sign:e3d1e01e7b
2026-11-30 17:52 | theory (theory_admin:tm5) | gate DERIV ROW | FAIL | sign:ba9381a3a9
2026-11-30 17:54 | knowledge (knowledge_admin:km3) | gate P7i2 R-H0b | PARTLY_MEASURED | sign:e656246b0e
2026-11-30 17:54 | knowledge (knowledge_admin:km3) | gate P7i2 ROW | PASS | sign:538f7a77ef
2026-11-30 17:54 | theory (theory_admin:tm5) | gate OHCE R-H0a | PARTLY_ANSWERED | sign:8abe0c078d
2026-11-30 17:54 | theory (theory_admin:tm5) | gate OHCE ROW | FAIL | sign:a81c30b058
2026-11-30 17:55 | theory (theory_admin:tm5) | gate P7i2 R-H0a | PARTLY_ANSWERED | sign:c7e3c9ee83
2026-11-30 17:55 | theory (theory_admin:tm5) | gate P7i2 ROW | FAIL | sign:8bd5b667d9
2026-11-30 17:55 | active (active_admin:am3) | gate T6BIAS R-H00 | PASS | sign:948a214c71
2026-11-30 17:55 | active (active_admin:am3) | gate T6BIAS ROW | PASS | sign:a8c50a5359
2026-11-30 17:55 | theory (theory_admin:tm5) | gate DERIV R-H0a | PARTLY_ANSWERED | sign:b09bd8bc7c
2026-11-30 17:55 | theory (theory_admin:tm5) | gate DERIV ROW | PASS | sign:e65528480f
2026-11-30 17:56 | knowledge (knowledge_admin:km3) | gate T6BIAS R-H0b | PARTLY_MEASURED | sign:af04944662
2026-11-30 17:56 | knowledge (knowledge_admin:km3) | gate T6BIAS ROW | PASS | sign:002ae8144b
2026-11-30 17:56 | active (active_admin:am3) | gate DERIV CONSOLIDATED | ALL_FOUR_PASS | sign:ae69be194d
2026-11-30 17:56 | active (active_admin:am3) | gate DERIV R-H00 | PASS | sign:f26de0bf77
2026-11-30 17:56 | active (active_admin:am3) | gate DERIV ROW | PASS | sign:16234d87ae
2026-11-30 17:56 | closed (closed_admin:cm) | gate T6BIAS R-H0c | NOT_DONE_BEFORE | sign:9b53189fc5
2026-11-30 17:56 | closed (closed_admin:cm) | gate T6BIAS ROW | FAIL | sign:4c4e811de2
2026-11-30 17:57 | theory (theory_admin:tm5) | gate OHCE R-H0a | PARTLY_ANSWERED | sign:e6dd50707b
2026-11-30 17:57 | theory (theory_admin:tm5) | gate OHCE ROW | PASS | sign:b565147f36
2026-11-30 17:58 | theory (theory_admin:tm5) | gate T6BIAS R-H0a | PARTLY_ANSWERED | sign:a29ea8876b
2026-11-30 17:58 | theory (theory_admin:tm5) | gate T6BIAS ROW | FAIL | sign:f6fb953248
2026-11-30 17:58 | theory (theory_admin:tm5) | gate P7i2 R-H0a | PARTLY_ANSWERED | sign:c8df90d34e
2026-11-30 17:58 | theory (theory_admin:tm5) | gate P7i2 ROW | FAIL | sign:17c12be6e5
2026-11-30 17:58 | active (active_admin:am3) | gate OHCE CONSOLIDATED | ALL_FOUR_PASS | sign:751956c994
2026-11-30 17:58 | active (active_admin:am3) | gate OHCE R-H00 | PASS | sign:9067fcd844
2026-11-30 17:58 | active (active_admin:am3) | gate OHCE ROW | PASS | sign:49e8222d11
2026-11-30 17:59 | active (active_admin:am3) | gate S5COMMON R-H00 | FAIL | sign:acfbeddd3b
2026-11-30 17:59 | active (active_admin:am3) | gate S5COMMON ROW | BLOCK | sign:709e960fa4
2026-11-30 18:01 | knowledge (knowledge_admin:km3) | gate S5COMMON R-H0b | NOT_MEASURED | sign:15377334d6
2026-11-30 18:01 | knowledge (knowledge_admin:km3) | gate S5COMMON ROW | BLOCK | sign:e20034f8d2
2026-11-30 18:01 | closed (closed_admin:cm) | gate S5COMMON R-H0c | NOT_DONE_BEFORE | sign:621f8c915f
2026-11-30 18:01 | closed (closed_admin:cm) | gate S5COMMON ROW | FAIL | sign:b6259e7af5
2026-11-30 18:01 | theory (theory_admin:tm5) | gate S5COMMON R-H0a | PARTLY_ANSWERED | sign:17e1ebd094
2026-11-30 18:01 | theory (theory_admin:tm5) | gate S5COMMON ROW | FAIL | sign:72030ba47f
2026-11-30 18:02 | theory (theory_admin:tm5) | gate T6BIAS R-H0a | PARTLY_ANSWERED | sign:aed9a5cd44
2026-11-30 18:02 | theory (theory_admin:tm5) | gate T6BIAS ROW | FAIL | sign:6abe06d85f
2026-11-30 18:02 | closed (closed_admin:cm) | gate T6BIAS R-H0c | NOT_DONE_BEFORE | sign:caffee307f
2026-11-30 18:02 | closed (closed_admin:cm) | gate T6BIAS ROW | FAIL | sign:f60752da74
2026-11-30 18:02 | theory (theory_admin:tm5) | gate P7i2 R-H0a | PARTLY_ANSWERED | sign:932266bc1d
2026-11-30 18:02 | theory (theory_admin:tm5) | gate P7i2 ROW | FAIL | sign:d6a1423f15
2026-11-30 18:04 | active (active_admin:am3) | gate S5COMMON R-H00 | PASS | sign:d8cccc292a
2026-11-30 18:04 | active (active_admin:am3) | gate S5COMMON ROW | PASS | sign:5c4f7232c6
2026-11-30 18:04 | active (active_admin:am3) | gate T6BIAS R-H00 | FAIL | sign:87479fff68
2026-11-30 18:04 | active (active_admin:am3) | gate T6BIAS ROW | BLOCK | sign:068a29dd84
2026-11-30 18:05 | knowledge (knowledge_admin:km3) | gate S5COMMON R-H0b | NOT_MEASURED | sign:b34f98674e
2026-11-30 18:05 | knowledge (knowledge_admin:km3) | gate S5COMMON ROW | BLOCK | sign:418004b005
2026-11-30 18:05 | closed (closed_admin:cm) | gate S5COMMON R-H0c | NOT_DONE_BEFORE | sign:0b1f17a46e
2026-11-30 18:05 | closed (closed_admin:cm) | gate S5COMMON ROW | PASS | sign:cc3cfe3b29
2026-11-30 18:06 | theory (theory_admin:tm5) | gate S5COMMON R-H0a | PARTLY_ANSWERED | sign:3863e66dac
2026-11-30 18:06 | theory (theory_admin:tm5) | gate S5COMMON ROW | FAIL | sign:68794b8377
2026-11-30 18:06 | closed (closed_admin:cm) | gate T6BIAS R-H0c | NOT_DONE_BEFORE | sign:3d6cc63436
2026-11-30 18:06 | closed (closed_admin:cm) | gate T6BIAS ROW | FAIL | sign:2f33f5bc65
2026-11-30 18:06 | theory (theory_admin:tm5) | gate P7i2 R-H0a | PARTLY_ANSWERED | sign:1c0088b42b
2026-11-30 18:06 | theory (theory_admin:tm5) | gate P7i2 ROW | PASS | sign:fecd91a4e3
2026-11-30 18:07 | theory (theory_admin:tm5) | gate T6BIAS R-H0a | PARTLY_ANSWERED | sign:12af4bb275
2026-11-30 18:07 | theory (theory_admin:tm5) | gate T6BIAS ROW | FAIL | sign:57107957f4
2026-11-30 18:07 | active (active_admin:am3) | gate P7i2 CONSOLIDATED | ALL_FOUR_PASS | sign:208575f81b
2026-11-30 18:07 | active (active_admin:am3) | gate P7i2 R-H00 | PASS | sign:de2ee7360b
2026-11-30 18:07 | active (active_admin:am3) | gate P7i2 ROW | PASS | sign:3c639cc524
2026-11-30 18:08 | active (active_admin:am3) | gate BESTGAIN R-H00 | FAIL | sign:c23bbd2211
2026-11-30 18:08 | active (active_admin:am3) | gate BESTGAIN ROW | BLOCK | sign:9bc1a72721
2026-11-30 18:08 | knowledge (knowledge_admin:km3) | gate S5COMMON R-H0b | NOT_MEASURED | sign:753a906749
2026-11-30 18:08 | knowledge (knowledge_admin:km3) | gate S5COMMON ROW | PASS | sign:55e5553022
2026-11-30 18:09 | active (active_admin:am3) | gate T6BIAS R-H00 | PASS | sign:0aa46cf84b
2026-11-30 18:09 | active (active_admin:am3) | gate T6BIAS ROW | PASS | sign:9dfea930ce
2026-11-30 18:10 | theory (theory_admin:tm5) | gate BESTGAIN R-H0a | PARTLY_ANSWERED | sign:8ad37e17ec
2026-11-30 18:10 | theory (theory_admin:tm5) | gate BESTGAIN ROW | FAIL | sign:f20fc7c778
2026-11-30 18:10 | knowledge (knowledge_admin:km3) | gate BESTGAIN R-H0b | PARTLY_MEASURED | sign:06a65ee380
2026-11-30 18:10 | knowledge (knowledge_admin:km3) | gate BESTGAIN ROW | BLOCK | sign:87acd5df6f
2026-11-30 18:10 | closed (closed_admin:cm) | gate T6BIAS R-H0c | NOT_DONE_BEFORE | sign:1bf3e3df8f
2026-11-30 18:10 | closed (closed_admin:cm) | gate T6BIAS ROW | FAIL | sign:f0b2b0cca2
2026-11-30 18:10 | closed (closed_admin:cm) | gate BESTGAIN R-H0c | NOT_DONE_BEFORE | sign:e2cdf47d1c
2026-11-30 18:10 | closed (closed_admin:cm) | gate BESTGAIN ROW | PASS | sign:874a783473
2026-11-30 18:11 | theory (theory_admin:tm5) | gate S5COMMON R-H0a | PARTLY_ANSWERED | sign:82085f6b14
2026-11-30 18:11 | theory (theory_admin:tm5) | gate S5COMMON ROW | PASS | sign:540e01449a
2026-11-30 18:11 | knowledge (knowledge_admin:km3) | gate T6BIAS R-H0b | PARTLY_MEASURED | sign:86a9180361
2026-11-30 18:11 | knowledge (knowledge_admin:km3) | gate T6BIAS ROW | PASS | sign:a5e7f4a8d2
2026-11-30 18:13 | theory (theory_admin:tm5) | gate T6BIAS R-H0a | PARTLY_ANSWERED | sign:6d2c59af2e
2026-11-30 18:13 | theory (theory_admin:tm5) | gate T6BIAS ROW | FAIL | sign:c1a86873cd
2026-11-30 18:13 | active (active_admin:am3) | gate D6 R-H00 | PASS | sign:9f8142582b
2026-11-30 18:13 | code (code_auditor:cam) | gate D6 CODE | PASS | sign:ca7fd18a43
2026-11-30 18:14 | active (active_admin:am4) | gate S5COMMON CONSOLIDATED | ALL_FOUR_PASS | sign:cbed314c63
2026-11-30 18:14 | active (active_admin:am4) | gate S5COMMON R-H00 | PASS | sign:3035b982f5
2026-11-30 18:14 | active (active_admin:am4) | gate S5COMMON ROW | PASS | sign:4f455fb69f
2026-11-30 18:14 | active (active_admin:am3) | gate D1 R-H00 | PASS | sign:cf6dd663bb
2026-11-30 18:14 | active (active_admin:am4) | gate D1 R-H00 | PASS | sign:af8a2acb16
2026-11-30 18:14 | code (code_auditor:cam) | gate D1 CODE | PASS | sign:4563f42248
2026-11-30 18:14 | code (code_auditor:cam) | gate D4 CODE | PASS | sign:39a93301b6
2026-11-30 18:15 | active (active_admin:am4) | gate D6 CONSOLIDATED | ALL_FOUR_PASS | sign:dbdb8c62bc
2026-11-30 18:15 | active (active_admin:am4) | gate D6 R-H00 | PASS | sign:babfd10a4d
2026-11-30 18:15 | active (active_admin:am4) | gate D6 ROW | PASS | sign:993929e65c
2026-11-30 18:15 | active (active_admin:am3) | gate D4 R-H00 | PASS | sign:75369ea5a4
2026-11-30 18:15 | theory (theory_admin:tm5) | gate D1 ROW | PASS | sign:509b9c9224
2026-11-30 18:15 | theory (theory_admin:tm5) | gate D4 ROW | PASS | sign:8ef6d82c95
2026-11-30 18:15 | theory (theory_admin:tm5) | gate D6 ROW | FAIL | sign:d8877cddc9
2026-11-30 18:15 | theory (theory_admin:tm5) | gate D6 ROW | PASS | sign:10235f4f21
2026-11-30 18:15 | active (active_admin:am4) | gate BESTGAIN R-H00 | FAIL | sign:15f17921b8
2026-11-30 18:15 | active (active_admin:am4) | gate BESTGAIN ROW | BLOCK | sign:d7990599c5
2026-11-30 18:16 | knowledge (knowledge_admin:km3) | gate BESTGAIN R-H0b | PARTLY_MEASURED | sign:356ea70df3
2026-11-30 18:16 | knowledge (knowledge_admin:km3) | gate BESTGAIN ROW | BLOCK | sign:46987d126b
2026-11-30 18:16 | active (active_admin:am4) | gate D1 CONSOLIDATED | ALL_FOUR_PASS | sign:91d4631963
2026-11-30 18:16 | active (active_admin:am4) | gate D1 R-H00 | PASS | sign:cc624034e0
2026-11-30 18:16 | active (active_admin:am4) | gate D1 ROW | PASS | sign:81ef90bf05
2026-11-30 18:16 | theory (theory_admin:tm5) | gate BESTGAIN R-H0a | PARTLY_ANSWERED | sign:f332a3f5e3
2026-11-30 18:16 | theory (theory_admin:tm5) | gate BESTGAIN ROW | FAIL | sign:7e1f59b687
2026-11-30 18:16 | active (active_admin:am4) | gate T6BIAS R-H00 | PASS | sign:9aa427a8e1
2026-11-30 18:16 | active (active_admin:am4) | gate T6BIAS ROW | PASS | sign:b8d2f522d3
2026-11-30 18:17 | knowledge (knowledge_admin:km3) | gate T6BIAS R-H0b | PARTLY_MEASURED | sign:b329639561
2026-11-30 18:17 | knowledge (knowledge_admin:km3) | gate T6BIAS ROW | PASS | sign:7450f30e95
2026-11-30 18:17 | code (code_auditor:cam) | gate D6 CODE | PASS | sign:63b6b590c2
2026-11-30 18:18 | code (code_auditor:cam) | gate D4 CODE | PASS | sign:a3a7a5fe6c
2026-11-30 18:18 | closed (closed_admin:cm) | gate T6BIAS R-H0c | NOT_DONE_BEFORE | sign:f124936fb9
2026-11-30 18:18 | closed (closed_admin:cm) | gate T6BIAS ROW | PASS | sign:ef478e3738
2026-11-30 18:18 | code (code_auditor:cam) | gate D1 CODE | PASS | sign:2299f37286
2026-11-30 18:19 | theory (theory_admin:tm5) | gate D6 R-H0a | PARTLY_ANSWERED | sign:27a56ea34a
2026-11-30 18:19 | theory (theory_admin:tm5) | gate D6 ROW | PASS | sign:500f87cb4d
2026-11-30 18:19 | closed (closed_admin:cm) | gate BESTGAIN R-H0c | NOT_DONE_BEFORE | sign:84d4bba379
2026-11-30 18:19 | closed (closed_admin:cm) | gate BESTGAIN ROW | FAIL | sign:a0c0942d43
2026-11-30 18:19 | active (active_admin:am4) | gate D4 CONSOLIDATED | ALL_FOUR_PASS | sign:8b55347781
2026-11-30 18:19 | active (active_admin:am4) | gate D4 R-H00 | PASS | sign:23d616d961
2026-11-30 18:19 | active (active_admin:am4) | gate D4 ROW | PASS | sign:7b230bfa6c
2026-11-30 18:20 | closed (closed_admin:cm) | gate D6 R-H0c | NOT_DONE_BEFORE | sign:17e0fb2a70
2026-11-30 18:20 | closed (closed_admin:cm) | gate D6 ROW | PASS | sign:ba5f353dfa

## Gate verdicts synced from committed SIGN lines (node/auditlog_sync.py)
2026-11-30 18:23 | theory (theory_admin:tm5) | gate T6BIAS R-H0a | PARTLY_ANSWERED | sign:34d901b1b3
2026-11-30 18:23 | theory (theory_admin:tm5) | gate T6BIAS ROW | FAIL | sign:f611badf49
2026-11-30 18:24 | active (active_admin:am4) | gate BESTGAIN R-H00 | PASS | sign:4287de08b9
2026-11-30 18:24 | active (active_admin:am4) | gate BESTGAIN ROW | PASS | sign:07dcbd483a
2026-11-30 18:24 | closed (closed_admin:cm) | gate BESTGAIN R-H0c | NOT_DONE_BEFORE | sign:3dc6a6b38c
2026-11-30 18:24 | closed (closed_admin:cm) | gate BESTGAIN ROW | PASS | sign:a180bd4084
2026-11-30 18:25 | knowledge (knowledge_admin:km3) | gate BESTGAIN R-H0b | PARTLY_MEASURED | sign:6dd5574437
2026-11-30 18:25 | knowledge (knowledge_admin:km3) | gate BESTGAIN ROW | BLOCK | sign:194fcfd78f
2026-11-30 18:26 | closed (closed_admin:cm) | gate T6BIAS R-H0c | NOT_DONE_BEFORE | sign:43e4ea6e71
2026-11-30 18:26 | closed (closed_admin:cm) | gate T6BIAS ROW | PASS | sign:28787a4493
2026-11-30 18:26 | theory (theory_admin:tm5) | gate T6BIAS R-H0a | PARTLY_ANSWERED | sign:1fa8020fe3
2026-11-30 18:26 | theory (theory_admin:tm5) | gate T6BIAS ROW | FAIL | sign:a492570b70
2026-11-30 18:26 | active (active_admin:am4) | gate T6BIAS R-H00 | PASS | sign:a33246d88e
2026-11-30 18:26 | active (active_admin:am4) | gate T6BIAS ROW | BLOCK | sign:5ec6f27ddf
2026-11-30 18:27 | theory (theory_admin:tm5) | gate S5COMMON ROW | PASS | sign:3b9bbf869e

## Gate verdicts synced from committed SIGN lines (node/auditlog_sync.py)
2026-11-30 18:23 | theory (theory_admin:tm5) | gate T6BIAS R-H0a | PARTLY_ANSWERED | sign:34d901b1b3
2026-11-30 18:23 | theory (theory_admin:tm5) | gate T6BIAS ROW | FAIL | sign:f611badf49
2026-11-30 18:24 | active (active_admin:am4) | gate BESTGAIN R-H00 | PASS | sign:4287de08b9
2026-11-30 18:24 | active (active_admin:am4) | gate BESTGAIN ROW | PASS | sign:07dcbd483a
2026-11-30 18:24 | closed (closed_admin:cm) | gate BESTGAIN R-H0c | NOT_DONE_BEFORE | sign:3dc6a6b38c
2026-11-30 18:24 | closed (closed_admin:cm) | gate BESTGAIN ROW | PASS | sign:a180bd4084
2026-11-30 18:25 | knowledge (knowledge_admin:km3) | gate BESTGAIN R-H0b | PARTLY_MEASURED | sign:6dd5574437
2026-11-30 18:25 | knowledge (knowledge_admin:km3) | gate BESTGAIN ROW | BLOCK | sign:194fcfd78f
2026-11-30 18:26 | closed (closed_admin:cm) | gate T6BIAS R-H0c | NOT_DONE_BEFORE | sign:43e4ea6e71
2026-11-30 18:26 | closed (closed_admin:cm) | gate T6BIAS ROW | PASS | sign:28787a4493
2026-11-30 18:26 | theory (theory_admin:tm5) | gate T6BIAS R-H0a | PARTLY_ANSWERED | sign:1fa8020fe3
2026-11-30 18:26 | theory (theory_admin:tm5) | gate T6BIAS ROW | FAIL | sign:a492570b70
2026-11-30 18:26 | active (active_admin:am4) | gate T6BIAS R-H00 | PASS | sign:a33246d88e
2026-11-30 18:26 | active (active_admin:am4) | gate T6BIAS ROW | BLOCK | sign:5ec6f27ddf
2026-11-30 18:27 | theory (theory_admin:tmB) | gate BESTGAIN R-H0a | PARTLY_ANSWERED | sign:f112a2eee7
2026-11-30 18:27 | theory (theory_admin:tmB) | gate BESTGAIN ROW | FAIL | sign:7153f9aa9c
2026-11-30 18:27 | theory (theory_admin:tm5) | gate S5COMMON ROW | PASS | sign:3b9bbf869e

## Gate verdicts synced from committed SIGN lines (node/auditlog_sync.py)
2026-11-30 18:28 | knowledge (knowledge_admin:km3) | gate T6BIAS R-H0b | PARTLY_MEASURED | sign:9069070bb0
2026-11-30 18:28 | knowledge (knowledge_admin:km3) | gate T6BIAS ROW | BLOCK | sign:18e02393ba
2026-11-30 18:28 | theory (theory_admin:tm5) | gate D3 ROW | PASS | sign:06ed079e1b
2026-11-30 18:30 | active (active_admin:am4) | gate BESTGAIN R-H00 | PASS | sign:4b0244c95a
2026-11-30 18:30 | active (active_admin:am4) | gate BESTGAIN ROW | PASS | sign:773bf6b8b6
2026-11-30 18:31 | active (active_admin:am4) | gate T6BIAS R-H00 | PASS | sign:b1bed2e789
2026-11-30 18:31 | active (active_admin:am4) | gate T6BIAS ROW | PASS | sign:fa282ca9e9
2026-11-30 18:31 | theory (theory_admin:tmb) | gate BESTGAIN R-H0a | PARTLY_ANSWERED | sign:3d43739c72
2026-11-30 18:31 | theory (theory_admin:tmb) | gate BESTGAIN ROW | FAIL | sign:c399e46a90
2026-11-30 18:32 | knowledge (knowledge_admin:km3) | gate BESTGAIN R-H0b | PARTLY_MEASURED | sign:46093e5a6d
2026-11-30 18:32 | knowledge (knowledge_admin:km3) | gate BESTGAIN ROW | PASS | sign:cea80dbad3
2026-11-30 18:32 | knowledge (knowledge_admin:km3) | gate T6BIAS R-H0b | MEASURED | sign:bc0863ec6a
2026-11-30 18:32 | knowledge (knowledge_admin:km3) | gate T6BIAS ROW | PASS | sign:2287f8e01d
2026-11-30 18:32 | code (code_auditor:cam) | gate D1 CODE | PASS | sign:d69447b060
2026-11-30 18:33 | theory (theory_admin:tm5) | gate T6BIAS R-H0a | PARTLY_ANSWERED | sign:1b0181e78d
2026-11-30 18:33 | theory (theory_admin:tm5) | gate T6BIAS ROW | PASS | sign:fc0113771b
2026-11-30 18:34 | closed (closed_admin:cm) | gate T6BIAS R-H0c | NOT_DONE_BEFORE | sign:11289b65fc
2026-11-30 18:34 | closed (closed_admin:cm) | gate T6BIAS ROW | FAIL | sign:775eb5ccf0
2026-11-30 18:35 | active (active_admin:am4) | gate BESTGAIN R-H00 | PASS | sign:7524737a6a
2026-11-30 18:35 | active (active_admin:am4) | gate BESTGAIN ROW | PASS | sign:4dda52ef49
2026-11-30 18:35 | theory (theory_admin:tmb) | gate BESTGAIN R-H0a | PARTLY_ANSWERED | sign:661b2558c1
2026-11-30 18:35 | theory (theory_admin:tmb) | gate BESTGAIN ROW | PASS | sign:4cd228cbd4
2026-11-30 18:35 | active (active_admin:am4) | gate D4 R-H00 | PASS | sign:5ede80851f
2026-11-30 18:35 | active (active_admin:am4) | gate D4 ROW | BLOCK | sign:f12e8edf4d
2026-11-30 18:36 | knowledge (knowledge_admin:km3) | gate D4 R-H0b | PARTLY_MEASURED | sign:0e40f47990
2026-11-30 18:36 | knowledge (knowledge_admin:km3) | gate D4 ROW | BLOCK | sign:7e6a897767
2026-11-30 18:36 | theory (theory_admin:tm5) | gate T6BIAS R-H0a | PARTLY_ANSWERED | sign:cc862eeccf
2026-11-30 18:36 | theory (theory_admin:tm5) | gate T6BIAS ROW | PASS | sign:a2afd5b92f

## Gate verdicts synced from committed SIGN lines (node/auditlog_sync.py)
2026-11-30 18:36 | active (active_admin:am4) | gate BESTGAIN CONSOLIDATED | ALL_FOUR_PASS | sign:60b4d7c056
2026-11-30 18:37 | theory (theory_admin:tm5) | gate D4 R-H0a | PARTLY_ANSWERED | sign:a42fabef08
2026-11-30 18:37 | theory (theory_admin:tm5) | gate D4 ROW | FAIL | sign:f2d69abcc9
2026-11-30 18:37 | active (active_admin:am4) | gate T6BIASMSE R-H00 | PASS | sign:58bbc54950
2026-11-30 18:37 | active (active_admin:am4) | gate T6BIASMSE ROW | PASS | sign:77dd99f1f2
2026-11-30 18:38 | closed (closed_admin:cm) | gate T6BIAS R-H0c | NOT_DONE_BEFORE | sign:9afceae351
2026-11-30 18:38 | closed (closed_admin:cm) | gate T6BIAS ROW | FAIL | sign:38be56ec65
2026-11-30 18:38 | theory (theory_admin:tm5) | gate T6BIASMSE R-H0a | PARTLY_ANSWERED | sign:8135b2db7f
2026-11-30 18:38 | theory (theory_admin:tm5) | gate T6BIASMSE ROW | FAIL | sign:f61c80bf3f
2026-11-30 18:39 | closed (closed_admin:cm) | gate T6BIASMSE R-H0c | NOT_DONE_BEFORE | sign:a1d4e3044f
2026-11-30 18:39 | closed (closed_admin:cm) | gate T6BIASMSE ROW | FAIL | sign:a015aaf0f3
2026-11-30 18:39 | knowledge (knowledge_admin:km3) | gate T6BIASMSE R-H0b | PARTLY_MEASURED | sign:2ac452f356
2026-11-30 18:39 | knowledge (knowledge_admin:km3) | gate T6BIASMSE ROW | PASS | sign:d7dcef8e27
2026-11-30 18:39 | theory (theory_admin:tm5) | gate P7i2 ROW | FAIL | sign:e9faaf13fa
2026-11-30 18:40 | active (active_admin:am4) | gate D4 R-H00 | PASS | sign:51b73d645d
2026-11-30 18:40 | active (active_admin:am4) | gate D4 ROW | PASS | sign:193495bffc
2026-11-30 18:40 | theory (theory_admin:tm5) | gate T6BIAS R-H0a | PARTLY_ANSWERED | sign:e3c522f34e
2026-11-30 18:40 | theory (theory_admin:tm5) | gate T6BIAS ROW | PASS | sign:c5b6b61d1b
2026-11-30 18:40 | knowledge (knowledge_admin:km3) | gate D4 R-H0b | PARTLY_MEASURED | sign:d0b46fbee1
2026-11-30 18:40 | knowledge (knowledge_admin:km3) | gate D4 ROW | PASS | sign:387cd42aff
2026-11-30 18:41 | closed (closed_admin:cm) | gate T6BIAS R-H0c | NOT_DONE_BEFORE | sign:edc5656a35
2026-11-30 18:41 | closed (closed_admin:cm) | gate T6BIAS ROW | PASS | sign:22d2a488e3
2026-11-30 18:41 | active (active_admin:am4) | gate T6BIASMSE R-H00 | FAIL | sign:8104a2c243
2026-11-30 18:41 | active (active_admin:am4) | gate T6BIASMSE ROW | BLOCK | sign:26668d1688
2026-11-30 18:42 | theory (theory_admin:tm5) | gate T6BIASMSE R-H0a | PARTLY_ANSWERED | sign:3d43f19e8b
2026-11-30 18:42 | theory (theory_admin:tm5) | gate T6BIASMSE ROW | FAIL | sign:f01a4b586b
2026-11-30 18:42 | theory (theory_admin:tm5) | gate D4 R-H0a | PARTLY_ANSWERED | sign:3879665253
2026-11-30 18:42 | theory (theory_admin:tm5) | gate D4 ROW | FAIL | sign:2bedf9bbe1
2026-11-30 18:43 | closed (closed_admin:cm) | gate T6BIASMSE R-H0c | NOT_DONE_BEFORE | sign:9eaab2132c
2026-11-30 18:43 | closed (closed_admin:cm) | gate T6BIASMSE ROW | FAIL | sign:7d7b47aacb
2026-11-30 18:44 | active (active_admin:am4) | gate T6BIAS R-H00 | PASS | sign:c112ee3c55
2026-11-30 18:44 | active (active_admin:am4) | gate T6BIAS ROW | PASS | sign:aeebac8feb

## Gate verdicts synced from committed SIGN lines (node/auditlog_sync.py)
2026-11-30 18:44 | active (active_admin:am4) | gate D4 R-H00 | PASS | sign:6772347ad9
2026-11-30 18:44 | active (active_admin:am4) | gate D4 ROW | PASS | sign:23c655b106
2026-11-30 18:45 | theory (theory_admin:tm5) | gate D4 R-H0a | PARTLY_ANSWERED | sign:096777f334
2026-11-30 18:45 | theory (theory_admin:tm5) | gate D4 ROW | PASS | sign:0bc507d90d
2026-11-30 18:45 | knowledge (knowledge_admin:km3) | gate T6BIAS R-H0b | MEASURED | sign:76d688f3e4
2026-11-30 18:45 | knowledge (knowledge_admin:km3) | gate T6BIAS ROW | PASS | sign:a0ca303df2
2026-11-30 18:47 | theory (theory_admin:tm5) | gate P7i2 ROW | PASS | sign:351ab83fd7
2026-11-30 18:48 | active (active_admin:am4) | gate D4 CONSOLIDATED | ALL_FOUR_PASS | sign:5a53c7ea18
2026-11-30 18:48 | active (active_admin:am4) | gate T6BIAS CONSOLIDATED | ALL_FOUR_PASS | sign:bf42961fd9
2026-11-30 18:48 | active (active_admin:am4) | gate T6BIASMSE R-H00 | PASS | sign:6427cf1ffc
2026-11-30 18:48 | active (active_admin:am4) | gate T6BIASMSE ROW | PASS | sign:cc34822118
2026-11-30 18:48 | theory (theory_admin:tm5) | gate T6BIASMSE R-H0a | PARTLY_ANSWERED | sign:caf364569b
2026-11-30 18:48 | theory (theory_admin:tm5) | gate T6BIASMSE ROW | PASS | sign:c20123b0d6
2026-11-30 18:48 | knowledge (knowledge_admin:km3) | gate T6BIASMSE R-H0b | MEASURED | sign:bb3df97213
2026-11-30 18:48 | knowledge (knowledge_admin:km3) | gate T6BIASMSE ROW | PASS | sign:e1cd22dc80
2026-11-30 18:49 | closed (closed_admin:cm) | gate T6BIASMSE R-H0c | NOT_DONE_BEFORE | sign:1af344d906
2026-11-30 18:49 | closed (closed_admin:cm) | gate T6BIASMSE ROW | PASS | sign:5b814878bd
2026-11-30 18:50 | active (active_admin:am4) | gate D3 CONSOLIDATED | ALL_FOUR_PASS | sign:a2f995999e
2026-11-30 18:50 | active (active_admin:am4) | gate D3 R-H00 | PASS | sign:6428ef560c
2026-11-30 18:50 | active (active_admin:am4) | gate D3 ROW | PASS | sign:0014a6d098
2026-11-30 18:54 | code (code_auditor:cam) | gate D3 CODE | PASS | sign:07f461fae1
2026-11-30 18:54 | active (active_admin:am4) | gate T6BIASMSE CONSOLIDATED | ALL_FOUR_PASS | sign:9448df585d

## Gate verdicts synced from committed SIGN lines (node/auditlog_sync.py)
2026-11-30 19:11 | theory (theory_admin:tmb) | gate BESTGAIN ROW | PASS | sign:f04215ef5d
2026-11-30 19:14 | code (code_auditor:cam) | gate D6 CODE | PASS | sign:59cc255d16
2026-11-30 19:14 | code (code_auditor:cam) | gate P7i2 CODE | PASS | sign:ac97bbda37
2026-11-30 19:15 | code (code_auditor:cam) | gate D1 CODE | PASS | sign:b41add1966
2026-11-30 19:15 | code (code_auditor:cam) | gate D3 CODE | PASS | sign:7f030f7667
2026-11-30 19:15 | code (code_auditor:cam) | gate S5COMMON CODE | PASS | sign:3fa8278ec4
2026-11-30 19:17 | active (active_admin:am4) | gate P7i2 CONSOLIDATED | ALL_FOUR_PASS | sign:cbc98c48cb
2026-11-30 19:17 | active (active_admin:am4) | gate P7i2 R-H00 | PASS | sign:fba926cf5f
2026-11-30 19:17 | active (active_admin:am4) | gate P7i2 ROW | PASS | sign:890e620140
2026-11-30 19:17 | active (active_admin:am4) | gate S5COMMON R-H00 | PASS | sign:61042c989d
2026-11-30 19:17 | knowledge (knowledge_admin:km3) | gate P7i2 R-H0b | PARTLY_MEASURED | sign:764416c719
2026-11-30 19:17 | knowledge (knowledge_admin:km3) | gate P7i2 ROW | PASS | sign:410d05c396

## Gate verdicts synced from committed SIGN lines (node/auditlog_sync.py)
2026-11-30 19:35 | active (active_admin:am4) | gate D6 R-H00 | PASS | sign:92a6fd947f
2026-11-30 19:35 | active (active_admin:am4) | gate D6 ROW | BLOCK | sign:20bb3c33cc
2026-11-30 19:37 | closed (closed_admin:cm) | gate D6 R-H0c | NOT_DONE_BEFORE | sign:25d1a0c3b3
2026-11-30 19:37 | closed (closed_admin:cm) | gate D6 ROW | FAIL | sign:7d71c8dec0
2026-11-30 19:37 | theory (theory_admin:tm5) | gate D6 R-H0a | PARTLY_ANSWERED | sign:63c73dd872
2026-11-30 19:37 | theory (theory_admin:tm5) | gate D6 ROW | FAIL | sign:91ced74620
2026-11-30 19:37 | knowledge (knowledge_admin:km3) | gate D6 R-H0b | PARTLY_MEASURED | sign:cfef2946a3
2026-11-30 19:37 | knowledge (knowledge_admin:km3) | gate D6 ROW | PASS | sign:73b7650087
2026-11-30 19:40 | active (active_admin:am4) | gate D6 R-H00 | PASS | sign:9219e98346
2026-11-30 19:40 | active (active_admin:am4) | gate D6 ROW | PASS | sign:eab42bebe2
2026-11-30 19:40 | theory (theory_admin:tm5) | gate D6 R-H0a | PARTLY_ANSWERED | sign:6090d00c9d
2026-11-30 19:40 | theory (theory_admin:tm5) | gate D6 ROW | PASS | sign:2d7206d4d5
2026-11-30 19:41 | knowledge (knowledge_admin:km3) | gate D6 R-H0b | PARTLY_MEASURED | sign:622660bbcd
2026-11-30 19:41 | knowledge (knowledge_admin:km3) | gate D6 ROW | PASS | sign:2ffdcbbf54
2026-11-30 19:41 | closed (closed_admin:cm) | gate D6 R-H0c | NOT_DONE_BEFORE | sign:4f91486ac7
2026-11-30 19:41 | closed (closed_admin:cm) | gate D6 ROW | PASS | sign:1082d295a1

## Gate verdicts synced from committed SIGN lines (node/auditlog_sync.py)
2026-11-30 19:47 | active (active_admin:am4) | gate S5COMMON R-H00 | PASS | sign:0a1903f92e
2026-11-30 19:47 | active (active_admin:am4) | gate S5COMMON ROW | PASS | sign:eb01f8eb78
2026-11-30 19:47 | theory (theory_admin:tm5) | gate S5COMMON R-H0a | PARTLY_ANSWERED | sign:884b0938c9
2026-11-30 19:47 | theory (theory_admin:tm5) | gate S5COMMON ROW | PASS | sign:95a5fe3ead
2026-11-30 19:48 | knowledge (knowledge_admin:km3) | gate S5COMMON R-H0b | NOT_MEASURED | sign:a42cafadd0
2026-11-30 19:48 | knowledge (knowledge_admin:km3) | gate S5COMMON ROW | PASS | sign:a101bf8874
2026-11-30 19:48 | closed (closed_admin:cm) | gate S5COMMON R-H0c | NOT_DONE_BEFORE | sign:45e45c0a49
2026-11-30 19:48 | closed (closed_admin:cm) | gate S5COMMON ROW | PASS | sign:a1db1255de
2026-11-30 19:50 | active (active_admin:am4) | gate D6 CONSOLIDATED | ALL_FOUR_PASS | sign:044353f865
2026-11-30 19:52 | theory (theory_admin:tm5) | gate DERIV ROW | FAIL | sign:59022430b5
2026-11-30 19:55 | active (active_admin:am4) | gate DERIV CONSOLIDATED | ALL_FOUR_PASS | sign:46c5df952a
2026-11-30 19:55 | active (active_admin:am4) | gate DERIV R-H00 | PASS | sign:cd8ff1b29e
2026-11-30 19:55 | active (active_admin:am4) | gate DERIV ROW | PASS | sign:9b39c3408a
2026-11-30 19:59 | active (active_admin:am4) | gate S5COMMON CONSOLIDATED | ALL_FOUR_PASS | sign:34ee627599
2026-11-30 20:08 | theory (theory_admin:tm5) | gate S5COMMON ROW | PASS | sign:cecd75c73a

## Gate verdicts synced from committed SIGN lines (node/auditlog_sync.py)
2026-11-30 20:16 | active (active_admin:am4) | gate S5COMMON R-H00 | PASS | sign:b45a12e163
2026-11-30 20:17 | active (active_admin:am4) | gate BESTGAIN R-H00 | PASS | sign:f6bbe26ef1
2026-11-30 20:19 | code (code_auditor:cam) | gate BESTGAIN CODE | PASS | sign:3df0033272
2026-11-30 20:19 | code (code_auditor:cam) | gate S5COMMON CODE | PASS | sign:3694741e92
2026-11-30 20:20 | active (active_admin:am4) | gate P7i2 R-H00 | PASS | sign:ca25d2cec4
2026-11-30 20:20 | active (active_admin:am4) | gate P7i2 ROW | BLOCK | sign:fa9fd7079e
2026-11-30 20:21 | theory (theory_admin:tm5) | gate P7i2 R-H0a | PARTLY_ANSWERED | sign:93f148382c
2026-11-30 20:21 | theory (theory_admin:tm5) | gate P7i2 ROW | PASS | sign:32e0e4f486
2026-11-30 20:21 | knowledge (knowledge_admin:km3) | gate P7i2 R-H0b | NOT_MEASURED | sign:cda9d0a28f
2026-11-30 20:21 | knowledge (knowledge_admin:km3) | gate P7i2 ROW | PASS | sign:cbd5d772c5
2026-11-30 20:21 | closed (closed_admin:cm) | gate P7i2 R-H0c | NOT_DONE_BEFORE | sign:715da41319
2026-11-30 20:21 | closed (closed_admin:cm) | gate P7i2 ROW | PASS | sign:11cefc4708

## Gate verdicts synced from committed SIGN lines (node/auditlog_sync.py)
2026-11-30 20:23 | active (active_admin:am4) | gate P7i2 R-H00 | PASS | sign:5663b1c35d
2026-11-30 20:23 | active (active_admin:am4) | gate P7i2 ROW | BLOCK | sign:d689737886
2026-11-30 20:24 | theory (theory_admin:tm5) | gate P7i2 R-H0a | PARTLY_ANSWERED | sign:d7a1ee232a
2026-11-30 20:24 | theory (theory_admin:tm5) | gate P7i2 ROW | PASS | sign:a3b32bb00e
2026-11-30 20:25 | active (active_admin:am4) | gate P7i2 CONSOLIDATED | ALL_FOUR_PASS | sign:2b86910383
2026-11-30 20:25 | active (active_admin:am4) | gate P7i2 R-H00 | PASS | sign:dae391642d
2026-11-30 20:25 | active (active_admin:am4) | gate P7i2 ROW | PASS | sign:534e6baf59
2026-11-30 20:33 | active (active_admin:am4) | gate BESTGAIN R-H00 | PASS | sign:a9e0f0cc3d
2026-11-30 20:33 | active (active_admin:am4) | gate BESTGAIN ROW | PASS | sign:f66e48cd25
2026-11-30 20:34 | theory (theory_admin:tm5) | gate BESTGAIN R-H0a | PARTLY_ANSWERED | sign:b2bd0cfd60
2026-11-30 20:34 | theory (theory_admin:tm5) | gate BESTGAIN ROW | PASS | sign:da8825b8d9
2026-11-30 20:35 | active (active_admin:am4) | gate BESTGAIN CONSOLIDATED | ALL_FOUR_PASS | sign:57391235e1

## Gate verdicts synced from committed SIGN lines (node/auditlog_sync.py)
2026-12-01 12:36 | active (active_admin:am4) | gate BESTGAIN CONSOLIDATED | ALL_FOUR_PASS | sign:a70a7ea332
2026-12-01 12:36 | active (active_admin:am4) | gate BESTGAIN R-H00 | PASS | sign:a85b6d8ebe
2026-12-01 12:36 | active (active_admin:am4) | gate BESTGAIN ROW | PASS | sign:69bd6d3ae5
2026-12-01 12:36 | active (active_admin:am4) | gate D1 CONSOLIDATED | ALL_FOUR_PASS | sign:5dd0a6aa15
2026-12-01 12:36 | active (active_admin:am4) | gate D1 R-H00 | PASS | sign:441bcdcbdd
2026-12-01 12:36 | active (active_admin:am4) | gate D1 ROW | PASS | sign:cbe9ebfc92
2026-12-01 12:36 | active (active_admin:am4) | gate D3 CONSOLIDATED | ALL_FOUR_PASS | sign:f95fce9899
2026-12-01 12:36 | active (active_admin:am4) | gate D3 R-H00 | PASS | sign:18209082a5
2026-12-01 12:36 | active (active_admin:am4) | gate D3 ROW | PASS | sign:2121c315e7
2026-12-01 12:36 | active (active_admin:am4) | gate D4 CONSOLIDATED | ALL_FOUR_PASS | sign:3fdc32d096
2026-12-01 12:36 | active (active_admin:am4) | gate D4 ROW | PASS | sign:ca4667c512
2026-12-01 12:36 | active (active_admin:am4) | gate DERIV CONSOLIDATED | ALL_FOUR_PASS | sign:cc870d732f
2026-12-01 12:36 | active (active_admin:am4) | gate DERIV R-H00 | PASS | sign:9834e412d8
2026-12-01 12:36 | active (active_admin:am4) | gate DERIV ROW | PASS | sign:a7fd1ffb36
2026-12-01 12:36 | active (active_admin:am4) | gate P7i2 CONSOLIDATED | ALL_FOUR_PASS | sign:e5bd097227
2026-12-01 12:36 | active (active_admin:am4) | gate P7i2 ROW | PASS | sign:b0e68d52fd
2026-12-01 12:48 | theory (theory_admin:tm5) | gate D1 R-H0a | PARTLY_ANSWERED | sign:964f687403
2026-12-01 12:48 | theory (theory_admin:tm5) | gate D1 ROW | PASS | sign:d159d382b0

## Gate verdicts synced from committed SIGN lines (node/auditlog_sync.py)
2026-12-01 12:50 | active (active_admin:am4) | gate D1 R-H00 | PASS | sign:0d7879e1f3
2026-12-01 12:50 | active (active_admin:am4) | gate D1 ROW | PASS | sign:22426ae885
2026-12-01 12:50 | active (active_admin:am4) | gate P7i2 R-H00 | PASS | sign:ff4a9b856c
2026-12-01 12:55 | active (active_admin:am4) | gate S5COMMON CONSOLIDATED | ALL_FOUR_PASS | sign:7095f44ebf
2026-12-01 12:55 | active (active_admin:am4) | gate S5COMMON R-H00 | PASS | sign:39b230ae06
2026-12-01 12:55 | active (active_admin:am4) | gate S5COMMON ROW | PASS | sign:b4e887807e
2026-12-01 12:55 | code (code_auditor:cam) | gate Tb CODE | PASS | sign:af6039a6dd
2026-12-01 12:56 | code (code_auditor:cam) | gate P7i2 CODE | PASS | sign:b65aea9e1d
2026-12-01 12:57 | theory (theory_admin:tm5) | gate BGPRIOR R-H0a | PARTLY_ANSWERED | sign:883d6af979
2026-12-01 12:57 | theory (theory_admin:tm5) | gate BGPRIOR ROW | FAIL | sign:8248af3058
2026-12-01 13:06 | theory (theory_admin:tm5) | gate BGPRIOR R-H0a | PARTLY_ANSWERED | sign:d196e29f42
2026-12-01 13:06 | theory (theory_admin:tm5) | gate BGPRIOR ROW | FAIL | sign:5029b29f6b

## Gate verdicts synced from committed SIGN lines (node/auditlog_sync.py)
2026-12-01 13:13 | theory (theory_admin:tm5) | gate BGPRIOR R-H0a | PARTLY_ANSWERED | sign:3d6842093c
2026-12-01 13:13 | theory (theory_admin:tm5) | gate BGPRIOR ROW | FAIL | sign:be9fb766c5
2026-12-01 13:15 | theory (theory_admin:tm5) | gate D4 ROW | FAIL | sign:7b789817fd
2026-12-01 13:17 | theory (theory_admin:tm5) | gate BGKSTEP R-H0a | PARTLY_ANSWERED | sign:c84176e3a0
2026-12-01 13:17 | theory (theory_admin:tm5) | gate BGKSTEP ROW | FAIL | sign:805ad0c42b

## Gate verdicts synced from committed SIGN lines (node/auditlog_sync.py)
2026-12-14 01:35 | knowledge (knowledge_admin:k5) | gate OH1v4MSE ROW | PASS | sign:e2dc7cf9a7
2026-12-14 01:35 | knowledge (knowledge_admin:km) | gate Tb ROW | PASS | sign:2c42ed7617
2026-12-14 01:37 | theory (theory_admin:tm5) | gate Tb R-H0a | NOT_ANSWERED | sign:96a4470c08
2026-12-14 01:37 | theory (theory_admin:tm5) | gate Tb ROW | PASS | sign:30da685fc0
2026-12-14 01:41 | code (code_auditor:cam) | gate OH1v4MSE CODE | PASS | sign:2a3a421f3c
2026-12-14 01:41 | code (code_auditor:cam) | gate Tb CODE | PASS | sign:71b2a89d2a
