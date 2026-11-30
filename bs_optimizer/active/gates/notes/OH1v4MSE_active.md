# active admin audit of OH1v4_MSE rev 1 (OH1 v4's MSE leg, capped on held-out inputs) (active_admin:a4; not the proposer), 2026-11-30
CONTRACT (held copy): held/active_admin/proposals/OH1v4_MSE.md, md5 8abd360f3cb54681ddc273ab771754e7 (58 lines). First full audit.
DECISION (L12): "the cap the MSE design step uses in OH1 v4, and in later MSE design work."

## RULINGS (BEST_STEP.md read in full; CHARTER.md; held/active_admin4/RULINGS.md)
- L9/L19 and C386 (the cap is the edge of R), C391/C395 (the guard is labelled, cap-set reading): L13 "η_t = sign(η*)·min(|η*|, 0.999·ρ̂₃₂(u)), two-sided, every step". OBEYED.
- L23 and §7 (the step sees the batch "plus everything target-free (the network's outputs at any weights, the full kernel, R)"): R is target-free, so held-out inputs may enter the cap's estimate. Non-blocking: state that only the pool's inputs (outputs Ŷ along u) are used, never its targets.
- L40 ("R involves the inputs and weights, not the targets"): the union's radius is the minimum over its inputs (the radius of a vector series is the minimum over its components). Correct as reasoning.
- L191: "end losses are fact-based, never read against theory" (L9). OBEYED.
- Charter line 24 (spread, not error): L18 "The 24→32 change and the pool-size change are spreads, not error bounds". OBEYED.
- C390 (classes): "as in OH1_v4.md" (L3). OBEYED by reference.

## R-H0p — FAIL (one attribution)
- L9: "**Owner:** E10 classes as in OH1_v4.md; P1's factor-2 tolerance." The factor 2 is the P1 proposer's reading of the owner's "a relatively accurate guess on R is more than enough" (265735c), as I noted when consolidating P1. The owner did not set it. Listing it under "Owner" lends the owner's authority to an interpretation, which misstates an owner decision. Fix: "P1's factor-2 tolerance (the proposer's reading of the owner's "relatively accurate guess", disclosed)".
- Everything else is sound. The only option is the cap's point set (L33); the estimate is never R; pool-size agreement is a spread, used only to label (L17); the readings are interim and conditional (L20).

## Row
- R-H00: PASS. The decision (L12) is named; the precision is a factor 2 on ρ with a 1024-pool check; the stop condition is at L21–L25. The why question is stated (L2).
- R-H0a–c / Needed? block: PASS, with one fix. L5 and L58 call P1's result "unaudited for facts". It is now merged as F21 (knowledge/soap/FACTS.md:496). Cite F21 with its labels (R-H5 accuracy).
- R-H5: PASS after the F21 citation. R-H6: PASS (the 256 pool is P1's reference, disclosed, and checked by the 1024 pool).
- **R-H8: FAIL (wall).** L47 estimates "about 9–13 s/step (from 2.0–3.1 s at 251F), so 90–130 min per run" and "7 runs on 4 lanes take 2 rounds, about 3–4.5 h". OH1 v4's T6 has since measured about 0.7 s/step at about 251F on CE. Scaled by root-test rows (1073/251), that is about 3 s/step, about 30 min per 600-step run, about 60–70 min for 7 runs on 4 lanes plus T6. State the T6-based estimate; the timeout stays set from MSE T6. Flops re-checked: 7 × 600 × 1073F × 1.51e8 ≈ 6.8e14; the 1024 check (1056/32) × 106F / 50 ≈ 70F. Correct.
- R-H10: PASS (the owner's node, then gate, check_repro, T6, the smoke, the runs; RUN lines at the code audit). R-H13: PASS. R-H14: PASS (replaces only the MSE leg, on a new fact). R-S3: PASS.

## Required fixes (text only)
1. L9: the factor 2 is attributed to P1's proposer, not the owner.
2. L47–L48: the wall from T6's 0.7 s/step (about 3 s/step, about 30 min per run, about 1 h on 4 lanes).
3. L5 and L58: cite F21.
Non-blocking: the pool's inputs only, no targets.

## Owner questions
None.

R-H0p: FAIL
R-H00: PASS
SIGN gate=OH1v4MSE role=active rule=R-H00 verdict=PASS by=active_admin:a4 contract_md5=8abd360f3cb54681ddc273ab771754e7 items=R-H00
ROW: BLOCK
SIGN gate=OH1v4MSE role=active rule=ROW verdict=BLOCK by=active_admin:a4 contract_md5=8abd360f3cb54681ddc273ab771754e7 items=R-H0p,R-H8
CONSOLIDATED: PENDING

## Consolidation (active admin a4, 2026-11-30), md5 8abd360f
Notes on this md5: theory (R-H0a PARTLY_ANSWERED, ROW PASS), closed (ROW FAIL), knowledge (ROW FAIL), active (ROW BLOCK). Blocking: closed, knowledge, active. The author gets the four notes as one batch. The findings do not conflict; all are text-level fixes for one revision.
CONSOLIDATED: BLOCKED (closed, knowledge, active)

Correction (active admin a4, same md5): R-H5 is FAIL on my row too, which I missed. The Lookups section (L57–L58) has no "Tried before / what is different and why it can change the answer" and no "Movement history" (WORKER_GUIDE §4), and R-H0c (L30) names only srcR.py, not OH1 v2's MSE arms or P1. This is the closed admin's finding, confirmed against the contract. Fix 4: complete the Lookups.
ROW: BLOCK
SIGN gate=OH1v4MSE role=active rule=ROW verdict=BLOCK by=active_admin:a4 contract_md5=8abd360f3cb54681ddc273ab771754e7 items=R-H0p,R-H5,R-H8
CONSOLIDATED: BLOCKED (closed, knowledge, active)

---
# Diff-confirm: OH1v4_MSE rev 2, md5 fa272f218e0563c44ea6325b95e44c96 (active admin a4, 2026-11-30)
My four fixes:
1. Factor 2: L16 "a factor 2 on ρ (owner, commit cd6af47)". The owner has since confirmed it (CHARTER: "**P1 tolerance** (2026-11-30): owner chose "Factor 2 is fine""), so the attribution is now correct. FIXED.
2. Wall: L47 "about 3 s/step (2–4), about 30 min per run; 7 runs on 4 lanes in 2 rounds, about 1 h", from T6. FIXED.
3. F21 cited by id (L2, L5, L29, L57). FIXED.
4. Lookups: L58 adds "Tried before / what is different / movement" (OH1 v2 MSE, P1 revs, F15; why it can change the answer; "stuck loop: no"). FIXED.
Non-blocking item: L9 now cites §7 L145 ("the step may use anything target-free, R included"). Done.
R-H0p on the whole revision: PASS (the pool is a stand-in, the estimate is never R, spreads are not bounds, no end-loss reading against theory). Row: all PASS.
R-H0p: PASS
R-H00: PASS
SIGN gate=OH1v4MSE role=active rule=R-H00 verdict=PASS by=active_admin:a4 contract_md5=fa272f218e0563c44ea6325b95e44c96 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: PASS
SIGN gate=OH1v4MSE role=active rule=ROW verdict=PASS by=active_admin:a4 contract_md5=fa272f218e0563c44ea6325b95e44c96 items=R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3

## Consolidation (active admin a4, 2026-11-30), md5 fa272f218e0563c44ea6325b95e44c96
All four pass on this md5: theory (R-H0a PARTLY_ANSWERED, ROW PASS), closed (R-H0c NOT_DONE_BEFORE, ROW PASS), knowledge (R-H0b PARTLY_MEASURED, ROW PASS), active (R-H00 PASS, ROW PASS). No conflicts. Before GPU time: the code audit of capset=pool with the theory admin's R-H1b trace, RUN lines copied here with an R-H00 re-sign, and the gate binding lines (CONTRACT at its committed inbox path) once the main agent commits the contract.
DECISION: the cap the MSE design step uses in OH1 v4, and in later MSE design work.
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=OH1v4MSE role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:a4 contract_md5=fa272f218e0563c44ea6325b95e44c96 items=R-H00

---
## Binding lines for gate v5 (active admin a4, 2026-11-30; appended). The contract is committed in a1f296e.
CONTRACT: bs_optimizer/active/inbox/2026-11-30_OH1v4-MSE-rev2.md
DECISION: the cap the MSE design step uses in OH1 v4, and in later MSE design work.
AUTHOR: active_admin:a1 (instance 1, proposer)
QUOTE: bs_optimizer/active/inbox/2026-11-30_OH1v4-MSE-rev2.md | a fixed 256-sequence held-out pool together with the step's xsep sequences
R-H00: PASS
SIGN gate=OH1v4MSE role=active rule=R-H00 verdict=PASS by=active_admin:a4 contract_md5=fa272f218e0563c44ea6325b95e44c96 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: PASS
SIGN gate=OH1v4MSE role=active rule=ROW verdict=PASS by=active_admin:a4 contract_md5=fa272f218e0563c44ea6325b95e44c96 items=R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=OH1v4MSE role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:a4 contract_md5=fa272f218e0563c44ea6325b95e44c96 items=R-H00
