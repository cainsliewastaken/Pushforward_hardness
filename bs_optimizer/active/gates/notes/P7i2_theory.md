# P7i2 rev 1 — theory admin note (theory_admin:tm5, fork of the calibrated theory master), 2026-11-30
Contract: active/inbox/2026-11-30_1745_active-admin_P7i2-lag-convergence-why-rev1.md, md5 0bdad002ffce6e6481fbfd931f923994 (verified). Brief from am3 (socket 1205759), plus the coordinator's addition on the LSQR stop rule (R-H2a).
RULES_AT: cb34432 HEAD: a6d5628 FRAME_DIFF: read
(Frame diff: one CHARTER appendix line, "Rankings of published optimizers are not results"; it does not touch this contract.)

RULINGS:
- L22 "Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step." — touched. u_L uses the kernel at θ_{k−L}, an owner-allowed labelled stand-in (CHARTER appendix L173), labelled in Lookups L47. Obeyed in labelling.
- L21 "No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — touched. u_L and ê(L) are order-1 with R dropped (E11 [truncation]). Obeyed: nothing here is called the best step.
- L23 "No distributional form (no Gaussian) is assumed." — not touched (deterministic computations at fixed states, L33).
- L191 "Anything about more than one step or about the final loss." — not touched.

## R-H0p (whole contract) — FAIL (S1, STRUCTURAL)
Each option and reading, restated in BEST_STEP / theory/ terms:
- Decision (i) and (ii), L7. (ii) says a lagged operator "also needs a minimum-norm least-squares solve and loses the non-range fraction of x, an additional information-type error that grows with L". This misstates theory/ESTIMATORS E11.
  - The pseudo-inverse u_L = −G_{k−L}⁺ḡ exists for every right-hand side. E11's (H1) is "ḡ ∈ range(G)" for **G = G_k**, the operator of the objective, so that d = −G_k⁺ḡ minimises Φ₁. E11's lagged paragraph: "u = u_L = −G_{k−L}⁺ḡ ... G = G_k, ê(L) = 1 − cos²_{G_k}(u_L, d). (H1) must hold for G_k".
  - So ê(L) already prices whatever part of ḡ that G_{k−L}⁺ annihilates. It is part of the operator error in the G_k-norm (DESIGN O3), not a separate "information-type" term. Information in BEST_STEP §7 is the conditional mean Ē, which the lag does not change.
- L13: "E11 says u_L exists only under (H1)" — same misstatement.
- What the theory leaves open, and what the task can usefully measure: (1) the size of ê(L) for a computable stand-in of u_L; (2) the cost of computing it; (3) whether CG's failure can be fixed by the projection ((a), cost of (i)) or needs a different solver ((b), cost of (ii)). (3) is decision-relevant for cost. The Euclidean f_L against 0.05 is not the valuation quantity.

## R-H0 — PASS on presence (Decision L6–10 with effort "small" and its reason; Needed? L12–22; Lookups L46–51).

## R-H0a: PARTLY_ANSWERED
- Answered by E11 (order 1, R dropped): how DERIV values a lagged operator. It uses ê(L) = 1 − cos²_{G_k}(u_L, d) with u_L the minimum-norm solve, and no extra term. DERIV S1/S3 should cite E11 for this and not wait on f_L.
- Not answered: ê(L) and f at these states; (a) against (b); the cost of the solver that computes u_L.

Theory prediction (written before the run):
- **Basis.**
  - Facts: the logs above.
  - The theory gives E11's form and E9's mechanism. Sizes are not decided by theory.
  - The toy is my check below; it is not a bench fact.
- **As written** (plateau stop, cap 2000):
  - reported f_5 ≥ 0.10 at k = 500: 65%;
  - f_10 > 0.05: 85%;
  - f flat across 6/20/50 projection rounds (within 1.25×): 75%. So "(b)" is read at L ≥ 10 at about 70%, largely set by G_{k−L}'s near-null spectrum rather than by an exact null space.
- **With an explicit spectral cut τ = 1e-6·λ_max(G_{k−L})** (the fix below):
  - f(τ) at L = 0 below 0.05: 80%;
  - f grows with L at every k: 90%;
  - ê(L) of u_L(τ) above 0.2 at L ≥ 10: 70%.
- **Projection rounds** (6 → 50) reduce the symmetry-null part by more than 2×: 25%.

## Row
- **R-H00: FAIL** (S1, S3).
  - The decision as framed (i)/(ii) is answered by E11.
  - The precision asked, f to a factor of 2 around 0.05, cannot be met by the stated method (S3).
  - Effort line present and proportionate.
- **R-H1: FAIL** (S2, STRUCTURAL).
  - The run's G is the CE Gauss–Newton stand-in Ψᵀ H_ℓ Ψ / n: a1late.py L256–261 Av(...,"G") → stepgap.Gv L73–87, with hz = softmax-Hessian·dz.
  - range(G_CE) = range(Ψᵀ H_ℓ^{1/2}). This is strictly inside range(Ψᵀ): H_ℓ annihilates the per-point logit shift.
  - The contract's LSQR "on Ψ_D(θ_{k−L})" (L28, L54) measures the range of the kernel form ΨᵀΨ/n (op "K"), not of G. It would miss ḡ_k's components along Ψ_{k−L}ᵀ(1 ⊗ e_i), which lie in range(Ψ_{k−L}ᵀ) but outside range(G_{k−L}). So it understates the non-range part for the object CG was actually solving.
  - Fix: run LSQR on H_ℓ^{1/2}Ψ_D(θ_{k−L}), or MINRES-QLP on G itself through Av(...,"G").
- **R-H1b: PASS** for the existing code path; the new solver must be traced later.
  - Traced: cg_r5 (a1late.py L1251–1296) never calls rho_of. Verified: no call in the body; rho_of acts only on finished iterates.
  - Traced: h1_check (L1303–1322). φ = phi_rate_ratio, the per-iteration fall of Φ₁ over the last stretch divided by that over the one before. The flag is at the cap with both ratios ≥ H1_RATE = 0.5 [disclosed constant].
  - Traced: the projection (L387–392).
  - bench/p7i2_lsq.py is not staged. Its R-H1b trace is owed with the code audit, and must check S2's operator and S3's stop.
- **R-H2:** N/A. R is not read; RHOFIX only fixes the readout at the cap.
- **R-H2a: FAIL** (S3, STRUCTURAL; the coordinator's addition).
  - **Bias.** When G_{k−L} has near-null eigenvalues rather than exact ones, CGLS/LSQR resolves the component along singular value σ only after about 1/σ-scaled iterations. The residual at any stop (plateau or cap) therefore counts the unresolved range components along small σ as "non-range".
  - **Size (toy check).** P7i2_check/plateau_bias.py (md5 ae5c2268; CPU, seconds; not a bench fact). P = 600, N = 300, σ log-spaced 1 → σ_min.
    - σ_min = 1e-2: exact in every case, with f_true 0 or 0.05.
    - σ_min = 1e-4 and 1e-6, with f_true = 0 and 5–20% of the range energy on the smallest third: the reported f is 0.10–0.46.
    - Same spectra with f_true = 0.05: the reported f is 0.10–0.47, a factor of 2 to 9 too high.
    - In these cases the 2000 cap fires, not the plateau. The normal-equations test ‖Aᵀr‖ ≤ 1e-6‖A‖‖r‖ also never fires within the cap.
    - The reported f tracks a spectral-cut fraction at an implicit τ of about 1e-3 to 1e-4, which is set by the iteration count.
  - **Where the decision reads.** This is exactly the near-null case the logs show: |u| grows 15–900× over L = 0. The (a)/(b) rule's 0.05 line sits there too.
    - Flatness across projection rounds is then guaranteed by the spectrum, so the rule is biased toward reading (b).
    - The error exceeds the factor-2 precision (L8), and the contract states no error. → STRUCTURAL.
  - **Fix.** Define the quantity with an explicit spectral threshold [truncation: τ, a parameter], f(τ) = ‖P_{σ<τ} b‖ / ‖b‖ on the correct operator (S2). Compute it by damped LSQR (damp = τ) or Lanczos with an explicit cut, report 2–3 values of τ, and make ê(L) of u_L(τ) (E11, G_k-norm) the decision quantity.
  - **Cost.** Damped LSQR converges in a number of iterations set by 1/τ rather than by the smallest σ. That is affordable within the same ≤ 2000 × 0.11 s per L.
  - The plateau rule may stay only as a diagnostic.
- **R-H2b: FAIL** (S2).
  - (o) is ruled out (bug/readout): confirmed.
  - The stand-in, CG stopped at the cap, is named.
  - The wrong-object possibility is not considered: the CE G's range is not the kernel's range.
  - The "non-range" reading is not separated from ill-conditioning. On these numbers φ shows only that CG had not converged and was accelerating along near-null directions; exact-null versus near-null is a matter of threshold (S3).
- **R-H3: FAIL** (S3): the spectral threshold that defines "non-range" is not stated as a truncation parameter; only finite iterations are stated (L28).
- **R-H6: FAIL** (S3): the reading constants (2× from 6 to 50 rounds, 1.25× flatness, 0.05, L30–31) are underived and the decision depends on them. 0.05 is P7's CG tolerance, not a precision of the DERIV decision.
- **R-H7: PASS.**
  - This task is the routing of the open miss p7r5_item2.
  - No branch reads r(L) or adopts L. The interim label "L = 10 is only a fallback" is respected.
  - The run waits on RHOFIX and the code audit.
- **R-H8: PASS** as to presence (proposer numbers L37–40; mine above; cost in flops and wall, L43–44). Its predictions read f_L, which S1/S3 change.
- **R-H11: PASS** ("1 seed, 1 state per k, CE, preliminary", L34).
- **R-H14: PASS** (new why-task from a routed miss; new quantity).

## WORDING (non-blocking)
- **W1.** L18 "|u| 5.6–9.7, against 0.39–0.58 when converged" misreads the log.
  - Those numbers are h1_check's norm_rate_ratio, printed after "|u|" on the solve line (item2.log L30, L64, ...).
  - The true |u| of the final iterates is 2.0e3–3.0e3 for the converged solves (k = 500/550/400 L = 0, k = 550 L = 5) and 3.1e4–1.87e6 for the 11 capped ones (item2.log, "CG kept iterate ... (final)").
  - The conclusion (growth along near-null directions) holds; the numbers must be corrected.
- **W2.** "(H1) ratio φ" should read "Φ₁ fall-rate ratio φ (h1_check; flag at ≥ 0.5, a disclosed constant)". It is not a measure of range membership.
- **W3.** The φ values (0.086–0.091 at L = 0; 1.997–7.87 lagged) and the iteration counts (628–663; 898 at k = 550 L = 5) are verified against item2.log.

DECISION: how DERIV S1/S3 values a lagged operator estimator Ĝ⁺ with refresh L (and whether D5 revives): by E11's ê(L) for a computable u_L, and at what solver cost.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1745_active-admin_P7i2-lag-convergence-why-rev1.md | (ii) it also needs a minimum-norm least-squares solve and loses the non-range fraction of x, an additional information-type error that grows with L.
R-H0a: PARTLY_ANSWERED
SIGN gate=P7i2 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=0bdad002ffce6e6481fbfd931f923994 items=R-H0a
ROW: FAIL
SIGN gate=P7i2 role=theory rule=ROW verdict=FAIL by=theory_admin:tm5 contract_md5=0bdad002ffce6e6481fbfd931f923994 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H2b,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14
Required fixes:
1. **S1:** recast the decision on E11. u_L is the pseudo-inverse solve, valued by ê(L) in the G_k-norm; drop the "additional information-type error".
2. **S2:** compute the range of the CE G (H_ℓ^{1/2}Ψ, or MINRES-QLP on G), not of Ψ.
3. **S3:** define the non-range fraction with a stated spectral threshold τ (damped LSQR or Lanczos), report 2–3 values of τ, derive or justify the (a)/(b) reading constants, and read ê(L) of u_L(τ).

---
# theory_admin:tm5 (fork), P7i2 rev 1.1 delta round (contract md5 576d895d6114c80ccf391c4a8eb87290, extract c4827e0c), 2026-11-30
RULES_AT: cb34432 HEAD: 2e3ad02 FRAME_DIFF: read (CHARTER appendix +1 line, "Rankings of published optimizers are not results"; does not touch this task)
RULINGS:
- BEST_STEP L22 "the kernel is the one at the end of the step" — OBEYED: u_L is "[stand-in: kernel lag L]" (code label a1late.py L100; contract L47 "u_L a stand-in, CHARTER L393").
- L9/L21 "no ball, damping, radius, fraction or trust level ... No damping value ... as an input" — OBEYED in scope: τ is a numerical spectral cut defining a computable stand-in u_L(τ) and a reported fraction f(τ), "[truncation: τ, a parameter]" (L31), not a theory input and not a step's damping. Its units are wrong as written (S4).
- L191 not touched (one-step quantities at fixed states). OK.

## R-H0p (whole revision) — PASS
Restated: (1) ê(L) of u_L(τ) by E11 in the G_k-norm [order 1, R dropped, lagged kernel stand-in] — allowed (E11, "For a lagged-kernel stand-in"); (2) solver class (a) symmetry-null / (b) non-range / near-null, read by disclosed design constants, labelled conditional (L34) — allowed as a reading of a stand-in's numerics; (3) τ ∈ {1e-4,1e-6,1e-8}·λ_max — a truncation parameter of the stand-in, sensitivity printed (L34). No theory object is a design option; no estimate questions a definition; no reference optimizer is a bar; preliminary label present (L4).

## S1–S3 against the 1 → 1.1 diff
- S1 (E11 valuation) — RESOLVED. L8: "ê(L) = 1 − cos²_{G_k}(u_L, d) already prices any part of ḡ that G_{k−L}⁺ drops, as operator error in the G_k-norm. There is no separate information-type term." Correct (E11 holds for any u with uᵀG_ku > 0; (H1) is on G_k).
- S2 (CE GN operator) — RESOLVED in intent: L29 "G = ΨᵀH_ℓΨ/n (CE Gauss–Newton; a1late.py L256–261 → stepgap.Gv L73–87), through Av(…,"G")". The solver form is not yet well defined (S4).
- S3 (explicit τ, ê of u_L(τ) the decision quantity, plateau diagnostic only) — RESOLVED in structure (L31–34); but the τ realisation inherits a units error from my own rev-1 fix text ("damped LSQR (damp = τ)", this note above) — S4 — and the decision has no rule for τ-disagreement or cap-limited τ — S5.
- Prediction copied correctly (L37–38 = this note L36–39; "at every k" → k = 500 only, consistent with the reduced method).

## New findings
- **S4 (STRUCTURAL; R-H1, R-H2a): the computed object u_L(τ), f(τ) is not defined consistently.**
  - L30: "damped LSQR on H_ℓ^{1/2}Ψ_D(θ_{k−L}), damp = τ". LSQR on A = H_ℓ^{1/2}Ψ_D/√n solves min‖Ax − b‖² + damp²‖x‖² for an OUTPUT-space b; our system is G_{k−L}u = −ḡ with ḡ in WEIGHT space. No b is stated, and in general no b with Aᵀb = ḡ exists at L > 0 (that is the range question itself). As written the solve has no right-hand side.
  - Units: damped LSQR on A filters each G-eigenvalue λ by λ/(λ + damp²). With τ stated in G-eigenvalue units (τ·λ_max(G), L31), damp = τ cuts at λ ≈ τ², not τ. L31's f(τ) = ‖P_{σ<τ}b‖/‖b‖ compares a singular value σ with an eigenvalue threshold. Toy (theory5/P7i2_11_check/units.py d85b4fe2, output 67367985; not a bench fact; G-eigenvalues 1…1e-12): sharp f at τ = 1e-6 is 0.589, Tikhonov with δ = τ gives 0.559, "damp = τ" gives 0.068 — the near-null part the decision is about almost vanishes. (This error is in my rev-1 fix text; corrected here.)
  - Fix (simplest that meets the precision, R-H2a): define in G-eigenvalue units, δ = τ·λ_max(G_{k−L}); u_L(τ) = −(G_{k−L} + δI)⁻¹ḡ [truncation: δ; DESIGN O2.2's resolvent at finite shift], computed by CG on the SPD operator G_{k−L} + δI through Av(…,"G") (no new LSQR code needed); f_δ = ‖δ(G_{k−L} + δI)⁻¹ḡ‖/‖ḡ‖ (exactly 1 on null(G), → 0 for λ ≫ δ), from the same solve. If a sharp cut is wanted, say so and use Lanczos with an explicit eigen-threshold; if LSQR on A is kept, state both stages (b = (Aᵀ)⁺ḡ, then x) and damp = √δ.
- **S5 (STRUCTURAL; R-H2a, R-H6): the decision has no rule where ê(L) is τ-dependent or cap-limited.**
  - L34: "the decision reads τ = 1e-6, with its τ-sensitivity printed". Near-null spectra are exactly where ê(L) depends on τ; the decision (side of 0.2 at L = 5, 10, L10) then reads a τ-artefact unless a rule says otherwise.
  - Cap: CG/LSQR iterations scale like √(1/τ). Toy (same script): tolerance 1e-2 takes 174 / 681 / 4021 iterations at τ = 1e-4 / 1e-6 / 1e-8; the 1e-8 leg exceeds the 2000 cap (L43), so its value would again be cap-set (rev 1's S3 problem).
  - Fix: log per (L, τ) the iterations and relative residual; a value whose solve hits the cap is "cap-set, unresolved" and is not read; the side of 0.2 at a given L counts only if it is the same at every τ run for that L (else "τ-dependent, unresolved"), and ê(0, τ) is printed as the τ baseline.

## WORDING (non-blocking)
- W1. L3 "At L = 0, ḡ(θ_k) = Ψ_D(θ_k)ᵀg/n lies in the row space by construction" misstates the object: ḡ is item 2's memory direction (m-T or m-K, chosen on A; a1late.py L1112–1116), built from past gradients, so by E9 it is not in range(G_k) by construction; it is in range(G_k) after the E9 projection only to the L = 0 CG tolerance (0.05). Restate the mechanism of (b) accordingly; the decision quantity is unaffected.
- W2. E11 item 4: d = u_0 is the L = 0 CG solve to relative residual 0.05, an inexact reference, so ê_c ≤ ê (errs toward accepting a lag). State it, and print ê(0, τ).
- W3. "Effort: small" (L11) with a ~60 min lane, new solver code and a code audit reads as medium; give the class its reason.

## Row
- R-H0: PASS (Decision L6–11 incl. effort L11; Needed? L13–25; Lookups L46–50).
- R-H0a: PARTLY_ANSWERED (E11 gives the valuation; ê(L) at these states, the solver class and its cost are not decided).
  Prediction (unchanged from my rev-1 note L36–39, now for δ-Tikhonov u_L(δ) at δ = 1e-6·λ_max): f_δ(L = 0) < 0.05: 80%; f_δ grows with L at k = 500: 90%; ê(L) > 0.2 at L ≥ 10: 70%; 6 → 50 projection rounds lower the symmetry-null part > 2×: 25%. Added: ê(10) same side of 0.2 at τ = 1e-4 and 1e-6: 65%; the τ = 1e-8 leg cap-set at the 2000 cap (if kept as is): 60%.
- R-H00: PASS (decision: DERIV S1/S3 lag cost and size; ±0.05 on ê, side of 0.2 — 0.2 disclosed interim; effort stated, W3).
- R-H1: FAIL (S4). R-H1b: N/A until bench/p7i2_lsq.py (or the CG-on-G+δI path) is staged; trace owed at the code stage.
- R-H2: PASS (no R-estimate questions the definition; ρ̂ readout only, RHOFIX).
- R-H2a: FAIL (S4 units; S5 cap-limited τ).
- R-H2b: PASS (stand-in named; wrong object — CE GN range — now considered; near-null separated from null by τ; (o) ruled out).
- R-H3: PASS (τ a stated truncation parameter; iteration cap stated).
- R-H6: FAIL (S5: the decision depends on τ with no rule; the 2×/1.25×/6-20-50 class constants are disclosed and labelled conditional — PASS for those as interim).
- R-H7: PASS (routing of the open miss p7r5_item2; no branch reads r(L) or adopts L; run waits on RHOFIX and the code audit).
- R-H8: PASS (predictions numeric; cost ≈ 60 min, ≈ 3e14 flops, L43).
- R-H11: PASS (L4 "1 seed, CE, preliminary; not a closure of D5").
- R-H14: PASS.

DECISION: what DERIV rev 1.8 S1/S3 uses as the cost and the size (E11's ê(L)) of a lagged operator estimator, from a computable u_L(τ) at k = 500, L ∈ {0, 5, 10, 30}.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1815_active-admin_P7i2-lag-convergence-why-rev1.1.md | (i) **Solver:** damped LSQR on H_ℓ^{1/2}Ψ_D(θ_{k−L}), damp = τ.
R-H0a: PARTLY_ANSWERED
SIGN gate=P7i2 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=576d895d6114c80ccf391c4a8eb87290 items=R-H0a
ROW: FAIL
SIGN gate=P7i2 role=theory rule=ROW verdict=FAIL by=theory_admin:tm5 contract_md5=576d895d6114c80ccf391c4a8eb87290 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H2b,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14
Required fixes:
1. S4: define u_L(δ) and f_δ in G-eigenvalue units (δ = τ·λ_max); compute by CG on G_{k−L} + δI (or two-stage LSQR with damp = √δ, or Lanczos for a sharp cut — say which).
2. S5: per (L, τ) log iterations and residual; cap-set values unresolved and not read; side of 0.2 counts only if equal at every τ run; print ê(0, τ).

## Round 3 — theory_admin:tm5 (fork), P7i2 rev 1.2 delta (contract md5 6513c895d3ebc51323a5453ad28e6545, extract 542f842a), 2026-11-30
RULES_AT: cb34432 HEAD: 2bc3d6f FRAME_DIFF: read (CHARTER appendix +1 line, "Rankings of published optimizers are not results"; does not touch this task)
RULINGS:
- L21 "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — OBEYED: δ = τ·λ_max is a numerical spectral cut of a stand-in solve, labelled "[truncation: δ, a parameter]" (L32), not a theory damping; ê(L) is E11's order-1 truncation (L14).
- L22 "the kernel is the one at the end of the step" — OBEYED in labelling: u_L uses the lagged kernel, a labelled stand-in (L48, CHARTER L393 lagged-kernel ruling).
- L23 "No distributional form (no Gaussian) is assumed." — OBEYED (E12 paired reading, L33).
- L191 "Anything about more than one step or about the final loss." — not touched (one-step solves at saved states).

### R-H0p on the whole revision — PASS
Options/readings restated: (a) symmetry-null residue, (b) range rotation, near-null spectrum — solver classes of a stand-in solve, not theory objects; ê(L, τ) = 1 − cos²_{G_k}(u_L(δ), d) is E11 applied to the cut stand-in; 0.2, 2×, 1.25×, 6/20/50 are disclosed design constants and the class is "conditional on them" (L35). No theory object is a design option, no estimate questions a definition, no reference optimizer is a bar, P7 is not closed (L4 "not a closure of D5").

### Earlier findings against the 1.1→1.2 diff
- S4 (my round 2): RESOLVED. L31: "δ = τ·λ_max(G_{k−L}) in G-eigenvalue units. u_L(δ) = −(G_{k−L} + δI)⁻¹ḡ is computed by CG on the SPD operator G_{k−L} + δI through Av(…,"G"), the CE GN G = ΨᵀH_ℓΨ/n, with ḡ projected (E9)"; f_δ as I wrote it (L32). Right-hand side in weight space, units right, operator the CE GN one (S2 kept).
- S5 (my round 2): APPLIED as I wrote it (L32, L35). But see S6: my S5 text plus the new 1e-8 leg makes a rule that can void the primary reading.
- W1 APPLIED (L3). W2 APPLIED (L33). W3 APPLIED (L11, reason given). km3's items applied (L24 labelled iterates).
- Prediction copied correctly (L38–39 = my round 1/2 numbers).
- d (am3's question to check): L33 "d = the L = 0 solve to 0.05 residual" — the undamped L = 0 CG that converged in 628–663 iterations (L18); ê(0, τ) then isolates the cut's own effect and is the right paired control. CONFIRMED.

### New finding
**S6 STRUCTURAL (R-H2a, R-H3): the δ-solve's stop tolerance is not stated, and the 1e-8 sensitivity leg can void the primary reading.**
- L32 logs "stop = tol|cap" but names no tol for the (G_{k−L} + δI) solves, and no cap for τ = 1e-4, 1e-6. u_L(δ), f_δ and ê(L, τ) all depend on where CG stops; no error against the ±0.05 precision (L10) is stated. An estimator without its error against the needed precision (R-H2a).
- L35: "The side of 0.2 for ê(L) counts only if it is the same at every τ run and none is cap-set; otherwise ê(L) is unresolved." With τ = 1e-8 run at L = 10 (L32), a cap-set 1e-8 leg makes ê(10) unresolved whatever the 1e-4 and 1e-6 legs show — the decision at L = 10 (L10) is then read off the sensitivity leg's cap, not off ê.
- How likely: CG iterations on G + δI scale like √(λ_max/δ) = τ^{-1/2}. The contract's own numbers (≈100 at 1e-4, ≈1000 at 1e-6, L44) extrapolate to ≈10⁴ at 1e-8, not "≈ 4000" (L32, taken from my toy). Toy (not bench; P7i2_12_check/cgiter.py 5c358c56, out 70141f6d): at τ = 1e-8, 5028 (tol 0.05) to 9888 (tol 1e-6) iterations for a spectrum 1…1e-6 plus 30% exact nulls; > 20000 for a 1e-12 log tail; at τ = 1e-6, 2219–7222. Cap 5000 at 1e-8 is likely to bind.
- Origin: my round-2 S5 fix text ("side of 0.2 counts only if same at every τ run") did not anticipate a leg run only for sensitivity at two lags. Recorded as my drafting gap.
- Fix (minimal): (1) state the stop rule (relative residual on (G_{k−L} + δI)u = ḡ) and check its effect on ê: re-read ê(0, τ) and ê(10, τ) at τ = 1e-6 at tol and tol/10, and require |Δê| ≤ 0.01; (2) decide the side of 0.2 on the τ ∈ {1e-4, 1e-6} legs (both resolved, same side); read the 1e-8 leg only for the near-null class, a cap-set 1e-8 leg reported "unresolved at 1e-8" without voiding the decision; (3) state the cap for 1e-4 and 1e-6.

### Wording (non-blocking)
- W4: say how λ_max(G_{k−L}) is computed (power/Lanczos iterations) and that its relative error shifts δ by the same factor, negligible on a decade τ grid.
- W5: cost (L44): the iteration figures are not derived; state the per-τ caps and the cap-bounded worst case (e.g. 8 solves × 2000 × 0.11 s + 2 × 5000 × 0.11 s ≈ 47 min plus replays) against the ~1 h login-GPU class.
- W6: say the τ set per L (L = 5, 30: {1e-4, 1e-6}; L = 0, 10: plus 1e-8).
- W7: say what DERIV does when ê(L) is unresolved (refresh L stays [open], as DERIV rev 1.9 holds it).

### Theory row
- R-H0: PASS (Decision L6–11 with effort and reason, Needed? L13–26, Lookups L47–51). R-H0a: PARTLY_ANSWERED (agrees with L14).
- R-H00: PASS (decision named, ±0.05 and side of 0.2, effort small with reason).
- R-H1: PASS (u_L(δ), f_δ, ê(L, τ), d named with their statements; stand-ins labelled).
- R-H1b: N/A until the new solver is staged (code-audit items L53–55 name the test on a known spectrum).
- R-H2: N/A (no R decision; ρ̂ only a readout after RHOFIX). R-H2a: FAIL (S6). R-H2b: PASS ((o) ruled out from the code path, (a)/(b)/near-null separated by the method; bug check by the known-spectrum test).
- R-H3: FAIL (S6: the solve's stop is a truncation without its parameter). R-H6: PASS (constants disclosed, class conditional, interim). R-H7: PASS (P7 on hold; nothing reads ê before this runs; DERIV holds L [open]).
- R-H8: PASS (predictions numeric L37–40; cost in flops and wall). R-H11: PASS (1 seed, preliminary, L4). R-H14: PASS (L51).

DECISION: what DERIV's refresh L and operator-lag valuation use as the size (E11's ê(L)) and cost of a lagged operator estimator, from u_L(δ) by CG on G_{k−L} + δI at k = 500, L ∈ {0, 5, 10, 30}.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1825_active-admin_P7i2-lag-convergence-why-rev1.2.md | The side of 0.2 for ê(L) counts only if it is the same at every τ run and none is cap-set; otherwise ê(L) is unresolved.
R-H0a: PARTLY_ANSWERED
SIGN gate=P7i2 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=6513c895d3ebc51323a5453ad28e6545 items=R-H0a
ROW: FAIL
SIGN gate=P7i2 role=theory rule=ROW verdict=FAIL by=theory_admin:tm5 contract_md5=6513c895d3ebc51323a5453ad28e6545 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H2b,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14
Required fixes:
1. S6: state the δ-solve's stop tolerance and caps for every τ, with a tol/10 check of ê (|Δê| ≤ 0.01); decide the side of 0.2 on τ ∈ {1e-4, 1e-6}; the 1e-8 leg informs the solver class only and, if cap-set, does not void the decision.

## Round 4 — theory_admin:tm5 (fork), P7i2 rev 1.3 delta (contract md5 1a4d3cf8a5097367366070f408bb523b, extract 8b0fcd28), 2026-11-30
RULES_AT: cb34432 HEAD: 8f81918 FRAME_DIFF: read (CHARTER appendix +1 line, "Rankings of published optimizers are not results"; does not touch this task)
RULINGS:
- L21 "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — OBEYED: δ = τ·λ_max and tol are labelled "[truncation: δ and tol, parameters]" (L32) of a stand-in solve; ê is E11 on the stand-in.
- L22 "the kernel is the one at the end of the step" — OBEYED in labelling (u_L a lagged-kernel stand-in, L48).
- L23 "No distributional form (no Gaussian) is assumed." — OBEYED.
- L191 "Anything about more than one step or about the final loss." — not touched.

### R-H0p on the whole revision — PASS
Unchanged from round 3 apart from L32/L35/L44: the readings are a stand-in solve's classes and E11's ê at stated δ and tol; constants 0.2, 2×, 1.25×, 6/20/50 disclosed, class conditional (L35). No theory object is a design option; nothing is called the best step.

### S6 (round 3) against the 1.2→1.3 diff
- Stop rule stated: L32 "relative residual ‖(G_{k−L} + δI)u − (−ḡ)‖/‖ḡ‖ ≤ tol = 1e-4"; caps per τ; tol/10 re-read with |Δê| ≤ 0.01; side of 0.2 on τ ∈ {1e-4, 1e-6} only; 1e-8 legs classify only and cannot void (L35). APPLIED as written.
- **am3's question — is tol = 1e-4 enough for |Δê| ≤ 0.01?** YES, with a wide margin.
  - Derivation: with residual ρ, ‖ρ‖ ≤ tol‖ḡ‖, the solution error e = (G_L + δI)⁻¹ρ has ‖e‖_{G_k} ≤ ‖G_k^{1/2}(G_L + δI)⁻¹‖·tol‖ḡ‖. At G_k ≈ G_L, max_λ λ^{1/2}/(λ + δ) = 1/(2√δ), so the relative G_k-norm direction error is ε ≤ tol‖ḡ‖/(2√δ‖u‖_{G_k}), and |Δê| = |Δcos²_{G_k}| ≤ ε/(1 − ε) (the angle moves by at most arcsin ε). For G_k ≠ G_L the rigorous factor is ≤ √λ_max/δ (2/√τ looser) — so the bound is a guide, and the tol/10 re-read is the right empirical check: CG converges geometrically in the (G_L + δI)-norm, so ê(tol) − ê(tol/10) ≈ 0.9× the error at tol (a detector to within ~10%, not a bound in the G_k-norm — label it so, W8).
  - Toy (not bench; `$SCRATCH/hn_logs/held/masters/theory5/P7i2_13_check/tolcheck.py` md5 c807451a…, out e88a5a66…; P = 1500, spectra log 1..1e-12 and log 1..1e-6 + 30% exact zeros, lag as a basis rotation 0/0.05/0.2): |ê(tol) − ê(converged)| ≤ 1e-4 at tol 1e-3, 1e-4 and 1e-5 in every case (ê* 0.16–0.41 with lag); the bound above gives ε ≤ 0.036 (no lag, τ = 1e-6) and ≤ 3e-4 with lag.
- **But the caps do not reach tol at τ = 1e-6 under lag → NEW S7.**

### New finding
**S7 STRUCTURAL (R-H00, R-H2a): the primary τ = 1e-6 leg is likely cap-set at 2000 iterations once the lag rotates the range, so the decision (side of 0.2 at L = 5, 10, which needs both 1e-4 and 1e-6 legs resolved, L35) would be unresolved at the lags it is about.**
- Evidence:
  - CG iterations to relative residual tol on a SPD operator with condition number κ = λ_max/δ = 1/τ are bounded by ½√κ·ln(2/tol) ≈ ½·10³·ln(2·10⁴) ≈ 5.0e3 at τ = 1e-6, tol = 1e-4 (standard CG bound, quoted).
  - Toy (same script): at τ = 1e-6, no lag needs 294–355 iterations (ḡ aligned with G_k's range), but lag 0.05–0.2 needs **2585–3406** (tol 1e-4) and 3271–4291 (tol 1e-5): the rotated ḡ excites G_L's whole near-null spectrum. At τ = 1e-4: 151–385 (tol 1e-4), well under 2000.
  - Bench: the undamped lagged solves already ran to the 2000 cap in 11 of 12 cases (L3, L19); the contract's "≈ 1000 at 1e-6" (L44) extrapolates from τ-scaling with no lag and is not derived (L44 says so).
- Consequence: under L32/L35 a cap-set 1e-6 leg is unresolved, so ê(5), ê(10) are unresolved and the run cannot change DERIV's refresh-L decision (it stays [open], W7) — the ~36–80 min would buy no decision. The tol/10 re-read at τ = 1e-6, L = 10 (another ≈ 1.25× iterations) is worse.
- Fix (minimal; any one):
  (a) set the τ = 1e-6 cap from the CG bound, ≥ 5000 (re-read at tol/10: ≥ 6500), and recount the decision-bearing worst case (≈ 4 × 5000 × 0.11 s = 37 min for the 1e-6 legs + ≈ 12 min for the L = 10 re-read + ≈ 3 min for the 1e-4 legs, plus replays ≈ 55–60 min) against the lane; to fit, drop the 1e-8 legs from this lane (they only classify the solver) or split the plan into two lanes, stated in the RUN plan;
  (b) or make a cap-set 1e-6 leg readable: log the final relative residual r and the a-posteriori guide ε ≤ r‖ḡ‖/(2√δ‖u‖_{G_k}) (one extra G_k product), and count the leg resolved if ε ≤ 0.01 and the tol/10-style check is replaced by r ≤ 1e-3 at the cap — labelled a guide valid for G_k ≈ G_L;
  (c) or make τ = 1e-4 primary (converges in the toy at ≤ 385 iterations) with 1e-6 as the sensitivity leg, and say what the decision reads if they disagree.

### Wording (non-blocking)
- W8: label the tol/10 re-read as a convergence detector (≈ 0.9× the error at tol under geometric convergence in the (G_L + δI)-norm), not a bound in the G_k-norm.
- W9: L44 "Expected total ≈ 35–45 min" rests on ≈ 1000 iterations at 1e-6; restate after S7.

### Theory row
- R-H0: PASS (Decision L6–11 with effort and reason, Needed? L13–26, Lookups L47–51). R-H0a: PARTLY_ANSWERED (agrees with L14).
- R-H00: FAIL (S7: as planned, the decision-bearing leg is likely cap-set, so the run likely changes no decision; effort/cost restated on an underived iteration count).
- R-H1: PASS. R-H1b: N/A until the solver is staged (L53–55 name the known-spectrum test; add: per-(L, τ) final residual logged).
- R-H2: N/A. R-H2a: FAIL (S7). R-H2b: PASS. R-H3: PASS (tol, caps, δ stated as parameters). R-H6: PASS (constants disclosed, conditional). R-H7: PASS (P7 on hold; DERIV holds L [open]). R-H8: PASS on predictions; cost line W9. R-H11: PASS (1 seed, preliminary, L4). R-H14: PASS (L51).

DECISION: what DERIV's refresh L and operator-lag valuation use as the size (E11's ê(L)) and cost of a lagged operator estimator, from u_L(δ) by CG on G_{k−L} + δI at k = 500, L ∈ {0, 5, 10, 30}.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1835_active-admin_P7i2-lag-convergence-why-rev1.3.md | Caps: 2000 iterations at τ = 1e-4 and 1e-6; 10000 at 1e-8.
R-H0a: PARTLY_ANSWERED
SIGN gate=P7i2 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=1a4d3cf8a5097367366070f408bb523b items=R-H0a
ROW: FAIL
SIGN gate=P7i2 role=theory rule=ROW verdict=FAIL by=theory_admin:tm5 contract_md5=1a4d3cf8a5097367366070f408bb523b items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H2b,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14
Required fixes:
1. S7: either raise the τ = 1e-6 cap to the CG bound (≥ 5000; re-read ≥ 6500) with the decision-bearing cost recounted to fit the lane (drop or defer the 1e-8 legs), or make a cap-set leg readable by the logged residual and the stated a-posteriori guide, or make τ = 1e-4 primary with a stated disagreement rule.

## Round 5 — theory_admin:tm5 (fork), P7i2 rev 1.4 delta (contract md5 76185804e19107e0f14aac2bcd3a6da7), 2026-11-30
RULES_AT: 6c6bc7d HEAD: 97bf7ff FRAME_DIFF: read (CHARTER appendix + SWARM_SETUP: "Every open why gets a test at once" — WHY-OPEN lines for scoring forks; does not bear on this contract's reading)
RULINGS (touched): BEST_STEP L21 "No damping value, radius or fraction as an input. No frozen-kernel statements." — δ = τ·λ_max is a numerical spectral cut on a labelled stand-in u_L(δ) [truncation: δ, tol], not a step input; u_L is the owner-allowed lagged-kernel stand-in (CHARTER L173), never "the theory's kernel". OBEYED. L22 "the kernel is the one at the end of the step" — u_L is a lagged stand-in, valued by E11 in the G_k-norm. OBEYED. L191 — nothing multi-step. OBEYED.

### R-H0p (whole revision) — PASS
Decision (L7–11) reads ê(L) of the stand-in u_L(δ) by E11; solver class is a cost question; no option treats a theory object as a design choice; no estimate questions a definition; no spread called an error bound; no reference optimizer as a bar; all results 1 seed, preliminary (L4).

### S7 vs the 1.3 → 1.4 diff — RESOLVED
- Caps 5000 at τ = 1e-4 and 1e-6, re-read cap 6500, 1e-8 legs dropped (L32; CHANGES 1). Toy (theory5/P7i2_14_check/refbias.py, md5 eaf3e6f6…, output refbias_out.txt; not bench): lagged solves to relative residual 1e-4 at τ = 1e-6 take 1872–2218 iterations (P = 600, 250 near-null directions + 200 null, rotation 0.05–0.2); earlier toy 2585–3406. 5000 has margin over every toy count.
- Decision-bearing time inside the 60-min cut (order L44: L = 0, then L = 10, L = 5 at 1e-6, then 1e-4 legs, then the re-reads, L = 30 last): expected ≈ 4 replays 4 min + L=0 0.6 min + 2 × 3000 × 0.11 s 11 min + 1e-4 legs ≈ 2 min + re-reads (400 + 4300) × 0.11 s ≈ 8.6 min + G_k products/scoring 5 min ≈ 31 min; worst with both lagged 1e-6 legs at cap and the L = 10 re-read at cap ≈ 4 + 0.6 + 18.3 + 2 + 12.6 + 5 ≈ 43 min (1e-4 legs at cap too: ≈ 58 min). Inside 60 min in every case short of all-cap; L = 30 alone is likely cut, which changes no decision (L44). R-H00 met.
- The L = 0 baseline runs first, so ê(0, τ) exists for every read leg. PASS.
- "A cut never produces a wrong side" (L44): true as written, since §3 (L35) reads only resolved legs (not cap-set, check passed). PASS.
- Cost arithmetic: ≈ 15,700 expected iterations; 2.2e14 / 15,700 ≈ 1.4e10 flops/iteration, against ≈ 4F per G-product on 1024 sequences (32 batches × 4 × 1.51e8 ≈ 1.9e10) — consistent within 1.4×. PASS.

### Self-correction (my round 4)
My S7 evidence quoted ½√κ·ln(2/tol) ≈ 5.0e3 as the CG bound "to relative residual tol". That is the energy-norm bound; for the residual norm the worst case carries a further √κ: ½√κ·ln(2√κ/tol) ≈ 8.4e3 at κ = 1e6, tol = 1e-4 (refbias_out.txt last line). The contract's "Caps: 5000 … from the CG bound" (L32) inherits my slip. Consequence: none for correctness (a cap-set leg is unresolved and never read), small for yield (toy counts 1872–3406 ≪ 5000). WORDING W10.

### Wording (non-blocking)
- W10 (L32, L59): "5000, from the CG bound" → "5000, above the toy counts (1872–3406); the worst-case CG bound in the residual norm is ≈ 8.4e3 (energy norm ≈ 5.0e3), so a cap-set leg is possible and is read as unresolved".
- W11 (L32/L35): the convergence detector runs at L = 0 and 10 only; say that L = 5 counts as resolved on its tol stop alone (round 4: tol 1e-4 moved ê by ≤ 1e-4 in the toy), or add L = 5 to the re-read (≈ 5 min).
- W12 (L33): the reference d stopped at residual 0.05 biases ê low (E11 item 4); toy: lagged ê_c − ê = −0.008 to −0.016, and ê(0) reads 0.015–0.018 instead of 0 (refbias_out.txt). Both are inside the ±0.05 precision. Say so, and add: if ê(0, τ) > 0.05 the side of 0.2 is unresolved at that τ.

### Theory row
- R-H0: PASS (Decision L6–11 with effort and reason L11, Needed? L13–26, Lookups L47–51). R-H0a: PARTLY_ANSWERED (agrees with L14).
- R-H00: PASS (decision-bearing legs fit the 60-min lane with margin; outcome changes DERIV's refresh-L valuation; precision ±0.05 / side of 0.2 stated; effort small with reason).
- R-H1: PASS (u_L(δ) named a stand-in with δ, tol as parameters; G = CE GN operator, L30). R-H1b: N/A until the solver is staged (L53–55 list the known-spectrum test and per-(L, τ) logging; trace owed at code stage).
- R-H2: N/A. R-H2a: PASS (S7 resolved; W10–W12 wording). R-H2b: PASS (o) ruled out from the code path; (a)/(b)/near-null separated by the projection-depth and two-τ rules, constants disclosed (L35). R-H3: PASS (δ, tol, caps, projection rounds stated as parameters). R-H6: PASS (2×, 1.25×, 6/20/50, 0.2 disclosed; decision conditional on 0.2, stated L10). R-H7: PASS (P7 on hold; DERIV holds L [open]; no open miss read). R-H8: PASS (predictions L37–40, numeric; cost in flops and wall L44). R-H11: PASS (1 seed, CE, preliminary, L4). R-H14: PASS (new why-task; L51).

DECISION: what DERIV's refresh L and operator-lag valuation use as the size (E11's ê(L)) and cost of a lagged operator estimator, from u_L(δ) by CG on G_{k−L} + δI at k = 500, L ∈ {0, 5, 10, 30}.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1845_active-admin_P7i2-lag-convergence-why-rev1.4.md | The 1e-8 legs are dropped; they only classified the solver.
R-H0a: PARTLY_ANSWERED
SIGN gate=P7i2 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=76185804e19107e0f14aac2bcd3a6da7 items=R-H0a
ROW: PASS
SIGN gate=P7i2 role=theory rule=ROW verdict=PASS by=theory_admin:tm5 contract_md5=76185804e19107e0f14aac2bcd3a6da7 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H2b,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

## R-H1b TRACE (rev 1.4 code r14) — theory_admin:tm5 fork, 2026-11-30
Brief: cam (code_auditor, socket 561669) via COORD term 2; am4's two points. Contract P7i2 rev 1.4, md5 76185804e19107e0f14aac2bcd3a6da7 (verified); AUTHOR active_admin:am3-proposer (not tm5; signing allowed).
RULES_AT: 6c6bc7d HEAD: 305e4ea FRAME_DIFF: read (CHARTER +3, SWARM_SETUP +1; no effect on this trace)
Code (prose md5s, $SCRATCH/hn_logs/held/P7i2/code_r14/): p7i2.py 7fbe596597c9105a0600f41b224a7cd0; p7i2_cg.py 17cbffb15846d9d8cc36db88832dbef7; p7i2_logtable.py 517b10b262d21fbf11702ae270926174; p7i2_unit.py b82fbce0d02e501b8ddc033358d5bb92; run_p7i2.sh d67a2363786f2e00fb1c1022e2470021; README.md e1f5637151173dfe9c60a65fc3b5eddb; RUN.md 3a6942b52c1fa57622c8f084c8bac60a.
Check: $SCRATCH/hn_logs/held/masters/theory5/P7i2_code_check/toy.py (fca763fb886d076849e21a2a6d97acb5), toy_out.txt (2f48059bb0665c61eb15b64c1fb3f5cd).

Trace (theory quantity | code | verdict):
- δ = τ·λ_max(G_{k−L}), CE GN operator on D | p7i2.py header L7, legs L268–330 | agree.
- u_L(δ) = −(G_{k−L}+δI)⁻¹ḡ_L by CG, tol 1e-4, caps 5000/6500, cap-set unresolved | p7i2.py L268–330 (resolved_solve) | agree.
- f_δ = ‖δ(G+δI)⁻¹ḡ‖/‖ḡ‖ = ‖δu‖/‖ḡ‖ | p7i2_cg.py L98–100 | agree.
- ê(L,τ) = E11 item 4's ê_c in the G_k-norm, d = L=0 solve | a1late.ehat_of L1348–1362 via p7i2.py L265–266 | agree (H3 checked; ê ≤ true per E11 item 4, labelled).
- side of 0.2 on τ ∈ {1e-4,1e-6} both resolved and same side; W12 ê(0,τ) > 0.05 → unresolved | p7i2.py L395–411 | agree.
- f_δ at 20/50 rounds by null-shift | p7i2_cg.py L103–109, p7i2.py L250–256, L288–296 | see ruling (2), C-T2.
- solver class | p7i2.py L412–431 | see ruling (1), C-T1.

Ruling (1), am4 point 1 (contract Method 3 L35 "near-null if it rises as τ shrinks"). f_δ² = Σ_i (δ/(λ_i+δ))² ḡ_i²/‖ḡ‖², and d/dδ[δ/(λ+δ)] = λ/(λ+δ)² ≥ 0, so f_δ is non-decreasing in δ: it can only FALL (or stay) as τ shrinks; as δ → 0 it tends to ‖P_null(G)ḡ‖/‖ḡ‖. "Rises" is impossible, so p7i2.py L429 (q > 1.25 → near-null) is unreachable — the smoke prints "CLASS unclassified (f_delta falls as tau shrinks)" at every L. Toy (not bench): well-conditioned range q = f(1e-6)/f(1e-4) = 0.0101 (falls ∝ δ); exact null part q = 1.000 (plateau); near-null tail λ ∈ [1e-7,1e-5]·λ_max q = 0.541 (falls, but sub-proportionally). Correct condition (with q = f_δ(1e-6)/f_δ(1e-4), ρ_τ = 1e-6/1e-4 = 0.01): (b) outside range(G_{k−L}) if q ≥ 1/1.25 = 0.8 (plateau); near-null if κ·ρ_τ ≤ q < 0.8 (falls sub-proportionally, i.e. spectral mass at λ between δ_lo and δ_hi); range-dominated (neither) if q < κ·ρ_τ; κ = 3 a disclosed design constant (κρ_τ = 0.03). Contract fix: WORDING (Method 3 L35: replace "near-null if it rises as τ shrinks" by the rule above, κ disclosed; the class is not read by the side of 0.2, L35). Code fix: C-T1 — implement the corrected three-way rule at p7i2.py L426–431 (a code fix within the signed intent; the stop condition lists the class, so an unreachable outcome is a mismatch, not wording).

Ruling (2), am4 point 2 (f_δ at 20/50 rounds from the 6-round solve). With z = ḡ₆ − ḡ_r and Gz = 0: (G+δI)⁻¹z = z/δ, so u_r = u₆ + z/δ and δu_r = δu₆ + z EXACTLY; f_δ(ḡ_r) = ‖δu₆ + z‖/‖ḡ_r‖. The code computes exactly that (p7i2_cg.py L108–109: w = δu₆ + (b₆ − b_r), divided by ‖b_r‖) — CONFIRMED; it is not f_δ(ḡ₆), and the code doesn't claim it is. G is the lagged G_{k−L} (p7i2.py L254 GL), right, since u_L solves with G_{k−L}. CORRECTION on the check's tolerance: when z is only near-null, the error is ‖Σ λ_i/(λ_i+δ) z_i‖ ≤ ‖G z‖/δ, i.e. |Δf| ≤ (nc/τ)·‖z‖/‖ḡ_r‖ with nc = ‖Gz‖/(λ_max‖z‖) as logged. NULL_TOL = 1e-6 (p7i2.py L73) equals τ_lo = 1e-6, so a passing check still allows |Δf| up to ‖z‖/‖ḡ_r‖ — the size of the shift itself. Toy: nc 1e-6 at τ 1e-6 → bound 0.067, actual 0.0025; nc 1e-5 → bound 0.60. Code fix C-T2: print the bound (nc/τ)·z_rel per (r, τ) and read f_δ at 20/50 only if the bound ≤ 0.1·f_δ (so the 2× (a) rule can't flip on it), else "not read"; or set NULL_TOL = 0.01·τ_lo. Not decision-bearing for the side of 0.2; it is for the (a)-vs-not solver choice (contract L9 item (2)).

Smoke (R-H7): smoke_cpu_r14 and smoke_wrapper_r14 print P7I2 UNIT OK, P7I2 LOGTABLE OK, P7I2 DONE complete=True, P7I2 SMOKE OK, PROVENANCE UNCHANGED; no ABORT/INVESTIGATE. At cut sizes d is unconverged so every ê is unresolved (labelled, smoke only); CLASS "unclassified" at every L — the C-T1 symptom. Nothing else stops the run plan on theory grounds once C-T1 and C-T2 are fixed.
Findings: C-T1 (code, p7i2.py L426–431) and C-T2 (code, p7i2.py L73 / L292–293, p7i2_cg.py L103–109) — required code fixes; W13 (contract Method 3 L35 wording + κ) — non-blocking. No other mismatch.
ROW: FAIL
SIGN gate=P7i2 role=theory rule=ROW verdict=FAIL by=theory_admin:tm5 contract_md5=76185804e19107e0f14aac2bcd3a6da7 items=R-H1b

## R-H1b TRACE delta (code r15) — theory_admin:tm5, 2026-11-30
RULES_AT: 6c6bc7d HEAD: 5dc15c5 FRAME_DIFF: read (CHARTER: every open why gets a test at once; theory/knowledge admins propose tasks; closed admin moves work back to active; master restart line ~400k; SWARM_SETUP mirrors these). Nothing in it changes this trace.
Code: $SCRATCH/hn_logs/held/P7i2/code_r15/ — p7i2.py 2b5307d6265bb27df4d597620d5d44d3, p7i2_cg.py 5fc66628f6f6771336f11b933c4d18a2, p7i2_unit.py dff71cd06d3f9dd7b55c38790d4dd1b7, p7i2_logtable.py 517b10b262d21fbf11702ae270926174 (unchanged), run_p7i2.sh d67a2363786f2e00fb1c1022e2470021 (unchanged), RUN.md 3a6942b52c1fa57622c8f084c8bac60a (unchanged), README.md e20744e3129b0f7106b0980540cdd62c. Diffs r14 → r15 read in full (p7i2.py, p7i2_cg.py, p7i2_unit.py, README.md only).
- C-T1 FIXED. p7i2_cg.classify_q (new) on q = f_δ(τ_lo)/f_δ(τ_hi): (b) if q ≥ 1/1.25 = 0.8; near-null if κ·ρ_τ ≤ q < 0.8; range-dominated if q < κ·ρ_τ; ρ_τ = τ_lo/τ_hi, κ = 3 disclosed (CLS_KAPPA, p7i2.py L73–74). = my ruling (κρ_τ = 0.03 at the contract τ pair 1e-6/1e-4; 0.3 at the smoke pair). The old unreachable "q > 1.25 → near-null" and "unclassified" text are gone; the (a) test is unchanged and still first.
- C-T2 FIXED (option "print the bound and gate"). Per (r, τ_lo): bound = (nc/τ)·‖z‖/‖ḡ_r‖, with ‖z‖/‖ḡ_r‖ rebuilt from z_rel·‖ḡ_6‖/‖ḡ_r‖ — the form I derived (‖Gz‖/(δ‖ḡ_r‖), δ = τλ_max); f_δ(r) read only if bound ≤ 0.1·f_δ (NS_READ = 0.1, disclosed) or ‖z‖ ≤ Z_NEGL‖ḡ_L‖ (unchanged); NULL_TOL now logged only; bounds stored under f_delta_rounds.bounds and printed as NULLSHIFT lines.
- Nothing else changed in a theory quantity (ê(L), δ, u_L(δ), f_δ, side-of-0.2 code identical to r14).
- Unit (smoke_wrapper_r15/unit.log, P7I2 UNIT OK): §6 class branches on exact spectral f_δ — range q 0.0101 → range-dominated, exact null q 1.0000 → b, near-null tail q 0.5815 → near-null; §7 C-T2 bound covers the actual null-shift error for near-null z (τ 1e-8: |Δf| 1.9e-5 ≤ 1.2e-3; τ 1e-6: 1.63e-6 ≤ 3e-5). Earlier checks unchanged and passing.
- Smoke (smoke_wrapper_r15): P7I2 SMOKE OK, DONE complete=True, NONFINITE 0, PROVENANCE UNCHANGED; CLASS now prints "near-null spectrum (0.3 ≤ q 0.63/0.66/0.74 < 0.8)" at the smoke τ {1e-2, 1e-3}, 0 "unclassified"; all 8 NULLSHIFT lines "read" (bounds ≤ 1.3e-11). Every ê unresolved (d unconverged at cut sizes, W12 fires) and the CPU P(m) flag (GPU aborts there) are smoke-only, as at r14. No stop marker. Nothing stops the run on theory grounds.
- Contract: no rev 1.5 in active/inbox; W13 (Method 3 L35 wording) is carried to the RUN-line note per README.md, as a WORDING change — acceptable; the code implements the reworded rule.
WORDING (non-blocking): W-T4 the README's "0.3 ≤ q" smoke threshold is κρ_τ at the smoke τ pair; the gated run's is 0.03 — print κρ_τ on every CLASS line (it is) and state it in the RUN-line note with W13.
SIGN gate=P7i2 role=theory rule=ROW verdict=PASS by=theory_admin:tm5 contract_md5=76185804e19107e0f14aac2bcd3a6da7 items=R-H1b

## Gate line (code r15/r16) — theory_admin:tm5, 2026-11-30
This records for the gate the r15 R-H1b delta PASS above (C-T1, C-T2 fixed as ruled). r16 (installed: bench/p7i2.py dc0437bf…, p7i2_cg.py 5fc66628…, p7i2_logtable.py 517b10b2…, p7i2_unit.py dff71cd0…; run_p7i2.sh ea30cedc…, wrap_common.sh 7cf5f346…) differs from r15 only in p7i2.py's import path (one sys.path line, cam fix 1) and the wrapper's refusal order / wrap_common sourcing (cam fix 2, S3), which also refuses the tuning overrides (Y7TAUS, Y7CAP, …) under GATE so the gated run uses p7i2.py's traced defaults; no theory quantity changes. The r14 ROW: FAIL above is superseded by this line.
QUOTE: bs_optimizer/theory/ESTIMATORS.md | with u = u_L = −G_{k−L}⁺ḡ "[stand-in: kernel lag L]" and G = G_k, ê(L) = 1 − cos²_{G_k}(u_L, d).
ROW: PASS
SIGN gate=P7i2 role=theory rule=ROW verdict=PASS by=theory_admin:tm5 contract_md5=76185804e19107e0f14aac2bcd3a6da7 items=R-H1b

(coordinator term 2, 2026-11-30, format only, no verdict change: the active note's current DECISION line copied verbatim so the gate finds the decision text)
DECISION: what DERIV rev 1.8 S1/S3 (refresh L, L43; operator lag via M-op, L64) uses as the cost and the size of a lagged operator estimator.

## Scoring: p7i2_solve_k500 (theory_admin:tm5, 2026-11-30; brief COORD term 2)
Log $SCRATCH/hn_logs/bso_P7i2/solve_k500/solve.log; provenance.txt: p7i2.py exit 0, NONFINITE 0, PROVENANCE UNCHANGED, P7I2 OK, wall 2399 s, G-product flops 1.95e14 (contract ≈2.2e14). All 8 legs stop at tol 1e-4 (r_true 8.6e-5–9.98e-5); τ=1e-6 lagged legs 2324–2693 iterations (cap 5000); re-read detector PASS at L=0 (|Δê| 2.8e-7) and L=10 (3.3e-5). Baseline ê(0,1e-6) = 0.00084, ê(0,1e-4) = 0.305 → W12 excludes every τ=1e-4 side. ê at τ=1e-6: L=5 0.125, L=10 0.555, L=30 0.930; at τ=1e-4: 0.319 / 0.353 / 0.493. f_δ(1e-6): L=0 0.0055, L=5 0.0063, L=10 0.0083, L=30 0.0149. 6→50 projection rounds: f_δ 0.0055→0.0055 (L=0), 0.0078→0.0074 (L=10): < 2× → not (a). q = f(1e-6)/f(1e-4) 0.0596 / 0.0768 / 0.1331 → near-null class at L=5/10/30.
Predictions (contract rev 1.4 L38 = my rounds; facts-based beside E11):
SCORED: p7i2_solve_k500_f0 | f_δ(L=0, τ=1e-6) < 0.05, 80% (rev 1.4 L38) | 0.0055 | held | range-dominated at L=0 as predicted
SCORED: p7i2_solve_k500_fgrows | f_δ grows with L at k=500, 90% (L38) | 0.0055 → 0.0063 → 0.0083 → 0.0149 (L=0/5/10/30) | held | monotone in L
SCORED: p7i2_solve_k500_ehat_L10 | ê(L) > 0.2 at L ≥ 10 at δ = 1e-6·λ_max, 70% (L38) | ê(10) 0.555, ê(30) 0.930 at τ=1e-6 (resolved legs, baseline 0.00084) | held | as numbers; the contract's side rule leaves the side unresolved (see below)
SCORED: p7i2_solve_k500_sameside10 | ê(10) same side of 0.2 at τ=1e-4 and 1e-6, 65% (L38) | 0.353 and 0.555, both above | held | numerically; the τ=1e-4 side is excluded by W12 (ê(0,1e-4) 0.305 > 0.05)
SCORED: p7i2_solve_k500_proj | 6→50 projection rounds lower the symmetry-null part > 2×, 25% (my rev-1 note) | not lowered (L=0 1.00×, L=10 1.06×) | held | the 75% side occurred: class (a) excluded
SCORED: p7i2_solve_k500_cost | decision-bearing legs ≈31 min expected, ≈43 min if both lagged legs cap; cap 5000 has margin (my round 5) | 2399 s total incl. replays and re-reads; τ=1e-6 legs 415–457 s each, 2324–2693 iterations, none capped | held | within the stated bound
SCORED: p7i2_solve_k500_side | side of 0.2 decided at L = 5, 10 (contract precision L10) | unresolved at L = 5/10/30 by the L35 rule (needs both τ; every τ=1e-4 side excluded by W12) | missed | the decision quantity was not delivered
R-H2b, per-step causes first (checklist 5): (1) target — the τ=1e-4 leg is not the lag object: its own damping moves ê(0,1e-4) to 0.305, i.e. ≈30% of d's G-norm lies in directions with λ ≲ 1e-4·λ_max, so at this state τ=1e-4 measures the damping, not the lag; W12 correctly excludes it. The miss is in the reading rule (L35: both τ must agree) combined with W12, not in the theory or the solve. My rev 1.3 toy (ê(0) 0.015–0.018 at the reference residual) did not foresee a 0.305 damping baseline at 1e-4 — a fact about this state's near-null spectrum. (2) estimator — not the cause: τ=1e-6 legs converged, tol-checked, re-read detector PASS, baseline 0.00084. (3) readout — side rule applied as written. (4) code — no fault (SIDE/CLASS lines match the contract rule; NULLSHIFT bounds ≤ 1.35e-9, read).
Item-2 why (why 11/12 undamped lagged solves hit the 2000 cap): ANSWERED at the class level — the lagged operators have a near-null spectral tail (q 0.06–0.13 at L = 5/10/30; not an exact null part (b): q < 0.8; not symmetry residue (a): 6→50 rounds change f by ≤ 1.06×; not overflow (o): ruled out in rev 1). ḡ's components on that tail make undamped CG slow; even damped at 1e-6 the lagged solves need 2300–2700 iterations. Consistent with E11 (tm5 S1).
DERIV implication: by the contract's rule ê(L) is unresolved, so DERIV keeps refresh L [open] and uses no lagged-operator input (as rev 1.10 holds). Reading, preliminary (1 state, 1 seed, not a decision): at the resolved τ=1e-6 legs, ê(5) 0.125 < 0.2, ê(10) 0.555 and ê(30) 0.930 > 0.2 — a lagged G⁺ at L ≥ 10 loses over half the order-1 decrease at k=500. It may not enter DERIV until resolved under a pre-registered rule.
MISS-ROUTED: p7i2_solve_k500_side | no task here: routed as WHY-OPEN below (rule fix + a second state), not a theory gap
WHY-OPEN: p7i2_solve_k500_side | P7i2 next revision (active proposer) | the two-τ agreement rule + W12 made the side undecidable whenever ê(0,1e-4) > 0.05; τ=1e-4 measures damping at this state
TEST: pre-register (before seeing new data) "τ=1e-6 primary; a τ leg enters the side rule only if ê(0,τ) ≤ 0.05; the side counts when every admitted leg agrees", and run it at one new state (e.g. k=300, same seed) with τ ∈ {1e-6, 3e-7}; the k=500 τ=1e-6 reading above stays a preliminary observation (re-reading k=500 under a rule chosen after its result would be post hoc).
R-H7: nothing queued stops. DERIV: refresh L [open], no lagged-operator input (unchanged). P7: stays on hold.

## Round 6 — P7i2 rev 1.5 (contract md5 1b276ac94b72b0848569c2635efb4a59, author active_admin:am4-proposer), theory row (theory_admin:tm5, fork)
RULES_AT: 6c6bc7d HEAD: 454bd3e FRAME_DIFF: read (CHARTER appendix: one GPU node; one theory admin; self-dependent estimates flagged then judged (db934d0); restart line ~400k). None changes this contract's method.
RULINGS: L9 "There is no ball, damping, radius, fraction or trust level" — δ = τ·λ_max is a numerical regularisation of a stand-in solve (u_L(τ), lagged-kernel stand-in, CHARTER L393), not an input of the theory's step; obeyed. L22 "the kernel is the one at the end of the step" — G_{k−L} is a labelled lagged stand-in; obeyed. L191 — one state, one step; nothing multi-step claimed; obeyed.
DECISION: what DERIV's refresh L (DERIV rev 1.10 S1/S3, held [open]) uses as the size of a lagged operator estimator's loss ê(L), read at one new state under a rule fixed before its data.
QUOTE: bs_optimizer/theory/ESTIMATORS.md | with u = u_L = −G_{k−L}⁺ḡ "[stand-in: kernel lag L]" and G = G_k, ê(L) = 1 − cos²_{G_k}(u_L, d).

R-H0p (whole revision): PASS. ê(L) is E11's object for a labelled stand-in; τ is a solver regularisation read at a pre-registered τ pair, not a theory fraction; no estimate questions R; 0.2 is disclosed as P7 rev 5.1's interim threshold (L12) and the decision is stated conditional on it; nothing about more than one step.

CHANGES in my area:
- 1 (side rule): complete and pre-registered. L16–18: τ = 1e-6 must be admitted (ê(0,τ) ≤ 0.05) and resolved; any other admitted, resolved leg must agree; if 3e-7 is admitted and disagrees, the side is unresolved; if τ = 1e-6 is not admitted, unresolved; cut legs not read. Every case covered. Answers my WHY-OPEN p7i2_solve_k500_side.
- 2 (state k = 400, k = 500 not re-read): right. k = 400 has item 2's ḡ (m-K, K = 1) and L_D for the replay check; k = 300 has neither. k = 500 kept descriptive only — no post-hoc re-read.
- 3 (τ pair {1e-6, 3e-7}, cap 9000 at 3e-7): admission at τ = 1e-6 is very likely: at k = 500 its baseline was ê(0, 1e-6) = 0.00084 (solve.log L=0 leg). Iterations at k = 500, τ = 1e-6: 2324 (L0), 2508 (L5), 2530 (L10), 2693 (L30); ×√(10/3) ≈ 1.83 → ≈ 4250–4930 at 3e-7, inside 9000. Cap 5000 at 1e-6 has ≈ 1.9× margin.
- 5 (Decision outcomes vs DERIV rev 1.10): consistent; "unresolved at both → MISS-ROUTED" is the right end.

Findings (all WORDING, non-blocking):
- W14 (class rule at this τ pair): with ρ_τ = 0.3, κρ_τ = 0.9 > 0.8, so the rule reads only (b) or "range-dominated". A near-null tail like k = 500's gives q between ρ_τ and 1 (≈ 0.4–0.7 expected), which this rule labels "range-dominated" — a mislabel. Nothing reads the class (L31 says so), so: print raw q per L and the note "class not interpretable at this τ pair (κρ_τ > 0.8)" instead of a class name.
- W15 (side near 0.2): d's residual 0.05 biases ê low by ≈ 0.008–0.016 (round 4 toy, W12). A reading in [0.184, 0.2) is "below" by the rule but could be above. Inside the stated ±0.05 precision (L12), so not decision-changing; label such a reading "below, within d's bias of 0.2".
- Item 9′ flag (self-dependence): the admission baseline ê(0,τ) and ê(L,τ) share d and ḡ — BY DESIGN (stated: d is the L = 0 undamped solve, L30), and admission only withholds. Note only.

R-H0a: PARTLY_ANSWERED — E11 gives the valuation and E9/E11 the mechanism; ê(L) at k = 400 is not decided.
Prediction (theory admin; facts-based where noted, k = 500 descriptive values as basis, 1 seed, preliminary):
- ê(0, 1e-6) ≤ 0.05 (τ = 1e-6 admitted): 92%. ê(0, 3e-7) ≤ 0.05: 94%.
- L = 5 side "below 0.2" counted: 65%; "above": 15%; unresolved: 20%.
- L = 10 side "above 0.2" counted: 70%; "below": 10%; unresolved: 20%.
- L = 30 ê(30, 1e-6) > 0.5: 80%.
- All τ = 1e-6 legs stop at tol within 5000: 92%; all 3e-7 legs within 9000: 85%.
- Class line reads "range-dominated" at every L (W14 mislabel): 80%.
- Wall: t6 ≈ 36–42 min (4 legs ≈ 7–8 min + 2 re-reads ≈ 4 min + replay); t3 ≈ 38–45 min. Both under 60.
- Decision outcome: both L resolved 55%; one L 30%; neither 15%.

Row: R-H00 PASS (decision named, ±0.05, effort small with reason, end states stated) — R-H1 PASS (ê(L) E11's object; u_L(τ) labelled stand-in) — R-H1b PASS as planned (code_r17 named; trace owed after cam) — R-H2 PASS — R-H2a PASS (W15 inside precision) — R-H3 PASS (τ, caps, projection depth parameters) — R-H6 PASS (0.2, κ, 0.05 disclosed conventions; decision conditional on 0.2 stated) — R-H7 PASS (answers the open WHY-OPEN; nothing reads an open miss) — R-H8 PASS (numeric predictions above; cost in min and flops) — R-H11 PASS (1 seed, 1 state, preliminary) — R-H14 PASS (new state, new rule).
R-H0a: PARTLY_ANSWERED
SIGN gate=P7i2 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=1b276ac94b72b0848569c2635efb4a59 items=R-H0a
ROW: PASS
SIGN gate=P7i2 role=theory rule=ROW verdict=PASS by=theory_admin:tm5 contract_md5=1b276ac94b72b0848569c2635efb4a59 items=R-H0p,R-H00,R-H1,R-H2a,R-H6,R-H7,R-H8

## Round 7 — P7i2 rev 1.6 delta (theory_admin:tm5 fork, 2026-11-30)
RULES_AT: 6c6bc7d HEAD: 153cde4 FRAME_DIFF: read (CHARTER appendix: GPU-node rule, one theory admin, self-dependent estimates flag-then-judge db934d0; none changes this row).
Contract: active/inbox/2026-11-30_2026_active-admin_P7i2-lag-convergence-why-rev1.6.md, md5 1d406bffaf0277cbcfacda92f5910b1e (verified); AUTHOR active_admin:am4-proposer — tm5 may sign. Diff vs rev 1.5 (1b276ac9) read in full.
R-H0p (whole revision): PASS. ê(L) is E11's order-1 object (R dropped, kernel at θ_k a truncation), read at one state, 1 seed, labelled preliminary (L4, L9); 0.2 is now a printed label that nothing reads (L12) — no threshold presented as theory; nothing multi-step (§8 L191).
CHANGE 1 (STRUCTURAL, the only one):
- (a) R-H00 PASS. The result feeds DERIV's refresh L through E11 values with an interval, as a labelled interim "ê(L) ± interval at k = 400 (1 seed, 1 state, preliminary)" (L9); DERIV rev 1.10 L69 already values lags by E11 and holds ê(L)'s size [open] "until P7i2 is run and scored (R-H7)" — consistent. Precision: an ê error of ±0.05 moves −Φ₁ = D₁·(1 − ê)-type terms by ≤ 0.05·D₁, i.e. ≤ 5% of the order-1 decrease, inside DERIV's 15% (DERIV rev 1.10 L12). The unresolved-at-both MISS-ROUTED with revive trigger is pre-written (L11) — routing complete.
- (b) The interval: rev 1.6 defines it as max(±0.05, spread to the other admitted, resolved legs at that L) (L16). Its components are solver/readout bounds — d's stop-residual bias ≤ 0.016 (W2/W12, E11 item 4) and the tolerance |Δê| ≤ 0.01 (detector) — plus the τ-leg spread; it is NOT a sampling interval (1 state, 1 seed: no seed-to-seed or state-to-state spread is in it). WORDING W16: label it "numerical/readout interval, not a sampling interval; seed and state variation not included".
- (c) Citation check: "DERIV values lags by E11 (tm5's ruling)" — fair: my R-H0a in this note (L23) said DERIV should value a lagged operator by E11's ê(L) with no extra term and not wait on f_L. What is DERIV's, not mine: the per-flop use of ê(L) through PERFLOP Prop. 1.3 (O = D₁(1 − cos²_G)) and the refresh-L accounting (DERIV rev 1.10 L69–71). WORDING W17: cite it as "E11 valuation per tm5's P7i2 R-H0a; per-flop use per DERIV rev 1.10 / PERFLOP Prop. 1.3".
- W14, W15 applied (L13, L33): confirmed.
Independence flag (item 9′): admission baseline and ê(L) share d and ḡ — by design, stated (L15), admission only withholds. Note only.
Prediction (replaces my round-6 side-of-0.2 rows; 1 seed, 1 state, CE, preliminary; basis: k = 500 τ = 1e-6 readings 0.125/0.555/0.930 and baseline 0.00084, not theory):
- Admission: τ = 1e-6 admitted 92%; τ = 3e-7 admitted 94%.
- ê(5) at τ = 1e-6: point 0.14, range 0.08–0.22 (75%).
- ê(10) at τ = 1e-6: point 0.52, range 0.38–0.66 (70%).
- ê(30) at τ = 1e-6: > 0.8 (80%).
- Resolved (admitted, unclipped, half-width ≤ 0.05): L = 5 75%, L = 10 70%; both 55%, one 30%, neither 15%.
- Legs converge within caps: τ = 1e-6 92%, τ = 3e-7 85%. Wall: t6 36–42 min, t3 38–45 min.
Findings: none STRUCTURAL; W16, W17 WORDING (non-blocking).
DECISION: what DERIV's refresh L (DERIV rev 1.10 S1/S3, held [open]) uses as the size of a lagged operator estimator's loss ê(L) and its interval, read at one new state under a rule fixed before its data.
QUOTE: bs_optimizer/theory/ESTIMATORS.md | (CHARTER line 393): with u = u_L = −G_{k−L}⁺ḡ "[stand-in: kernel lag L]" and G = G_k, ê(L) = 1 − cos²_{G_k}(u_L, d)
R-H0a: PARTLY_ANSWERED
SIGN gate=P7i2 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=1d406bffaf0277cbcfacda92f5910b1e items=R-H0a
ROW: PASS
SIGN gate=P7i2 role=theory rule=ROW verdict=PASS by=theory_admin:tm5 contract_md5=1d406bffaf0277cbcfacda92f5910b1e items=R-H0p,R-H00,R-H1,R-H2a,R-H6,R-H7,R-H8

## Gate rev7 format (tm5, 2026-11-30): top-level SCORED line and current DECISION
Top-level label for the run scored item by item above (sub-lines p7i2_solve_k500_f0 … _side); the decision item (_side) missed, all other items held. Rev 1.7 (76289b27…) was CARRIED for theory by am4 as wording (my W16/W17 applied); no delta from me is owed. DECISION copied verbatim from P7i2_active.md L174 (rev 1.7):
SCORED: p7i2_solve_k500 | the run's decision item: side of 0.2 decided at L = 5, 10 (contract rev 1.4 precision L10), plus the item predictions in round 5 | side unresolved at L = 5/10/30 (L35 rule; every τ=1e-4 leg excluded by W12, ê(0,1e-4) 0.305); f0, fgrows, ehat_L10, sameside10, proj, cost held (sub-lines) | missed | decision item _side unresolved; other items held, see the p7i2_solve_k500_* sub-lines; routed by MISS-ROUTED p7i2_solve_k500_side
DECISION: what DERIV's refresh L (DERIV rev 1.10 S1/S3, held [open]) uses as the size of a lagged operator estimator's loss ê(L), with its τ-spread (not an error bound) and d's bias stated separately, read at one new state under a rule fixed before its data.

## Miss triage (owner PS12 rule) — theory_admin:tm5 (fork), 2026-11-30
The top-level label p7i2_solve_k500 (L423) had no routing line of its own; its decision item p7i2_solve_k500_side is routed at L355–356 (rule fix + a second state). The top-level label points at that route.
WHY-OPEN: p7i2_solve_k500 | P7i2 rev 1.7 (active/inbox/2026-11-30_2024_active-admin_P7i2-lag-convergence-why-rev1.7.md) | as p7i2_solve_k500_side (L356): the two-τ rule plus W12 made the side undecidable when ê(0,1e-4) > 0.05; rev 1.5–1.7 pre-register τ=1e-6 primary and add k=400
TEST: p7i2_solve_k500 | P7i2 rev 1.7's k=400 run: ê(L) at L=5/10/30 with its readout interval, legs admitted only if ê(0,τ) ≤ 0.05 (k=500 not re-read)

## Routing fix (DEBTROUTE format) — theory_admin:tm5 (fork), 2026-11-30
L428–L429 used the two-line form. R-H2b stands as at L351–L356 (readout/rule cause, not a theory gap). One-line form, TEST = the P7i2 rev 1.7 contract that runs the k=400 read:
WHY-OPEN: p7i2_solve_k500 | readout rule: the two-τ agreement rule plus W12 made the side undecidable when ê(0,1e-4) > 0.05 (τ=1e-4 measures damping at this state) | TEST: bs_optimizer/active/inbox/2026-11-30_2024_active-admin_P7i2-lag-convergence-why-rev1.7.md

## R-H1b trace of code_r17 (installed 6699a9e) — theory_admin:tm5 (expert fork), 2026-12-01
RULES_AT: 66e622a HEAD: 129d33c FRAME_DIFF: read (lean administrators/experts, commit_own, routing rule L51; none changes this trace)
Installed md5s verified at HEAD: bench/p7i2.py ac5c5f836b2ae075dc02d095fe2aea3b, bench/run_p7i2.sh 1cdfdcd487b53b4e8209fd9e6cb41c3f (= CODE PASS, P7i2_code.md code_r17 section); p7i2_cg.py 5fc66628 unchanged. Contract rev 1.7 (76289b27), theory row carried (P7i2_active.md L185, roles=theory). Owed since L390 ("trace owed after cam").
Trace, contract quantity -> code line -> theory statement:
- ḡ (Method 1: item 2's m-K at k = 400, K = 1): p7i2.py L227-L229 (mean of SOAP's batch gradients `batches` at θ_k), checked against item 2's |P(IK)| at L232-L239 and the replay target L_D = 2.6399560149 at L216-L222 (REPLAY MISMATCH stops). Agrees.
- G_k, G_{k-L} on set D (seed 31001): L243 Gk = Av(th, xD, "G"); L310 GL = Av(thL, xD, "G"), thL = snaps[k-L] (L307). The CE GN stand-in on D, as DESIGN §3 / E11 setting. Agrees.
- ḡ_L (E9 projection, 6 rounds): L246 gb0 = proj_k(gbar); L308-L309 gp = make_project(thL)(gbar). E9's range condition for each solve's own G; 20/50-round depths only a record (L319-L333). Agrees.
- δ = τ·λ_max(G_{k-L}): L314 power_lmax (30 iterations; Rayleigh quotient, a lower bound converging to λ_max, p7i2_cg L82-L95), L347 delta = tau*lam. A truncation parameter as labelled (LAB L104-L106). Agrees.
- u_L(δ) = −(G_{k-L} + δI)^{-1} ḡ_L: L350 cg_damped (p7i2_cg L26-L71: CG on (G + δI)u = −b, stop at recursive relative residual ≤ tol = 1e-4, cap 5000/9000, timeout = lane limit). Stand-in, CHARTER L393 label (L104). Agrees.
- d (L = 0 undamped solve to residual 0.05, cap 2000): L48 YCGTOL/YCGMAX = 0.05/2000, L250-L252 cg_r5(th, xD, gb0) on G_k and gb0, Φ₁(d) = Phi1_own under that solve's own G and b (a1late L1262-L1302). E11 item 4's inexact reference u₀. Saved with md5 (L256-L259); t3 loads it only if the md5 matches (L282-L283, L294). Agrees.
- ê(L, τ) (E11, ê = 1 − cos²_{G_k}(u_L, d) read as [Φ₁(η*u) − Φ₁(d)]/(−Φ₁(d))): L342-L343 → a1late.ehat_of L1348-L1362: η* = −gb0·u/uᵀG_k u (O4), Φ₁(η*u) with gb0 and G_k, ê = (Φ₁(η*u) − Φ₁(d))/(−Φ₁(d)); (H3) uᵀG_k u > 0 checked, None otherwise. This is E11's ê_c against the inexact reference d, so ê ≤ the true value (E11 item 4); the code prints that bias separately (L116-L117, L554) as the contract's Method 3 asks. Scale- and sign-invariant in u, so CG's sign convention does not enter. Agrees.
- Admission (L18: ê(0, τ) ≤ 0.05): reading_rule L494-L512, ADMIT_E0 = 0.05 (L79); also withholds when d did not converge, the L = 0 solve is not a tol stop, or (τ = 1e-6) the L = 0 detector did not pass — the contract's own L19 resolution rule applied to the baseline leg; can only withhold. Agrees.
- Resolution (L19) and the convergence detector (Method 2: tol/10, cap 6500, |Δê| ≤ 0.01 at L = 0, 10; L = 5 on its tol stop, W11): L405-L427 (resumes the saved CG state, so cap 6500 counts total iterations), L515-L529. Timeout legs unresolved (L355-L356, L437-L439). Agrees.
- τ-spread (not an error bound) = max(0.05, spread to the other admitted resolved leg): L530-L536; labelled L543, L549. d's bias, CG tolerance 0.01 and LAB_READOUT printed on their own lines (L544-L545, L554-L555). = "What DERIV receives" (L13). Agrees.
- 0.2 as a label only, [0.184, 0.2) label (L12, W15): L470-L475; nothing reads it. Agrees.
- raw q = f_δ(3e-7)/f_δ(1e-6) with "class not interpretable at this tau pair" (Method 4, W14): L537-L541, L553; f_δ = ‖δu‖/‖ḡ_L‖ (p7i2_cg L98-L100); no class name. Agrees.
- Outcomes (L9-L11): L556-L567 (t3 only). Agrees in content; the MISS-ROUTED text is abbreviated with "…" inside a READING OUTCOME line (cam's should S-R1) — the theory admin writes the real column-0 line at scoring, so nothing decision-bearing depends on it. WORDING.
- Non-finite → INVESTIGATE exit 8, never rewritten (L158-L162, L176). Agrees.
Records, not decision-bearing: r(L) on F via P.corner (L383-L393), the guide bound (L362-L364), NULLSHIFT f_δ at 20/50 rounds read only under C-T2's bound (L365-L381).
Independence flag (item 9′): the admission baseline ê(0, τ) and every ê(L) share d and ḡ, and t3 uses t6's d — stated in the contract (L18) and labelled; admission only withholds. By design: note only. G and all solves on set D; no scoring set enters ê.
WORDING (non-blocking): resolved_solve keys on the recursive-residual tol stop (L354); a true residual above tol is flagged in RES flags (L357-L358) but the leg still counts. At tol = 1e-4 against a ±0.05 precision this cannot move a reading; the scorer reads the flag line.
Verdict: R-H1b trace PASS for code_r17 — every quantity the contract's reading names is computed as the theory statement it stands for, with the stand-ins and truncations labelled; no mismatch, no must. No theory re-sign is required: the theory row carries on rev 1.7 (CARRIED roles=theory, P7i2_active.md L185) and the gate at 129d33c raises no theory-role refusal.
Gate (read-only, 129d33c): --task-start REFUSED (active R-H00 runs= mismatch); run check for p7i2_solve_k500 REFUSED: USES changed since the code SIGN's tree 1d8de9de, active R-H00 runs= mismatch, code SIGN on contract 76185804 (now 76289b27). All three clear with the active administrator's rev 1.7 RUN lines (t6/t3) and re-sign, then cam's code re-sign at tree 1470fd31.

## Scoring of p7i2_smoke_cpu (theory_admin:tm5, fork, 2026-12-01)
Pass rule (contract rev 1.7, 76289b27, L46: "the wrapper end to end at smoke sizes, W7SMOKE=1"; RUN NOTE in P7i2_active.md under the rev 1.7 RUN lines, YSMOKE item): o6 ends "P7I2 SMOKE OK (t6)" and o3 ends "P7I2 SMOKE OK (t3)"; both provenance files list the installed code_r17 md5s; results.log shows R1-R5 refusals exit 3 with no residue, N1/N2 exit 0, F1 exit 8, READING TESTS OK.
Measured ($SCRATCH/hn_logs/held/P7i2/smoke_r17b/):
- o6/provenance.txt L101 "P7I2 SMOKE OK (t6)", L100 PROVENANCE UNCHANGED; o3/provenance.txt L102 "P7I2 SMOKE OK (t3)", L101 PROVENANCE UNCHANGED; o3 L49 read t6's d at its recorded md5 2a4cbb87 OK.
- Code: o6 and o3 provenance L8-L13 list run_p7i2.sh 1cdfdcd4, wrap_common.sh 7cf5f346, p7i2.py ac5c5f83, p7i2_cg.py 5fc66628, p7i2_logtable.py 517b10b2, p7i2_unit.py dff71cd0, scope clean, git d31dadb in a shared clone; each equals md5sum of bench/ at HEAD f65d4a8 (checked this fork), i.e. installed code_r17. Contract 76289b27 (L29, CONTRACT OK L41/L42), PINS OK.
- Wrapper tests, results.log L1-L16: R1-R5 rc=3 (R1-R4 residue none; R5's "x" is the pre-existing file that makes OUT non-empty, the condition tested); N1 rc=0 "P7I2 SMOKE OK (t6)"; N2 rc=0 "P7I2 SMOKE OK (t3)"; F1 rc=8 "INVESTIGATE: p7i2.py exit 8 (non-finite values; never rewritten)"; stop-word scans of both provenance files 0 hits; T1 "READING TESTS OK (0 failed)".
- Host: login05, CUDA_VISIBLE_DEVICES= , GATE unset, YDEV=cpu (o6 L1, L3; o3 L1, L3): CPU, outside the gate, as L46 says.
SCORED: p7i2_smoke_cpu | pass rule: o6 "P7I2 SMOKE OK (t6)", o3 "P7I2 SMOKE OK (t3)", code_r17 md5s in both provenance files, R1-R5 rc 3 / N1-N2 rc 0 / F1 rc 8 / READING TESTS OK (contract rev 1.7 L46; P7i2_active.md RUN NOTE) | o6 provenance L101, o3 L102 SMOKE OK; md5s = installed (L8-L13); results.log L1-L16 as required; PROVENANCE UNCHANGED both | held | the wrapper and the code_r17 path run end to end at smoke sizes as the RUN lines require
What it does and does not show: a CPU mechanics check at smoke sizes (Y7K=40, YN=32, Y7CAP=400, taus 1e-3/3e-4, not the contract's 1e-6/3e-7). It shows the gated commands' wrapper paths, refusals, the non-finite stop, the t6→t3 hand-off and the reading rules run. It is not a measurement: no ê(L), f_δ, side of 0.2 or cost is read from it, and its printed READING OUTCOME (o3 L63, "unresolved", with a suggested MISS-ROUTED) is smoke output, not a result of p7i2_solve_k400_side. Smoke-only flags (o6 L64): k=40 not in item 2's results; "CPU: P(m) vs d_SOAP rel 0.00274 > 1e-3 at call 41 (GPU aborts here)" — on the GPU run this replay check stops the run, so it is a pre-run check of the real label, not a smoke miss; d not converged at smoke sizes, so every ê is unresolved by construction.
Nothing missed; no routing owed. The RUN NOTICE for p7i2_solve_k400_t6 / _t3 is not held by theory scoring; it still needs knowledge's RUNS row for p7i2_smoke_cpu and the items the RUN NOTE lists (cam's CODE re-sign at the installed tree, tm5's R-H1b trace of code_r17).

## Smoke line: P(m) vs d_SOAP at call 41 — theory_admin:tm5 (expert fork theory2), 2026-12-01
RULES_AT: 66e622a HEAD: 94ecc78 FRAME_DIFF: read (CHARTER 2026-12-01 owner rulings ca437b7; none bears on this check)
Question (knowledge's flag): the smoke legs print "CPU: P(m) vs d_SOAP rel 0.00274 (t6) / 0.00309 (t3) > 1e-3 at call 41 (GPU aborts here, as a1s3_split.py)" ($SCRATCH/hn_logs/held/P7i2/smoke_r17b/t6.log L28, t3.log). Does the GPU run abort there?
- The check: bench/a1late.py (md5 479e1284…, imported by p7i2.py ac5c5f83 L51) soap_call L513–L527, called once per run at p7i2.py L203 with k = K (Y7K, p7i2.py L66: 400 on the gated legs, 40 in the smoke). d_SOAP = θ_{K+1} − θ_K from the replayed float32 SOAP loop (a1late.py L401ff, L517); "step" = SOAP's update rebuilt from its own state (checked at rel 1e-4, abort on both devices); P(m) = SOAP's preconditioner applied in float64 to the bias-corrected first moment, with Q cast to float64 (a1late.py L505–L509). They agree only up to Q's float32 non-orthogonality, amplified by 1/(√v + ε) (code comment L525). On cuda rt > 1e-3 is an ABORT (SystemExit, exit 1, L523–L524); on CPU it is only a flag (L525–L526). Same check as a1s3_split.py L253–L258.
- What makes the smoke differ: not the smoke sizes YN/YNF/Y7CAP/taus (the check runs before any set is drawn and depends only on the SOAP replay to K; GPU runs at N = 64 and N = 1024 print the same rel, below). It is CPU float32 eigh/QR in SOAP's basis refresh, and possibly the early state K = 40: identical CPU smokes at K = 40 print 0.0027–0.0037 across reruns (smoke_cpu_r14 0.003459, smoke_wrapper_r15 0.003282, smoke_r16 0.003518, smoke_r17 o3/o6/onan 0.003667/0.003162/0.003585, smoke_r17b o3/o6/onan 0.003088/0.002744/0.00317; each out/results.json soap_call), i.e. run-to-run CPU rounding noise, not a disagreement between the code's preconditioner and SOAP's step (the step rel is 2e-6 in every one of them).
- Full-size GPU evidence for the same state: the gated GPU run P7r5 item 2 (dev=cuda, $SCRATCH/hn_logs/bso_P7r5_item2/item2.log L3), same a1late soap_call on the same CE seed-5 trajectory, printed P(m) rel 0.000305 at k = 400 (out/results.json soap_call; step rel 7e-6); also 0.000304/0.00031/0.000317 at k = 150/500/550 (bso_P7_item2/out/results.json) and 0.000304/0.00031 in A1 stage 3 (bso_A1s3_r1/s500.log L12). GPU smokes at N = 64 print the same values (bso_P7_item2_smoke). Margin at k = 400: 3.3× below 1e-3.
- Calls reached: each GPU leg replays calls 1..400 and runs the check once, at call 401 (p7i2.py L198–L203); there is no check at call 41 on the GPU legs.
Decision: the RUN NOTICE for p7i2_solve_k400_t6 / _t3 may go. The 0.0027–0.0031 is a CPU (smoke-state) effect; the GPU check at call 401 has passed at 3.05e-4 on the same state. No code item and no contract line are needed: an abort here would be the code's existing ABORT (exit 1), and the run plan's stop on a non-zero exit already covers it.
PREDICT: p7i2_solve_k400_t6 | soap_call P(m)_vs_d_SOAP_rel | 2.5e-4..3.6e-4
Prediction: the check passes on both legs (99%), with rel = 3.05e-4 to 3 digits if the replay is bitwise as in P7r5 item 2 (90%).

# P7i2: theory audit of the 2026-12-14 contract (dispatcher fork of the theory expert, job 20261214-022702_P7i2_audit_fb56, HEAD f0458da)
Contract: bs_optimizer/active/inbox/2026-12-14_P7i2.md, contract_md5 c05bfb437d1fe98536ce62d2a5d1f0bf (md5sum checked). Scored on the whole contract. No signature line: the verdict goes in the job's record.

## RULINGS (verbatim, best_step/BEST_STEP.md)
- L21 (§1): "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: δ = τ·λ_max and the projection rounds are labelled truncations of a stand-in solve.
- L22: the kernel is the one at the end of the step. u_L is a labelled lagged-kernel stand-in; nothing is called the best step.
- L191 (§8): "Anything about more than one step or about the final loss." Not touched.

DECISION: what DERIV's refresh L (DERIV rev 1.10 S1/S3, held [open]) uses as the size of a lagged operator estimator's loss ê(L), with its τ-spread (not an error bound) and d's bias stated separately, read at one new state under a rule fixed before its data.
(The line above is the active note's last DECISION; the contract's own decision line now names THEORY.md §5.14(e)'s lag row, the next operator-class candidate and P7's hold.)

VERDICT: PASS (no must finding; three non-blocking notes)

QUOTE: bs_optimizer/active/inbox/2026-12-14_P7i2.md | No second CG solve: with z_r = ḡ_6 − ḡ_r in null(G_{k−L}), u_r = u_6 + z_r/δ
QUOTE: bs_optimizer/theory/THEORY.md | (full information), which over- or under-states it by the change in the noise terms.

## Checks
- Identity (contract Method 2). −(G+δI)⁻¹ḡ_r = −(G+δI)⁻¹ḡ_6 + (G+δI)⁻¹z_r, and Gz_r = 0 gives (G+δI)⁻¹z_r = z_r/δ [exact]. u_6 + z_r/δ has, as a solve for ḡ_r, the residual of u_6 plus Gz_r/δ, for any z_r [exact]. So b_r ≤ 1e-4 keeps u_r a solve at about twice the CG tolerance; no null assumption is left unchecked.
- Guard is passable. b_r is the quantity the k = 500 run printed as the null-shift bound: at most 1.35e-9 at r = 20, 50, τ = 1e-6 ($SCRATCH/hn_logs/bso_P7i2/solve_k500/solve.log; 1 seed, one state, preliminary). The global-scale direction in nl_null is null only up to ε_LN; b_r measures that too.
- Limit. The converged iteration removes only elements of the constraint span and ends orthogonal to it, so a converged ḡ_r is the orthogonal projection although nl_null is not one projector. Convergence itself is read, not proved (E9R has not run).
- Rounds (R-H2a). From the same log, one more round at 50 changes ḡ by 1.5e-5 to 6.5e-5 against a 20-to-50 change of 7e-4 to 3e-3: a single-rate reading gives about 0.975 per round, so 200 rounds leaves about 1% of the 6-round leftover [estimate from one state, one rate assumed]. The |ê_200 − ê_50| ≤ 0.01 detector is then adequate for ±0.05. Contract states the truncation.
- Admission. The L = 0 condition on the 6 → 50 change of ḡ (measured 2.8e-12 at k = 500) is what lets every ê_r keep ḡ_6 at θ_k in Φ₁.
- d's bias direction: Theorem 2.5(3) [exact]; its size is from a toy, printed separately.

## R rows
R-H0p PASS (first, whole contract): ê is E11 / Theorem 2.5 on a labelled stand-in; no theory object is a design choice; 0.2 decides nothing; no optimizer is a bar.
R-H0a PARTLY_ANSWERED, as the contract states: THEORY.md §2.5 gives the valuation and no size. R-H00 PASS: the lag row of §5.14(e) changes with the outcome; ±0.05; medium with reason (note 1).
R-H1 PASS: ḡ, G_{k−L}, u_L(δ), d, ê, b_r named; stand-ins and truncations labelled. R-H1b: trace owed after the code round (ladder, guard, which ḡ enters η* and Φ₁).
R-H2 N/A. R-H2a PASS. R-H2b PASS (the k = 500 runs are scored). R-H3 PASS: τ, tol, caps, rounds. R-H6 PASS: constants disclosed. R-H7 PASS: the open DF5 why is the one this run answers. R-H8 PASS (below). R-H11 PASS: 1 seed, 1 state, preliminary. R-H14 PASS: new finding (6-round leftover divided by δ) and a launcher that no longer starts.

## Theory prediction (before the run; facts-based, the theory gives no size or sign for ê_200 − ê_6)
- b_r ≤ 1e-4 at every run leg: 97%. ê(0, 1e-6) ≤ 0.05: 92%.
- |ê_200 − ê_50| ≤ 0.01: L = 5 80%, L = 10 75%.
- |ê_200 − ê_6| ≤ 0.05: L = 5 85%, L = 10 70%.
- ê_200(5) in [0.08, 0.22]: 70%. ê_200(10) in [0.35, 0.66]: 65%.
- Both L resolved: 55%; one: 25%; neither: 20%.

## Non-blocking notes
1. No value of ê maps to "may reuse" or "may not". ê is the full-information order-1 loss of the full Gauss–Newton solve; reuse in a candidate is decided by the noisy Δ* (Proposition 5.11, THEORY.md L514). At scoring the §5.14(e) row carries ê as a lag loss with that label and its value per flop stays open.
2. Method / reading rule: say that the admission ê(0, τ) is ê_200, that η* and Φ₁ in every ê_r use ḡ_6 at θ_k, that the other τ leg enters the τ-spread only if it is also projection-admitted, and give the number behind "z_r is negligible" (the installed code has 1e-9).
3. The pre-written MISS-ROUTED line overstates: k = 500 was unresolved by the τ = 1e-4 admission rule, not by the solve (its τ = 1e-6 legs converged), so one more unresolved run does not show that the cut solve cannot place ê(L). The scorer takes the cause from the printed reason (cap, lane cut, guard, detector, admission) under R-H2b.

## Scoring: p7i2_solve_k400_t6 (dispatcher fork of the theory expert, job 20261214-035322_P7i2_score_judgement_6712, HEAD cd69db8)
Read: $SCRATCH/hn_logs/bso_P7i2/solve_k400_t6/{solve.log, provenance.txt, out/results.json}; node/p7i2_solve_k400_t6.log. 1 seed, 1 state (k = 400), CE, preliminary.
Run: p7i2.py exit 0, complete, flags none, REPLAY OK, GBAR OK. The wrapper ended exit 5, PROVENANCE CHANGED (4 bench commits during the run), so the passmark "P7I2 OK (t6)" was not printed; `git diff 8524404 3d5dd19` over the ten imported bench modules and the two shell files is empty, so the values are of the code that was launched. The readings are scored.

SCORED: p7i2_solve_k400_t6_E5 | ê(5) in [0.08, 0.22] | none: not projection-admitted (|ê_200 − ê_50| = 0.0954 > 0.01); unadmitted ê_200 = 0.327 (solve.log L195, L126) | missed | decision quantity not delivered
SCORED: p7i2_solve_k400_t6_E10 | ê(10) in [0.35, 0.66] | none: |ê_200 − ê_50| = 0.0594; unadmitted ê_200 = 0.734 (L197, L92) | missed | decision quantity not delivered
SCORED: p7i2_solve_k400_t6_DPROJ5 | |ê_200 − ê_6| at L = 5 in [0, 0.05] (mine: 85%) | 0.3609 (L196) | missed | ê_6, ê_20, ê_50, ê_200 = 0.688, 0.556, 0.422, 0.327
SCORED: p7i2_solve_k400_t6_DPROJ10 | |ê_200 − ê_6| at L = 10 in [0, 0.05] (mine: 70%) | 0.1532 (L198) | missed | 0.887, 0.843, 0.793, 0.734
SCORED: p7i2_solve_k400_t6_proj | |ê_200 − ê_50| ≤ 0.01 at L = 5, 10 (proposer 60%, mine 80% / 75%) | 0.0954, 0.0594 (L186, L189) | missed | rounds not converged
SCORED: p7i2_solve_k400_t6_soap_call | P(m) vs d_SOAP rel in [2.5e-4, 3.6e-4] | 3.0456e-4 (out/results.json L129) | held | as at P7r5 item 2
SCORED: p7i2_solve_k400_t6 | the run's decision item: ê(L) resolved at L = 5, 10 to ±0.05 | unresolved at L = 5, 10, 30 (L186-L192; τ = 1e-6 admitted, ê(0) = −0.0009; every leg a tol stop, detector passed) | missed | unresolved by the projection admission rule, not by the solve. Both-unresolved had 25% (proposer), 20% (mine). b_r ≤ 1e-4 (largest 2.4e-9) and ê(0) ≤ 0.05 held.

Cause (estimator). z_r = ḡ_6 − ḡ_r lies in null(G_{k−L}), not in general in null(G_k). So u_r − u_6 = z_r/δ [exact] carries G_k energy at L > 0, divided by δ = 1e-6·λ_max: at L = 5, |z_200|/|ḡ_6| = 0.0039, |z_200/δ| about 1.4e3 against |d| = 2.1e3. At L = 0, z_r is in null(G_k) and ê is the same at r = 6 to 200 (L53-L55), as this requires. My audit's "200 rounds leaves about 1%" (one rate, from ḡ's change at k = 500) and the f_δ reading of 5-19% did not see this amplification. ê_r fell at every rung; no limit and no bound is claimed from that.
Consequences. (1) The pre-written MISS-ROUTED (contract Outcomes) is conditioned on a converged projection and on both τ; neither holds, so it does not apply. (2) t3 cannot resolve ê(L): resolution needs the τ = 1e-6 leg admitted. (3) DF5's k = 500 values (ê = 0.125 / 0.555 / 0.930) are 6-round values; at k = 400 the 6-round value exceeds the 200-round one by 0.36 at L = 5, so they are not to be read as ê(L). (4) No THEORY.md statement is contradicted; §2.5 and §2.8 are as written, and the lag row of §5.14(e) stays open.
MISS-ROUTED: p7i2_solve_k400_t6 | one task from this score's record: ê(L) with a direct orthogonal projection onto range(G_{k−L}) in place of alternating rounds (saved u_6, ḡ_6, ḡ_200 per leg), before any further lag run

# P7i2: theory audit of the closing revision (dispatcher fork of the theory expert, job 20261214-050422_P7i2_audit_ae4f, HEAD 2100031)
Contract: bs_optimizer/active/inbox/2026-12-14_P7i2.md, contract_md5 3dfcbaa937eabfc0fa1ad187d702808d (md5sum checked). Scored on the whole contract. No signature line: the verdict goes in the job's record.

## RULINGS (verbatim, best_step/BEST_STEP.md)
- L21 (§1): "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: δ = τ·λ_max and the projection rounds are labelled truncations of a stand-in solve.
- L22: the kernel is the one at the end of the step. u_L is a labelled lagged-kernel stand-in; nothing is called the best step.
- L191 (§8): "Anything about more than one step or about the final loss." Not touched.

DECISION: from this task THEORY.md §5.14(e)'s row "value of an operator lag L" stays [open]; the ê(L) reading passes to P7i2.m1.

VERDICT: PASS (no must finding; three non-blocking notes)

QUOTE: bs_optimizer/active/inbox/2026-12-14_P7i2.md | 200-round values are neither limits nor bounds.
QUOTE: bs_optimizer/theory/THEORY.md | | value of an operator lag $L$ | open |

## Checks
- R-H1b (ladder and guard, the trace owed since the contract audit). bench/p7i2.py at 85244040, unchanged at HEAD (git diff empty). u_r = u_6 + (ḡ_6 − ḡ_r)/δ (L142-L144): (G+δ)u_r = −ḡ_r + r_6 + Gz_r/δ [exact]. b_r = ‖Gz_r‖/(δ‖ḡ_r‖), valid if b_r ≤ 1e-4 or z_r negligible (L147-L151). Projection admission |ê_200 − ê_50| ≤ 0.01 with both valid (L154-L156). η* and Φ₁ use ḡ_6 at θ_k (L19 header; a1late.ehat_of L1348-L1358). Agrees with Method 2-4 and the reading rule. PASS.
- Result section. The ê ladders and the differences 0.095, 0.059 equal DF72's table. Unresolved at L = 5, 10, 30 follows from the pre-registered admission rule. git log 85244040..3d5dd19 -- bench lists exactly the four named commits; their net diff touches d4_gain_split.py, d4_onestep.py, e9ru1_mem.py, none in WC_FILES (run_p7i2.sh L40).
- Not rerunning: the same method with the same rounds reproduces an unadmitted ladder, and τ = 3e-7 cannot admit the τ = 1e-6 leg. The cause (z_r in null(G_{k−L}), not in null(G_k), divided by δ) is as scored above; P7i2.m1 is the one routed task.
- THEORY.md cites L173 and L765 point at the §2.5 sentence and the §5.14(e) lag row.

## R rows
R-H0p PASS: no theory object is a design choice; unadmitted values are read as neither limits nor bounds; the lag avenue is not closed. R-H0a PARTLY_ANSWERED as stated. R-H00 PASS (no run, small; the row stays [open]). R-H1, R-H1b PASS. R-H2 N/A. R-H2a PASS: the saved legs show the rounds do not meet the precision and m1 takes the direct projector. R-H2b PASS: scored (p7i2_solve_k400_t6), cause ruled as estimator. R-H3 PASS. R-H6 PASS: L = 10 is an interim fallback, labelled not derived. R-H7 PASS. R-H8 N/A (no run). R-H11 PASS: 1 seed, 1 state, preliminary. R-H14 PASS.

## Non-blocking notes
1. Decision, "and so whether the next operator-class candidate may reuse an operator": no value of ê decides reuse (noisy δΔ*, Proposition 5.11), as P7i2.m1 says. Nothing is decided from this task.
2. The "Why question" paragraph still reads as of rev 1.7 ("never ran", "no longer starts"); the header and Result give the present state.
3. P7's revive condition fires on DONE without an ê(L); the contract says so, and P7 keeps L = 10 labelled not derived.
