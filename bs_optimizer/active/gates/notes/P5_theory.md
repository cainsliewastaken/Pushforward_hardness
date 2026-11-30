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

---
# Theory admin instance 5 (theory_admin:t5): audit of P5 rev 2. SUPERSEDES instance 3's notes above on rev 1.
Checked: `$SCRATCH/hn_logs/held/active_admin/proposals/P5_split_on_mse.md` rev 2, md5 59fca974d5d59bc3522360adbbaa1fcf. Theory: DESIGN O1, O3, O4; theory/ESTIMATORS.md E7, E8; ACCOUNTS (1), (5). Facts: F8 (MSE rows, stand-in), F14, F15, F20. Calibration: PASS this session.
DECISION: whether the effort split between memory and operator is set per loss.
QUOTE: bs_optimizer/theory/DESIGN.md | Errors in a direction cost in proportion to that direction's eigenvalue
QUOTE: bs_optimizer/theory/ESTIMATORS.md | their decreases compare how far each ray can go inside the region

## Hard rules first
- R-H0: Decision, Needed? and Lookups blocks are present; the R-H0a answer is right when checked (O3 gives the direction of the CE/MSE difference, not its size). PASS.
- R-H2: the region is the root-test estimate, labelled; F15's caveat is carried. PASS.
- R-H2a: the root test (2–9%) is within the ±0.1 share precision. PASS for R. The CG exclusion rule fails, below (R-H6/R-H1).

## R-H6 / R-H1: FAIL (the 0.5 residual rule is not derived as claimed)
The contract says: "a residual of 0.5 bounds the solve's error to within a factor of about 2 in the G-norm". That is false in general. With solve error e = u − u*, Ge = r (on range G), the G-norm error is eᵀGe = rᵀG⁺r, while the target is u*ᵀGu* = gᵀG⁺g. For |r|/|g| = 0.5 the ratio rᵀG⁺r / gᵀG⁺g can lie anywhere in [0.25/κ, 0.25κ], with κ the condition number of G on its range: unbounded for the near-null directions a pseudo-inverse keeps. CG makes the residual small first in the large-eigenvalue directions, so a Euclidean residual of 0.5 is compatible with a large G-norm error in the small-eigenvalue ones, which by O3 are cheap to err in, but the step's size there is what the line optimum then scales. The decision depends on this constant (it decides whether corner c enters O), so under R-H6(c) it must be derived or the decision made independent of it.
Also: corner d (−G⁺g_D) is a CG solve too. Rule (ii) excludes any corner over the threshold, but then "O from d − b alone" is undefined if d fails; the contract does not say what happens.

## R-H0a: PARTLY_ANSWERED (corner sizes measured; O3 gives only the direction).

## Prediction (derived where the theory reaches; R-H8)
- O3 and ACCOUNTS (1): on MSE the residual is ill-conditioned across kernel modes and errors cost in proportion to eigenvalue, so with free scaling the operator share is larger than on CE.
- E8 and F15 pull the other way: SOAP's MSE steps sit far outside the root-test estimate (F15), so at θ_150 most corners are scaled to the region's edge, where their decreases compare how far each ray goes inside the region, not the operators. That shrinks the measured O there.
- Memory share I/(I + max(O, 0)): θ_150 0.65 (0.35–0.9), with b and d both edge-bound at ≥ 2 of 3 seeds (60%); θ_500 0.45 (0.2–0.8), fewer edge flags (35%).
- P(MSE split differs from CE's 0.954 by more than its seed spread) = 70%. Seed spread of the share ±0.1–0.2 (60%).
- P(corner c over the residual threshold at ≥ 1 seed-state) = 45%; P(corner d over it at ≥ 1) = 25%.
- m(d_SOAP) at s = 1 above 1 (outside the estimate) at θ_150 at ≥ 2 seeds: 45%.

## Rest of the row
- R-H00: PASS (proportional split, ±0.1, seeds 3, effort, stop rule).
- R-H1b: N/A until the MSE wrapper and the CG check exist; at the code audit, trace corners c and d to −G_D⁺(·) by CG with the residual logged.
- R-H3: PASS (order 1 of the operator corners stated through P2). R-H7: PASS for the CG-first ordering itself. R-H8: PASS with the numbers above; cost ≤ 7e13 flops, 15–20 min. R-H11: PASS (3 seeds, MSE preliminary). R-H14: PASS.

## Required fix (text only)
1. R-H6 / R-H1: drop "derived" for the 0.5. Either (a) report O with and without each CG corner, and let the decision use only the versions whose conclusion (same split or not, against CE's 0.954 and the seed spread) does not change; or (b) use a criterion tied to the G-norm, e.g. accept a CG corner only when the order-1 model decrease −g·u − ½uᵀG_Du has stopped increasing over the last iterations (CG's G-norm error is monotone), stated as a truncation.
2. State the rule when corner d fails (O not reported for that seed-state, and the share read from the others).
R-H0a: PARTLY_ANSWERED
SIGN gate=P5 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:t5 contract_md5=59fca974d5d59bc3522360adbbaa1fcf items=R-H0a
ROW: FAIL
SIGN gate=P5 role=theory rule=ROW verdict=FAIL by=theory_admin:t5 contract_md5=59fca974d5d59bc3522360adbbaa1fcf items=R-H6,R-H1,R-H00,R-H8

---
# Theory admin instance 5 (theory_admin:t5): addendum to my P5 rev 2 audit above, after theory/ESTIMATORS.md E9 and the code-trace report (`held/theory_admin3/codetrace_P1_P4_P5_P6.md`). ROW stays FAIL, with one more item; the 0.5-threshold finding is confirmed independently by the sub-auditor.
DECISION: whether the effort split between memory and operator is set per loss.
QUOTE: bs_optimizer/theory/ESTIMATORS.md | So "CG on m" is not $-G^+m$.
- **R-H1 (added): corner c is not the theory's object.** E9 [exact]: SOAP's m, built from gradients at earlier weights, need not lie in range(G_D(θ)), and CG on Gu = −m with singular G does not converge to −G⁺m; the theory's object is −G⁺P_range m. The code (a1s3_split.py 255-260 → stepgap.py 94-121) runs CG on m directly. The sub-auditor's measurement (m has a 2e-2 component along the exact null directions; corner c's iterate 0.13 along them; spot-check pending, not relied on for the verdict) is consistent with F20's residual growing 1.05 → 3.41. So P5's rule (ii) would exclude corner c for a structural reason, at every state and seed, and "O from d − b" becomes the only operator reading.
- Fix (adds to fixes 1-2 above): project m onto range(G_D) before the solve (remove the known exact null directions: attention q/k and v/o symmetries, LayerNorm scale), or solve the least-squares problem (CG on G² d = −G m, or MINRES-QLP, which return G⁺m). Check d's right-hand side the same way (E9's last line; g_D is computed at θ, so it should pass).
- Prediction update: P(corner c over the threshold at ≥ 1 seed-state) rises from 45% to 90% if the code is unchanged; with the projection, 25%.
R-H0a: PARTLY_ANSWERED
SIGN gate=P5 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:t5 contract_md5=59fca974d5d59bc3522360adbbaa1fcf items=R-H0a
ROW: FAIL
SIGN gate=P5 role=theory rule=ROW verdict=FAIL by=theory_admin:t5 contract_md5=59fca974d5d59bc3522360adbbaa1fcf items=R-H6,R-H1,R-H1b,R-H00,R-H8

---
# Theory admin instance 5 (theory_admin:t5): delta check of P5 rev 3 (md5 ffe7f3f74ecd737a7e86b2b82913d7b6). Supersedes my rev 2 signatures above. Part-audit by a prediction sub-auditor (round 3); I re-read contract lines 19–28.
DECISION: whether the effort split between memory and operator is set per loss.
QUOTE: bs_optimizer/theory/ESTIMATORS.md | So "CG on m" is not $-G^+m$.
- Round-2 fixes applied: (A) the 0.5 residual rule is dropped as underived (line 100, with the [0.25/κ, 0.25κ] ratio at line 24); the decision uses only conclusions that hold with and without each CG corner, else "not resolved" (line 26), which makes it independent of any acceptance constant; a stall criterion on the order-1 model decrease is stated as a truncation with its settings disclosed (line 25). (B) Corner d excluded: O not reported for that seed-state (line 28). (C) E9: project the right-hand side onto range(G_D) by removing the known exact null directions, or solve least squares (CG on G²d = −Gm, MINRES-QLP), with d's right-hand side checked too and a direct-solve check on a subset (lines 19–23). All PASS.
- Non-blocking text fixes:
  1. The stall rule is monotone only when g is the solve's own right-hand side (for c, the projected m; for d, g_D): CG's G-norm error is non-increasing, so ½gᵀG⁺g − ½‖u − u*‖²_G is non-decreasing. Say so. And "a stalled model decrease means ..." should read "is taken as ...": CG can plateau, then drop. Line 9 still calls c's 3.41 a failure of "the validity rule below", which is no longer a residual rule.
  2. Euclidean removal of null-space directions gives G⁺(m − P_S m) = G⁺m exactly (G symmetric, range ⟂ null), but CG converges only if S covers m's whole null part. The symmetries span only part of null(G_D) on a finite D, and the LayerNorm scale direction is near-null (ε = 1e-6), not exactly null. List the projection under Truncations; the least-squares route is the exact one. Name the option used in the fact label (line 79).
  3. If d is excluded at every seed-state of a state, the share is not reported for that state.
- R-H1b at the code audit: no P5 code exists yet; bench/a1s3_split.py 255–260 still runs CG on m without projection. Check the projection or least-squares solve, the snapshots at 1000, the model decrease logged often enough for the last-10% window, and the subset direct solve.
- Prediction restated: memory share θ_150 0.65 (0.35–0.9), b and d edge-bound at ≥ 2 of 3 seeds (60%); θ_500 0.45 (0.2–0.8), edge flags at fewer (35%); split differs from CE's beyond its seed spread (70%); seed spread ±0.1–0.2 (60%); m(d_SOAP) > 1 at θ_150 at ≥ 2 seeds (45%). Re-read under the stall rule: corner c rejected at ≥ 1 seed-state 25% with the projection (90% without it); corner d rejected at ≥ 1 seed-state 20%; with-c and without-c versions agree on the per-loss verdict (70%).
- Hard rules: Needed? and Lookups present (E8, E9, F20 cited); R-H2 PASS; R-H2a PASS (the 24→32 change labelled "+1.1% to +12.5% (measured)", a spread, not a bound, per ACCOUNTS (7)).
R-H0a: PARTLY_ANSWERED
SIGN gate=P5 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:t5 contract_md5=ffe7f3f74ecd737a7e86b2b82913d7b6 items=R-H0a
ROW: PASS
SIGN gate=P5 role=theory rule=ROW verdict=PASS by=theory_admin:t5 contract_md5=ffe7f3f74ecd737a7e86b2b82913d7b6 items=R-H6,R-H1,R-H00,R-H8

---
# theory_admin:t5, re-check of P5 rev 3 for the P1 error (ESTIMATORS E10)
DECISION: whether the effort split between memory and operator is set per loss.
QUOTE: bs_optimizer/theory/ESTIMATORS.md | So an arm that removes the cap does not test whether a cap is needed.
- No option or rule treats staying inside R as optional: every corner, corner a included, is scaled to its line optimum inside the root-test region, a rescaled SOAP direction is labelled as such, and edge-bound corners are flagged (E8). m(d_SOAP) at s = 1 is reported as a measurement of where SOAP's own step lies, not used as an arm. F8's uncapped one-step values (line 51) are cited only as evidence that the region binds the operator corners on MSE, which is E10 item 2's binding question, correctly read.
- Verdict unchanged.
R-H0a: PARTLY_ANSWERED
ROW: PASS
SIGN gate=P5 role=theory rule=ROW verdict=PASS by=theory_admin:t5 contract_md5=ffe7f3f74ecd737a7e86b2b82913d7b6 items=R-H0a,R-H3
