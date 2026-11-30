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

---
# theory_admin:t6, full audit of P5 rev 4 (2026-11-29; R-H0p on the whole contract; sub-audit `$SCRATCH/hn_logs/held/theory_admin6/subaudit/P5_theory_draft.md`; blocking lines re-checked by me against the contract)
Audited: `$SCRATCH/hn_logs/held/active_admin/proposals/P5_split_on_mse.md`, md5 4d93240b14ad39dc27b0eaee5250da80. Calibration: PASS 12/12 this session. Not the author.
RULINGS:
- BEST_STEP line 9 "There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." and line 21 "No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — VIOLATED in wording: an order-1, current-kernel, R-dropped stand-in is called "the theory's object" (it was copied from ESTIMATORS E9's old wording, corrected today).
- BEST_STEP line 22 "the kernel is the one at the end of the step." — the range projection uses G_D(θ); fine as a solver fix for the stand-in, not as the theory's null-space rule.
- BEST_STEP line 191 — obeyed (one-step split; no end-loss claim), except that the recorded theory prediction leans on ACCOUNTS (1), a facts-based per-flop account.
OWNER QUESTION: none (no design choice uses an excluded object; the faults are misstatements).
R-H0p: FAIL
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P5_split_on_mse.md | The theory's object is −G⁺P_range m.
- (1) Corner c is the stand-in −G_D⁺m [truncation: order 1, kernel at θ, R dropped]. Since G_D⁺ annihilates the null space, −G_D⁺m = −G_D⁺P_range m exactly (DESIGN O2), so the projection or least-squares solve is a solver fix for the stand-in, not a theory object.
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P5_split_on_mse.md | DESIGN O3 gives the direction of the CE/MSE difference, not its size.
- (2) O3 is a statement about Φ₁ with R dropped at one state. It compares nothing across losses, so the theory gives neither the sign nor the size of the CE/MSE difference. R-H0a is NOT_ANSWERED (the contract says PARTLY_ANSWERED), and the Needed? block lacks its "So the task is:" line (R-H0).
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P5_split_on_mse.md | every corner is scaled inside the root-test region (no reading from outside R)
- (3) The root-test estimate is equated with R. At edge-bound corners no error bound against R exists (ACCOUNTS (7); edge membership "undetermined at K = 24/32"); ACCOUNTS (5), which P5 builds on, is now labelled the same way.
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P5_split_on_mse.md | This is earlier, different-rate evidence that the region binds the operator corners on MSE.
- (4) F8's values are against a linearised estimate [truncation: linearised source rates; no error stated]: evidence about that estimate, not about R.
- (5) CG acceptance: the "stopped increasing" rule is a self-consistency check, not a bound on the G-norm error (a stall gives only a lower bound on what remains). Its 1% / 10% settings still decide whether corner d is excluded, and the robustness rule (a) covers corner c only (R-H2a, R-H6).
- (6) The contract quotes E8 (edge-bound decreases "do not compare the operators") and still reads O = d − b at edge-bound corners as the operator share. The estimate's error there (about ±0.09–0.13 on the share, from ACCOUNTS (7)'s spreads) is comparable to the ±0.1 the decision needs. Affordable fix: report the share with the edge-bound corners capped at ρ̂₂₄ and at ρ̂₃₂, and call it "not resolved" where they differ by more than 0.1.
- Row: R-H00 PASS; R-H1 FAIL (6); R-H1b FAIL (no P5 code yet; the current a1s3_split.py runs CG on raw m at lines 255–257, flags edges from order 32 alone at line 164, and attaches CE F18/F19 numbers at θ_150 at lines 282–283, which must change); R-H2 FAIL (3, 4); R-H2a FAIL (5, 6); R-H3 FAIL (1; O3 unlabelled); R-H6 FAIL (5); R-H7 PASS; R-H8 FAIL (the recorded theory prediction rests on O3 and ACCOUNTS (1)); R-H11 PASS (3 seeds; CE comparator labelled preliminary); R-H14 PASS.
- Theory admin's prediction (replaces t5's; theory parts marked, the rest rests on facts because the theory does not decide the split's size at a state): [exact, O2] with a least-squares solver, corner c is −G_D⁺m and its residual does not increase from 64 → 250 → 1000 iterations; [exact, O1] corner d's system is consistent; [truncation: order 1, O4] along u_d, η* = 1, so s_A(d) ≈ 1 where d is not edge-bound (in [0.5, 1.5], 70%). Facts-based: memory share (without c, nats) 0.45 at θ_150 (0.25–0.70), 0.20 at θ_500 (0.10–0.40), averaged 0.35 (0.15–0.60); differs from CE's 0.932 by more than the MSE seed spread: 85%; seed spread > 0.1 at ≥ 1 state: 55%; edge membership undetermined at ≥ 1 corner per state: 60%.
- Required fixes: (1) the corner c wording as above; (2) drop the O3 "direction" claim and the "(theory admin) … should matter more" line, set R-H0a to NOT_ANSWERED, and add "So the task is:"; (3)–(4) estimate wording; (5) accept CG corners by their dec_F change between the 250 and 1000 iterates (|Δdec| ≤ 0.02·(d − a), derived from ±0.1), and apply (a) to corner d too; (6) the edge-bound reading, with both caps; make the least-squares route primary (or report the remaining null-space norm); replace the prediction block; and the code changes listed for R-H1b before the code audit.
R-H0a: NOT_ANSWERED
SIGN gate=P5 role=theory rule=R-H0a verdict=NOT_ANSWERED by=theory_admin:t6 contract_md5=4d93240b14ad39dc27b0eaee5250da80 items=R-H0a
ROW: FAIL
SIGN gate=P5 role=theory rule=ROW verdict=FAIL by=theory_admin:t6 contract_md5=4d93240b14ad39dc27b0eaee5250da80 items=R-H0p,R-H0,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H8
VERDICT: BLOCK

---
# theory_admin:t6, round 4: P5 rev 5 (2026-11-29; R-H0p on the whole contract, then my round-3 findings, then the row; sub-audit `$SCRATCH/hn_logs/held/theory_admin6/subaudit/P5_r4_draft.md`, 13 quotes checked verbatim; blocking quotes re-checked by me)
Audited: `$SCRATCH/hn_logs/held/active_admin/proposals/P5_split_on_mse.md`, md5 907a0c3d94dd890b737d907b8b633a00.
RULINGS:
- BEST_STEP line 21, "No frozen-kernel statements … no partial sum is a result.": now obeyed. Corner c is labelled the order-1 stand-in.
- BEST_STEP line 40, R depends on the inputs: by Theorem 1, R for D ∪ F ⊆ R for D. The region is estimated on D but the corners are scored on F (finding 4).
- Owner divergence ruling / E10 item 5: a non-finite check is needed (fix 9).
- BEST_STEP line 191: obeyed (one-step split; no end-loss prediction).
OWNER QUESTION: none.
R-H0p: FAIL
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P5_split_on_mse.md | The 0.02 is derived from the decision's ±0.1 on the share: a corner change of 0.02 of the I + O scale moves the share by at most about 0.02, a fifth of the precision.
- (1) The 250→1000 change in dec_F is a self-consistency check, not an error bound against −G_D⁺(·). Robustness rule (a) cannot cover corner d, since without d no O is reported, so the decision is conditional on the 1000-iterates. Label it so.
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P5_split_on_mse.md | [exact, O2] With a least-squares solver, corner c is −G_D⁺m and its residual does not increase from 64 → 250 → 1000 iterations.
- (2) This is my own round-3 prediction, mislabelled. The monotone quantity is the original-system residual |G_D d + m|, a quoted property of CGLS / MINRES-QLP in exact arithmetic. The limit is −G_D⁺m by O2, but a finite iterate is a truncation, and the internal residual of CG on G² need not be monotone. Corrected prediction below.
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P5_split_on_mse.md | every corner is scaled inside {ρ̂₃₂ > 1}, the root-test estimate of R, which may reach a few percent past R (KG3)
- (3) No error bound against R exists at these points (ACCOUNTS (7)). "A few percent" gives the overshoot a size the theory does not have.
- (4) ρ̂ is computed on D's 1024 inputs (a1s3_split.py lines 156 and 160), while the corners are scored on F. Edge-bound corners may lie outside R for F's inputs. Run the root test on F's rows too, and classify m_F ≥ 1 as "left R for F's inputs or unclassified". The CE comparator, edge-bound at θ_150, is not given the two caps. "F20's saved F losses" do not exist; only the corner tensors were saved.
- Round-3 findings: (1), (2), (4) and fix 10 are fixed. (3), (5), (6) (not applied to the CE comparator), 7 and 9 are partly fixed. 8 is done, but the new prediction is mislabelled (2).
- Row: R-H1 FAIL (4; and the decision reading must name the without-c reading against CE's 0.932). R-H1b FAIL (code list incomplete: the ρ̂₂₄-cap line search, the F-row root test, `combine` beyond two files, removing the inherited "2-9%" label from a1s1b_red.py line 52 via a1s3_split.py lines 219–220, the residual definition for the least-squares route, per-sequence F losses, a non-finite stop). R-H2 FAIL (3, 4). R-H2a FAIL (1). R-H3 FAIL: truncations omit the least-squares route or projection, the ρ̂₂₄ cap and the 25-point grid. R-H8 FAIL: the cost is about 4× low, about 2e13 flops per seed-state for 1500 extra GN products, so 2–3e14 in total against ≤ 1e14 stated, and against a 45-min timeout. R-H00, R-H6, R-H7, R-H11, R-H14 PASS.
- Theory admin's prediction (replaces my round-3 block). The theory decides the one-step parts below; the rest rests on facts, because the theory does not decide the split's size.
  - Theory parts:
    - T1 [exact in exact arithmetic; quoted solver property; limit −G_D⁺m by O2]: on the least-squares route, |G_D d_k + m| does not increase with k.
    - T2 [exact, O1; MSE, Ω = 0]: corner d's system is consistent.
    - T3 [exact for Φ₁ on D]: η*(d_k) = 1 for every CG iterate from 0, so s_A(d) ≠ 1 only through A ≠ D, higher orders and the cap.
    - T4 [exact, Theorem 1]: R for D ∪ F ⊆ R for D.
    - T5 [E10, H1 §3.2]: any non-finite value is a software bug or "left R or unclassified".
  - Fact-based:
    - share without c 0.45 (0.25–0.70) at θ_150, 0.20 (0.10–0.40) at θ_500, 0.35 (0.15–0.60) averaged;
    - it differs from CE's 0.932 by more than the combined uncertainty: 85%;
    - the ρ̂₂₄ vs ρ̂₃₂ cap shares differ by > 0.1 at ≥ 1 seed-state: 40%;
    - some edge-bound corner has m_F,32 ≥ 1: 60%;
    - corner d passes (ii)(b) at ≥ 5 of 6 seed-states: 65%;
    - non-finite values: 5%.
- Required fixes:
  1. (1)'s labels;
  2. the corrected prediction block;
  3. (3)'s wording;
  4. the F-row root test and its classification;
  5. the decision reading named;
  6. the CE comparator at both caps, or labelled not computed; per-sequence F losses recomputed from the tensors or the fallback label;
  7. the missing truncations;
  8. the restated cost and timeout;
  9. the R-H1b code list above.
R-H0a: NOT_ANSWERED
SIGN gate=P5 role=theory rule=R-H0a verdict=NOT_ANSWERED by=theory_admin:t6 contract_md5=907a0c3d94dd890b737d907b8b633a00 items=R-H0a
ROW: FAIL
SIGN gate=P5 role=theory rule=ROW verdict=FAIL by=theory_admin:t6 contract_md5=907a0c3d94dd890b737d907b8b633a00 items=R-H0p,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H8
VERDICT: BLOCK

---
# theory_admin:t6, round 5: P5 rev 6 (2026-11-30; R-H0p on the whole contract, then my round-4 fixes, then new text; the round-4 sub-auditor re-ran: `$SCRATCH/hn_logs/held/theory_admin6/subaudit/P5_r5_draft.md`; blocking lines and the counter arithmetic re-read by me)
Audited: `$SCRATCH/hn_logs/held/active_admin/proposals/P5_split_on_mse.md`, md5 83b4d3bb23506c6e92e40acb6b5eb417.
RULINGS: BEST_STEP line 40 (R depends on the inputs; R for D ∪ F ⊆ R for D): the region's input set is not named in the fact (finding 2). BEST_STEP line 191: obeyed.
OWNER QUESTION: none.
- Round-4 fixes:
  - (1) labels: done at L40–41, but contradicted at L95 (finding 1).
  - (2) prediction block: done (T1 correctly marked).
  - (3) wording: done.
  - (4) F-row root test: on the code list; the fact label still lacks it (finding 2).
  - (5)–(7): done.
  - (8) cost: still low (finding 3).
  - (9) code list: done (R-H1b conditional on the code audit).
R-H0p: FAIL
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P5_split_on_mse.md | CG corners are accepted by their effect on the scored decrease (derived from the ±0.1 precision), with robustness for both c and d
- (1) The self-check (L95) restates what L40–41 removed. "Derived from the ±0.1 precision" turns the 250→1000 self-consistency change into an error budget, and "robustness for both c and d" contradicts L41 ("Corner d cannot be covered this way").
- (2) R-H2 FAIL: L93 and the fact name (L134) give "{ρ̂₃₂ > 1}" with no input set. Name it "on D's 1024 inputs", with the F-row root test and its classification.
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P5_split_on_mse.md | 6 seed-states: about 1.2e14 by that count; t6's range is 2–3e14 flops.
- (3) R-H8 FAIL: by the code's own counter (a1s1b_red.py lines 121–124; F20's flops_total 3.18e13 and 2.93e13), P2's part alone is about 3e13 per seed-state. CG to 1000 adds about 2.2e13, and the F-row root tests about 2.2e13. That totals about 8.5e13 per seed-state (about 1e14 with CG on G²), so about 5–6e14 for 6 seed-states. My round-4 range of 2–3e14 was too low; corrected here.
- Row: R-H00, R-H1, R-H1b (conditional; no P5 code yet), R-H2a, R-H3, R-H6, R-H7, R-H11, R-H14 PASS. R-H2 FAIL (2). R-H8 FAIL (3).
- Prediction: unchanged from round 4.
- Required fixes:
  1. L95 as "accepted by a stated setting on the 250→1000 change (a self-consistency check, not derived and not a bound); robustness (a) covers c only; the decision is conditional on d's 1000-iterate".
  2. The input set in L93 and L134, with the F-row check.
  3. The flops as above.
  Non-blocking: the "order-averaged" wording at L16/L68; reproduce F20's dec_F before bootstrapping (L20).
R-H0a: NOT_ANSWERED
SIGN gate=P5 role=theory rule=R-H0a verdict=NOT_ANSWERED by=theory_admin:t6 contract_md5=83b4d3bb23506c6e92e40acb6b5eb417 items=R-H0a
ROW: FAIL
SIGN gate=P5 role=theory rule=ROW verdict=FAIL by=theory_admin:t6 contract_md5=83b4d3bb23506c6e92e40acb6b5eb417 items=R-H0p,R-H2,R-H8
VERDICT: BLOCK

---
# theory_admin:t6, addendum (2026-11-30): cost finding re-checked against the project's flop method
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/knowledge_admin5/FLOP_RULING_2026-11-30.md | **Ruling: the project's one method is matrix products only**
- My round-5 R-H8 figure (about 8.5e13 per seed-state, 5–6e14 in total) used F20's logged totals and a1s1b_red.py's counter, which is an upper bound (about 4.9× at K = 32) by the knowledge admin's ruling.
- Re-counted by series_flops:
  - P2's part is about 1.4e13 per seed-state (its root tests about 4.5e12 instead of about 2.2e13; CG and the rest about 0.9e13);
  - CG to 1000 on c and d is about 2.2e13 (matrix products, unchanged);
  - the F-row root tests are about 4.5e12;
  - so about 4e13 per seed-state, about 2.5e14 for 6.
- The contract's 1.2e14 is still about 2× low, mostly from CG to 1000. The R-H8 finding stands in reduced form: restate the cost by series_flops at about 2.5e14. My earlier 5–6e14 is withdrawn.
- The round-5 verdict is unchanged: it also rests on R-H0p (L95) and R-H2 (the input set).
R-H0a: NOT_ANSWERED
ROW: FAIL
VERDICT: BLOCK
