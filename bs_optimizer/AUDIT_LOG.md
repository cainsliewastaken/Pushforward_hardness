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
