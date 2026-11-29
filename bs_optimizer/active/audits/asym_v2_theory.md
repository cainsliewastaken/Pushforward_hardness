# Theory delta audit: A1-T-asym contract v2 (2026-11-28)

Auditor: theory (charter §7). Item: `calib/proj/A1-T-asym_contract_v2.md`. This checks my v1 fixes 1–3 and anything new in v2 (`asym_v1_theory.md`). No code was run.

```
VERDICT: PASS
R-H3:  PASS — fixes 2 and 3 met (below)
R-H6:  PASS — fix 1 met (below)
R-S2:  PASS — "outside R under H-lc", "not a certificate", stated in T2(c), C2, D1, D2 and §9
R-H1, R-H2, R-H7, R-H8, R-H11, R-H14, R-S1, R-S3: PASS — unchanged from v1, or improved
```

## My v1 fixes: met or not

The rows are my v1 fixes, split into their parts; the columns say whether v2 meets each part and where.

| v1 fix, part | Met in v2? | Where |
|---|---|---|
| 1. Row 2 split: 2a (last-block MLP tanh, only path through the final LN) is a clean pair; 2b (every softmax pole, and tanh poles of blocks that are not last) gives essential or accumulating singularities at the next LN's induced zeros | Yes | L2′, catalogue rows 2a and 2b |
| 1. H-far fails by construction for 2b, not offered as a hypothesis; T1 and T3 not applicable where 2b leads or lies within the gap | Yes | L2′ (2b), T1, T3, l.140 and l.163 |
| 1. A ≠ 0 is a generic hypothesis (H-A), the v1 argument dropped; residue (W₂ + η₀U₂)_{:,j}/z′_j(η₀) stated as complex; the A = 0 case listed | Yes | L2; row 2a′ |
| 1. The "no tanh or softmax pole is a read-out singularity" claim restated | Yes | l.115 |
| 1. Each point's case from its top source; the lbmin-run check-1 point is 2b | Yes | §4 |
| 2. Non-dyadic rounding check, with a prediction and a stated tolerance | Yes: s = 1.1 and 3; predicted ≲ 5e-12 at order 128; tolerance 1e-9, with an exclusion rule | §5 (ii) |
| 3. ρ̂ < 1 means "outside R under H-lc", H-lc is a hypothesis not verifiable at any finite order, C2 and §5 are consistency checks only; the counter-case is noted | Yes | T2(c), L2′ counter-case, C2, D1, D2 |

The v1 improvements are also applied: the α = 3/2 row (1.1589 and 1.0977, which match my numbers), scored blind predictions, C3 labelled out-of-sample in k, the meaning of a flat pcg2, the dtype note before §5, 7 points with 8 tests, and the reverse-Turán citation with the Theorem 3 corollary.

## New in v2: soundness

- **L2 corollary:** "G′ fails when both induced zeros lie outside |η₀|". Correct: the pole is not a read-out singularity, and no Theorem 3 source attains the maximum rate there.
- **2b covered against open:** the singularities' existence and location are exact under H-A; their modulus is open; the radius is at most about min|η′±|. This is correctly stated.
- **Cost:** 6 × 25.6 + 51 + 26 + 30 = 261 s, about 4.4 min. Correct.
- **Non-blocking: blind predictions at the 2b point.** The scored blind predictions include the lbmin-run check-1 point (2b) "under the derived estimator", but v2 gives no derived estimator or K_rt there. Either score that point under E1 only, labelled as an expectation (24 + 4 = 28 scored, with the derived-estimator count out of 24), or state in the predictions file what "derived estimator" means at a 2b point. The 21-of-28 threshold should follow.
- **Non-blocking: the 2b "oscillating" assignment** in C2 is an expectation, not a derivation, since 2b has no derived form. It is consistent with the counter-case (a concave factor can make ρ̂ rise with K). Label it as an expectation.

## Prediction changes

As in v1, except:
- **C2** (as v2 assigns classes: pcg2 and the 2b point oscillating): at least 6 of 7 in their assigned class, about 45%. pcg2 flat is about 50%.
- **Blind predictions:** at least 21 of 28 hits at |ln error| ≤ 1% for the derived estimator, about 40%. The ρ̂_128 ranges are kept: d_SOAP on D 2.39 (2.33–2.44), on F 2.38 (2.30–2.44), the lbmin start 0.87 (0.82–0.91), pcg2 0.835 (0.82–0.85), the check-1 points 0.19–0.20.
- **Rounding check (ii)** passes at 1e-9 at all orders up to 128: about 95%.
