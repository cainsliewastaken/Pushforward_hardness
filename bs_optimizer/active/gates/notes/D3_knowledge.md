# D3 — knowledge admin note, round 1 (rev 1, md5 aa534f3be46716351ba87835c105c879)
Auditor: knowledge_admin:km2 (fork of the calibrated knowledge master; ROSTER fd981f1). Brief: COORD term 2 (socket 1946880), four-admin audit round 1, child contract of DSCOUT. Contract: bs_optimizer/active/inbox/2026-11-30_1622_active-admin_D3-o4-scale-on-soap-rev1.md (md5 verified).

RULES_AT: 1a605cf HEAD: d17b696 FRAME_DIFF: read
Frame diff since 1a605cf: CHARTER +9 lines (owner answers incl. L401 "R is not the focus", L402 structural vs wording, L408 single-problem, L409), SWARM_SETUP +12 lines; none changes this row's items.

## RULINGS (BEST_STEP, verbatim, with line numbers; obeyed?)
- L9: "The best step is the lowest-loss step inside the region of convergence $R$ … The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." — Obeyed in the decision (contract L18: "No fraction of R is a design option"; O4 labelled order 1, a truncation). **Not obeyed in the run plan's divergence rule (L33), see R-H0p.**
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — Obeyed: η* is O4's order-1 scale, labelled "[exact for Φ₁; R dropped]" and "Truncations: order 1 (O4)" (L19); η*_D is "a stand-in, never d*" (L16).
- L24: the best step is "a theoretical object that can't ever be computed. its just the guide for design decisions" — obeyed.
- §8 L191: "Anything about more than one step or about the final loss." — Obeyed: "one step only; end loss not predicted (BEST_STEP §8 L191; F17)" (L2).

## R-H0p: FAIL
Restated in BEST_STEP terms: u is SOAP's own step (a stand-in direction); η*_B and η*_D are O4's closed-form minimisers of Φ₁ along u (order-1 truncation, R dropped) on the batch and on D; s_A is the real-loss line optimum along u on set A (a stand-in, not d*); R(η) is a ratio of one-step decreases on F. The three branches are design decisions, not theory claims; the theory allows all three. The cap is the edge of R, estimated, never an option (L18). Reference optimizers are not a bar. All of this passes.
The fail is the divergence rule in RUN PLAN step 4 (L33): "stop: non-finite (classify: η above r_lin → \"may have left R\"; else a software bug, owner ruling CHARTER L390)". This classifies a step as inside R, and its divergence as a software bug, from r_lin alone. The owner's ruling (CHARTER L390) is: "A step that may have left R (R known only by estimate, with no error bound) is classified \"left R or unclassified\", never \"inside\"." r_lin is a linearised batch estimate. F21 measures it above the order-32 reference by up to 2.036× on CE (median 1.158, 1 of 40 out of [1/2, 2]) and up to 28.15× on MSE along the GN direction. So "η below r_lin" does not establish inside R; between r_lin/2 and r_lin the step may have left R. closed/SUMMARY L24 also forbids "use of the linearised, batch-only estimate of R as R, as a cap or as a constraint". **STRUCTURAL (code stop rule), small fix:** below the estimate, a non-finite value is a software bug only where η lies inside the estimate's stated error band. Either use F21's factor 2 (η ≤ r_lin/2), or use the k32 batch root test, which P1 chose (F21: CE k32 within [1/2, 2] at all 40 points). Otherwise it is "unclassified (estimate)". Use the same wording for the L18 label: an η below r_lin is "inside the estimate", never "inside R".

## R-H0b: PARTLY_MEASURED — PASS (verdict right; citations below)
Searched: knowledge/ (F3, F9, F10, F16–F21, KG1–KG3, FL1), RUNS.md (eta_star / O4 along SOAP: none; OH1 logs η* along OH1's own direction only), active/inbox (no O4-on-SOAP measurement except the scout revisions), closed/ (A5 → F16/F17; OH4, OH6 on hold). η* along SOAP's step is not measured; the gap s=1 → s_A is measured (F3, F16, F20). The contract states its difference from A5/F17 (a computable scale, early and late, one step only; F17's end-loss result not contradicted, since no end-loss claim is made).
Checked numbers: F3 "s_line 1.9–8 at k ≥ 505" ✓ (CE 0.02); F16 "s_A > 1 throughout after k_x = 495" ✓; F20 corner a θ_150 s_A 0.527, ΔL_F 0.001883 ✓, θ_500 s_A 1.894, 0.000984 ✓; SOAP s=1 3.24e-4 (F18/F20 3.2356e-4) ✓, 8.72e-4 (F20 8.715e-4) ✓; F10 ρ̂ ≈ 2.5 ✓; F21 r_lin CE median 1.158 ✓.
WORDING:
- W1. "F18 (order 1 misses the real loss at SOAP's step by 3.21e-4 …, order 2 within 3.2e-6)" (L11), and "the order-1 miss of F18" (L22): these are F19's numbers (F19: "n = 1: 3.21e-4; n = 2: 3.20e-6"). Cite F19. (F19 is the order-n series against L_D at SOAP's step; O4's η* is a different object, Φ₁'s minimiser, so the link to R(η*) < 0.5 at θ_150 is a judgement, not that fact.)
- W2. KG1 and KG2 are not cited. KG2: F20's corner-a values come from the TF32-off draw path; a1late_state.py draws under TF32 on. The step-2 repro (F20 corner a to 1e-6) guards θ_150 only, so require d3_scale.py to draw D, A and F with TF32 off (as a1s3_split.py) and log allow_tf32. KG1: at θ_500 the gap ΔL_F(s_A) − ΔL_F(1) = 0.000984 − 0.0008715 ≈ 1.1e-4, at KG1's 1e-4 reading floor. R is then probably "not resolvable" there (the contract's own SE rule handles it), see fix 2 for what this does to branch (a). Say so in the predictions.
- W3. F21 r_lin is cited without its label: F21 marks r_lin "(excluded)" (max 2.036, out 1 on CE; MSE GN max 28.15). Cite with the label, or use k32 (see R-H0p).

## R-H0b+: FAIL (same root as R-H0p; one fix clears both)
The design's edge estimate is r_lin, while the knowledge base records r_lin as excluded and F21 measures its error (factor up to 2.036 on CE along these directions; P1's choice was k32). At late states the predicted η*_B (1.1–3.0 at θ_500) and s_A 1.894 lie where 1/ρ̂ ≈ 0.4 per unit step (F10). So η ≈ 2.5–3 reaches the estimate's edge, and the estimator's error decides the classification there. The error is not stated against the precision the classification needs. Other estimators: η*_B uses SOAP's bias-corrected m. Note for the code audit: the F5 code check found diag.py one correction step off (exponent step − 1 vs step); d3_scale.py should use published soap.py's count (immaterial at k ≥ 105: ≤ 2e-6 relative, F5). The predictions are consistent with F3, F16 and F20 (η*_B ranges bracket s_A).
Cost against FL1 (F = 150994944 flops; SOAP 4.14 F/step): replays (105 + 305 + 545) × 4.14 F = 3954 F ✓ (≈ 3.9e3); grids 3 × 46 × 32 F = 4416 F ✓; per state 2 JVPs ≈ 6 F, D terms 3 × 1024/32 = 96 F, scores 4 × 64 = 256 F → 5 × 358 = 1790 F; total ≈ 1.02e4 F ≈ 1.5e12 flops ("≈ 2e12" is a rounded upper figure ✓). The design cost "+0.48–0.72× SOAP/step" is 2–3 F / 4.14 F ✓ (FL1 §5: OH1's jvp part 3.0 F). 1 F = 1.51e8 flops cited from bso.py:53–54 ✓; cite [FL1].

## Rule check (found while checking KG1; for the active and theory rows too)
The rule (L6) needs "R(η*_B) ≥ 0.5 at ≥ 2 of the 3 late states (k ≥ 500)", but the five states listed (L15) are θ_105, θ_150, θ_305, θ_500 and θ_545, so only **two** are at k ≥ 500. If θ_500 is "not resolvable" (KG1 gap ≈ 1.1e-4), branch (a) cannot be reached at all. **STRUCTURAL (decision rule):** name a third late state (for example θ_585 replayed by a1late_state.py), or restate the rule over the two that exist and say what happens when one is not resolvable.

## Rest of the row
- R-H2: FAIL (same item): "else a software bug" reads the r_lin estimate as R. Elsewhere estimates are labelled ("rough labelled estimate", "may have left R (estimate)").
- R-H11: PASS. "1 seed, 5 states, CE, single-problem, preliminary" (L37); seeds 6 and 7 are added before any adoption (branch a/b).
- R-H12: PASS with WORDING W4. State files cited with md5 prefixes; both exist (theta_150.pt in bso_A1s1a_pilot/tensors/, theta_500.pt in bso_A1s3_r1/state500/tensors/); replay check against F1c's json; check_repro → REPRO OK; manifest md5s. W4: add to the RUN PLAN that the provenance records d3_scale.py's md5, the commit and clean tree, PROVENANCE UNCHANGED and the output md5s, as the other wrappers do.
- R-H14: PASS. New item (child of DSCOUT).
- R-S1: PASS ("weight-basis" not misused; no "curvature" for GN).
- R-S2: PASS.

## Required fixes (for BLOCK)
1. **STRUCTURAL (small; code stop rule):** RUN PLAN step 4 and L18. Classify a non-finite value as a software bug only inside the edge estimate's stated error band: η ≤ r_lin/2 by F21, or use the k32 batch root test (F21, P1's choice). Otherwise label it "unclassified (estimate)". Never call η below r_lin "inside R" (CHARTER L390; closed/SUMMARY L24).
2. **STRUCTURAL (decision rule):** branch (a) counts "≥ 2 of the 3 late states (k ≥ 500)", but the plan has only two (θ_500, θ_545). Add a third late state, or restate the count, including the case where one state is not resolvable (KG1).
3. WORDING W1: F18 → F19 for the order-1/order-2 miss.
4. WORDING W2: cite KG2 (TF32-off draws for D/A/F, flag logged) and KG1 (θ_500 gap ≈ 1.1e-4, likely not resolvable).
5. WORDING W3: cite F21's r_lin with its "excluded" label and errors.
6. WORDING W4: provenance plan: d3_scale.py md5, commit and clean tree, PROVENANCE line, output md5s.
A delta check of fixes 1–2 is enough.

QUOTE: bs_optimizer/knowledge/soap/FACTS.md | on CE order 24 or 32 on the batch stays within a factor 2 of the reference at all 40 points
DECISION: whether the next design derives its scale by O4 (cost +0.48–0.72× SOAP/step, DSCOUT rev 2 cost line) and gets a training-stage contract (D3 stage 2)
R-H0b: PARTLY_MEASURED
SIGN gate=D3 role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km2 contract_md5=aa534f3be46716351ba87835c105c879 items=R-H0b
ROW: BLOCK
SIGN gate=D3 role=knowledge rule=ROW verdict=BLOCK by=knowledge_admin:km2 contract_md5=aa534f3be46716351ba87835c105c879 items=R-H0p,R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

## Round 2 (rev 2, bde60c8a8030b1564285a3722d597f17; brief from active_admin:am2, socket 13880) — knowledge_admin:km2

RULES_AT: 1a605cf HEAD: 7369b01 FRAME_DIFF: read
Frame diff 1a605cf..HEAD: CHARTER +12, SWARM_SETUP +13 lines (process rules: audit pipeline run by the active admin, structural/wording rounds, run plans, login-GPU rule L412, miss routing). None changes BEST_STEP, the rubric rows or the R-H0p frame. Contract md5 verified (md5sum = bde60c8a8030b1564285a3722d597f17).

RULINGS:
- BEST_STEP §0 l.9 "The only cap is the edge of R. There is no ball, damping, radius, fraction or trust level" — obeyed: "Every η and the s_A grid … are capped at ρ̂₃₂(u)", labelled "a labelled estimate"; "No fraction of R" (rev 1 wording) dropped with the r_lin cap; the ρ̂/2 band is a bug-search trigger, not a step rule.
- BEST_STEP §1 l.21 "No damping value, radius or fraction as an input … no partial sum is a result" — obeyed: O4 is "exact for Φ₁, R dropped", Φ₁ a truncation; η*_D/η*_m called "the set-D Φ₁ reference, a stand-in, never d*".
- BEST_STEP §8 l.191 "Anything about more than one step or about the final loss" — obeyed: "One step only; end loss not predicted (BEST_STEP §8 L191; F17)"; branch (a) carries F17 as a condition.
- Owner ruling CHARTER L390 (divergence inside R is a bug; a step that may have left R is never "inside") — obeyed: "any non-finite → class (i) 'left R or unclassified' (E10 item 5); if η ≤ ρ̂₃₂/2 … also INVESTIGATE …; never 'inside R'".

R-H0p (whole rev 2): PASS. Options (a), (b-mem), (b-op), (c), (u) are readings of measured R(η) along SOAP's own step; none treats R, the cap, the gain or a reference optimizer as a design option; no end-loss theory claim; stand-ins named ("set-D Φ₁ reference, a stand-in, never d*, never 'full-data'"; s_A "membership in R by estimate only"); (c) "not a closure of the O4-scale line".

Round-1 findings against the diff:
- Fix 1 (STRUCTURAL, divergence rule): FIXED. Rev 2: "Stop: any non-finite → class (i) 'left R or unclassified' (E10 item 5); if η ≤ ρ̂₃₂/2 (inside F21's factor-2 band) also INVESTIGATE (bug search before any result of this code is used, CHARTER L390); never 'inside R'." and "r_lin is reported, never used as a cap (closed/SUMMARY L24–L26; F21 '(excluded)')". Matches F21: "on CE order 24 or 32 on the batch stays within a factor 2 of the reference at all 40 points" (k32 CE out 0, max 1.829). The default is never "inside", so it obeys L390 even though ρ̂_ref is itself an estimate (F21: "never R").
- Fix 2 (STRUCTURAL, reachability): FIXED. Rev 2: "late states k ∈ {500, 545, 585}; '≥ 2' counts resolvable late states only"; resolvable needs "≥ 2 × its F-sampling SE and ≥ 1e-4 nats (KG1 floor)"; outcome "(u) undecided if fewer than 2 late states are resolvable (θ_500's gap ≈ 1.1e-4, KG1: likely not resolvable)". θ_585 is producible: replayed by a1late_state.py from F1c seed 5 (600 steps), with "held-out at k equal to F1c's json exactly". Gap check: F20 corner a at θ_500, 0.000984 − 8.715e-4 = 1.125e-4, at KG1's floor; F3 (rate 0.02) and F16 (s_A > 1 after k_x 495) make resolvable gaps at 545/585 plausible, so (a)–(c) are reachable; (u) covers the rest.
- W1 F18 → F19: FIXED ("F19 (order 1 misses the real loss at SOAP's step by 3.21e-4 at θ_150, order 2 within 3.2e-6)"; matches F19 3.21e-4 / 3.20e-6).
- W2 KG2: FIXED ("D, A, F drawn with TF32 off, flag logged (KG2)"; KG2 listed in Facts).
- W3 KG1 for θ_500: FIXED (resolvable rule and (u) cite KG1).
- W4 r_lin label: FIXED ("F21 (rough R: r_lin '(excluded)', CE median 1.158, max 2.036 against order 32 …)"; matches F21's table).
- W5 provenance plan: FIXED ("d3_scale.py md5, commit, clean tree, PROVENANCE UNCHANGED, output md5s").

am2's label checks:
- F17: carried as a condition of (a) ("that contract states how it avoids F17's result (one-step optimum, higher end loss)"); end loss not predicted. PASS.
- F20: corner a values (s_A 0.527, 0.001883; 1.894, 0.000984; s = 1 3.24e-4, 8.72e-4) match F20 (0.001883, 0.000984, 3.2356e-4, 8.715e-4 rounded); "1 seed except F16" in Lookups; the edge-bound and corner-c labels concern corners b–d and O, which D3 does not use. PASS.
- F21: r_lin "(excluded)", k32 within factor 2 on CE; F21 is "estimate-relative … preliminary" — the 1-seed label is in Lookups; the "estimate-relative" label is not repeated (WORDING N1).
- Set D: "set D (1024 sequences as F20): the set-D Φ₁ reference, a stand-in, never d*, never 'full-data'" with TF32 off (KG2): obeys KG1/KG2. The seed (31001, as F20) is not stated (WORDING N2).

R-H0b: PARTLY_MEASURED — η* along SOAP's step not measured (rev 2: "RUNS, observations, FACTS searched"; confirmed: no η* along SOAP's own step in knowledge/; OH1's jvp arms ran along OH1's direction, ON_HOLD L13, L26, L42–50, as rev 2 says).
R-H0b+: PASS — the cap estimator is F21's chosen k32 batch root test with its measured factor-2 band stated; predictions for η*_B (0.3–0.9 at θ_150 vs s_A 0.527; 1.1–3.0 at θ_500 vs 1.894) bracket the measured s_A.
R-H2: PASS ("a labelled estimate"; "never used as a cap"; "never 'inside R'").
R-H11: PASS ("Labels: 1 seed, 6 states, CE, single-problem, preliminary"; "not a closure").
R-H12: PASS (provenance plan as above; states by manifest md5s; OUT path given). Cost recheck against FL1: replays 1540 × 4.14 F ≈ 6.4e3 F; grids 4 × 46 × 32 F ≈ 5.9e3 F; ρ̂₃₂ 6 × 106.3 F ≈ 640 F; ≈ 1.3e4 F + per-state terms ≈ 1.5e4 F ≈ 2.3e12 flops (F = 150994944) — matches "≈ 2.5e12 flops".
R-H14: PASS (new item, child of DSCOUT; no move).
R-S1: PASS. R-S2: PASS.

New findings (WORDING only, for the author; no round needed): N1 add F21's "estimate-relative" label where F21 is cited; N2 state set D's seed (31001, as F20).

VERDICT: PASS (knowledge row). Both round-1 STRUCTURAL findings and all five WORDING findings fixed.

QUOTE: bs_optimizer/knowledge/soap/FACTS.md | on CE order 24 or 32 on the batch stays within a factor 2 of the reference at all 40 points
DECISION: whether the next design derives its scale by O4 (+0.48–0.72× SOAP per step, DSCOUT rev 2) and gets a training-stage contract
R-H0b: PARTLY_MEASURED
SIGN gate=D3 role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km2 contract_md5=bde60c8a8030b1564285a3722d597f17 items=R-H0b
ROW: PASS
SIGN gate=D3 role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km2 contract_md5=bde60c8a8030b1564285a3722d597f17 items=R-H0p,R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2
