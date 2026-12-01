# D4 (D4-5W-gain-on-SOAP rev 1) — closed admin master fork (closed_admin:cm), 2026-11-30 16:26, closed row, round 1
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1622_active-admin_D4-5W-gain-on-SOAP-rev1.md, md5 abf9c96228fba2e4319affd473ebde99 (checked, 42 lines). Brief: COORD term 2 (socket 1946880, checked against ROSTER.json at HEAD 39c32e0).
RULES_AT: 1919c28 HEAD: 39c32e0 FRAME_DIFF: read
(Frame diff 1919c28..HEAD read: CHARTER appendix +12 (incl. L401 R is not the focus; L408 do not optimize for one problem; L409 owner answers on the design scout: Theorem 5W's per-direction weighting allowed as a labelled design choice; Structural vs wording vs code; node rules), SWARM_SETUP +29 (§0a–§0c, STRUCTURAL/WORDING marking). BEST_STEP, AUDIT_RUBRIC, WORKER_GUIDE unchanged.)

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim; source /pscratch/sd/c/cainslie/hn_logs/held/masters/closed/RULINGS.md)
- L13: - **Batch (§7).** The batch best step is the same formula with the expected objective given what the step sees: the batch, the full kernel, and the uncertainty on each true kernel mode (what a method with perfect memory could track). It has the lowest expected full-data loss given the batch and on average over batches. The expected residual given the batch is an infinite series in the moments of the uncertainty (Theorem 13).
- L21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
- L22: - Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step.
- L23: - Batch: the step is computed from the batch; the full dataset is used only by the theory, to judge a step once it is fixed. The full kernel and the uncertainty on each true kernel mode are taken as known ("left as an infinite series on the moments"). No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data.
- L189: - The per-mode form of the expected residual for cross-entropy.
- L191: - Anything about more than one step or about the final loss.
Obeys? L13/L23 (batch best step; no per-mode trust levels; no distributional form): obeyed as a design choice — the 5W weighting is labelled "a design choice, not the theory's step" (L2) under the owner's yes (CHARTER L409); no distributional model; oracle quantities from second moments only. L21/L22 (no partial sum as a result; kernel at the end of the step): obeyed — Φ₁ is labelled a truncation (order 1, R dropped, kernel at θ) and scored against the real loss (L11, L20). L189: obeyed (L11 cites it; the gain is a per-tensor scalar, not a CE per-mode χ_k). L191: obeyed (end loss marked not decided, L11; no training run proposed).

## R-H0p (premise; whole contract)
1. Why question (L2): does the order-1 target g*_{G̃} (MEMORY_GAIN §10.3(b)) at SOAP's G̃ differ from the pooled g*_I (Thm 5) by what it buys on unseen sequences? Allowed: a measurement of what the theory does not decide (the size of the difference at this state and its value on the real loss).
2. **FINDING S1 (STRUCTURAL, R-H0p/R-H1 — the theory relied on is misstated).** L2: "Thm 5W §10.4(a) says they differ exactly when Cov_S(w, χ) ≠ 0", said of g*_{G̃} vs g*_I. MEMORY_GAIN §10.4(a) is a statement about g*_W = tr(WP)/tr(WS) with W diagonal in an orthonormal basis; §10.3(b) says of g*_{G̃}: "This is NOT tr(WP)/tr(WS) with W = G̃⁺GG̃⁺: the operator error couples to x̃", and §10.5: "with G̃ ≠ G, 3(b)'s form is the target". At G̃ ≠ G (SOAP's preconditioner is not G) the iff does not hold as stated, and L20's printed readout "Cov_S(w, χ)'s sign from the traces" names an object §10 does not define for g*_{G̃}. The measurement itself is sound; the theory statement it rests on for its why-question and its explanatory readout is wrong. Fix (text, minimal): say §10.4(a) holds for g*_W with W diagonal (e.g. W = G⁺, the case G̃ = G); at SOAP's G̃ the target is §10.3(b), not of that form, so whether g*_{G̃} differs from g*_I is computed here, not decided by §10.4(a); keep Cov_S(w, χ) only as a labelled diagnostic for a named diagonal W (e.g. W = G̃⁺ or G⁺), not as the criterion.
3. Options/rule (L7): open stage 2 iff ≥ 2 of 3 states show a paired one-step gain ≥ 20% with SE ≤ ⅓ of the difference; otherwise "5W ≈ pooled on CE here", stage 2 "not opened now", MSE re-asked after MSEgap. Allowed: a priority decision with a stated precision, no closure language, no bar.
4. Oracle quantities (L18): P̂ = x̃x̃ᵀ one realised draw, x on F, G on 256 sequences — each labelled a stand-in, both arms share them. Allowed. L38's "an upper limit on what any estimator of either target can buy" is not shown (real-loss decrease with a truncated objective and a one-draw P̂): WORDING W2.
5. R (L21): rough r_lin, labelled, divergence classes cited (CHARTER L387/L390, L401). Allowed.
6. No reference as a bar; SOAP is the operator whose memory is studied. No §8 claim.
R-H0p: FAIL (S1, structural, text fix).

## R-H0c (has it been done before?)
- OH5 (on hold; ON_HOLD HEAD L113–124: "What would settle it: that account first (charter stage 3), then published SOAP at 3 seeds"; closed notes OH5 items 1–5, L195ff.). D4 measures pooled vs 5W targets one-step on published SOAP; it does not claim to settle OH5 (L13). Not a repeat. OH5's settlement step 1 (closed notes OH5 item 2: one-step decrease with the measured gain against SOAP's fixed 0.1 at the same states) is not done by D4 and D4 does not say so: WORDING W1 (state it; optionally add a g = 1 − β₁ = 0.1 arm, which shares every quantity already computed).
- OH1 v4 (CE pooled-gain tie: −0.0229/+0.0333/+0.0026, mean +0.0043, paired SE 0.016, sd 0.028; OH1v4_theory.md L233 SCORED): cited correctly at L12 (training-run result; D4 is one-step at fixed states). Not a repeat.
- OH1 v5 (STATUS: on_hold_inconclusive; next "settle: MSEgap result; theory ruling on whether Theorem 5W changes the gain target; then a redesigned item-0 statistic"): L6/L13 call D4 "its settle item". D4 supplies a one-step CE measurement that informs the theory admin's ruling; it is not itself the ruling (WORDING W3). DSCOUT W3 (cross-ref) is met.
- OH1-r3 pi1 / arm 9 gain=pool 1.3741: pi1 excluded by Thm 1/Cor 4 (L13); arm 9 was a training run on bso.py's path. Not a repeat.
- MSEgap (signed rev 5.2; arms A/B pending): D4 is CE; its MSE leg waits on MSEgap arm B's saved states (L37). No overlap.
- F5 (pooled gain along SOAP, CE 0.046–0.224, 1 seed, rate 0.02): cited with labels (L12). F20 0.954 cited as an upper limit, not a gain (L12). F20/F21 provenance value 2.5505597591400146 verified at knowledge/soap/FACTS.md L466.
- closed/: C6 — published SOAP (L17; bench/a1late_state.py L34–36 imports third_party/soap, unmodified); C8–C11 not touched (G̃ is SOAP's own preconditioner, so C11 D1's v-handling is part of the object studied, not a defect).
R-H0c: NOT_DONE_BEFORE.

## Row
- R-H9: PASS — "not opened now", "re-asked after MSEgap" (L7); no closure of OH5, OH1 v5 or the 5W line.
- R-H14: PASS — new item, child of DSCOUT (L42); OH5 and OH1v5 do not move.
- R-H5: PASS — Lookups present (L40–42) and accurate on the cited items; W1/W3 are wording.
- R-H1: FAIL — S1 (g*_{G̃} attributed §10.4(a)'s W-form criterion). Stand-ins otherwise named (L18).
- R-H3: PASS — order 1, R dropped, kernel at θ, scalar per tensor, transport dropped, O4 η* first order, all labelled (L11, L18, L19); Φ₁ validated against the real loss (L20).
- R-H4: PASS — published SOAP (soap.py d90c23e2…, unmodified) at tuned CE rate 0.025 (F1c); no per-flop claim.
- R-H11: PASS — "1 seed, 3 states, CE, single-problem, preliminary" (L38); the decision only defers.

## Findings
STRUCTURAL: S1 (above).
WORDING (never block): W1 OH5 settlement step 1 not addressed — say so, or add a g = 0.1 arm. W2 L38 "upper limit on what any estimator … can buy" → "oracle comparison (same oracle quantities in both arms)". W3 L6/L13 "D4 is its settle item" → "informs OH1 v5's settle item (the theory admin's ruling)".

## Required fix (structural)
1. L2 (and L20's readout): restate the theory relied on as in S1: §10.4(a) for diagonal W only; at SOAP's G̃ the target is §10.3(b), whose difference from g*_I is computed here, not decided by §10.4(a).

VERDICT: BLOCK
DECISION: whether D4 stage 2 is opened (a predictable estimator of g*_{G̃} for SOAP-basis memory, then a training run), or SOAP-basis memory keeps the pooled target (M-b) / fixed β (M-a) on CE.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1622_active-admin_D4-5W-gain-on-SOAP-rev1.md | Thm 5W §10.4(a) says they differ exactly when Cov_S(w, χ) ≠ 0
QUOTE: bs_optimizer/theory/MEMORY_GAIN.md | This is NOT tr(WP)/tr(WS) with W = G̃⁺GG̃⁺: the operator error couples to x̃.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1622_active-admin_D4-5W-gain-on-SOAP-rev1.md | OH5 (measured per-tensor gain replacing β₁; on hold for want of a theory-backed account): D4 tests a theory target, one-step, before any run.
QUOTE: bs_optimizer/closed/SUMMARY.md | No closure from one seed, an untuned or re-implemented baseline, or a setup with an open bug.
R-H0c: NOT_DONE_BEFORE
SIGN gate=D4 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=abf9c96228fba2e4319affd473ebde99 items=R-H0c
ROW: FAIL
SIGN gate=D4 role=closed rule=ROW verdict=FAIL by=closed_admin:cm contract_md5=abf9c96228fba2e4319affd473ebde99 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
