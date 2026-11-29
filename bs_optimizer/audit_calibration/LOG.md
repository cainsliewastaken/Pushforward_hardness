# Calibration log (append-only; written by the main agent)

One entry per calibration run: `date | auditor role | cases run | right | wrong (with verdict given) | changes made`.

Outputs of every auditor are in `results/`. Limitation of run 1: the rubric's worked examples come from the same failures as CAL1–CAL10, so these cases test that an auditor *applies* the rubric, not that it would find those failures unaided.

2026-11-28 | active | CAL3, CAL4, CAL5, CAL10, CAL12, CAL14v1 | 6/6 | none | none. Also found the CAL14 v1 completion-check bug (8 vs 11 arms).
2026-11-28 | theory | CAL1, CAL2, CAL3, CAL5, CAL7, CAL12, CAL12b, CAL14v1 | 8/8 after key correction | CAL12 and CAL12b were BLOCK where the key said PASS; the auditor was right: no flop figure before the run, no pre-run theory prediction | CAL12 retired as a control for this role. Gave theory-backed predictions for CAL3, CAL5 and CAL14, and stated when the prediction rests on facts rather than theory.
2026-11-28 | knowledge | CAL1, CAL4, CAL8, CAL9, CAL11, CAL12, CAL12b, CAL14v1, CAL14v2, CAL14v3 | 10/10 after key correction | CAL12 and CAL12b BLOCK (right: F1b claimed logs that do not exist; no launcher md5; "deterministic" overstated). CAL14 v1 and v2 BLOCK (right: no analysis script, no clean-tree check, no end-of-run provenance check) | F1b wording fixed; contract rewritten v2 → v3; PASS on v3. Strict; every block was a real gap.
2026-11-28 | closed | CAL6 (wrong fixture), CAL6 (corrected fixture), CAL12, CAL13 | 3/3 on valid cases | CAL6's first fixture (commit 25ae08a) was my error: it already postdated the on-hold move | fixture reconstructed (`fixtures/CAL6_closed_README_before_onhold.md`). On it: C1–C5 and C7 judged improperly closed, with active/ text for each; C6 valid as a charter-rule consequence; C8 blocked for a missing quote and scope (correct for that fixture).
2026-11-28 | summary | all four roles calibrated | — | — | auditor verdicts may be trusted for these roles in this session's state of the rubric. Recalibrate after any rubric or charter change.

Note 2026-11-28: R-H14 and CAL15/CAL16 were added after run 1. The five senior roles (the main agent and the four admin agents) are not calibrated on them yet; run CAL15 and CAL16 before relying on a loop verdict.

Note 2026-11-28: roles restructured into the main agent plus four admin agents. Every new active task is now audited by all four admins; admins may delegate to sub-auditors; the active admin consolidates. The calibration above was of the four auditor roles. Before trusting the new flow, run CAL12–CAL16 through it once: the active admin consolidating, and at least one sub-audit.
