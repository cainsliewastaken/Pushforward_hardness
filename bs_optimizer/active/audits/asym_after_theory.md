# Theory admin: A1-T-asym blind check against its predictions (2026-11-28)

Auditor: theory (charter §7, §9). Measured values come from `asym_check/check.json` and `check.log` (commit a358ee1, A1TASYM CHECK OK). Predictions come from `A1-T-asym_predictions.md` (frozen at 4d7c950) and from my audits (`asym_v2_theory.md`, `asym_derivation_theory.md`). Every number is from 1 seed and 1 state, so all of it is preliminary.

**Tally: 11 held, 14 missed** (the frozen file's scored items; per sub-item below). **Branch: D3.** The worker had D2′ as likeliest (50%) and D3 at 20%; I had D3 at 40%. Under D3 the miss is explained before anything else runs. Section 2 does that.

## 1. Each prediction against the measurement

The rows are the frozen predictions. The columns give the predicted value, the measured value, and the verdict.

| Check / point | Predicted | Measured | Verdict |
|---|---|---|---|
| C0 integrity | pass | pass; rootR vs logged 4.1e-16; prefixes exact (0.0) | held |
| C1 d_SOAP D: j_k = k−7 at ≥ 90% | decaying | 92% at order 24, **88%** at 32 | missed (narrowly; the skips 11→13 and 18→20 are oscillation, §2) |
| C1 d_SOAP F | decaying | 92%, **88%** | missed (same) |
| C1 check-1 from 0, from d_SOAP, from lbmin: j_k = k | growing | 100%, 100%, 100% | held ×3 |
| C2 d_SOAP D | hlc | osc (5 rises above 1e-3; total −14.9% over K′ = 20..32) | missed |
| C2 d_SOAP F | hlc | osc (total −18.5%) | missed |
| C2 lbmin start | hlc | hlc | held |
| C2 pcg2 | flat ("derived") | osc (total −5.4%; rises up to +0.63%) | missed |
| C2 check-1 from 0 | hlc | osc | missed |
| C2 check-1 from d_SOAP | hlc | osc | missed |
| C2 check-1 from lbmin (2b; an expectation) | osc | osc | held |
| C3 count | pass at 4–6 of 7 | 2 of 7 | missed |
| C3 SSE of the selected model < ½ of M0's | expected | 6.88e-3 against 9.37e-3 | missed |
| C3 selected model: M3 at d_SOAP D, d_SOAP F and the two 2a check-1 points; M0 or M1 at pcg2 | as stated | M0, M0, M0, M0; M0 at pcg2. **M3 has the worst BIC at every point** | 1 held (pcg2), 4 missed |
| C4 top (sequence, position) share < 0.5 | pass | 0.167 | held (by its letter; see §2.3) |
| C4 ≥ 3 sequences to reach half | pass | 4 | held (same) |
| C4 the fastest sequence carries < 0.2 | pass | 0.167 | held (same) |
| C4 κ > 0.5 (reported) | expected | 0.844 | held |
| Branch | D2′ ~50% | D3 | missed |

My own probabilities point the same way, with only the C1 and pcg2 items missed outright:
- C0 pass ~95%: held.
- C1 decaying ~85%: missed, narrowly.
- C2 ≥ 6 of 7 at ~45%: failed, on my more likely side.
- pcg2 flat ~50%: missed.
- C3 overall pass ~35%: failed, on my more likely side.
- The §5 predictions are untested (not run).

## 2. Why it missed

### 2.1 What the data show

**(a) One function dominates, so the sum is coherent (C4).**
- The top (sequence, position) is (56, 0), with share 0.1666660.
- The "fastest sequence" (364) has the same share and the same ρ̂_32 (2.443865) to 7 digits.
- Position 0 sees only its own token: causal attention over one key gives softmax ≡ 1. So every sequence with the same first token has the **identical** position-0 read-out function.
- About 6 copies at 1/6 each means that one (token, position 0) function carries essentially all of n_32². Its ρ̂_32 (2.4439) equals the aggregate (2.4465) to 0.1%.
- C4 passed by its letter, because it counted sequences, not distinct functions. In substance it **refutes** §8's competing-terms reading. M3 never being selected agrees.
- With one function, the aggregation over 8.4M entries does not decohere the conjugate pair. The measured κ is 0.844, against the derivation's implicit κ ≈ 0.

**(b) Fast oscillation at the singularity's angle: L1, coherent.**
- **d_SOAP (D and F, near-identical profiles):** the second differences of log e_k alternate in sign with period about 2 and amplitude about 1.5. The M0 residual rms in log n_k is 0.40–0.44.
  - Period 2 means θ′ ≈ π/2: the dominant singularity is near the imaginary axis.
  - With κ = 0.84, n_k² swings by (1+κ)/(1−κ) ≈ 12, i.e. n_k by about 3.4.
- **lbmin start, pcg2, check-1 points:** the envelope picks every third index (j = 17, 17, 17, 20, 20, 20, 23, …; pcg2 13, 13, 13, 16, …). At the growing check-1 points the second differences repeat with period 3 (+1.3, −0.6, −0.7, …). So θ′ ≈ π/3.
- This is T2(f)'s mechanism. Its own bound gives a slope error up to 0.231·P at order 24 and 0.176·P at order 32, with P ≤ 0.347 (κ = 1): up to about 8% and 6% in ρ̂, of either sign. That is the size of the 24→32 changes, and it explains the C2 rises.
- Under period-3 peaks, the envelope is a staircase, so ρ̂_{K′} jitters as the window edges cross the stairs. C2's 1e-3 threshold cannot separate this from drift.

**(c) Slow beats from a complex ζ (my fix B2).**
- M2 (the Legendre pair) finds **complex ζ with Im ζ > Re ζ at every point**: ζ ≈ 0.04 + 0.445i (d_SOAP D/F), and u ≈ 0.055–0.095 with v ≈ 0.14–0.18 elsewhere. So k* = 1/|ζ| ≈ 2.2 (d_SOAP) and 4.9–6.5 (elsewhere).
- x = cosh ζ then lies near [−1, 1], so |P_k| beats with period about π/Im ζ: about 7 at d_SOAP, about 17–22 elsewhere.
- The beat envelope is visible in d_SOAP's second differences: small near k ≈ 8–12, 19–20 and 26.
- At the solver points the beat period exceeds W = 8, so the envelope does not cover it. A linear fit through part of one beat, extrapolated, gives ratios above 1. That is exactly C3's failure at pcg2 and the check-1 points: M0 predicted 1.016–1.022, against 0.96–1.00 measured.
- M2 lowers the RSS (d_SOAP D 2.90 against M0's 3.36) but loses on BIC. As an incoherent model it cannot carry the period-2/3 L1 term, which dominates the residual.

### 2.2 What my derivation fixes already explained, and what is new

| Fix | Did it explain the miss? |
|---|---|
| **B2** (complex ζ generic; a pair can raise ρ̂; dips not covered) | **Yes, in part:** the slow beats, pcg2's rises, and C3's ratio > 1 extrapolations at the growing points. **Its scale was wrong:** I put the dips at k ≈ 2.4 k* ≈ 72, using the derivation's [bench] k* ≈ 30. The measured k* is 2–6.5, so the beats are inside orders 0–32 |
| **B1** (row 3 does not occur) | **No. B1 was wrong at position 0.** There attention is linear (one key), so an LN output enters the residual stream linearly, and row 3 (+½-type, α = 3/2) exists. The 2b mechanism there gives row 3, not accumulation, since no softmax is singular at position 0. C4 shows position 0 dominates. I retract B1 as stated: it holds only at positions ≥ 1 |
| **B3** (K_rt > 32 follows from the measurement, not the model) | Unaffected, and reinforced: the measured 24→32 changes now have an identified cause, and they would recur at any order not long against the beat period |
| **New** | (i) The coherence comes from identical position-0 functions across sequences that share a first token, and one (token, position 0) dominates. (ii) The fast oscillation at θ′ ≈ π/2 and π/3 is L1 with κ ≈ 0.84. It was in the derivation (L1, T2(f)) but assumed averaged out everywhere except pcg2. (iii) C2's classifier is confounded by the envelope staircase |

**Is the "osc" reading at 5 of 7 points B2's complex-ζ case? Partly.**
- The step-to-step rises that set C2's class come mainly from the fast L1 oscillation (period 2–3, coherent), which is not B2.
- The slow modulation behind the 24→32 drift and the C3 failures is B2's complex-ζ beat.
- Both are present at every point. Both are strong only because one function dominates.

### 2.3 Classification of the miss

This is a **theory gap**, not a weak fact. The derivation, and my audit of it, missed two things:
- the causal-attention structure at position 0 (one key, so attention is linear and the softmax is trivial);
- the resulting duplication of identical functions across sequences, which keeps κ high.

The prediction relied on aggregation over N·T·V entries to decohere the oscillation. It does not, here.

## 3. What contract v3's revised derivation must change

1. **The path split by position (replaces L2′ and the catalogue's path rule).** At a position with one admissible key (position 0 under a causal mask), attention is linear and its softmax is analytic. So:
   - row 3 exists there;
   - 2b sources reduce to row 3 there, not row 4;
   - positions ≥ 1 keep L2′ as audited.
   Restore α = 3/2 in E0, δ and T3 for position-0-led points.
2. **Coherence as the leading case.**
   - Identical functions (the same first token, position 0) add coherently. Model n_k for one dominant function as |amp|·|η|^{−k}·k^{−α}·|1 + κ e^{i(2kθ′+φ)}|^{1/2}, times the Legendre factor |P_k(cosh ζ)| for complex ζ.
   - Make T2(f)'s bound the controlling error term.
   - Fix the C4-type criteria to count **distinct functions** (dedupe by first token at position 0).
3. **Complex-ζ pairs, generically.**
   - Drop the [bench] k* ≈ 30. The measured k* is 2–6.5, so L2.2's second-order location truncation must be checked at |ζ| ≈ 0.15–0.45.
   - Derive the beat period π/Im ζ, and the window W needed to cover it, or an estimator that models it.
4. **Drop the competing-terms reading of §8** as the main mechanism (M3 is never selected, and C4 rejects it in substance). Keep T2(g) as a property of the model.
5. **A new estimator to derive and score, E4:** a coherent fit (rate, α, θ′, κ, φ, and ζ) on the whole range, or the envelope with W ≥ the beat period and f chosen to span whole beats. Pre-register its predictions.
6. **C2 redefined against the oscillation bound,** e.g. a step change above T2(f)'s bound, instead of 1e-3, so the staircase does not set the class.
7. **Keep:** L1; L2.1–2.3, L2.5, L2.6; T2(a)–(e′); B3's restatement. Retract the B1 claim at position 0.

## 4. The order-128 run as a D3 diagnostic, and the 1% target

**Would it teach something the derivation needs? Yes, and it is the cheapest way.**
- At orders 0–32 the beat period at the solver points (17–22) is seen only about 1.5 times. The coherent model's parameters (θ′, κ, ζ) are then poorly identified, as the M2/BIC trade-off shows.
- Orders 0–128 hold about 6 beats at the solver points and about 18 at d_SOAP. The run would decide three things:
  - (i) whether the 24→32 drift is **beat phase** (ρ̂_K oscillating about a limit, bounded by T2(f)) or a **monotone approach** (prefactor or competing terms);
  - (ii) the W and fit range needed to cover the beats, which settles E4's design;
  - (iii) whether α ≈ 3/2 (row 3 at position 0) or ½ leads, from the slope trend across beats.
- It also scores the frozen PR predictions.
- Cost is about 4.4 min on one login-node GPU, plus a 40 s smoke, per contract v2 §5.

**My recommendation, in order:**
1. **No compute first:** decompose the existing full array (`d_soap_D_K32_full.npy`, numpy on CPU) by distinct function, i.e. dedupe sequences by first token. Confirm that one (token, position 0) function carries n_32², and fit the coherent model to that single function. This is permitted inside D3 as an explanation step, since it reads saved data.
2. Write v3's predictions for orders 48–128 from that fit and freeze them.
3. **Then ask the owner** for the order-128 run as a diagnostic. It changes no method, so it is a readout. The saved per-(sequence, position) norms let the dedupe be repeated at 128.

**The s_K table and the 1% target.**
- E1's prefactor bias at order 128 is α·s_128: s_128 = 0.01155 (decaying). That gives 0.58% for α = ½, **1.16% for α = 1** (the "1.1%"), and 1.73% for α = 3/2.
- Now that row 3 is back at position 0, E1 at 128 can miss 1% from the prefactor alone. Reaching 1% with α = 3/2 needs m̄ ≥ 1.03·1.5/ln 1.01 ≈ 155, i.e. K ≈ 215.
- The coherent oscillation adds a slope error of up to 0.046·P at order 128 (Σ|m|/Σm² = 1056/22880 over 64..128), about 1.6% at κ = 1.
- So **E1 cannot be trusted to 1% at any order we would run.** The 1% target is reachable only with a prefactor-free, oscillation-aware estimator (E2 extended to E4, with W covering the beats). Otherwise δ must be raised to about 2–3%, as a number for the owner to approve in 1b.
