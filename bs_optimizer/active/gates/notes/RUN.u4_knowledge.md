## Audit of theory/inbox/RUN.u4.md, knowledge, 2026-12-14, job 20261214-050742_RUN.u4_audit_3e20

contract_md5: 6503f05b7393a94176ffe8ff78c4ac7c

VERDICT: BLOCK

RULINGS: "Anything about more than one step or about the final loss." (§8): obeyed. The end losses are read as measurements, no cause is claimed, Muon is a reference point, no ranking. R-H0p PASS on the knowledge side: no theory object is made an option, T1-T3 are read from records only.

R-H0b FAIL, PARTLY_MEASURED (first item). INDEX.md and ASSETS.md read; MF1, MF3, DF70, DF71, DF76, the Tb.u4 record, R8 and R11 opened. Measured: the end losses against both rates (MF3, MF1), the one-step parts at the tuned pair on CE (DF70, 1 seed) and MSE (DF71, 1 seed). The cause is recorded open (DF76). Nothing answers it, nothing new is run or made, the MF3 cells are reused. "No new test" holds.
The failure is in what is stated as measured. L31-L36 reads the interaction at a1 = 2 a0 only and then says it "has opposite signs". The same MF3 tables hold a1 = a0/2 (CE table C aux 0.08 with table A; MSE table C aux 0.04 with table A), so the L32 formula gives, recomputed here:
- CE, a1 = 0.08: I = +0.0190, +0.0078, +0.0136; mean +0.0135 (se 0.0032).
- MSE, a1 = 0.04: I = +0.496, +0.638, +0.632; mean +0.589 (se 0.047).
Both are positive. So the opposite signs hold for doubling the aux rate only, and on CE the interaction changes sign between the two sides. L53 hands only the doubled-side values to knowledge.
Recomputed and matching: the premise table L22-L27, the ratios L29, both doubled-side rows L33-L34 with their SEs.

R-H0b+ N/A: nothing is estimated by a design.
R-H2 N/A: no estimate of R is used.
R-H11 PASS: 3 seeds for MF3; DF70/DF71 labelled 1 seed, preliminary (L41).
R-H12 PASS: the numbers are MF3 cells, run folders named at L56; the fact carries the commits (see W2).
R-H14 PASS: a recorded repeat of R8/R11, no new attempt.
R-H15 PASS: both differences are bullets of knowledge/SUMMARY.md ending REQUESTED (R8, R11); none is opened or removed.
R-S1 PASS. R-S2 reported: the same point as R-H0b.
Triggers: T1 not met (tb_ce_k300 exit=3, done.txt L252-L253; no later run); T2: no tbu1 run in done.txt or RUNS.md; T3: BENCH2 has no RUN lines.

Required fix (1): at L36 and L53 name the side ("at aux x 2") and give the a1 = a0/2 values beside it; do not state opposite signs without the side.

Wording (do not block):
- W1 (L16): "measured on both losses (DF71.md:13)" cites MSE only; add DF70 for CE.
- W2 (L56): the knowledge entry carries MF3's commits (auxgrid_ce 4380677, auxgrid_mse d6bd4f7, lrgrid d5afca4, settle 5de925d).
- Knowledge's follow-up at the merge: the side qualifier goes on knowledge/muon/SUMMARY.md L9 and the R8 bullets (muon SUMMARY L17, SUMMARY.md); the R11 bullet gets both sides.

QUOTE: bs_optimizer/knowledge/facts/MF3.md | MSE C, lr_M 0.04 (P6_settle_mse): aux 0.04 4.0995/3.8140/3.9099
R-H0b: PARTLY_MEASURED
ROW: BLOCK

## Delta audit of theory/inbox/RUN.u4.md (revision), knowledge, 2026-12-14, job 20261214-052410_RUN.u4_audit_78fa

contract_md5: 131a377cd60d4a92020adba5504ea1fe

VERDICT: PASS

RULINGS: "Anything about more than one step or about the final loss." (§8): obeyed. The end losses are measurements, no cause is claimed, Muon is a reference point, no ranking. R-H0p PASS on the knowledge side, whole contract: no theory object is made an option, T1-T3 are read from records only.

R-H0b PASS, PARTLY_MEASURED (first item). INDEX.md and ASSETS.md as held; MF3, DF70, DF71, DF76 and the diff from md5 6503f05b read. Measured: end losses against both rates (MF3, MF1); one-step parts at the tuned pair, CE (DF70, 1 seed) and MSE (DF71, 1 seed). Cause recorded open (DF76). Nothing answers it; nothing is run or made; MF3's cells are reused. Required fix (1) of the first audit is met: the section now gives a1 = 2 a0 and a1 = a0/2, each sign with its side, and Done means hands both to knowledge. Recomputed from MF3's per-seed cells and matching: CE -0.0203 (se 0.0026) and +0.0135 (se 0.0032); MSE +5.65 (se 0.17) and +0.589 (se 0.047); all four at least 4 paired SE from 0. W1 (DF70 cited for CE) and W2 (MF3's commits in Lookups) are met. Cited lines checked: THEORY.md L682, L688, L884; DF76.md L19; DF70.md L10; DF71.md L13. Triggers: T1 not met (tb_ce_k300 exit=3, done.txt L252-L253, no later run); T2: no tbu1 run in done.txt; T3: the one BENCH2 run is b2_pin (a repro pin), not Muon tuning.

R-H0b+ N/A: no design estimates anything.
R-H2 N/A: no estimate of R is used.
R-H11 PASS: MF3 is 3 seeds; DF70/DF71 labelled 1 seed, preliminary.
R-H12 PASS: run folders and commits named in Lookups.
R-H14 PASS: a recorded repeat of R8/R11, no new attempt.
R-H15 PASS: both differences are bullets of knowledge/SUMMARY.md ending REQUESTED (R8, R11); none is opened or removed.
R-S1 PASS. R-S2 PASS.

Knowledge's follow-up at the merge (not a contract item): the side qualifier on knowledge/muon/SUMMARY.md L9 and the R8 bullets (muon SUMMARY L17, SUMMARY.md L77); the R11 bullet gets both sides.

QUOTE: bs_optimizer/theory/inbox/RUN.u4.md | So on CE the interaction changes sign between the two sides.
R-H0b: PARTLY_MEASURED
ROW: PASS
