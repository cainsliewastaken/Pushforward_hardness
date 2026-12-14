# RUN.u4 — active audit (job 20261214-050742_RUN.u4_audit_8dfa)

Contract theory/inbox/RUN.u4.md, md5 6503f05b7393a94176ffe8ff78c4ac7c, HEAD d836e83.

VERDICT: BLOCK

The decision "no new test" holds. The block is on what the note states as measured and hands to knowledge (L36, L53).

## Scores
- R-H00 — PASS. Decision, precision and a small effort are named (L8-12). A met trigger T1-T3 would change the outcome.
- R-H0p — PASS. No theory object is made a design choice, no optimizer is a bar, nothing beyond one step is claimed as theory (L49-50).
- R-H0a — PASS. L15: partly answered; THEORY.md:681, :687, :882 checked.
- R-H0b — FAIL. The interaction section (L31-36) reports only a1 = 2 a0. The same MF3 cells (MF3.md:10-15) hold a1 = a0/2, and recomputing I there with the L32 formula gives: CE +0.0190, +0.0078, +0.0136, mean +0.0135 (se 0.0032); MSE +0.496, +0.638, +0.632, mean +0.589 (se 0.047). Both are positive. So "has opposite signs" (L36) holds only for doubling the aux rate, and on CE the interaction changes sign between the two sides. L53 sends only the doubled-side values to knowledge.
- R-H0c — PASS. not_tried; no closed/ avenue reopened.
- R-H5 — PASS. Declares itself a repeat of R8/R11, opens nothing; Lookups L55-56 present.
- R-H6 — PASS. No design or change; no constant introduced.
- R-H8, R-H10, R-H13: N/A. No run.
- R-H14 — PASS. No new attempt.
- R-S1 — PASS. R-S3: PASS (lookup only, no agents or runs).
- R-S2 — FAIL. L36, the same point as R-H0b.

## Checked and matching
Premise table (L19-29) against MF3; both doubled-side interaction rows; the ratios in L29; DF76.md:19; DF71.md:13; bench/bso.py L533-539; knowledge/muon/SUMMARY.md L9; T1-T3 not met (tb_ce_k300.log exit=3; no Tb.u1 run output found; BENCH2 has no RUN lines).

## Required fixes
1. L36 and L53: state the side of the interaction ("at aux x 2") and give the a1 = a0/2 values above beside it (seeds 5, 6, 7, MF3.md:10-15); do not state "opposite signs" without the side.

## Not blocking
- The derived numbers bound for knowledge (L19-36) come from MF3 cells; the entry should carry MF3's run folders and commits (R-H12, knowledge's item).

QUOTE: bs_optimizer/theory/inbox/RUN.u4.md | The interaction is resolved on both losses and has opposite signs.

## RUN.u4 — active audit (job 20261214-052410_RUN.u4_audit_7bbc), delta on the revision

Contract theory/inbox/RUN.u4.md, md5 131a377cd60d4a92020adba5504ea1fe, HEAD 4dba3368.

VERDICT: PASS

## Delta on the block of md5 6503f05b
Required fix 1 (name the side of the interaction, give a1 = a0/2): met. L33-L36 give both sides, L36 names the side of each sign, L53 hands both to knowledge. Recomputed per seed from MF3.md L10-L15, all twelve values and the four means match; all four means are at least 4 paired SE from 0 (the smallest, CE a0/2, is 4.2).

## Scores, whole contract
- R-H00 — PASS. L9-L12: decision, precision (yes/no per trigger) and a small effort; a met trigger would change the result.
- R-H0p — PASS. No theory object is a design choice, Muon is a reference point, nothing beyond one step is claimed as theory (L42, L50).
- R-H0a/b — PASS. partly; the end loss stays open (THEORY.md L688, L884; DF76.md L19).
- R-H0c — PASS. not_tried; a deferral is not a closure; nothing in closed/ is reopened.
- R-H5 — PASS. Declared a repeat of R8/R11; Lookups L56.
- R-H6 — PASS. No design, change or constant.
- R-H8, R-H10, R-H13 — N/A. No run.
- R-H14 — PASS. No new attempt and no move of an item.
- R-S3 — PASS. Lookup only.
R8's end-loss part and R11 stay requested with T1-T3 (L50), so both differences remain recorded.

## Not blocking
- L47: a BENCH2 run exists (node/done.txt: b2_pin, a repro pin, 04:51). The reason T3 is not met is the first sentence of that line (no per-problem Muon tuning on BENCH2 has run), not the absence of RUN lines.
- L45: active/inbox/2026-12-14_0520_propose-next_active.md (unaudited) proposes closing Tb's CE leg at (c). T1 is not met either way.

QUOTE: bs_optimizer/theory/inbox/RUN.u4.md | So on CE the interaction changes sign between the two sides.
