# Theory audit: A1 stage 1a contract v3 (2026-11-28)

Auditor: theory (charter §7). Item: `calib/proj/A1_stage1a_contract_v3.md` (stage 1a: SOAP's root-test radius, 4 starts, interior solves only; edge solves deferred). Read: CHARTER (§2–3, §7), AUDIT_RUBRIC, BEST_STEP (§0, §3–6, §8–9), USER_RULES (B, D), WORKER_GUIDE, my v2 verdict `active/audits/v2_theory.md`, `active/audits/v2_consolidated.md`, `knowledge/soap/FACTS.md`, `theory/` (DESIGN, TOOLS by grep), `STATUS.json`, `tf_check.py` (`radius`, `taylor`), `bench/series.py`, `bench/stepgap.py` (`cg`, `rate`, `line`, `ceiling`, `main`). No runs, no edits outside this file, no sub-agents.

```
VERDICT: BLOCK  (hard items failing: R-H1, R-H8)
R-H1:  FAIL — in 1a the edge is never searched, yet branch (a) names d* from an interior stationary point and
       concludes "edge solves are not needed". Theorem 6.1 is necessary only (BEST_STEP §8, "That Theorem 6 or 7
       is sufficient" not proved); v2 fix 1 required "lowest over all starts, interior AND edge". Also, in the
       predicted branch (b), the lowest feasible point found is not labelled a stand-in (finding 1)
R-H2:  PASS — R from the root test on D at K_rt 24/32; SOAP's step root-tested on D and F; lbmin is "the radial
       projection onto the linearised edge", source attribution "labelled an estimate"; R never questioned
R-H3:  PASS — root test stated as "[truncation: finite-K_rt estimate of a limsup; K_rt a parameter: 24 and 32]";
       window, width 8, floor, LN eps stated; Cauchy products cut at the same order; the GN start is a start only.
       v2 finding 2 (aggregate edge gradient) no longer applies: no 1a number depends on the envelope gradient
R-H6:  PASS — Theorems 5, 6.1, 3.1, §5.1, §4/§8 cited; measurement contract; tolerances owner-approved
       (wording points in improvements 4–5)
R-H7:  PASS — measurement that answers F2's open question at this state; no new method; MALA deferred and recorded
R-H8:  FAIL — predictions are numbers, but the cost is internally inconsistent: the root-test count "about 16"
       contradicts item 3 (rho_hat every 25 iterations on 4 runs of up to 300 iterations, at both orders for the
       interior test: up to ~104 evaluations, ~2e14 flops), because the contract never says whether a run stops
       when it leaves R (finding 2)
R-H11: PASS — "1 seed (5), 1 state, preliminary" on every number; stage-2 consequences provisional until seeds 6, 7
R-H14: PASS — A1 has no movement history in STATUS.json; v3 is a new content version (scope cut by owner decision)
R-H4, R-H5, R-H9, R-H10, R-H12, R-H13: N/A (not scored by this auditor)
R-S1:  PASS — no misuse of "mode"; Gauss–Newton not called curvature
R-S2:  PASS with a note — worker's basis for rho_F <= rho_D is not a theorem (D, F disjoint; improvement 3)
R-S3:  PASS — one state, one node, no extra agents
Required fixes (for BLOCK):
1. (R-H1) No d* label in 1a. A passing lowest-L_D interior point is "lowest interior stationary point found
   (candidate for d*; edge not searched)". Branch (a) reads: "an interior candidate exists; 1a does not decide
   whether the closure of R holds a lower point; the owner decides on 1b with the bracket data of fix 2".
   In every branch, the lowest feasible point found, if it is not that candidate, is "lowest found (stand-in)".
   "Feasible point" = a start or a checked iterate with rho_hat_D > 1 at both K_rt = 24 and 32.
2. (R-H8) State the rule when a run leaves R (recommended: stop at the first check with rho_hat_D(24) <= 1,
   confirmed at 32; record the bracket = last feasible and first infeasible check with L_D at both), state the
   orders evaluated at each check, and recount root-test evaluations, flops and wall time from that rule.
```

## v2 findings: fixed or no longer applicable

The table's rows are my v2 required fixes; the columns say whether v3 meets them and where.

| v2 fix | Status in v3 | Evidence |
|---|---|---|
| 1. Naming: d* = lowest over all starts, interior and edge, and passes its check | Met for the interior part; **reopened** by the scope cut (finding 1) | v3 Scope 3 "Naming (fix 2)". With no edge candidates, "lowest" is over interior points only, and branch (a) then skips the edge |
| 2. Branch (b) reads "SOAP near the best step" only if D sufficient | No longer applies | No 1a branch reads "SOAP is near the best step"; sufficiency deferred to 1b |
| 3. Aggregate edge-gradient claim, residual at both orders | No longer applies | No edge solve. The smoke test exercises the envelope gradient once, for 1b timing only (improvement 7) |
| 4. Cost about 10x low | The edge-solve cost is gone; a **new** count error replaces it (finding 2) | Cost section |
| Improvements 3–7 (branch d, parameters, rho_hat frequency, autograd memory, lbmin label) | Met | Decision rule (d); "The root test"; Scope 3; smoke reports; Scope 2 |
| Improvements 1–2 (g ≈ max r_u; Euler defect) | No longer applies (edge only) | – |

## Findings

**1. Branch (a) names the best step without searching the edge (R-H1).** Theorem 6.1 says an *interior* best step has zero gradient. It is a necessary condition. BEST_STEP §8 lists its sufficiency as not proved, and L_D (cross-entropy, no penalty, 82 144 weights) is non-convex. A point that passes the interior check and is the lowest of 4 interior runs is therefore a candidate. It is not shown to be J*'s minimiser on the closure of R. In v2 this was acceptable only because edge candidates entered the "lowest" comparison (v2 fix 1). In 1a they do not. So:
- the label d* would be given to a point never compared with the edge;
- branch (a) then drops the edge solves on that label, so the comparison never happens;
- the theory itself (§4) says that for cross-entropy without a penalty the infimum is typically approached at the edge or at infinity.

This is the rubric's R-H1 failure type: a stand-in named as the reference. There is a second gap. In the predicted branch (b) the contract reports "the lowest feasible point found" but gives it no label. It is a stand-in and must be named as one. The minimal fix is required fix 1. It costs nothing, since it changes labels and the reading of branch (a), not the run.

**2. The cost has no stopping rule behind it (R-H8).**
- Item 3 says: L-BFGS up to 300 iterations, with ρ̂_D every 25 iterations and at the end. The interior test needs ρ̂_D > 1 "at both orders".
- If runs continue to 300 iterations, that is 13 checks × 4 runs × 2 orders, about **104 evaluations**. At the contract's own 1.3e12 / 2.3e12 flops per evaluation (order 24 / 32), that is about **1.9e14 flops for the run checks alone**. At 4–9e10 flop/s it takes about 40–80 min, against the stated "16 evaluations, 3e13 flops, 10–20 min". The total is then about 3.2e14 flops, about 1.2–2.2 h, against the stated 1.5e14 flops and 1–1.5 h.
- If runs stop when they leave R, "about 16" is plausible. But then the L-BFGS line (4 × 300 iterations) is about 4–10× too high.

Either way one of the two lines is wrong, and the contract does not say which rule it runs. The rule also decides what the "lowest feasible point found" is, and the bracket it gives is what the owner needs to decide on 1b (fix 1). The 3-hour smoke gate limits the damage. But R-H8 asks for the cost to be written correctly before the run, and in v2 I failed the same item for the same kind of internal contradiction. Required fix 2.

## Improvements (non-blocking)

1. **The cap of the pcg2 line search.** "With its line search on D" does not say what bounds it. `stepgap.py` `line` uses the grid [1e-4, 1]·smax with smax = 0.999/r_lin, scored on F. State it here: the linearised edge on D, scored on D. Otherwise the start may lie well outside R. The start's ρ̂_D is reported either way.
2. **The L-BFGS line search.** Torch's L-BFGS has no line search by default. State `line_search_fn="strong_wolfe"` and the history size. Monotone descent is what makes the last feasible check the lowest feasible point of a run.
3. **ρ̂_F ≤ ρ̂_D is not a theorem here.** The max over sources (Theorem 3.2–3.3) is monotone only for nested data sets, and D and F are disjoint. With 2× the sequences, F is more likely to hold the extreme source: about 2/3 for a single dominant source, higher for a smoothed max. Reword the worker's basis as "likely (extreme-value), not implied".
4. **Theorem 6.1's hypotheses.** "An interior point of R … met" is what the check tests, not a hypothesis that holds. Add that Theorem 6.3 does not exclude an interior optimum here: the logit kernel has rank ≤ P = 82 144, far below the 1024·32·256 ≈ 8.4e6 outputs, so it is not invertible.
5. **Homogeneity of ρ̂.** It is exact for the true radius (Theorem 3.1). For the estimator it is approximate, because the window maximum weights orders by s^j. Nothing in 1a uses it, so say "approximately".
6. **Indexing of the port.** "k ∈ [K_rt/2, K_rt]" implies K_rt + 1 coefficients (orders 0…K_rt). `radius` uses `arange(K//2, K)` on whatever it is given, so feed both functions the same array and state its length. The 0 start gives ρ̂ = ∞ (`radius` returns `inf`): the port must too, not NaN.
7. **The envelope gradient in the smoke test** is for 1b's timing only. Its correctness (v2 finding 2) stays open for 1b. Say that no 1a number depends on it.
8. **Branch (d), "large".** Give the number, or say that the spread is reported without a threshold.

## Theory admin's prediction (CE, θ_150, seed 5, rate 0.025; revises the carried-over v2 numbers)

Basis labels:
- **[T]** BEST_STEP or theory;
- **[F]** knowledge facts (one seed; mostly rate 0.02 and another harness, so indicative only);
- **[C]** classical estimate outside BEST_STEP.

Every number is 1 seed, 1 state.

### P1. SOAP's own step against R

The rows are the reported root-test quantities for d_SOAP. The columns give the predicted central value, the predicted range, and the basis.

| Quantity | Central | Range | Basis |
|---|---|---|---|
| 1/ρ̂_D(d_SOAP), K_rt = 24 | 0.32 | 0.25–0.40 | [F] F2 `edge_lin` interpolated to step 150 ≈ 0.26; ×1.25 for rate 0.025; ×0.8 for root test over linearised (F2: 0.24/0.30); ×1.1–1.3 for D (1024 sequences) over the batch (32); ×1.06 for the smaller LN bias at order 24 than at order 8 [C] |
| 1/ρ̂_D(d_SOAP), K_rt = 32, ÷ the value at 24 | 1.007 | 0.995–1.01 | [C] a branch point gives \|P_k\| ~ k^(−1/2) ρ^(−k), so the slope over [K/2, K] overestimates ρ by about 1/(2k̄): 2.9% at 24, 2.1% at 32. If a pole binds the ratio is 1.000 |
| 1/ρ̂_F(d_SOAP) ÷ 1/ρ̂_D(d_SOAP) | 1.02 | 0.97–1.08; > 1 at ~75% | [T] max over sources; [C] extreme value over 2× disjoint data (improvement 3) |
| Branch (c), ρ̂_D(d_SOAP) < 1 | not triggered (~97%) | – | the above |
| Source type that sets the radius (linearised) | LayerNorm variance ~55% (LN-attn0 or the final LN at a low-variance token) | tanh pole ~25%, softmax ~20% | [T] §9: the transformer's radius was set by a LayerNorm variance; [C] parameter-free LN with ε = 1e-6 |

### P2. The 4 starts

The rows are the starts. The columns are L_D at θ+d, the one-step decrease on F (L_F(θ) − L_F(θ+d)) in nats, the same decrease ÷ SOAP's, and ρ̂_D at K_rt = 24.

| Start | L_D(θ+d) | Decrease on F (nats) | ÷ SOAP's | ρ̂_D |
|---|---|---|---|---|
| 0 | 2.95 (2.8–3.1, i.e. 1.52–1.68× floor) | 0 | 0 | ∞ (exactly; zero coefficients) |
| d_SOAP | L_D(θ) − (3–8)e-3 | 5e-3 (3–7e-3) | 1 | 2.5–4 (central 3.1) |
| lbmin | L_D(θ) − (0.35–0.8) | 0.45 (0.3–0.7) | 90 (60–130) | 1.18 (1.05–1.33); feasible at both orders ~85% |
| pcg2 (line search on D) | L_D(θ) − (0.3–0.7) | 0.40 (0.25–0.6) | 80 (55–115) | 1.05–1.4 if the cap is the linearised edge (cap binds ~65%) |

Basis for each row:
- **L(θ_150):** [F] F1c end loss 1.3604× floor at step 600, plus F6's per-step decrease of about 6e-3 near step 105, summed over the remaining decaying steps; [C]. This is a low-confidence absolute level. |L_D(θ) − L_F(θ)| ≤ 0.03 (sampling).
- **SOAP's decrease:** [F] F6 5.95e-3 at step 105, rate 0.02; F3 frac 0.5–1.0.
- **lbmin:** [F] F8 107 at rate 0.02, divided by about 1.2 for SOAP's larger step at 0.025. On D the decrease is 5–30% larger than on F (fitted on D) [C]. Its ρ̂_D is 0.999 of the linearised edge on D times the F2 root-test/linearised ratio (0.77–0.8 at order 8, about 0.85 at order 24).
- **pcg2:** [F] F8 pcg2_L 93 against lbmin 107 at the same state. If its line search is uncapped (improvement 1), the start is outside R at ~70%.

### P3. Interior solves (L-BFGS on L_D from each start, float64, cap 300)

- **No interior candidate: ~90%.** Every run reaches a check with ρ̂_D < 1 while |∇L_D|/|∇L_D(θ)| is still 0.03–0.6, far above 1e-4.
  - [T] Theorem 6.1 needs a stationary point of L_D inside R, and Theorem 6.3 neither forces nor forbids one (improvement 4). §4: without a penalty, CE's infimum is typically approached at the edge or at infinity.
  - [F] F8: lbmin, the gn_L CG peak and pcg2 all saturate at nearly the same capped decrease (107, 108, 93), which is what a binding cap gives.
  - [C] 82 144 weights against 32 768 sampled labels: the unconstrained L_D descends far below what R allows.
- **First check with ρ̂_D < 1:**
  - from lbmin and pcg2: at iteration 25 (~80%);
  - from 0 and d_SOAP: at iteration 25–75 (~75%).
  - [C] Full-batch float64 L-BFGS reaches a lbmin-sized decrease (0.4–0.8 nats) within tens of iterations.
- **The worker's prediction "all 4 runs leave R before the gradient test": agreed (~85%).**
- **L_D at each run's first infeasible check is below L_D(lbmin) (~80%).** So the edge is not excluded by 1a, which is why fix 1 matters.
- **The lowest feasible point found:**
  - the lbmin start ~55%;
  - a checked iterate (iteration 25 or 50) of the 0 or d_SOAP run ~40%: the root-test R is larger than the linearised R by about 1.15–1.3 along these directions;
  - an interior stationary point ~5%.
  - So the worker's "a start" holds at about 55–60%.
- **Spread of the lowest feasible L_D over the 4 runs:** 20–60% of lbmin's decrease. It is set by where the every-25 sampling lands before the edge, not by solver failure. No run-off is expected [T §4; C: data not separable in the features].

### P4. Root-test port and stability

- **`rootR` against `radius`:** agreement at 1e-13 or better (~98%) [C: the same float64 least-squares fit].
- **Branch (e) is not triggered (~90%):** ρ̂_32/ρ̂_24 is 0.99–1.00 if a LayerNorm variance binds, and 1.000 ± 0.005 otherwise (P1).

### P5. Smoke test (N = 64 and 128, 3 iterations) and projection

- **Time per ρ̂ at N = 64:** 2–10 s at K_rt = 24 and 4–18 s at 32. At this size the Python Cauchy-product loops in `series.py` dominate, not the flops [C]. With the gradient it is 3–5× longer.
- **Peak GPU memory with the gradient at K_rt = 32, N = 64:** 1–6 GB [C: about 33 orders × about 0.3 MB of activations per sequence and order, plus the saved recurrence partials].
- **Projected pilot time:**
  - 1.2–2.2 h if the runs continue to 300 iterations with both orders at every check;
  - 0.5–1.0 h with the stop-on-exit rule.
  - Under the 3-hour gate at ~85%. My central projection is above the contract's 1–1.5 h if the runs continue (finding 2).

### P6. Branch outcome

| Branch | Probability |
|---|---|
| (b) no interior candidate | ~85% |
| (a) an interior candidate (under fix 1, still not named d*) | ~5% |
| (e) ρ̂ unstable | ~5% |
| (c) SOAP's step outside R | ~3% |

The table's rows are the decision-rule branches; the column is my probability for each. Branch (d) is reported alongside the others; whether it triggers depends on the threshold it lacks (improvement 8).

After the run I record which of P1–P6 held. Three misses would change how the reference is read, and each becomes an `active/` task "why the theory missed":
- an interior candidate that is lowest (P3);
- ρ̂_D(d_SOAP) < 1 (P1);
- ρ̂ unstable from 24 to 32 (P4).
