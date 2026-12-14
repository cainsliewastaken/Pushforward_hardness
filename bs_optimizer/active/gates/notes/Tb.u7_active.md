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

## Re-audit of the revision (job 20261214-040734_Tb.u7_audit_953c, HEAD 56bc440)

Contract: theory/inbox/Tb.u7.md, md5 c24b9e8be489991665cf0e201790b1c6 (md5sum checked). VERDICT: PASS.

Earlier musts:
- active.1 / closed.1 / knowledge.1 (the A1-T-rootlin T-a line): fixed at "Done means"; the note now says that line cites F2's multiple of the linearised edge and stands. Read the line: it does.
- knowledge.2 (q1.r1.m1 not cited): fixed. The section on F3's early line cites q1.r1.m1, its planned run and the knowledge role's OWED relabel (q1.r1.m1_knowledge.md L35, which names F3 and AF1); Lookups names the contract. No bso_q1m1 folder and no done.txt line, so "not run" holds at this HEAD.

Checks run again (CPU, read only):
- Item 2 table, the capped flags, and s_best == grid top at steps 5-125 recomputed from mse-soap-0.01.json (md5 e73ed5be): match. frac at steps 25-105 is 1.98-51.96; s = 1 is in the grid only when the top exceeds 1 (bench/diag.py appends it), as the note says.
- Items 3-5 arithmetic: 0.361, 0.084, ratios 3.9-4.5 at steps 145-165 and 2.2 at 185; schedule factors within 0.03 of Muon's 0.75.
- THEORY.md 157, 665, 879, F3 L6, DF71 L34, closed/INDEX.md L24 (A3) are the cited statements.

Items: R-H00, R-H0a-c, R-H5, R-H14, R-S3 PASS as in the first pass; R-H12 (record accuracy) now PASS. R-H6, R-H8, R-H10, R-H13 N/A (no design, no run). Result "none" (no measurement, no design change) stands, with triggers T1 and T2.

For the merge (not must):
- knowledge/SUMMARY.md's bullet on SOAP against Muon should keep the two levels of eta-dagger/eta0 named as open; this note explains the sign only.
- State 500 (Muon, level 0.084) against SOAP's step 505 (level 0.15) is a near-matched schedule pair already in items 2-3; item 4 does not spell it out.
