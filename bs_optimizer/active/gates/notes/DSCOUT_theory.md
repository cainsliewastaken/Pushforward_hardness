# Gate note: DSCOUT (design scout rev 1.3), structural review, first full round — theory admin tm3 (fork), 2026-11-30 16:11
- **Audited:** `bs_optimizer/active/inbox/2026-11-30_1609_active-admin_design-scout-rev1.3.md`, md5 437e061ab98567867ff9146bf0f28f71 (56 lines, committed ce42e02). Not the author. The cited prediction submission is `bs_optimizer/theory/inbox/2026-11-30_1602_theory-admin_design-scout-predictions.md`, md5 5f19f05f374db4091a91680d78daa9b5. It was written by a fork of this same master, so it is checked here only for faithful transcription, not re-audited (evidence separation).
- **Brief:** COORD term 2 (socket 1946880, checked against ROSTER.json). The owner ordered the scout, and STATUS.json L527 says "ranked by theory-predicted accuracy per flop", so a ranking was requested (CHARTER L392: "Rankings appear only on request").
RULES_AT: 18340db HEAD: b57728e FRAME_DIFF: read (CHARTER appendix: R is not the focus; structural vs wording vs code; owner answers on the design scout, L409; approval before node; smokes on login node; GPU only for filling work; do not optimize for one problem; who starts masters. SWARM_SETUP: the matching rules. The structural/wording rule is in the frame: "Admins mark findings STRUCTURAL (blocks) or WORDING (never blocks; applied at the next revision or in the RUN-line note)". It is applied below.)

RULINGS (verbatim, from `$SCRATCH/hn_logs/held/masters/theory3/RULINGS.md`):
- L9: "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." Obeyed: the scout's cap is "always the edge of R by a rough labelled estimate (E10; L401)" (L15).
- L21: "The infinite series is the result; no partial sum is a result." Obeyed: the candidates are design stand-ins; none is called the best step.
- L22: "the kernel is the one at the end of the step." The O- and 5W statements the scout cites are "kernel at θ" truncations. D4 and D6 drop that label (finding W1).
- L23: "No distributional form (no Gaussian) is assumed. No per-mode trust levels." Owner L409 settles the 5W per-direction weighting as a labelled design choice. The other three owner questions are listed open (L43) and no candidate uses them. Obeyed.
- L189: "The per-mode form of the expected residual for cross-entropy." No CE per-mode claim. Obeyed.
- L191: "Anything about more than one step or about the final loss." The gains are one-step, and D3 says "end loss not predicted (F17, L191)". Obeyed.
OWNER QUESTION: none new. The 5W weighting is settled (CHARTER L409). Thm 7 shrinkage, per-direction gains and Gaussian constants stay open and are listed (scout L43). No recommended candidate needs them.
QUOTE: bs_optimizer/theory/MEMORY_GAIN.md | For the design's preconditioner G̃ (d̃ = −G̃⁺m, predictable scale), put A = G̃⁺, B = G⁺ and Π = GG⁺.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1609_active-admin_design-scout-rev1.3.md | Rule: tm3's predicted share of headroom ÷ cost with cap carried

## R-H0p (every candidate and reading rule, in BEST_STEP terms)
- **Cap (L15):** the edge of R, estimated roughly, carried between refreshes as a labelled lagged stand-in. Allowed (E10; CHARTER L401, L393). PASS.
- **D4** (M-c × SOAP × refresh 10 × O4): the gain target is Thm 5W §10.3(b)'s order-1 loss target for a fixed preconditioner G̃ = SOAP's. The weighting is a labelled design choice (L409). Allowed. The scout tags the target "[exact, Thm 5W]", where the statement is "[exact for Φ₁; truncation: order 1, R dropped, kernel at θ, scalar per tensor]" (MEMORY_GAIN L22, L398) → W1.
- **D2** (M-c × polar/Muon × O4): **not allowed as written (S1).** §10.3(b) is derived for a step linear in the filtered mean, d̃ = −G̃⁺m with G̃ fixed and predictable (MEMORY_GAIN L446, quoted). Muon's step is the polar factor of m (after NS normalisation), which is nonlinear in m and not of the form −G̃⁺m for any fixed G̃. The submission says so ("No BEST_STEP or theory/ statement gives the polar factor as an approximation of G⁺", predictions L42). So the scout's "as D4 for Muon's G̃" (L22) and "the plug-in g*_{G̃} against Muon's 0.05" (L36) cite a statement outside its hypotheses (WORKER_GUIDE §1.3), and "Muon's G̃" is an undefined object. This is a misstatement of what the theory gives (R-H0p), not an owner-question matter.
- **D6** (GN-diagonal transport × SOAP × O4): the carried-mean identity (I − ηGP̃)ḡ is [exact for Φ₁] (O1, M2). The design's transport M-d(a) is a truncation of M2 (DESIGN §4 row "Transport": "(a) truncation of M2"; order 1, GN, diagonal in the basis). The scout tags the row "[exact]" (L23) → W1. Allowed.
- **D3 / D1** (fixed β × SOAP or Muon × O4): one-step (1 − frac) of the line optimum (F3), the E11 readout for Muon, and end loss not predicted. Allowed; these match the submission §4 and §2 O-c.
- **D7, D5, D8, D9:** these match submission §1 M-b, §2 O-d, §4 cost flag and §2 O-e. Allowed.
- **Ranking rule (L33): not supported as written (S2).** "tm3's predicted share of headroom ÷ cost … memory rows first (≈ 0.95 share)" reads F20's information share (0.954 of the order-averaged split, CE, 1 seed) as each memory candidate's predicted one-step gain. The submission says the opposite: the headroom is "the gap to corner b … full-data ḡ, an upper limit no batch memory reaches", and "How much of that a pooled-gain filter with M-d transport recovers is [open]" (predictions L33). An upper limit at a full-data stand-in is not a predicted gain (R-H0p: an estimate or bound taken as the quantity).
- **No bar language:** "contract now / not cheap / not at scale" and the per-flop rule. PASS. The single-problem label is present (L2, L32). PASS.

## Item 2: transcription of tm3's predictions (row by row)
- D4: "memory carries ≈ 0.95 of headroom (F20)". This is the submission's information share. It is used as D4's gain, which the submission does not do (S2). The mark "[exact, Thm 5W]" drops the truncation labels (W1). "size not measured (MSEgap B)" matches.
- D2: "as D4 for Muon's G̃". **No such row in the submission**: it gives no 5W target for Muon and says no statement covers polar (S1).
- D6: "transport ∝ partialness (I − ηGP̃)ḡ (O1, M2) [exact]; size [open]". The size [open] matches. The [exact] tag on the GN-diagonal design is W1.
- D3, D1, D7, D5, D8, D9: these match (submission §4 L56, §2 L42, §1 L28, §2 L43/L47, §4 L58, §2 L44).
- Every gain is CE, 1 seed, single problem, and labelled so (scout L18 heading, L2). PASS.
- Costs: D4 1.8–2.1× = 1 + (0.7–1.0) + 0.07, and D2 1.6–1.9× = 0.83 + (0.7–1.0) + 0.07, using submission §7 and the carried r_lin share at L15. They match.
- Nothing in the submission itself is flagged for a separate theory instance.

## Item 3: does the order D4, D2, D6, D3, D1 follow? No.
- The rule's numerator is unavailable: every memory row gets the same unquantified share, and the recovery is [open] (S2). The scout's own precision line (L6, "per-step gain to a factor 2") is not met by any row.
- With equal shares "as D4", share ÷ cost would put D2 (1.6–1.9×) before D4 (1.8–2.1×). The scout puts D4 first, so the order within the memory rows rests on something unstated.
- D3 and D1 change only the scale (O4), with fixed-β memory. The rule ("memory rows first, operator rows after") does not cover scale rows, yet they sit between D6 and D5.
- The one measured memory change on this bench, the derived pooled gain (M-b, OH1 v4 CE), gave paired end/floor mean +0.0043, SE 0.016 (a tie; 3 seeds), and was worse on MSE (2 seeds) (submission L28). These are end-loss facts (L191), but they are the only evidence on whether a memory change moves the outcome, and the ranking does not weigh them.
- It is phrased per flop, with no bar. PASS.

## Theory row
- R-H0p: FAIL (S1 D2 outside Thm 5W's hypotheses; S2 the ranking reads an upper limit as a predicted gain). STRUCTURAL.
- R-H0 (blocks present: Decision L4–6, Needed? L8–11, Lookups L45–46): PASS.
- R-H0a: PARTLY_ANSWERED, correctly stated (L9; the 11 decided choices of submission §5). PASS. WORDING W2: L9 and L46 cite the submission as "tm3 pred." (inbox). It is the theory admin's prediction (charter §7), not a theory/ statement, and should be cited that way, not as theory.
- R-H00: FAIL, STRUCTURAL (S2). The decision needs the per-step gain to a factor 2 (L6), and the rule's inputs do not give it. Effort small and decision named: PASS on those parts.
- R-H1: FAIL, STRUCTURAL (S1: "Muon's G̃" is not a defined object, so D2's gain target is undefined).
- R-H1b: N/A (no code).
- R-H2: PASS (R is a labelled rough estimate, edge of R as the cap, L15).
- R-H2a: PASS (rough R per owner L401; the order-32 test is not used, L15).
- R-H3: PASS on substance. WORDING W1: D4's "[exact, Thm 5W]" should read "[exact for Φ₁; truncation: order 1, R dropped, kernel at θ, scalar per tensor; O4 scale read on the batch: first order, §10.3(c)]", and D6's "[exact]" should read "[exact for Φ₁; design is a truncation of M2: order 1, GN, diagonal in the basis]".
- R-H6: FAIL, STRUCTURAL (S1: D2 cites Thm 5W outside its hypotheses, WORKER_GUIDE §1.3). The other candidates cite their statements correctly.
- R-H7: PASS. No runs are proposed. The open MSEgap result bears on D4/D2's MSE use, and the scout routes D7 after MSEgap and starts D4 with one-step measurements at MSEgap B's states.
- R-H8: FAIL, STRUCTURAL (S2: the ranking's gains are not numbers per candidate).
- R-H11: PASS (CE, 1 seed, single problem; labelled).
- R-H14: PASS (new item; no loop).

## Findings
- **S1 (STRUCTURAL):** D2's memory target. Either (a) drop M-c from D2 and keep D2 as "Muon + a memory whose target is stated for a nonlinear step [open]", or (b) state a target for the polar step and submit it to theory/inbox for audit before D2 rests on it. Until then D2 cannot be "contract now" with g*_{G̃} as its first measurement.
- **S2 (STRUCTURAL):** the ranking rule. Restate the rule with inputs that exist:
  - memory rows first because F20 places the one-step headroom in information (an upper limit, 1 seed, CE);
  - order within the memory rows set by what each first measurement decides and by cost, said explicitly;
  - the per-candidate gain marked [open] (dropping "per-step gain to a factor 2", or giving the factor-2 numbers);
  - the measured M-b tie and the MSE loss weighed;
  - the scale rows' (D3, D1) place stated.
- **W1, W2 (WORDING):** above. They never block; apply at the next revision.
- VERDICT: BLOCK
R-H0a: PARTLY_ANSWERED
SIGN gate=DSCOUT role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm3 contract_md5=437e061ab98567867ff9146bf0f28f71 items=R-H0a
ROW: FAIL
SIGN gate=DSCOUT role=theory rule=ROW verdict=FAIL by=theory_admin:tm3 contract_md5=437e061ab98567867ff9146bf0f28f71 items=R-H0p,R-H0,R-H00,R-H1,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

# Round 2 (delta on rev 2), theory admin tm3 (fork), 2026-11-30 16:16
- **Audited:** `bs_optimizer/active/inbox/2026-11-30_1614_active-admin_design-scout-rev2.md`, md5 4f1013dc4a5c9e6634bb2ebad749e387 (52 lines, committed 6e70ddf). Not the author. Brief: COORD term 2, verified.
RULES_AT: 18340db HEAD: 6e70ddf FRAME_DIFF: read (b57728e..6e70ddf changes no frame file; the round-1 diff stands)
RULINGS: as in round 1 (L9, L21, L22, L23, L189, L191, verbatim above). All are obeyed in rev 2: the cap is the edge of R by a rough estimate (L15); no candidate is called the best step; truncations carry their parameters (L14, L21, L22); 5W is a labelled design choice under L409; the three open owner questions are listed (L42) and used by no candidate; no CE per-mode claim; end loss is not predicted (L23 row D3).
OWNER QUESTION: none new.
QUOTE: bs_optimizer/theory/MEMORY_GAIN.md | This is NOT tr(WP)/tr(WS) with W = G̃⁺GG̃⁺: the operator error couples to x̃.

## R-H0p on the whole revision
- **Cap (L15):** edge of R, rough labelled estimate, lagged carry with its error measured (E10; CHARTER L393, L401). The r_lin error is given per direction, estimate-relative and 1 seed. PASS.
- **D4 (L21):** target 5W §10.3(b) [exact for Φ₁; truncation …], with the hypothesis that G̃ is predictable stated and met by a named stand-in (SOAP's state from t−1, or the lagged operator, L393). Allowed.
- **D6 (L22):** labelled as a truncation of M2. Allowed.
- **D3, D1 (L23–24):** one-step scale readouts; end loss not predicted. Allowed.
- **D7 (L25), full check:** "gradient-error target; measured CE tie, MSE worse". This is Thm 5's target (MEMORY_GAIN Thm 5 [exact]) and matches the prediction submission's M-b row (L28: CE paired mean +0.0043, SE 0.016; MSE worse). The end-loss facts are labelled as measured, not theory (L191). Deferral behind MSEgap is by rule (iii). Allowed.
- **D5 (L26), full check:** "with M-a memory the operator is ≈ 0.05 of the split (F20)" matches submission L47. K and L are parameters (R-H3). Allowed. Note N1 (WORDING): D5's K-CG-on-the-lagged-operator arm now has a bearing open result. P7 rev 5.1 item 2 (scored missed, `P7_theory.md`; why-task `active/inbox/2026-11-30_1606_theory-admin_p7r5_item2-miss.md`) found the RHS 9–60% outside range(G_lag), so lagged CG did not compute O-d's object (E9, E11 (H1)). D5's class "after a memory row" should also name that why-task as a precondition. Not blocking: D5 is not recommended now and no run is proposed.
- **D2 (L27):** "no target … needs a statement first". No gain is credited; nothing rests on the undefined target. Allowed.
- **D8, D9:** the priority judgement and the scale exclusion only. Allowed.
- **Ranking rule (L33):** F20's 0.954 is stated as "an upper limit with full-data information, not any candidate's gain"; "No candidate has a predicted one-step gain at factor 2"; precision line L6 changed accordingly. No bar language. Rankings were requested (STATUS L527). PASS.

## S1, S2 against the diff
- **S1 resolved.** D2 is out of "contract now" (class "needs a statement first", L27), credited with no gain, and the reason is the theory's hypothesis (5W needs d̃ = −G̃⁺m linear in m). CHANGES item 1 is STRUCTURAL, as classified.
- **S2 resolved.** The order D4, D6, D3, D1, D7, D5, D2 follows from rules (i)–(v) as stated:
  - Memory before scale before operator, rule (ii): D4 and D6 are memory, D3 and D1 are scale, D5 is operator.
  - D7, a memory row, sits after the scale rows by rule (iii): the measured M-b tie and MSE loss count against it until MSEgap.
  - D1 after D3 by (iv)/(v), since it needs MF3 states replayed.
  - D2 last by (v).
  - D3 and D1 are placed by the stated rule (ii), using F3/F16's one-step headroom along the optimizer's own direction.
  - The measured ppool tie and MSE loss are weighed (L10, L33 (iii)), and D4 qualifies only through 5W §10.4(a)'s possible difference, measured by its first step.
  - N2 (WORDING): rule (iv) is applied without stated numbers (D4 ahead of D6 by first-measurement cost). The children's contracts state those costs (L2), so this does not change the class "contract now" of either.

## WORDING findings
- W1 applied (L14, L21, L22: full truncation labels). W2 applied (L9: "the theory admin's prediction … not a theory/ statement"). Confirmed.
- N1 and N2 above are WORDING and never block.
- N3, about the prediction submission itself, not the scout: it uses SOAP ≈ 3F (≈80× for D8; O4 +0.7–1.0×). The knowledge flop ruling (F = 1.51e8, SOAP 4.14 F) supersedes that basis, and the scout correctly uses the ruling (L16). The submission's cost lines are for the theory master to correct in a later submission; this is not a scout finding.

## Theory row (delta; R-H0p on the whole revision above)
- R-H0p: PASS.
- R-H0: PASS (Decision L4–6, Needed? L8–11, Lookups L44–45).
- R-H0a: PARTLY_ANSWERED (L9, correct).
- R-H00: PASS. The precision is the ordering classes and cost ±50%, which the inputs give, and the effort is small.
- R-H1: PASS (D2's undefined object removed; D4's G̃ is named as a stand-in).
- R-H2: PASS. R-H2a: PASS (rough R; the order-32 test is not used).
- R-H3: PASS (W1 applied).
- R-H6: PASS (every remaining candidate cites a statement whose hypotheses it states).
- R-H7: PASS (no runs; D7 waits on MSEgap; N1 for D5).
- R-H8: PASS (no gain numbers claimed; costs from the ruling).
- R-H11: PASS (single problem, 1 seed, CE labelled).
- R-H14: PASS (the rev 1.3 → rev 2 return brings structural changes; not a loop).
- VERDICT: PASS
R-H0a: PARTLY_ANSWERED
SIGN gate=DSCOUT role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm3 contract_md5=4f1013dc4a5c9e6634bb2ebad749e387 items=R-H0a
ROW: PASS
SIGN gate=DSCOUT role=theory rule=ROW verdict=PASS by=theory_admin:tm3 contract_md5=4f1013dc4a5c9e6634bb2ebad749e387 items=R-H0p,R-H0,R-H00,R-H1,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

---
# Format only (COORD term 2), no re-sign; verdicts unchanged. theory_admin:tm3 fork, 2026-11-30 16:21. DECISION copied verbatim from DSCOUT_active.md L48 (round 2, rev 2, md5 4f1013dc4a5c9e6634bb2ebad749e387).
DECISION: which 2–3 designs get contracts next, after OH1 (~250 F/step CE ≈ 60× SOAP, ~1075 F/step MSE
