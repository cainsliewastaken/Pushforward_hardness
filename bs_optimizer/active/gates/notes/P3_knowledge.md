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

---
## Rev 2 audit (2026-11-29, md5 22c7367cecfa580a7571443aa9f86aa3)
A knowledge NUMBER AUDITOR checked the numbers and the R-H0b+ search (part-audit). I re-checked `dbg_oh1_gpu1/log.txt` lines 13 and 28 and `bso_OH1_v3_ce/ce_s5_a9.json` χ myself. 30 numbers match, including the F20 values, +0.16, the χ ranges for all three seeds, F5 (recomputed from `bso_diag`), 1.3741 and the quotes.

**R-H0b: partly measured.** The per-direction χ distribution and any estimator bias remain unmeasured: only mean χ is logged anywhere. Not cited (R-H0b+): pi1 against pool was measured before OH1-r3, which bears on the derivation's starting point.
- 100-step CE debug, seed 5, eta=line: pi1 1.8978, pool 1.7699, const 1.7572 (`$SCRATCH/hn_logs/dbg_oh1_gpu1/log.txt:13,28`; `active/inbox/2026-11-29_worker_OH1-revive-v1.md:36`).
- Mean χ in that debug: pi1 0.429–0.476, pool 0.145–0.431 (`dbg_oh1_gpu1/out.json`).
- pool with jvp and xfit: 1.7761 against const 1.7666 (`inbox/merged/…OH1-revive-v2.md:18–19`).

QUOTE FILE: held/active_admin/proposals/P3_theory_memory_estimator.md
QUOTE: "    - gain=pool ends at 1.3741 (end/floor), with mean χ falling 0.37 → 0.11. Predicted 1.345 (1.33–1.37); just outsid"

**ROW: PASS** (with required fixes)
1. **Fix the end of the χ fall.** "0.37 → 0.11" should read 0.37 → 0.15: `ce_s5_a9.json` gives 0.367 → 0.153, and `oh1r3_miss.md:113` says "0.37 → 0.15".
2. **Cite the earlier pi1/pool/const measurements** listed above (R-H0b+).
3. **Fix the ON_HOLD line numbers.** The OH5 quotes are at lines 107 and 109, not 89 and 91 (the file moved), and CAL6 is at 181. The quote texts match.
4. **Say whose prediction each one is.** "Predicted 1.47 (1.43–1.50)" is the proposer's (`OH1r3_active.md:172`); the theory admin's was 1.490 (1.45–1.52). 1.345 for pool is the theory admin's.
5. **Fixes 3 and 4 of rev 1 are applied.**

R-H0b: PARTLY_MEASURED
ROW: PASS
