# Tb.u7 audit, active role (job 20261214-035545_Tb.u7_audit_4ce3)

Contract: theory/inbox/Tb.u7.md, md5 42454745a4f2122e33b35fb6cc7a7a0d. VERDICT: BLOCK (one one-line fix).

Checks run (CPU, read only):
- Recomputed item 2 from `$SCRATCH/hn_logs/bso_diag/mse-soap-0.01.json` (md5 e73ed5be): all six rows, the capped flags, and s_best == grid top at every row from step 5 to 125 match; frac at steps 25-105 is 1.98 to 51.96. Grid top at bench/diag.py:113; no `hit` field in the saved rows.
- Items 3-5 arithmetic: 0.4808*0.75 = 0.361, 0.5014/6 = 0.084, ratios 3.85-4.5, divisions by 1.5 give 0.93 / 1.09 / 0.52. Muon values match DF71.
- Read F2, F3, F16, DF71, records/facts/tb_mse.json difference 6, closed/INDEX.md row A3, THEORY.md 157 / 665 / level line.

Items:
- R-H00 PASS: decision (measurement, design change, or none), precision and effort stated; result "none", cost seconds, for a recorded difference (tb_mse.json difference 6).
- R-H0a PASS: scale and split are theory (Theorem 2.4, Proposition 5.12b); the level is stated as not derived. R-H0b PASS: F3, DF71 cited. R-H0c PASS: A3 cited, closed without its line-optimum test.
- R-H0p PASS: the linearised grid cap is called a truncation, not R; no several-step or end-loss claim; no ranking.
- R-H5 PASS: not a repeat of Tb.u5 (that is CE). R-H6 N/A (no design). R-H8 N/A, R-H10 N/A, R-H13 N/A (no run). R-H14 PASS: first contract for this difference. R-S3 PASS.
- R-H12 / record accuracy FAIL: the "Done means" section, second sentence. It says active/inbox/2026-11-30_A1-T-rootlin-rev2_T-a.md L3 "quotes the same 2-60" and asks knowledge to flag it. That line's "2-60x beyond the linearised one (F2)" is F2's distance past the linearised edge (edge_lin 59.6 at step 25, 2.12 at step 105), a measured quantity that does not depend on any line optimum. Only F3's reading of it as "longer than its line optimum" is unsupported. Acting on the sentence would mark a correct number as not measured.

Required fix (must):
1. Delete the sentence about A1-T-rootlin T-a L3, or replace it with: that line cites F2's edge multiple and stands.

Not must:
2. "theory/THEORY.md:874" / "L874" is the "Applications of the explicit best step" line; the level line is 875 at the draft commit 20b55a3 and 879 now.
3. At the merge, the knowledge/SUMMARY.md bullet on SOAP against Muon keeps the two levels of eta-dagger/eta0 named as open; this note explains the sign only.

## Quotes for the findings (appended)

QUOTE: bs_optimizer/theory/inbox/Tb.u7.md | `active/inbox/2026-11-30_A1-T-rootlin-rev2_T-a.md` L3 quotes the same 2–60; knowledge to flag it there.
QUOTE: bs_optimizer/active/inbox/2026-11-30_A1-T-rootlin-rev2_T-a.md | and 2–60× beyond the linearised one (F2), yet the loss falls.
