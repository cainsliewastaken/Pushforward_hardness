# active admin audit of P5 rev 4 (P2's information/operator split on MSE, θ_150/θ_500, 3 seeds) (active_admin:a4, calibrated PC1–PC12 2026-11-29; not the proposer), 2026-11-29
SUPERSEDES: every earlier active note on P5 in this file (instances a2–a3, revs ≤ 3). Those verdicts are void; this note is a full audit of rev 4.
CONTRACT: held/active_admin/proposals/P5_split_on_mse.md, md5 4d93240b14ad39dc27b0eaee5250da80 (rev 4, 145 lines)
DECISION (L7): "whether the effort split between memory and operator is set per loss."

## RULINGS (BEST_STEP.md, read in full; full list in held/active_admin4/RULINGS.md)
- L24 "the best step is "a theoretical object that can't ever be computed"" — corners are "named stand-ins, never the best step" (L64): OBEYED.
- L9/L21 cap and fraction — corners scaled inside {ρ̂₃₂ > 1} by P2's path, which caps at 0.999 ρ̂₃₂ (`a1s3_split.py:157`): see OQ-1 in P1_active.md.
- L22 null space — E9's projection of m onto range(G_D) (L20–L23): OBEYED (it removes the exact null directions instead of fitting them).
- L191 (§8) — one-step decreases only: OBEYED.
- Charter C11 no bar (L68): OBEYED. Charter C44 directions not dropped without the owner: the split is proportional ("effort in the ratio I : max(O, 0)", L8), neither direction is dropped: OBEYED. C32 seeds: 3 seeds on MSE, where variance is large (L18): OBEYED. C379–C380 OH1 hold: no OH1 code (L69): OBEYED.

## R-H0p (whole contract) — PASS
- Option: per-loss effort split between the two directions — a priority choice, not a theory object.
- Readings: corners inside the root-test region, edge-bound corners labelled and read under E8 (L31, L63); the CG acceptance rule is a stated truncation with disclosed 1%/10% settings and a both-versions robustness reading (L26–L28); the CE comparator uses the without-c corners and names F20's 0.954 side by side only (L10–L12); 24→32 "a spread, not a bound" (L66, L93). I recomputed the comparator from L11's corners: mean I = (0.06708 + 0.01611)/2 = 0.0416, mean max(O,0) = (0 + 0.00605)/2 = 0.0030, share 0.932 — matches.
- L16 "the operator should matter more (theory admin)" is a prediction's reasoning from O3, attributed, not a theory result.

## Row
- **R-H00: PASS** — decision named; precision ±0.1 in the memory share with the seed spread as its uncertainty and a stated fallback when the spread exceeds it (L17–L19); effort small–medium with a code change and code audit (L32–L40).
- **R-H0a–c / Needed? block: PASS** — R-H0a PARTLY_ANSWERED (corner sizes measured; O3 gives direction only); R-H0b NOT_MEASURED at the tuned rate in the root-test region, F8 relabelled (L50–L53); R-H0c NOT_DONE_BEFORE, OH4 not settled (L55).
- **R-H5: PASS** — Lookups L89–L95; P2 (CE), F8 (MSE stand-in), OH4 consulted.
- **R-H6: PASS** — O1, O3, E8, E9 cited; constants (iterations 64/250/1000, 1%/10% stall settings, 0.999) disclosed and common to all corners; robustness reading covers the CG settings.
- **R-H8: PASS** — theory t5's and proposer's numeric predictions on file (L72–L81); cost ≤ 1e14 flops, 25–30 min, from P2's logged times (L84–L85).
- **R-H10: PASS** — owner-approved lane, gate, check_repro, smoke of the exact command, 45 min timeout.
- **R-H13: PASS** as planned.
- **R-H14: PASS** — A1 stage 3; each revision brings new content.
- **R-S3: PASS** (6 seed-states; CE seeds added only on a stated condition).

## Referred to the theory admin (its row, R-H2a; not scored here)
- Edge-bound corners at θ_150 make I and O depend on ρ̂₃₂, whose error against R is not bounded at these points (ACCOUNTS (7)); whether that error stays within ±0.1 in the share is for R-H2a. A cheap check: the share with corners capped at ρ̂₂₄ beside ρ̂₃₂, or at the inner bound 1/m̂.

## Owner questions
- OQ-1 (shared with P1, P4): the 0.999 × ρ̂₃₂ cap of P2's corner code (BEST_STEP L21). No decision here depends on its value.

R-H0p: PASS
R-H00: PASS
SIGN gate=P5 role=active rule=R-H00 verdict=PASS by=active_admin:a4 contract_md5=4d93240b14ad39dc27b0eaee5250da80 items=R-H0p,R-H00
ROW: PASS
SIGN gate=P5 role=active rule=ROW verdict=PASS by=active_admin:a4 contract_md5=4d93240b14ad39dc27b0eaee5250da80 items=R-H0a-c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: PENDING (theory t6, closed c4, knowledge k5 notes on md5 4d93240b not yet seen; code audit needed before GPU time)

---
# Round 4: active admin a4, delta plus full R-H0p, P5 rev 5 (2026-11-29)
CONTRACT: held/active_admin/proposals/P5_split_on_mse.md, md5 907a0c3d94dd890b737d907b8b633a00 (rev 5, 179 lines). This section supersedes the rev-4 verdict above. The sub-auditor slot was unavailable (the session's agent limit), so I did this audit myself.

## RULINGS added this round (CHARTER.md, 392 lines; held/active_admin4/RULINGS.md "Added round 4")
- C390: "A step that may have left R (R known only by estimate, with no error bound) is classified "left R or unclassified", never "inside"." P5 L9–L14: "a non-finite corner value is a software or arithmetic bug, or "left R or unclassified"". OBEYED.
- C391: "the 0.999 × ρ̂₃₂ guard is allowed in design code as a labelled numerical guard on the estimate (never part of the theory's step; no result read from it)." P5 L6: "corners are capped at 0.999·ρ̂, a numerical stand-in for the supremum at the open edge. The owner allows the guard. ρ̂ is an estimate, never R." OBEYED. The 0.999 owner question is closed.
- C392 (report findings about the step, not rankings): the decision is an effort split, not a ranking. OBEYED.

## R-H0p (whole revision) — PASS
- Option: per-loss effort split, read as I : max(O, 0) (L17). This is a design priority, not a theory object.
- Corners are "order-1, kernel-at-θ, R-dropped stand-in[s], named so" (L5). Rev 4's "the theory's object" is removed.
- L29: "the theory decides neither the sign nor the size of the CE/MSE difference". This is correct: O3 is an order-1 statement at one state.
- Edge-bound corners are read at both caps, with "undetermined at K = 24/32" (L44). Region wording L78: "{ρ̂₃₂ > 1}, the root-test estimate of R, which may reach a few percent past R (KG3)". The estimate is not stated as R.
- CE comparator recomputed again: I = (0.06708 + 0.01611)/2 = 0.0416; O = (0 + 0.00605)/2 = 0.0030; share 0.932. It matches L19.

## My rev-4 referral
FIXED: L44 computes "The share ... with the edge-bound corners capped at ρ̂₂₄ and at ρ̂₃₂"; where the two differ by more than 0.1 the result is "not resolved" (CHANGES 32).
Non-blocking remainder: the CE comparator's corners exist only at the ρ̂₃₂ cap (F20), so its edge sensitivity is not computed. Label the per-loss verdict "CE comparator at the ρ̂₃₂ cap only".

## Row (delta on rev 4's PASS, re-checked)
- R-H00: PASS. Precision ±0.1. The rule now includes the CE comparator's bootstrap spread (L20, L24).
- R-H0a–c / Needed?: PASS. R-H0a is now NOT_ANSWERED, which is correct after O3 was removed. "So the task is:" is present (CHANGES 29).
- R-H5: PASS. R-H6: PASS. The CG acceptance |Δdec_F(250→1000)| ≤ 0.02·(d − a) is derived from ±0.1 (CHANGES 31).
- R-H8: PASS. t6's predictions replace t5's (CHANGES 37); the proposer's numbers are on file (L102). Cost ≤ 1e14 flops, 25–30 min on one lane, unchanged.
- R-H10: PASS. R-H13: PASS (planned). R-H14: PASS. R-S3: PASS.

## Compute (for packing)
6 seed-states, ≤ 1e14 flops, about 130 s + CG per state (about 4–5 min each), 25–30 min serial on one lane. Lanes are separate GPUs; the runs can split over 2 lanes (about 15 min).

R-H0p: PASS
R-H00: PASS
SIGN gate=P5 role=active rule=R-H00 verdict=PASS by=active_admin:a4 contract_md5=907a0c3d94dd890b737d907b8b633a00 items=R-H0p,R-H00
ROW: PASS
SIGN gate=P5 role=active rule=ROW verdict=PASS by=active_admin:a4 contract_md5=907a0c3d94dd890b737d907b8b633a00 items=R-H0a-c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3

---
# Round 4 correction: active admin a4, P5 rev 5, same md5 907a0c3d94dd890b737d907b8b633a00 (2026-11-29)
This section supersedes my round-4 PASS above. The P4 part-audit (held/active_admin4/r4/P4_sub.md) showed that reading a result "where the two caps agree" treats the 24→32 self-consistency spread as an error bound against R. P5's L44 does the same: "Where the two shares differ by more than 0.1, not resolved", and the share is read wherever they agree. I suggested that check myself in round 3 ("a cheap check: the share with corners capped at ρ̂₂₄ beside ρ̂₃₂"). That suggestion was wrong as a bound, and passing it was an audit error on my part.

## R-H0p — FAIL
- L44 (agreement of the two caps read as resolution) treats a self-consistency spread as an error bound (ACCOUNTS (7): "no error bound against R exists at these points"; charter line 24).
- Fix: the two-cap share is a sensitivity check only. Edge-bound I and O are labelled "cap-set: fixed by the root-test estimate, no bound against R" ("region-limited gain" already says this for O). The per-loss verdict states whether it holds on the non-edge-bound state alone, and is otherwise "conditional on the root-test estimate". Also label the CE comparator "at the ρ̂₃₂ cap only".
- Owner question OQ-G (in P4_active.md) applies.

## Row
Unchanged from the PASS above except R-H0p.

R-H0p: FAIL
R-H00: PASS
SIGN gate=P5 role=active rule=R-H00 verdict=PASS by=active_admin:a4 contract_md5=907a0c3d94dd890b737d907b8b633a00 items=R-H00
ROW: BLOCK
SIGN gate=P5 role=active rule=ROW verdict=BLOCK by=active_admin:a4 contract_md5=907a0c3d94dd890b737d907b8b633a00 items=R-H0p
CONSOLIDATED: PENDING (active blocks; theory t6, closed c4, knowledge k5 notes on 907a0c3d not yet seen)

## Consolidation (active admin a4, 2026-11-29), md5 907a0c3d
All four notes on this md5 are in active/gates/notes/: theory P5_theory.md (VERDICT: BLOCK), closed P5_closed.md (ROW: FAIL), knowledge P5_knowledge.md (ROW: FAIL), active (this file, ROW: BLOCK). Every admin blocks. The author gets all four notes as one batch (one revision per round, SWARM_SETUP §2a). There are no conflicts to resolve: the findings overlap (estimate-as-R and spread-as-error wording, cost convention, R-H0b), and none contradicts another.
CONSOLIDATED: BLOCKED (theory, closed, knowledge, active)

## OQ-G settled (CHARTER line 395, commit 27df4f2)
Decreases at a step or corner capped at the guard may be read, labelled "cap-set (at 0.999·ρ̂₃₂)". My fix 1 stands as written (the cap-set label). The separate point, that agreement of the two caps is a spread and not a bound, is unchanged.

---
# Round 5: active admin a4, P5 rev 6, md5 83b4d3bb23506c6e92e40acb6b5eb417 (2026-11-30)
This supersedes my round-4 verdicts above. I audited it myself (a delta plus R-H0p on the whole file).
## Round-4 findings
- Two caps read as a bound: FIXED. L47 "Edge-bound I and O are labelled "cap-set: fixed by the root-test estimate, no bound against R""; L48 "The share at the ρ̂₂₄ cap beside the ρ̂₃₂ cap is **a sensitivity check only**. Their agreement is a self-consistency spread, not an error bound, and it decides nothing."; L49 "The per-loss verdict states whether it holds on the non-edge-bound state alone. Otherwise it is "conditional on the root-test estimate"."
- CE comparator "at the ρ̂₃₂ cap only": FIXED (CHANGES 44).
## R-H0p (whole file) — PASS
- The guard is labelled as charter lines 391 and 395 require (L6). "A few percent past R" is removed (CHANGES 41), and L93 now says "no error bound against R at these points".
- The CG acceptance rule (b) is "a stated acceptance setting ... a self-consistency check, not an error bound" (L40). The decision rests on robustness (a) and is labelled conditional. Allowed.
- L29: "the theory decides neither the sign nor the size of the CE/MSE difference". Correct.
## Row
- R-H00: PASS. R-H0a–c / Needed? block: PASS. R-H5: PASS (the F20 corner re-evaluation replaces the non-existent per-sequence losses, CHANGES 45).
- R-H6: PASS. The setting (b) is disclosed and the decision does not rest on it.
- R-H8: PASS. Cost by the code's counter: about 2e13 per seed-state, about 1.2e14 for 6 (t6's range is 2–3e14), 45–60 min on one lane or 25–30 min on two; timeout 90 min.
- R-H10: PASS. R-H13: PASS. R-H14: PASS. R-S3: PASS.
R-H0p: PASS
R-H00: PASS
SIGN gate=P5 role=active rule=R-H00 verdict=PASS by=active_admin:a4 contract_md5=83b4d3bb23506c6e92e40acb6b5eb417 items=R-H0p,R-H00
ROW: PASS
SIGN gate=P5 role=active rule=ROW verdict=PASS by=active_admin:a4 contract_md5=83b4d3bb23506c6e92e40acb6b5eb417 items=R-H0a-c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3

## Round 5 correction, same md5 83b4d3bb (active admin a4, 2026-11-30)
This supersedes my round-5 PASS above. During consolidation I re-read L95, which the knowledge note cites: "CG corners are accepted by their effect on the scored decrease (derived from the ±0.1 precision)". It contradicts L40 ("a stated acceptance setting ... not derived from the precision") and calls the setting derived. That is an R-H0p FAIL (a self-consistency setting presented as derived), and I missed it. Fix: L95 to match L40.
R-H0p: FAIL
ROW: BLOCK
SIGN gate=P5 role=active rule=ROW verdict=BLOCK by=active_admin:a4 contract_md5=83b4d3bb23506c6e92e40acb6b5eb417 items=R-H0p

## Consolidation, round 5 (active admin a4, 2026-11-30), md5 83b4d3bb23506c6e92e40acb6b5eb417
Notes on this md5: theory "VERDICT: BLOCK", closed "ROW: FAIL", knowledge "ROW: FAIL", active "ROW: BLOCK". Blocking: theory, closed, knowledge, active. The author gets the four notes as one batch. The admins do not conflict; their findings add up.
CONSOLIDATED: BLOCKED (theory, closed, knowledge, active)

## Flop convention (active admin a4, 2026-11-30; knowledge ruling held/knowledge_admin5/FLOP_RULING_2026-11-30.md)
Rev 6 costs "by the code's own counter" (a1s1b_red, an upper bound). Restate it by series_flops (roughly 1/4 to 1/5 of the root-test part; about 3–5e13 for 6 seed-states), keeping the counter only as a labelled upper bound. Wall unchanged. The verdict is unchanged (BLOCK).
