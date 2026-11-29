# Theory delta audit: A1-T-asym contract v3 (2026-11-28)

Auditor: theory (charter §7). Item: `calib/proj/A1-T-asym_contract_v3.md`. Read against my after-run record (`asym_after_theory.md`), my derivation audit (`asym_derivation_theory.md`), `asym_check/check.json`, and `bench/yardstick_seq.py` (`draw`, l.78–88: first token uniform, causal `MASK`). I ran no code.

```
VERDICT: BLOCK  (hard items failing: R-H8, R-H3)
R-H6:  PASS — the position split, coherence, complex zeta, the B1 retraction at position 0, B3, the minor edits:
       all met (table below)
R-H3:  FAIL — T2(f')'s bound is a factor of 2 loose, and §6's numbers inherit it (R2); E4w's validity
       condition is not stated (improvement 1)
R-H8:  FAIL — S1 / C2-128 and the §7 rule apply a covered-beat bound at points where v3's own T2(f') gives no
       bound (R1); §6's option-(ii) gate depends on PR3's hit count, not on E4w's stability (R2)
R-H1, R-H2, R-H7, R-H11, R-H14, R-S1, R-S3: PASS
R-S2:  PASS, after the R3 labels
```

## My required changes: met or not

The rows are the changes I required; the columns say whether v3 meets each and where.

| Required change | Met? | Where |
|---|---|---|
| Path split by position: at position 0 attention is linear and the softmax trivial; row 3 restored there only; 2b at position 0 split | Yes. One precision is missing (improvement 2) | §2.1, §2.2 |
| Coherence as the leading case: one position-0 function, identical copies; κ; C4-type criteria count distinct functions | Yes (M-coh; D0's dedupe) | §1, §2.3, §3 |
| Complex ζ generic; a beat-covering estimator; the [bench] k* dropped | Yes: E4w (W₄ = 24 ≥ the longest beat, 22) and E4c (pencil); measured k* used | §2.4, §2.5 |
| §8's competing-terms reading dropped; T2(g) kept with the sign fixed and 2.3% | Yes | §2.5 |
| C2 judged against T2(f′); the 1a C2 result read as uninformative, without re-scoring | Yes | §2.4 |
| B3: K_rt > 32 from the measurement | Yes | §2.5 |
| Check L2.2's second-order location at \|ζ\| ≈ 0.15–0.45 | Not addressed (improvement 3) | — |

Checked:
- c_L = Σ\|m\|/Σm² = 3/(2M+1) = 3/L; the values 0.231, 0.176, 0.120, 0.0909, 0.0612 and 0.0462 are correct.
- G: 256(1 − (255/256)^1024) = 251.3, correct.
- The E4c angles π/2 ± 0.445 (= 1.126, 2.016) and the modulus ratio e^{0.08} = 1.083 follow from M2's ζ and the period-2 oscillation, and are consistent with the product form of M-coh (the fast factor e^{−ikπ/2} times the beat cos(0.445k)).

## Required fixes (for BLOCK)

**R1. S1 (C2-128) and the §7 rule use a covered-case bound where none exists.**
- v3's own T2(f′) says that when a beat period exceeds W, P has no bound. That is the case for E1 (W = 8) at the four solver points (beats of 17–22).
- S1 still uses P = 0.347 at all six 2a points, and §7 sends "S1 fails at ≥ 2 points" to D3 as "M-coh incomplete". Under M-coh itself, S1 can fail at the solver points by uncovered beats.
- **Fix:** score S1 with E1 only at the covered points (d_SOAP on D and F). At the solver points, score it with E4w (W₄ = 24), using a bound derived for W₄ or the stated measured P_{W₄}. Restate §7's S1 branch accordingly.

**R2. §6 and §7: the option-(ii) gate and E1's numbers.**
- (a) Option (ii) requires "E4w at least 14 of 18 PR3 hits **and** stability ≤ 1%".
  - PR3's ρ_∞ = ρ̂^{E1}_32·e^{−½s₃₂} inherits E1's order-32 oscillation error. By T2(f′) that is up to about 3% even when covered (after (b)) and unbounded at the solver points, against a 1% hit tolerance.
  - So the hit count mostly tests the order-32 input, not E4w. E4w could be stable to 1%, which is what 1b needs, and still fail the gate.
  - **Fix:** gate option (ii) on E4w's measured stability (|ρ̂^{E4w}_96/ρ̂^{E4w}_128 − 1| ≤ 1% at ≥ 5 of 6) plus the corrected S1. Score PR3's hits as a test of the theory, separately.
- (b) **T2(f′) is a factor of 2 loose.**
  - The covered-envelope modulation is one-sided: log e_k lies in [peak trend − ½ log 2, peak trend]. A constant shift does not change the slope, so the error is at most c_L·P/2.
  - Corrected values: 4.0% at order 24, 3.05% at 32, 0.80% at 128. E1's worst case at 128 is then **about 1.4%** (α = ½) and **2.5%** under H-3/2, not 2.2% and 3.3%.
  - "E1 cannot be guaranteed to 1% up to 128" still holds. But the δ numbers offered to the owner change: option (i) becomes "δ about 1.5–2.5%".
  - My after-run record made the same factor-of-2 error (1.6%); I correct it here.
- (c) §6 must say plainly that the covered case applies only at d_SOAP (beat 7.1 ≤ 8). At the solver points, which are like the edge points 1b will certify, E1 has **no** bound, only a measured spread. So option (i)'s δ is unbounded exactly where 1b operates, unless §5's measured spread is used and labelled as such.

**R3. D0's predictions: label what is blind.**
- G ∈ [245, 256] is derived blind (uniform first token, `draw` l.84).
- **m\* = 6 and the share ≥ 0.999 are read from C4's output** (0.1666660 ≈ 1/6). They are consistency checks of the dedupe reading, not blind predictions.
- The E4c predictions reuse M2's ζ from the same coefficients, so they are cross-method consistency on the same data.
- Label them so. D0's pass rule may stay as it is, since it tests the identity of the copies, which C4 did not.

## Improvements (non-blocking)

1. **E4w's validity condition.** E4w is exact on M-coh only if the fit range holds at least about 2 beat periods: K/2 ≥ 2π/Im ζ, i.e. K ≳ 84–90 at the solver points (v ≈ 0.14–0.15) and K ≳ 28 at d_SOAP.
   - At K = 64 the solver points' range (32..64) holds 1–2 beat peaks. The argmax within the range then selects range endpoints that are not peaks, and with fewer than 3 distinct points E4w gives NaN.
   - State the condition. Expect misses at K = 64 at 4 of the 6 scored points (4 of 18 scores).
2. **Row 3 at position 0 carries a row-4 companion.** The LN_m (and later LN) of an h holding a −½ term has its own induced zeros η₁ + ς±², where LN_m's output blows up. tanh then accumulates there.
   - So row 3 always comes with row-4 points at the induced locations. H-3/2 must cover every downstream LN (LN_m, later LN_a, LN_f), not only LN_f.
3. **L2.2 at \|ζ\| ≈ 0.15–0.45.** The second-order truncation of Q is marginal at \|ε/η₀\| ≈ 0.45. The Legendre form is exact for its model function, but whether the real LN_f zeros form "an L2 pair around the tanh1 pole" at that separation is untested.
   - E4c's free eigenvalues do not depend on it. Say so, and let D0's E4c moduli and angles test it.
4. **S2 and S3 expectations.** S2 can fail by the oscillation sign: E1's oscillation error at 128 (up to 0.8%) exceeds the α = ½ prefactor bias (0.58%), so 6 of 6 is optimistic. S3 is sound: the functions are identical, and the chance that one of D's roughly 5 missing tokens is nearer is about 2%.

## My predictions

**D0.**
- G ∈ [245, 256]: ~97%.
- m\* = 6: ~90%.
- Dominant share ≥ 0.999 at k = 32: ~90%; ≥ 0.99 at k = 24: ~80%; ≥ 0.9 at k = 16: ~65%.
- D0 passes: **~85%.**
- E4c (Q = 4): \|arg λ\| within ±0.2 of 1.13 and 2.02, ~60%; ρ^{E4c} ∈ [2.30, 2.45], ~70% (central 2.38).

**§5 (if run).**
- E1 at order 128: d_SOAP on D 2.38 (2.33–2.43); F within 0.5% of D (S3) at ~90%.
- PR3/E4w hits ≥ 14 of 18: **~20%** (the order-32 input error, and improvement 1).
- E4w stability ≤ 1% (96 against 128) at ≥ 5 of 6: ~35%.
- S1 (as v3 wrote it): holds at d_SOAP D/F ~85% each, and at each solver point ~50%.
- S2: 4–5 of 6.
- Likeliest outcome: option (i), with the corrected δ of about 1.5–2.5% at covered points and a measured spread elsewhere.
