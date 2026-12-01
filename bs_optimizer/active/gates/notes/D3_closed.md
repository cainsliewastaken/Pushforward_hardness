# D3 (O4's scale along SOAP's own step, rev 1) — closed admin master fork (closed_admin:cm), 2026-11-30, first round
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1622_active-admin_D3-o4-scale-on-soap-rev1.md, md5 aa534f3be46716351ba87835c105c879 (checked, 41 lines). Brief: COORD term 2 (socket 1946880, checked against ROSTER.json at HEAD 5da97ce).
RULES_AT: 1919c28 HEAD: d17b696 FRAME_DIFF: read
(Frame diff 1919c28..HEAD: CHARTER appendix +12 (L401 "R is not the focus", L409, "Structural vs wording vs code"), SWARM_SETUP +29 (§0c, structural/wording rule). Applied: findings marked STRUCTURAL (blocks) or WORDING (never blocks). node/note_lint.py absent at HEAD; not run.)

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim; source $SCRATCH/hn_logs/held/masters/closed/RULINGS.md)
- L9: - **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
- L19: - Definition: "its the best step within the radius of convergence." The region can be open: "we can just take the limit or the supremum. gradient descent is also only valid on the same open set". The only cap is the edge of the region of convergence: "there should be no ball or anything similar". The output weights are free.
- L21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
- L24: - Status: the best step is "a theoretical object that can't ever be computed. its just the guide for design decisions". The infinite series fits the whole space; practical optimizers are compared with the expansion truncated where appropriate, since no momentum or preconditioner models all the higher-order terms. That is a limit of computation, not of the theory.
- L191: - Anything about more than one step or about the final loss.
Obeyed? L9/L19/L21: obeyed for the step — no fraction or radius input ("No fraction of R is a design option", contract L18); η is not capped by a fraction. NOT obeyed in the divergence reading: an estimate of the edge (r_lin) is used as the boundary of R (below). L24: obeyed (O4 is an order-1 truncation, labelled, L19). L191: obeyed ("one step only; end loss not predicted", L2; F17 cited).

## R-H0p (premise, whole contract)
1. Question (L2): how much of the s = 1 → s_A gap along SOAP's own step O4's closed-form η* recovers, and whether a shortfall is the order-1 truncation or the batch estimate. In BEST_STEP terms: O4's η* minimises Φ₁ with R dropped [truncation] (DESIGN O4; ESTIMATORS E10 item 3, E11); a measurement of a stand-in against a real-loss line optimum, one step. Allowed.
2. Branches (L6): (a) stage-2 contract, (b) route to memory (D4, D6), (c) keep the fixed rate. Design routing on a preliminary one-step measurement; no bar (SOAP's s = 1 is the zero of R, not a threshold to beat), no closure language. Allowed. (WORDING W3 below on (c).)
3. η*_D "the full-data Φ₁ reference, a stand-in, never d*" (L16): allowed, labelled.
4. **Divergence reading (L33): "stop: non-finite (classify: η above r_lin → "may have left R"; else a software bug, owner ruling CHARTER L390)", with L18 "every η is compared with r_lin(u) (F21, rough labelled estimate of the edge of R …)".** r_lin is the linearised source rate, F2's edge_lin object ("the largest linearised source rate of the actual step on the training batch", FACTS F2), an estimate with no error bound; F21 shows it overstates the order-32 reference (CE median 1.158, max 2.036; MSE-GN max 28.15) and lists it "(excluded)". Reading every non-finite with η ≤ r_lin as "a software bug" treats η ≤ r_lin as known inside R. ESTIMATORS E10 item 5 class (i) (L104): where "R is known only by an estimate without an error bound at that step … the verdict is "left R or unclassified", never "inside"". The owner's bug ruling (CHARTER L390) applies to "a step inside R" / "known to be inside R" (E10 class (ii)). So this reading rule takes an estimate for R. **FAIL — STRUCTURAL** (a decision/reading rule of the stop condition: it decides whether code results are withheld as a bug or reported as class (i)).
5. "No fraction of R is a design option" (L18), R kept out of the focus (CHARTER L401): allowed.

## R-H0c (first item): NOT_DONE_BEFORE — each stated difference checked against the record
- **A5 / F16 / F17 (contract L12, L41).** F16: real-loss line optimum s_A along SOAP's step on an uncapped grid, 3 seeds, "membership in R not checked" (FACTS L382–). F17: the oracle rescaling in the tail (1024 fresh sequences per step) raised the end loss, seeds 5, 7 admissible (FACTS L398–). D3: a computable one-JVP scale, one step, early and late states, read against s_A. Different object (computable η* vs oracle s_C), different question (one-step recovery vs multi-step end loss). Real; why it can change the answer is stated ("a scale the step can compute", L12). PASS. (Closes DSCOUT W1.)
- **F3 (L11):** "CE 0.02: s_line 1.9–8 at k ≥ 505" — matches FACTS F3 ("steps ≥ 505: s_line 1.9 up to 8"). PASS.
- **OH4 (L12):** diagonal weight-basis order-1 model (ON_HOLD OH4; F6 wrong sign 2 of 3). D3 uses the batch GN product along u, no diagonal. Real difference; OH4's settle conditions (several states, both losses, 3 seeds) are not claimed met, and D3 does not rest on OH4's model. PASS.
- **OH6 (L12):** T1 solve of SOAP's settings (ON_HOLD OH6; closed notes OH6 items 1–8). D3 is a per-step scale along u, not a settings solve; OH6's settle conditions are not touched. PASS.
- **Not cited (WORDING W1):** OH1 v2 / OH1-r3 / OH1 v4 already ran O4's η* (the `jvp` scale) along OH1's own direction over 600 steps (ON_HOLD L42–50: v2 "jvp+xfit", MSE "jvp 5.29/7.57/5.67", "line k=2 4.34/3.64/4.93 (beats jvp at every seed)"; OH1-r3 "order-1 jvp scale on separate sequences"), and P1 began as the "v2 MSE line>jvp gap" task (ON_HOLD L50). R-H0b mentions "OH1 logs eta_star along OH1's own direction" (L11) but "Tried before" (L41) omits them. The difference is real (SOAP's own step, one step, CE, against s_A); add the citation and the difference.
- **PC6 / P14-type pattern:** no end-loss theory prediction (L2: "end loss not predicted (BEST_STEP §8 L191; F17)"). Not that pattern. A2: its runs measured SOAP's own scale (F14, F15); no replaced-scale run on record. PASS.
- **closed/SUMMARY L26** ("No use of the linearised, batch-only estimate of R as R, as a cap or as a constraint"): r_lin is that object (F2 edge_lin; P1 rev 12.2 L21 "Candidate 1 (r_lin) is reported but excluded from the choice: closed/SUMMARY:24 forbids it as a cap"). D3 uses it "as R" in the classification of R-H0p item 4. Not cited. This is the same STRUCTURAL finding, recorded under R-H5 (closed record) and R-H0p (premise); the question itself is new, so R-H0c stays NOT_DONE_BEFORE.

## The row
- **R-H9: PASS.** No move to closed/; branch (c) "keep the fixed rate" is a routing choice for the next design, not a closure (labels L37: preliminary). WORDING W3: say in (c) that the O4-scale line is not closed and that (c) rests on 1 seed.
- **R-H14: PASS.** New item, child of DSCOUT (L1, L41); no move.
- **R-H5: FAIL — STRUCTURAL** (same finding as R-H0p 4): Lookups cite F21 as backing r_lin as "rough labelled estimate of the edge of R" (L18), but F21 lists r_lin "(excluded)" and its own choice was "none passes, so k32 stays"; closed/SUMMARY L26 is not cited. WORDING W1 (OH1 jvp arms, P1) and W2 (F18 cited for "order 1 misses the real loss at SOAP's step by 3.21e-4 at θ_150, order 2 within 3.2e-6" (L11) — those numbers are F19's series at SOAP's step, FACTS F19) are non-blocking.
- **R-H1: PASS with WORDING W4.** η*_D named a stand-in; G_B labelled "[truncation: loss to order 2 in the output change]". s_A at the new states comes from `a5_line.py`'s grid, which F16 runs with "no cap" and labels "membership in R not checked"; label s_A so in D3 too (the denominator of R).
- **R-H3: PASS.** "Truncations: order 1 (O4); batch for η*_B; CE only; one seed" (L19).
- **R-H4: PASS.** Published SOAP's own step at F1c settings (L15–16); no per-flop comparison is made; states replayed with a held-out check against F1c's json.
- **R-H11: PASS.** "Every result: 1 seed, 5 states, CE, single-problem, preliminary" (L37); F16's 3 seeds labelled.

## Findings
- **S1 (STRUCTURAL; R-H0p, R-H5; contract L18, L33).** r_lin (F2's linearised, batch-only edge_lin; closed/SUMMARY L26) is used as the boundary of R in the divergence classification: non-finite with η ≤ r_lin → "a software bug". Fix (minimal): classify every non-finite as E10 class (i) "left R or unclassified" unless the step is known inside R; report η against r_lin and against the batch k24/k32 root test (F21: CE within factor 2 of the order-32 reference at all 40 points) as labelled estimates only; cite closed/SUMMARY L26 and F21's "(excluded)". A bug is still looked for (the stop marker stays), but the label is not "a software bug" by default.
- W1 (WORDING): cite OH1 v2 / OH1-r3 / OH1 v4 `jvp` (O4) arms and P1's origin in "Tried before", with the difference (SOAP's own step, one step, against s_A).
- W2 (WORDING): L11's "F18 (order 1 misses … 3.21e-4 … order 2 within 3.2e-6)" is F19.
- W3 (WORDING): branch (c) labelled 1 seed, preliminary, not a closure of the O4-scale line.
- W4 (WORDING): label s_A at new states "real-loss line optimum along u, membership in R not checked (F16)".

QUOTE: bs_optimizer/active/inbox/2026-11-30_1622_active-admin_D3-o4-scale-on-soap-rev1.md | stop: non-finite (classify: η above r_lin → "may have left R"; else a software bug, owner ruling CHARTER L390)
QUOTE: bs_optimizer/closed/SUMMARY.md | No use of the linearised, batch-only estimate of R as R, as a cap or as a constraint.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1622_active-admin_D3-o4-scale-on-soap-rev1.md | A5 (done; F16, F17) measured the real-loss line optimum by an oracle on 1024 fresh sequences
DECISION: whether the next design derives its scale by O4 (cost +0.48–0.72× SOAP/step, DSCOUT rev 2 cost line) and gets a training-stage contract (D3 stage 2), or keeps SOAP's fixed rate schedule, or (if only the full-data η*_D recovers) routes the gap to the memory candidates (D4, D6).
R-H0c: NOT_DONE_BEFORE
SIGN gate=D3 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=aa534f3be46716351ba87835c105c879 items=R-H0c
ROW: FAIL
SIGN gate=D3 role=closed rule=ROW verdict=FAIL by=closed_admin:cm contract_md5=aa534f3be46716351ba87835c105c879 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11


# D3 rev 2, round 2 (closed row) — contract bs_optimizer/active/inbox/2026-11-30_1639_active-admin_D3-o4-scale-on-soap-rev2.md, md5 bde60c8a8030b1564285a3722d597f17; closed_admin:cm fork, 2026-11-30
RULES_AT: 1919c28 HEAD: 17abf9b FRAME_DIFF: read
(Frame read: "Structural vs wording vs code", "R is not the focus" (CHARTER L401: a rough R estimate is enough where R is not the decision's object), "One pass per directory per task", "The active admin runs the audit pipeline". The brief came from active_admin:am2, socket 13880 = ROSTER active role.)

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim, from held/masters/closed/RULINGS.md)
- L9: - **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
- L21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
- L24: - Status: the best step is "a theoretical object that can't ever be computed. its just the guide for design decisions". The infinite series fits the whole space; practical optimizers are compared with the expansion truncated where appropriate, since no momentum or preconditioner models all the higher-order terms. That is a limit of computation, not of the theory.
- L191: - Anything about more than one step or about the final loss.
- L9 obeyed: every η and the s_A grid are capped at one labelled estimate ρ̂₃₂(u) (L23); no fraction, no ball; r_lin never a cap. L21 obeyed: order-1 O4 scales are labelled stand-ins ("set-D Φ₁ reference, a stand-in, never d*", L22), not results about the best step. L24 obeyed (truncated expansion used to compare a practical step). L191 obeyed: "One step only; end loss not predicted (BEST_STEP §8 L191; F17)" (L2); (a) carries F17's condition (L9).

## R-H0p (whole revision): PASS
- Question (L2): how much of the s = 1 → s_A gap along SOAP's own step O4's closed-form η* recovers, and whether a shortfall is order, gradient estimate or batch operator. One step, CE, labelled; allowed.
- Readout R(η) and resolvability (L6): a ratio of real-loss decreases on F against an F-sampling SE and the KG1 floor; no estimate called the quantity. Allowed.
- Three scales (L6, L22): η*_B (batch), η*_m (mixed: m over set-D curvature), η*_D (set D) — each an order-1 O4 value, "the set-D Φ₁ reference, a stand-in, never d*, never full-data"; truncation order 1 stated (L24). The mixed scale is a stand-in used only to split the gap; allowed.
- Branches (L8–L12): (u) routes nothing; (a) opens a training contract with F17's carried condition; (b-mem)/(b-op) route; (c) "1 seed, preliminary; not a closure of the O4-scale line". No bar, no closure, no §8 claim. Allowed.
- Capped reference (L23): s_A = "real-loss line optimum along u, capped at the k32 estimate (membership in R by estimate only)"; never called the best step. Allowed (E10 items 1–2; R-H1).
- Divergence rule (L38): "Stop: any non-finite → class (i) "left R or unclassified" (E10 item 5)"; an additional bug search when η ≤ ρ̂₃₂/2 is a precaution, and the text keeps "never inside R". Matches ESTIMATORS E10 item 5 and the owner's rulings (CHARTER L387, L390). Allowed. One step only, so the many-step class (iii) does not arise.

## Round-1 findings against the diff
- S1 (STRUCTURAL): FIXED. Rev 1's "η above r_lin → may have left R; else a software bug" is gone; rev 2 L38 defaults to class (i), and L23: "r_lin is reported, never used as a cap (closed/SUMMARY L24–L26; F21 "(excluded)")". F21 checked (knowledge/soap/FACTS.md F21 table: "r_lin (excluded)"; CE k32 "1.013, 1.829, out 0" = within factor 2 at all 40 CE points, as L17 says).
- W1 (OH1 jvp arms, P1): FIXED (L18, L46).
- W2 (F18 → F19): FIXED (L17: "F19 (order 1 misses the real loss at SOAP's step by 3.21e-4 at θ_150, order 2 within 3.2e-6)").
- W3 ((c) not a closure): FIXED (L12).
- W4 (s_A label): FIXED (L23, now with the cap).

## CHANGES classification (L48–L53): correct
Items 1–4 change arms, states, the reference and a stop rule: STRUCTURAL, as classed. Item 5 (labels, cites, a quoted rule, a bias label, provenance plan): WORDING, as classed. No misclassification.

## R-H0c on the structural changes: NOT_DONE_BEFORE
- Differences from A5/F17 (oracle line optimum, tail raised end loss), OH1 v2/r3/v4 `jvp` (O4 along OH1's own direction over 600 steps), P1, OH4, OH6 (L18) still hold with η*_m, θ_585 and the cap: none of them reads O4's scale along published SOAP's own step against s_A with the m/G split.
- θ_585 and the s_A grids at θ_105/θ_305/θ_545/θ_585 re-read cells A5 stage 1 already measured for seed 5 on the same F1c run: `$SCRATCH/hn_logs/bso_A5_line_r2/ce_s5.json` rows k = 105, 305, 545, 585 give s_A 0.789, 0.493, 2.368, 13.316 on A5's set A, uncapped (F16: "Line grid ... **no cap**"; labelled "the real-loss line optimum along SOAP's step (membership in R not checked)"), with LA1 − LA_sA = 1.86e-4, 7.23e-4, 2.39e-4, 1.84e-3. The re-reading is justified by the theory, since A5's s_A is uncapped and the cap is part of the target (E10 items 1–2; k = 585's uncapped 13.3 may lie past ρ̂₃₂) and is scored on the common set F; but the contract does not cite A5's per-state values or say why re-measuring changes the answer (R-H5 text) → W5 below. Not a structural repeat: the capped s_A is a different object.
- P7's late states and F20/P2 (θ_150, θ_500) are cited and reused, not re-measured (F20 corner a is a reproduction check, L36).

## The row
- **R-H9: PASS.** "(c) keep the fixed rate ... 1 seed, preliminary; not a closure of the O4-scale line" (L12); (u) "Nothing is routed" (L8).
- **R-H14: PASS.** "Movement: new item (child of DSCOUT). Stuck loop: no." (L46).
- **R-H5: PASS with WORDING W5.** Lookups present (L44–L46); the A5 per-state s_A at the four replayed states is not cited (above).
- **R-H1: PASS.** η*_B, η*_m, η*_D named; "the set-D Φ₁ reference, a stand-in, never d*, never "full-data"" (L22); s_A labelled capped estimate (L23); G_B "[truncation: CE G to order 2 in the loss]" (L22).
- **R-H3: PASS.** "Truncations: order 1 (O4); batch for η*_B; CE only; one seed." (L24); ρ̂₃₂ labelled (L23).
- **R-H4: PASS.** Published SOAP, CE 0.025, F1c run (L21); no per-flop comparison; F20 reproduction to 1e-6 (L36).
- **R-H11: PASS.** "1 seed, 6 states, CE, single-problem, preliminary" (L42); F16's 3 seeds labelled (L17).

## Findings
- No STRUCTURAL finding.
- W5 (WORDING): in R-H0b/Tried before, cite A5 stage 1's seed-5 s_A at θ_105/θ_305/θ_545/θ_585 (`bso_A5_line_r2/ce_s5.json`: 0.789, 0.493, 2.368, 13.316, uncapped, set A) and say why D3 re-reads them: capped at ρ̂₃₂ and scored on the common F. A5's uncapped gaps (LA1 − LA_sA 2.39e-4 at k = 545, 1.84e-3 at k = 585) also bear on the resolvability prediction (L27).

QUOTE: bs_optimizer/active/inbox/2026-11-30_1639_active-admin_D3-o4-scale-on-soap-rev2.md | Stop: any non-finite → class (i) "left R or unclassified" (E10 item 5)
QUOTE: bs_optimizer/active/inbox/2026-11-30_1639_active-admin_D3-o4-scale-on-soap-rev2.md | r_lin is reported, never used as a cap (closed/SUMMARY L24–L26; F21 "(excluded)")
QUOTE: bs_optimizer/closed/SUMMARY.md | No use of the linearised, batch-only estimate of R as R, as a cap or as a constraint.
QUOTE: bs_optimizer/knowledge/soap/FACTS.md | the real-loss line optimum along SOAP's step (membership in R not checked)
DECISION: whether the next design derives its scale by O4 (+0.48–0.72× SOAP per step, DSCOUT rev 2) and gets a training-stage contract; or the gap routes to memory (D4, D6) or to an operator item; or the fixed rate is kept.
R-H0c: NOT_DONE_BEFORE
SIGN gate=D3 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=bde60c8a8030b1564285a3722d597f17 items=R-H0c
ROW: PASS
SIGN gate=D3 role=closed rule=ROW verdict=PASS by=closed_admin:cm contract_md5=bde60c8a8030b1564285a3722d597f17 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
