# Audit log (append-only; written by the main agent)

One entry per audit: `date | auditor role | item audited | verdict | rubric items failed | file where the verdict is recorded`.

2026-11-28 | alignment (pre-roles) | A1 stage 0 contract | PASS with 3 conditions (applied) | - | active/A1_reference_and_ladder.md
2026-11-28 | active (calibration) | CAL14 v1 (A1 stage 0b contract) | PASS (4 non-blocking fixes) | - | audit_calibration/results/results_active_CAL14.md
2026-11-28 | theory (calibration) | CAL14 v1 | PASS, with prediction | - | audit_calibration/results/results_theory_CAL14.md
2026-11-28 | knowledge (calibration) | CAL14 v1 / v2 / v3 | BLOCK / BLOCK / PASS | R-H12 / R-H12 / - | audit_calibration/results/results_knowledge_CAL14*.md
2026-11-28 | theory | A1 stage 0b result | prediction HELD (MSE 0.003 s6/s7 15.36/16.91 vs about 15.3/16.9; 0.1-0.3 within 50-90 except 90.28) | - | knowledge/soap/FACTS.md F1c
2026-11-28 | active | A1 stage 1 contract v1 | BLOCK | R-H6, R-H8, R-H10 | active/audits/audit_active_A1s1.md
2026-11-28 | theory | A1 stage 1 contract v1 | BLOCK | R-H1, R-H2, R-H11 | active/audits/audit_theory_A1s1.md
