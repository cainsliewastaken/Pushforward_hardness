# D6 rev 1 — active admin note (active_admin:am2, fork of the calibrated active master; non-writer), 2026-11-30
RULES_AT: 1a605cf HEAD: d17b696 FRAME_DIFF: read
RULINGS:
- BEST_STEP L9 "The only cap is the edge of R. There is no ball, damping, radius, fraction or trust level" — obeyed: O4's η* is capped at the R estimate (root test, order 24, labelled estimate; contract L19), no fraction; CHARTER L401 (R not the focus) cited.
- BEST_STEP L21 "No damping value, radius or fraction as an input ... no partial sum is a result" — obeyed: order-1 GN, diagonal and 4-reading λ̃ are stated truncations/stand-ins (L20), not results.
- BEST_STEP L23 "No distributional form ... No per-mode trust levels" — obeyed: no distributional model; fixed β₁ is published and held equal across arms (L17, L20).
- BEST_STEP L191 (§8) "Anything about more than one step or about the final loss" — obeyed: one-step measurements only; T0 is a stability condition of a linear recursion, to be derived and audited in theory/ (L17), nothing rests on it before merge.
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1622_active-admin_D6-GN-diag-transport-rev1.md
DECISION: whether the next memory design (DSCOUT's D4 line and its successors) carries the GN-diagonal transport term
AUTHOR: active_admin:am2-proposer (fork)
QUOTE: bs_optimizer/active/inbox/2026-11-30_1622_active-admin_D6-GN-diag-transport-rev1.md | T0 derives it before any GPU run** and submits it to theory/inbox

R-H0p: PASS — readings in BEST_STEP terms: arm (b)'s G̃ is a 4-reading stand-in for diag G, named as such (L19–L20); the transport is DESIGN M2's order-1 GN truncation, labelled; the stability condition T0 is new mathematics submitted to theory/inbox, nothing rests on it before merge (L11, L17); cap = edge of R by estimate, labelled; any non-finite loss is classified "left R or unclassified" / software bug inside R (L34, CHARTER L390); no reference optimizer as a bar; single-problem label (L2, L46); no §8 claim.
R-H00: PASS — next decision named (L5: carry the GN-diagonal transport in the D4 line or not, with a derived guard), three branches with thresholds 5× apart, precision a factor 2 (L6), effort small–medium with reason (L7), stop condition (L8). Each branch changes the next memory design.
SIGN gate=D6 role=active rule=R-H00 verdict=PASS by=active_admin:am2 contract_md5=bae5efbeb6f5f239826ad7a9e7e1e63c runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW:
- R-H0a–c / Needed?: PASS — present (L10–L14); theory given vs not given stated (M2, O1 exact for Φ₁; T0 and the gain size open); F9/F20 cited with labels (F20 as an upper limit, not a gain); OH2/OH3 on hold, settle condition quoted (ON_HOLD L84, L97): bug fixed (new code with U0 unit check vs M2), published SOAP, and T0 as the coupled stability prediction are met in kind; it states it does not settle OH2/OH3 (no 3-seed training run).
- R-H5: PASS — Lookups L40–L43; differences from OH2/OH3, OH1 v1 arm 5 / 40-arm grid, OH1 v5 (full-GN arm, on hold) stated with why each can change the answer.
- R-H6: PASS — DESIGN M2, O1, O3, O4 cited; constants disclosed (β₁ 0.9 published and equal across arms; 4 readings; 64 batches; seeds; thresholds 5%/1%/95%); interim rule (CHARTER §5.4) holds for β₁.
- R-H8: PASS — proposer predictions as numbers, labelled "from facts, not theory" (L22–L24); cost arithmetic checks: replays 2×500×4.14 = 4.14e3 F; one-step 512 × 73.64 F = 3.77e4 F; total ≈ 4.2e4 F ≈ 6.3e12 flops; wall ≈ 122 s at 2.9 ms/F (see W3 for the R estimate).
- R-H10: PASS — CPU unit check and smokes on the login node first (L31–L32), GPU labels through runq with the gate, RUN PLAN with pass/stop markers and code-rule dependencies (L30–L35), outputs on $SCRATCH. See W4 on compute approval.
- R-H13: PASS — the replay's pass marker "REPLAY OK k=10,20" requires F1c's seed-5 held-out values to ≤ 1e-6 on the run device (L19, L33), a reproduction check in the session; see W1 for the CPU label.
- R-H14: PASS — new item, child of DSCOUT D6; OH2/OH3 stay on hold (L43).
- R-S3: PASS — one script, two states per loss, no more runs than the question needs.
Findings for the author (all WORDING; none blocks):
- W1: RUN PLAN item 2 `d6_repro_cpu` ("bench/check_repro.sh on CPU path as signed for the bench") cannot pass as written: check_repro.sh has no CPU path (it runs 600 GPU steps through runq and requires the exact 4-decimal GPU value 1.3642; bench/check_repro.sh L1–L5, L22). Replace it by check_repro.sh on the GPU lane before the replays, or drop it and name the replay's REPLAY OK k=10,20 marker as the reproduction check.
- W2: L19 "its error stated from 4 vs 16 readings at one state" is a self-consistency spread, not an error against diag G; label it a spread. The decision does not need diag G's error, since arm (b) with G̃ is the design itself.
- W3: the cost total (L27) omits the R estimate (~26 F per order-24 root test × 512 evaluations ≈ 1.3e4 F); state ≈ 5.5e4 F ≈ 8.3e12 flops (the wall line already allows for it).
- W4: L28 offers "the login05 GPU through bench/runq.sh with the gate. No allocation of its own" as if free; the coordinator (term 2, 2026-11-30) rules that any GPU run, login node included, needs the owner's yes and goes into the node/run plan. Say so.
- W5: the why question (L2) speaks of the decrease "SOAP gives up", while both arms are scaled by O4's η* (L19), not SOAP's fixed rate. State that the gain is measured under O4's scale and that the decision's denominator "SOAP's own one-step decrease" (L5) is arm (a)'s decrease under that scale.
- W6: state as a precondition in the RUN PLAN that T0 is merged into theory/ (commit cited) before item 3, as L11 says ("before any GPU run").
ROW: PASS
SIGN gate=D6 role=active rule=ROW verdict=PASS by=active_admin:am2 contract_md5=bae5efbeb6f5f239826ad7a9e7e1e63c items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: PENDING (theory tm3, closed cm, knowledge km2 notes on bae5efbe not yet present at HEAD d17b696)
