# Theory admin (instance 3): gate note for proposal P2 (A1 stage 3: information against operator at CE θ_150 and θ_500)

Checked: `$SCRATCH/hn_logs/held/active_admin/proposals/P2_stage3_decomposition.md` md5 bc40ed5fb7d670a1589f45f37d3f4ca3 (rev 2). Theory: BEST_STEP Theorems 5, 9, 10, 12 and §7, §8; DESIGN O1, O3. Facts: F3, F4, F6, F8, F12, F16, F17, F18, F19.
Calibration: PASS this session (`held/theory_admin3/calibration.md`).

R-H0a: PARTLY_ANSWERED
ROW: FAIL
QUOTE FILE: $SCRATCH/hn_logs/held/active_admin/proposals/P2_stage3_decomposition.md
QUOTE: If I ≥ 3·max(O, 0) at both states, the next design contract targets memory.
QUOTE FILE: $SCRATCH/hn_logs/held/active_admin/proposals/P2_stage3_decomposition.md
QUOTE: the operator gain O = dec_F(I0, P1) − dec_F(I0, P0).

## 1. R-H0a: what the theory answers
- **Not decided:** the sizes of the four corners at these states. They are one-step quantities at given states, which no statement gives in closed form, so they are measured. Correctly stated.
- **Answered:** the validation item at θ_150. The proposal correctly drops it, citing F19 and DESIGN §1, verbatim: "As $k\to\infty$, $\Phi_k$ converges on $R$ to $\bar J$ up to an additive constant". The order-2/3 ladder is dropped for the same reason (CAL31).
- **Answered, in direction: the operator corner at noisy information.**
  - DESIGN O1 defines the order-1 operator on the conditional-mean gradient, verbatim: "$d_{\rm GN}=-G^{+}\bar g$, with $G=\Psi^\top\Psi/n$ and $\bar g=\Psi^\top\bar E/n$ the filtered gradient".
  - BEST_STEP Theorem 12, verbatim: "the noisier a mode's reading, the less the step follows it".
  - So −G⁺ applied to SOAP's m (corner I0, P1) is O1's operator on an unfiltered reading. G⁺ amplifies the reading's noise in small-λ modes, which the theory says a step should follow least.
  - The theory predicts the sign of the effect: an operator gain measured at I0 is held down by the information. O, as defined, is therefore a lower bound on what the operator direction can give, and "I ≫ O" is partly built in by measuring O at noisy information. This bears on the decision rule (R-H00 below).

## 2. R-H00: FAIL
- **What the proposal states:** the decision (memory or operator next), the precision (a factor 2 on I and O), the effort (small to medium) and the stop rule.
- **The problem:** the rule's main effects are taken in one fixed order. I is measured at SOAP's operator (P0) and O at SOAP's information (I0). With four corners a, b, c, d = (I0,P0), (I1,P0), (I0,P1), (I1,P1), the other order gives I′ = d − c and O′ = d − b. The proposal's own prediction puts a large interaction (d − b) − (c − a) at 70%.
- **Check with the proposal's predicted midpoints at θ_150** (a 5e-4, b 0.04, c 0, d 0.075):
  - as written: I = 0.0395, O = −5e-4, so "memory";
  - symmetric average: I = 0.057, O = 0.017. That gives I/O = 3.4, against the rule's 3, at the boundary.
  - With my midpoints (§3) the order-averaged split is also near 3–4 at both states.
- **So:** the decision can flip on the bookkeeping order rather than on the data, while the precision asked (a factor 2) is finer than that ambiguity. The decision is not served at the precision it needs, and it is biased toward "memory" by construction (§1).
- **No new run is needed:** all four corners are measured anyway.

## 3. Prediction (dec_F in nats at s_A, 1 seed, CE; before the run)
**Basis.**
- Theory gives the directions:
  - Theorem 12 with O1: c is held down by noise in m;
  - Theorem 10.4: d is the order-1 full-data step, close to the order-1 rung.
- Facts give the sizes:
  - F18 and F19 at θ_150: SOAP at s=1 3.2356e-4; d_(1) 0.08980; region lows 0.091–0.106;
  - F3: SOAP gets 0.5–1.0 of its line optimum mid-run;
  - F8 (older, linearised cap, rate 0.02): soapP_L / gn_L = 70 / 108 at CE 150 and 29 / 41 at CE 500, with pcgB 1/2/8 iterations = 13.6 / 10.7 / 7.3 × SOAP at CE 150 and 3.5 / 2.2 / 1.3 at CE 500;
  - F4: m's noise energy is 0.20 of the batch gradient's;
  - F16: s_A > 1 late.

| corner | θ_150 (90% range) | θ_500 (90% range) |
|---|---|---|
| a (I0,P0) SOAP's direction at s_A | 4.5e-4 (3e-4–9e-4) | 1.0e-3 (4e-4–3e-3) |
| b (I1,P0) SOAP's P on g_D | 0.050 (0.025–0.070) | 0.012 (0.005–0.03) |
| c (I0,P1) −G_D⁺ m (CG 250) | 1.5e-3 (−5e-4–6e-3) | 5e-4 (−5e-4–2e-3) |
| d (I1,P1) −G_D⁺ g_D | 0.083 (0.06–0.10; ≤ the region's lows) | 0.020 (0.008–0.05) |

- **c against the proposal:** F8's 8-iteration GN on the batch gradient still gave 7.3× SOAP at CE 150, and m is less noisy than the batch gradient (F4). So I predict c is positive at θ_150, not ≈ 0. It is still far below b.
- **The rule as written:**
  - θ_150: I ≈ 0.050, O ≈ 1e-3, so memory (90%);
  - θ_500: I ≈ 0.011, O ≈ −5e-4, so memory (80%).
- **Order-averaged split:**
  - θ_150: I ≈ 0.066, O ≈ 0.017 (ratio 3.9);
  - θ_500: I ≈ 0.015, O ≈ 0.0037 (ratio 4.1).
  - P(ratio ≥ 3 at both states) = 55%.
- **Interaction** (d − b) − (c − a) > 0 at both states: 85%.
- **Side by side:** −G_D⁺ g_D at s_A against d_(1) (0.0898): within ±20% (75%).

## 4. Row items
- **R-H1: PASS, with a note.**
  - The corners are named stand-ins ("never d*"), and F18/F19 objects are side by side only.
  - Note: corner c applies O1's operator to SOAP's m, not to O1's filtered ḡ. Name it "O1's operator on an unfiltered reading" so that c is not read as "the GN operator".
  - CG at 250 iterations is a truncation of G⁺ with its iteration count stated. Report the CG residual at each corner.
- **R-H2: PASS.** The region is "{ρ̂₃₂ > 1}", the root-test estimate of R, with its error (2–9%) stated, and never called R.
- **R-H2a: PASS.** The root test's 2–9% error is far inside the factor-2 precision.
- **R-H2b:** N/A.
- **R-H3: PASS.** Order 1 for P1; root-test order 32; CG iterations as a parameter; the order remainder reported as a stand-in.
- **R-H6: PASS** (a measurement, not a design). It cites Theorems 5, 10 and 10.4, O1, O3, and the facts.
- **R-H7: PASS.** The F13/F18 11% difference is stated and within a factor 2. The 191 s root-test anomaly has a stop rule (60 s).
- **R-H8: PASS.** Numeric predictions; cost ≤ 1.2e13 flops and ≤ 15 min per state; it answers the stated priority question the next design needs; no bar.
- **R-H11: PASS.** 1 seed, 2 states, CE only, preliminary. It sets priority, with F17's caution stated.
- **R-H14: PASS.** A1 stage 3 is new; no loop.
- **R-H0** (Needed? block and Lookups): present and accurate.

## 5. Required fix (minimal)
1. **R-H00.** State the split so that the decision does not depend on the bookkeeping order. Either:
   - rule on the order-averaged main effects, I = ½[(b − a) + (d − c)] and O = ½[(c − a) + (d − b)], with the interaction reported; or
   - require the rule's verdict to hold under both orders, and otherwise "both kept, ratio from the averaged split".

   Name corner c as O1's operator on an unfiltered reading (the R-H1 note). The text is changed only; no new run.

---
# Delta audit, rev 4 (P2 md5 fec1e4c63e4ecaf48ce4381c38ec4896)
- **R-H00: PASS.** The rule uses the order-averaged I and O, reports the interaction and both fixed-order verdicts, and splits effort in the ratio I:O near the threshold. So the bookkeeping order no longer decides the outcome.
- **R-H1 note:** applied. Corner c is named "O1's operator on an unfiltered reading", and the CG residuals at 64 and 250 iterations are reported as a truncation parameter.
- **My predictions are unchanged:** P(averaged ratio ≥ 3 at both states) 55%; interaction > 0 at both 85%.
- **Other row items:** unchanged (PASS).

R-H0a: PARTLY_ANSWERED
ROW: PASS
QUOTE FILE: $SCRATCH/hn_logs/held/active_admin/proposals/P2_stage3_decomposition.md
QUOTE: information effect I = ½[(b − a) + (d − c)];

---
# Delta audit, rev 5.2 (P2 md5 d40099b3a7e38f27ab4fcbf8df7f9fa2; theory admin 3)
- **R-H00: PASS.** The decision is now the effort split I : max(O, 0), from the order-averaged I and O, averaged over the two states. No decision rests on the 3. QUOTE: "No threshold constant is involved." The order-averaged split, the reported interaction and the two fixed-order verdicts are kept. Rev 5's items 11–15 are compute and text, outside my row.
- **Non-blocking:**
  - (i) State whether "averaged over the two states" averages I and O in nats or averages each state's share. In nats, θ_150 dominates, since its decreases are about 4× larger. With my numbers both give about the same split.
  - (ii) The precision line still says "near the threshold ... the third branch". Reword it to the proportional split: a factor of 2 on I and O moves the memory share by about ±0.1 at a ratio of about 4.
- **Prediction restated for the new rule** (corners unchanged, see the first audit):
  - order-averaged I/O: 3.9 at θ_150, 4.1 at θ_500;
  - memory share I/(I + O) ≈ 0.80, 90% range 0.6–0.95, by either averaging;
  - P(O ≤ 0 at both states, so all effort to memory) = 10%;
  - P(I ≤ 0 at both) < 2%.
- **Other row items:** unchanged (PASS).

R-H0a: PARTLY_ANSWERED
ROW: PASS

---
# Run scoring (SWARM_SETUP §2b, R-H2b0; theory admin 3)
Details in `$SCRATCH/hn_logs/held/theory_admin3/P2_after_run.md`.

SCORED: a1s3_smoke | smoke passes; one root test ≤ 60 s | A1S3 OK; root test 1.70 s; peak 3.0 GB | held | smoke criteria
SCORED: a1s3 (memory share, nats) | 0.80 (0.60–0.95) | 0.954 | missed | narrow; O at θ_150 is edge-bound (ESTIMATORS E8) and corner c is not a G⁺ solve (CG residual 3.41)
SCORED: a1s3 (memory share, shares reading) | 0.80 (0.60–0.95) | 0.927 | held |
SCORED: a1s3 (P(O ≤ 0 at both states)) | 10% | O > 0 at both | held |
SCORED: a1s3 (corners) | 8 corner ranges (P2_after_run.md §1) | 6 of 8 in range | missed | corner a θ_150 4x high (SOAP gets 0.17 of its line optimum there; F3 was a weak basis); corner c θ_150 just above its range (stand-in)
SCORED: a1s3 (interaction X > 0 at both states) | 85% | θ_150 −0.0070, θ_500 +0.0064 | missed | edge binding at θ_150

R-H0a: PARTLY_ANSWERED
ROW: PASS

## Routing fix (DEBTROUTE format) — theory_admin:tm5 (fork), 2026-11-30
a1s3 is gate-counted as missed (its last counting line, L122, the interaction X; L118 and L121 also missed) and had no routing line. R-H2b, per-step causes first:
- (i) Target: the memory/operator split's O term at θ_150 compares rays inside a region that binds (theory/ESTIMATORS.md E8): three of four corners sit on the edge of the root-test estimate, so O and X measure how far each ray can go, not the operator.
- (ii) Estimator: corner c is not a G⁺ solve (CG residual 3.41; ESTIMATORS E9: SOAP's m has a null-space component of G) — a stand-in.
- (iii) Readout: the nats and shares readings differ (0.954 vs 0.927); corner a's range rested on F3, a weak basis.
- (iv) Code: no bug found; the null-space fix (project m onto range(G)) is recorded at theory/ACCOUNTS.md (5, addendum).
Explained at theory/ACCOUNTS.md (5) and (5, addendum); the open questions moved to P5/P7/D3 (operator effect at states where the cap does not bind). No current decision reads A1 stage 3's numbers.
MISS-ROUTED: a1s3 | no task: explained at bs_optimizer/theory/ACCOUNTS.md (5) and (5, addendum) — edge-bound corners at θ_150 (ESTIMATORS E8) and corner c not a G⁺ solve (E9); A1 stage 3 is done and no current decision reads it
