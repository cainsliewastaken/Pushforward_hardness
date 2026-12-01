# D3 — active admin note (am2, signing fork; not the author), 2026-11-30
RULES_AT: 1a605cf HEAD: 39c32e0 FRAME_DIFF: read
(Frame diff 1a605cf..39c32e0: CHARTER +9 lines (L401 R is not the focus … L409 owner yes on 5W weighting), SWARM_SETUP +12 lines (L49 structural/wording/code, L50 approval before the node, L51 smokes on the login node, L52 GPU time only for approved work that fills it). Read; no change to R-H0p or the active row.)

RULINGS (BEST_STEP, verbatim; obey/not):
- L9 "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level" — obeyed: L18 "No fraction of R is a design option"; η compared with r_lin labelled estimate.
- L21 "No damping value, radius or fraction as an input." — obeyed (O4's η* is a scale rule along u, a design choice computed from the state, not an input fraction).
- L191 (§8) "Anything about more than one step or about the final loss." — obeyed: L2 "end loss not predicted (BEST_STEP §8 L191; F17)".
- L23 "The metric is the expected loss on all the data." — partly: η*_D is computed on set D (1024 sequences) and called "the full-data Φ₁ reference" (L16); set D as "the data" is open (knowledge KG1). See W2.

CONTRACT: bs_optimizer/active/inbox/2026-11-30_1622_active-admin_D3-o4-scale-on-soap-rev1.md
DECISION: whether the next design derives its scale by O4
AUTHOR: active_admin:am2-proposer (fork)
QUOTE: bs_optimizer/active/inbox/2026-11-30_1622_active-admin_D3-o4-scale-on-soap-rev1.md | route to memory** if R(η*_D) ≥ 0.5 there but R(η*_B) < 0.5 (the batch estimate, not the order, loses it)
Verified: md5 aa534f3be46716351ba87835c105c879 at HEAD 39c32e0 (committed 5da97ce).

## Active row
- R-H0p: FAIL (STRUCTURAL S1). Readings restated in BEST_STEP terms: η*_B = −m·u/(uᵀG_B u) and η*_D = −g_D·u/(uᵀG_D u) are both O4 order-1 scales (DESIGN O4, exact for Φ₁) built from different estimates; s_A is the real-loss line optimum on set A; the cap is r_lin (labelled estimate). Allowed: O4 as a scale rule; r_lin as a labelled estimate; one-step only. NOT allowed as written: branch (b) L6 reads "R(η*_D) ≥ 0.5 but R(η*_B) < 0.5" as "the batch estimate … loses it" and routes the gap to the MEMORY candidates D4, D6 (L5). η*_B and η*_D differ in BOTH the gradient estimate (m vs g_D — what memory changes) AND the operator estimate (G_B vs G_D — batch Gauss–Newton, not memory). A reading that assigns the whole η*_B → η*_D gap to memory takes a two-factor difference for one factor's effect. Fix (cheap, one extra JVP per state, ≈ 2–3 F): add the mixed scale η*_m = −m·u/(uᵀG_D u) (and/or −g_D·u/(uᵀG_B u)) and route to memory only when the m → g_D change carries the recovery; otherwise route to an operator/batch-G item.
- R-H00: FAIL (S1). The decision's branch (b) is not decidable at the stated precision without separating the two factors; (a) and (c) are well posed. Precision "factor 2 in R, 0.5 the line" is justified for (a)/(c) (L7). Effort small, in proportion.
- R-H0a–c / Needed?: PASS. Present (L9–12); R-H0a cites what theory decides (O4 exact for Φ₁, O5, E10, E11) and measures only the order-1 vs real-optimum gap and the batch share; R-H0b cites F3, F10, F16, F18, F20, F21 with labels and the "eta_star"/"O4" search; R-H0c distinguishes A5/F17, OH4, OH6.
- R-H5: PASS. Lookups L39–41. Differences: A5's oracle (real-loss line optimum on fresh sequences, applied in the tail, raised the end loss F17) vs a computable one-JVP scale, early and late, one step; OH4 diagonal model vs full batch GN along u; OH6 settings solve vs per-step scale — each says why it can change the answer.
- R-H6: PASS. O4/O5 cited with hypotheses; fixed-β memory M-a disclosed; constants disclosed (seed 5, sets A/F/D seeds, thresholds 0.5, "≥ 4 of 5", "2 × SE").
- R-H8: PASS. Predictions as numbers (L22); cost checked: replays 955 × 4.14 F = 3.95e3 F; grids 3 × 46 × 32 = 4.42e3 F; per state 6 + 3 × 1024/32 + 4 × 64 = 358 F × 5 = 1.79e3 F; total ≈ 1.02e4 F ≈ 1.5e12 flops (contract: "≈ 1.0e4 F + D terms ≈ 2e12") — consistent. S1's extra JVP adds ≈ 15 F.
- R-H10: PASS with WORDING W1. CPU smokes first (L28, L30), runq with the gate, RUN PLAN with pass/stop markers and code-rule dependencies (L29–33), non-finite classified (L33). But L28 "No node: login05's GPU through bench/runq.sh … (one lane, ~10 min)" presents a login-node GPU run as free: GPU time on the login node still needs the owner's yes and belongs in the node/run plan (SWARM_SETUP L50–L52; CHARTER L404–L406). The decision does not depend on where it runs → WORDING, applied at the next revision or in the RUN-line note.
- R-H13: PASS. `d3_repro` runs bench/check_repro.sh → REPRO OK and reproduces F20 corner a (L31).
- R-H14: PASS. New item, child of DSCOUT; no move.
- R-S3: PASS. One script, one lane; seeds 6, 7 conditional on (a)/(b).

## Findings for the author
- S1 (STRUCTURAL): add the mixed scale(s) separating m vs g_D from G_B vs G_D, and restate branch (b) so only the gradient-estimate share routes to memory (D4, D6); a G_B share routes to an operator item.
- W1 (WORDING): move the login05 GPU lines into the node/run plan as owner-approved compute; drop "No node … free".
- W2 (WORDING): call η*_D "the set-D Φ₁ reference (1024 sequences; KG1 open)", not "full-data".
- W3 (WORDING): branch (a) leads to a training-stage contract; that contract must state how it avoids F17's result (one-step optimum, higher end loss) — note it now as a carried condition.

R-H00: FAIL
SIGN gate=D3 role=active rule=R-H00 verdict=FAIL by=active_admin:am2 contract_md5=aa534f3be46716351ba87835c105c879 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: BLOCK
SIGN gate=D3 role=active rule=ROW verdict=BLOCK by=active_admin:am2 contract_md5=aa534f3be46716351ba87835c105c879 items=R-H0p,R-H00
CONSOLIDATED: PENDING (theory tm3, closed cm, knowledge km2 notes on aa534f3b not yet present; active blocks on S1)
