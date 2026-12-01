# DSCOUT — active admin (am2, signing fork; not the author), 2026-11-30
RULES_AT: 1a605cf HEAD: 7737793 FRAME_DIFF: read
(Frame diff 1a605cf..HEAD: CHARTER +9 lines (L401 "R is not the focus"; L402 structural vs wording vs code; node rules; L409 owner answers incl. the 5W design-choice yes; "Do not optimize for one problem"), SWARM_SETUP +12. Read. No change to BEST_STEP, R-H0p or the active row.)

RULINGS:
- BEST_STEP L9: "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level" — obeyed: cap = edge of R by a rough labelled estimate, carried as a labelled lagged stand-in (L393, L401).
- BEST_STEP L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — obeyed: Thm 5W cited with its truncation mark (order 1, R dropped, kernel at θ); O4 is a scale rule, not called the best step.
- BEST_STEP L23: "No distributional form (no Gaussian) is assumed. No per-mode trust levels." — obeyed with the owner's L409 answer: 5W per-direction weighting labelled a design choice, not the theory's step; E3/E4 Gaussian constants and per-direction gains left as OWNER QUESTIONS 3–4.
- BEST_STEP L191 (§8): "Anything about more than one step or about the final loss." — obeyed: all gains one-step; "end loss not predicted".
- BEST_STEP L189 (§8): "The per-mode form of the expected residual for cross-entropy." — obeyed: 5W and pooled gains are per-tensor weight-basis, not χ_k.

CONTRACT: bs_optimizer/active/inbox/2026-11-30_1609_active-admin_design-scout-rev1.3.md
DECISION: which 2–3 designs get contracts next, after OH1 (~250 F/step CE, ~1075 F/step MSE
AUTHOR: active_admin:am2-proposer (fork)
QUOTE: bs_optimizer/active/inbox/2026-11-30_1609_active-admin_design-scout-rev1.3.md | D2 | M-c (5W weighting: design choice, L409) × polar × O4

## Audit (contract md5 437e061ab98567867ff9146bf0f28f71, verified at HEAD 7737793)
R-H0p: FAIL — one candidate applies a theory statement outside its hypotheses.
- Readings allowed: cap = edge of R (rough estimate, labelled; R carry a labelled lagged stand-in, L393/L401); tm3's predictions cited as "submitted, not yet merged" (L13) and marked facts-based; 5W weighting labelled a design choice (L20, L22–23); MF3 "references, not a bar" (L14); single-problem label (L2, L33); end loss not predicted (L24, L28).
- Not allowed: D2 (L23) "M-c ... × polar × O4" with gain "as D4 for Muon's G̃". Theorem 5W's order-1 target (MEMORY_GAIN §10, header L22: "the order-1 target tr(ΠG̃⁺P)/tr(G̃⁺GG̃⁺S) for the design's preconditioner") is for a step d = −G̃⁺m linear in the memory m. Muon's step is the polar factor of m (u = m(mᵀm)^(−1/2)), not linear in m: no fixed G̃ exists, and tm3's own submission says "No BEST_STEP or theory/ statement gives the polar factor as an approximation of G⁺" (pred. L42). D2's gain target is therefore not given by Thm 5W; reading it as "as D4" misstates what the theory gives, and D2 is ranked second, "contract now".
R-H00: FAIL — the decision (which 2–3 get contracts) puts D2 among them on that reading; the rest of the decision is well posed (precision L8: ordering into four classes, cost ±50%, gain to a factor 2; effort small, no runs; stop condition stated).
R-H0a–c and Needed?: PASS — block present (L10–13); R-H0a PARTLY_ANSWERED citing tm3's 11 theory-decided choices (inbox, labelled); R-H0b with labels (F20 1 seed preliminary; MF3 3 seeds); R-H0c names held items.
R-H5: PASS with findings 3–5 (Lookups L45–46 present; differences from OH2/OH3/A5/R9 need stating in each child contract).
R-H6: FAIL for D2 (statement's hypotheses do not hold, above). PASS for D4, D6, D3, D1, D7, D5 as candidate classes (Thm 5W, DESIGN M2/O1–O5, E7/E11 cited), subject to finding 2.
R-H8: PASS for a no-run structural proposal — gains are tm3's facts-based one-step numbers or [exact] targets, labelled; cost per step vs SOAP by a stated method (matrix-product flops, SOAP 6.255e8 = 1×, L21); first-measurement costs left to each child contract (finding 6).
R-H10: N/A (no runs). R-H13: N/A (no runs).
R-H14: PASS — new item; held items (OH2, OH3, OH5, OH1 v5) are referenced, not moved.
R-S3: PASS — one document, no runs.
Per-flop case (charter §7): stated per candidate (cost column with cap carried; ranking "share of headroom ÷ cost", L33); provisional and single-problem, as labelled.

Findings for the author (one batched revision; 1 is structural, 2–6 wording or child-contract items):
1. (blocking) D2: either give Muon's step a theory statement first (e.g. a linearisation of the polar map about m, as a new statement in theory/inbox with its error, or E11's ê readout as the only first measurement), or move D2 from "contract now" to "needs a statement first" and re-rank. Its gain column must not say "as D4".
2. D4: Thm 5W needs W and the gain predictable given 𝓘_{t−1}. State whether SOAP's preconditioner as used is predictable (v̂ and the basis from t−1, or the lagged operator of L393) or name the stand-in; and state D4's dependence on MSEgap (its first measurement uses "MSEgap arm B's saved states", which do not exist until MSEgap runs) and how D4 differs from MSEgap's question.
3. D6: OH2/OH3 are on hold with "the bug fixed, on published SOAP, and a stability prediction from the coupled picture, tested at 3 seeds" (ON_HOLD L84, L97). The child contract must meet or address the stability prediction; L37 lists only the bug fix, published SOAP and O4.
4. D3: state how O4's η* (order-1 model) differs from the real-loss line optimum already measured along SOAP (F3, F16, F17; A5) and why that can change the answer.
5. D1: MF3 is now committed (890dc90), which was R9's revive condition (R9 answer, NOT NEEDED NOW until MF3); say whether D1 supersedes or answers R9.
6. Each child contract states its first measurement's cost (flops, wall, node or login).

R-H00: FAIL
SIGN gate=DSCOUT role=active rule=R-H00 verdict=FAIL by=active_admin:am2 contract_md5=437e061ab98567867ff9146bf0f28f71 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: BLOCK
SIGN gate=DSCOUT role=active rule=ROW verdict=BLOCK by=active_admin:am2 contract_md5=437e061ab98567867ff9146bf0f28f71 items=R-H0a-c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: PENDING (theory tm3, closed cm, knowledge km2 notes on 437e061a not yet present; active blocks on finding 1)
