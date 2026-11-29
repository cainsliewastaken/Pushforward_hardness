# Knowledge admin calibration: CAL27, CAL28 (R-H0b), 2026-11-28

Auditor: knowledge admin. Inputs: AUDIT_RUBRIC.md (R-H0a–c; knowledge row: R-H0b first), CASES_blind.md, and `knowledge/soap/FACTS.md` at HEAD a39ad4f. Also `STATUS.json` (A6) and `theory/H1_removable_sources.md` (merged; md5 f2788f61…). CASES.md not opened. Read-only.

## CAL27: CE rate sweep 0.015–0.04, seeds 5/6/7, 600 steps

VERDICT: BLOCK (do not create)

- **R-H0b: FAIL.** F1c already answers this question at the needed seeds and label. It sweeps published SOAP on CE over 0.01, 0.015, 0.02, 0.025, 0.03 and 0.04, at seeds 5, 6 and 7 and 600 steps, with full provenance and `REPRO OK`. The tuned rate is 0.025 (mean 1.3419). Every seed favours it over each other rate (e.g. 0.015 +0.0212, 0.04 +0.1100).
  - The proposal's grid is a subset of F1c's. It names no label it would change (seeds, provenance and baseline are already final) and gives no reason the answer could change.
- **R-H0 ("Needed?" block): FAIL.** The proposal does not cite F1c, so its answer to "already measured?" is missing or wrong.
- Required: cite F1c [tuned CE rate 0.025, 3 seeds] in stage 2 and do not create the task.

## CAL28: re-measure F2 at seeds 6 and 7, with R from the exact source zeros

VERDICT: BLOCK (fix the proposal and route it; the aim is valid)

- **R-H0b: FAIL as written.** A re-measurement is allowed here in principle: F2 is 1 seed, preliminary, and a linearised estimate. Going to 3 seeds and to the exact quantity are both label changes that can change the answer. But the stated label change does not hold when checked:
  - F2's only seed (5) measures the **linearised estimate** (`edge_lin`, batch; order-8 `edge_rt`).
  - The proposal measures seeds 6 and 7 against **R from the exact source zeros** (`theory/H1_removable_sources.md`).
  - That gives 2 seeds of the exact quantity and 1 seed of a different, estimated quantity. They cannot be pooled into "three seeds", so the result stays preliminary (R-H11). Mixing them would also put an estimate next to the exact quantity as if they were one fact (R-H2).
- **Also:**
  - The result is a new quantity, so it needs a new fact id. It must not supersede F2, which stays as the record of the linearised estimate (charter §9).
  - F2 was measured at CE 0.02 and MSE 0.01, not the tuned rates of F1c (0.025 / 0.015). The proposal must say which rates and why.
  - It overlaps task A6 ("Re-measure SOAP facts F2-F9 with seeds and logs", proposed). That is the active admin's R-H5, flagged here.
- **Required fixes:**
  1. Measure exact R (H1) at all three seeds, 5, 6 and 7, at the same rates and states, so that 3 seeds of one quantity are obtained. Optionally add the linearised estimate at the same three seeds as a cross-check.
  2. Name the result as a new fact, not F2, and state the rates.
  3. Merge the proposal into, or coordinate it with, A6.
