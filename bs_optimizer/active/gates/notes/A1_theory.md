# A1 operator part: theory audit (dispatcher fork of the theory expert, job 20261214-020407_A1_audit_37e7, HEAD 920dc23)
Contract: bs_optimizer/active/inbox/2026-12-14_A1.md (rev 1), contract_md5 f2e8c14f88c52b7ddcfaf2e3642bc8b7 (md5sum checked). No signature line: the verdict goes in the job's record.

VERDICT: BLOCK (four must findings)

QUOTE: bs_optimizer/active/inbox/2026-12-14_A1.md | u_μ ∝ (A + δ_A)⁻¹ ĝ_μ (B + δ_B)⁻¹, δ = 1e-4 × the factor's mean eigenvalue [design constant]
QUOTE: bs_optimizer/active/inbox/2026-12-14_A1.md | "Above" needs all nine to clear +t SE; "below" needs all nine and T_R, T_L in each scale (the other at its centre)
QUOTE: bs_optimizer/active/inbox/2026-12-14_A1.md | (C) no class is above SOAP per step: none of these classes is the next piece; memory or scale is.
QUOTE: bs_optimizer/theory/THEORY.md | from a structure class with no damping constant

## RULINGS (best_step/BEST_STEP.md) touched
L21 (no damping as an input): finding 4. L191 (one step only): obeyed (contract L9, L58). §0 (no batch best step computed): obeyed, no reference is built. The only cap is the edge of R: obeyed (L44, cap-set label; no arm removes the cap).

## Must findings
1. Kronecker class: the per-tensor constant is dropped (L41; R-H1, R-H1b). With E[V Vᵀ], E[Vᵀ V] the partial traces and G_μ = A⊗B/tr A, the inverse is u_μ = tr(A_μ)·(A)⁻¹ĝ_μ(B)⁻¹. "∝" lets the code drop tr(A_μ). One scale s_P serves all tensors of a state and the other tensors use u = ĝ/(diag Ĝ_O + δ), so a dropped per-tensor constant re-weights the tensors against each other: a different operator, not a rescaling. Fix: u_μ = tr(A_μ)(A + δ_A)⁻¹ ĝ_μ (B + δ_B)⁻¹, with a unit check against the dense A⊗B/tr A solve, and Kronecker and diagonal tensors on the same normalisation (both estimate G/T).
2. Band rule (L56; R-H2). THEORY §8(c) bounds one step size. Here Z = c_SOAP ℓ_P(s_P) − c_P ℓ_SOAP(s_SOAP) has two, concave in one and convex in the other if ℓ is concave along each ray. "Above" needs min ℓ_P and MAX ℓ_SOAP over the band; the maximum can lie between the three points (the calibrated scale is the A optimum, not F's), so nine points do not bound it and "above" can be false. "Below" needs max ℓ_P and min ℓ_SOAP; T points taken with the other scale at its centre use ℓ_SOAP(b) ≥ min ℓ_SOAP, so "below" can be false too. §8 also requires the contract to state the shape hypothesis; it states none. Fix (minimal): state "ℓ concave or monotone in the scale on the band [hypothesis]"; per arm and state take lo = the smaller of ℓ(a), ℓ(c) and hi = the largest of ℓ(a), ℓ(b), ℓ(c), T_R, T_L (§8(c)3, per-sequence contrasts); average over states; "above" iff c_SOAP lo_P − c_P hi_SOAP > t SE, "below" iff c_SOAP hi_P − c_P lo_SOAP < −t SE (per step: c = 1). The SE_s/s > 0.32 rule covers SOAP's arm too (then every comparison at that state is unresolved).
3. Reading rule (C) claims more than the run can show (L16, L7; R-H0p, R-H00). Diagonal, Kronecker and CG are built from one 32-sequence set, with no accumulation, lag or prior; SOAP's v holds many steps. A class that fails as built has not failed as a class (Proposition 5.10's value is of the P̃ actually used, its estimation noise included), and nothing about memory or scale is measured. So "memory or scale is" the next piece does not follow, and the run cannot answer "at any cost a design could pay". Also "no class is above" includes the case where all are unresolved, which is (D). Fix: (C) = "every class resolved below SOAP per step, as built (32 sequences, one draw); the run selects no operator piece and rejects no class"; any other case without an (A) or (B) is (D); drop "at any cost" from L7 or name it as not answered.
4. The diagonal and Kronecker operators carry an underived damping constant on which the decision depends (L40–L41; R-H6(c)). THEORY §5.14(d)3 takes G̃ "from a structure class with no damping constant"; the 1e-6 value is only printed, and Kronecker has no second value. An (A) for either class would name a damped piece that DERIV's update cannot take. Fix (either): primary form damping-free (pseudo-inverse with a stated numerical-rank tolerance), δ values as records; or keep δ, run 1e-4 and 1e-6 for both classes through the same calibration and test, label results conditional on δ, and read a class as "above" only if it is above at both.

## Rubric, theory row
R-H0p FAIL: finding 3. The other readings hold: the cap is R's estimated edge in every arm, a bound step is "cap-set (estimate; may have left R)", no reference or best step is claimed (L9, L44, L58).
R-H0a PASS: THEORY §5.11a "[open, measured at states]" and §5.14(e) "Δ* and cross term per operator class: open" (L23). What theory does decide: CG's Φ₁ on G_O does not increase with k, and NS-k's action lies in the Krylov space CG searches after 2^{k+1} iterations, so dropping the NS-k arms is right (L43).
R-H00 FAIL: the decision is named (L12), but reading (C) does not follow from the outcome (finding 3).
R-H1 FAIL: finding 1. Stand-ins are labelled for CG's truncation, the Kronecker form and set O; see note 1 for SOAP's arm.
R-H1b FAIL (finding 1; mop.py is not written, so the reused code is what was traced): bench/d1_scale.py make_project (6 rounds, LayerNorm radial term on by default) is §2.8's projector; forms gives b = dzᵀH dz/T and g·u from the softmax residual; seq_losses gives per-sequence CE; bench/s5c_readout.py L376–L383 is the published S arm, matching soap.py L160–L190 (current reading in v); bench/stepgap.py cg solves G d = −g, so it returns −u (the code audit checks the sign).
R-H2 FAIL: finding 2 (the decision's error bound). The cap's estimate is the order-32 root test on a 32-sequence cap set, labelled; rough R is enough here.
R-H2a PASS: the decision needs a sign per class; no relative precision on the decrease, no converged reference.
R-H2b N/A: before the run.
R-H3 PASS: projector rounds, CG k, Kronecker stand-in, 1 seed and 4 states are stated.
R-H6 FAIL: finding 4; O's 32 sequences is also underived and reading (C) rests on it (finding 3).
R-H7 PASS: a measurement of one named piece against the current operator; F20's unsolved corner is the stated reason.
R-H8 PASS with notes 2–3: cost 1.4e5 F, 2e13 flops, 40 min cap; the contract's four predictions are labelled guesses from facts (L60).
R-H11 PASS: "CE, 1 seed, 4 states ... preliminary" (L58).
R-H14 PASS: the superseded draft was not run; no loop (L80).

## Notes (not blocking)
1. The SOAP arm is SOAP's operator without the current reading in v (L38), not the executed step: label it "[stand-in: predictable SOAP operator]" and state √v̂ + ε (ε = 1e-8).
2. Proposition 5.10 needs a linear predictable P̃. A CG-k iterate is not linear in ĝ_b (its polynomial depends on the right-hand side), so Δ* for CG classes is not 5.10's value: label that record. The decision quantity (real loss of the step, predictable s_P) is unaffected. L76's "needs P̃ ... predictable" should say so.
3. When every calibration step is cap-set, the calibration mean is flat in s: state the tie rule (smallest s attaining the maximum), skip the parabola on a plateau, and report it.
4. §5.14(a) reads an order only where both decreases are resolved positive: apply that to (A) explicitly.
5. Set O may lack tokens or reach directions that ĝ_b does not; CG then leaves a residual in null(G_O). The printed residuals show it; say in the fact that CG's value is on G_O.

## Theory predictions for mop_ce (the contract adds these printed keys)
MOP_SOAP_REBUILD_MAX: largest relative difference of the rebuild over states (DF58; fact-based). MOP_CG_PHI_VIOL: count of (state, batch) where Φ₁ on G_O at each CG iterate's line optimum rises from k = 4 to 16 or 16 to 64 beyond relative 1e-8 (theory, exact arithmetic). MOP_NPASS_PERFLOP: number of classes above SOAP per flop (not theory: from the counts, a CG-k class needs ΔL ratios above 4.5, 15 and 58, and F8 saw CG on a batch gradient worsen with k; theory does not give Δ* per class).

PREDICT: mop_ce | MOP_SOAP_REBUILD_MAX | 0 1e-3 | A1 theory note; DF58
PREDICT: mop_ce | MOP_CG_PHI_VIOL | 0 0 | A1 theory note; CG minimises Φ₁ over nested Krylov spaces
PREDICT: mop_ce | MOP_NPASS_PERFLOP | 0 1 | A1 theory note; counts in contract L47-L50 and fact F8, not theory
