# DSCOUT: knowledge admin review of the design scout rev 1.3 (knowledge_admin:km2, 2026-11-30)

Contract: bs_optimizer/active/inbox/2026-11-30_1609_active-admin_design-scout-rev1.3.md, md5 437e061ab98567867ff9146bf0f28f71 (verified with md5sum; matches the brief's 437e061a). Structural review (owner-ordered scout, no runs proposed). Findings are marked STRUCTURAL or WORDING (CHARTER L402: wording findings are non-blocking and applied with the next structural revision).

RULES_AT: 1a605cf HEAD: ba97c83 FRAME_DIFF: read
Frame diff since 1a605cf: CHARTER +9 lines (L401 "R is not the focus", L402 structural vs wording vs code, node rules, "do not optimize for one problem", L409 owner answers: 5W weighting allowed as a labelled design choice; knowledge summaries via Edit), SWARM_SETUP +12 lines (process rules). L401, L402 and L409 bear on this review and are applied below.

## RULINGS (BEST_STEP §0–§1 rulings and §8 non-results this contract touches; line numbers of best_step/BEST_STEP.md)
- L9: "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." Obeyed: "**Cap:** always the edge of R by a rough labelled estimate (E10; L401)" (contract L15); no fraction or trust level.
- L23: "No distributional form (no Gaussian) is assumed. No per-mode trust levels." Obeyed: per-direction gains removed (L30); the Gaussian-model constants (E3, E4) and per-direction trust levels are kept as OWNER QUESTIONS 3–4 (L43), not used. The 5W per-direction weighting is used only as "a design choice, not the theory's step" (L14), as the owner allowed (CHARTER L409).
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: O4/O5 are scales computed per step, labelled truncations; the lagged operator is a labelled stand-in (owner L393).
- L189 (§8): "The per-mode form of the expected residual for cross-entropy." Obeyed: no gain is called Theorem 12's χ_k; the gains are MEMORY_GAIN Thm 5 / 5W targets and stand-ins.
- L191 (§8): "Anything about more than one step or about the final loss." Obeyed: "end loss not predicted (F17, L191)" (L24); the ranking is one-step gain ÷ cost (L33).

## R-H0p (premise, whole contract): PASS
Each axis and candidate in BEST_STEP terms. The target is the batch best step (§7, Theorem 10); the cap is the edge of R, estimated roughly and labelled (L15; owner L401: rough R suffices where R is not the decision's object). Memory options M-a..M-d are stand-ins for the conditional mean: M-b and M-c are MEMORY_GAIN Thm 5 and 5W targets, with 5W's per-direction weighting labelled a design choice (L14, L21, L22; CHARTER L409). Operators are stand-ins for G⁺ (O1–O5, E11 "a readout, not a prediction"). Reference optimizers are "references, not a bar" (L10); the ranking is a predicted one-step gain per cost, not an end-loss claim. No theory object is offered as a design option. Each recommended candidate becomes its own contract starting with one-step measurements (L35).

## R-H0b (already measured?): PARTLY_MEASURED — the contract's own answer is right; its citations check out, with wording additions
Checked against the scout-facts submission (knowledge/inbox/2026-11-30_1606_knowledge-admin_design-scout-facts.md) and the facts and rows themselves:
- F20: "memory 0.954 of the one-step split" = F20's memory share 0.954 (nats) ✓. "+35% over SOAP's operator at θ_500 only": corner d 0.02314 ÷ corner b 0.01709 = 1.354 ✓; "θ_150 edge-bound, sign undetermined" ✓ (F20 labels).
- MF3: Muon − SOAP CE −0.1462, MSE −8.3296, "per step", flops 0.83× (3.116e11 ÷ 3.753e11 = 0.830) ✓; "why open (R9)" ✓.
- OH1 v4 CE tie "(+0.0043, SE 0.016)": the paired a1−a2 over s5/s6/s7 (−0.0229, +0.0333, +0.0026; RUNS L370–379) has mean +0.0043 and SE 0.016 ✓. WORDING: state "3 seeds". "MSE 2.7× worse (2 seeds)": the ratios are 2.85 (s5) and 2.70 (s6) (RUNS L387–390); WORDING: "2.7–2.8×".
- WORDING (post-date the contract, add on the next revision): MF2's equal-flop rows (RUNS L448–449, not yet a fact: Muon − SOAP at equal flops CE −0.1713, MSE −8.6821, 3/3 seeds); R10 (OH1 v4 CE paired a1−a2 changes sign across seeds) and R11 (Muon's MSE lr_M × aux interaction), filed in active/inbox/2026-11-30_1609_knowledge-admin-km2_R-S2-requests-R10-R11.md.
- WORDING: "Refresh: P7 lag (L393)" and the cap "carried … at L = 10": P7 rev 5.1 item 2 (RUNS L447) did not establish L = 10. The rule was unreadable at k = 500 and 550, so L = 10 stands by default (4 of 15 solves converged). Label it a default, not a finding.

## R-H0b+ (the design's estimates against measured facts)
1. **Cost basis (WORDING; the cost classes and the ordering are unchanged).** The contract's cost line (L16, "matrix-product flops, SOAP 6.255e8/step = 1×") mixes two sizes of the unit F without stating the conversion.
   - **The project's one convention.** Matrix products only, with series_flops in units of F_FWD (knowledge ruling $SCRATCH/hn_logs/held/knowledge_admin5/FLOP_RULING_2026-11-30.md). bso.py:53–54 gives F_FWD = F_TOK·B·T = 147456 × 1024 = 1.51e8 flops. SOAP's step is then 6.255e8 = 4.14 F (OH1-v4 rev 3.1 L81: "published SOAP … 4.14").
   - **Consistent with that unit.** Rough R "r_lin 3.0 F ≈ +0.7× SOAP" (3.0 ÷ 4.14 = 0.72) ✓, and "≈ +0.07× carried at L = 10" ✓.
   - **Not consistent.** "O4 +0.7–1.0×" and "D8 ≈ 80×" take tm3's "SOAP ≈ 3F" (theory/inbox/2026-11-30_1602…, §7, md5 5f19f05f…). With the bench's F, O4's "+2–3F" is +0.48–0.72× and D8 (248–253 F/step) is ≈ 60×. The candidate totals become D4/D3/D6 ≈ 1.55–1.8×, D2/D1 ≈ 1.4–1.6×, and D5 +0.48K–0.72K×.
   - **Effect on the decision.** All of these are within the contract's ±50% cost precision (L6); no candidate changes class (D8 stays "not cheap"), and the ranking is unchanged (the top rows share the same O4 and cap cost).
   - **Fix.** State the conversion (F = F_FWD = 1.51e8 flops, bso.py:53–54; SOAP = 4.14 F) and restate O4 and D8 on it. The same "≈ 3F" goes to the theory admin for tm3's §7.
2. **The rough R cap's measured error (WORDING; not a stop, owner L401).** F21 measured r_lin (estimate-relative, 1 seed) against the order-32 pool-and-batch reference:
   - CE (all 40 points): median 1.158, max 2.036, 1 of 40 outside [1/2, 2];
   - MSE along SOAP's step: 2 of 20 out, max 2.145;
   - MSE along the GN direction: 9 of 20 out, max 28.15.
   No fact measures it along Muon's polar direction (D1, D2). The 10-step carry was 0.4–2.6× off the fresh estimate (OH1 v2 observation, active/inbox/merged/2026-11-29_worker_OH1-revive-v2.md:30). The contract says "rough labelled estimate" without these numbers. Fix: cite F21 per direction, say that Muon's direction is unmeasured, and keep the lag-error readout it already plans (L15).
3. **The gain column's sources (PASS).** The column quotes tm3's prediction file, labelled "inbox, not merged" (L9, L46), and F20 with its labels; no estimator is compared with a measured value it contradicts. M-b's "CE tie measured" = OH1 v4 CE ✓.

## R-H2: PASS
"R" appears only as the edge, estimated ("rough labelled estimate", "F21 r_lin", "order-32 test … not used"); no estimate is called R or used to question it.

## R-H11: PASS
F20 is labelled "CE, 1 seed, preliminary" (L10), the gain column "CE, 1 seed" (L18), MF3 "3 seeds" and OH1 v4 MSE "2 seeds". The scout is labelled "single-problem" with BENCH2 to re-rank (L2). WORDING: add the seed count to the OH1 v4 CE tie.

## R-H12: PASS, with one WORDING item
Facts are cited by id and the prediction by path and md5 (L9). The F-to-flops conversion has no source in the contract (R-H0b+ item 1, a wording fix).

## R-H14: PASS
New item; no move between directories proposed.

## R-S1: PASS
"curvature-weighted" appears only inside the owner's quoted ruling (L14); "per-direction" refers to weight-basis directions; "mode" is not misused.

## R-S2: PASS
Claims are scoped ("single-problem", "one-step", "facts-based unless marked"); "memory carries ≈ 0.95 of headroom (F20)" carries F20's label through the column header.

## Note for the knowledge directory (not a finding against this contract)
The scout-facts submission (knowledge/inbox/2026-11-30_1606_…, §1 and §8, written by km2) says "No fact converts (B) to (A) or gives SOAP's own step in (B)". That is wrong: bso.py:53–54 and the knowledge ruling FLOP_RULING_2026-11-30 make series_flops and the training count one convention, with F = F_FWD = 1.51e8 flops and SOAP = 4.14 F. It is to be corrected at its merge (knowledge housekeeping).

## Summary of findings
- STRUCTURAL: none.
- WORDING (7, non-blocking, CHARTER L402):
  - (1) state F = 1.51e8 flops and SOAP = 4.14 F, and restate O4 (+0.48–0.72×) and D8 (≈ 60×);
  - (2) cite F21's r_lin error per direction, with Muon's direction unmeasured, and the v2 carry error;
  - (3) MF2 rows L448–449 (labelled not yet a fact);
  - (4) R10/R11;
  - (5) P7's L = 10 is a default, not a finding;
  - (6) "3 seeds" on the OH1 v4 CE tie;
  - (7) "2.7–2.8×" for OH1 v4 MSE.

DECISION: which 2–3 designs get contracts next, after OH1 (~250 F/step CE, ~1075 F/step MSE
QUOTE: bs_optimizer/knowledge/soap/FACTS.md | (series_flops, F): r_lin 3.0, k12 30.5, k24 72.0, carry 10.6, k32 106.3
R-H0b: PARTLY_MEASURED
SIGN gate=DSCOUT role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km2 contract_md5=437e061ab98567867ff9146bf0f28f71 items=R-H0b
ROW: PASS
SIGN gate=DSCOUT role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km2 contract_md5=437e061ab98567867ff9146bf0f28f71 items=R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

## km2: rev 2 (4f1013dc4a5c9e6634bb2ebad749e387), delta round (2026-11-30)

RULES_AT: 1a605cf HEAD: 6e70ddf FRAME_DIFF: read

Frame diff since 1a605cf: CHARTER +9 lines, SWARM_SETUP +12 lines. Bearing on this note: "Structural vs wording vs code" (only STRUCTURAL changes get a round), "Do not optimize for one problem", and the owner's answers at L409. None changes a knowledge-row verdict below.

RULINGS:
- BEST_STEP l.9 "There is no ball, damping, radius, fraction or trust level": obeyed. The cap is "the edge of R by a rough labelled estimate" (rev 2 L15).
- BEST_STEP l.23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels": obeyed. Per-direction gains are removed ("theory decides against", L30), Gaussian-model constants are OWNER QUESTION 4 (L42), and the 5W weighting is "a design choice, not the theory's step" (L14, CHARTER L409).
- BEST_STEP l.189 "The per-mode form of the expected residual for cross-entropy" (not proved): obeyed. No candidate claims a per-mode χ on CE.
- BEST_STEP l.191 "Anything about more than one step or about the final loss" (not proved): obeyed. "end loss not predicted (F17, L191)" (D3), and every row is one-step.

R-H0p (whole rev 2): PASS.
- The cap is the edge of R, estimated and labelled.
- M-c is labelled a design choice.
- D2 has no Thm 5W target and is held for a statement ("needs a statement first", L27).
- Muon and SOAP are "references, not a bar" (L10).
- F20's 0.954 is now "an upper limit with full-data information, not a gain" (L10, L33). This is the right reading of F20.
- No estimator is named as a theory object.

Round-1 WORDING items against rev 2 (all 7 applied):
1. Flop unit: rev 2 L16 "Cost unit: F = F_FWD = 1.51e8 flops (bso.py:53–54; …); SOAP 4.14 F = 1×; … O4 (+2–3 F) +0.48–0.72×; r_lin 3.0 F, +0.72× fresh, +0.07× carried at L = 10; K CG +0.48K–0.72K×". Recomputed: 2/4.14 = 0.483 and 3/4.14 = 0.725; r_lin 3.0/4.14 = 0.725, and /10 = 0.072; D4 = 1 + 0.48–0.72 + 0.07 = 1.55–1.79 ("1.55–1.8×"); D1 = 0.83 + 0.48–0.72 + 0.07 = 1.38–1.62 ("1.4–1.6×"); D8 250/4.14 = 60.4 ("≈ 60×") and 1075/4.14 = 259.7 ("≈ 260×"). One unit throughout. CONFIRMED.
2. F21 per direction: L15 "CE median 1.158, max 2.036 (1/40 outside [1/2, 2]); MSE along SOAP's step 2/20 out (max 2.145); MSE along GN 9/20 out (max 28.15); Muon's direction unmeasured; the 10-step carry was 0.4–2.6× off fresh". These match F21's r_lin column (CE "median 1.158, max 2.036, out 1"; MSE SOAP "1.142, 2.145, out 2"; MSE GN "1.71, 28.15, out 9") and the OH1 v2 observation. CONFIRMED.
3. MF2: L10 "MF2 rows at equal flops (RUNS L448–449, not yet a fact): CE −0.1713, MSE −8.6821, 3/3 seeds". Numbers CONFIRMED against MF2 (knowledge/muon/FACTS.md L242 onward, written after rev 2 and not yet committed). See W-a.
4. R10/R11: L10 "(R9, R11)", "R10", L45 "Requests: R9, R10, R11". CONFIRMED.
5. P7 L: L14 "L = 10 is a default (… could not read L at k = 500/550; 4 of 15 solves converged), not a finding". Matches RUNS L447. CONFIRMED.
6. L10 "CE tie (+0.0043, SE 0.016, 3 seeds; …)". Recomputed from R10's paired values −0.0229 / +0.0333 / +0.0026: mean 0.0043, se 0.016. CONFIRMED.
7. L10 "MSE 2.7–2.8× worse (2 seeds …)". From RUNS L387–390, 11.3533/3.9891 = 2.85 and 10.6270/3.9337 = 2.70. CONFIRMED, though 2.85 rounds to 2.7–2.9 (see W-c).

STRUCTURAL changes in rev 2 (CHANGES 1–2), checked on this row:
- Ranking rule (ii) puts memory rows first because of F20, and says so with F20's label: "(an upper limit, CE, 1 seed)". Under R-H11 a preliminary fact is kept out of explanations. Here it sets the order of what to measure first and explains nothing, so: PASS, with the label carried.
- (iii) weighs the measured M-b result with its seed counts (CE 3 seeds, MSE 2 seeds): PASS.
- D2's reclassification rests on theory, not on facts: no knowledge item.

New findings (all WORDING, none STRUCTURAL):
- W-a: MF2 is now a fact. Cite "MF2 (preliminary, single-problem)" in place of "RUNS L448–449, not yet a fact" once it is committed.
- W-b: L16 cites "knowledge FLOP_RULING_2026-11-30", but there is no such file or fact in knowledge/. The ruling is cited in bench code (a1late.py:178, oh1.py:103–105) and in P7_code.md. Cite where it is, or ask knowledge to record it as a fact; I can file it.
- W-c: "2.7–2.8×" is 2.70 / 2.85 by seed. Write "2.7–2.85×" or "≈ 2.8×".
- W-d (for the coordinator / am2, not this contract): DSCOUT_active.md's DECISION line still carries rev 1.3's text ("~250 F/step CE, ~1075 F/step MSE"). That string is not verbatim in rev 2, whose L5 reads "~250 F/step CE ≈ 60× SOAP, ~1075 F/step MSE". The active note's DECISION must be updated to rev 2's text, or the gate will not match it.

R-H0b: PARTLY_MEASURED. What is measured is cited with its labels (F20, MF3, MF2 rows, F21, F3/F16/F17, OH1 v4, P7). Every candidate's one-step gain is [open], as the contract says.
R-H0b+: PASS. Every cost and fact in the table was checked against the facts and rows above.
R-H2: PASS. "rough labelled estimate", estimate-relative F21.
R-H11: PASS. Seeds and labels are on every number; the ranking's use of F20 is labelled.
R-H12: PASS. Each cited number traces to a fact or RUNS row. W-b is a citation slip, not an untraceable number.
R-H14: PASS. New item.
R-S1: PASS.
R-S2: PASS.

DECISION: which 2–3 designs get contracts next, after OH1 (~250 F/step CE ≈ 60× SOAP, ~1075 F/step MSE
QUOTE: bs_optimizer/knowledge/soap/FACTS.md | (series_flops, F): r_lin 3.0, k12 30.5, k24 72.0, carry 10.6, k32 106.3
R-H0b: PARTLY_MEASURED
SIGN gate=DSCOUT role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km2 contract_md5=4f1013dc4a5c9e6634bb2ebad749e387 items=R-H0b
ROW: PASS
SIGN gate=DSCOUT role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km2 contract_md5=4f1013dc4a5c9e6634bb2ebad749e387 items=R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2
