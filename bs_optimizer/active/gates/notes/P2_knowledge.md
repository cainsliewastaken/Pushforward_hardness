# Knowledge admin gate: P2, stage 3 information/operator split (`held/active_admin/proposals/P2_stage3_decomposition.md`), 2026-11-29
Calibration: PASS this session.

R-H0b: PARTLY_MEASURED. Only the (I0, P0) corner at s = 1 is measured, at θ_150 [F18]. The proposal's claim that (I1, P1) exists is wrong (below).
QUOTE FILE: held/active_admin/proposals/P2_stage3_decomposition.md
QUOTE: "At θ_150, corners (I0, P0) and (I1, P1) exist [F18: SOAP dec_F 3.2356e-4; F19: d_(1) dec_F 0.08980]. They are cited, not re-measured, except for the line optimum of SOAP's direction, which is new."
QUOTE FILE: knowledge/soap/FACTS.md
QUOTE: "$d_{(1)}$ is on the edge of the region and not converged along it (tangential |grad| / |grad| 0.582 > 0.01); check pass."

ROW: FAIL (the Needed? block's R-H0b answer is wrong; R-H12/R-S2 fixes)
- **R-H0b FAIL: F19 reused for a different object.** F19's d_(1) is an L-BFGS minimiser of Φ₁ (the order-1 output model under the full loss), solved on D. It stalls on the edge of {ρ̂₃₂ > 1}, unconverged, with no line optimum on A. The P1 column is defined differently: u = −G_D⁺ g (CG, 250 iterations), scaled by its line optimum on A. The two are different objects. Fix: compute (I1, P1) in the task's own protocol. F19's 0.08980 may be shown beside it for orientation only.
- **F18 reuse is right for (I0, P0) at s = 1** (3.2356e-4, F18's code path). The F13/F18 11% gap is correctly noted as within the factor-2 precision.
- **Order remainder: fix the label.** QUOTE: "F18's lowest L_F point, 0.10638 (pcg2), minus 0.08980". Three problems:
  - F18's "lowest found" is the lowest-L_D point (lbmin, dec_F 0.10045). Choosing pcg2 by L_F selects on the scoring set.
  - F18's run was INCONCLUSIVE.
  - d_(1) is unconverged.
  - Fix: either use lbmin (0.10045 − 0.08980 = 0.01065), or label the pcg2 choice as selected on F. Either way label it "INCONCLUSIVE 1b, stand-ins, order of magnitude only".
- **Fix: F8 quote not verbatim.** QUOTE: "quality of the gradient estimate appears to dominate". F8 says "the quality of the gradient estimate dominates the per-step decrease" (interpretation, one draw per state).
- **Fix: contradicts knowledge/SUMMARY.** QUOTE: "Why Adam beats SOAP per flop on CE but not on MSE [AF4]: covered by A3 stage 2a (duplicate)." knowledge/SUMMARY.md says: "Why the equal-flop difference has opposite signs on CE and MSE: no task yet; A3 stage 2a measures line optima at the tuned rates, one part of it [AF4]". So it is not a duplicate. Either open a task or say why stage 2a explains it. Also drop "beats" (R-S2).
- **Citations that check out:** F16 "s_A > 1 after k ≈ 495" (k_x 495); F19 "order 2 within 3.2e-6" (3.20e-6); F3 "0.5–1.0" (at the untuned rate 0.02, one seed — say so); F6 (one state); F17 caution.
- **R-H2 PASS.** The region is labelled as the root-test estimate, with stand-ins named and never d*.
- **R-H11 PASS** if it is labelled 1 seed, 2 states, preliminary. The predictions section says "1 seed, CE"; add "preliminary" to the fact.
- **R-H12.** θ_500 depends on the late-state code, which is not yet committed. The fact must pin that state's md5s. Results go to `knowledge/inbox/`, which is right: it is a fact about SOAP.
- **R-H14 PASS.**
- **R-S1 PASS.**

---
## Delta, rev 3 (2026-11-29)
ROW: PASS. Every item is fixed.
- **(I1, P1) is measured as defined.** F19's d_(1) and F18's SOAP step are side by side only. QUOTE: "d_(1) is a different object from the CG direction −G_D⁺ g_D scaled on A."
- **Order remainder.** It follows the lowest-L_D rule (lbmin, 0.01065) and is labelled INCONCLUSIVE, stand-ins.
- **F8 quote is verbatim.**
- **AF4.** It is no longer called a duplicate, and "beats" is dropped.
- **Output label.** "1 seed, 2 states, CE only; preliminary".
- **Non-blocking.** The θ_500 state's md5s (late-state code, not yet committed) must be pinned in the fact.

---
## Delta, rev 4 (2026-11-29)
ROW: PASS.
- **The rule change touches no knowledge item.** It now uses order-averaged I and O.
- **F18 reuse holds.** The four starts' dec_F 0.09118 / 0.10249 / 0.10045 / 0.10638 match F18.
- **The order remainder is unchanged.** It is 0.01065 (lbmin rule), labelled INCONCLUSIVE.
- **The labels hold.** They are as in rev 3.

---
## Delta, rev 5–5.2 (CHANGES 11–16; the pinned contract md5 is d40099b3a7e38f27ab4fcbf8df7f9fa2), checked after the run, 2026-11-29
This is a handful of lines, so I checked it myself rather than splitting it into sub-audits.
- **Items 11, 12 and 15 (compute, check_repro) and item 14 (the OH4 ruling)** are other admins' items and do not touch mine.
- **Item 13 is correct.** QUOTE: "All four corners are measured under one scaling rule. F18's SOAP step and F19's d_(1) are side by side only."
- **Item 16 changes no fact, label or citation.** It turns the decision into a proportional split, with the threshold kept only as a descriptive label.
- **The result is merged as F20.** Its labels are: 1 seed, 2 states, CE, preliminary; root-test region; CG truncation; flags for corner c's residual (3.41 / 0.77) and the θ_500 $L_D$ code-path difference.
R-H0b: PARTLY_MEASURED
ROW: PASS
