## Audit of theory/inbox/RUN.u4.md (md5 6503f05b7393a94176ffe8ff78c4ac7c), closed, 2026-12-14, job HEAD d836e83, job 20261214-050742_RUN.u4_audit_33a8

VERDICT: BLOCK.

RULINGS:
- BEST_STEP §8 non-result: "Anything about more than one step or about the final loss." Obeyed: the end-loss part stays fact-based and requested (contract lines 42, 50); no theory claim on the 600-step loss.

R-H0c PASS (first). Not tried, closed or held: closed/INDEX.md has no line on Muon's auxiliary rate or on lr_M by aux. The note declares itself a repeat of R8 and R11 (contract lines 12, 56), already deferred by Tb.u4 with triggers T1-T3 (theory/inbox/Tb.u4.md, DF76); it opens nothing, so nothing is redone. No active/ task duplicated (Tb.u6 reads a one-step sign over batches, not the end loss). No asset is remade: MF3's cells are read.

R-H0p PASS: no theory object is a design choice, no reference is a bar, nothing beyond one step is called theory.
R-H9 PASS: nothing moves to closed/; R8's end-loss part and R11 stay requested, not answered (line 50).
R-H14 PASS: no new attempt and no move of an item.
R-H5 PASS: repeat declared; Lookups present.
R-H3 N/A. R-H4 N/A: no new comparison arm. R-H11 PASS: MF3 is 3 seeds; DF70 is labelled 1 seed, preliminary (line 41).

R-H1 FAIL: the compared object is not what line 36 says. I on lines 31-36 is computed only for a1 = 2 a0, but the text says "The interaction is resolved on both losses and has opposite signs." Recomputed from MF3.md lines 10-15, seeds 5, 6, 7, same formula (line 32):
- a1 = 2 a0: CE -0.0203 (se 0.0026); MSE +5.65 (se 0.17). Matches lines 34-35.
- a1 = a0/2: CE +0.0190, +0.0078, +0.0136, mean +0.0135 (se 0.0032); MSE +0.4955, +0.6377, +0.6322, mean +0.589 (se 0.047).
So the signs are opposite only for doubling the aux rate. For halving it they are the same (both positive), and on CE the interaction changes sign between the two sides. Line 53 hands the one-sided values to knowledge, where they would be read as the interaction's sign.

Matching: the premise table (lines 24-27) against MF3, and the line 29 ratios. The decision (no new test) does not depend on the finding and holds.

Required fix:
1. Lines 36 and 53: give both sides (the a1 = a0/2 values above beside the doubled-side rows) and name the side wherever a sign is stated.

Non-blocking (wording):
- Line 47: BENCH2 has had a run since the note's HEAD (b2_pin, a repro pin step, not Muon tuning), so T3 is still not met; the reason to give is that no per-problem Muon tuning on BENCH2 has run.
- T1-T3 are recorded in theory/inbox/Tb.u4.md and DF76; unchanged here.

QUOTE: bs_optimizer/theory/inbox/RUN.u4.md | The interaction is resolved on both losses and has opposite signs.
