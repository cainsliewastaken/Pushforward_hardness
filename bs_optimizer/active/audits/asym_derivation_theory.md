# Theory audit: A1-T-asym derivation and predictions (2026-11-28)

Auditor: theory (charter §7). Items: `calib/proj/A1-T-asym_derivation.md` and `calib/proj/A1-T-asym_predictions.md` (frozen at 4d7c950). Read: BEST_STEP Theorem 3 and §8; `bench/series.py` `taylor` and `sln`; contract v2. I ran no code. Numbers were checked by hand: s_K, the one-pair maxima through I₀ and I₁, the slope-error constants, and the coverage bound.

```
VERDICT: PARTIAL MERGE; BLOCK on three parts (not on the check run)
  merge now:  L1; L2.1, L2.2, L2.3, L2.5, L2.6; L2' (2a; 2b existence and location); T1 (with row 3 removed
              from H-iso); T2 (a), (b), (c), (d), (e), (e'); the s_K values and the E0 rows for alpha = 1/2
  needs fixes: B1 L3 and catalogue row 3; B2 the complex-zeta case (L2.4's consequences, T2(f), §8, the pcg2
              C2 basis); B3 T3's "K_rt > 32 is implied"; minor items in T2(c), (g), L1
  wait for the check: §8's reading, T3's values (K_rt = 128 with E2, delta)
  check run: may proceed; the predictions are frozen and none of B1–B3 changes a pre-registered rule
R-H6: FAIL for L3/row 3 (B1) and the real-zeta restriction (B2); PASS elsewhere
R-H3: FAIL for T3's claim (B3); PASS elsewhere (every truncation is labelled)
R-S2: FAIL (B2, B3: overstated "only", "implied", "exact" on §8's conclusion)
R-H1, R-H2, R-H7, R-H11, R-H14, R-S1, R-S3: PASS
R-H8: PASS, with improvement P1 below
```

## Per part

The rows are the derivation's statements. The columns give my check of the statement and the proof, whether the mark is right, and the merge decision.

| Part | Statement and proof | Mark right? | Decision |
|---|---|---|---|
| L1 | Correct; the period π/θ′ and the depth κ are right. Minor: write \|Γ(γ)\|² in the S term and Γ(γ)² in the Q term when γ is complex | yes | merge (minor edit) |
| L2.1 | Correct: var = Q/ε² exactly; the two square roots differ by a sign on the punctured disc; the pole is removed | yes (H-A) | merge |
| L2.2 | Correct; the location formula is labelled a truncation | yes | merge |
| L2.3 | Correct: the generating function; ζ ≈ (η₊−η₋)/(2η₀) | yes | merge |
| L2.4 | Olver's form is quoted correctly **for real ζ ≥ 0**. Reverse Turán is correct (n = 1: P₁² − P₀P₂ = (1−x²)/2 < 0 for x > 1). But **ζ ≈ √(B²−AC)/(Cη₀) is complex generically**, with arbitrary phase φ. Real ζ (members radially aligned) is non-generic. See B2 | the quote yes; the consequences no | fix (B2) |
| L2.5 | Correct | yes | merge |
| L2.6 | Correct. Also true and worth adding: an induced zero with \|η±\| > \|η₀\| is not a Theorem 3 source (it lies outside its upstream disc), yet it is a read-out singularity. 3.2 stands | yes | merge |
| L2′ 2a | Correct: in `taylor` the last MLP output reaches only `sln` (final) and the head | yes (H-A) | merge |
| L2′ 2b | Accumulation into tanh is correct: η_n = η′ − b²/(π²(n+½)²), on the sheet reached from 0 by the ± symmetry; the first point is 4\|b\|²/π² from η′. Into attention: only the diagonal score S_{t,t} ~ 1/(η−η′); the scores S_{t′,t} for t′ > t are ~ (η−η′)^{−1/2}. Either way the singularity is essential; say so precisely | yes | merge (precision edit) |
| L3 | **Wrong path claim** (B1) | no | fix (B1) |
| Catalogue | Row 3 must go (B1); the other rows are right | — | fix (B1) |
| T1 | Correct given the quoted transfer theorem. Drop row 3 from H-iso | yes | merge after B1 |
| T2(a) | Correct (Σ_{k=j}^b (k−k̄) = (j−a)(b−j+1)/2) | yes | merge |
| T2(b) | Correct | yes | merge |
| T2(c) | Correct under H-lc; the MLR and stochastic dominance hold. Step 4 says "under T1 or H-lc": under T1 alone, lim Δ need not exist (oscillation), so write H-lc only | yes, after the edit | merge (edit) |
| T2(d) | Correct (the AM–GM step is right) | yes | merge |
| T2(e) | Correct; I recomputed s₂₄ = 0.09831 and 0.05707 and the regime conditions | yes | merge |
| T2(e′) | Correct. E2 is exact on the single-term model in any regime, since the selected points lie on the model curve. O(c₁/K²) is labelled a truncation, and c₁ = −1/8 is right | yes | merge |
| T2(f) | Coverage bound correct (8θ′ ≥ π; cos(θ′/2) ≥ 2^{−1/2}; ½ log 2). Slope constants: 42/182 = 0.231 and 72/408 = 0.176, correct. \|z₀\| ≤ 3.79, correct. **"Oscillation and 2b are the only mechanisms that can raise ρ̂" is false** for a complex-ζ pair (B2) | no (that claim) | fix (B2) |
| T2(g) | Correct, except a sign typo: Δ log n_k = … **+** ½ Δ log(1 + w e^{−2gk}). The "about 3%" worst case is about 2.3% with the window-centre approximation (max of u/(1+e^{u−7}) ≈ 4.5 at u ≈ 5.5, ÷ 192). Label it a truncation. "No finite order guarantees 1%" is right | the sign no; otherwise yes | merge (edits) |
| §8 | Arithmetic correct. I reproduced 0.0213 (decaying, ζ = 0.16) and 0.0092 (growing, ζ = 0.1). But (i) the maxima are over real ζ only (B2); (ii) "[exact given T2 …]" on the conclusion overstates a result that rests on central-order weights and hand numerics; (iii) "six of seven" is 5 points above the one-pair maximum plus 1 point (2b) by classification, so say that | no | fix (B2); the reading waits for the check |
| T3 | The prefactor numbers are right (½ s_K ≤ ln 1.01 gives K ≳ 79 decaying and 70 growing). "Derived K_rt > 32 at every 2a point" is not implied (B3) | no | fix (B3); the values wait for the check |
| PR | A stated rule, pre-registered, with no hidden fitting. It openly uses the known 24/32 values as inputs and scores only unknown orders. But it is not derived from the mechanism §8 favours (improvement P1) | yes ("a stated rule") | keep as frozen |

## Required fixes

**B1. L3 and catalogue row 3: no such path in this model class.**
- In `taylor`, an inner LN's output is consumed only by q, k and v (attention LN) or by W₁ followed by tanh (MLP LN). It never enters the residual stream linearly. Pre-LN adds the attention or MLP **output**, not the LN output.
  - The MLP output is tanh of the singular input, so poles accumulate (row 4).
  - The attention output is softmax(S(L))·v(L). For every position t′ ≥ t the scores contain the singular k_t, so the output is essential (row 4).
- So an inner-LN variance zero reaches the read-out **only** as row 4. The "+1/2-type, α = 3/2" row does not occur here.
- Separately: even where such a linear path exists, L2.1 with ε → ς gives induced zeros of Q(ς), i.e. −1/2 points at η₁ + ς±², near η₁. These dominate the +1/2 term asymptotically, so "α = 3/2 leads" would need a further hypothesis.
- **Fix:** delete row 3 for this class, or mark it "requires a linear path from an LN output to the residual stream; absent in pre-LN blocks". Then remove α = 3/2 from H-iso, from E0's δ input, from T3 ("a row-3 term needs K ≳ 200"; E1 at 128 "about 1.7%") and from §8's alternatives ("+1/2-type terms … 0.054").
- I introduced the α = 3/2 row in my v1 audit (improvement 1) without checking the path. That was my error.
- Consequence for §8: with row 3 gone, the excess drift at d_SOAP on D has fewer explanations: competing terms, or a complex-ζ pair (B2).

**B2. Complex ζ (the generic case).**
- ζ ≈ ε₊/η₀ has an arbitrary phase φ. For complex ζ the pair's log-slope is Re[ζ g((k+½)ζ)], with the uniform expansion extended off the real axis. Then:
  - (i) for kζ ≪ 1 the slope term is Re(kζ²/2) = k\|ζ\|² cos 2φ / 2, which is negative for φ > π/4, so **ρ̂ can rise with K from the pair alone**;
  - (ii) the rate gap is \|ζ\| cos φ, not \|ζ\|;
  - (iii) as ζ nears the imaginary axis, x = cosh ζ approaches [−1, 1], where P_k has zeros. That gives coherent dips near (k+½)\|ζ\| ≈ 2.4, 5.5, …, i.e. at k ≈ 2.4 k* ≈ 72 when k* = 30. The dips are coherent because every entry of the source shares the factor P_k(x). They are spaced about π k*, far wider than W = 8, so the envelope does not cover them.
- **Fix:**
  - restrict L2.4's consequences, T2(f)'s "only mechanisms", §8's "a 2a pair can only lower ρ̂" and the pcg2 C2 basis to real ζ;
  - for complex ζ, either bound the one-pair change over φ or mark it [open];
  - state the dip risk at orders 48–128 for §5. A dip there would show as a non-monotone E1 profile, not as a failure of H-lc in the competing-terms sense.
- That real ζ gives the largest **drop** is plausible, since the rate gap shrinks with cos φ, but it is not shown.
- The pcg2 "flat" class stays an expectation. Its frozen label "derived" is not supported; record this at scoring time.

**B3. T3: "the derived K_rt exceeds 32 at every 2a point".**
- The derivation does not imply this at every 2a point:
  - for ζ ≤ 0.01 (k* ≥ 100), a pair is pole-like at orders 24–32, with α_eff ≈ 0 and error ≤ ζ ≤ 1%, so E1 is unbiased there and K_rt ≤ 32 suffices;
  - with E2 and k* ≤ 8, K = 4k* ≤ 32.
- "About 80" holds for an isolated −1/2 point under E1. "About 120 = 4k*" uses the [bench] k* ≈ 30, which comes from init-scale weights, not θ_150.
- What does imply K_rt > 32 at these points is the **measurement**: the 24→32 change is at least 1.7% at five 2a points. Under H-lc that excludes 1% stability at 32. Restate T3 so: "K_rt > 32 is required by the measured 24→32 changes, under H-lc; the model cases give about 80 (isolated −1/2 point, E1) and 4k* (pair, E2)". §5's trigger stands on this basis.
- Also, "a further deficit 1/(8ζk²), under 0.1%" holds at k = 2/ζ only when ζ ≤ 0.032 (the deficit there is ζ/32). State the condition.

## Do the predictions follow from the derivation?

- **No hidden fitting.**
  - α_eff and ρ_∞ are computed openly from the two known values (E3 used as a predictor) and scored only at the unknown orders 48–128.
  - The C1, C2 and C4 rules are fixed in the frozen file.
  - The md5 of `results.json` is pinned.
- **But the scored rule is not the derivation's mechanism.**
  - §8 concludes that the drift is mainly the crossover of competing terms, and the worker expects PR to fail (E2 8–14 of 24; pass about 25%). So the 18-of-24 test mostly tests PR, not T1, T2 or §8.
  - PR's α_eff (1.15–2.65) is outside every algebraic row of the catalogue (at most ½ once row 3 is gone).
- **Improvement P1** (non-blocking; allowed only if added before any vector is read, as a second frozen file with its md5 logged): score the predictions the derivation actually makes, at the five H-lc-assigned points:
  - (i) ρ̂^{E1}_K is non-increasing over K = 32, 48, 64, 96, 128 (T2(c));
  - (ii) ρ̂^{E2}_128 ≤ ρ̂^{E1}_128;
  - (iii) ρ̂_F ≤ ρ̂_D at K = 128 along d_SOAP (by T2(g), from the larger ln w).
- **C2:** the pcg2 "flat" basis is affected by B2 (see above).
- **C4:** its rules follow from (g) (no dominant source; the fastest sequence has the smaller weight). That is consistent with the derivation.

## My prediction (revised for B1)

- Without row 3, d_SOAP's excess drift needs competing terms or a complex-ζ pair. I now expect more drift beyond order 32 than in my v1/v2 prediction (2.39).
- **ρ̂^{E1}_128:** d_SOAP on D 2.35 (2.25–2.43); on F 2.33 (2.20–2.43).
- **Monotonicity:** non-increasing from 32 to 128 at d_SOAP on D/F, about 70% (lowered from 75% for the dip risk, B2).
- **Scoring:** PR's E2 18-of-24 pass, about 25% (agreeing with the worker).
- Other items as in v2.
