# Gate note: P5 rev 1 (P2's split on MSE) — theory admin, instance theory_admin3, 2026-11-29

- **Audited:** `$SCRATCH/hn_logs/held/active_admin/proposals/P5_split_on_mse.md`, md5 33d53528674359f0bab8af85f93d8cb3.
- **Calibration:** PASS this session.
- **Authorship:** not the author.
- **How the audit was split (SWARM_SETUP §2a):** small, done directly.

## R-H0a
- **Not decided:** the corner sizes on MSE at these states. BEST_STEP gives no closed form at a state, so they are measured, as in P2.
- **Answered in direction:** the operator matters more where the residual is ill-conditioned across kernel modes.
  - DESIGN O3, verbatim: "Errors in a direction cost in proportion to that direction's eigenvalue".
  - With squared error, G is the exact Gauss–Newton part of the Hessian with no softmax damping, so a better operator gains more there.
  - This gives the direction of the CE/MSE difference, not its size.

## R-H00: FAIL
1. **The decision rests on a threshold.**
   - QUOTE: "If MSE's operator share is ≥ 0.3, the MSE design gets operator work (the order-2 scale and the GN solve) alongside memory."
   - The 0.3 is an underived threshold that the decision depends on. P2 was revised for exactly this reason (rev 5.2: "the decision must not depend on an underived constant").
   - Use the proportional split per loss, as P2.
2. **The decision can read the region and the solver instead of the operator.**
   - P2's after-run R-H2b (`$SCRATCH/hn_logs/held/theory_admin3/P2_after_run.md`) found two things:
     - at θ_150, O was edge-bound (b, c and d on the edge of {ρ̂₃₂ > 1});
     - corner c was not −G_D⁺m (CG residual 3.41 at 250 iterations).
   - On MSE the noise in m is larger (F5: pooled χ up to 0.68) and λ spans more orders, so both effects are likelier.
   - Without an edge flag rule and a converged c, an operator share read on MSE can be an artefact of the region and of CG.

## R-H7: FAIL
- P5 reuses P2's script, whose corner-c CG blow-up (residual 1.05 at 64 → 3.41 at 250 iterations) is unexplained.
- That result bears on P5's O, so it is to be explained or fixed first:
  - check `stepgap.cg` against a direct solve on a subset, or keep the best-residual iterate and report its residual;
  - a corner whose residual is above 0.5 is labelled "not a G⁺ solve" and excluded from O.

## Prediction (memory share I/(I + max(O, 0)), order-averaged as P2, 1 seed, MSE at the tuned rate 0.015)
**Basis: facts in place of a theory number.**
- F8 at MSE rate 0.01 (older; linearised cap; ratios to SOAP's decrease):
  - MSE 150: soapP_L 2.1, gn_L 5.6, pcgB 8 iterations 2.5;
  - MSE 500: soapP_L 12.9, gn_L 64, pcgB 2.8.
- OH1 v2 MSE: the GN-operator design at 5.29 / 7.57 / 5.67, against SOAP's 12.33 / 9.27 / 11.03 per step.
- Mapping the corners: a ≈ SOAP's line optimum (about 1–1.5 units), b ≈ soapP_L, d ≈ gn_L, c ≈ pcgB.
  - θ_150: I ≈ 2.0 and O ≈ 2.4 units, so share ≈ 0.45.
  - θ_500: I ≈ 36 and O ≈ 26, so share ≈ 0.58.
- **Prediction:**
  - memory share 0.50 (90% 0.25–0.80) at each MSE state;
  - P(≥ 0.8 at both) = 5% (proposer 45%);
  - O/I ≈ 0.7–1.2 (proposer 0.1–0.3).
- **Caveat:** if the edge binds at b and d, as at CE θ_150, O falls and the share rises toward the CE value. That is P(share > 0.8 at either state) = 25%, mostly from edge binding.
- **Corner a:** SOAP's MSE step at state 150 is probably near or past the root-test estimate (F2 at rate 0.01: 2.12 at step 105, 0.28 at 205). P(m(d_SOAP) > 1 at θ_150) = 35%. The proposal's rescaling rule for that case is stated.

## Row
- **R-H1: PASS.** The corners are named stand-ins, as in P2.
- **R-H2 / R-H2a: PASS.** The root-test region and its error are stated. F15's caveat (the estimator is unvalidated at m ≫ 1) is cited, and the smoke checks it.
- **R-H3: PASS.**
- **R-H6: PASS.** No design.
- **R-H7: FAIL** (above).
- **R-H8: PASS.** The proposer's numbers are given, mine are added, and the cost is stated.
- **R-H11: PASS.** 1 seed, 2 states, preliminary.
- **R-H14: PASS.**
- **R-H00: FAIL** (above).
- **R-H0** (Needed? block and Lookups): present. "As P2" is acceptable, since P2 is committed.

## Required fixes
1. **R-H00:** replace the 0.3 threshold by P2's proportional split, per loss.
2. **R-H00 and R-H7:** explain or fix the corner-c CG of P2's script before reuse. Report the CG residual and exclude corner c from O when its residual is above 0.5. Report edge flags. Where b and d are both on the edge, label O "edge-bound".

Text, plus one small code check.

R-H0a: PARTLY_ANSWERED
ROW: FAIL
