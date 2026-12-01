# P7i2-why (rev 1.4): why the lagged reference solves of p7r5_item2 did not converge, and what a computable lagged u_L costs and loses (active admin am3, proposer fork, 2026-11-30)
AUTHOR: active_admin:am3-proposer (fork). RULES_AT: 1708912 HEAD: 2b17bf3 FRAME_DIFF: read. Replaces rev 1.3 (1a4d3cf8); CHANGES at the end.
**Why question:** of the 12 lagged CG solves u_L = −G_{k−L}⁺ḡ(θ_k) in p7r5_item2, 11 hit the 2000-iteration cap. Why? And what does a computable stand-in u_L(τ) give for E11's ê(L), at what solver cost? The causes in play: (o) the rho_of overflow; (a) symmetry-null parts left after the E9 projection; (b) components outside range(G_{k−L}). ḡ is the m-T/m-K memory direction chosen on A (a1late.py L1112–1116); it lies in range(G_k) only after the E9 projection, so (b) at L > 0 is the part of the projected ḡ outside range(G_{k−L}), the rotation of the range between θ_{k−L} and θ_k. A further possible cause is near-null spectrum (ill-conditioning), as opposed to exact null space.
Sources: request `active/inbox/2026-11-30_1606_theory-admin_p7r5_item2-miss.md`; am2's answer `2026-11-30_1610_active-admin-am2_P7-miss-answer.md`; P7_theory.md L690–720; run `$SCRATCH/hn_logs/bso_P7r5_item2/` (item2.log md5 c018254f…, out/results.json md5 31fc66ff…). ḡ is item 2's chosen direction ("m-K", results.json item2/<k>/gbar), with G on set D (seed 31001, 1024 rows) and scoring on F (seed 31002). All 1 seed, CE, preliminary; not a closure of D5.

## Decision (R-H00)
- **Next decision:** what DERIV rev 1.8 S1/S3 (refresh L, L43; operator lag via M-op, L64) uses as the cost and the size of a lagged operator estimator. If ê(L) is unresolved, DERIV keeps refresh L [open], as DERIV rev 1.9 holds it (W7).
  - The valuation itself is answered by E11 (tm5 S1): u_L = −G_{k−L}⁺ḡ exists for every right-hand side, and ê(L) = 1 − cos²_{G_k}(u_L, d) already prices any part of ḡ that G_{k−L}⁺ drops, as operator error in the G_k-norm. There is no separate information-type term. DERIV can value lags by E11 now.
  - **Open here:** (1) ê(L)'s size, for a computable u_L(τ); (2) the solver that computes it, and its cost: CG after a fixed projection, if (a), or a spectrally cut least-squares solve, if (b) or near-null. The same answer meets the P7 revive trigger (am2's answer: "a design contract enters audit that reuses a lagged GN/kernel operator … or … needs L"; DERIV now does). It also decides whether D5's precondition (DSCOUT rev 2 L26) is met. That precondition is labelled 1 seed, 1 state per k, preliminary.
- **Precision:** ê(L) to ±0.05 absolute, and which side of 0.2 it falls at L = 5 and 10. 0.2 is P7 rev 5.1's interim threshold, disclosed, not derived. Also which solver is needed, (a) or (b), per L.
- **Effort: small**, because the work is one read-only script plus one login-GPU lane of about 50 min expected. It needs no training run, and its one new code path is a CG solve on G + δI, reusing a1late.py's operator and replay. **Stop:** the table below, plus ê(L), f_δ and the solver class for L ∈ {0, 5, 10, 30} at k = 500.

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
  - CG-iterate ê values (E11 on the unconverged final iterates; iterates, not u_L(δ)): k = 550 L = 5, 0.0446 (item2.log L216); k = 500 L = 5, 0.97 (L73); k = 500 L = 10, 0.996 (L107).
- **R-H0c: NOT_DONE_BEFORE.** P7 rev 5.1 item 2 read r(L), with CG unconverged. P4 is merged into P7. F20's corners ran at L = 0 only.
- **So the task is:** a computation at saved states, after a free log table.

## Method
1. **Log table (no compute):** per (k, L): converged, iterations, true residual, φ, the (H1) |u| ratio, true |u|, NaN ρ̂, r(kept). A read-only script over results.json.
2. **Login-GPU lane, after RHOFIX is installed** (RHOFIX changes a1late.py, RHOFIX_code.md L13). At k = 500, replay θ_{k−L} for L ∈ {0, 5, 10, 30}, with L = 0 the control. On the operator CG actually solved, G = ΨᵀH_ℓΨ/n (CE Gauss–Newton; a1late.py L256–261 → stepgap.Gv L73–87), through Av(…,"G"):
   - (i) **Solver (primary; tm5 S4):** δ = τ·λ_max(G_{k−L}) in G-eigenvalue units. u_L(δ) = −(G_{k−L} + δI)⁻¹ḡ is computed by CG on the SPD operator G_{k−L} + δI through Av(…,"G"), the CE GN G = ΨᵀH_ℓΨ/n, with ḡ projected (E9). Alternatives, not used: two-stage LSQR with damp = √δ (LSQR needs an output-space right-hand side, and ḡ is in weight space); Lanczos for a sharp cut. tm5's toy theory5/P7i2_11_check/units.py (d85b4fe2) shows damp = τ cuts at λ ≈ τ², not τ. λ_max(G_{k−L}) comes from 30 power iterations on Av(…,"G"). Its relative error shifts δ by the same factor, which is negligible on a decade τ grid (W4).
   - (ii) **Spectral cut and stop rule** [truncation: δ and tol, parameters]. τ ∈ {1e-4, 1e-6} at every L, with 1e-6 primary. There is no 1e-8 leg. Stop: relative residual ‖(G_{k−L} + δI)u − (−ḡ)‖/‖ḡ‖ ≤ tol = 1e-4 (tm5: ample). Caps: 5000 iterations at τ = 1e-4 and 1e-6, from the CG bound. Convergence detector: at τ = 1e-6, re-read ê(0, τ) and ê(10, τ) at tol/10 with cap 6500, and require |Δê| ≤ 0.01. It detects convergence: ≈ 0.9× the error at tol under geometric convergence in the (G_L + δI)-norm, not a bound in the G_k-norm. If it fails, the readings at tol are unresolved and the tol/10 values are read instead. Record per (L, τ): iterations, final relative residual r, stop = tol|cap, and tm5's guide bound |Δê| ≤ ε/(1 − ε), ε ≤ r·‖ḡ‖/(2√δ·‖u‖_{G_k}) (one extra G_k product). The guide is a record and decides nothing. Toy, not bench (theory5/P7i2_12_check/cgiter.py 5c358c56; theory5/P7i2_13_check/tolcheck.py c807451a): at τ = 1e-6, unlagged solves take 294–355 iterations, lagged 2585–3406 (tol 1e-4) and 3271–4291 (tol 1e-5). At τ = 1e-4, 151–385. The filtered fraction is f_δ = ‖δ(G_{k−L} + δI)⁻¹ḡ‖/‖ḡ‖. A cap-set (L, τ) value is unresolved. The plateau rule is diagnostic only.
   - (iii) **ê(L, τ)** of u_L(δ) by E11 in the G_k-norm (d = the L = 0 solve to 0.05 residual, so ê is at most the true value, E11 item 4); print ê(0, τ) as the τ baseline, and r(L) on F. Any comparison read follows theory/ESTIMATORS.md E12, paired per sequence on F, with L = 0 as the paired control.
   - (iv) **Projection depth:** the symmetry-null part of ḡ after 6, 20 and 50 alternating lin_proj/nl_null rounds (a1late.py L388–391; 6 is current), to class (a).
3. **Reading.** The side of 0.2 for ê(L) is decided on τ ∈ {1e-4, 1e-6} only: both legs resolved (not cap-set, tol check passed) and on the same side; otherwise ê(L) is unresolved. Solver class (a) if the 6 → 50 rounds lower f_δ(τ = 1e-6) by ≥ 2×. Otherwise (b) or near-null, whichever f_δ at the two τ shows: (b) if it is stable from 1e-4 to 1e-6 within 1.25×; near-null if it rises as τ shrinks. With two τ the class is coarser than with three; that is stated, and nothing decision-bearing reads it. The constants 2× (matching the precision), 1.25× and 6/20/50 are disclosed design constants, and the class is conditional on them. ê(L, τ) is printed at each τ, next to ê(0, τ). All results are conditional on the fixed ḡ(θ_k) (set D) and on k = 500.

## Predictions (theory admin tm5, from its note; fact-based beside E11)
- With δ = 1e-6·λ_max: f_δ(L = 0) < 0.05: 80%; f_δ grows with L at k = 500: 90%; ê(L) > 0.2 at L ≥ 10: 70%. Added: ê(10) on the same side of 0.2 at τ = 1e-4 and 1e-6: 65%. (tm5's 1e-8 prediction is dropped with the leg.)
- 6 → 50 projection rounds lower the symmetry-null part by > 2×: 25%.
- (o) is not the cause: certain from the code path, so not a prediction.

## Cost
- Step 1: CPU, seconds.
- Step 2: 4 replays (≈ 4 min). Iteration counts from the toy: τ = 1e-6, about 300 unlagged and 2600–3400 lagged; τ = 1e-4, 150–400. Expected, at 0.11 s per iteration: τ = 1e-6 legs ≈ (350 + 3 × 3000) × 0.11 s ≈ 17 min; τ = 1e-4 legs ≈ 4 × 400 × 0.11 s ≈ 3 min; the two convergence-detector re-reads at tol/10 ≈ (400 + 4300) × 0.11 s ≈ 9 min; the G_k products for ê and scoring on F ≈ 5 min. Total ≈ 40 min, ≈ 2.2e14 flops. Cap-bounded worst case: 8 × 5000 × 0.11 s + 2 × 6500 × 0.11 s ≈ 73 + 24 = 97 min, over the ~1 h login-GPU class. Order: L = 0, then L = 10 and L = 5 at τ = 1e-6, then their τ = 1e-4 legs, then the two re-reads, then L = 30 last. The decision reads L = 5 and 10; L = 0 gives d and the ê(0, τ) baseline. If the lane reaches 60 min, the remaining legs stop, recorded "timeout, unresolved". A cut of L = 30 changes no decision. A cut of a decision-bearing leg leaves ê(L) unresolved, so DERIV keeps refresh L [open]: a cut never produces a wrong side. Running past 1 h to the cap-bounded worst case needs the owner's yes, through the coordinator (W9).
- Login-GPU lane (CHARTER "Login-GPU runs as a class"), coordinator-scheduled, after RHOFIX is installed and the code audit is done (cam, with the theory master's R-H1b trace). Pre-run: REPRO OK (the lane's check_repro), then runq.

## Lookups
- Theory: BEST_STEP §4 (u_L a stand-in, CHARTER L393); ESTIMATORS E9, E11, E12; DESIGN O3/O4.
- Facts and logs: p7r5_item2 (RUNS L447; P7_theory.md L690–720); P7 item 2 rev 3 (bso_P7_item2); F20's CG corners.
- Tried before: P7 rev 5.1 item 2; am2's GO call (P7_active.md L414), a calibration miss that extrapolated CG residuals across the floor. This task reads no residual trend; it computes the cut solve directly.
- Movement: P7 is on_hold_inconclusive. Its revive trigger (am2's answer) is met by DERIV rev 1.8 (L43, L64). This is a new why-task with a new method and quantity. Stuck loop: no.

## Code-audit items (R-H1, R-H1b)
- CG on G_{k−L} + δI through Av(…,"G") (CE GN operator, logit-shift components kept), with δ in G-eigenvalue units. Test on a matrix with a known spectrum: f_δ and u(δ) exact to 1e-8; iterations and residual logged per (L, τ); a cap-set value flagged unresolved.
- The projection rounds are a1late.py's lin_proj/nl_null, imported. u is normalised before any root test (RHOFIX).


## CHANGES (rev 1.4)
1. STRUCTURAL (tm5 S7): caps 5000 at τ = 1e-4 and 1e-6 (the CG bound), with the re-read cap 6500. The 1e-8 legs are dropped; they only classified the solver. Two-τ class rule stated. The cost is recounted from the toy iteration counts (≈ 40 min expected, 97 min cap-bounded), with leg order and the timeout rule at the 60-min lane limit. A cap-set leg stays unresolved. The final residual and tm5's guide bound ε/(1 − ε) are logged as a record. Cites tolcheck.py c807451a.
2. WORDING: W8 the tol/10 re-read is a "convergence detector"; W9 cost restated from the iteration counts.

## CHANGES (rev 1.3)
1. STRUCTURAL (tm5 S6): the stop rule is stated (relative residual ≤ 1e-4), caps per τ (2000; 10000 at 1e-8), and a tol/10 check |Δê| ≤ 0.01 at τ = 1e-6, L = 0 and 10. The side of 0.2 is decided on τ ∈ {1e-4, 1e-6} only; the 1e-8 leg classifies the solver and a cap-set 1e-8 leg cannot void the decision. Cites cgiter.py 5c358c56.
2. WORDING: W4 λ_max by power iterations and its effect; W5 cap-bounded worst-case cost with the 1e-8 legs last and cut at the lane limit; W6 τ set per L; W7 DERIV keeps L [open] if ê(L) is unresolved.

## CHANGES (rev 1.2)
1. STRUCTURAL (tm5 S4): the solver is CG on G_{k−L} + δI with δ = τ·λ_max (G-eigenvalue units); f_δ = ‖δ(G + δI)⁻¹ḡ‖/‖ḡ‖; the damp = τ LSQR, which had no output-space right-hand side and the wrong units, is replaced; alternatives named.
2. STRUCTURAL (tm5 S5): iterations and residual logged per (L, τ); cap-set values unresolved; the side of 0.2 counts only if equal at every τ; ê(0, τ) printed; τ grid {1e-4, 1e-6} at all L plus 1e-8 at L = 0 and 10 (cap 5000); cost restated (≈ 30 min).
3. WORDING: tm5 W1 (ḡ is the memory direction, in range(G_k) only after E9); W2 (ê ≤ true value, E11 item 4); W3 (effort reason); km3 W1 (CG-iterate ê in R-H0b, labelled); km3 W2 (header RULES_AT/HEAD).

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
