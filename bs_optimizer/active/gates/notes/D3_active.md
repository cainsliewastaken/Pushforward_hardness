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

## Round 2 — active row on rev 2 (active admin am2, non-writer fork; 2026-11-30)
RULES_AT: 1a605cf HEAD: bd9d265 FRAME_DIFF: read (CHARTER appendix L401–L412: R is not the focus; structural vs wording; approval before the node; smokes on the login node; login-node GPUs for small signed runs; active admin runs the pipeline; one pass per directory per task)
RULINGS: BEST_STEP L9 "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level" — obeyed (η's and s_A capped at the labelled k32 estimate, L23; no fraction of R as a step input; ρ̂₃₂/2 is used only as a bug-search trigger, L38). BEST_STEP L21 "No damping value, radius or fraction as an input. ... no partial sum is a result" — obeyed (order 1 named a truncation, L24). BEST_STEP L191 "Anything about more than one step or about the final loss" — obeyed (L2: one step only; end loss not predicted; F17 carried, L9).
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1639_active-admin_D3-o4-scale-on-soap-rev2.md
DECISION: whether the next design derives its scale by O4
AUTHOR: active_admin:am2-proposer (fork)
QUOTE: bs_optimizer/active/inbox/2026-11-30_1639_active-admin_D3-o4-scale-on-soap-rev2.md | B → m isolates the batch operator; m → D isolates the gradient estimate (memory)
- md5 verified: bde60c8a8030b1564285a3722d597f17 (committed bd9d265).
- R-H0p: PASS. Readings in BEST_STEP terms: η*_B, η*_m, η*_D are order-1 (Φ₁) scales along u, a truncation (L24); η*_D/η*_m on set D are "the set-D Φ₁ reference, a stand-in, never d*, never full-data" (L22); s_A is the real-loss line optimum along u capped at the k32 estimate, "membership in R by estimate only" (L23); non-finite → class (i) "left R or unclassified", never "inside R" (L38); r_lin reported, never a cap (L23); no reference optimizer as a bar; §8 respected; single-problem label (L2, L42). No theory object is offered as a design option.
- Round-1 S1 (am2): FIXED in substance. η*_m = −m·u/(uᵀG_D u) shares its numerator with η*_B and its denominator with η*_D (L6), so B→m changes only the operator and m→D only the gradient estimate; routing (b-mem)/(b-op) follows (L10–L11). η*_m needs no extra product (L22). (u) undecided is a real outcome with its own trigger (L8). But see S1/S2 below: the rule built on it is ambiguous and its R values carry no error.
- New structural items checked: θ_585 third late state (L7, L21) OK; s_A capped at the same labelled ρ̂₃₂ (L23) OK; divergence class (i) with bug search only inside F21's factor-2 band (L38) OK and matches CHARTER L390 ("left R or unclassified", never "inside"); shared-batch bias of η*_B stated (L16).
- **S1 (STRUCTURAL): the branches are not mutually exclusive and have no precedence.** Each branch is "≥ 2 resolvable late states" on a different inequality (L9–L12). Example: R(η*_B) = 0.6, R(η*_m) = 0.4, R(η*_D) = 0.7 at two states satisfies both (a) and (b-mem); R(η*_B) ≥ 0.5 with R(η*_D) < 0.5 satisfies both (a) and (c); different branches can also hold on different pairs of states. The decision is then not determined by the rule. Fix: state an order of precedence (or make the branches a partition, e.g. classify each resolvable state into one branch and take the branch held by ≥ 2 states, else (u)), printed by code (L38 "the branch printed by code").
- **S2 (STRUCTURAL): R has no error against the factor-2 precision.** Resolvability needs the gap ≥ 2 × its F-sampling SE (L6), so at a resolvable state the denominator's relative SE can be up to ~0.5, and R's own SE (numerator and denominator, paired on the same F) is never stated; the branch threshold is R = 0.5 at "factor 2 in R" precision (L13). Fix: compute R's paired F-sampling SE per state and scale (same F for all η, so differences are correlated), print it, and count a state for a branch only when its inequality holds by more than that SE; otherwise the state counts as not resolvable for that branch (which feeds (u)). SWARM_SETUP §3: an estimator without its error against the needed precision is a FAIL.
- R-H00: FAIL (S1, S2: the stated rule cannot determine the decision at the stated precision). Decision named (L5), effort small (L13), stop (L13), and the decision value is real (routes to O4 training stage, D4/D6, operator item, or fixed rate).
- R-H0a–c as proposer / Needed?: PASS (L15–L18; E2 shared-batch bias stated; A5/F17, OH1 jvp, P1, OH4, OH6 distinguished).
- R-H5: PASS (Lookups L44–L46; differences stated, L18). R-H6: PASS (O4, O5, E10, E11 cited; constants disclosed: 0.5 line, 1e-4 floor KG1, ≥ 5 of 6; interim).
- R-H8: PASS. Proposer predictions are numbers (L27). Cost checked: replays (105+305+545+585) × 4.14 F = 6.38e3 F; s_A grids 4 × 46 × 32 F = 5.89e3 F; ρ̂₃₂ 6 × 106 F = 636 F; scores 6 × 5 × 64 F = 1.92e3 F; ≈ 1.48e4 F + D terms ≈ 2.5e12 flops (L30) consistent. η*_m adds no products (L22). Conditional seeds 6, 7 costed (L42).
- R-H10: PASS. CHARTER L412 quoted (L33): one login-node GPU lane via the lane's check_repro and runq, no node; CPU smoke first (L35); RUN PLAN with pass/stop markers and code-rule dependencies (L34–L38).
- R-H13: PASS (d3_repro, L36). R-H14: PASS (new item, child of DSCOUT). R-S3: PASS (one lane, one seed).
- WORDING (never blocks): W1 L38 "if η ≤ ρ̂₃₂/2 ... also INVESTIGATE": say which η (any of the three, or s_A) and that the bug search is a check of the code, not a reading of R. W2 L9 "≥ 5 of 6 states" counts all states, resolvable or not — say so deliberately.
R-H00: FAIL
SIGN gate=D3 role=active rule=R-H00 verdict=FAIL by=active_admin:am2 contract_md5=bde60c8a8030b1564285a3722d597f17 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: BLOCK
SIGN gate=D3 role=active rule=ROW verdict=BLOCK by=active_admin:am2 contract_md5=bde60c8a8030b1564285a3722d597f17 items=R-H00
CONSOLIDATED: PENDING (active blocks on S1, S2; theory tm3, closed cm, knowledge km2 notes on bde60c8a not yet present)

## Active row, rev 3 (signer fork of am3; not the proposer), 2026-11-30
RULES_AT: 1708912 HEAD: 5bef1fe FRAME_DIFF: read (CHARTER appendix "One login node for the whole swarm", 5bef1fe; Login-node GPUs reworded to the swarm's current login node)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1645_active-admin_D3-o4-scale-on-soap-rev3.md
DECISION: whether the next design derives its scale by O4
AUTHOR: active_admin:am2-proposer (fork)
Scope: rev 3 (md5 9de90d0911b2b5c44712e85a91018aef, commit 0107708) against rev 2 (bde60c8a). Theory tm3, closed cm, knowledge km2 PASSed rev 2; under "One pass per directory per task" (CHARTER appendix) they are not re-briefed and their SIGNs stand.
RULINGS touched: L9/L19 "The only cap is the edge of the region of convergence" — obeyed: ρ̂₃₂ is "[labelled estimate of the edge of R]" (L6), s_A "membership in R by estimate only" (L26), "Never 'inside R'" (L36). L21 "No damping value, radius or fraction as an input" — obeyed: the ρ̂₃₂/2 rule triggers only INVESTIGATE, "a check of the code, not a reading of R" (L36). L191 (§8) — obeyed: "One step only; end loss not predicted" (L2). L23 metric on all the data — obeyed: η*_D "[set-D Φ₁ reference, a stand-in]" (L6).
- R-H0p (whole of rev 3): PASS. Measurements (L6): η*_B, η*_m, η*_D are O4 order-1 scales from different estimates, each labelled (estimate / mixed / stand-in); s_A the real-loss line optimum on set A, capped; ρ̂₃₂ a labelled estimate. Readout (L7): R = N/Dn on common F, with SE_R. Cap-set rule (L8): "where η and s_A are both cap-set, R = 1 by construction; such a state counts for (a) labelled 'cap-set (at ρ̂₃₂)' ... and does not count for (b-mem), (b-op) or (c), which then compare caps, not scales" — the cap is the theory's edge (CHARTER L386), reading the capped step for (a) is the design's own step (tm3 rev-2 W2), and excluding it from the diagnostic branches is what tm3 W2's reasoning implies. Divergence (L36): non-finite loss → class (i) "left R or unclassified"; non-finite diagnostic → code defect (CHARTER L390). Predictions labelled "proposer, facts-based" (L28). No bar, no fraction, no §8 claim, no estimator called the theory's object. η*_B's bias from sharing step k's batch with m is stated (L19, E2).
- Round-2 S1 (precedence): FIXED. L9 "Rule, applied in this order; the first that holds is the decision", list (u), (a), (b-mem), (b-op), (c), "6. Otherwise (u)" (L10–L15); "≥ 2" defined as "resolvable late states that count on the stated side" (L9). The rev-2 overlaps ((a)&(b-mem), (a)&(c)) now resolve by order; every outcome lands in one branch.
- Round-2 S2 (error of R): FIXED. L7 "SE_R from the paired per-sequence differences on F (delta method ...), plus the η's set-D SE propagated", and "a state counts on a side of 0.5 only if R ± 2 SE_R lies wholly on that side, and is otherwise indeterminate"; precision L16 "factor 2 in R (0.5 the line, read only outside 2 SE_R)". The factor-2 precision is now read with its error.
- Scope of the rev-3 changes: CHANGES items 1–2 (STRUCTURAL) are the active row's S1/S2 (with tm3 W3, which asked for exactly the precedence); item 3 is WORDING (cites, labels, tm3 W1/W2, km2 N1/N2, cm W5, am2 W1/W2), checked against the diff: classification correct. The cap-set exclusion (L8) is inside tm3 W2's stated reasoning and the S1 counting fix; no new structural change touches another row. Flag for the code trace only: tm4 confirms L8 in code at R-H1b.
- R-H00: PASS. Decision named (L5); the precedence and SE_R make the rule decide at the stated precision (L7, L9–L16); stop "the table per state and the branch printed by code" (L16); effort small (L16, cost L32); decision value real (routes O4 scale to a training-stage contract, or to D4/D6, an operator item, or the fixed rate).
- R-H0a–c (proposer check) and Needed?: PASS. Block present (L18–L21): PARTLY_ANSWERED (O4, O5, E2, E10, E11; not decided: η* against the real optimum here and the m/G split), PARTLY_MEASURED (F3, F16, A5 stage-1 seed-5 rows with why re-read, F19, F20, F21, KG1, KG2; "η* along SOAP's step: not measured"), NOT_DONE_BEFORE (A5, OH1 jvp arms, P1, OH4, OH6; differences stated).
- R-H5: PASS. Lookups (L42–L43) present; differences from A5 (capped s_A, common F, m/G split) stated (L20–L21).
- R-H6: PASS. O4 (exact for Φ₁), E2, E10, E11 cited; facts F3, F16, F19, F20 say SOAP's s = 1 sits below its line optimum late; the change is O4's computable scale. No underived constant enters the decision (0.5 line and 2 SE are the stated precision, not design constants).
- R-H8: PASS. Predictions as numbers (L29); cost: replays (105+305+545+585) × 4.14 F = 6.4e3 F, grids ≈ 5.9e3 F, ρ̂₃₂ 6 × 106 F, total ≈ 1.5e4 F + D terms ≈ 2.5e12 flops, 10–15 min one GPU (L32) — consistent. Per-flop case: the decision gates a scale costing +0.48–0.72× SOAP per step (L5).
- R-H10: PASS with WORDING W1. CPU smoke first on the login node (L35), lane check_repro, runq, RUN PLAN with pass/stop markers and code-rule order (L35–L36), non-finite classified. L35 still quotes the superseded wording "on whichever login node has a free GPU"; at HEAD (5bef1fe) the run is on the swarm's one current login node, scheduled by the coordinator after the owner's yes for that GPU run.
- R-H13: PASS (lane check_repro `REPRO OK` before d3_repro's own check, L35).
- R-H14: PASS (new item, child of DSCOUT; L43).
- R-S3: PASS (one script, one lane, 6 states; seeds 6–7 only on branches (a)/(b-mem)/(b-op), L40).
- WORDING W1 (R-H10): replace the L35 quote with the "One login node for the whole swarm" rule; say the login-GPU lane runs after the owner's yes, scheduled by the coordinator.
- WORDING W2 (R-H00): in (a)'s "ΔL_F(η*_B) ≥ ΔL_F(1) at ≥ 5 of all 6 states", print N with SE_N per state and say the sign is read without the 2-SE rule on purpose (conservative: noise can only block (a)).
R-H00: PASS
SIGN gate=D3 role=active rule=R-H00 verdict=PASS by=active_admin:am3 contract_md5=9de90d0911b2b5c44712e85a91018aef items=R-H00,R-H0p
ROW: PASS
SIGN gate=D3 role=active rule=ROW verdict=PASS by=active_admin:am3 contract_md5=9de90d0911b2b5c44712e85a91018aef items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
Consolidation check: theory tm3 ROW PASS (no STRUCTURAL finding; W1–W3, code conditions), closed cm ROW PASS (no STRUCTURAL; W5), knowledge km2 ROW PASS, all on bde60c8a; their PASS stands for rev 3 (one pass per directory per task; gate v6 accepts a SIGN on any committed version). No STRUCTURAL finding of any row is open.
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=D3 role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:am3 contract_md5=9de90d0911b2b5c44712e85a91018aef items=R-H00
CARRY-TO-RUN-NOTE: (1) am3 W1: one current login node; login-GPU lane after the owner's yes, coordinator-scheduled. (2) am3 W2: print N and SE_N per state for (a)'s 5-of-6 sign test; sign read without 2 SE deliberately. (3) tm3 code conditions (rev-2 note): u normalised before the root test; cap-set flags per arm and for s_A; precedence in code in the listed order; SE_R printed; TF32 off; tm4 confirms the L8 cap-set exclusion in the R-H1b trace. (4) RUN lines: none yet; they come from the code note for d3_smoke_cpu → d3_repro → d3_states → d3_onestep with the markers of L35–L36 (bench/d3_scale.py to be written and code-audited).
