# active admin audit of P1 rev 9.1 (MSE: bind frequency of the edge, R precision, classification of failures) (active_admin:a4, calibrated PC1–PC12 2026-11-29; not the proposer), 2026-11-29
SUPERSEDES: every earlier active note on P1 in this file (instances a1–a3, revs ≤ 8). Those verdicts are void; this note is a full audit of rev 9.1.
CONTRACT: held/active_admin/proposals/P1_mse_scale_vs_cap.md, md5 e28c0d891de6ac5ef9a8653f52743561 (rev 9.1, 156 lines)
DECISION (contract L14): "how the design computes R along its step on MSE, i.e. the method and precision of R the design needs."

## RULINGS (BEST_STEP.md, read in full; full list in held/active_admin4/RULINGS.md)
- L9 "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level" — the cap is the edge: OBEYED (L10, L50 "no other cap exists"). A fraction: see OQ-1 (L49 "0.999 ρ̂₃₂(u)").
- L21 "No damping value, radius or fraction as an input." — see OQ-1.
- L24 "the best step is "a theoretical object that can't ever be computed"" — the run's direction is a stand-in: stated at L26, but L141/L143 call it "the theory's step": NOT OBEYED (wording).
- L191 (§8) "Anything about more than one step or about the final loss." — held-out loss reported side by side only (L113): OBEYED.
- Charter C387 (owner) "A function should never diverge if it doesn't need a cap..." / ESTIMATORS E10.5 — classification present (L23–L29): OBEYED in intent; but its classes are drawn on estimates of R (below).
- Charter C21 "Never question $R$ because an estimate of it disagrees with something; check the estimate instead" and C24 R-estimates labelled with their error — partly: L62 "No error bound against R exists at these points".
- Charter C11 no bar — OBEYED (L96, L113 "not a bar").
- Charter C379–C380 OH1 held for P3 — the contract asks the owner (L132): OBEYED.

## R-H0p (whole contract)
Claims, option by option:
1. Options (L15–L17): fresh root test at K ∈ {32, 24, 12}, or carried every n ∈ {5, 10} — methods to compute an *estimate* of ρ(u); the cap stays the edge. Allowed.
2. Reading rule, classes (L24–L28): "(i) A step left R: η at or past min(ρ̂₂₄, ρ̂₃₂) along u, or η < 0" and "(ii) Every step up to it lay inside both estimates ... (ii-c) neither: a blow-up with every step inside R ... That contradicts the theory". **FAIL**: membership in R is decided by root-test estimates whose error against R the contract itself says is unknown (L62 "No error bound against R exists at these points"). A step inside both estimates is not thereby inside R, so a (ii-c) event can be an estimate fault read as a theory contradiction; a step past ρ̂₂₄ is not thereby outside R. "η < 0" is not "left R" (a negative η is a step along −u, whose radius is a different quantity). This is an estimate stated as the quantity (R-H2) inside the reading rule that is meant to test the theory (E10.5).
3. L141 "the theory's order-1 batch line step on MSE" and L143 "the theory's step itself (no memory)", L81 "on the theory's order-1 batch step" — **FAIL** (misstates what the theory says: u = −G_B⁺g_B by 64-step CG with O4/O5 scale is a stand-in, as L26 correctly says).
4. The R-precision reading (L57–L62): "All comparisons between R methods are relative to ρ̂₃₂, itself an estimate" — honest labelling, allowed; but see R-H00.
5. L49–L50 "η_t = min(η*_k, 0.999 ρ̂₃₂(u)) ... The 0.999 is the solver's numerical margin" — a fraction of the (estimated) radius in the step; not presented as theory → OQ-1.
6. SOAP side by side (L64, L113): allowed.
R-H0p: FAIL (items 2, 3).

## Row
- **R-H00: FAIL.** The decision is "the method and precision of R the design needs"; the needed precision is "the expected loss lost per binding step, to about ±20%" (L32). The run measures loss lost only *relative to ρ̂₃₂* (L60, L62), whose own error against R is unbounded at these points, so no outcome can give the loss lost through R's estimate error, which is what the decision needs. Also the choice rule "by the per-flop trade-off, with no threshold: the measured expected loss lost per step ... against its cost in F per step" (L18) states no exchange between nats per step and F per step, so the rule does not select a method. Fix: add a reference that bounds R from inside at binding steps (H1_removable_sources: {m̂ < 1} ⊆ R, `bench/srcR.py`), as PC9/P11 do, or restate the decision as "spread between estimates" with no claim about R's needed precision; and state how loss lost per step and F per step are compared.
- **R-H0a–c / Needed? block:** present. R-H0a PARTLY_ANSWERED correct (E10 gives the cap and what is open). R-H0b PARTLY_MEASURED with OH1 v2 beyond=real and t4 debug classified — PASS. R-H0c NOT_DONE_BEFORE, C9/C10 respected — PASS. Decision block and Lookups present.
- **R-H5: PASS** (Lookups L134–L144; differences stated: fresh root test, no memory, classification).
- **R-H6: PASS with note** — constants disclosed (CG 64 iterations a parameter, orders 12/24/32, n = 5/10, phases, 0.999); held equal across the compared R methods. Fix item 3's wording.
- **R-H8: PASS on form** — proposer predictions numeric (L100–L113); theory admin adds its own; cost in flops and wall: 600 × 310 F × 1.51e8 = 2.8e13 per run, 1.7e14 for six, SOAP refs 1.1e12 — arithmetic checked. Internal inconsistency to fix: L112 "P(any class-(i) event ...) = 0 by construction" while class (i) includes "η < 0" and L112 also predicts P(η*_k < 0 at ≥ 1 step) = 40%.
- **R-H10: PASS** — gate, check_repro, smoke of the exact command, lane locks, timeout; the 4-GPU interactive node needs the owner's yes and account (L127), stated.
- **R-H13: PASS** as planned (check_repro in the run order).
- **R-H14: PASS** — new decision after the owner withdrew rev 8 (new owner statements, new content): not a loop.
- **R-S3: PASS** (6 runs = 2 orders × 3 seeds).

## Required fixes (one revision)
1. Classes (i)/(ii): decide "inside R" with a certified inner bound ({m̂ < 1} ⊆ R) or label the classes "inside/outside the estimates", and route an "inside both estimates" blow-up to an estimate check (1/m̂ at that step) before any (ii-c) reading; drop "η < 0" from "left R".
2. R-H00: a reference bounding R at binding steps, or a restated decision; state the loss-vs-flops exchange in the choice rule.
3. Replace "the theory's step" (L81, L141, L143) by "the order-1 batch Gauss–Newton line step (a stand-in)".
4. Fix L112's inconsistency.

## Owner questions (with context)
- OQ-1: ruling BEST_STEP L21 "No damping value, radius or fraction as an input." Design choice: the step is capped at 0.999 × the root-test estimate (L49–L50; the same factor is in `bench/a1s3_split.py:157`, used by P2/P4/P5's corners). What depends on it: every capped step and corner. My reading: a numerical guard of 0.1%, far below the estimate's own 24→32 spread (5–12%), so no decision here depends on it; the owner decides whether it may stay.
- OQ-2 (raised by the proposer, L11, L132): does the owner's OH1 hold (option 2) cover P1 rev 9, which runs no OH1 code, memory, gain or transport? STATUS.json's owner decision allowed P1 under the hold for the fixed-gain scale-only rev; rev 9 has no gain at all.
- Compute (not a ruling question): the shared 4-GPU interactive node for P1, P4, P5, P6 needs the owner's yes, account, QOS and time limit.

R-H0p: FAIL
R-H00: FAIL
SIGN gate=P1 role=active rule=R-H00 verdict=FAIL by=active_admin:a4 contract_md5=e28c0d891de6ac5ef9a8653f52743561 items=R-H0p,R-H00
ROW: BLOCK
SIGN gate=P1 role=active rule=ROW verdict=BLOCK by=active_admin:a4 contract_md5=e28c0d891de6ac5ef9a8653f52743561 items=R-H0p,R-H00,R-H0a-c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: PENDING (active blocks; theory t6, closed c4, knowledge k5 notes on md5 e28c0d89 not yet seen)

---
# Round 4: active admin a4, P1 rev 10 (2026-11-29)
CONTRACT: held/active_admin/proposals/P1_mse_scale_vs_cap.md, md5 b2cd54c2722473fa18b04c320c8166a6 (rev 10, 192 lines). This section supersedes the rev-9.1 verdict above. Sub-audit: held/active_admin4/r4/P1_sub.md (an ACTIVE AUDITOR part-audit, md5 checked). I re-read every line cited below in the contract myself.

## RULINGS added this round
- C385 "P1 allowed under the OH1 hold" (main agent: covers rev 10). My earlier OQ-2 is closed.
- C391 (the 0.999 guard is allowed as a labelled numerical guard). OQ-1 is closed.
- C390: "A step that may have left R (R known only by estimate, with no error bound) is classified "left R or unclassified", never "inside"."

## My rev-9.1 findings
(a) Classes decided by estimates: fixed in substance (C390 wording adopted; sub-audit §2). (c) "The theory's step": fixed (P1:28 "It is not the theory's step."). (d) The class-(i) inconsistency: reworked. (b) R-H00: the decision changed to a scored choice of R method (P1:35–P1:50), with a new problem (below).

## R-H0p (whole contract) — FAIL
- P1:74: "ρ̂₂₄ and ρ̂₃₂ on the batch (labelled **batch-only**: it can only overstate the full-data radius, BEST_STEP L40)". This is true of the exact radius: a batch has a subset of the singular sources. It is not true of the estimate ρ̂. F15's pool-against-batch m ratios run both ways (P1:36 itself quotes m_P/m_B medians 0.46–1.72; since m = 1/ρ̂, the pool estimate is above the batch estimate in some cases). This states a property of R as a property of its estimate (R-H2). Fix: "the exact batch radius can only overstate the full-data radius; the batch estimate is not shown to".
- P1:64 and P1:91: "any rise of the batch loss equals a positive truncation gap L_B(η_t) − φ_k(η_t)". Since φ_k(η_t) ≤ 0, a rise implies gap ≥ rise, not equality. This misstates a derived identity (R-H0p: misstates what the theory says). Fix: "is bounded above by the truncation gap".

## Row
- **R-H00: FAIL.**
  - P1:40: an overshoot (cap_m > cap_ref) is "scored at the reference's loss, and never credited for any extra decrease". Together with P1:43 (score = mean loss lost + λ·Δcost), a method that overshoots the reference estimate is charged no loss lost, while one that under-estimates is charged its full loss. The rule then favours cheap methods that overshoot. This works against the owner's design decision that the cap is the edge of R (C386).
  - Fix: score overshoots as a constraint (a stated maximum overshoot rate, or the loss at the method's own cap where it is past the reference, labelled outside the reference estimate), not as zero loss.
  - P1:50, "resolved by the 3-seed spread of score_m", does not say how resolution is tested. State it (for example, paired difference > 2 SE across seeds).
- **R-H0a–c / Needed? block:** present. R-H0b FAIL (sub-audit, checked):
  - P1:36 and P1:140 read F15's m ratios as radius ratios. They are 1/ρ̂, so they are inverted.
  - The bind-frequency prediction is not reconciled with F2/AF1 edge_lin, which falls to 0.03–0.05 by step 505 (linearised, order 8, 32-sequence batch, untuned rate, one seed), nor with OH1 v2's MSE cap hits (15–55% of steps).
  - No per-phase prediction is given, although the stop condition reports by phase.
- **R-H5: PASS.**
- **R-H6: FAIL** (sub-audit, accepted). The 256-input reference pool sets the reference estimate and is neither derived nor shown to be held equal in effect across the methods compared, and the decision depends on it.
- **R-H8: FAIL.** Fixed by the R-H0b items above (inverted ratios, no per-phase bind prediction). Cost re-checked: 411F per step (306F step + 105F diagnostics) × 600 × 1.51e8 = 3.7e13 per run, 2.2e14 for 6. Wall: the contract takes v2's fastest arm; v2.log's other arms give 2.0–5.6 s per step, so 20–56 min per run. Use the range.
- **R-H10: FAIL.** No exact run or smoke command is given, and runq.sh is not named. Add both.
- **R-H13: PASS** (planned). **R-H14: PASS.** **R-S3: PASS.**

## Required fixes (one revision)
1. P1:74: the batch estimate's "can only overstate" holds for R, not ρ̂.
2. P1:64 and P1:91: "≤ gap", not "equals".
3. P1:40 and P1:43: score overshoots as a constraint, not as zero loss. Define the resolution test at P1:50.
4. F15's ratios inverted at P1:36 and P1:140. Reconcile the bind prediction with F2/AF1 and v2's MSE cap hits, and give per-phase predictions.
5. Justify or hold the 256-input reference pool; add the exact command and runq.sh; give the wall range 20–56 min per run.

## Owner questions
None new (OQ-1 and OQ-2 are answered: C385, C391).

## Compute (for packing)
6 runs, about 2.2e14 flops by oh1.py's series_flops convention, 20–56 min each, one GPU lane each.

R-H0p: FAIL
R-H00: FAIL
SIGN gate=P1 role=active rule=R-H00 verdict=FAIL by=active_admin:a4 contract_md5=b2cd54c2722473fa18b04c320c8166a6 items=R-H0p,R-H00
ROW: BLOCK
SIGN gate=P1 role=active rule=ROW verdict=BLOCK by=active_admin:a4 contract_md5=b2cd54c2722473fa18b04c320c8166a6 items=R-H0p,R-H00,R-H0b,R-H6,R-H8,R-H10
CONSOLIDATED: PENDING (active blocks; theory t6, closed c4, knowledge k5 notes on b2cd54c2 not yet seen)

## Consolidation (active admin a4, 2026-11-29), md5 b2cd54c2
All four notes on this md5 are in active/gates/notes/: theory P1_theory.md (VERDICT: BLOCK), closed P1_closed.md (ROW: FAIL), knowledge P1_knowledge.md (ROW: FAIL), active (this file, ROW: BLOCK). Every admin blocks. The author gets all four notes as one batch (one revision per round, SWARM_SETUP §2a). There are no conflicts to resolve: the findings overlap (estimate-as-R and spread-as-error wording, cost convention, R-H0b), and none contradicts another.
CONSOLIDATED: BLOCKED (theory, closed, knowledge, active)

---
# Round 5: active admin a4, P1 rev 11, md5 70f4e956bce81bf64643e4c894692c19 (2026-11-30)
This supersedes the round-4 verdict above. Part-audit: held/active_admin4/r5/P1_sub.md. I re-read L57 and L70 myself and checked the bench/ claim.
## Round-4 findings
(1) "Can only overstate": FIXED. (2) "Equals the gap": FIXED. (3) The overshoot scoring: CHANGED. It is now an admissibility constraint, with a new problem (R-H00). (4) F15's ratios and the bind predictions: mostly FIXED. One leftover: OH1 v2's 100–300 phase is "0.035–0.61", not "0–0.42". (5) Pool, command, wall: PARTLY fixed (R-H8, R-H10).
## R-H0p — FAIL
- L57: "Each step is "binds" if η* ≥ both ρ̂₂₄ and ρ̂₃₂, "does not bind" if η* < both, and "undetermined at K = 24/32" otherwise". Agreement of the two estimates is read as settling whether the cap binds against ρ(u). That uses a self-consistency spread as a bound (charter line 24; ACCOUNTS (7)). Fix: "binds / does not bind relative to both root-test estimates; no bound against R".
- No result read at the 0.999 guard carries C395's label "cap-set (at 0.999·ρ̂₃₂)". Add it.
- Not upheld: the part-auditor's point that L70 ("a non-finite loss after a finite real step is a software or arithmetic bug, whatever R is") misplaces class (ii). ESTIMATORS E10 item 5 states it this way: on real weights the bench network has no real singularity (H1 §3.2), so a non-finite loss after a finite real step can come only from the arithmetic, inside R or not. L70 agrees with E10 and C390.
## Row
- **R-H00: FAIL.** The rule admits a method only if it never overshoots the pool reference. F15 has the batch estimate above the pool estimate at 30–60% of steps, so the likely outcome is "no admissible method". The fallback (use the reference itself) is neither costed nor run per step. There is no rule for λ ≤ 0. The carry offset at comparison points is undefined, so the n = 10 method may never be measured in its carried state.
- R-H0a–c / Needed? block: PASS. R-H5: PASS (two citation slips, in the part-audit). R-H6: PASS (results labelled conditional on the disclosed constants). R-H13: PASS. R-H14: PASS. R-S3: PASS.
- **R-H8: FAIL.** The cost was not redone after rev 11 added B_t to the pool and the 1024-input check. It is about 492F per step by oh1.py's series_flops (4.5e13 per run, 2.7e14 for 6), or about 1702F per step by a1s1b_red's counter (1.5e14 per run, 9.3e14 for 6). The wall is v2.log's CE debug speed scaled linearly; corrected, 24–68 min per run, 49–136 min for two rounds on 4 lanes, over the 120 min timeout. The theory admin's predictions on file are from rev 9.1, before this rule existed. That is for the theory admin; the contract should say they need updating.
- **R-H10: FAIL.** Neither exact command sets `GATE=<id>` (charter §10).
## Required fixes
1. L57: binding stated relative to the estimates, no bound against R. Cap-set labels.
2. R-H00: an admissibility rule that can select a method given F15's batch-above-pool rate (for example a stated maximum overshoot rate); cost the fallback; rules for λ ≤ 0 and the carry offset.
3. Cost by both conventions, wall 24–68 min per run, timeout from the smoke's s/step.
4. GATE=<id> in the commands; the OH1 v2 phase figure.
## For the main agent (charter §7: issues are routed by the main agent; this one touches the owner's §10)
`bench/runq.sh` contains no GATE check (grep finds none) and `bench/gate_check.py` does not exist. So charter §10 layer 1 ("runq.sh refuses every run except check_repro unless GATE=<id> ...") is not in code. The owner should know before any GPU time is requested.
R-H0p: FAIL
R-H00: FAIL
SIGN gate=P1 role=active rule=R-H00 verdict=FAIL by=active_admin:a4 contract_md5=70f4e956bce81bf64643e4c894692c19 items=R-H0p,R-H00
ROW: BLOCK
SIGN gate=P1 role=active rule=ROW verdict=BLOCK by=active_admin:a4 contract_md5=70f4e956bce81bf64643e4c894692c19 items=R-H0p,R-H00,R-H8,R-H10

## Consolidation, round 5 (active admin a4, 2026-11-30), md5 70f4e956bce81bf64643e4c894692c19
Notes on this md5: theory "VERDICT: BLOCK", closed "ROW: FAIL", knowledge "ROW: FAIL", active "ROW: BLOCK". Blocking: theory, closed, knowledge, active. The author gets the four notes as one batch. The admins do not conflict; their findings add up.
CONSOLIDATED: BLOCKED (theory, closed, knowledge, active)

## Flop convention (active admin a4, 2026-11-30; knowledge ruling held/knowledge_admin5/FLOP_RULING_2026-11-30.md)
series_flops is the one method: about 492F/step, 2.7e14 for 6 runs. The 9.3e14 figure is the a1s1b_red upper bound. The verdict is unchanged.

---
# Round 6: active admin a4, P1 rev 12, md5 fc25194a3f124094032af21547e47a2d (2026-11-30; full check)
This supersedes the round-5 verdict. The contract was rewritten on the owner's step-back decision (CHARTER appendix, commit 265735c: "a relatively accurate guess on R is more than enough ... try speed this up").
RULINGS: L9/L19 (cap = edge; only the estimator is chosen, L6); L40 (target-free, |η| < ρ(u), L7); L191 (no training run, L8); C390 (L28 "no step is "known inside R", so the label is "(i) left R or unclassified""); C391/C395 (guard and cap-set labels, L6, L9); charter line 24 (L14 "a self-consistency spread, not an error"). All OBEYED.
## Round-5 findings
- The spread read as binding (old L57): DROPPED with the bind frequency.
- The admissibility rule: REPLACED by the ratio rule (L21).
- Cost and wall: REDONE by series_flops.
- GATE: FIXED (L46).
- Cap-set label: FIXED (L9).
## R-H0p — PASS
- The only option is the estimator, from five candidates (L15–L20).
- The reference is the order-32 root test, "an estimate with no error bound against R" (L14). The ratios are estimate-relative (L29).
- L29: "The exact batch radius is at least the full-data radius, but no such order holds for the estimates". This is correct and corrects round 4's finding.
- The factor-2 tolerance (L13) is the proposer's reading of the owner's "relatively accurate guess", disclosed. Every candidate's worst ratio is reported, so the choice can be re-read at another tolerance.
- The why question is stated (L2), as the owner's lesson asks.
## Row
- R-H00: PASS. Decision (L12); precision a factor 2 on ρ, justified against the edge's early-to-late change (F10 0.41 → 0.11; F2 1.41 → 0.05); effort small; stop condition L22.
- R-H0a–c / Needed? block: PASS (L32–L34). R-H5: PASS (Lookups L50–L53).
- R-H6: PASS. The factor 2 is the decision's stated precision, not a design constant, and it is re-readable. CG at 64 iterations is a stated parameter.
- R-H8: PASS. Predictions are numeric (L40). Cost re-checked: reference 9 × 106F = 954F, candidates 214F, CG 192F, so about 1.4e3F per point; × 80 ≈ 1.1e5F ≈ 1.7e13 flops; 10–15 min on one lane, timeout 30 min.
- R-H10: PASS (exact command with GATE=<id>, runq.sh, smoke; L46 notes runq.sh has no GATE check yet, and G1 installs it). R-H13: PASS (check_repro). R-H14: PASS (rewritten on an owner decision). R-S3: PASS.
R-H0p: PASS
R-H00: PASS
SIGN gate=P1 role=active rule=R-H00 verdict=PASS by=active_admin:a4 contract_md5=fc25194a3f124094032af21547e47a2d items=R-H0p,R-H00
ROW: PASS
SIGN gate=P1 role=active rule=ROW verdict=PASS by=active_admin:a4 contract_md5=fc25194a3f124094032af21547e47a2d items=R-H0a-c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3

---
# Delta: P1 rev 12.1, md5 6e338d5c7b64d70873faa566cfa19938 (active admin a4, 2026-11-30)
The change is candidate 1 at L16: r_lin is "measured only as an estimate against the order-32 reference, never used as a cap or constraint in this task", and closed/SUMMARY:24 and F8 are cited. CHANGES L58 records it. R-H0p re-checked: this strengthens the cap-is-the-edge reading. PASS unchanged.
R-H0p: PASS
R-H00: PASS
SIGN gate=P1 role=active rule=R-H00 verdict=PASS by=active_admin:a4 contract_md5=6e338d5c7b64d70873faa566cfa19938 items=R-H0p,R-H00
ROW: PASS
SIGN gate=P1 role=active rule=ROW verdict=PASS by=active_admin:a4 contract_md5=6e338d5c7b64d70873faa566cfa19938 items=R-H0a-c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3

---
# Confirm: P1 rev 12.2, md5 294b7e53884f96d1b11de82705ce623c (active admin a4, 2026-11-30)
The changes, checked at the lines named in CHANGES L60:
- L21: "among candidates 2–5 ... Candidate 1 (r_lin) is reported but excluded from the choice: closed/SUMMARY:24 forbids it as a cap".
- L22: "on the over side, a factor 2 lets a step go up to 2× past the estimated edge, so outside R as estimated. That is E10 class (i) material, covered by the owner's tolerance".
- L41: the order-24 prediction is tied to F15's batch-vs-pool gap.
R-H0p: PASS. L22 states openly what the tolerance allows, and the owner's "a relatively accurate guess on R is more than enough" (265735c) covers a rough cap. For the main agent's next report to the owner (not blocking): the factor 2 is the proposer's reading of that phrase, and on the over side it allows design steps up to 2× past the estimated edge.
The row is unchanged: PASS.
R-H0p: PASS
R-H00: PASS
SIGN gate=P1 role=active rule=R-H00 verdict=PASS by=active_admin:a4 contract_md5=294b7e53884f96d1b11de82705ce623c items=R-H0p,R-H00
ROW: PASS
SIGN gate=P1 role=active rule=ROW verdict=PASS by=active_admin:a4 contract_md5=294b7e53884f96d1b11de82705ce623c items=R-H0a-c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3

## Consolidation, round 6 (active admin a4, 2026-11-30), md5 294b7e53884f96d1b11de82705ce623c
All four pass on this md5: theory (R-H0a PARTLY_ANSWERED, ROW PASS), closed (R-H0c NOT_DONE_BEFORE, ROW PASS), knowledge (R-H0b PARTLY_MEASURED, ROW PASS), active (R-H00 PASS, ROW PASS). No conflicts. Before GPU time: the code audit and the theory admin's R-H1b trace of p1_rough.py, G1's gate installed, and the owner's yes for the node. For the owner report: the factor-2 over-side note above.
CONSOLIDATED: ALL_FOUR_PASS

---
## Binding lines for gate v5 (active admin a4, 2026-11-30; appended, nothing above edited). The contract is bs_optimizer/active/inbox/2026-11-30_P1-cheap-R-rev12.2.md, md5 294b7e53884f96d1b11de82705ce623c. No RUN lines yet: they are added with the code audit, so runs= is the md5 of the empty RUN set.
CONTRACT: bs_optimizer/active/inbox/2026-11-30_P1-cheap-R-rev12.2.md
DECISION: which estimate of ρ(u) the design's cap uses, on both losses (OH1 v4 and later design steps).
AUTHOR: active_admin:a1 (instance 1, proposer)
QUOTE: bs_optimizer/active/inbox/2026-11-30_P1-cheap-R-rev12.2.md | Candidate 1 (r_lin) is reported but excluded from the choice
R-H00: PASS
SIGN gate=P1 role=active rule=R-H00 verdict=PASS by=active_admin:a4 contract_md5=294b7e53884f96d1b11de82705ce623c runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: PASS
SIGN gate=P1 role=active rule=ROW verdict=PASS by=active_admin:a4 contract_md5=294b7e53884f96d1b11de82705ce623c items=R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=P1 role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:a4 contract_md5=294b7e53884f96d1b11de82705ce623c items=R-H00

---
## RUN lines for gate v5 (active admin a4, 2026-11-30), copied word for word from P1_code.md (commit 58dc4c3, bench tree 7b758b78…). I checked that each run is in the contract's run order (smokes, then the main runs; for OH1v4 the smoke, T6 and T3c come before the design runs, which are re-signed after T6). R-H00 is re-signed with the runs md5.
RUN: P1_rough_smoke | YMODE=smoke YOUT=$SCRATCH/hn_logs/bso_P1_rough_smoke YCONMD5=294b7e53884f96d1b11de82705ce623c ./run_p1.sh
RUN: P1_rough | YOUT=$SCRATCH/hn_logs/bso_P1_rough YSMOKE=$SCRATCH/hn_logs/bso_P1_rough_smoke YCONMD5=294b7e53884f96d1b11de82705ce623c ./run_p1.sh
R-H00: PASS
SIGN gate=P1 role=active rule=R-H00 verdict=PASS by=active_admin:a4 contract_md5=294b7e53884f96d1b11de82705ce623c runs=c1013a5e5a94bb04a627368a7fd0e413 items=R-H00,R-H0p
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=P1 role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:a4 contract_md5=294b7e53884f96d1b11de82705ce623c items=R-H00

## Miss routing (active admin am2, 2026-11-30; SWARM_SETUP §0c, charter §6)
RULES_AT: 1a605cf HEAD: 48d1dec FRAME_DIFF: read (SWARM_SETUP §0c "every missed prediction is routed", cf0c6c7; no change to R-H0p or the active row)
ROUTED by=active_admin:am2
MISS-ROUTED: P1_rough_choice | no task: the run settled the choice itself (none passes; candidate 5, k32, stays; F21, used by OH1v4_MSE); the miss is a fact-based guess of which cheap estimate passes, direction held, and no pending decision depends on why the cheaper candidates failed
