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

# A1 rev 2: theory audit (dispatcher fork of the theory expert, job 20261214-021807_A1_audit_6917, HEAD 2d7b328)
Contract: bs_optimizer/active/inbox/2026-12-14_A1.md (rev 2), contract_md5 d6f66d6b3c855a67262750e2ee13a0d4 (md5sum checked). Delta round, premise check on the whole contract. No signature line: the verdict goes in the job's record.

VERDICT: PASS (no must finding; notes 1-5)

QUOTE: bs_optimizer/active/inbox/2026-12-14_A1.md | so u_μ = tr(A_μ) A_μ⁺ ĝ_μ B_μ⁺
QUOTE: bs_optimizer/active/inbox/2026-12-14_A1.md | as a pseudo-inverse with no damping
QUOTE: bs_optimizer/active/inbox/2026-12-14_A1.md | the run selects no operator piece and rejects no class
QUOTE: bs_optimizer/active/inbox/2026-12-14_A1.md | lo = min(ℓ(a′), ℓ(c′)) and hi = max(ℓ(a′), ℓ(m), ℓ(c′), T_R, T_L)
QUOTE: bs_optimizer/theory/THEORY.md | The batch draw $b$ is every sequence set either step reads

## RULINGS (best_step/BEST_STEP.md) touched
L21 (no damping as an input): obeyed in every deciding arm (L40-L41); the damped forms are records that no outcome reads. L191 (one step): obeyed. §0 (no batch best step computed): obeyed. The only cap is the edge of R, estimated and labelled: obeyed.

## The four rev 1 blocks
1. Kronecker constant: fixed (L41). tr(A_μ) is kept, V_s = √T × the sampled gradient gives E[V Vᵀ] on G's 1/T normalisation, diagonal tensors are on the same one, and a dense unit check is stated.
2. Band: fixed (L56). lo and hi per arm are §8(c)2-3's bounds under the stated shape hypothesis, labelled assumed; SOAP's arm is in the SE_s/s rule; T points are on each arm's own ray. Note 3.
3. Reading (C): fixed (L16, L7): "as built", rejects no class, everything else is (D), "at any cost" is named as not answered.
4. Damping: fixed (L40-L41): pseudo-inverse with the bench's numerical-rank rule.
Rev 1 notes 1-5 are taken up (SOAP labelled a stand-in with ε; Δ* for CG labelled; plateau tie rule; per-flop order only on resolved positive decreases; CG solve label).

## Rubric, theory row
R-H0p PASS: the options claim one-step decreases of named classes as built, for one cap rule, at 4 states; no reference or best step, no statement about later steps.
R-H0a PASS: THEORY §5.14(e) "Δ* and cross term per operator class: open".
R-H00 PASS: (A)-(D) follow from the outcomes; the decision is which design piece is drafted next.
R-H1 PASS: stand-ins labelled (SOAP arm, Kronecker, CG truncation, set O).
R-H1b PASS: the reused paths are as traced in the rev 1 round (make_project, forms, seq_losses, the S arm against soap.py, stepgap.cg and its sign); mop.py is not written, so the code audit traces the new classes.
R-H2 PASS with notes 2-3. R-H2a PASS: a sign per class. R-H2b N/A. R-H3 PASS.
R-H6 PASS: no underived constant enters a deciding arm's operator; ε = 1e-8 is SOAP's own; 0.999 is the guard on the cap estimate.
R-H7 PASS. R-H8 PASS: counts re-added (series_flops(32) on 32 sequences = 106.33 F; class counts L48-L53 follow §5.11b). R-H11 PASS. R-H14 PASS.

## Notes (not blocking)
1. L42: CG's residual norm is not monotone even for a consistent solve (Φ₁ is what CG decreases; MOP_CG_PHI_VIOL reads that). A residual rise alone does not show "solve not converged"; read the label as a flag. It changes only which arms (C) counts, and (C) selects and rejects nothing.
2. Set O is one draw and is not in the batch draw, where §5.14(a) puts every set a step reads. So each sign is conditional on this P̃, as L61 labels it. A fresh O_b per scored batch would put that spread into the two-term SE at about 3 F per batch and state (primal and sampled backward); CG already solves per batch.
3. L56: with a cap that differs between batches, the mean over b of ℓ_b(min(s, cap_b)) need not be concave or monotone in s even if each ray is, and the minimum of the means at the two ends is then an assumption. State the hypothesis on the batch mean, or report the cap-set counts beside any "above" or "below" that rests on a capped arm.
4. In (A) the all-in ratios 1.01-1.02 make the diagonal and Kronecker tests almost per-step ones (L53 says so). Quote the cap-free column beside any (A).
5. Theory predictions: the rev 1 lines above stay in force and are scored together with the one below. MOP_NPASS_PERFLOP 0..1 was set on rev 1's cap-free counts; on the all-in cost the small classes' bar is about their per-step one, and I would not bound it that tightly. An append cannot replace the line, so a miss above 1 is read as that and not as a theory gap (theory gives no Δ* per class). MOP_SHAPE_VIOL = 0 is the contract's assumed shape, not theory.

PREDICT: mop_ce | MOP_SHAPE_VIOL | 0 0 | A1 theory note rev 2; the contract's shape hypothesis (assumed)

## mop_smoke_cpu scored (job 20261214-025923_A1_score_judgement_1c2c, HEAD ac982db)
SCORED: mop_smoke_cpu | RUN PLAN 2: pass `MOP SMOKE OK`, stop INVESTIGATE / NONFINITE; no PREDICT line names this label (all four are on mop_ce) | mop.py reached MOP DONE ($SCRATCH/hn_logs/node/mop_smoke_cpu.log), no INVESTIGATE or NONFINITE line; the wrapper was killed by a hang-up before its exit and `MOP SMOKE OK` lines (mop_smoke_cpu.done: exit=KILLED; node/swarm/run_task.py, fix 249fac2) | check | not scorable: cut-size CPU smoke, measures nothing; the pass marker was not printed

## mop_ce scored (job 20261214-045101_A1_score_judgement_cb2f)
Run: exit 0, MOP OK, PROVENANCE UNCHANGED (doc-only commits since start). Label: CE, 1 seed, 4 states, one draw of O and of the calibration batches, one-step, preliminary. Log /pscratch/sd/c/cainslie/hn_logs/node/mop_ce.log (lines 266-269).
SCORED: mop_ce | MOP_SOAP_REBUILD_MAX 0..1e-3 | 1.7568e-05 | check (DF58) | hit
SCORED: mop_ce | MOP_CG_PHI_VIOL 0..0 | 0 | theory (CG on nested Krylov spaces) | hit
SCORED: mop_ce | MOP_NPASS_PERFLOP 0..1 | 0 | not theory (counts, F8) | hit
SCORED: mop_ce | MOP_SHAPE_VIOL 0..0 | 0 | the contract's assumed shape | hit
Scope: none of the four predicts a decrease per class (THEORY §5.11a open), so the run's outcome (B, cg64; log line 264) tests no theory statement. The CG arms carry "solve not converged": their values are those iterates', not the class's.

## A1 rev 3 (no_run): theory audit (dispatcher fork of the theory expert, job 20261214-051731_A1_audit_3541, HEAD b858fc3a)
Contract: bs_optimizer/active/inbox/2026-12-14_A1.md (rev 2 text + "Rev 3"), contract_md5 5954e1ad3bd1bcb35bdbb7b427d6f47f (md5sum checked). Premise check on the whole contract. No signature line: the verdict goes in the job's record.

VERDICT: PASS (no must finding; notes 1-4)

QUOTE: bs_optimizer/active/inbox/2026-12-14_A1.md | answers the Why question. No smoke rerun and no new label
QUOTE: bs_optimizer/active/inbox/2026-12-14_A1.md | CG-64 is not selected as it stands.
QUOTE: bs_optimizer/active/inbox/2026-12-14_A1.md | the value is that iterate's, not the exact operator's
QUOTE: bs_optimizer/theory/THEORY.md | The order is read only between candidates whose $\Delta$ is positive

Checked against saved output: mop_ce.log md5 c50b74d2, results.json md5 5c681eea, bench/mop.py md5 66773455 as stated; log lines 250-264 give L91's verdicts, ratios, c* and CG-64's per-state signs; c* = 110.79 x 1.497 = 165.8 F and c* - 106.33 = 59.5 F re-computed; smoke log has MOP DONE, rebuild 3.1e-5, no INVESTIGATE or NONFINITE; records/scores/mop_ce.json has four hits.

## Rubric, theory row (rev 3)
R-H0p PASS: the text claims only outcome (B) of the pre-registered Test, for classes as built, one cap rule, 4 states, one step; no reference or best step.
R-H0a PASS: the value per operator class was open (THEORY §5.14); what a run could give is now in the saved log, hence no_run.
R-H00 PASS: (B) was pre-registered; it sends c* to DERIV and selects nothing.
R-H1 PASS: c* is the break-even all-in cost of the CG-64 iterate under the root-test cap, not of G_O+ or of a cheaper form (note 1).
R-H1b PASS: opened bench/mop.py: diag / Kronecker pseudo-inverse with the numerical-rank rule (L267-313), CG with no damping or preconditioner (L321-353), cap 0.999 x rho^_32 (L225-247), band (L488-507), compare / outcome (L560-599), counts (L602-611) match the rev 2 text.
R-H2 PASS. R-H2a PASS. R-H2b PASS: mop_smoke_cpu and mop_ce are both scored above. R-H3 PASS.
R-H6 PASS: rev 3 adds no constant. R-H7 PASS. R-H8 PASS: predictions scored; no new run, no cost. R-H11 PASS. R-H14 PASS.

## Notes (not blocking)
1. CG-64's scored steps are interior at all four states (cap-set 0/8; log L76, L131, L186, L241). A cheaper form of its direction is a different step: DERIV may carry c* as a bar for it, not the 0.00222 decrease, which would have to be measured for that step.
2. "Identity, diagonal, Kronecker ... below SOAP per step as built": for diag and Kronecker the state k = 550 is a backward readout (s_P = 0, decrease exactly 0; log L229, L232), while their damped records there are positive (L244, L247). The verdict is about operator plus its scale readout as built, not about the operator class.
3. The log marks CG-16 'sign differs across states' too (L261: unresolved at 150, 300, 500, above at 550); L91 says so only of CG-64.
4. The smoke pass marker was not printed; L87 states the departure. The knowledge fact for mop_ce (L90) is the knowledge role's.
