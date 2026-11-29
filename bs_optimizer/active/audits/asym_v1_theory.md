# Theory audit: A1-T-asym contract v1 (2026-11-28)

Auditor: theory (charter §7). Item: `calib/proj/A1-T-asym_contract_v1.md`; task file `active/A1-T-asym.md`. Read: BEST_STEP Theorem 3 (l.56–61), §8; `bench/series.py` `taylor`, `sln`, `ssoftmax`, `stanh` (l.54–122); `bench/rootR.py` `radius_from_norms`; my after-audit `a1s1a_theory_after.md`. I ran no code (no Python on this machine). The s_K values were checked by hand.

```
VERDICT: BLOCK  (hard items failing: R-H6, R-H3)
R-H1:  PASS — the object is the estimator rho_hat_K against the Cauchy–Hadamard limsup; R is not questioned and no
       stand-in gets a theory name
R-H2:  PASS — R is the owner's definition; the linearised rates are used only to name sources, labelled
R-H3:  FAIL — (i) the §5 rounding check (ii) is vacuous (fix 2). (ii) "rho_hat_K < 1 certifies outside R" (T2(c),
       D1) needs log e_k convex on [., inf); no finite order can verify that, and C2 (orders 20–32) does not
       (fix 3). Otherwise the truncations are labelled: K_rt, W, f, the gap g and the O(1/k) terms
R-H6:  FAIL — the catalogue row "tanh pole (any block) or softmax zero, through a later LN -> pair of -1/2 points
       at the read-out, exact" holds only for a pole whose only path to the read-out is the final LN, i.e. the
       last block's MLP tanh. The justification for A != 0 is wrong (fix 1). The other citations are correct:
       Theorems 1.1, 3.1, 3.2, 5 and §8; G' is not assumed, consistent with §8
R-H7:  PASS — this is the explain-before-build task; §5 is a diagnostic readout and changes no method
R-H8:  PASS — numbers are predicted before the check; C0–C3 pass rules are fixed now; §5 cost recomputed:
       6 x 25.6 + 51 + 13 + 30 = 248 s, about 4 min, from a + b(K+1)^2 with a = 0.457 s and b = 1.51e-3 s
       (fitted to 1.4 s at order 24 and 2.1 s at order 32). Improvement 2 asks that the higher-order
       expectations be scored
R-H11: PASS — "1 seed, 1 state, preliminary" throughout; the SOAP fact goes to knowledge/inbox labelled
R-H14: PASS — A1-T-asym has no moves; this is new content
R-S1:  PASS
R-S2:  FAIL (folded into fix 3) — "on this class the root test at finite order overestimates rho" is stated
       without its hypothesis (convexity to infinity)
R-S3:  PASS — one check run, one conditional GPU run, one node
```

## Checks requested

**F-est (envelope bias) is correct.**
- The estimator matches `radius_from_norms`: ks = K//2 … K−1 with K = K_rt + 1, and a window of 8. So order 24 fits k = 12..24, and for a monotone decaying sequence e_k = n_{k−7}, i.e. n_5..n_17.
- Hand check: s_24 = 17.8920/182 = 0.09831 for a decaying sequence, and 10.3865/182 = 0.05707 for a growing one. These match the contract.
- So an isolated −1/2 point gives a 1.8% drop from 24 to 32 (my 1a figure, about 0.8%, applied the line fit to n_k itself). A point exactly on the edge reads ρ̂_24 = e^{0.0492} = 1.050. Both claims hold.
- Missing from the table: at a +1/2-type point (α = 3/2, catalogue row 3), the on-edge reading is ρ̂_24 = e^{1.5·0.0983} = 1.159. The 1a acceptance test can then pass points about 16% beyond the edge. Add this row; it bears directly on 1b's δ.

**L1: correct.** LN variance ≥ ε on the reals, softmax denominators are positive, and tanh has no real poles.

**T2(a)–(c), (g): correct as mathematics.**
- (a), (b): the weights of the least-squares slope are positive, and the max of convex sequences is convex.
- (c): (j−a₂)/(j−a₁) and (b₂−j+1)/(b₁−j+1) both increase in j, so the likelihood ratio is monotone. Hence ρ̂_{K₂} ≤ ρ̂_{K₁} on a convex stretch.
- (g): the crossover at ln w/(2g), with total drift ≤ g, is correct.
- Each of these holds only under its convexity hypothesis (fix 3).

**L2, local statement: correct.**
- LN(h) = (ã + εc)/√Q(ε), with Q = A + 2Bε + (mean c² + ε_LN)ε². When A ≠ 0 this is analytic at η₀ (matches `sln`: centring, var + 1e-6, power −1/2, no affine).
- The zeros of Q are −1/2 points at about |A/C|^{1/2}. For a close pair x = cosh ζ ≈ 1 + δ²/2, so k* ≈ 1/δ. The pole-like (α = 0) regime before the crossover and the α = ½ regime after it are both right.
- The Legendre log-convexity for real x > 1 (reverse Turán inequality) should be cited for H-lc. A complex ζ gives beats, which M2 covers.
- Corollary worth stating: the induced zero inside |η₀| is itself a Theorem 3 LN source (it lies in the disc of its upstream sources). So Theorem 3.2's lower bound stands, and the worker's G′-failure condition ("no induced zero inside the disc") is correctly stated.

**L2, consequences and catalogue: wrong as marked (fix 1).**
- In `taylor`, block 1's softmax output and block 0's MLP output enter the residual stream. The next sub-block reads them through an LN and then a **softmax or tanh**: block 1 attention scores q·k, the block-1 MLP tanh.
- At an induced −1/2 point η±, that LN output grows like Q^{−1/2}. So the scores or pre-activations become singular there, and exp or tanh of them gives an essential singularity or accumulating poles **at η± itself, at the same modulus**.
- Hence:
  - a smx1 or tanh0 pole, or any pole of a block that is not last, yields catalogue row 4 at the read-out, not row 2;
  - H-far fails there by construction, so it is not an open hypothesis;
  - T1 and T3's bias bound do not apply;
  - only tanh1, the last block's MLP, reaches the read-out through the final LN alone and gives the clean row-2 pair.
- Per point, by the logged top linearised source: tanh1 for d_SOAP on D and F, the lbmin start, pcg2 and the check-1 points of the runs from 0 and from d_SOAP; tanh0 for the lbmin run's check-1 point. Second sources within a factor of about 1.6 (smx1, tanh0) can still contribute row-4 terms at a slightly larger modulus.
- Separately, "ã is a real vector times one complex scalar, so A ≠ 0" is false. The residue is (W₂ + η₀U₂)[:, j]/z′_j(η₀), and d_SOAP moves W₂, so the vector is complex. For attention, the values at complex η₀ are complex. mean(ã²) can then vanish with ã ≠ 0. A ≠ 0 is generic, so state it as a hypothesis. When A = 0 the pole is not removed.

**Pass/fail rules: pre-registered; blind to the vectors but not to the ratios.**
- C0–C3 are fixed now: fit ranges, model menu, grids, BIC, tolerances and counts. The script reads the vectors, and the worker sees none before the predictions file is committed. That meets pre-registration.
- C3 is not a blind prediction of unknown numbers. The seven ratios are in the task file, and the model menu (M3 especially) and the pcg2 "oscillating" assignment were chosen knowing them. C3 is a genuine out-of-sample test **in k** (orders ≤ 24 predict 25..32), and it should be labelled that way.
- The only genuinely blind numbers are the higher-order ρ̂ of §5 (improvement 2).

**Order-128 test: costed correctly; one check unsound (fix 2).**
- The time model is right: Python op count and flops both scale as K² per test. The memory is to be measured in the smoke, with a halving rule. The cost is about 4 min (range 3–15).
- Check (ii) compares n_k(2d) with 2^k n_k(d). Scaling by 2 is exact in binary floating point, and ε_LN enters only at order 0, so every rounding is reproduced scaled. The check passes at about 0 and tests no rounding floor.
- Check (i) (1e-12 reproduction of the 1a order-32 vectors) is sound. But `results.json` records `default_dtype torch.float32` (flagged after 1a). If 1a's series ran in float32, (i) fails for a provenance reason, not a theory one. The knowledge admin should settle this before §5.
- Rounding at order 128 is otherwise low risk. Cancellation grows like (ρ_out/ρ_in)^k, and with δ ≈ 0.03–0.04 that is about 1.03^128 ≈ 44, so it costs under 2 digits. A non-dyadic check measures it.
- Small inconsistency: "8 root tests" against the 7 listed points.

## Required fixes (for BLOCK)

1. **(R-H6) Catalogue and L2 consequences.**
   - Split row 2:
     - a pole whose only path to the read-out is the final LN (the last block's MLP tanh) → an L2 pair, exact under A ≠ 0;
     - any pole that also feeds a later sub-block (all softmax poles, and tanh poles of earlier blocks) → row-4 terms at the induced pair, at the same modulus; H-far fails by construction.
   - Restate "no tanh or softmax pole is a singularity of the read-out" with this split.
   - State A ≠ 0 as a generic hypothesis, and drop the real-times-scalar argument.
   - Assign each point's expected case from its top sources accordingly (the lbmin check-1 point is row 4). Mark T1 and T3 as not applicable where row 4 leads.
2. **(R-H3) Rounding check (ii).** Use a non-dyadic scale, e.g. s = 1.1 or 3, and predict the agreement (about 1e-13 × the cancellation factor). Keep the tolerance as a stated parameter.
3. **(R-H3, R-S2) Certificate.**
   - T2(c) and D1 may say only: "under H-lc (convexity of log e_k to infinity; a hypothesis), ρ̂_K < 1 implies the point is outside R, and ρ̂_K > 1 does not imply it is inside".
   - A C2 profile on orders 20–32 is a consistency check, not a verification.
   - Note the counter-case: row-4 terms of the form exp(c·(η−η±)^{−1/2}) add a concave, sub-exponential factor, under which ρ̂ underestimates ρ.
   - 1b may use "ρ̂ < 1 ⇒ infeasible" only as a labelled hypothesis.

## Improvements (non-blocking)

1. Add the α = 3/2 row to F-est (on-edge ρ̂_24 = 1.159, ρ̂_32 = e^{1.5·0.0621} = 1.098), and carry it into δ.
2. Put the §4 higher-order expectations (ρ̂_48, ρ̂_64, ρ̂_128 per point) in the predictions file as **scored** blind predictions, with a pre-registered tolerance (e.g. |ln error| ≤ 1%).
3. Label C3 "out-of-sample in k; the target ratios were known".
4. C2's pcg2 "oscillating" assignment needs a rise above 1e-3 in at least one of 12 steps. pcg2's total 24→32 change is only +0.06%, so a flat profile is as likely; say what a flat pcg2 means.
5. Settle the 1a dtype question before §5. Fix "8 root tests" to the 7 points.

## Prediction (theory-backed; under fixes 1–3)

**Mechanism.**
- d_SOAP's top source is tanh1, the last block, so its leading read-out singularity is a clean L2 pair at relative separation δ ≈ 0.03–0.04 (k* ≈ 25–35).
- The drift from order 24 to infinity is therefore at most about δ, plus the envelope's α = ½ bias, which falls from 5.0% at order 24 to 0.6% at order 128 (e^{½·0.0116}). On D the competing-sequence drift is small; on F it is larger (ln N).

**Outcomes.**
- **C0:** passes (~95%).
- **C1:** passes at d_SOAP D/F (decaying, j_k = k−7; ~85%) and at the check-1 points (growing, j_k = k; ~90%).
- **C2:** ≥ 6 of 7 as assigned, ~50%. Most likely failures: pcg2 (flat rather than oscillating) and the lbmin check-1 point (row 4).
- **C3:** overall pass ~35%. The lbmin start (ρ̂ ≈ 1, mixed envelope regime, crossover near 24–32) and the lbmin check-1 point (row 4) fail most often.
- **K_rt for 1% with E1:** above 32 at ≥ 5 of 7 points (~85%); 64–128 (~70%). With E2 or E3: 48–64.
- **ρ̂_128** (if §5 runs), central (range):
  - d_SOAP on D: 2.39 (2.33–2.44); on F: 2.38 (2.30–2.44);
  - ρ̂_F,128 ≤ ρ̂_D,128 at ~65%;
  - lbmin start: 0.87 (0.82–0.91); pcg2: 0.835 (0.82–0.85); check-1 points: 0.19–0.20;
  - non-increasing from 32 to 128 at d_SOAP D/F: ~75%.
- **Decision branch:** D2 ~35%, D3 ~40%, D2′ ~20%, D4 ~5%.
