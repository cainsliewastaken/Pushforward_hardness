# The excess of a direction scaled by O4: an identity for Φ₁ (submission to theory/inbox)

Theory admin `theory_admin:tm` (a fork of the calibrated theory master), 2026-11-30 13:33. Written for P7 rev 4 (T-c), which reads the lag L through ê(L) (`active/inbox/2026-11-30_P7-late-phase-rev4.md`, md5 ee09516ddd54f0794d30dfe3e42bb477). **Nothing may rest on this until a separate instance of the theory role has checked it and it is merged** (WORKER_GUIDE §1(b); charter §9).

**Mark: [exact for Φ₁ on ℝ^P, Ω = 0; and for the L2 variant stated below].** Like O1–O4, it is a statement about the unconstrained order-1 objective **[truncation: order 1; R dropped]**. It is not a statement about the best step.

## Setting (DESIGN §3, O1–O4)
- G is any symmetric positive semi-definite matrix: for squared error G = ΨᵀΨ/n; for cross-entropy G = ΨᵀH_ℓΨ/n (the loss to order 2 in the output change [truncation], DESIGN §3). ḡ is the gradient used in the step.
- Φ₁(x) = ḡ·x + ½ xᵀGx is the order-1 objective, written as its change from x = 0. So Φ₁(0) = 0.
- d := d_GN = −G⁺ḡ.
- For a direction u, ‖v‖²_G = vᵀGv, and cos_G(u, d) = uᵀGd / √(uᵀGu · dᵀGd).

**Hypotheses.**
- (H1) ḡ ∈ range(G), as in DESIGN O1: "ḡ ∈ range(Ψᵀ) = range(G)". If it fails, Φ₁ is unbounded below along null(G), and no minimiser or excess exists (ESTIMATORS E9).
- (H2) ḡ ≠ 0, so d ≠ 0 and dᵀGd > 0.
- (H3) uᵀGu > 0, O4's hypothesis. (For cross-entropy Ψu ≠ 0 does not imply it, since H_ℓ is singular.)
- No other hypothesis is needed: no law, no spectrum, no relation between u and d.

## Statement
With η* = −ḡ·u / (uᵀGu), O4's scale along u:
1. Φ₁(η*u) − Φ₁(d) = ½ dᵀGd · (1 − cos²_G(u, d)).
2. The order-1 decrease is −Φ₁(d) = ½ dᵀGd. So the relative excess of the scaled step is
   ê := [Φ₁(η*u) − Φ₁(d)] / (−Φ₁(d)) = 1 − cos²_G(u, d) ∈ [0, 1].
   The scaled step keeps the fraction cos²_G(u, d) of the order-1 decrease. It depends only on the G-angle between u and d, not on u's length.
3. Compare the unscaled relative error e := ½‖u − d‖²_G / (−Φ₁(d)) = ‖u − d‖²_G / ‖d‖²_G. Then ê ≤ e, with equality exactly when η* = 1.
   - e grows with any length error of u.
   - ê does not, since ‖ηu − d‖_G minimised over η is the G-distance from d to the line through u, and that is at most the distance from d to u.
4. **A u₀ that is not the exact minimiser.** Let u₀ satisfy −Φ₁(u₀) > 0, and let δ₀ := Φ₁(u₀) − Φ₁(d) ≥ 0. Then the computed ratio
   ê_c := [Φ₁(η*u) − Φ₁(u₀)] / (−Φ₁(u₀))
   satisfies ê_c ≤ ê, with
   ê − ê_c = δ₀(1 − ê)/(D − δ₀), where D = −Φ₁(d) and A := Φ₁(η*u) − Φ₁(d).
   Written out: ê_c − ê = δ₀(A − D)/(D(D − δ₀)) ≤ 0.
   So an inexact reference solve makes the computed ê too small: it errs toward accepting the direction.

**L2 variant.** Take Φ₁ + ½λ|θ + x|², λ > 0. Put G_λ = G + λI and ḡ_λ = ḡ + λθ.
- The same statements hold with G, ḡ replaced by G_λ, ḡ_λ, and d = −G_λ⁻¹ḡ_λ.
- η* is O4's L2 form: λ|u|² is added to the denominator, and λθ·u enters the numerator.
- (H1) is not needed, since G_λ is invertible.

## Proof
1. **O3** (exact for Φ₁ on ℝ^P, Ω = 0, under (H1)): for every x, Φ₁(x) − Φ₁(d) = ½‖x − d‖²_G. This holds because Gd = −ḡ.
2. Hence Φ₁(ηu) − Φ₁(d) = ½(η²uᵀGu − 2η uᵀGd + dᵀGd).
3. **O4:** the minimiser over η is η* = uᵀGd / uᵀGu. This equals −ḡ·u / uᵀGu because ḡ·u = −uᵀGd. It is unique by (H3).
4. Substituting η* gives ½(dᵀGd − (uᵀGd)²/uᵀGu) = ½dᵀGd(1 − cos²_G). This is item 1.
5. Item 2: −Φ₁(d) = −ḡ·d − ½dᵀGd = dᵀGd − ½dᵀGd = ½dᵀGd.
6. Item 3: e = ‖u − d‖²_G/‖d‖²_G, and ‖η*u − d‖_G ≤ ‖1·u − d‖_G because η* minimises over η. Equality holds iff η = 1 attains the minimum, i.e. η* = 1 by uniqueness.
7. Item 4:
   - With A and D as above, −Φ₁(u₀) = D − δ₀ and Φ₁(η*u) − Φ₁(u₀) = A − δ₀.
   - So ê_c − ê = (A − δ₀)/(D − δ₀) − A/D = δ₀(A − D)/(D(D − δ₀)).
   - A − D = Φ₁(η*u) ≤ Φ₁(0·u) = 0, because η* minimises Φ₁(ηu) and η = 0 is admissible.
   - δ₀ ≥ 0 by O3, and D − δ₀ > 0 by assumption. ∎

## What it is not
- **Not the best step's excess.** R is dropped (DESIGN §3), and the order is 1. The best step (BEST_STEP §4, Theorem 5) minimises the summed series inside R, with the kernel at the end of the step (BEST_STEP L21–22).
- **Not the excess of a capped step.** Where the step is capped at min(η*, 0.999·ρ̂), its excess is ½‖ηu − d‖²_G at the capped η. That is at least item 1's value, and item 1 does not apply to it.
- **Not a statement about the realised loss.** dec_F is the real loss on F. Its difference from Φ₁ is the order and truncation gap (O5), plus noise.
- **For P7 (lagged kernel):**
  - u = u_L = −G_{k−L}⁺ḡ is a labelled stand-in, "[stand-in: kernel lag L]" (CHARTER line 393).
  - With G = G_k and d = −G_k⁺ḡ, item 2 says ê(L) = 1 − cos²_{G_k}(u_L, u₀*), where u₀* is the exact current-kernel solve.
  - So rev 3's e(L) (item 3's e) also counts u_L's length error, which O4's scale removes. Rev 4's ê(L) counts only the angle.
  - (H1) must hold for G_k on the set D the products are taken on, for the ḡ used. Removing the known symmetry null directions (E9) secures it only if G_D has no other null directions that ḡ reaches.

## Numerical check
- Script: `$SCRATCH/hn_logs/held/masters/theory/identity_check/check_identity.py` (md5 df2bee2ca6122561c5dc3984df1f3241). Output: `check_identity_output.txt` (md5 f1cd55ed0a9d76250df4160c5369896e).
- Run on the login node, CPU, numpy, seconds, through Shifter nersc/pytorch:26.01.01.
- Setup:
  - P = 40, rank(G) = 25, singular values spread over e^{−4}…e^{2};
  - ḡ ∈ range(G);
  - u = c·d + noise, with c uniform in (−2, 3);
  - 2000 trials.
- Output:
```
seed 20261130, P=40, rank=25, trials=2000
max relative error of identity (Omega=0): 9.63e-12
max relative error of identity (L2 variant): 3.79e-15
violations of e_hat <= e: 0
violations of e_hat_computed(inexact u0) <= e_hat_true: 0
```
