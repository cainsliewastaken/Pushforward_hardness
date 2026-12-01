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
