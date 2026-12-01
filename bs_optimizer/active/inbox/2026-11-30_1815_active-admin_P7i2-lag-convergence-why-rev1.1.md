# P7i2-why (rev 1.1): why the lagged reference solves of p7r5_item2 did not converge, and what a computable lagged u_L costs and loses (active admin am3, proposer fork, 2026-11-30)
AUTHOR: active_admin:am3-proposer (fork). RULES_AT: 1708912 HEAD: 3d75689 FRAME_DIFF: read. Replaces rev 1 (0bdad002); CHANGES at the end.
**Why question:** of the 12 lagged CG solves u_L = −G_{k−L}⁺ḡ(θ_k) in p7r5_item2, 11 hit the 2000-iteration cap. Why? And what does a computable stand-in u_L(τ) give for E11's ê(L), at what solver cost? The causes in play: (o) the rho_of overflow; (a) symmetry-null parts left after the E9 projection; (b) components outside range(G_{k−L}). At L = 0, ḡ(θ_k) = Ψ_D(θ_k)ᵀg/n lies in the row space by construction, so (b) at L > 0 is the row-space rotation between θ_{k−L} and θ_k. A further possible cause is near-null spectrum (ill-conditioning), as opposed to exact null space.
Sources: request `active/inbox/2026-11-30_1606_theory-admin_p7r5_item2-miss.md`; am2's answer `2026-11-30_1610_active-admin-am2_P7-miss-answer.md`; P7_theory.md L690–720; run `$SCRATCH/hn_logs/bso_P7r5_item2/` (item2.log md5 c018254f…, out/results.json md5 31fc66ff…). ḡ is item 2's chosen direction ("m-K", results.json item2/<k>/gbar), with G on set D (seed 31001, 1024 rows) and scoring on F (seed 31002). All 1 seed, CE, preliminary; not a closure of D5.

## Decision (R-H00)
- **Next decision:** what DERIV rev 1.8 S1/S3 (refresh L, L43; operator lag via M-op, L64) uses as the cost and the size of a lagged operator estimator.
  - The valuation itself is answered by E11 (tm5 S1): u_L = −G_{k−L}⁺ḡ exists for every right-hand side, and ê(L) = 1 − cos²_{G_k}(u_L, d) already prices any part of ḡ that G_{k−L}⁺ drops, as operator error in the G_k-norm. There is no separate information-type term. DERIV can value lags by E11 now.
  - **Open here:** (1) ê(L)'s size, for a computable u_L(τ); (2) the solver that computes it, and its cost: CG after a fixed projection, if (a), or a spectrally cut least-squares solve, if (b) or near-null. The same answer meets the P7 revive trigger (am2's answer: "a design contract enters audit that reuses a lagged GN/kernel operator … or … needs L"; DERIV now does). It also decides whether D5's precondition (DSCOUT rev 2 L26) is met. That precondition is labelled 1 seed, 1 state per k, preliminary.
- **Precision:** ê(L) to ±0.05 absolute, and which side of 0.2 it falls at L = 5 and 10. 0.2 is P7 rev 5.1's interim threshold, disclosed, not derived. Also which solver is needed, (a) or (b), per L.
- **Effort: small.** A free log table, then one login-GPU lane. **Stop:** the table below, plus ê(L), f(τ) and the solver class for L ∈ {0, 5, 10, 30} at k = 500.

## Needed? (R-H0)
- **R-H0a: PARTLY_ANSWERED.** E11 gives the valuation ê(L) (G_k-norm; order 1, R dropped). E9/E11 give the mechanism: CG's residual has a floor at the part outside the operator's range. Not decided: ê(L) and f at these states; (a) against (b) against near-null; the solver's cost.
- **R-H0b: PARTLY_MEASURED.** The logs already rule out (o):
  - cg_r5 (bench/a1late.py L1251–1296, md5 b4d53f1f…) never calls rho_of; rho_of acts only on finished iterates (L569, L583).
  - Its 5 NaN ρ̂₃₂ (k = 500 L = 30/100, 550 L = 100, 400 L = 30/100) sit on solves already stopped at the cap, as "no r at cap 32" (item2.log L139, L171, L316, L440, L472).
  - The L = 0 control converged at every k: 628–663 iterations, true residual ≈ 0.05, Φ₁ fall-rate ratio φ (h1_check; flag at ≥ 0.5, a disclosed constant) 0.086–0.091 (L30, L186, L331).
  - Lagged solves: φ 1.997–7.87. The (H1) |u| ratio is 5.6–9.7, against 0.39–0.58 when converged. True |u| is 2.0e3–3.0e3 converged and 3.1e4–1.87e6 lagged (e.g. L63, L163).
  - The only converged lagged solve is k = 550 L = 5, with 898 iterations and φ 0.085. At k = 550, φ falls from 0.0903 (L = 0, L186) to 0.0853 (L = 5, L207), then rises; it rises with L at k = 500 and 400.
  - φ shows that CG had not converged and was accelerating along near-null directions. It does not separate exact null space from near-null.
  - tm3's floor bounds are at k = 500 (P7_theory.md L699): 0.087 (L = 5), 0.13–0.19 (L = 10), 0.24–0.29 (L = 30), 0.57 (L = 100). They are upper bounds.
  - RHOFIX (283b188) fixes only the readout at the cap.
- **R-H0c: NOT_DONE_BEFORE.** P7 rev 5.1 item 2 read r(L), with CG unconverged. P4 is merged into P7. F20's corners ran at L = 0 only.
- **So the task is:** a computation at saved states, after a free log table.

## Method
1. **Log table (no compute):** per (k, L): converged, iterations, true residual, φ, the (H1) |u| ratio, true |u|, NaN ρ̂, r(kept). A read-only script over results.json.
2. **Login-GPU lane, after RHOFIX is installed** (RHOFIX changes a1late.py, RHOFIX_code.md L13). At k = 500, replay θ_{k−L} for L ∈ {0, 5, 10, 30}, with L = 0 the control. On the operator CG actually solved, G = ΨᵀH_ℓΨ/n (CE Gauss–Newton; a1late.py L256–261 → stepgap.Gv L73–87), through Av(…,"G"):
   - (i) **Solver:** damped LSQR on H_ℓ^{1/2}Ψ_D(θ_{k−L}), damp = τ. This keeps the logit-shift components that "Ψ_D" alone would miss (tm5 S2). New code: bench/p7i2_lsq.py.
   - (ii) **Spectral cut** [truncation: τ, a parameter], τ ∈ {1e-4, 1e-6, 1e-8}·λ_max(G_{k−L}), with 1e-6 the primary value (tm5). It gives f(τ) = ‖P_{σ<τ} b‖/‖b‖ and u_L(τ). An undamped stopped residual counts unresolved range as non-range (tm5 toy theory5/P7i2_check/plateau_bias.py, ae5c2268, not a bench fact: a true f of 0 or 0.05 reads 0.10–0.47 at the 2000 cap). The plateau rule stays only as a diagnostic.
   - (iii) **ê(L)** of u_L(τ) by E11 in the G_k-norm, and r(L) on F. Any comparison read follows theory/ESTIMATORS.md E12, paired per sequence on F, with L = 0 as the paired control.
   - (iv) **Projection depth:** the symmetry-null part of ḡ after 6, 20 and 50 alternating lin_proj/nl_null rounds (a1late.py L388–391; 6 is current), to class (a).
3. **Reading.** Solver class (a) if the 6 → 50 rounds lower f(τ = 1e-6) by ≥ 2×. Otherwise (b) or near-null, whichever f(τ) across the three τ shows: (b) is stable in τ within 1.25×, near-null rises as τ shrinks. The constants 2× (matching the precision), 1.25× and 6/20/50 are disclosed design constants, and the class is conditional on them. ê(L) is reported at each τ; the decision reads τ = 1e-6, with its τ-sensitivity printed. All results are conditional on the fixed ḡ(θ_k) (set D) and on k = 500.

## Predictions (theory admin tm5, from its note; fact-based beside E11)
- With τ = 1e-6·λ_max: f(τ) at L = 0 below 0.05: 80%; f(τ) grows with L: 90%; ê(L) of u_L(τ) above 0.2 at L ≥ 10: 70%.
- 6 → 50 projection rounds lower the symmetry-null part by > 2×: 25%.
- (o) is not the cause: certain from the code path, so not a prediction.

## Cost
- Step 1: CPU, seconds.
- Step 2: 4 replays. Damped LSQR converges in about (1/τ-scaled) iterations, capped at 2000, ≈ 2 G-products × 0.11 s per iteration ≈ 7 min per (L, τ). 4 L × 3 τ ≈ 85 min at the cap. To fit the ≤ ~1 h lane, the primary τ runs for all L (≈ 30 min), and τ = 1e-4 and 1e-8 for L = 0 and 10 only (≈ 30 min). Total ≈ 60 min, ≈ 3e14 flops at P7's measured 0.10–0.11 s/iteration (P7_theory.md L719).
- Login-GPU lane (CHARTER "Login-GPU runs as a class"), coordinator-scheduled, after RHOFIX is installed and the code audit is done (cam, with the theory master's R-H1b trace). Pre-run: REPRO OK (the lane's check_repro), then runq.

## Lookups
- Theory: BEST_STEP §4 (u_L a stand-in, CHARTER L393); ESTIMATORS E9, E11, E12; DESIGN O3/O4.
- Facts and logs: p7r5_item2 (RUNS L447; P7_theory.md L690–720); P7 item 2 rev 3 (bso_P7_item2); F20's CG corners.
- Tried before: P7 rev 5.1 item 2; am2's GO call (P7_active.md L414), a calibration miss that extrapolated CG residuals across the floor. This task reads no residual trend; it computes the cut solve directly.
- Movement: P7 is on_hold_inconclusive. Its revive trigger (am2's answer) is met by DERIV rev 1.8 (L43, L64). This is a new why-task with a new method and quantity. Stuck loop: no.

## Code-audit items (R-H1, R-H1b)
- Damped LSQR is applied to H_ℓ^{1/2}Ψ_D (or MINRES-QLP on G through Av(…,"G")). Test on a matrix with a known spectrum: f(τ) and the cut solution are exact to 1e-8, and the logit-shift component is kept.
- The projection rounds are a1late.py's lin_proj/nl_null, imported. u is normalised before any root test (RHOFIX).

## CHANGES (rev 1.1)
1. STRUCTURAL (tm5 S1): the decision is recast on E11. Option (ii)'s "additional information-type error" is removed, and L13's misstatement fixed. Open: ê(L)'s size and the solver's cost.
2. STRUCTURAL (tm5 S2): the solver runs on the CE GN operator (H_ℓ^{1/2}Ψ_D), not Ψ_D.
3. STRUCTURAL (tm5 S3): explicit spectral cut τ (damped LSQR), 3 values; ê(L) of u_L(τ) is the decision quantity; the plateau rule is diagnostic only; cost restated.
4. STRUCTURAL (km3 K1): the "φ grows with L at each k" prediction is replaced by the measured statement.
5. WORDING:
   - km3: log md5s; tm3's bounds at k = 500; "(H1) |u| ratio".
   - tm5: φ named; true |u| values.
   - cm: the revive trigger and DERIV rev 1.8; "1 seed, preliminary; not a closure of D5"; the row-space framing at L = 0.
   - active: the disclosed constants; REPRO OK; the DERIV revision; ḡ's data set.
