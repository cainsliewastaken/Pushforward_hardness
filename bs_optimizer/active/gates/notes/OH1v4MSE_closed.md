# OH1v4_MSE rev 1 — closed admin c4 (closed_admin:c4), first full audit, 2026-11-30
Contract: `/pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/OH1v4_MSE.md`, md5 8abd360f3cb54681ddc273ab771754e7 (checked). No committed inbox copy exists yet, and DECISIONS_2026-11-30.txt has no entry for this task, so the DECISION line below is taken word for word from the contract's L12. Read in full and audited by the admin itself.

RULINGS:
- L9/L19 (the only cap is the edge of R) — OBEYED. The cap is two-sided at 0.999·ρ̂₃₂ on a held-out-inclusive point set, labelled cap-set (L9, L13).
- L40 (R from the inputs and weights) — OBEYED. The union's exact radius is the minimum over its inputs, so adding held-out inputs (which stand for the data, charter §2) can only lower it (L28).
- L191 — OBEYED: end losses are fact-based (L22).
- L23 — cited at L9 as "R is defined on all the data". L23 is the batch ruling ("the full dataset is used only by the theory, to judge a step"). R's definition is §2–§3 (L28–L40). Non-blocking: cite §3 / L40 and charter §2 for "held-out inputs stand for the data".
- Owner decisions: cap = edge; E10 classes; P1's factor-2 tolerance (L16); no bar.

## R-H0p (whole contract) — PASS
- The only option is the cap's point set. That chooses how the edge is estimated, not whether to cap (L33). This is E10's open item.
- The 256 pool is checked against a 1024 pool every 50 steps. Disagreement beyond 2× is reported as "pool size not sufficient", and the reading is conditional (L16–17).
- The 24→32 and pool-size changes are spreads, not bounds (L18).
- The batch-only ρ̂ is logged as a readout only (L19), never as the cap.
- No estimate is called R, and nothing is ranked.

## R-H0c — PASS (NOT_DONE_BEFORE)
What was tried on MSE before:

| Prior work | What it did on MSE | Repeated here? |
|---|---|---|
| OH1 40-arm grid | "MSE: essentially nothing finished" (ON_HOLD L14) | No |
| OH1 v1 | No output | No |
| OH1 v2 MSE (`bso_OH1_v2_mse_s{5,6,7}`; ON_HOLD L41) | Capped by a *carried batch* estimate; line k=2 4.34 / 3.64 / 4.93, jvp 5.29 / 7.57 / 5.67; beyond=real arm past the estimate on 90 / 577 / 127 steps | This replaces the batch cap by a held-out-inclusive one. That is the difference F21 motivates. |
| OH1-r3 | CE only; MSE deferred | No |
| P1 revs 1–8 (MSE scale vs cap) | Withdrawn; P1 rev 12.2 produced F21 | F21 is the input here |
| F15 | SOAP's MSE steps against the root-test estimate, pool vs batch (ratios 1.09 / 1.54 / 0.58 / 2.18) | Context |
| F21 | Batch-only estimates overstate the pool-inclusive reference on MSE up to 75.8× (`summary.log` L7, L42, L62; checked) | The input |

Nothing in closed/ concerns MSE caps. closed/SUMMARY's rule against the linearised, batch-only estimate as a cap is respected: the cap is pool-inclusive, and the batch figure is a readout.

## Row
- **R-H9: N/A.** **R-H14: PASS.** OH1 v4 is signed and active; this replaces only its MSE leg, with new evidence (F21). Not a loop.
- **R-H5: FAIL.** The Lookups (L57–58) have no "Tried before / what is different and why it can change the answer" and no "Movement history" (WORKER_GUIDE §4). Needed? R-H0c (L30) names only srcR.py, not OH1 v2's MSE arms or P1's revs. The prompting fact is cited as "P1 summary.log (unaudited)" (L5, L58), but it has been merged as F21 (knowledge/soap/FACTS.md L496).
  - Fix: add the Tried-before line (OH1 v2 MSE with its carried batch cap; the beyond=real arm; P1 revs 1–8 / F21; F15) with why the pool-inclusive cap can change the answer; add the movement history (OH1, no move); cite F21 by id.
- **R-H1: PASS.** ρ̂ on the pool plus xsep is a named estimate. The batch-only ρ̂ is a readout. The 1024 check is an estimate, too.
- **R-H3: PASS.** Orders 24/32 and pool sizes 256/1024 are stated; the rest is as in OH1_v4.md.
- **R-H4: PASS.** Arm 2 is the control; references as in OH1_v4.md.
- **R-H11: PASS.** 1 run per seed, MSE preliminary (L20, L58). F21 is one seed, preliminary (L5).
- **Cost check:** (256 + 32)/32 × 106 = 954F; 33 × 106 / 50 ≈ 70F; total 1073F per step. 7 × 600 × 1073F × 1.51e8 ≈ 6.8e14 flops. T6 ≈ 4.9e13. The wall time (3–4.5 h on 4 lanes) is long; that is an active-admin and owner cost question, not on my row.

Required fix: R-H5, as above.

DECISION: the cap the MSE design step uses in OH1 v4, and in later MSE design work.
QUOTE: bs_optimizer/active/ON_HOLD_2026-11-28.md | **What would settle it:** a corrected version, built on published SOAP, judged first by charter stage 3
R-H0c: NOT_DONE_BEFORE
SIGN gate=OH1v4MSE role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c4 contract_md5=8abd360f3cb54681ddc273ab771754e7 items=R-H0c
ROW: FAIL
SIGN gate=OH1v4MSE role=closed rule=ROW verdict=FAIL by=closed_admin:c4 contract_md5=8abd360f3cb54681ddc273ab771754e7 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11

Rev 2 diff-confirm (md5 fa272f218e0563c44ea6325b95e44c96, checked; closed_admin:c4, 2026-11-30). The R-H5 finding is fixed:
- L58 now has the Tried-before / what-is-different / movement line: OH1 v2's MSE arms with their carried batch cap and the beyond=real arm; P1 revs 1–8 and rev 12 (F21); F15; and "Every earlier MSE cap was batch-only ... can change the answer". Movement: OH1, no move, no stuck loop.
- F21 is cited by id (L2, L5, L29, L57).
- The L23 cite is replaced by L145 ("everything target-free (... R)") with L40 and §2. That resolves my non-blocking note.
The other changes (the pool as a stand-in, the disjointness check, the wall from T6, the factor 2 cited to the owner) touch nothing on my row. R-H0p is still PASS on the whole contract, and R-H0c is NOT_DONE_BEFORE.
DECISION: the cap the MSE design step uses in OH1 v4, and in later MSE design work.
QUOTE: bs_optimizer/closed/SUMMARY.md | No use of the linearised, batch-only estimate of R as R, as a cap or as a constraint.
R-H0c: NOT_DONE_BEFORE
SIGN gate=OH1v4MSE role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c4 contract_md5=fa272f218e0563c44ea6325b95e44c96 items=R-H0c
ROW: PASS
SIGN gate=OH1v4MSE role=closed rule=ROW verdict=PASS by=closed_admin:c4 contract_md5=fa272f218e0563c44ea6325b95e44c96 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
