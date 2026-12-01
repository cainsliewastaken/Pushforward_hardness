# S5COMMON rev 1 — closed row, round 1 (CLOSED ADMIN fork of the calibrated closed master closed_admin:cm), 2026-11-30
Brief: ACTIVE master am3 (socket 1205759 = ROSTER.json active role at HEAD 35c0b7d). Gate ID S5COMMON. Findings marked STRUCTURAL (blocks) or WORDING (never blocks; owner rule, CHARTER appendix "Structural vs wording vs code").
RULES_AT: 1919c28 HEAD: aa1f80e FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1757_active-admin_S5COMMON-readout-rev1.md, md5 3665935ce05a4387127ddda082fd1861

Frame diff read (1919c28..HEAD, CHARTER +28, SWARM_SETUP +31), incl. "Rankings of published optimizers are not results", "R is not the focus", "The theory is the novel part: derive, don't recombine", "Structural vs wording vs code", "One pass per directory per task".

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim from held/masters/closed/RULINGS.md)
- L9: - **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
- L21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
- L24: - Status: the best step is "a theoretical object that can't ever be computed. its just the guide for design decisions". The infinite series fits the whole space; practical optimizers are compared with the expansion truncated where appropriate, since no momentum or preconditioner models all the higher-order terms. That is a limit of computation, not of the theory.
- L191: - Anything about more than one step or about the final loss.
Obeyed? L9: the cap is "min(η̂, ρ̂(u))" with ρ̂ a labelled rough estimate and cap-set steps never called inside R (L27): obeyed (but see W2 on the r_lin wording). L21: Δ₁ is the order-1 (Φ₁) objective, not a result in itself; the contract uses it as the measured quantity (S1 below): NOT obeyed in spirit at the readout. L24: candidates are compared with the expansion truncated, allowed. L191: nothing about training is claimed, but the one-step scope is not stated in the contract (W1).

## R-H0p (whole contract, in BEST_STEP terms): PASS on the premise, with S1 recorded under R-H1/R-H3
- Why-question (L2): which candidate step has the largest one-step decrease per flop at common CE states. A design ranking of OUR candidates (D3, D4-A1/A3, D6-a/b) for DERIV S4: allowed (owner, "derive, don't recombine": DERIV is the main line).
- SOAP (S, L28) enters as "the reference": SOAP's own step at its own state, the base every candidate modifies (same state, prior or direction). Pairs against S are yardsticks for our designs. No ranking of published optimizers is reported as a result, and no bar (DERIV L88 "side by side with SOAP, Adam and Muon (no bar)"). Allowed; label it so (W3).
- Pair rule (L35–36): U_ij with E12 (b)'s two-term SE, settled at |U| > 2 SE, stated as a convention with its false-settle rate (union-bound 1.3 over 15 pairs). Not a self-consistency spread read as an error bound (C9). Allowed; see W4 on which pairs decide.
- Cap and divergence: cap-set steps "never inside R" (L27); non-finite classified per E10 (L64). Allowed.
- No distributional model in the decision (the t₇ normal-units rate is labelled a convention, E12 (e)). No §8 claim.

## R-H0c (first): NOT_DONE_BEFORE
- F18–F20 / A1 stage 3 (P2): F20 scored stand-in corners (b, c, d) at θ_150/θ_500 on F seed 31002 with one draw, an information/operator split, no per-flop pairs (contract L12–13). S5COMMON scores the design candidates themselves, per flop, crossed B = 8 × F. Different object; difference stated.
- D3 (rev 3.1 f6142a70: k = 500/545/585, 1 batch, F 31002), D4 (rev 2: k = 300/500/550, 64 batches, set A), D6 (rev 4.3 1f3b9b07: k = 150/500, 64 batches, seeds 61000–61063): none has run (L12). S5COMMON builds their candidates read-only on its own common states, batches and F, so cross-candidate pairs exist; their own protocols are unchanged (L34). Not a repeat of measured cells.
  - Overlap to state (W5): D4's own 64 batches include 41000–41007 at k = 300/500/550 (L23), so D4-A1/A3 at those batches and states will be built twice (scored on set A in D4, on F here).
- P7 item 2 (RUNS L447, reference solves at k = 400/500/550): θ_500 shared, different quantity (lagged solves). Not cited (W5).
- D1 (Muon states): cited by DERIV as a reference only (DERIV L102); not touched here.
- closed/ (C6 no re-implemented SOAP: published soap.py used; C8 no SOAP-settings tuning; C9, C10, C11 untouched); ON_HOLD OH4/OH6 not settled or touched (no diagonal model, no settings solve).
- But the closed record's "must not be repeated" bears on the readout: S1.

## Row
- R-H1: FAIL (S1). R-H3: FAIL (S1).
  - S1 STRUCTURAL (R-H1, R-H3; contract L8, L35, L38): the readout's Δ₁(d) = −(x_sᵀd + ½dᵀG_sd) on F is the order-1 (Gauss–Newton quadratic) model decrease, which DERIV labels "[truncation: order 1 outside O5's line scale; kernel at θ], never the target" (DERIV rev 1.9 L85). The contract uses it as the measured quantity: the stop line reports "the predicted-versus-measured S5 differences" (L8), while the per-sequence real-loss decrease on F is computed only at cap-set states (L38). DERIV's S5 is the validation step (R-H3): "S2's and S4's predicted one-step decreases are checked against S5-common's measured ones ... before S4 is used" (DERIV L104), and E12's measured object is ΔL_F, the one-step decrease on F (ESTIMATORS L173). Checking an order-1 prediction against the order-1 model validates the algebra, not the truncation. The closed record: "No explanation built on before it predicts measured decreases" (closed/SUMMARY L27), and the full GN quadratic "off by a factor of 2 for the large step" (closed/SUMMARY L42; F6). The candidates D3 and D6 take O4's scale, which maximises this same quadratic along u, at steps well past SOAP's (A5 s_A 2.4–13.3 at late states), the regime where F6 saw the factor 2.
  - Fix S1: compute the per-sequence real-loss decrease ΔL_F(d) on F for every candidate, batch and state (one forward per 32-sequence block, about |F|/32 F per candidate-batch, a third of the jvp scoring), apply U_ij and E12 (b) to it as well, use it as S5's measured side, and say which quantity S4's ranking uses; label Δ₁ "[truncation: order 1, kernel at θ, R dropped]".
- R-H9: PASS. Ties and settles are reported; no candidate is closed or shelved by the ranking (L36, L52).
- R-H14: PASS. New item (L69); no movement history.
- R-H5: PASS (Lookups present, L66–69; the R-H0c answer is right). Text gaps: W5.
- R-H4: PASS. Published SOAP (soap.py d90c23e2…, unmodified, L17); one cost convention (FL1, counts tagged count or [model], L39–46).
- R-H11: PASS. "1 seed, CE only ... single problem: preliminary" (L3).

## WORDING (never block)
- W1: say in the why-question and decision that the ranking is of one-step decrease per flop at these states, not training per flop (BEST_STEP §8 L191; DERIV L88 "Not claimed: optimality over a run").
- W2: L22 "rough R, r_lin/k32 (F21)": state that the cap is ρ̂₃₂ (the cost line, L56) and that r_lin is never a cap (closed/SUMMARY L26).
- W3: label S "the base step (published SOAP at its own state), a reference point; pairs against S are yardsticks, not a result about SOAP" (owner, "Rankings of published optimizers are not results").
- W4: say which pairs DERIV S4 decides on (DERIV L83: 3 pairs among D3/D4/D6) so that the 15-pair union bound (1.3 per state) is not read as the decision's error.
- W5: Tried before (L69): cite F20/A1 stage 3, P7 item 2's θ_500 reference solves (RUNS L447), and D4's own cells at batches 41000–41007, k = 300/500/550 (built twice; say whether the steps are shared).

VERDICT: BLOCK (S1)
QUOTE: bs_optimizer/active/inbox/2026-11-30_1757_active-admin_S5COMMON-readout-rev1.md | Δ₁(d) = −(x_sᵀd + ½dᵀG_sd) on F
QUOTE: bs_optimizer/active/inbox/2026-11-30_1757_active-admin_S5COMMON-readout-rev1.md | the predicted-versus-measured S5 differences
QUOTE: bs_optimizer/active/inbox/2026-11-30_1757_active-admin_S5COMMON-readout-rev1.md | U is computed on the per-sequence real-loss decreases as well, and printed beside Δ₁
QUOTE: bs_optimizer/closed/SUMMARY.md | No explanation built on before it predicts measured decreases.
DECISION: DERIV S4's per-flop ranking of the candidates below, at 15% precision
R-H0c: NOT_DONE_BEFORE
SIGN gate=S5COMMON role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=3665935ce05a4387127ddda082fd1861 items=R-H0c
ROW: FAIL
SIGN gate=S5COMMON role=closed rule=ROW verdict=FAIL by=closed_admin:cm contract_md5=3665935ce05a4387127ddda082fd1861 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
Required fix (STRUCTURAL): 1. S1 as above: real-loss ΔL_F on F at every state for every candidate, U and E12 (b) applied to it, used as S5's measured side; Δ₁ labelled a truncation.
