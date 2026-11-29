# Knowledge admin gate: P3, derive the memory estimator (`held/active_admin/proposals/P3_theory_memory_estimator.md`, rev 1), 2026-11-29
Calibration: PASS this session. Number and quote checks were done by a knowledge sub-auditor (part-audit). I re-read every cited line I rely on: ON_HOLD lines 89–91, DESIGN.md line 17, F5, and the χ ranges in `bso_OH1_v3_ce/ce_s{5,6,7}_a1.json`.

**R-H0b: partly measured.** F5 measures the pooled per-tensor gain along SOAP (one seed, untuned rates). The per-direction distribution of χ, and any estimator's bias, are not measured. The task itself is a derivation (theory admin's item).
QUOTE FILE: knowledge/soap/FACTS.md
QUOTE: "- **CE, rate 0.02:** 0.046–0.224."

**Checked:**
- F5 matches (CE 0.046–0.224, MSE 0.077–0.681).
- The OH1-r3 step-1 miss +0.16 matches `held/theory_admin3/oh1r3_miss.md` (1.337 predicted, 1.4971 measured, seed 5, arm 1).
- The DESIGN quote is verbatim (DESIGN.md:17).
- "DESIGN §0 item 3" is right: the item sits under "## 0. Verdict".
- Step-1 provenance: clean tree (HEAD 94f1d63) and PROVENANCE UNCHANGED for arms 1, 2, 7 and 8. There is no `REPRO OK` line; the cited check_repro log shows 1.3642.

**Row items:**
- **R-H2: N/A.** No R estimate is used.
- **R-H11 PASS.** F5 and P2 are labelled preliminary.
- **R-H12: fixes 1–4 required.**
- **R-H14 PASS.** OH3 and OH5 are not moved.
- **R-S1 PASS.**
- **R-S2:** see fix 2.

**Required fixes:**
1. **The χ range is too narrow.** QUOTE: "mean χ 0.44–0.49". That is the note's seed-5 table. The full `res[0].diag[].chi` of arm 1 runs 0.412–0.491 (seed 5), 0.448–0.584 (seed 6) and 0.420–0.489 (seed 7). Fix: "0.41–0.58 across seeds (arm 1, `bso_OH1_v3_ce`)". The "bias about 0.45" precision statement should then say "about 0.4–0.6".
2. **The OH5 quote is not verbatim.** QUOTE: "a theory-backed account of why it helps (charter stage 3) first". ON_HOLD line 89 says "no theory-backed account of why it helps", and line 91 says "**What would settle it:** that account first (charter stage 3), then published SOAP at 3 seeds." Quote the two lines separately. Also note that CAL6 (ON_HOLD line 163) disputes this wording.
3. **Cite the P2 result as F20.** QUOTE: "P2 result `bso_A1s3_r1/combined.json` (1 seed, 2 states, CE; preliminary; not yet through the knowledge admin)". It is now merged as F20; cite [F20].
4. **The OH1-r3 step-1 result is our design.** It belongs in `active/inbox/` as an active fact, and P3 should cite it there (labelled unaudited), not as a run directory only.

Note for the main agent: the other contracts that cite "DESIGN §1 item 3" (OH1-r3's constants label) should say §0 item 3.

R-H0b: PARTLY_MEASURED
ROW: PASS
