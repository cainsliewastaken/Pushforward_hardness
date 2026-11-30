# active/inbox INDEX (SWARM_SETUP §0c)
2026-11-30, HEAD 6c9645c, written by active_admin:am (fork). It covers every file in `active/inbox/` at the time of writing: 23 contracts/errata, README.md and INDEX.md (25 files; fix 2 of `gates/notes/HOUSEKEEPING_active.md`). The coordinator counted 26 before the two merges: the two merged files left for `merged/`, and README.md and this INDEX are included here. Pinned files (`python3 bs_optimizer/node/debt_check.py`: "pinned by the gate or bench, do not move") are never moved or edited. Statuses are taken from the direction files, the gate notes and STATUS.json at HEAD. This index is unaudited, pending a delta audit by a separate active-admin instance.
RULES_AT: 1919c28 HEAD: 6c9645c FRAME_DIFF: read

file | task | version (md5) | status | cited by
---|---|---|---|---
2026-11-28_2100_worker_A1-T-asym-contract-v2.md | A1-T-asym | v2 (083137d6) | superseded by `merged/2026-11-28_2300_worker_A1-T-asym-contract-v3.md`; task closed (C9). PINNED | A1-T-asym.md; bench/a1tasym_check.py, run_a1tasym_check.sh; audits/backlog_fix_active2.md; theory/inbox/merged (asym derivation)
2026-11-28_2200_worker_A1-stage1a-contract-v5.md | A1 stage 1a | v5 (e611a047) | signed (four-admin audit), ran; stage 1a done (F10–F13). PINNED | A1_reference_and_ladder.md; bench/a1s1a.py, run_a1s1a.sh; knowledge/RUNS.md
2026-11-28_2430_worker_A1-stage1b-contract-v3.md | A1 stage 1b (exact edge) | v3 (75be2b1b) | superseded by v3.1; signed (s1b_v3_consolidated) but stopped by the owner, never ran (closed C10). PINNED | A1_reference_and_ladder.md; bench/a1s1b.py, run_a1s1b.sh, srcR.py; closed/README.md; audits/s1b_v3_*
2026-11-28_2430_worker_A1-stage1b-predictions-v3.md | A1 stage 1b (exact edge) | predictions v3 (c24a8928) | frozen; never scored (contract never ran; closed C10). PINNED | A1_reference_and_ladder.md; bench/run_a1s1b.sh; stage 1b contracts v3, v3.1
2026-11-28_2500_worker_A1-stage1b-contract-v3.1.md | A1 stage 1b (exact edge) | v3.1 (0c0e379d) | stopped by the owner, never ran (closed C10). PINNED | A1_reference_and_ladder.md; bench/run_a1s1b.sh; closed/README.md; audits/s1b_code_*
2026-11-29_1400_main_A1-stage2-ladder-contract-v4.md | A1 stage 2 ladder | v4 delta (8faab252) | ran reference-free (F19, stop rule not met); code+contract audit FAIL on file (A1 L198). PINNED | CHARTER.md (owner option 2); A1_reference_and_ladder.md; bench/run_a1s2_ladder.sh; knowledge/RUNS.md, soap/FACTS.md
2026-11-29_1434_active-admin_P1-mse-scale-vs-cap.md | P1 | rev 6.1/6.2 (80e0284b) | blocked (P1_active.md re-check); superseded by `2026-11-30_P1-cheap-R-rev12.2.md`; never ran. PINNED | gates/notes/P1_code.md; knowledge/RUNS.md; inbox/README.md
2026-11-29_1434_active-admin_P2-stage3-decomposition.md | P2 = A1 stage 3 | (d40099b3) | signed ALL_FOUR_PASS; ran (F20). PINNED | A1_reference_and_ladder.md; gates/notes/P2_closed.md, P2_code.md; bench/a1s3_split.py, run_a1s3.sh; knowledge/soap/FACTS.md
2026-11-29_1800_worker_A5-contract-v2.md | A5 | v2 (d0b5dc59) | ran, done (stages 1–2; F16, F17); no delta audit on file (A5 status line). PINNED | A5_soap_late_steps_short.md; bench/a5_line.py, a5_tail.py, run_a5_*.sh; audits/a5_code_*
2026-11-29_1900_main_A1-stage1b-reduced-contract-v3.md | A1 stage 1b (reduced) | v3 (5ba97a39; the run pinned f69c1ec1…) | ran, INCONCLUSIVE (F18). PINNED | A1_reference_and_ladder.md; bench/a1s1b_red.py, run_a1s1b_red.sh; knowledge/soap/FACTS.md; audits/check_*
2026-11-29_1900_main_A1-stage2-ladder-contract-v3.md | A1 stage 2 ladder | v3 (63b78d84) | superseded by v4 (`2026-11-29_1400_main_A1-stage2-ladder-contract-v4.md`); its run bso_A1s2_full_r4 aborted. PINNED | A1_reference_and_ladder.md; bench/a1s2_ladder.py; ladder v4; audits/check_*
2026-11-29_worker_A2-contract-v3.md | A2 | v3 (c6ad8864) | ran, done (F14, F15); "contract v3 has no audit on file" (STATUS.json A2). PINNED | A2_explain_mse_instability.md; bench/a2_steps.py, run_a2_steps.sh; knowledge/soap/FACTS.md
2026-11-29_worker_A3-contract-v2.md | A3 | v2 (202eb6a8) | ran, done (AF3, AF4); no delta audit on file (A3 L35). PINNED | A3_adam_vs_soap.md; bench/sweepA3.sh; knowledge/RUNS.md; audits/a3_code_knowledge.md
2026-11-29_worker_OH1-r3-contract-rev6.md | OH1 (r3) | rev 6.4 on disk (f0da5b78); step 1 pinned rev 6.3.1 (4de83f9c) | signed ALL_FOUR_PASS on 4de83f9c, code audit later FAIL; step 1 and diagnostics ran; superseded by OH1 v4 rev 3.1. PINNED | gates/notes/OH1r3_{active,closed,code}.md; bench/run_oh1.sh
2026-11-29_worker_OH1-revive-v1.md | OH1 (v1) | v1 (7996e623) | superseded by v2 (`merged/…_worker_OH1-revive-v2.md`); ungated; no output beyond a debug run. PINNED | ON_HOLD_2026-11-28.md; bench/run_oh1.sh; gates/notes/P1_knowledge.md, P3_knowledge.md
2026-11-30_main_G1-gate-install-rev1.1.md | G1 (gate v5 install) | rev 1.1 (fbde407a) | signed ALL_FOUR_PASS; gate installed. PINNED | gates/notes/G1_active.md, G1_code.md
2026-11-30_OH1-v4-ERRATA.md | OH1 v4 | errata to rev 3.1 (06bea403) | errata for the next revision (not a contract). PINNED | gates/notes/OH1v4_code.md; bench/oh1.py
2026-11-30_OH1v4-MSE-rev2.md | OH1v4_MSE | rev 2 (fa272f21) | signed ALL_FOUR_PASS; code staged at held/OH1v4MSE/code, not installed; not run. PINNED | gates/notes/OH1v4MSE_active.md, OH1v4MSE_code.md
2026-11-30_OH1-v4-rev3.1.md | OH1 v4 | rev 3.1 (8a2fa97a) | signed ALL_FOUR_PASS; CE arm set complete (7 design runs + smoke, T6, T3c), all scored and in RUNS.md; T3c ran out of contract order (ON_HOLD OH1 status). PINNED | gates/notes/OH1v4_{active,code,theory}.md; bench/oh1.py, oh1v4_summary.py, run_oh1.sh
2026-11-30_P1-cheap-R-rev12.2.md | P1 | rev 12.2 (294b7e53) | signed ALL_FOUR_PASS; ran (P1_rough; F21). PINNED | gates/notes/P1_active.md, P1_code.md; bench/p1_rough.py, run_p1.sh; knowledge/soap/FACTS.md
2026-11-30_P6-muon-rev6.1.md | P6 | rev 6.1 (eb7b0b3a) | signed ALL_FOUR_PASS; ran (MF1); its successor rev 7 (held copy `held/active_admin/proposals/P6_muon_rev7.md`, 0b27731e) is BLOCKED (fix list at the end of gates/notes/P6_active.md). PINNED | gates/notes/P6_{active,closed,code}.md; bench/bso.py, muon_replay.py, sweepM.sh, sweepM_summary.py; knowledge/muon/FACTS.md
2026-11-30_P7-ERRATA.md | P7 | errata to rev 3 (d9429249) | errata for the next revision (not a contract). PINNED | gates/notes/P7_code.md; bench/a1late.py, run_a1late.sh
2026-11-30_P7-late-phase-rev3.md | P7 (P4 merged in) | rev 3 (ecec34f6) | signed ALL_FOUR_PASS; items 1 and 3 ran and are scored; item 2 ended exit 0 at 12:53:56 (node/done.txt), RUNS.md row committed (b8ea95f) and SCORED missed (71664c4). PINNED | gates/notes/P7_{active,code}.md; bench/a1late.py, run_a1late.sh
README.md | — | — | inbox rules and the list of merged-but-pinned files (2026-11-29) | —
INDEX.md | — | — | this index | —

## Merged and moved on 2026-11-30 (am fork)
- `merged/2026-11-29_1633_closed-admin4_onhold-relabels.md`: merged into `ON_HOLD_2026-11-28.md` (relabels R2–R9).
- `merged/2026-11-29_active-admin_P3-memory-estimator-rev2.2.md`: merged into `ON_HOLD_2026-11-28.md#p3` (P3, done; theory/MEMORY_GAIN.md). `theory/MEMORY_GAIN.md` L3 still cites the old inbox path; that file belongs to the theory admin.

## Directions without a direction file in active/ (status recorded here and in the gate notes only)
- **P6** (Muon reference): rev 7 BLOCKED, CONSOLIDATED by am (`gates/notes/P6_active.md`, fix list at the end; commit 9edf8a9). The next step is a worker revision answering the 9 fixes.
- **P7** (late phase, P4 merged): items 1 and 3 scored (`gates/notes/P7_theory.md`: SCORED p7_item1, p7_item3 and their sub-labels; RUNS.md rows). Item 2 ended exit 0 at 12:53:56; its RUNS.md row is committed (b8ea95f, RUNS.md L382) and its SCORED line is in (71664c4, `P7_theory.md` L245: missed, (o) interior late, cause (1) not excluded: CG stand-in; L = 10 late on the contract's rule); p7_item2_smoke is scored. (fix 3 of `gates/notes/HOUSEKEEPING_active.md`)
- **G1**, **OH1v4_MSE**: see the rows above.
- Proposal: open a direction file for P6 and P7 (and later the MSE leg) so their status no longer lives only in gate notes.
