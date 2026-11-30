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
