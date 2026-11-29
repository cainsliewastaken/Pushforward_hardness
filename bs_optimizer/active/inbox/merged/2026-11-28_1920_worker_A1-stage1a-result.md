# A1 stage 1a: result (worker submission, 2026-11-28)

**Run:** pilot of contract v5, `$SCRATCH/hn_logs/bso_A1s1a_pilot/`.
- Commit dccb369, clean tree, PROVENANCE UNCHANGED, A1S1A OK, VALIDATION PASSED (19 norm-vector and 2 full-array radii agree with `tf_check.radius` to 1e-10; full-array vs saved norms 1.3e-15).
- login39, A100 80GB PCIe, image ef965abd…; check_repro on login39 at 19:09 (end/floor 1.3642). Wall time 94 s.
- Smoke runs: `bso_A1s1a_smoke` (crashed at start on an import-listing bug, nothing measured; fixed in dccb369) and `bso_A1s1a_smoke2` (passed). Smoke outputs go to no inbox.

**Every number: 1 seed (5), 1 state (CE θ_150, published SOAP, rate 0.025), preliminary.**

## The state
- Held-out loss at θ_150 is 3.050065, identical to F1c's log (relative difference 0). SOAP's internal step is 149 before call 151 and 150 after.
- On D (1024 sequences): L_D(θ) = 3.041658, |∇L_D(θ)| = 0.15668. On F (2048): L_F(θ) = 3.045327. D and F share no sequences.

## 1. SOAP's own step against R (root test; [truncation: K_rt = 24, 32])

The rows are the sets; the columns give ρ̂ and 1/ρ̂ at each order, and the 24→32 change.

| Set | ρ̂ at 24 | ρ̂ at 32 | 1/ρ̂ at 24 | 1/ρ̂ at 32 | change 24→32 |
|---|---|---|---|---|---|
| D | 2.5602 | 2.4465 | 0.3906 | 0.4087 | −4.4% (within 5%) |
| F | 2.6182 | 2.4514 | 0.3819 | 0.4079 | −6.4% (over 5%: flag (e)) |

- **Branch (c) is not triggered:** SOAP's step is inside R on D and F, at about 0.4 of the distance to the edge along its own direction.
- **Source that sets the radius** (linearised per-source rates, an estimate): on D, the tanh poles of block 1, then block 0, then the softmax of block 1; on F, the tanh poles of block 1, then the softmax of block 1, then the tanh poles of block 0 (W1). LayerNorm variance is not among the top three on either set.
- **SOAP's one-step decrease:** 3.6157e-4 nats on F. On D the loss rises by 1.3e-5, from 3.041658 to 3.041670 (W2). The sign is resolved because the loss is evaluated in float64 (the code at the logged md5).

## 2. The four starts

The rows are the starts; the columns are L_D, the decrease on F, that decrease ÷ SOAP's, ρ̂_D at both orders, and feasibility (ρ̂_D > 1 at both orders).

| Start | L_D | Decrease on F (nats) | ÷ SOAP's | ρ̂_D 24 | ρ̂_D 32 | Feasible |
|---|---|---|---|---|---|---|
| 0 | 3.041658 | 0 | 0 | ∞ | ∞ | yes |
| d_SOAP | 3.041670 | 3.616e-4 | 1 | 2.560 | 2.447 | yes |
| lbmin | 2.831298 | 0.10764 | 297.7 | 1.0125 | 0.9184 | **no** (and the 24/32 gap is 9.3%: flag (e)) |
| pcg2 | 2.878948 | 0.09401 | 260.0 | 0.8389 | 0.8394 | **no** (stable) |

- **pcg2:** after 2 PCG iterations the relative residual is 1.03. The line search on D took the end of its grid (s = smax = 0.355, "hi"), i.e. 0.999 of the linearised edge.
- **lbmin fact (K4 definition):** the decrease on F at ceiling's step on D, capped at 0.999 of the linearised edge on D (no line optimum, no line search on F), ÷ SOAP's own decrease on F: **297.7** (0.10764 nats). Rate 0.025, ceiling seed 31003. *Not the F8 quantity*; a stand-in, not an R-bounded optimum; A6 may reuse it only if A6 adopts this definition.
- **Starts built at 0.999 of the linearised edge (W3):**
  - pcg2 lies outside the root-test R, stably (ρ̂_D 0.839 at both orders).
  - For lbmin it is **undetermined**: ρ̂_D is 1.0125 at order 24 and 0.918 at order 32, a 9.3% gap. That is branch (e), the root test not stable at this point. It is not feasible by the definition (both orders > 1).

## 3. Interior solves (L-BFGS, float64, blocks of 25 iterations)

Precision: the logged `default_dtype` float32 is torch's global default only. At commit dccb369, `run_lbfgs` builds its parameters from `th64` (float64), and the losses, gradients and series are float64 (`d64`, `F64`).

The rows are the runs; the columns are the first check, L_D there, the gradient ratio, ρ̂_D at both orders there, and the bracket's inner point.

| Run | First check | L_D at check 1 | \|∇L_D\|/\|∇L_D(θ)\| | ρ̂_D 24 | ρ̂_D 32 | Inner point |
|---|---|---|---|---|---|---|
| from 0 | 1 (25 iterations, 28 evaluations) | 2.2653 | 0.714 | 0.2072 | 0.2010 | the start (check 0) |
| from d_SOAP | 1 (25, 29) | 2.2693 | 0.540 | 0.2076 | 0.2042 | the start (check 0) |
| from lbmin | 1 (25, 30) | 2.1592 | 0.541 | 0.2096 | 0.2018 | none (start not feasible) |
| from pcg2 | not run | – | – | – | – | none (start not feasible at 24) |

- Every run left R in its first block (ρ̂ ≈ 0.2, i.e. about 5× beyond the edge), with the gradient far from the 1e-4 test.
- **No interior candidate. Branch (b).**
- **Lowest found (stand-in):** the zero step, L_D = 3.041658. Among the points tested (the 4 starts and one check per run), no certified feasible point lowers L_D below θ itself, and SOAP's step raises L_D on D by 1.3e-5 (W3). Points between a start and its first check were not tested.
- **Spread** of the lowest feasible L_D over the runs with an inner point: 1.3e-5.
- **Run-off diagnostic** (size of the change, at the first check): head 13.5, hb 1.17, whole step 23.8 (from 0). SOAP's step: head 0.47, hb 0.062, whole 1.26.

## Flags
- (e) SOAP's step on F (6.4%);
- (e) the lbmin start (9.3%);
- (b) no interior candidate.

## What this does and does not show (the worker's reading; hypotheses, for the admins)
1. **The 1a design cannot locate the edge.** Every bracket is (start, check 1). The edge along each L-BFGS path lies inside its first 25 iterations, and the lowest certified point is a start. The bracket data the owner was to use for 1b therefore say only "between the start and 25 iterations". This is a measurement-design finding, not a result about the best step.
2. **The linearised edge overstates R along the pcg2 direction** (ρ̂ 0.84 at 0.999 of the linearised edge, stable at both orders). Along lbmin the root test is not stable (1.01 at 24, 0.92 at 32), so it is undetermined there. Nothing follows about F8's steps, which are at another state and rate (W4).
3. **Withdrawn** (theory admin, after-run). The 24→32 instability is not tied to the distance from the edge: pcg2, also at the linearised edge, is the most stable point (0.06%), while SOAP's step on F at ρ̂ ≈ 2.6 shows 6.4%. It depends on the direction (theory task A1-T-asym).
4. **SOAP's decrease at this state is small** (3.6e-4 nats on F, an increase on D). So the ÷-SOAP ratios (×298, ×260) are large partly because the denominator is small.
