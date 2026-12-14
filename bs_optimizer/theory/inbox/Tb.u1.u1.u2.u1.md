# Tb.u1.u1.u2.u1: Muon's conditional and joint multipliers on cross-entropy (states 150 and 500)

Drafted by the theory expert's dispatcher fork (job 20261214-114221_Tb.u1.u1.u2.u1_draft_2af3). Opened by difference 1 of `bs_optimizer/records/facts/tbu1_ce.json` (task Tb.u1, fact DF102): Tb.u1.u1.u2 read the MSE output only. Decided from saved output: no run, no code. Muon is a reference point measured to understand a scale effect; no ranking. HEAD 7f3c57b1.

RULINGS (BEST_STEP, verbatim, the ones this task touches):
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (L21)
- "Anything about more than one step or about the final loss." (L191, §8, not proved)

## Restatement
DF102 records, as arithmetic no task has read, that on CE the order-1 Muon multiplier with the aux part taken is negative, and that the joint Muon multiplier is 1.09 at state 150 and 0.42 at state 500, where MSE's is near 1. The task asks what these mean, and whether they change a run or a design. The link to the end-loss-tuned rates is not part of it: it stays with R8.

## Decision (R-H00)
Next decision: whether the CE multipliers need a run, or change a design's scale rule (one scale or one per group; a rate taken from Muon), or neither.
Precision: the sign of each conditional multiplier; for the joint Muon multiplier, the range over which the order-1 decrease stays within 5 % of the joint optimum (5 % is the two-scale bar of contract Tb.u1); a yes or no on each revive trigger.
Effort: small (arithmetic on saved output; CPU, seconds).
Result: **neither.** No run.

## Needed? (R-H0a–c)
R-H0a theory: partly. The one-step dependence on one group's rate with the other part taken is an identity (`theory/THEORY.md:724`) and it is read on MSE only (`theory/THEORY.md:733`).
R-H0b knowledge: partly. The CE slopes, curvatures, cross term, two-scale step and the arithmetic are recorded (`knowledge/facts/DF102.md:18`, `knowledge/facts/DF102.md:25`, `knowledge/facts/DF102.md:26`); no record says how sharply the loss fixes the joint Muon multiplier.
R-H0c closed: not_tried. The Tb row of `closed/INDEX.md` is a task done at (c), not a research closure.

## Premise (R-H0p): one multiplier of one part is not one object
Symbols local: d = d_μ + d_a, a_x = −g·d_x, c_xy = d_xᵀG d_y **[truncation: order 1, R dropped, kernel at θ, CE to order 2]**; s̄_x = a_x/c_xx (part alone); z = c_μa/√(c_μμ c_aa); q = √[(a_a²/c_aa)/(a_μ²/c_μμ)] (square root of the aux part's alone decrease over Muon's). Slopes and curvatures are on set A (full information, not predictable); multipliers are on the call's decayed rate.

Identities **[exact for Φ₁]**:
- other part taken at 1: s_{μ|a} = s̄_μ − c_μa/c_μμ (Proposition 5.12c);
- both free: s_μ* = s̄_μ(1 − zq)/(1 − z²), s_a* = s̄_a(1 − z/q)/(1 − z²);
- with s_a re-optimised, the order-1 decrease at s_μ is D* − ½c_μμ(1 − z²)(s_μ − s_μ*)², D* the joint decrease. *Proof:* complete the square in s_a, then in s_μ.

## Reading (arithmetic on DF102; MSE columns from DF85 for comparison)
| | CE 150 | CE 500 | MSE 150 | MSE 500 |
|---|---|---|---|---|
| alone s̄_μ / s̄_a | 1.486 / 0.449 | 1.332 / 0.669 | 1.559 / 0.630 | 1.495 / 0.608 |
| other taken: Muon / aux | **−0.086** / 0.315 | **−0.220** / 0.506 | 0.099 / 0.421 | 0.294 / 0.428 |
| z, q | 0.459, 1.035 | 0.503, 1.549 | 0.553, 1.068 | 0.465, 1.050 |
| joint, order 1: μ / a | 0.989 / 0.316 | 0.393 / 0.605 | 0.920 / 0.438 | 0.976 / 0.432 |
| joint times the real-line factor: μ / a | 1.09 / 0.35 | 0.42 / 0.65 | 1.11 / 0.53 | 0.87 / 0.38 |
| order-1 gain of two scales over one | 0.092 | 0.005 | 0.032 | 0.050 |
| s_μ within 5 % of D* (order 1) | 0.54 to 1.43 | −0.15 to 0.93 | 0.43 to 1.41 | 0.52 to 1.43 |

1. **With the aux part taken, the Muon part's order-1 best multiplier is below 0 at both CE states**: c_μa exceeds a_μ, so the aux step has already used up the slope along d_μ, and adding any of d_μ raises Φ₁. This holds with the aux part held at 1 only. With the aux part shortened it turns positive (s_a < a_μ/c_μa = 0.945 at 150, 0.858 at 500), and at the joint optimum it is positive. So it does not say the Muon part is useless. The aux part with Muon taken is below 1 too: both parts are long, as on MSE; "the Muon part is shorter than its line optimum" holds with the aux part held at 0 only.
2. **Why the joint Muon multiplier is 0.99 at 150 and 0.39 at 500 [order 1].** z is in one range at all four state-losses (0.46–0.55). What differs at CE 500 is q: the aux part's alone decrease is 2.4 times Muon's (q² = 2.40), against 1.07–1.14 at the other three, so zq = 0.78 and 1 − zq is small.
3. **How sharply one step fixes the Muon multiplier [order 1].** Within 5 % of D* the Muon multiplier moves by ±0.45 (150) and ±0.54 (500) on CE, ±0.45 to ±0.49 on MSE. The two CE ranges, 0.54 to 1.43 and −0.15 to 0.93, overlap over 0.54–0.93: a common multiplier there is within 5 % of D* at both CE states (the CE 500 common multiplier, 0.565, is in it). A multiplier near 1 is not: with the aux part re-optimised it costs about 6 % of D* at CE 500 (5.8 % at 0.976, 6.1 % at 0.989, 6.3 % at 1; MSE 150's 0.920 is still inside, at 4.8 %). The order-1 gain of two scales over one at CE 500 (0.005) is measured against the common 0.565, not against 1. These are order-1 values (CE joint 0.99 and 0.39), without the real-line factor.
4. **Real-loss check (saved, set F).** At s = 1, order 1 on A predicts dec(d) − dec(d_a) = −7.4e-3 (150), −6.1e-4 (500), read −6.9e-3, −6.0e-4; dec(d) − dec(d_μ) = −2.76e-2 (150), read −2.82e-2. At 500 the last is predicted +4.9e-5 and read −5.4e-4; no SE of the difference is saved (se of dec(d) 4.4e-4), so whether the conditional aux multiplier at CE 500 is above or below ½ is **not resolved**.

Not derived **[open]**: why a_μ, c_μμ, c_μa and q take these values at these states (Muon's own path). No decision reads them.

## Reading rule and revive triggers
Closed as decided from saved output. No design takes a rate or a per-group multiplier from Muon; a design reads its scale at each state from the line optimum (Theorem 2.4) under the edge of R, and a design that does set two rates reads them jointly or conditionally with the flat range stated, never each part alone. DF102's outcome C stands: no per-group candidate and no "one scale" conclusion on CE.

The one-step ratios and the end-loss-tuned rates are different objects (BEST_STEP §8); R8's end-loss part and R11 stay **requested**. Triggers as in `theory/THEORY.md:732`: T2 (a design contract sets two coupled rates for different parameter groups) not met; T3, T4 (BENCH2 per-problem Muon tuning) not met; T1, T5 cannot fire. This task adds none.

## Done means
This note is signed and Tb.u1.u1.u2.u1 closes from the saved output. For `theory/THEORY.md`, under Proposition 5.12c: the joint-multiplier identity, the flat-range identity, and readings 1–3 with their scope. For knowledge: the table as arithmetic on DF102 and DF85 (preliminary, 1 seed, 2 states, order 1), beside DF102. Both records carry reading 3 in these words: a common Muon multiplier in 0.54–0.93 is within 5 % of D* at both CE states, and a multiplier near 1 costs about 6 % of D* at CE 500 (order 1, aux part re-optimised).

Scope: seed 5, states 150 and 500, one step, preliminary.

## Recompute (CPU, seconds)
Inputs: a, c of d_μ and d_a and c_μa from DF102 (`$SCRATCH/hn_logs/bso_Tb/u1_ce/results.json`, md5 3c309935; `$SCRATCH/hn_logs/node/tbu1_ce.log`, md5 6a09b5db) and DF85; real-line factors are the log's s_two (1.10021, 1.07669; MSE 1.20265, 0.886605). The formulas are the three identities above; range: s_μ* ± √[0.1 D*/(c_μμ(1 − z²))]. The draft's numbers were computed this way on a login node (stdout only).

## Lookups
Theory relied on: Theorem 2.4; Proposition 5.12c. Facts: DF102, DF85, DF84. Tried before: Tb.u1.u1.u2 (MSE), Tb.u6, Tb.u6.u1 (the link, deferred). Assets reused: Tb.u1's CE output. Movement: a new statement on how sharply one step fixes a two-rate split; no stuck loop.
