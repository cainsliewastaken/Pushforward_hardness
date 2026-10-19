# A per-mode optimizer that is stable with respect to its own movement (theory note, 2026-10-18, revision 4)

Status: **theory plus first measurements.** The polynomial step (section 10) is built (`optimizer/poly_step.py`, `swin_kalman.py
--poly`) and has been trained once from a stored checkpoint (10.8). Swin on 2D turbulence is the target setting, but nothing below
depends on the architecture. Terms as in `paper/notes/THEORY.md` (training kernel, stage, stage identity, Taylor radius, chain, moving
frame, rotation remainder, sharpening, edge of stability). "Toward the rough end" = small eigenvalue, "toward the smooth end" = large;
positions on a continuous spectrum, not groups. a = eta lambda is a mode's step times its eigenvalue.

**How to read this note.** The "Current status" block below is the state of the method now and supersedes any earlier text it
conflicts with. Earlier sections are kept as the record of how the method was reached; stale passages carry an inline
"[Superseded: ...]" flag pointing to what replaced them.

## Working rules for this note and its experiments (user, 2026-10-18)

0. **The design goal (fixed; any implementation that breaks it must say so).** Each mode gets its own step size, set from its own
   curvature, so that no mode crosses its minimum: the edge-of-stability bounce is removed and the basis the method works in is
   stabilised, which the multi-mode model of training needs. Every mode moves the full Taylor-radius size unless its remaining error can
   be cleared in less: rough modes are not shrunk by their eigenvalue (that is gradient descent's spectral bias, the reason this
   optimizer exists). The hand-set damping mu of sections 4 and 10 broke the second half of this; the stiff-end control (10.8: no sign
   alternation, top held below Lambda) satisfies the first half.
1. **Understanding before running.** Every run answers a stated question, after checking existing data (rule 2).
2. **Check existing data before proposing a measurement.** Before asking to run anything, search this note, GRADIENT_FLUCTUATION_FACTS.md,
   OSCILLATION_BY_OPTIMIZER.md, CHAT_MESSAGES.md and the `$SCRATCH` run folders (`swin_long24`, `poly/`, `polymu/`, `polyfork/`, `kx_tests/`,
   `swin_twin2/`) for data that already answers it, and cite it. Propose a run only for what is missing, and say what is missing.
3. **Write every finding into this note when it is made,** and correct or flag every passage it contradicts (the Current status block
   first). A finding found again should already be here.
4. **Exact products only** for curvature (section 9.1); **batch noise is not the limit** unless a measurement says otherwise (section 12).
5. **Cost after correctness:** a cheap method that does not do what is designed is worth nothing.

## DECISION (user, 2026-10-19): the per-mode optimizer line is stopped

Training goes back to SOAP + Kalman (paper/notes/KALMAN_PLAN.md). The decisive measurement was 17.23: SOAP with the top modes taken
exactly (refreshed every 25 steps), everything else identical including the cooldown, is stable but only ~1 % ahead per step on both
seeds, at ~8x the cost per step; the criterion set before the run (> 3 % on both seeds) was not met. The established findings are
collected for the paper in paper/notes/PER_MODE_OPTIMIZER_FINDINGS.md. The text below is the record.

## Current status (2026-10-18, revision 4; read first)

- **Method.** The step is a fixed nonnegative-residual (shifted Chebyshev) polynomial in the true Gauss-Newton operator, applied by d
  exact forward-mode products per step on the step's batch: Delta theta = -c q(G) g, with g the raw minibatch gradient (10.2, as run in
  10.8). There is no basis, no stored curvature, no momentum and no filter.
- **Stored curvature fails** (9.1). Every representation of G tested fails (per-layer Kronecker, exact layer blocks, exact top-k plus
  Kronecker, corrected Kronecker); the directions that break it are cross-layer and collective. Sections 3 (per-mode condition), 5
  (carried factors) and open questions 1 and 4 are about stored representations and are superseded by 9-10.
- **Products must be exact** (9.1). The central-difference J v used before section 9 underestimates curvature (top eigenvalue 194 exact
  vs 180; Kronecker top a 51.4 vs 25.5-26.7). Every top-a value from that product (sections 0-1, open question 1, facts note F13 and F14)
  is biased low and waits for a recheck. SOAP's position against its momentum edge is not settled (F14).
- **Guarantee** (10.2, 10.7). 0 <= a(lambda) <= 1 for every eigenvalue of the step's batch G in [0, Lambda]. Outside [0, Lambda] a mode
  grows exponentially in d; on other data the map does not hold exactly (route A's 1.33). Lambda = 1.5 x a power-iteration estimate,
  which is a lower bound. At these checkpoints the top's batch spread is +-0.5 % and the step's products find the top (fork), and in
  training the top stayed at 194-199 against Lambda ~ 290, so the risk did not arise. **NEEDS WORK: the norm guard is not in
  poly_step.py yet** (CHAT_MESSAGES, open).
- **Degree.** About 2 sqrt(Lambda / mu) for ~10 % accuracy (d 20 at mu = 0.01 Lambda, d 60 at 0.001 Lambda). Below about 4 Lambda / d^2
  every mode moves at one step size.
- **Training (10.8, seed 3, 600 steps from SOAP 24k).** No sign alternation at lags 1-10 in any decile: **the per-mode oscillation is
  gone, without a filter.** Stable: no halving, stage error median 0.006 (maximum 0.018) against a limit of 0.1. It stalls at validation
  0.00223-0.00228 against the SOAP cooldown's 0.00139, at about 22x the cost of a SOAP step (3.2 s against 0.145 s).
- **Batch noise is not the limit** (section 12). An 8x gradient batch left the stall unchanged. The noise-floor reading of 10.8 and the
  motivation of the filter as a noise remedy (sections 0, 6, 10) are withdrawn. The filter is not part of the current method; whether a
  filter is useful as a model of the deterministic per-mode dynamics is open (the unfiltered one-step prediction did worse than zero).
- **The stall, open (NEEDS WORK).** (a) The damping mu = 0.01 Lambda ~ 2.9 freezes the rough end (a = c lambda / mu for lambda << mu;
  measured eigenvalues reach 1e-4). The stage error is far below its limit, and the fork's `stage_curv.py` (be99d2b) found 0.010 / 0.015 /
  0.022 at mu = 0.01 / 0.003 / 0.001 Lambda (d 20 / 37 / 64): the kernel's change over a step does not bind. **Tested (13.2):** lowering
  mu to 0.001 Lambda in training helps a little (validation 2.02 -> 1.87e-3 over 200 steps) but leaves ~89 % of the residual below
  lambda ~ 0.01; SOAP's cheap steps drain that end faster per unit time. One fresh degree-342 step down to lambda ~ 0.01 lowers held-out
  loss by 12 % at once (curvature on 256 pairs; on 32 pairs half of the gain is batch overfitting). (b) Too little lift: in this project feature learning is the growth of the eigenvalues (THEORY 8, 20(iv)); the top did not move
  in training (194-199), the rough end was not measured.
- **Edge of stability** (section 11). Its speed benefit is a global-step effect, subsumed by the polynomial on the linear model of a stage
  (not shown in measured progress). The real risk is laziness: fitting the current kernel so efficiently that the residual driving the
  lift is removed (open question 9).
- **Cost.** 23 products per step, 3.2 s per step on an A100, about 0.14 s per product (~1 SOAP step each).
- **Why SOAP drains the rough end faster (13.2, existing data).** Not by larger per-step motion there: its per-step rate at the rough end
  (~1e-3 in its basis) is comparable to the polynomial's below mu (~5e-3), and its momentum gives slow modes no rate gain. It takes
  ~25-60x more steps per unit time (0.145 s against 3.5-9 s). Its advantage is throughput; the polynomial's products buy exact control
  of the stiff end, which holds ~7 % of the residual.
- **Design under discussion (section 14).** Resolve the rough end as deep as is predictable and affordable: a smooth step-size function
  F_t(lambda) = min(c / lambda, delta / sigma_g(lambda)) (not hard bands; the clip rule itself is not a function of G), deflation of the
  stable top to move the resolution down, and refresh by measured staleness, with cost against cache accuracy as the deciding trade-off.
- **Current target: per-mode steps set by measured response (section 17, design, nothing run).** No representation of the kernel
  can carry stability: its error lands on whichever mode it represents worst (17.1), and the exact route of 15 does not scale. Each
  mode's effective step size a_k is measured from its own gradient response (free from consecutive gradients, or exact from one extra
  same-batch gradient), estimated by a per-mode Kalman filter, and steered to a_k = c: raised while below (rule 0, rough modes not
  damped), cut on a flip, capped by the Taylor radius, with a power-iteration backstop for collective directions. Basis: cheap per-layer
  Kronecker as in SOAP; cost about a SOAP step plus 8 bytes per parameter. First check (17.7 M1): does the measured a_k predict flips.
- **Superseded as the target: the rough subspace (section 15).** As built it does not do what rule 0 asks. Ritz vectors are resolved
  (res <= 0.1 theta) only down to theta ~ 0.1-1 (342 Lanczos steps, 256 pairs), and below that each one is a lump; stepping a lump at
  c / theta is a hidden damping. Handing the rough end to a polynomial on the deflated operator was proposed and rejected (15.2: a floor
  again). The design (15.3, user): an adaptive frontier. Modes whose error is removed are kept and re-stepped every step, the search for
  new modes runs on what is left, and the basis reaches further into the rough subspace as training removes error, limited by compute,
  by re-injected error and by batch noise, not by a damping or a floor. Each mode has its own edge of stability: stepped at its own rate,
  it stops oscillating once its error is removed.
- **Deferred: the curvature expansion (section 16, derivations).** The linear model's own Taylor radius makes rough-end progress per step
  ~ lambda / ||f''[u, u]|| (16.1); lift directions (negative curvature of H_r outside the resolved range) for what lies below the
  frontier. The curvature-expanded step of 13.4 gained ~4 % over 200 steps, all from re-weighting linear directions.
- **Next direction (section 13, derivation, untested).** A Kalman filter on the parameters (EKF): the step is the polynomial step on
  the preconditioned operator P^1/2 G P^1/2 with the damping set by measured uncertainty, and P (diagonal in fixed parameter
  coordinates) updated by the Kalman covariance recursion. Per mode a = lambda_P / (lambda_P + mu_R) in [0, 1); in steady state the rate
  goes from lambda to ~ sqrt(lambda) toward the rough end. The current polynomial step is the isotropic special case (P = p I), and its
  spectral-bias floor is that isotropy.
- **First check of that direction (13.1): negative for a diagonal P.** 57-70 % of the batch residual's energy sits below 1e-5 x the top
  eigenvalue for P = I, diag(G)^-1/2 and diag(G)^-1 alike; a preconditioner cannot change the kernel's range. **Most of the remaining
  error is in directions the current kernel barely represents, so it can only be removed by the kernel changing (the lift, i.e.
  feature learning). Open question 9 (how the step grows the kernel along the residual) is now the central question.**
- **Reaching the rough end within the kernel (13.2, fork).** Per unit time the cost has to follow where the residual is: the
  degree-20 step spends its products on the stiff end (~7 % of the residual). Next test (built, `cachestep.py`): cache the Ritz pairs of
  one big solve (256 pairs, 342 products) and reuse them for later steps at no product cost; measure how much of a fresh solve's held-out
  gain survives, how fast it decays, and the kernel drift on the cached directions. This addresses only the part of the residual above
  ~1e-5 x the top; 13.1's unreachable part needs the lift. **Result:** the cache does not go stale (Ritz drift <= 2.4 % over 20 steps);
  at mu = 0.1 one refresh plus 20 free cached steps gives -15.7 % held out, at mu = 0.01 only -8.2 % (the smallest Ritz values fit each
  batch). **[Rule 0: these arms use the damping c / (theta + mu) and so carry spectral bias by construction; the result is not a
  recommendation. It shows the one-batch Krylov basis is batch-specific at its rough end, so the basis construction is being rechecked
  first (13.3).]**
- **Basis construction under rule 0 (13.3, fork).** With 256 curvature pairs a 342-step Lanczos basis is reproducible across independent
  data down to theta ~ 1 (~0.005 x the top: overlap 0.997-1.000, all converged); below it no pair converges and the basis is set by the
  start vector (random against gradient start: overlap <= 0.06), though the curvature along those vectors transfers (within 6 %). Rule 0
  can be carried by such a basis only down to ~0.005 x the top.
- **Map.** Sections 0-8: the per-mode design with a stored basis (record; partly superseded). 9: representation fails, exact products.
  10.1-10.6: basis-free polynomial step. 10.7: fork's audit. 10.7b: noise-against-curvature check and smoke. 11: edge of stability,
  literature. 10.8: first training comparison and the gradient-batch addendum. 12: batch noise is not the limit. 13: EKF on the parameters; 13.1:
  diagonal preconditioners; 13.2: the mu sweep, one big step, caching (fork); 13.3 basis construction; 13.4 expanded step in
  training. 14: rough-end design. 15: the rough subspace, adaptive frontier (current target). 16: lift directions (deferred). 17: per-mode steps by measured response (current target).

## History

Revision 2 added section 6 (momentum and the Kalman gain) after the fork's review; the fork then added the measured result under open
question 1. Revision 3 applied an independent audit (prediction sign, citations of Theorems 17 and 55, trust-region claim, norm of the
gap-free bound, overstatements) and flagged the coupled-top condition (section 3). Section 9: the central-difference products
underestimate curvature; every stored representation fails. Section 10: the basis-free polynomial step (no flip or ringing for any mode of
the step's batch inside [0, Lambda]). 10.7: the fork's audit of section 10 (degree, Lambda risk). 10.7b: the noise check and the harness
smoke. Section 11: the edge-of-stability literature. 10.8: the first training comparison and the gradient-batch addendum. Section 12:
batch noise consolidated. Revision 4 (2026-10-18): a second independent consistency audit of the whole note; current-status block,
inline supersession flags, corrected numbers (cost ratio, degree, resolution floor, CG example inputs).

## 0. The idea

1. Every mode gets its own step size, set from its own eigenvalue so that the mode moves toward its minimum without crossing it.
2. [Superseded by 10.1: with a polynomial in the true operator, staying valid after the step reduces to keeping Lambda above the
   top eigenvalue.] The step size is meant to stay valid **after** the step, so that sharpening cannot carry the step to the edge of stability. Section 3
   gives a per-mode version of this condition; it is not sufficient as it stands, because the change of the kernel couples the modes
   (NEEDS WORK, section 3).
3. Toward the rough end the eigenvalue is small and the step it allows is large; the step is limited by its measured stage error along
   the step. This does not by itself bound the Jacobian change along every mode (section 3).
4. [Superseded by 9-10: no stored curvature; a fresh polynomial in G by exact products each step.] The curvature is carried forward by the change the step itself causes. The curvature is still estimated from samples (a batch,
   random output probes), but its change between steps is predicted from the known step, not re-estimated.
5. [Superseded: no momentum and no filter in the current method; the polynomial step alone removed the oscillation (10.8), and batch
   noise is not the limit (section 12).] Originally: momentum is replaced by a per-mode Kalman filter whose prediction includes the effect of its own step. In the linear one-mode model,
   with the step's effect predicted exactly and a <= 1, the step and the filter together have only real, nonnegative closed-loop roots:
   noise is averaged without sign alternation, at any gain (section 6 for the conditions).

This is separate from SOAP. SOAP's basis is the eigenbasis of the gradient's second moment, re-estimated every few steps, and its single
vectors rotate unpredictably (1 - overlap 0.74 in 10 steps; rotation correlates with 1 / gap, Spearman +0.32 to +0.37; facts note F8).
That is why it is not the basis here (the user's reason, 2026-10-18): a basis whose motion were predictable would be usable whatever the
size of its eigenvalues. A separate measured fact, which applies to any candidate basis and is open question 1: SOAP's basis does not
diagonalise the step operator (largest diagonal entry lr lambda_ii / sqrt(v) 30-147, top eigenvalue 164-509 with the biased central-difference product, section 9.1; facts note F14), so a
per-mode step set from a basis's diagonal keeps the top below its edge only if that basis contains the operator's large
eigen-directions.

The size of an eigenvalue is not an obstacle: the rule follows each eigenvalue wherever it is. That the small eigenvalues rise as
training proceeds is, in this project's theory, what feature learning is (THEORY sections 8, 20(iv): sigma_R^2 lifted 6-50x), measured
only at n = 200 and for gradient descent, not for this optimizer or the Swin. The stage identity's Q term is positive semidefinite at every stage (exact, THEORY section 8),
so the rough end is lifted wherever the Cross term is not negative; the sign of Cross was measured on a gradient-descent reference run at
n = 200 (THEORY section 8), which does not transfer to this optimizer's trajectory or to the Swin.

## 1. Setting

Loss L = (1/N) ||f(theta) - y||^2 over a batch, Jacobian J = df/dtheta, residual r = f - y, gradient g = (2/N) J^T r. The Gauss-Newton
matrix G = (2/N) J^T J is the parameter-space side of the training kernel K = (2/N) J J^T: the same nonzero eigenvalues lambda_k, with
J u_k = s_k v_k, lambda_k = (2/N) s_k^2 (u_k in parameter space, v_k in output space). On the batch, e_k = v_k . r and
u_k . g = (2/N) s_k e_k. (Across steps the batch changes, so the state that persists is defined in parameter space: section 6.)

The edge of stability is set by the full Hessian, G plus the residual-curvature term (2/N) sum_i r_i grad^2 f_i. That term is small at
low loss and the stage-error check of section 4 partly covers it; the rule below uses G (open question 8).

A per-mode step

    Delta theta = - sum_k eta_k (u_k . g) u_k

changes the batch outputs, to first order, by J Delta theta = - sum_k eta_k lambda_k e_k v_k, so in the linear model each mode evolves
independently:

    e_k  ->  (1 - a_k) e_k ,        a_k = eta_k lambda_k .

- 0 < a_k <= 1: the mode decays without changing sign (a_k = 1 removes it in one step);
- 1 < a_k < 2: it decays but flips sign every step;
- a_k = 2: it flips without decaying (the edge of stability);
- a_k > 2: it grows.

A single global learning rate fixes eta and lets lambda_k move. If the top lambda_k rises (sharpening), a_k reaches 2 and the run is at
the edge. THEORY Theorem 54 reduces sharpening to the sign of one scalar per stage, and Theorem 55 gives the structure of the period-2
regime at the edge; both leave the decisive sign (sharpening, self-stabilisation) not derived.

What is measured about the current runs (facts note F12, F13, F14; `paper/notes/OSCILLATION_BY_OPTIMIZER.md`):

(**Caveat, 2026-10-18:** every top-a value below, and in F13, F14 and open question 1, was computed with a central-difference J v of step
1e-3 x the weight norm, which underestimates the curvature: section 9.1. The values are to be rechecked with exact products.)

- Every mode carries a short-period oscillation (lag 2 strongly negative; a cycle of about 4 steps in the per-mode Kalman run). At the
  level of decile medians it is not the modes' own momentum ringing (predicted own periods 164 steps or more; no ringing seen there).
  Individual modes reach own periods of 5-16 steps (diagonal a up to 30-147 in SOAP's basis), which decile means cannot exclude.
- Its origin is not established. **Without momentum, the edge of stability is the leading candidate:** with the top a held below 2 there
  is no oscillation (|autocorrelation| <= 0.04 at every lag), and held near 3 every mode flips sign each step (F13). This is one seed, one
  run per arm, run in a reimplementation outside the training harness, and the lr differs ~190x between the arms, so lr is not
  separated from the top a. F12's no-momentum arm at the training lr (far past its edge) shows a different pattern (lag 1 ~ 0, lag 2 ~
  -0.25), not the period-2 flip.
- **With momentum the runs are below their linear edge, as measured with the biased product; for SOAP this is not settled: the exact top is
  ~7.6 % higher, which puts seed 3 at or past 198 (F14)** (F14, converged Lanczos on the full operator at the 24k checkpoints): top a
  164-192 for SOAP against 2 (1 + b) / (1 - b) = 198 at b = 0.98 (0.83-0.97 of it), 483-509 for per-tensor Kalman and 309-359 for per-mode
  Kalman against 798 at b = 0.995 (0.60-0.64 and 0.39-0.45). In the linear model, with the preconditioner frozen and no gradient
  clipping, their top directions are stable and underdamped, with predicted periods 2.2-2.8, 3.4-3.5 and 4.3-4.7 steps. Caveats: the
  runs clip the gradient norm at 1.0 and the clip factor was not logged; per-tensor Kalman's b ranges 0.78-0.995 across tensors and the
  per-mode run's b 0.984-0.995 across modes, so 798 is not every direction's edge.
- Whether that ringing, leaked into every mode, is the measured oscillation is untested. The projection test (autocorrelation of the
  gradient projected on the top eigenvectors) is not pursued (decision 2026-10-18): SOAP's basis is re-sorted every 10 steps and the step
  operator's top directions turn too (top-8 subspace cosine 0.44 after 20 steps, harness smoke), and the per-mode method does not use
  SOAP's basis or momentum.

## 2. The rule: each mode's step from its own eigenvalue

    eta_k = c / lambda_k ,     0 < c <= 1 .

Every mode then has the same a_k = c whatever its eigenvalue: in the linear model, with exact eigenvalues, no mode flips and every mode's
residual coordinate decays by the factor (1 - c) per step, from the smooth end to the rough end. There is no global learning rate. As a
mode's eigenvalue rises (feature learning, sharpening), its step falls with it.

This direction is the Gauss-Newton direction (natural gradient for the squared loss). What is specific here is not the direction but
(i) the condition that keeps it valid one step ahead (section 3, incomplete), (ii) how its size is limited (section 4), (iii) how the
curvature is carried (section 5) and (iv) no momentum [noise is not the limit, section 12; section 6 is kept as the record of the filter design].

How this relates to Adam (the project requires new theory to cover Adam): Adam is the special case of a fixed diagonal preconditioner
P = 1 / (sqrt(v) + eps) with one global lr, so its per-direction a is set by lr and v, not by the curvature, and it runs at its own edge
(THEORY section 10.4). This rule replaces both: the step size per mode comes from the curvature. The stage identity and the bounds
below are stated for G, the plain kernel; a preconditioned version would carry the dP term of the CORRECTION to Theorem 17.

## 3. Stable with respect to its own movement

[Superseded in part by 9-10: the per-mode (diagonal) condition below belongs to the stored-basis design. With a polynomial in the true
operator the coupled top reduces to keeping Lambda above the top eigenvalue (10.1, 10.6 item 1). The stage-identity bounds stay valid.]

The step changes the curvature it was computed from. After the step, mode k sees lambda_k^+ = lambda_k + delta lambda_k, so its
effective a in the next step, if eta_k were kept, is a_k^+ = c lambda_k^+ / lambda_k.

By the stage identity (THEORY section 8), over a stage with Jacobian change dJ, along any unit output direction v,

    v^T K(theta + Delta) v - v^T K(theta) v = (2/N) [ 2 (J^T v) . (dJ^T v) + ||dJ^T v||^2 ] ,

so with the mode's relative feature change epsilon_k = ||dJ^T v_k|| / ||J^T v_k||,

    |delta (v_k^T K v_k)| / lambda_k  <=  2 epsilon_k + epsilon_k^2 .

This is exact for the Rayleigh quotient along the old eigenvector. The eigenvalue itself differs from it by the rotation term, second
order, of either sign inside the spectrum and **nonnegative at the top** (THEORY Theorem 54): at the top it pushes the eigenvalue above
the frozen-eigenvector value, i.e. it works against the bound. The first-order part is the Hellmann-Feynman rate
delta lambda_k = u_k^T (DG[Delta theta]) u_k.

Three things enter the per-mode margin:

- **drift between refreshes.** If eta_k is recomputed from the current lambda_k only every R steps, the drift that matters is the one
  accumulated over R steps, epsilon_R, not one step's. Stability ties to the refresh interval, which is the cost question;
- **error in the estimate of lambda_k.** An estimate low by a factor q gives a = c / q. Estimates from random output probes have a
  relative error of about sqrt(2 / n_probe) along a fixed direction, and the small eigenvalues of a probe estimate are biased toward
  zero; this can exceed one step's drift and enters the margin with it;
- **the per-mode condition:** c (1 + epsilon_R)^2 / q_min <= 1 for no flip (< 2 for stability), with q_min the worst under-estimate.

**[Superseded by 10.1: reduces to the Lambda bound; what still needs work is the norm guard, 10.6 item 1.] NEEDS WORK: the change of the kernel couples the modes, and the per-mode condition does not control that (audit, 2026-10-18).** The
bound above is on the diagonal of the kept step operator: each old mode's own curvature along its own old direction. Stability is set
by the operator's **top eigenvalue**. With the step sizes P = sum_k (c / lambda_k) u_k u_k^T kept until the next refresh, the relevant
quantity is c lambda_max(G_hat^-1 G^+) over the represented subspace, which is at most c (1 + ||D||_op)^2 with D the matrix whose
columns are dJ u_k / s_k. After the step G^+ is not diagonal in the old modes, and a coherent change of the Jacobian (all modes' changes
pointing the same way in output space) makes the top grow like (1 + epsilon sqrt(r))^2 for r coupled modes, while every per-mode bound
stays small. Audit example: r = 40 modes, every epsilon_k = 0.1; the per-mode bound gives 1.21, the largest diagonal a_k^+ is 1.04,
the true top a^+ is 2.67, past the edge. This is the same effect as F14's gap between SOAP's diagonal (30-147) and the operator's top
(164-509), here inside the represented modes. What the condition has to control is the worst relative Jacobian change over the
represented subspace, sup_w ||dJ w|| / ||J w||, or directly the top of G_hat^-1 G^+ (a few power iterations with the products the
method already computes). How to build this into the rule is the next step and is not worked out here (open question 2).

epsilon_k is the relative change of the Jacobian over the step along mode k. The step's own remainder (section 4) is the same kind of
quantity along the step: f(theta + Delta) - f(theta) - J Delta = integral_0^1 (J(theta + s Delta) - J) Delta ds ~ (1/2) dJ Delta, so
rho ~ (1/2) ||dJ Delta|| / ||J Delta||. Both the overshoot within a step and the drift of the thresholds are set by how much the
Jacobian changes over a step, but they are not the same number: a bound on rho along the step does not bound epsilon_k for every k,
nor the sup over the subspace above (open question 3).

A sharper version uses the predicted eigenvalue instead of the bound: eta_k = c / max(lambda_k, lambda_k^+) with lambda_k^+ from the
Hellmann-Feynman term along the planned step. It has the same limitation: it predicts the diagonal, not the coupled top.

## 4. The rough end: the stage-error limit

[As run (10.8): mu = 0.01 Lambda fixed, the stage error only halves the step; stage error 0.006 against a limit of 0.1, so mu was set far
more conservatively than the rule below. The fork's stage_curv.py (be99d2b): 0.022 even at mu = 0.001 Lambda.]

For small lambda_k the rule allows a large step: the parameter step along mode k is |Delta theta_k| = c |e_k| / s_k, which grows as
1 / s_k. The linear model says the mode is cleared in one step; once the step is long enough that the second-order change of the outputs
is comparable to the first-order one (for a discrete step of direction d_hat, the length ||J d_hat|| / ||J'[d_hat, d_hat]||, the
step-length analogue of Theorem 16's Taylor radius) the mode overshoots, and the overshoot is also a large Jacobian change, which by
section 3 also moves the other modes' thresholds.

The limit: the step's measured stage error

    rho = || f(theta + Delta) - f(theta) - J Delta || / || J Delta ||   <=   epsilon

(THEORY section 21(a)). One continuous way to impose it is damping:

    eta_k = c / (lambda_k + mu) ,     a_k = c lambda_k / (lambda_k + mu) ,

with mu >= 0 chosen so that the step's stage error is at most epsilon. This is a **choice**, not a consequence: (G + mu I)^-1 g is the
trust-region solution for a Euclidean ball in parameter space, and a stage-error constraint is not such a ball; "the smallest mu with
rho <= epsilon" also assumes rho decreases monotonically in mu, which is not shown. In another setting the stage-error constraint was
derived to have a different shape (an output-space sphere plus a per-coordinate box, whose solution is globally scaled Gauss-Newton with
a per-mode clip; `paper/notes/TRUST_REGION.md`; its measurements are from that setting and are not assumed here). Toward the smooth end
(lambda_k >> mu) a_k = c.

**A single mu turns the rough end back into a global learning rate:** for lambda_k << mu, eta_k ~ c / mu for every such mode, so they
all move at a_k = c lambda_k / mu, one step size for the whole rough end. That is the end where the per-mode treatment is wanted, so a
per-mode radius (open question 3) is central to the goal, not a refinement. The fork's measurement under open question 1 shows the same
from the other side [central-difference result, biased low; moot as a design route after section 9]: with a per-layer Kronecker representation, the true top a stays near 1 only when mu is near the top eigenvalue.

## 5. Carrying the curvature by the step's own effect

[Superseded by 9-10 for what is carried: no stored curvature and no refresh; the step is a fresh polynomial in G by exact products.
The gap-free (resolvent, Daleckii-Krein) argument below still applies to the polynomial step.]

The step is known, so the change of G it causes on a given batch is known to first order: delta G = DG[Delta theta]. First-order
(Rayleigh-Schrodinger) perturbation theory gives

    delta lambda_k = u_k^T delta G u_k ,      delta u_k = sum_{j != k} (u_j^T delta G u_k) / (lambda_k - lambda_j) u_j ,

the discrete-step counterpart of the frame rotation in THEORY Lemma 45 (which is the continuous-time, output-space statement). The
eigenvector formula divides by gaps: inside a cluster of nearly equal eigenvalues single vectors rotate a lot for a small delta G. That
is the unpredictability measured for SOAP's vectors, and no basis avoids it for near-degenerate modes.

**It does not matter for the update.** The update is a function of G applied to g, Delta theta = - F(G) g with F(lambda) =
c / (lambda + mu). For this F the change is exact, not only first order (resolvent identity, G + D positive semidefinite):

    F(G + D) - F(G) = - c (G + D + mu I)^-1 D (G + mu I)^-1 ,   so   ||F(G + D) - F(G)|| <= (c / mu^2) ||D||

in the operator norm and in every unitarily invariant norm (Frobenius included). Its first-order form is the Daleckii-Krein formula,
delta F = sum_{j,k} F[lambda_j, lambda_k] u_j (u_j^T delta G u_k) u_k^T with divided differences F[x, y] = (F(x) - F(y)) / (x - y),
which has no division by a gap. Inside a cluster F is nearly constant, so rotation within the cluster does not change the update. What
has to be carried predictably is F(G), not the individual vectors. The bound is only as good as mu is large (unbounded as mu -> 0); it
is the change at fixed g and fixed mu, for F evaluated in exact eigenvectors of the represented G.

What is carried, consistently with that:

- **the curvature matrices themselves, not their eigenvectors.** Per weight matrix, the Kronecker factors G_l ~ A_l (x) S_l (A_l the
  second moment of the layer's inputs, S_l that of its output cotangents under random output probes). The step's effect on A_l is
  known from the change of the layer's inputs along Delta theta (one forward Jacobian-vector product on the batch):
  delta A_l = E[a delta a^T + delta a a^T]. The change of S_l needs the change of the backward cotangents along Delta theta, a forward
  derivative of a backward pass per probe (more costly than for A_l). The factors are updated by their known change and re-diagonalised
  by one warm-started QR / power step from the previous eigenvectors (as SOAP refreshes), so the gap-dividing vector formula is never
  used; one QR step is not an exact diagonalisation;
- **the sampling noise remains:** A_l and S_l are averages over batches and probes, as SOAP's statistics are. The difference from SOAP
  is what is estimated (the curvature, not the gradient's second moment) and that its change is predicted from the step;
- **what the per-layer factors miss.** Coupling between layers (THEORY section 21(b)1), and, per the fork's measurement (open question
  1), the curvature within a layer that is not Kronecker-separable. If the per-layer form is kept, the missing part needs its own
  representation, for example a low-rank global subspace carried the same way (Rayleigh-Ritz with delta G applied).

## 6. Momentum and the Kalman gain

**Momentum raises the stability edge, not the oscillation threshold.** With EMA momentum m <- b m + (1 - b) g and step a, each mode of
the linear model obeys z^2 - (1 + b - (1 - b) a) z + b = 0:

- stability edge: a < 2 (1 + b) / (1 - b) (198 at b = 0.98, 798 at b = 0.995, against 2 without momentum). This is the higher edge of
  stability under momentum; Cohen et al. (2022) find Adam's preconditioned sharpness settling at 38 / eta for b1 = 0.9, which is this
  formula;
- no ringing (real positive roots): a <= (1 - sqrt b) / (1 + sqrt b) (0.005 at b = 0.98, 0.00125 at b = 0.995), lower than the no-flip
  threshold a <= 1 without momentum. (Real negative roots also occur in a negligible sliver just below the edge.);
- in between the mode is stable but rings, with a period that shortens as a grows.

So momentum buys stability while ringing, not the absence of oscillation. Under the rule of section 2 its other classical use,
acceleration, is not needed: momentum turns a condition number kappa into sqrt(kappa) when one learning rate serves a spread spectrum,
and here every mode already contracts at the same a = c. Where the stage-error limit holds a mode back (a_k = c lambda_k / (lambda_k +
mu) << c), what binds is how far one step may move, which momentum does not loosen. If momentum were kept per mode, critical damping
sqrt(b_k) = (1 - a_k) / (1 + a_k) is the largest b_k without ringing: b_k small where a_k = c (0.012 at a = 0.8), b_k -> 1 only where a_k
is tiny.

**The filter, as first designed (record).** [Superseded: this paragraph motivated the filter as a noise remedy. Batch noise is not the
limit (section 12), and the polynomial step without a filter already removed the oscillation (10.8). The filter is not part of the
current method; its possible value is as a model of the deterministic per-mode dynamics.] Per mode, the state is the population gradient coordinate
x_k = u_k . grad L_pop (in parameter space, so it persists across batches); the observation is the minibatch coordinate y_k = x_k + n_k,
var n_k = R_k (measurable from a split batch); the step uses the estimate x_hat_k: Delta theta_k = - eta_k x_hat_k.

The linear model of one mode (a = eta lambda; w the coupling and curvature-change terms):

    x(t+1) = x(t) - a x_hat(t) + w(t) .

That w is small is **not shown**: in the measured runs the coupling is large (the top of the step operator is 2-16 times its largest
diagonal entry, F14, and most of the step-to-step fluctuation survives a frozen batch, F4). Two filters, gain K:

- **EMA momentum = a filter that ignores its own step.** Prediction x_hat^- = x_hat (random walk), update x_hat <- x_hat^- + K (y - x_hat^-),
  K = 1 - b. The closed loop on (x, x_hat) is
      [x, x_hat](t+1) = [[1, -a], [K, 1 - K - K a]] [x, x_hat](t) + noise,
  trace 1 + b - (1 - b) a, determinant b: **exactly the momentum polynomial above.** In the linear model the ringing of momentum is the
  estimator not accounting for the step it just took.
- **Step-aware Kalman filter.** Prediction x_hat^- = (1 - a) x_hat, i.e. the estimate is moved by the known effect of the step. The
  estimation error e = x - x_hat then obeys e^-(t+1) = e(t) + w (the step cancels), and the closed loop is
      [x, e](t+1) = [[1 - a, a], [0, 1 - K]] [x, e](t) + noise,
  with eigenvalues 1 - a and 1 - K: both real and in [0, 1) for 0 < a <= 1 and any gain 0 < K <= 1. This is the separation principle
  of an observer with a known control input (Luenberger / LQG), textbook, not a new result.

Conditions on "no ringing at any gain":

- **a <= 1.** If an under-estimated eigenvalue gives a > 1, the root 1 - a is negative: a period-2 flip.
- **The step's effect predicted exactly.** If the prediction uses a_hat = a - delta a, the closed loop is
  [[1 - a, a], [-(1 - K) delta a, (1 - K)(1 + delta a)]], with discriminant (K - a)^2 - 2 (1 - K) delta a (a + K) + (1 - K)^2 delta a^2.
  Over-prediction (delta a < 0) always gives real roots. Under-prediction (delta a > 0) gives complex roots in a window
  |a - K| <~ sqrt(2 (1 - K) delta a (a + K)) that widens as sqrt(delta a): at a = K = 0.5, delta a = 0.01 the window is +-0.1 and the
  roots are 0.5025 +- 0.0499i; at delta a = 0.2 they are 0.55 +- 0.22i. delta a = a (no prediction) is EMA momentum exactly.
- **What is observable.** Real roots do not mean a nonnegative autocorrelation of the observed gradient: in simulation at a = 0.8,
  K = 0.2, the step-aware filter gives lags 1-7 of -0.04 to -0.06 (EMA momentum: +0.17, +0.03, -0.09, -0.17, -0.20, -0.20, -0.16). The
  testable signature is the absence of sign alternation, not the absence of negative correlation.

In the full model the prediction is x_hat^- = x_hat + [g(theta + Delta) - g(theta)] ~ x_hat + G Delta theta: the step's own change of the
gradient, computed on the same batch (one extra gradient, or one G-product). With Delta theta = - eta x_hat this is (1 - a) x_hat per mode.
The per-tensor run's `--kal_transport` (KronQ, commit 2c18e37) added this change to the momentum; its results are not reviewed here.

**Noise injected by the step.** [Correct algebra, not the bottleneck: section 12.] If the step used the raw minibatch gradient, each step would inject a n into the state:
x(t+1) = (1 - a) x(t) - a n(t), a process noise of a^2 R per step for every mode (at a = c ~ 0.8 about 0.64 R), not a stage-error term.
With the step on the estimate, the injected term is a e, the estimation error, which is what the closed-loop matrix above carries; the
residual process noise w is the coupling and curvature-change part.

**The gain** follows from the Riccati recursion for this model. With r = Q / R (process over observation noise), the steady-state gain is
K = (r + sqrt(r^2 + 4 r)) / (2 + r + sqrt(r^2 + 4 r)) (r = 1e-4: 0.00995; r = 1: 0.618). R_k is measured; Q_k has to be estimated, so the
choice of b moves to the estimate of Q, it does not disappear.

**The filter state rotates with the modes.** x_k, R_k, Q_k and K_k are per eigenvector, so they are not functions of G: inside a
cluster of nearly equal eigenvalues the filter state rotates with the vectors, which brings back the gap division that section 5 avoids
for the update. The filter state needs its own transport rule (open question 6).

**Status of these statements.** [Answered since: a step with no momentum and a(lambda) in [0, 1] shows no sign alternation in training
(10.8), so the filter is not needed to remove the oscillation.] Both closed loops are exact for the linear one-mode model. Whether the oscillation measured in the
current runs is this linear ringing is not established (section 1), and the projection test that would decide it is not pursued. The
current Kalman runs update C <- C + K (g - C), which is the random-walk prediction, i.e. EMA momentum with an adaptive gain; their
per-mode gains cannot supply the missing prediction step, which is consistent with the measured independence of the oscillation from the
per-mode gain, but does not prove that the prediction step would remove it.

## 7. What the theory guarantees and what it does not

[Superseded in part. The guarantee of the current method is 10.2's: 0 <= a(lambda) <= 1 for every eigenvalue of the step's batch G in
[0, Lambda], with two limits (10.7): modes above Lambda grow exponentially in d, and the map is for the step's batch only. The items below
about per-mode refresh bounds, the represented G and the filter belong to the stored-basis design. Measured since: the cost (23 products,
3.2 s per step, 10.8); a run without the edge regime did not reach a lower loss (10.8, one seed: 0.0023 against the SOAP cooldown's
0.00139, cause open); the oscillation is gone without a filter (10.8).]

In the linear model, for a step whose eigenvalue estimates are low by at most a factor q_min:
- every represented mode's own a_k <= c / q_min, so no represented mode flips in this step if c <= q_min;
- every represented mode's residual coordinate contracts by (1 - a_k);
- at the next refresh, each mode's own (diagonal) a_k^+ <= c (1 + epsilon_R)^2 / q_min in the frozen-eigenvector form, with the
  rotation term pushing the top above it. **This does not bound the top of the coupled step operator (section 3, NEEDS WORK)**;
- with the step-aware filter and the step's effect predicted exactly, the closed loop of step and filter has real roots 1 - a_k and
  1 - K_k (section 6 for the conditions);
- at fixed g and fixed mu, the update operator changes by at most (c / mu^2) ||delta G|| (operator or Frobenius norm), whatever the
  eigenvalue gaps.

Not guaranteed:
- that the step operator's top stays below the threshold after the kernel changes (section 3, NEEDS WORK);
- that the represented G has the full operator's large eigenvalues (the fork's measurement, open question 1: the per-layer Kronecker
  form does not);
- that the stage-error limit along the step bounds the Jacobian change along every mode;
- that the coupling w in the filter's model is small (section 6);
- the effect of gradient clipping, a global nonlinear rescaling that couples every mode and is absent from the linear model;
- the cost of the stage-error check, of the carried curvature (including delta S_l) and of the filter's prediction step;
- that a run without the edge-of-stability regime reaches a lower loss. THEORY section 21(b)4 records the edge as the one place a
  first-order method beat gradient flow at equal rescaled time; removing it may cost progress per step;
- that the small eigenvalues rise (an assumption, section 0);
- that the measured short-period oscillation is the linear ringing the filter removes (section 6, status).

## 8. Open questions for discussion

[Status of each, 2026-10-18: 1 answered by 9.1 (stored representations fail; moot). 2 superseded by 10.1 (Lambda bound; norm guard NEEDS
WORK). 3 open and central (the stall, 10.8 candidate (a)). 4 moot (no refresh). 5 partly answered (top spread +-0.5 %). 6 moot (no filter).
7 open. 8 open. 9 (section 11, fitting rate against lift) open.]

1. **Representation of G.** Does a per-layer Kronecker representation, with eta_k = c / lambda_k set from it, give a step operator
   whose true top a (by Lanczos on the full operator) is at or below the intended threshold? If not, which layers or cross-layer
   directions carry the rest, and how are they represented?
   **Caveat (2026-10-18): all numbers in this block use the 1e-3 central-difference J v (section 9.1), which underestimates the
   curvature; with exact products the Kronecker rule's top a at delta 0.01 is 51.4 (one checkpoint, 'other' batch), against 25.5-26.7
   below. The comparisons inside the block (Kronecker vs exact blocks, one layer vs all) are not expected to change sign, but every value
   is to be rechecked.**
   **Measured (fork, 2026-10-18): no, for the per-layer Kronecker form.** [central-difference J v; to be rechecked with exact products, see section 9.1] (with exact
   products the Kronecker value at delta 0.01 is 51.4, section 9.1). SOAP checkpoints 24k seeds 3 and 4, 6k seed 3; nothing trained
   (`optimizer/kfac_topa.py`, `$SCRATCH/kx_tests/kfac_topa_s{3,4}.json`, `kfac_topa_full.log`). Per Linear / Conv2d layer, bias folded in:
   A = input second moment, S = output-cotangent second moment from 32 Gaussian output probes, modes = products of their eigenvectors;
   lambda per mode either sigma_i alpha_j (one scale per layer, trace-matched) or the measured Gauss-Newton diagonal in that basis; the
   RMSNorm gains elementwise. eta_k = c / (lambda_k + mu), c = 1, mu = delta x the true top eigenvalue [central difference, biased low; note 10.8's delta is relative to Lambda = 1.5 x top] of (2/N) J J^T (183-236). True top
   a of (2/N) J F J^T on a 32-sample probe batch (Lanczos 40), curvature from a different batch:

   | delta | 1 | 0.1 | 0.01 | 0.001 | 0.0001 |
   |---|---|---|---|---|---|
   | top a, Kronecker lambda (three checkpoints) | 0.86-0.88 | 5.1-5.5 | 25.5-26.7 | 123-126 | 448-473 |
   | top a, measured diagonal | | | 23.5-24.1 | 106-108 | 349-370 |

   - The ideal is c lambda / (lambda + mu) <= 1. It holds only at mu ~ the top eigenvalue, where every mode's step lies between
     c / (2 lambda_top) and c / lambda_top: one step size for the whole spectrum, i.e. a global learning rate.
   - Not curvature noise: the curvature from the probe batch itself gives the same (129-131 against 123-126 at delta 0.001), and the
     measured diagonal instead of the Kronecker eigenvalues changes it by 15-25 %.
   - **Within a single layer the representation already fails:** the rule applied to one layer at a time (Kronecker lambda, delta
     0.001) gives a top a of median 7.8-9.7 and max 24-29 over the 25 layers (ideal <= 1 for an exact layer block); largest in
     blocks.0.attn.proj, blocks.2.attn.v, blocks.1.attn.v, blocks.1.mlp.fc2. The whole network (123-126) is below the sum over layers
     (267-288), so cross-layer coupling adds to it but is not the main part at this delta.
   - **The top curvature is cross-layer:** the largest per-layer lambda is 0.29-0.47 of the true top eigenvalue, and the step's top
     direction spreads over many layers (largest share 0.13-0.26 of q^T M q).
   - The top a grows as mu falls (about as mu^-0.6 to mu^-0.7): the errors that matter are in the modes with small represented lambda,
     whose steps 1 / (lambda + mu) are largest. So the representation has to be accurate at the rough end of each layer, not only at
     the top.
   - **Exact layer blocks (fork, 2026-10-18): which approximation breaks it.** [central-difference J v; to be rechecked with exact products, see section 9.1] The CG
     inside each block used the same product, so the single-layer bound (<= c on the curvature batch) holds for that biased G; the
     direction of the change in the layers-together values is not known (the bias enters both the block inverse and the operator). The Kronecker form replaced by each layer's exact
     Gauss-Newton block G_l = (2/N) J_l^T J_l on the curvature batch, F_l g = c (G_l + mu)^-1 g applied by conjugate gradient (residual
     <= 1e-4, 10-67 iterations); everything else as above (`optimizer/kfac_exact.py`; single layers `$SCRATCH/kx_tests/kfac_exact_s3.json`,
     `kfac_exact_full.log`; layer sets `$SCRATCH/kfac_set/*.json`, `*.log`, job 59970620). SOAP 24k seed 3 (seed 4 where marked):

     | step on | delta 0.01, Kronecker | delta 0.01, exact blocks | delta 0.001, Kronecker | delta 0.001, exact blocks |
     |---|---|---|---|---|
     | one layer (8 layers tested) | 0.40-6.69 | 0.40-0.96 | 0.90-25.7 | 0.88-1.05 |
     | one block's 6 matrices together: block 0 / 1 / 2 / 3 | 8.6 / 10.0 / 14.3 / 5.3 | 2.05 / 2.77 / 3.95 / 3.55 | 45 / 61 / 61 / 17 | 4.3 / 4.5 / 5.4 / 4.8 |
     | block 1, seed 4 | 9.8 | 2.73 | 60 | 4.3 |
     | all 25 layers together (seed 3 / seed 4) | 25.6 / 25.2 | 10.3 / 10.7 | 122 | 16.3 |

     - **Both approximations matter, and they are separate.** (1) The Kronecker factorisation inside a layer: with the exact block a
       single layer stays at or below 1.05 (the bound is c = 1; the excess is the curvature batch differing from the probe batch and/or the biased product [the block CG used the same biased product]; was: the curvature batch differing from the probe batch), where
       the Kronecker form reaches 25.7. It is the larger error at small mu (122 against 16.3 for the whole network at delta 0.001).
       (2) Treating layers separately (block-diagonal): with every block exact, stepping several layers together exceeds 2, at 2.05-3.95
       for one Swin block's six matrices and 10.3-16.3 for all 25 layers. That is the coupling between layers, which no per-layer
       representation contains.
     - With exact blocks the top direction spreads evenly over the layers (each layer's share 0.06-0.09 for all 25 layers, 0.18-0.27 for
       one block): a collective direction, not one layer's. Several directions are above 2 (the next four Ritz values for all layers are
       6.5-15.0); how many is not counted.
     - Coupling grows with the number of layers but less than their sum (25 layers: 10-16, against a sum of single-layer values ~ 25).
       The mu dependence is much weaker with exact blocks (10.3 -> 16.3 from delta 0.01 to 0.001) than with the Kronecker form (25.6 -> 122).
     - Not checked: checkpoints of the Kalman runs; how many directions exceed 2 under exact blocks.
2. **NEEDS WORK: the coupled top after the kernel changes.** How the rule keeps lambda_max(G_hat^-1 G^+) below the threshold: a bound on
   sup_w ||dJ w|| / ||J w|| over the represented subspace, a power-iteration estimate of the top per step, or a rule that sets the step
   from the predicted coupled operator rather than per mode. Includes the choice between the bound and the Hellmann-Feynman prediction.
3. **The stage-error limit per mode.** One mu makes the rough end a single global step size (section 4); a per-mode radius is what the
   goal needs. Whether rho is monotone in mu; whether damping or the other shape (sphere plus box) is the right form; how the limit along
   the step relates to the Jacobian change along every mode.
4. **epsilon, c and the refresh interval R.** The per-mode condition c <= q_min / (1 + epsilon_R)^2 links them (it is necessary, not
   sufficient, see 2); R sets epsilon_R and the cost.
5. **Curvature from which batch.** The step's own batch (consistent with the step) or a running average (less noisy, lags). The batch
   versus population mismatch of a is part of the prediction error delta a in the filter.
6. **The filter.** The process noise Q of the coupling w; the transport of the per-mode filter state inside clusters; the tolerance to
   under-prediction of the step's effect (section 6).
7. **Literature.** The direction is damped Gauss-Newton / natural gradient (K-FAC, Shampoo-type preconditioners, Levenberg-Marquardt).
   Kalman-filter optimizers with random-walk gradient or parameter models exist: Kalman gradient descent (Vuckovic 2018) and KOALA
   (Davtyan et al., AAAI 2022; earlier arXiv title KaFiStO). Also to read: Ollivier 2018 ("Online natural gradient as a Kalman filter"),
   Aitchison 2020 ("Bayesian filtering unifies adaptive and non-adaptive neural network optimization methods"). The step-aware
   prediction is the textbook separation principle; what has to be checked against prior work is the per-mode step tied to the stage
   error and the gap-free carrying of the update from the step's own delta G.
8. **The Hessian versus Gauss-Newton.** The residual-curvature term is left out of G; how large it is along the top directions at the
   loss levels of interest.
9. **Fitting rate against the lift** (section 11). Should a(lambda) toward the smooth end stay below c so the residual that drives the
   lift is not removed faster than the features move, and can the rate come from the stage identity rather than be tuned?

## 9. Where the representation question stands, and a way forward (2026-10-18)

### 9.1 What is now known

- **Measurement: the central-difference J v underestimates the curvature.** All top-a values so far (F13's controller, F14, open
  question 1, kfac_topa.py, kfac_exact.py, recon_a.py, ring_test.py, osc_probe.py) used J v ~ (f(w + h v) - f(w - h v)) / 2h with
  h = 1e-3 x the weight norm. Against exact forward-mode products (`torch.func.jvp`), SOAP 24k, seed 3, one 32-pair batch
  (`optimizer/fd_vs_exact_jvp.py`): the error is 0.04 % along a random direction but 67 % along the gradient and 20 % along the top
  eigenvector; the top eigenvalue of (2/N) J^T J is 194.0 exact against 180.3, the next four 143 / 141 / 126 / 122 against
  105 / 78 / 71 / 61. No single step works in fp32 (h_rel 1e-5 is accurate along the gradient and 2 % off along a random direction).
  **Rule from now on: exact forward-mode J v for every curvature product.**
- **Every stored representation of G tested fails, and the failure is cross-layer and collective.**
  - Per-layer Kronecker factors: true top a 51.4 at mu = 0.01 x top (exact products; 25.5-26.7 with the central difference).
  - Exact per-layer blocks (fork, central difference): one layer at or below 1.05; one Swin block's six matrices 2.05-3.95; all 25
    layers 10.3-16.3. The top direction is spread evenly over the layers.
  - Route B, the exact top-k directions of G plus the Kronecker rule for the rest (smoke size, k = 4, exact products): 32.3.
  - Route C, the Kronecker rule corrected along its failing directions (smoke size, 10 of ~84 directions above 1): 25.2.
- **Applying the inverse with the true operator works.** Route A, conjugate gradients on (G + mu) x = g with exact products (smoke
  size, 15 iterations, mu = 0.01 x top): true top a 1.33 on another batch (ideal <= 1 on the batch the curvature came from; the
  excess is curvature measured on one 32-sample batch and applied to another). CG reached a relative residual of 1e-1 in 7-9
  iterations; the Kronecker preconditioner saved 1-2. The solved step's stage error was 0.024 at full length.
- Status: one checkpoint (SOAP 24k, seed 3), smoke sizes for routes A-C; the full run (both mu, full Lanczos sizes, warm starts) was not
  done (cost about 1-1.5 h of login GPU; decision 2026-10-18 not to spend it now).

**What this says.** The per-mode rule cannot be implemented from a stored basis or factorisation of G, because the directions that
break it are collective across layers and there are many of them (tens above the threshold at these mu (route C smoke: ~84 above 1; not counted otherwise)). What does
implement it is the operator itself: products G v, which need no kernel and contain every coupling. So the question changes from
"which basis represents G" to "how to apply a function of G, with a per-mode guarantee, using a few products per step".

### 9.2 Proposed formulation: the step as a fixed polynomial in the true operator

    Delta theta = - p(G) g ,      a(lambda) = lambda p(lambda) ,

with p a fixed polynomial of degree k, evaluated with k products G v (exact J v) on the step's batch. Because p is fixed (not adapted
to g, unlike CG), the step is linear in g and acts on **every** eigen-direction of the true G by the same scalar map, whatever the
coupling: mode lambda gets a(lambda), exactly. No basis, no representation error. Design p so that

1. 0 < a(lambda) <= 1 for every lambda in [0, Lambda] (no mode flips; Lambda an upper bound on the top eigenvalue);
2. a(lambda) ~ c for lambda >= mu (the per-mode rule toward the smooth end);
3. a(lambda) small and smooth below mu (the stage-error limit).

This is the polynomial (Chebyshev-type) approximation of c / (lambda + mu) on [0, Lambda] under the constraint 0 < a <= 1, a
classical design problem (polynomial preconditioning, Chebyshev semi-iteration).

What it buys:
- **The coupled top (open question 2) becomes one scalar.** The guarantee holds for the true operator as long as its top eigenvalue
  stays below Lambda. Stability one step ahead needs Lambda >= lambda_max(G^+), i.e. an upper bound on the top eigenvalue after the step,
  with a margin for the drift (section 3: at most (1 + epsilon)^2 at the top, plus the rotation term). The top eigenvalue can be tracked
  by a few Lanczos or power steps that reuse the same products, carried from step to step. [Those estimates are lower bounds (10.7);
  as run, Lambda = 1.5 x a power estimate, which covered the measured +-0.5 % batch spread and the drift (fork, 10.8); no general
  guarantee without the norm guard.]
- **No per-mode state for the update.** The map a(lambda) is a function of G, so section 5's gap-free argument applies to the whole
  update: nothing rotates inside clusters.
- [Moot: no filter in the current method.] **The filter's prediction is known per mode as a function.** With the step -p(G) x_hat, the prediction x_hat^- = x_hat + G Delta theta
  = (I - G p(G)) x_hat costs one product, and every mode's transition 1 - a(lambda) is known.

What it costs and where it is limited:
- **Resolution at the rough end.** A polynomial of degree k cannot follow 1 / lambda below about 4 Lambda / k^2 [corrected, 10.7]: below that a(lambda) ~
  lambda p(0), one step size for all those modes (a global learning rate again, now below a resolution set by k). With Lambda ~ 200 and
  mu = 0.01 x Lambda, holding a ~ c down to mu needs k of order 20; down to 0.001 x Lambda, of order 60 (~2 sqrt(Lambda / mu), 10.7).
- **A preconditioner reduces k.** Apply the polynomial to P^1/2 G P^1/2 with P an approximate inverse (the per-layer Kronecker rule or
  exact layer blocks): the guarantee still holds for the true operator, and k depends on the spread of the preconditioned spectrum, not
  of G. The representations that failed as the step are candidates as preconditioners; how much they compress the spectrum is the
  quantity to know (the route-A smoke suggests little for Kronecker: 1-2 CG iterations saved).
- **k products per step**, each an exact forward-mode J v and a backward pass on the step's batch (measured: about 0.14 s each on an A100, ~1 SOAP step; 10.8).
- **Curvature from one batch.** The guarantee is for the batch's G; on other data the top a was 1.33 for the exact solve. The margin
  in Lambda has to cover the batch-to-batch spread of the top eigenvalue as well as the drift. [Measured: the top's spread is +-0.5 %
  (fork); the remaining issue is directions weak on the curvature batch and strong on another (route A's 1.33).]

### 9.3 Questions to think through before any run

[Status: 1 open (the stall, mu). 2 answered by 10.3 (the fresh polynomial is simpler and safer; carrying is worth it only inside its
accuracy window). 3 partly answered (10.7 audit; fork: +-0.5 % spread, the step's products find the top). 4 open (10.8 candidate (a)).
5 partly done (section 11).]

1. **Degree against the rough end.** Accept a global step below Lambda / k^2, or find a way to resolve the rough end cheaply (a
   preconditioner that compresses the rough end specifically; a second, slower polynomial for the rough end; or carrying a partial
   solve across steps).
2. **Carrying across steps.** A fixed polynomial restarts each step. Can the solve be carried (warm start) without losing linearity,
   e.g. a polynomial applied to the change of the filtered gradient, so that k per step can be small?
3. **Lambda.** How to maintain an upper bound on the top eigenvalue with a guaranteed margin: drift per step (section 3), batch spread,
   and the residual-curvature term of the Hessian (open question 8).
4. **mu.** The stage-error limit as the polynomial's lower design point (section 4), per step.
5. **Literature.** Chebyshev semi-iteration and polynomial preconditioning in optimization; Hessian-free optimization (Martens 2010)
   with CG; K-FAC-preconditioned CG.

## 10. A basis-free formulation and its per-mode closed loops (2026-10-18; theory, checked symbolically and on scalar spectra)

### 10.1 Everything as a function of G, applied by products

Section 9 found that no stored basis or factorisation represents G: the directions that break the rule are cross-layer and collective.
So nothing in the method uses a basis. Every operation is a function of G applied by exact products G v (forward-mode J v, then a
backward pass; section 9.1):

- the step: Delta theta = - c q(G) x_hat, with q(lambda) ~ 1 / (lambda + mu) [as run: the raw minibatch gradient g in place of x_hat, 10.8];
- the filter's prediction: x_hat^- = x_hat + G Delta theta (one product; section 6);
- the filter's gain: K(G), under the assumption of section 10.5.

Each true eigen-direction of G, whatever its spread over layers, then follows a known scalar map of its eigenvalue lambda [audit:
for the step's batch only, and only inside [0, Lambda], 10.7]. Per-mode
statements become statements about scalar functions on [0, Lambda], with Lambda an upper bound on the top eigenvalue. Lambda is the only
global quantity to track, and keeping it above the top eigenvalue after each step replaces the coupled-top condition of section 3
(NEEDS WORK there).

### 10.2 Fresh polynomial per step: no flip for any mode, at any accuracy

With q a polynomial of degree d-1 (d products per step), mode lambda gets

    a(lambda) = c lambda q(lambda) = c [lambda / (lambda + mu)] [1 - r(lambda + mu)] ,

with r(nu) = 1 - nu q(nu - mu) the residual polynomial of the solve, r(0) = 1. One state per mode, so it cannot ring; it does not flip if
0 <= a <= 1, i.e. if 0 <= r <= 1 on [mu, Lambda + mu]. The design that gives this at every degree is a shifted Chebyshev residual moved
up to be nonnegative:

    r = (r_C + eps) / (1 + eps) ,   r_C(nu) = T_d(l(nu)) / T_d(l(0)) ,   eps = 1 / T_d(l(0)) ,   l maps [mu, Lambda + mu] to [-1, 1] ,

so 0 <= r <= 2 eps / (1 + eps) on the interval. **Stability (no flip, no ringing) holds for every mode at every degree; the degree buys
only accuracy, i.e. speed toward the rough end.** **[Audit, fork: this holds only for the eigenvalues of the step's own batch G that lie in [0, Lambda].
Outside the interval a Chebyshev polynomial grows like cosh(d arccosh |l|), so a top eigenvalue above Lambda is amplified, faster at
higher degree: section 10.7.]** Checked on [0, 200] with c = 1:

| mu | products d | max r | a at mu/10 | a at mu | a at 10 mu | a at Lambda | plain steps of 1/Lambda, same d: a at mu/10, mu, 10 mu |
|---|---|---|---|---|---|---|---|
| 2 | 10 | 0.42 | 0.056 | 0.439 | 0.529 | 0.573 | 0.010, 0.096, 0.651 |
| 2 | 20 | 0.071 | 0.087 | 0.494 | 0.846 | 0.920 | 0.020, 0.182, 0.878 |
| 0.2 | 30 | 0.45 | 0.053 | 0.423 | 0.504 | 0.546 | 0.003, 0.030, 0.260 |
| 0.2 | 60 | 0.086 | 0.086 | 0.496 | 0.837 | 0.913 | 0.006, 0.058, 0.453 |

The ideal per-mode rule c lambda / (lambda + mu) is 0.091, 0.5, 0.909 at mu/10, mu, 10 mu. **[Audit, fork: a degree of about
2 sqrt(Lambda / mu) reaches it to within ~10 % (d 20 at mu = 0.01 Lambda, d 60 at 0.001 Lambda); at d = sqrt(Lambda / mu) the step is
40-50 % short everywhere, e.g. a = 0.53 at 10 mu and 0.57 at Lambda, because the nonnegative shift bounds r by 2 eps / (1 + eps)
uniformly. Earlier text here: "sqrt(Lambda / mu) to 1.5 sqrt(Lambda / mu)".]** Plain steps with the same products are 3-18x slower at lambda ~ mu and below.
Caveat on the comparison: the d products of the polynomial are on one batch and one frozen linearisation; d plain steps would see d
batches and move the weights d times.

**Acceleration without ringing.** Chebyshev acceleration oscillates, but here the oscillation happens inside the step, on the frozen
linear model of the stage. Training only sees the final per-mode factor 1 - a(lambda), with a in [0, 1]: monotone for every mode. In the
chain's terms, one step is one stage, the polynomial is an accelerated solve of that stage's linear model, and the stage-error limit
(section 4) is what keeps that linear model valid. For this scheme: no per-mode oscillation in time at all, at a cost of d products per step. Confirmed in training: no sign
alternation at lags 1-10 in any decile (10.8).

**Why not conjugate gradients (Hessian-free).** The CG residual polynomial has its roots at the Ritz values, inside the spectrum, so it
is negative between them, and those modes are overshot (a > 1, a flip) until CG has converged. Example: 400 modes, 8 CG steps, residual
polynomial negative on 55 % of the modes (minimum -12), at eigenvalues from 0.5 to 183 (spectrum: 380 eigenvalues uniform on [0, 1]
and 20 uniform on [10, 200], numpy rng seed 0, right-hand side standard normal; the fork's audit got 42 % on its own spectrum, 10.7, so the
share depends on the spectrum; the sign change between Ritz values does not). A fixed nonnegative residual polynomial
avoids this by construction. It needs the interval [mu, Lambda + mu], not the right-hand side.

### 10.3 Carried solve: cheaper per step, with an accuracy window

Instead of solving afresh, keep z ~ (G + mu)^-1 x_hat and refine it once per step with an approximate inverse omega(G), stepping
Delta theta = -c z, with z updated after the step (step-aware order). Per mode (checked with sympy):

- the map on (x, z) has trace 2 - omega ((1 + c) lambda + mu) and determinant 1 - omega (lambda + mu); an exact inverse gives the roots
  0 and 1 - c lambda / (lambda + mu);
- the roots are real iff omega (lambda + mu) >= 4 c lambda (lambda + mu) / ((1 + c) lambda + mu)^2, and nonnegative iff
  omega (lambda + mu) <= 1;
- so every true mode needs the inverse within the window [theta(c), 1], with theta(c) <= 4 c / (1 + c)^2: c = 1 allows no
  under-estimate, c = 0.5 allows 11 %, c = 0.25 allows 36 %. Overshooting is never allowed.

A single scalar omega violates the window around lambda ~ mu, where those modes ring; this is momentum's ringing in this language. A
poor preconditioner (the Kronecker form is off by up to ~50x, section 9.1) violates it too. With omega(G) a fresh polynomial of section
10.2, the window holds wherever that polynomial is accurate to 1 - theta(c). The carried state then improves the accuracy over steps
when x_hat changes slowly, but it cannot relax the window. The fresh polynomial is the simpler and safer form. The carried form is
worth it only if d has to be small and the inverse can be kept inside the window.

### 10.4 The full scheme's closed loop

Per mode, with x the gradient coordinate, e = x - x_hat the filter error, the step-aware filter (gain K) and either step form:

- fresh polynomial: [x, e](t+1) = [[1 - a(lambda), a(lambda)], [0, 1 - K]] [x, e](t) + noise, with roots 1 - a(lambda) and 1 - K;
- carried solve: the 3 x 3 map on (x, z, e) is block triangular, and its characteristic polynomial factors into the (x, z) quadratic of
  10.3 times (z - (1 - K)) (sympy).

The filter adds only the root 1 - K, whichever step form is used: the separation principle (section 6) holds for the whole scheme.
The conditions are those of the step form plus 0 < K <= 1, and a step's effect predicted exactly (section 6: under-prediction opens a
complex-root window).

### 10.5 The gain as a function of G (assumption)

[Moot for the current method (no filter). R(lambda) was checked (10.7b: slope 0.90-0.92); Q(lambda) was not.]

Under the common approximation that the minibatch gradient-noise covariance is proportional to the Gauss-Newton matrix (noise along a
mode ~ lambda / B), the observation noise R and the steady-state gain depend only on lambda, so K = K(G) is applied by products as
well, and no per-mode filter state has to be stored or transported (section 6's open problem). **Not verified for these runs.** The
check: split-batch noise variance of the gradient along a few Lanczos directions of G, against their eigenvalues. It needs no training.

### 10.6 The method, as it stood before training, and what was open

[Superseded by the Current status block; the per-item status flags below record what has been measured since.]

Per step: (i) one forward-mode and backward pass per product, d products; (ii) the step -c q(G) x_hat with the nonnegative-residual
polynomial on [mu, Lambda + mu]; (iii) the stage-error check on the step (section 4), which sets mu [as run: mu = 0.01 Lambda fixed and the check only halves; stage error
0.006 against 0.1, so mu was not set by the rule, 10.8]; (iv) [moot: no filter in the current method] the step-aware filter
prediction (one product) and update with K(G); (v) Lambda kept above the top eigenvalue by a few Lanczos steps reusing products,
carried between steps, with a margin.

Open:
1. **Lambda's margin (the central risk; audit, section 10.7).** [Measured: did not arise at these checkpoints (top spread +-0.5 %, the
   step's products find the top; in training the top stayed at 194-199 against Lambda ~ 290). Remains a risk elsewhere; norm guard
   NEEDS WORK.] Drift per step (at most (1 + epsilon)^2 at the top plus the rotation term, section 3), the batch-to-batch spread
   of the top eigenvalue (route A's 1.33, section 9.1), and the residual-curvature term of the Hessian (open question 8).
2. **mu.** The resolution floor of degree d is about 4 Lambda / d^2 (d ~ 2 sqrt(Lambda / mu), 10.7), and the stage-error floor is
   section 4's. mu = max of the two, so d is the price of reaching further into the rough end.
3. **Cost.** [Measured: 23 products, 3.2 s per step, ~22x a SOAP step; at d 20, mu 0.01 Lambda the per-step progress did not pay for it
   (10.8).] d products of about 2-3 passes each, against one pass for a plain step: d ~ 20-60 at mu = 0.01-0.001 Lambda (audit:
   d ~ 2 sqrt(Lambda / mu) for ~10 % accuracy; the earlier "10-60" took d = sqrt(Lambda / mu) at the low end). Whether the
   per-step progress at the rough end pays for it is the question for the first experiment.
4. **Batch.** The polynomial is designed for the batch's G; its guarantee for the population needs Lambda to cover other batches' top
   eigenvalues (1.33 in route A: the exact inverse on one batch is not exact on another).
5. **The noise assumption of 10.5.** [R(lambda) checked: slope 0.90-0.92 (10.7b); Q(lambda) not checked; moot without a filter.]
6. **Literature.** Polynomial preconditioning and Chebyshev semi-iteration (classical numerical linear algebra); Hessian-free
   optimization (Martens 2010) uses CG, which flips modes before convergence (10.2); whether nonnegative-residual polynomial steps
   inside a trust region have been used for network training is to be checked.

### 10.7 Audit (fork, 2026-10-18)

Independent checks (CPU, no data; `optimizer/audit_sec10.py`, run in the Shifter image for sympy):

- **Verified.** The 10.2 table, every entry, including the plain-step column. The 10.3 algebra (sympy): trace 2 - omega ((1 + c) lambda
  + mu), determinant 1 - omega (lambda + mu), roots 0 and 1 - c lambda / (lambda + mu) for the exact inverse, the real-root condition
  and the window theta(c) = 4 c / (1 + c)^2 (0 / 11 / 36 % at c = 1 / 0.5 / 0.25). The 10.4 factorisations (sympy): fresh step roots
  1 - a and 1 - K; carried step with the filter, characteristic polynomial = (t - (1 - K)) x the 10.3 quadratic, with the order step ->
  filter -> refine z on the new estimate. The CG claim of 10.2 qualitatively (8 CG steps, 400 modes in [0.5, 183], gradient weight
  ~ sqrt(lambda): residual polynomial negative on 42 % of the modes, 16 % of modes with a > 1; the note's 55 % / minimum -12 come from a
  spectrum and right-hand side not given in the note).
- **Corrected inline:** the degree needed is ~2 sqrt(Lambda / mu), not sqrt to 1.5 sqrt (10.2, 10.6 item 3).
- **The stability guarantee is fragile at the top.** a(lambda) for lambda = Lambda (1 + x) above the design interval, Lambda 200,
  mu 2 (flip if a > 1; growth if a < 0, i.e. the mode's coordinate multiplied by 1 - a > 1):

  | c, d | x = 1e-4 | 1e-3 | 0.01 | 0.05 | 0.1 | 0.33 |
  |---|---|---|---|---|---|---|
  | 1, 20 | 0.92 | 0.89 | 0.00 | -125 | -4,483 | -5.6e7 |
  | 1, 21 | 0.99 | 1.02 | 1.92 | 162 | 6,889 | 1.4e8 |
  | 0.8, 20 | 0.73 | 0.71 | 0.00 | -100 | -3,587 | -4.5e7 |
  | 0.5, 20 | 0.46 | 0.44 | 0.00 | -62 | -2,242 | -2.8e7 |

  A top eigenvalue 5 % above Lambda multiplies that mode by ~100 in one step; with odd d and c = 1, 0.1 % above Lambda already flips it.
  Lowering c does not help beyond the interval. Higher degree makes it worse. So Lambda must be a strict upper bound, with margin,
  every step, and:
  - **Lanczos gives the wrong side:** Ritz values are lower bounds of the top eigenvalue (10.6 (v) proposes Lanczos reusing the
    polynomial's products; that Krylov space starts from x_hat, which may carry little weight on the top direction). An upper estimate
    is needed: a safety factor on a power / Lanczos estimate from random starts, and the factor has to cover the drift during the step and
    the probe-to-step batch difference. Widening the interval to [mu, m Lambda + mu] costs a factor sqrt(m) in degree (m = 1.5: +22 %).
  - **A free safeguard exists for the catastrophic case:** the filter prediction already computes G Delta theta. Inside the interval
    every mode's factor 1 - a is in [0, 1], so ||x_hat + G Delta theta|| <= ||x_hat||. A mode with |1 - a| > 1 (a < 0 or a > 2, the
    growing modes of the table) shows as a norm increase when it carries weight: reject the step and raise Lambda. It does not detect a
    mode with 1 < a < 2 (flipping but not growing, e.g. odd d just above Lambda), nor a growing mode with little weight in x_hat. It is
    a guard, not a guarantee; it should be part of the method before any training run.
- **"Every true eigen-direction follows a known scalar map" (10.1) is for the step's batch only.** On other data the step operator is
  J_B' p(G_B) J_B'^T, not a function of G_B': directions with curvature on B' but little on B are amplified by q(small) ~ 1 / mu. That is
  route A's 1.33 on another batch (section 9.1), and it applies to the polynomial step as much as to the exact solve. Open item 4 says so;
  the per-mode claims of 10.1-10.4 should be read with it.
- **10.5 needs two assumptions, not one.** A steady-state gain K(lambda) needs the process noise Q of the coupling w as a function of
  lambda as well as R; the proposed split-batch check tests R only.
- **The rough end below mu still moves at one step size** (a ~ c lambda q(0) there), the global-learning-rate behaviour section 4 already
  names; with d ~ 20 and Lambda ~ 200 that is everything below ~ 2. How much of the spectrum lies there is not measured.
- **For the proposed first training comparison (proposed order, item 2, below):** include the safeguard above and a Lambda margin, log every step's predicted
  factor check and the number of rejected steps, and compare per unit of compute counting d products at their measured cost.

Proposed order of the first measurements [both run since: results in 10.7b and 10.8]:
1. The noise assumption of 10.5 on stored checkpoints: split-batch gradient-noise variance along a few Lanczos directions of G against
   their eigenvalues, with exact products. No training; a few minutes.
2. A short training comparison from a stored checkpoint: the fresh polynomial step at d ~ 20 (mu ~ 0.01 Lambda) against SOAP.
   Measured: per-mode monotonicity (no sign alternation; section 6), the stage error per step, the top eigenvalue against Lambda,
   and loss per unit of compute.

### 10.7b Results of the first check (2026-10-18)

**Noise against curvature (assumption of 10.5).** `optimizer/noise_vs_curv.py`, seed 3, step 24,000, exact products. 60 directions: 40
Ritz vectors of G on 32 pairs, spreading down from the top, and 20 random. lambda_u = u^T G u on 64 other pairs; per-sample noise
variance from 64 batches of 8.

| Checkpoint | lambda_u range | slope of log var on log lambda | correlation | var / lambda, 5-95 % | random directions, 10-90 % | Ritz directions, 10-90 % |
|---|---|---|---|---|---|---|
| SOAP 24k | 3.7e-5 .. 194 | 0.90 | 0.97 | 5.7e-7 .. 3.4e-5 (60x) | 6.9e-6 .. 1.9e-5 (3x) | 6.1e-7 .. 3.0e-5 (50x) |
| per-mode Kalman 24k | 1.7e-4 .. 1705 | 0.92 | 0.98 | 2.3e-7 .. 7.5e-6 (33x) | 1.9e-6 .. 4.4e-6 (2x) | 2.4e-7 .. 6.8e-6 (28x) |

Over 6-7 orders of magnitude of lambda the noise follows the curvature with a slope a little below 1. Toward the rough end (random
directions) the ratio is constant within 2-3x. Among the top directions it varies 30-50x, but those directions carry a persistent mean:
mean^2 / noise variance of the batch mean is 1.5-205 there, against <= 1 elsewhere. So K(lambda) from lambda alone would misestimate the
observation noise by up to ~10x along some top directions, where the signal is strong. Within 2-3x, the assumption holds toward the
rough end, where the filter would matter most [moot: no filter in the current method].

**The polynomial step in the training harness (smoke).** `optimizer/poly_step.py`, `swin_kalman.py --poly d`. From SOAP 24k seed 3,
10 steps on the login GPU, d = 20, delta = 0.01, c = 0.5, margin 1.5, curvature on 32 of the 128 pairs:
- 23 products per step, about 5 s per step on the shared login GPU.
- Power-iteration top eigenvalue 141 -> 195 over the first steps; Lambda = 1.5x that.
- Stage error 0.006-0.009, no halving.
- Validation 0.00282 at the checkpoint, 0.00258 after 5 steps, 0.00253 after 10.

The drop is of the size a SOAP cooldown also gives (the 24k decay branches of the long runs reached ~0.002; the 8,000-step cooldown of 10.8 reached 0.00139), so the comparison needs a SOAP-cooldown arm,
not only constant-lr SOAP. First version of the code: the harness's TF32 forward made the measured stage error ~15 at every step size
(TF32 noise ~1e-3 swamps J Delta); the step now runs in fp32.

## 11. What a per-mode method gives up by leaving the edge of stability (literature, 2026-10-18)

Question (user): is the edge of stability (EoS) only beneficial because of a single global learning rate, so that a per-mode method
sidesteps it? Web literature search (Exa was not available; built-in web search). The answer splits into three effects.

1. **Speed: yes, a global-step effect, and the per-mode method subsumes it on the linear model of a stage.** [Not shown in measured
   progress: in training the polynomial step was slower per unit time and stalled (10.8).] Steps above 2/L help gradient descent because one scalar
   step size cannot fit a spread spectrum. Time-varying schedules with occasional steps above 2/L ("silver" stepsizes, Altschuler and
   Parrilo) accelerate gradient descent on convex problems, with an iteration count of about eps^-0.786 [1]. That is a scalar schedule
   approximating the acceleration a polynomial in the operator gives directly. The step of section 10.2 is such a polynomial (Chebyshev,
   with the oscillation kept inside the step), so this benefit is already in it. THEORY 21(b)4's "edge effect beat gradient flow at
   equal rescaled time" was measured with a global learning rate and is this kind of effect.
2. **Implicit regularization toward flat regions: tied to the global step's constraint, but not a speed effect.** At the EoS, gradient
   descent follows projected gradient descent under the constraint sharpness <= 2 / eta (self-stabilization; Damian, Nichani and Lee
   [2]). A per-mode step, whose size follows each eigenvalue, has no such constraint, so it does not bias the trajectory toward low
   sharpness. Adaptive methods already lose part of it: full-batch Adam converges to higher-curvature solutions than full-batch gradient
   descent [3]. Whether low sharpness helps test error is contested: larger learning rates lower the top Hessian eigenvalue at every batch
   size, but the generalization benefit sometimes vanishes at larger batch sizes [4]; flatness implies generalization only under
   conditions on the data [5]. If a flatness bias is wanted, it would have to be added explicitly (for example as a penalty), not
   recovered by returning to the edge.
3. **Feature learning: the real risk, and it is not about the global step.** Instabilities at large learning rates (catapults) push the
   network into regions with smaller top Hessian and kernel eigenvalues and have been tied to feature learning and generalization [6, 7].
   More directly: **exact Gauss-Newton, studied in deep reversible networks where it is tractable, generalizes poorly. In mini-batch
   training its progress saturates quickly even on the training loss, it overfits each mini-batch, and the neural tangent kernel and the
   representations hardly change: it stays in the lazy regime** [8]. In this project's terms (THEORY sections 7-8): the kernel is lifted
   by the stage identity's Q term, which is driven by the residual. A step that removes the residual along the current kernel's modes
   at the rate a = c in one stage removes the drive for the lift before the features have moved. That is a property of fitting too
   efficiently in the current kernel, whatever the learning rate, and the polynomial step has it toward the smooth end by design.
   Preconditioning can help or hurt generalization depending on label noise, misspecification and how the signal aligns with the
   features, and interpolating between gradient descent and natural gradient can beat both [9]: in this method the interpolation knobs
   are c and mu (mu large is gradient-descent-like).

Consequence for the method:
- The comparison (10.8) measures training and validation loss against compute. It has to be read for laziness
  too: if validation stalls while the batch loss keeps falling, or if the kernel stops changing, that is effect 3.
- A measurable proxy: the change of the top eigenvalues and eigen-directions of G per unit of loss decrease, polynomial step against
  SOAP.
- Design implication to think through: the rate a = c is the right per-mode rule for stability. It may be the wrong rule for learning,
  if the residual along a mode is also what drives the feature change that lifts the rough end (open question 9).

9. **(open question) Fitting rate against feature learning.** Should a(lambda) toward the smooth end be held below c, so that the residual
   that drives the lift (THEORY sections 7-8) is not removed faster than the features can move? And how would the rate be set from the
   theory rather than tuned?

Sources:
[1] Altschuler and Parrilo, silver stepsizes; https://arxiv.org/pdf/2412.05497 (proximal extension, states the rate),
    https://www.researchgate.net/publication/387045408_Acceleration_by_Stepsize_Hedging_Multi-Step_Descent_and_the_Silver_Stepsize_Schedule
[2] Damian, Nichani, Lee, Self-stabilization, ICLR 2023; https://arxiv.org/abs/2209.15594
[3] Cohen et al., Adaptive gradient methods at the edge of stability; https://arxiv.org/pdf/2207.14484
[4] Kaur et al., On the maximum Hessian eigenvalue and generalization; https://proceedings.mlr.press/v187/kaur23a/kaur23a.pdf
[5] Generalization below the edge of stability: the role of data geometry; https://arxiv.org/pdf/2510.18120
[6] Lewkowycz et al. 2020 (catapult phase), as summarised in https://arxiv.org/pdf/2310.17087
[7] Catapults in SGD: spikes in the training loss and their impact on generalization through feature learning; https://arxiv.org/pdf/2306.04815
[8] Buffelli et al., Exact, tractable Gauss-Newton optimization in deep reversible architectures reveal poor generalization, NeurIPS 2024;
    https://arxiv.org/abs/2411.07979
[9] Amari et al., When does preconditioning help or hurt generalization?, ICLR 2021; https://arxiv.org/abs/2006.10732

### 10.8 First training comparison: the polynomial step alone (2026-10-18; job 59972205, seed 3; seed 4 not run, user decision)

From SOAP 24k seed 3, in the training harness (code d298624, `optimizer/launch_polycmp.sh`, relaunch with per-GPU pinning after a
placement bug; outputs `$SCRATCH/poly/run/`). Polynomial step: d = 20, delta = 0.01, margin 1.5, curvature on 32 of the 128 pairs,
raw minibatch gradient (no filter), 600 steps.

| Arm | Validation at the end | Training time | Per step |
|---|---|---|---|
| SOAP, linear cooldown to 0 over 8,000 steps | 0.00139 | 1,162 s | 0.145 s |
| SOAP, constant lr, 8,000 steps | 0.00279 | 1,183 s | 0.148 s |
| Polynomial, c = 1, 600 steps | 0.00223 | ~1,900 s | 3.2 s |
| Polynomial, c = 0.5, 600 steps | 0.00228 | ~1,900 s | 3.2 s |

- **Oscillation.** Per-mode autocorrelation of block 1's gradient (786k modes, SOAP basis fixed at the start, 550 steps after a 50-step
  settle; `osc_probe.RingProbe`, the measurement of OSCILLATION_BY_OPTIMIZER.md). c = 0.5: lags 1-10 between +0.03 and +0.05 in every
  decile; 25-31 % of modes have lag 1 < 0. c = 1: lag 1 -0.02 to +0.03, lags 2-10 +0.02 to +0.04; 33-57 % negative at lag 1. White-noise
  band of one mode's lag 1: about +-0.045. Against SOAP (lag 2 -0.13 to -0.25) and per-mode Kalman (lag 1 -0.18 to -0.23, lag 2 -0.35 to
  -0.48, 99-100 % negative): **no sign alternation at any lag in any decile.** The small flat positive correlation is a slowly varying
  mean plus noise, i.e. the monotone per-mode behaviour of section 10.2.
- **Stability.** No step halved (stage error median 0.006, maximum 0.018). The tracked top eigenvalue went 141 (the unconverged first power
  estimate; exact at the checkpoint: 194) -> 194-199 and stayed there; Lambda = 1.5x it at every step, so the top never came near Lambda.
  No sharpening. The run had no norm guard; stage-error halving was the only protection. **A flat top is also no lift at the top: consistent
  with laziness (section 11, THEORY 20(iv)); the rough end was not measured (NEEDS WORK).**
- **Progress.** A fast drop over the first ~50 steps (0.00282 -> 0.0024), then a stall near 0.0023. Per step about 22x the cost of a SOAP
  step (3.2 s against 0.145 s; the harness's s_per_step divided by the absolute step number, which gave 0.036 s and "80x" before this
  correction). At equal time the SOAP cooldown is far ahead.
- **Reading.** The residual gradient per mode is near white once the step has removed the predictable part. The fork's guarded run
  (login GPU, 300 steps) found the one-step prediction without a filter slightly worse than zero (innovation ratio 1.12-1.28). Both
  were read as the noise floor of an unfiltered step. **That reading was wrong: an 8x gradient batch left the stall unchanged (addendum
  below; section 12).** A slower lift (section 11) is not excluded; the top eigenvalue did not
  move, the rough end was not measured.
- **Next** (section 10.6, revised) [Superseded by the addendum and section 12: (a), (b) and (d) are dropped (noise arms); (c), the
  hybrid, stays as a cost option; the norm guard stays (NEEDS WORK)]: arms that cut noise and cost while staying inside the stability radius. (a) A large gradient batch
  (the gradient is ~1 of ~24 passes per step). (b) The step-aware filter with a scalar gain. (c) A hybrid: the polynomial every k
  steps, with plain steps at eta = 1/Lambda in between (a(lambda) = lambda / Lambda <= 1 for every mode, one pass). (d) The hybrid
  plus the filter. Plus the fork's norm guard.
- **Addendum (2026-10-18): the stall is not gradient noise.** Same step (c = 1, d = 20, delta = 0.01) with the gradient on 1,024 pairs
  (`--poly_gb 1024`; curvature still on 32), 100 steps from SOAP 24k seed 3, login GPU: validation 0.00244 / 0.00239 / 0.00237 / 0.00235
  at steps 25 / 50 / 75 / 100, against 0.00244 / 0.00240 / 0.00237 / 0.00236 with 128 pairs. The late step norm fell (9.0e-4 vs 1.6e-3),
  so the noise was removed, but progress did not change. Remaining candidates: (a) the damping mu = 0.01 Lambda ~ 2.9 freezes every mode
  with lambda << mu (a = c lambda / mu), and the measured spectrum reaches 1e-4; the stage error (0.006) is far below its limit (0.1), so
  mu is set much more conservatively than the stage-error rule of section 4 would; (b) a slower lift (section 11). Next test: delta =
  0.001 with d ~ 60. Supporting this: the fork's `stage_curv.py` (commit be99d2b; SOAP 24k s3, 2 batches) found stage errors 0.010 /
  0.015 / 0.022 at mu = 0.01 / 0.003 / 0.001 Lambda (d 20 / 37 / 64) and 0.087 at 4x the step at 0.001; the second-order term predicts it to
  1-2 %; the kernel's change is not the binding limit at these step sizes.

## 12. Batch noise is not the limit (consolidated, 2026-10-18)

The same conclusion has come out of four separate measurements. It is stated here once, so that no design is built on noise again.

| Measurement | What it shows | Source |
|---|---|---|
| Step-to-step gradient fluctuation per mode (SOAP 24k, seeds 3-4) | batch noise is the minority: 6-41 % of V(1) at batch 128 depending on the estimate and the bin; 66-82 % survives with the batch frozen; above batch 256 the fluctuation barely falls | facts note F2-F4 |
| SOAP's basis rotation | batch 512 rotates the basis as much as batch 128 | facts note F8 |
| Curvature between batches | the top eigenvalue of G varies by +-0.5 % across 8 batches of 32; one batch's top direction scores within 0.3 % of another's | fork, `$SCRATCH/polyfork/prereq_s*.json` |
| Progress of the polynomial step | an 8x gradient batch (1,024 pairs) leaves validation unchanged to <1 % over 100 steps (0.00235 vs 0.00236) | section 10.8 addendum |

**Statement.** At batch 128 on this problem, minibatch noise is a minority of the gradient's step-to-step fluctuation. It does not
drive the basis rotation, does not change the curvature's top, and has no measurable effect on the polynomial step's progress (one seed, 100 steps, c = 1). Some batch noise propagated through the
optimizer is present at the smooth end (F4: ~17 %). What
remains is deterministic: the dynamics of the step and of the kernel.

**What this changes in the method.**
- The noise-injection argument of section 6 (a^2 R per step) is correct algebra but not the bottleneck.
- The Kalman filter is not needed as a noise remedy and is not part of the current method. Whether a filter is useful as a model of the
  deterministic per-mode dynamics is open: the unfiltered one-step prediction did worse than predicting zero (10.8, fork). (The earlier
  per-tensor Kalman line was dropped for a different reason: too much work for the payoff, with no theory predicting it.)
- The stall of the polynomial step (10.8) has to be explained by the step rule or by the kernel: the damping mu freezing the rough end,
  or a slower lift (section 11).
- No further arm should be justified by noise reduction without a measurement that noise matters for it.

## 13. A Kalman filter on the parameters: uncertainty-weighted steps that zero the error (2026-10-18; derivation, not yet tested)

**Why this was not the first choice (record).** The filter of section 6 was designed as a filter on the gradient, to average batch noise.
When batch noise turned out not to limit progress (section 12), the filter was dropped. That framing was too narrow. The uncertainty that
matters is in what each step assumes about each mode: the curvature lambda_k and the residual along it, which are least reliable toward
the rough end (tiny eigenvalues, directions partly specific to the 32-sample curvature batch). The polynomial step treats every lambda
as exact and then damps everything below a hand-set mu. That damping is what brought spectral bias back (10.8: ~90 % of the residual
sits below lambda ~ 0.01, 30-300x below mu). The earlier per-tensor Kalman runs were a filter on the gradient with a random-walk
prediction, i.e. EMA momentum with an adaptive gain (section 6). The filter below is a different object: a Kalman filter on the
parameters (extended Kalman filter, EKF).

**The update.** State theta with covariance P; the batch outputs are an observation y = f(theta) + v, cov v = sigma^2 I. One Kalman
correction per batch:

    Delta theta = - P J^T (J P J^T + sigma^2 I)^-1 r = - P^1/2 (G_P + mu_R I)^-1 P^1/2 g ,   G_P = P^1/2 G P^1/2 ,   mu_R = 2 sigma^2 / N

(push-through identity, with G = (2/N) J^T J, g = (2/N) J^T r). **This is the polynomial step of section 10 with c = 1, applied to the
preconditioned operator G_P, with the damping mu set by the observation uncertainty instead of by hand.** All of 10.1-10.4 carries over:
exact products, the nonnegative-residual polynomial, the stage-error check, the Lambda bound (now on G_P).

**Per mode** (eigen-directions of G_P, eigenvalue lambda_P): a = lambda_P / (lambda_P + mu_R), always in [0, 1): no flip, no ringing.
- well measured (lambda_P >> mu_R): a -> 1, the step zeros the residual along the mode;
- uncertain (lambda_P << mu_R): the step shrinks in proportion to the uncertainty.

**The covariance carries what the data has and has not measured.**

    P+ = P - P J^T (J P J^T + sigma^2 I)^-1 J P + Q

Per mode (scalar model, observation coefficient h with h^2 ~ lambda): p+ = p mu_R / (lambda p + mu_R) + q. Directions the data keeps
measuring (the smooth end) shrink their p; directions it barely sees (the rough end) keep a large p, so their effective damping
mu_R / p stays small and they are reached.

**Steady state: the rate goes from lambda to sqrt(lambda).** For the scalar model the steady-state Riccati solution gives a per-mode
rate a* = h^2 P- / (h^2 P- + R). With rho = h^2 q / R small, a* ~ sqrt(rho), i.e. **a* ~ sqrt(lambda q / R) toward the rough end, and
a* -> 1 toward the smooth end.** Gradient descent fits mode lambda at a rate ~ lambda (spectral bias); the steady-state filter fits it at
~ sqrt(lambda), with constants set by q and R, not tuned. A spread of 1e5 becomes an effective spread of ~ 300. To be checked:
the scalar model's h, q and R against the real ones.

**What sets R and Q (not tuned).**
- **R, the measurement uncertainty.** Treating the 65,536 outputs per sample as independent observations overstates the information
  (they are a spatially correlated field), which would make mu_R tiny and the step an exact Newton step on the batch, the
  batch-overfitting of exact Gauss-Newton (section 11). The relevant uncertainty is how much a different batch would say otherwise. Per
  mode in parameter space that is the batch-to-batch variance of the gradient coordinate, measured in 10.7b: var_k ~ kappa lambda_k / B
  (slope 0.90-0.92, kappa ~ 6e-6 at the median for SOAP 24k). With R_k ~ kappa lambda_k / B the per-mode damping becomes
  mu_k = kappa / (B p_k): uniform in lambda, so all the anisotropy comes from p_k. (Batch size enters through the damping, not through
  noise injection; this is consistent with section 12, where mu was fixed.)
- **Q, the drift.** How much the parameters' meaning changes per step: the kernel's change over a step, measured by the stage error and
  by the second-order term (the fork's stage_curv.py: predicted to 1-2 %). Q is to be derived from that, not tuned.

**Structure of P (the cost question).** The full P is 3M x 3M. Options:
- **diagonal in the fixed parameter coordinates.** No basis to rotate (the coordinates do not move), cheap. The steady-state diagonal
  approximately gives P ~ diag(G)^-1/2, which is Adam's 1/sqrt(v) when the noise is proportional to G (10.7b). So Adam is a crude steady-state
  diagonal EKF without the solve: the literature says the same (Aitchison 2020: Bayesian filtering unifies adaptive and non-adaptive
  methods; Ollivier 2018: online natural gradient is an EKF). Here the solve with exact products is kept, so cross-layer coupling is
  handled exactly and only the uncertainty is approximated.
- **per-layer Kronecker.** Closer to the true covariance, but its factor eigenbases rotate: it brings back a moving stored basis, which
  the method left for that reason. Not first.
- **low rank plus diagonal.** Possible later.

**Relation to the current method.** With isotropic P = p I the update is the polynomial step with mu = mu_R / p: one damping for all
modes. So the polynomial step of 10.8 is an isotropic EKF, and its spectral-bias floor is the isotropy. The fix is the anisotropy of P.

**First check (no training).** On the stored SOAP 24k checkpoint, with exact products: build diag(G) by random-sign probes in the
fixed coordinates; for P = I, P = diag(G)^-1/2 and P = diag(G)^-1, compute the spectrum of G_P (Lanczos) and the residual's spectral
measure in the matching output-space kernel K_P = (2/N) J P J^T (Lanczos started from the residual: where the residual's energy sits). Report
Lambda_P, the share of the residual's energy below mu = 0.01 Lambda_P and below 0.001 Lambda_P, and the degree d ~ 2 sqrt(Lambda_P / mu)
needed. It decides whether a diagonal P in fixed coordinates pulls the rough residual into reach. About 5 minutes on a login GPU.

Open: the scalar model's h, q, R against measurements; whether mu_R from kappa / (B p) and the steady-state P ~ diag(G)^-1/2 agree; the
transient before steady state (initial P); Q from the measured kernel drift; the diagonal P's covariance update (decoupled EKF) in
fixed coordinates.

### 13.1 First check: a diagonal preconditioner does not pull the residual into reach (2026-10-18)

`optimizer/precond_spectrum.py`, SOAP 24k seed 3, batch R (32 pairs, N = 2.1M outputs), exact products; diag(G) from 64 output probes
(median 9.7e-5, 1-99 % 1.0e-6 .. 1.4e-2); Lanczos 60 steps on G_P, 80 steps from the residual in K_P = (2/N) J P J^T; 79 s.

| P | Lambda_P | residual energy below 1e-2 / 1e-3 / 1e-4 / 1e-5 x top | energy-weighted eigenvalue / top |
|---|---|---|---|
| identity | 194 | 0.94 / 0.87 / 0.79 / 0.70 | 1.3e-2 |
| diag(G)^-1/2 (steady-state diagonal EKF, ~ Adam) | 3.1e3 | 0.93 / 0.85 / 0.74 / 0.63 | 9.7e-3 |
| diag(G)^-1 (Jacobi) | 1.1e5 | 0.91 / 0.80 / 0.57 / 0.57 | 1.1e-2 |

- In every metric 57-70 % of the batch residual's energy sits below 1e-5 x the top eigenvalue, and 80-87 % below 1e-3. A diagonal
  preconditioner in fixed coordinates moves at most ~10 % of the energy upward. Reaching 90 % of the energy would take a polynomial of
  degree ~ 900-1500.
- **Reading.** For any positive-definite P, K_P = J P J^T has the same range as J, so a residual component (nearly) orthogonal to J's
  range stays (nearly) unreachable whatever the preconditioner. Here most of the residual is in directions the current kernel barely
  represents. No step within the current kernel (exact Newton, EKF, any preconditioned polynomial) can remove it at this checkpoint. Only
  a change of the kernel can: the lift, which in this project's theory is feature learning (THEORY 8, 20(iv)).
- **Consequence.** The per-mode fitting machinery (sections 10, 13) is not where the remaining error is. The binding question is how the
  step makes the kernel grow along the residual: open question 9, now central. A step that fits the current kernel efficiently (minimal
  parameter motion per unit fit) is the opposite of what grows it. That is consistent with the stall (10.8) and with SOAP, whose
  residual sits higher in the spectrum (fork: energy-weighted lambda ~ 5 against 0.3-0.5 for the polynomial arms).
- Limits: one checkpoint and batch; 80 Lanczos steps lump the lowest end, so how the low energy is spread below 1e-5 is not resolved;
  per-layer Kronecker and low-rank P were not tried (Kronecker would bring back a rotating basis). The range argument applies to every P.

### 13.2 Reaching the rough end within the current kernel: the mu sweep, one big step, SOAP (fork, 2026-10-18)

All from SOAP 24k seed 3, exact products, `optimizer/polystep.py` and `optimizer/bigstep.py` (code c73b3d4, 737ae60). Residual
spectral distribution: Lanczos on the probe batch's kernel K = (2/N) J J^T (32 pairs) started from its residual, 40 steps (the lowest end
is lumped: "below 0.01" is reliable, its spread below is not).

**Training, 200 steps, raw gradient, c = 0.5, Lambda = 1.5 x top** (job 59974269, `$SCRATCH/polymu/`). Rough-end energy = residual
energy at lambda < 0.01 on the fixed probe batch (4,859 of 6,097 at the start, 80 %).

| Arm | Wall | Validation (polystep's 256-pair set) | Residual energy | Rough-end energy | Energy-weighted lambda |
|---|---|---|---|---|---|
| start | - | 2.451e-3 | 6,097 | 4,859 | 1.57 |
| poly mu 2.9 (0.01 Lambda), d 20 | 698 s | 2.020e-3 | 5,131 | 4,644 (-4 %) | 0.30 |
| poly mu 0.88 (0.003 Lambda), d 37 | 1,138 s | 1.944e-3 | 4,946 | 4,496 (-7 %) | 0.27 |
| poly mu 0.29 (0.001 Lambda), d 64 | 1,836 s | 1.873e-3 | 4,768 | 4,344 (-11 %) | 0.25 |
| SOAP, linear cooldown over 8,000 steps (stopped at 2,800: data-buffer bug in polystep.py) | 1,163 s | 1.998e-3 | 4,988 | 4,145 (-15 %) | 2.63 |

- Every polynomial arm clears the spectrum above ~0.3 within ~25 steps and then drains the rough end only at the edge of mu: lowering
  mu helps a few % per step down. No guard rejection; stage error 0.005-0.011.
- SOAP keeps energy at the stiff end (energy-weighted lambda 2.6; its edge-of-stability oscillation) but drains the rough end faster per
  unit time (-15 % against -7 % at equal wall). Its per-step rate at the rough end is comparable to the polynomial's below mu (diagonal
  a in its basis ~1e-3, against c lambda / mu ~ 5e-3 at lambda 0.003, mu 0.29); it takes ~14x more steps in the same time (0.036 s
  against 3.5-9 s) [correction, revision 4.1: 0.036 s was the harness's s_per_step bug; the true SOAP step is 0.145 s, so ~25-60x more steps
  in the same time]. Its EMA momentum gives no rate gain to slow modes (rate ~ a for small a).
- So the polynomial step spends its products on exact steps at the stiff end, which holds ~7 % of the residual.

**One fresh big step, no training** (`$SCRATCH/kx_tests/bigstep_soap24000_s3.json`, `bigstep_full.log`). Step on batch B (gradient and
curvature on NC pairs), held-out loss on 256 pairs from other chunks; held-out probe residual energy 5,827 at the start.

| Step (curvature pairs, mu, degree) | Products | Own-batch loss | Held-out loss | Held-out probe residual energy | Stage error |
|---|---|---|---|---|---|
| 32, 2.9, 20 (the current step) | 39 | -4.5 % | -3.5 % | 5,621 | 0.009 |
| 32, 0.01, 342 | 361 | -21.6 % | -10.8 % | 5,183 | 0.053 |
| 256, 0.1, 108 | 127 | -9.4 % | -8.5 % | 5,332 | 0.024 |
| 256, 0.01, 342 | 361 (524 s) | -14.5 % | -12.1 % | 5,130 | 0.037 |

- One step reaching lambda ~ 0.01 removes ~3x what the current step does on held-out data, and touches energy below lambda ~ 0.03.
- With curvature on 32 pairs half of the gain is fitting that batch (-21.6 % own, -10.8 % held out); with 256 pairs the gap is 2.4
  points. The rough-end curvature of a 32-pair batch is largely batch-specific; the rough-end step needs a larger curvature batch.
- Consistent with 13.1: the step reaches down to ~5e-5 x the top, not the energy below 1e-5 x the top.

**Amortising the cost (next, built).** A per-step factor that stays in [0, 1] cannot act below ~Lambda / d^2 (Markov's inequality), so
splitting one high-degree polynomial over several steps requires large transient growth of other modes (a 342-degree residual split
into 17 steps of degree 20: per-step factors up to 1e32 with an interleaved root order; `audit` scratch check), which a changing batch and
kernel would not cancel. Spreading the cost instead: an occasional big solve whose Ritz pairs are cached and reused,
Delta = -c sum_j y_j (y_j . g) / (theta_j + mu) over well-converged pairs (residual <= 0.1 (theta + mu)), at no product cost per step
(Krylov subspace recycling). `optimizer/cachestep.py` measures, over 20 steps taken with the cached step: the held-out gain of the cached
step against a fresh degree-20 step and a fresh big solve (steps 0, 10, 20), the guard ratio, the true top a of the cached operator, and
the drift of the cached Ritz values on the fixed refresh batch. Smoke (32 pairs, 16 Lanczos steps) runs; the full run needs a node
(a 256-pair refresh takes ~9 min and ~34 GB).

**Result of the cache test** (job 59976348, `$SCRATCH/cachestep/*.json`, `*.log`; refresh on 256 pairs; 20 steps taken with the cached
step only; held-out loss on 256 pairs of other chunks, 2.636e-3 at the start for seed 3, 3.037e-3 for seed 4).

| Arm | Refresh | Kept Ritz pairs (theta range) | Cached step 0 / 1 / 2 / 3 | Steps 4-20, per step | Total over 21 steps | Fresh big solve at step 0 / 10 / 20 | Fresh degree-20 step, per step (steps 3-20) |
|---|---|---|---|---|---|---|---|
| s3, M 342, mu 0.01 | 303 s | 280 (5.6e-5 .. 194) | -6.0 / -1.6 / -0.4 / -0.1 % | ~0 (own batch -0.2 %) | -8.2 % | -6.0 / -0.28 / -0.20 % | -0.33 % |
| s4, M 342, mu 0.01 | 304 s | 281 (5.5e-5 .. 199) | -10.8 / -3.3 / -0.9 / -0.2 % | ~0 | -14.9 % | -10.8 / -0.23 / -0.20 % | -0.29 % |
| s3, M 171, mu 0.01 | 154 s | 130 (1.1 .. 194) | -4.1 / -1.0 / -0.3 / -0.1 % | ~0 | -5.3 % | -4.1 / -0.30 / -0.32 % | -0.81 % |
| s3, M 342, mu 0.1 | 303 s | 328 (5.6e-5 .. 194) | -7.7 / -3.0 / -1.4 / -0.8 % | -0.6 falling to -0.1 % | **-15.7 %** | -7.5 / -0.89 / -0.70 % | -0.16 % |

- **The cache is not invalidated by the kernel changing.** The cached Ritz values drift by at most 2.4 % over 20 steps on the refresh
  batch (most < 1 %), in line with the per-step stage error. Cached step 0 matches a fresh big solve on a different batch to 0.3 points.
- **What runs out is the reachable residual, not the cache's accuracy.** At mu = 0.01 the cached steps stop helping held-out data after
  ~3 steps while still lowering the own-batch loss by ~0.2 % per step (batch fitting along small Ritz values), and even a fresh big solve
  at step 10 gains only 0.2-0.3 %, no more than a degree-20 step.
- **[Rule 0, fork correction: every arm here sets the step from c / (theta + mu), so below mu a mode moves at c theta / mu: spectral
  bias by construction. "mu = 0.1 is better" is a comparison inside a setup that breaks the design goal and is not a recommendation for
  the method. What it does show: the smallest Ritz values of a one-batch Krylov basis are batch-specific, so a rule-0 step (full size
  on every mode) on this basis would fit each batch; the basis construction has to change first (13.3).]**
  mu = 0.1 drains progressively over all 21 steps, ends 7.5 points lower than mu = 0.01 on the same seed,
  and a refresh at step 10 still finds 0.9 % (against 0.2 % for the cached step there), so a refresh every ~10 steps pays at this mu.
  The smaller damping overfits each batch through its smallest Ritz values.
- **171 Lanczos steps are too few:** no Ritz value below 1.1 converges, so the rough end is not in the cache.
- The cached operator's true top a is 0.61-0.79 against the ideal 0.5 (Ritz contamination); no instability, guard ratio 0.50-0.79.
- **Cost.** One refresh (342 products on 256 pairs, 303 s on an A100) plus free cached steps gave -15.7 % held out (mu 0.1). In the
  200-step training sweep (different validation set), the degree-20 step reached about -15 % at ~270 s. **Per unit of time the cached
  scheme is so far level with the degree-20 step, not ahead.** One seed for mu 0.1; 20 steps.
- **Next.** A training run with refreshes every ~10 steps at mu = 0.1, against the SOAP cooldown at equal wall time; a cheaper refresh
  (curvature on 128 pairs; warm-starting Lanczos from the previous cache, i.e. thick restart) is what can put it ahead.

### 13.3 Basis construction under rule 0 (fork, 2026-10-18; check running)

Under rule 0 every mode in the basis moves the full Taylor-radius size, so errors at the rough end are no longer suppressed by a damping.
The construction used so far (Lanczos on one batch's G, 32-256 pairs, started from that batch's gradient) fails four requirements:
(1) population-level directions: the smallest Ritz values of a one-batch G are largely that batch (13.2: 32-pair curvature gains -21.6 %
on its own batch against -10.8 % held out; at mu = 0.01 the cached steps keep lowering the own-batch loss by ~0.2 % per step while held-out
stops); (2) resolution: rough Ritz pairs were kept with residual <= 0.1 (theta + mu), which mu made look acceptable; against theta itself
most fail; (3) contamination: an unconverged rough Ritz vector carries part of the stiff directions, and a full-size step along it moves
the top (the cached operator's top a was already 0.61-0.79 against 0.5 with damping on); (4) stability: each batch's Krylov space is a new
basis. The same holds for a k-step Lanczos box step started from g: with k ~ 20 the last Ritz vectors lump the whole rough end.

Check (`optimizer/basis_repro.py`): Ritz pairs from two independent curvature sets A and B of the same size (256 and 1,024 pairs), as a
function of theta: the fraction converged against theta (residual <= 0.1 theta), the overlap of A's Ritz vectors with B's Ritz subspace,
and the curvature of A's vectors measured on B (y^T G_B y / theta_A); control: the same set from a random start against the gradient
start. Where A and B agree, a rule-0 step can be trusted; below that the directions are batch artifacts.

**Result** (job 59979273, `$SCRATCH/basis_repro/c_s*_nc*.json`, `*.log`; SOAP 24k seeds 3 and 4; 342 Lanczos steps per basis from the
set's gradient; 277-282 of 342 Ritz pairs converged in every basis; a random direction would overlap ~1e-4):

| theta range (top ~ 195) | pairs per basis | converged (res <= 0.1 theta) | overlap with the other set's basis, 256 / 1,024 pairs (seeds 3, 4) | curvature on the other set / own (256 and 1,024) | same set, random start against gradient start (256, seed 3) |
|---|---|---|---|---|---|
| >= 10 | 36-37 | 1.00 | 1.000 / 1.000 | 1.000 | 1.000 |
| 1 - 10 | 199-202 | 1.00 | 0.997 / 0.999 | 0.995-1.000 | 1.000 |
| 0.1 - 1 | 73-74 | 0.53-0.60 | 0.38-0.43 / 0.75-0.76 | 0.993-1.000 | 0.062 |
| 0.01 - 0.1 | 21-22 | 0.00 | 0.33-0.36 / 0.73-0.74 | 0.991-1.000 | 0.002 |
| < 0.01 | 10 | 0.00 | 0.09-0.23 / 0.28-0.64 | 0.94-1.02 | 0.000 |

- **Down to theta ~ 1 (about 0.005 x the top) the basis is a property of the data, not of the batch:** every pair converges and two
  independent 256-pair sets give the same subspace (overlap 0.997-1.000) with the same curvature. The batch-specificity of 13.2 was the
  32-pair curvature batch; 256 pairs remove it at this resolution.
- **Below theta ~ 1 the basis is set by the Krylov start, not by the data.** No pair below 0.1 converges in 342 steps; the same data from
  a random start shares almost nothing with the gradient start below 1 (0.06 at 0.1-1, 0.000-0.002 below), while two different data sets
  from their own gradients share 0.3-0.7 (more with 1,024 pairs: the gradients point the same way). So the "rough modes" of this basis are
  mixtures chosen by the start vector: about 30 vectors for a part of the spectrum that holds most of the residual (13.1).
- **Their curvature still transfers:** the Rayleigh quotient of A's vectors on B equals theta_A to within 6 % at every theta, so the
  curvature along them is not a batch artifact, and a step sized from theta is sized correctly for independent data along those
  directions. What they are not is modes: each mixes eigenvalues around theta.
- **Consequence for rule 0.** A Krylov basis can carry rule 0 down to ~0.005 x the top with ~256 curvature pairs and a few hundred
  products; below that it has no stable modes to give full-size steps to, only the gradient-chosen mixtures. Reaching further needs either
  much more resolution (the sqrt(Lambda / lambda) cost of section 10) or a construction that is not a Krylov space of G (open).

### 13.4 The curvature-expanded step in training (2026-10-18; job in `$SCRATCH/poly/expand2/`, analysed 2026-10-18)

`swin_kalman.py --poly 20 --poly_c 1 --poly_expand 1` (plus `--poly_ekf 100` for the EKF arms), 200 steps from SOAP 24k, seeds 3 and 4,
validation on 512 pairs. Each step minimises the expanded model ||r + J d + 1/2 f''[d, d]||^2 on the curvature batch over
span{D, -g, H g, previous step} (D the polynomial or EKF step; exact J b and f''[b_i, b_j]; LBFGS), then halves until the third-order
remainder is <= 0.1.

| Arm | Validation at step 24,200 | Same arm without the expansion (seed 3) |
|---|---|---|
| poly, s3 / s4 | 2.216e-3 / 2.333e-3 | 2.311e-3 (10.8 run, c = 1) |
| EKF, s3 / s4 | 2.107e-3 / 2.225e-3 | 2.183e-3 at 24,175 (13, H 100) |

- The expanded model is exact in this subspace: model and measured loss after the step agree to ~1e-8; third-order remainder 0.001-0.007,
  no halving in any step.
- **The second-order term does no work here.** The model at the polynomial step and the linear model at it differ by ~1e-7 (of a loss
  ~2e-3). The ~4 % gain over 200 steps comes from re-weighting the linear directions (D rescaled, -g and the previous step added), not
  from f''.
- Reason: the subspace holds only directions the linear model already reaches (D, g, H g), and the steps are short (remainder ~0.003).
  f'' matters along directions with small first-order effect and long steps; none is in this subspace (section 16.1).
- Cost: the expansion adds ~3.2 s per step (its own timer) to the 3.2 s step.

## 14. Resolving the rough end: what limits it, and the cost trade-off (design, 2026-10-18; nothing run)

**Goal (rule 0).** Resolve as much of the rough spectrum as is predictable and affordable, so that every resolved part moves the full
Taylor-radius size unless it can be cleared. Below the deepest resolvable level the modes are unpredictable anyway, and modelling them
buys nothing. Giving up on resolving the rough end entirely is not acceptable: 57-70 % of the residual sits there (13.1).

**14.1 Predictability: what stays valid over a cache lifetime of R steps.**
- **Eigenvalues:** each moves by at most a relative 2 epsilon + epsilon^2 per step (stage identity, section 3), with epsilon the
  step's relative Jacobian change (measured: the second-order term predicts the change to 1-2 %, fork's stage_curv.py).
- **Single eigenvectors:** they rotate by about ||delta K u|| / gap (Davis-Kahan). They stay valid over R steps where the gap to their
  neighbours exceeds the accumulated change delta K_R. The top has large gaps (consistent with the flat top in 10.8 and the persistent
  leading subspace, F8); the rough end is crowded and its single vectors mix.
- **Hard spectral bands are not the answer** (correction of a claim made in conversation): a band projector is stable only when its edges
  lie in spectral gaps. In a dense spectrum eigenvalues cross the edges and the projector jumps. Bands are not used.
- **Smooth functions of G are.** For a smooth F, ||F(G + delta G) - F(G)||_F <= sup |F'| ||delta G||_F whatever the gaps (Daleckii-Krein,
  section 5). The smooth analogue of "resolution" is how fast F varies, measured in log lambda: a step-size function that is smooth in log
  lambda and changes slowly between steps stays valid over a cache lifetime even where single eigenvectors do not.
- **The rule-0 step is not a function of G** (second correction): "clear the mode, or move delta" depends on each mode's gradient
  coordinate, so the gap-free bound does not cover it. Its smooth analogue is the spectral function

      F_t(lambda) = min( c / lambda , delta / sigma_g(lambda) ) ,  smoothed in log lambda ,

  with sigma_g(lambda) the gradient's typical coordinate size near lambda, measured each refresh from the gradient's spectral measure
  (Lanczos quadrature started from g, products already made). Every part of the spectrum then moves about delta unless it can be
  cleared, as a basis-free function of G; it is stable when F_t is smooth in log lambda and changes slowly in t. (If the noise-curvature
  relation of 10.7b also holds for the signal, sigma_g ~ sqrt(lambda) and F_t ~ lambda^-1/2 toward the rough end: an inverse-square-root
  law, as in Shampoo-type preconditioning. Not checked.)

**14.2 Sampling.** Measured small: the gradient's batch noise (section 12) and the top eigenvalue's batch spread (+-0.5 %, fork).
Not established: that the rough end of a 32-pair curvature batch is batch-specific. The only evidence is the fork's big step (13.2:
own-batch -21.6 % vs held-out -10.8 % with 32 pairs, -14.5 % vs -12.1 % with 256), which can also be overfitting the batch's targets.
The fork's `basis_repro.py` (built, smoke passed) measures the reproducibility of Ritz pairs across batches as a function of lambda.

**14.3 Cost: the deciding trade-off.**
- **[Superseded by 15.2-15.3: a polynomial stepping the rough end keeps a floor, which breaks rule 0; projecting out found modes is kept only as a search tool.]** **Deflation moves the resolution down.** A degree-d polynomial resolves to about 4 x (top of the operator it acts on) / d^2. With the
  top k modes modelled exactly and removed, the remaining operator's top is lambda_k+1, so the same degree resolves ~ Lambda / lambda_k+1
  times deeper. Spectrum counts so far (central difference, biased low; per-mode Kalman 24k): ~150 eigenvalues above 100, ~830 above
  30, ~3,000 above 10. Deflating ~150 gives ~3x finer resolution, ~830 (about 11 GB of vectors) ~10x finer.
- **The objective.** Choose the model size k and the refresh policy to maximise progress per unit compute: build cost(k) spread over the
  cache lifetime, plus the per-step cost, against the progress lost to staleness.
- **Refresh by measured staleness, not a fixed interval.** Each step, a cheap check on the cached model (for example the residual
  ||G u - lambda u|| of the cached modes, or the drift of F_t, reusing products); rebuild when it passes a threshold tied to the
  Taylor-radius budget. Early in training the kernel moves fast and rebuilds are frequent; as the large-mode error drains the kernel
  should slow (stage identity: the change is driven by the residual and the motion; measured stage increments shrink later, THEORY 8, at
  n = 200), and the cache lives longer. The trade-off then follows training without a schedule.

**14.4 Missing (to measure only after the design is agreed).**
1. How fast the top-k eigenspace and F_t drift under the stabilised step, as a function of lambda, early against late in training (10.8
   did not save Ritz vectors).
2. The spectrum counts with exact products (sets the cost of deflation).
3. Reproducibility of the rough end across batches (fork's basis_repro.py).
4. sigma_g(lambda): the gradient's spectral measure, to see what F_t looks like.

## 15. The rough subspace: an adaptive frontier (2026-10-18; superseded as the target by section 17; analysis of existing data plus design)

Comes before the curvature expansion (section 16, deferred until this works; user, 2026-10-18).

### 15.1 How the rough subspace fails rule 0 (existing data)

**Resolution against theta** (`$SCRATCH/cachestep/*.json`, `theta_all`, `res_all`; Lanczos with full reorthogonalisation on G of 256
pairs, started from the gradient, SOAP 24k; residual = |beta_M s_Mj|, the Lanczos estimate of ||G y - theta y||):

| theta | Ritz pairs, M 342 (s3 / s4) | median res / theta | share with res <= 0.1 theta | M 171 (s3): pairs, share |
|---|---|---|---|---|
| 1e-5 .. 1e-4 | 1 / 1 | 9 | 0 | 0, - |
| 1e-4 .. 1e-3 | 2 / 2 | 3.9 | 0 | 1, 0 |
| 1e-3 .. 1e-2 | 7 / 7 | 1.0 | 0 | 2, 0 |
| 1e-2 .. 0.1 | 22 / 21 | 0.31-0.33 | 0 | 8, 0 |
| 0.1 .. 1 | 73 / 74 | 0.09 | 0.53-0.55 | 25, 0 |
| 1 .. 10 | 199 / 201 | ~0 | 1.00 | 97, 0.95 |
| above 10 | 38 / 36 | 0 | 1.00 | 38, 1.00 |

**What a large residual means (gap-free, exact).** For a unit Ritz vector y with weights w_i = (u_i . y)^2 on G's eigenvectors,
theta = sum_i w_i lambda_i and ||G y - theta y||^2 = sum_i w_i (lambda_i - theta)^2. So y's spectral content has mean theta and standard
deviation equal to its residual, and by Chebyshev's inequality its weight on eigenvalues below theta / 10 is at most
1.23 (res / theta)^2. A full step c / theta along y moves its eigencomponent i at a_i = c lambda_i / theta. With res <= 0.1 theta, at most
1.2 % of y's weight moves at less than a tenth of the intended rate. With res / theta ~ 1 the bound is empty: y is a lump spread over
orders of magnitude, and **stepping a lump at c / theta is a hidden damping at mu ~ theta**, the spectral bias that rule 0 excludes,
without any parameter called mu. **[Audit, fork: the lump is two-sided. Components above theta move at a_i = c lambda_i / theta > c, and
those above 2 theta / c are past their edge (a_i > 2: they grow). Chebyshev bounds that weight by (res / theta)^2 / (2 / c - 1)^2, i.e.
(res / theta)^2 / 9 at c = 0.5: empty for res / theta >= 3, which covers every Ritz value below 0.01 here. Measured: even with the residual
filter the cached operator's true top a was 0.61-0.79 against c = 0.5 (13.2). Stepping lumps is a stability risk, not only a hidden
damping. 15.6.]**

- 342 steps on 256 pairs resolve Ritz pairs down to theta ~ 0.1-1. The ~10 Ritz values below 0.01, where ~80 % of the residual sits
  (13.2), are lumps (res / theta 0.7-9). 171 steps resolve only theta >= 1.
- **The box step's smoke** (`$SCRATCH/poly/box/smoke2.jsonl`, k = 20 Lanczos from g): Ritz values bottom out at 0.18-0.31. g lies in its
  own Krylov space (rough remainder share 1e-13), so the whole rough end sits in a few lumps stepped at theta ~ 0.2. After step 1 no
  mode is clipped (|c g_j / theta_j| < delta for all j, since theta >= 0.2 bounds the clear step), so delta has no effect on the step.
  The stage error stays the same while delta doubles each trial (0.0512 -> 1.3e4 by step 6). The step is truncated Gauss-Newton on 20
  Ritz modes with a floor at ~0.2.
- **Single rough modes cannot all be resolved by one solve.** There are ~3M eigenvalues and most lie below 0.01; Lanczos on the full G
  converges single pairs only where they are isolated, which is the top. The response is to make the search reach deeper (15.3), not to
  hand the rough end to a polynomial (15.2 records why).

### 15.2 Rejected: deflate the resolved vectors and let a polynomial step the rest (record)

The first draft of this section (commits 3fe2ae1, 438f07e) stepped the resolved Ritz vectors per mode and everything else by a
nonnegative polynomial on the deflated operator G_D = (I - U U^T) G (I - U U^T). Deflation lowers the operator's top from ~290 to
~0.3-1, so the same degree reaches ~1000x deeper (floor ~4 Lambda_D / d^2: 5e-3 at d = 20). **It breaks rule 0 (user, 2026-10-18):**
below the floor every mode moves at one rate, which is the same failure as the degree-20 step with mu = 0.01 Lambda (10.8). Deflation
lowers the floor; it does not remove it. Its stopping rule (add vectors while the deflated top tracks theta_{k+1}) also stopped building
the basis where the rough end begins. Two pieces survive in 15.3: projecting out found vectors is useful to **search** for the next
modes (the eigensolver's locking), and the facts that Ritz steps are exact within the basis (G-orthogonal vectors; a single-direction
step's linear-model loss change, -(g . y)^2 F (1 - F theta / 2), depends only on theta) and that the only inexact part is the coupling
R = (I - U U^T) G U.

### 15.3 The design: an adaptive frontier (user, 2026-10-18)

Every mode the method steps is in the basis and is stepped at its own rate from its own eigenvalue. No polynomial or damping treats the
rough end. The basis grows downward as training removes error.

1. **Kept modes.** A mode whose error has been removed stays in the stored set U. Every step it is stepped from its own gradient
   coordinate at a = c (or its Taylor radius), so the error the changing kernel adds back is removed again each step. This costs one
   inner product per kept mode per step (k = 1,000: ~3 GFLOP), not curvature products. Its vector and eigenvalue are refreshed only when
   they drift (staleness, 14.3).
2. **Search on what is left.** New modes are searched for on the operator with the kept modes projected out, (I - U U^T) G (I - U U^T),
   starting from the gradient with the kept modes projected out, (I - U U^T) g. The search finds the largest modes that still carry
   error, and its resolution is set by their size, not by the top (~194): the same products reach deeper as the frontier moves down.
   **[Audit, fork: deflation removes the scale, not the crowding. Lanczos resolves a single pair by its relative gap,
   (lambda_j - lambda_{j+1}) / (lambda_{k+1} - lambda_min); toward the rough end the eigenvalues crowd (most of ~3M lie below 0.01), so
   relative gaps shrink with depth even after deflation. 13.3: below theta ~ 1 nothing converges or reproduces in 342 steps even on
   1,024 pairs (undeflated). R1 measures this; whether single pairs or only groups resolve depends on the unmeasured density below ~1.
   15.6 item 3 (revised).]**
   Projection here is the eigensolver's locking (a search tool); nothing found is stepped by a polynomial.
3. **The frontier moves down as error is removed.** A found mode is stepped at its own rate until its error is cleared, then joins the
   kept set. The method looks progressively further into the rough subspace. The order is top first, so there is a spectral bias in
   time, but it is limited by compute, not by a damping, a floor, a fixed degree or the number of steps.
4. **Where it stops.** Where the error re-injected per step into the kept set exceeds what can be removed per step at the frontier, or
   where compute or memory run out (13 MB per kept vector in fp32 at 3.26M parameters).

**Each mode has its own edge of stability.** A mode stepped at a_k = eta_k lambda_k <= c <= 1 from its own eigenvalue is below its own
edge (a_k < 2) and does not flip (a_k <= 1). Once its error is removed it no longer oscillates, and it is done. The top is not special.
What can put a mode past its edge is a stale eigenvalue: a theta below the mode's current lambda gives a > c. The per-step check of
predicted against measured curvature along the step guards the eigenvalues' accuracy, not a global edge. **[Audit, fork: stability is
set by the top eigenvalue of the step operator sum_k F_k u_k u_k^T G, not by each mode's own a_k. Once the kept vectors are not exact
eigenvectors of the current G (stale, rotated, found on different batches or deflated operators) the operator couples them, and its top
exceeds max_k a_k: section 3's NEEDS WORK, measured here as top a 0.61-0.79 against c = 0.5 for a cached Ritz operator (13.2). A per-mode
curvature check is the insufficient condition of section 3; the guard has to be the coupled top (a few power iterations on the step
operator per step, or the norm guard). 15.6. Revised: for converged, reproducible kept vectors the newer data put this coupling small
(15.6 item 2); the risk that remains is unconverged vectors (item 1).]**

### 15.4 Issues to work out

- **Re-injected error from the kernel's change.** Handled first by stepping kept modes every step (item 1). More machinery may be needed
  (user); the size to measure is the kept modes' gradient coordinates after each step, against the error left at the frontier. Existing:
  cached Ritz values drift <= 2.4 % over 20 steps (13.2, under damped steps).
- **Low modes rotate. This gives a derived depth limit.** A frontier mode only has to stay predictable for as long as it takes to clear
  its error. Its lifetime is about gap / (kernel change per step), which shrinks toward the rough end as the spectrum crowds. Its clearing
  time grows toward the rough end, because the Taylor radius limits how far a rough mode moves per step (16.1). The frontier cannot go
  usefully deeper than where the two cross. Measurable, no picked number.
- **Keep clusters, not single vectors, at the low end.** Near-equal eigenvalues mix, but a near-degenerate group can be kept as a block:
  the step size is nearly the same across the group, so rotation inside it does not change the step (14.1, gap-free). This is how some
  low modes are captured without tracking vectors that do not hold still.
- **Accuracy of the kept vectors.** A kept vector off by an angle eps leaks ~eps^2 lambda_k of its curvature into the search operator.
  The leak has to stay below the frontier eigenvalue, so the accuracy needed tightens as the frontier goes deeper (eps ~ 2e-3 for a top
  vector at a frontier of 1e-3). The top modes have large gaps and are cheap to refresh; the cost is to be measured.
- **Batch noise at the rough modes (user).** Not the limit for the current method's progress (section 12), but it will be for frontier
  modes: existing data (10.7b) gives mean^2 / noise variance of the batch mean <= 1 outside the top directions, against 1.5-205 along
  them. A frontier mode's error has to be told apart from the batch's, so per-mode signal against noise is a second depth limit.
- **Forgetting cleared modes (user, 2026-10-18): possibly the largest memory saving.** If a mode's error is removed in one step or a
  few, the mode need not be stored afterwards: drop it, and let the search re-find it if its error grows back. The stored set is then a
  working set (modes currently being cleared) rather than every mode ever cleared, and memory follows the modes that need upkeep. The
  trade is memory against search products spent re-finding modes. It is decided by three numbers: the steps a mode needs to clear
  (R2, R3), how fast a dropped mode's error regrows (R4), and the products to re-find it (R1).
- **Shared step budget.** Kept-mode re-steps and frontier steps share one Taylor radius per step.
- **Eigenvalues move.** Kept modes' eigenvalues change as features are learned; rough modes rising toward the frontier are the lift.
  The kept set has to follow them (refresh), and newly risen modes enter through the search.

### 15.6 Audit of 15-16 (fork, 2026-10-18)

Checked: the Chebyshev bound of 15.1 (1.23 (res / theta)^2, correct; Cantelli's one-sided form is tighter); the single-direction loss
change -(g . y)^2 F (1 - F theta / 2) (correct for L = (1/N) ||r||^2, whose Gauss-Newton Hessian is G); the leak eps^2 lambda_k and
eps ~ sqrt(frontier / lambda_k) (2.3e-3 at frontier 1e-3, lambda 194: correct); 16.1's rho(t) = t kappa / (2 s), t_max and the first-order
fit rho_max N lambda / kappa (correct); 16.2's quartic, t*^2 and the removed share cos^2 (correct); the lift eigenvalue (2/N) t^2 kappa^2
(correct). Issues, most serious first (each flagged inline). **Revised after review (user, 2026-10-18): items 2, 3, 5 and 6 below overstated what
the data shows; the corrections are in square brackets.**

1. **Lumps are a stability risk, not only a damping** (15.1). Their components above 2 theta / c are past their edge. Any design that
   steps a vector with res / theta >~ 1 at c / theta needs the coupled-top guard of item 2.
2. **"The top is not special" is the insufficient condition of section 3** (15.3). Stability is the step operator's top, which exceeds
   every per-mode a_k once kept vectors are not exact eigenvectors of the current G (measured: 0.61-0.79 against 0.5). Guard: the coupled
   top or the norm guard, every step. **[Revised: the newer data say coupling among converged, reproducible vectors is small. Above
   theta ~ 1 the vectors converge and reproduce on independent data (13.3: overlap 0.997-1.000), their eigenvalues drift <= 2.4 % over 20
   steps (13.2), and the top stayed flat in training (10.8); section 3's coherent-change example needs per-mode epsilon ~ 0.1, far above
   that drift. The 0.61-0.79 came from an operator that also stepped unconverged vectors (residual filter loose by mu), so it is item 1,
   not stale coupling. What remains: the guard is needed for lumps, and the coupled top should be measured once for a converged-only
   kept set to confirm.]**
3. **Deflation does not fix crowding** (15.3 item 2). Expect the frontier to resolve clusters, not pairs, below theta ~ 1 (13.3).
   **[Revised: deflation does reach deeper with the same products (it lowers the operator's top from ~195 to theta_{k+1}); the open
   question is whether, once there, neighbouring eigenvalues are separated by enough to resolve single pairs or only groups. That depends
   on the eigenvalue density below ~1, which is not measured (14.3 counts reach only lambda >= 10, central difference). Groups are
   usable under rule 0 (15.4: a near-degenerate group gets one step size). R1 measures it.]**
4. **Capacity.** The kept set holds ~1,000 vectors (13 GB); the rough end has ~10^5-10^6 eigen-directions. The design works only if the
   rough residual is concentrated in few directions. Not measured: 13.1 and 13.2 give the residual's energy against lambda, not how many
   directions carry it. Needed before building: the effective number of directions carrying the residual below theta ~ 1 (e.g. the
   residual-started Lanczos weights of 13.2, or stochastic Lanczos counts of eigenvalues per band with the residual's weight).
5. **Curvature batch size** (15.5 R1): 32 pairs is batch-specific; >= 256. **[Revised: not shown for 32 pairs. basis_repro tested
   256 and 1,024 (reproducible above theta ~ 1), not 32; the 32-pair evidence (13.2's own-batch -21.6 % against held-out -10.8 %) can
   also be fitting that batch's targets (14.2). R1 is run on 256 pairs because that size is verified; `optimizer/r1_search.py`.]**
6. **Lift directions on a batch's null space** (16.2): batch-specific by 13.3; need a population check before a long t* step.
   **[Withdrawn: 13.3's transfer column shows the curvature along A's vectors on independent data B equals theta_A to within 6 % at every
   theta, down to 5e-5, for 256 and 1,024 pairs. Directions nearly null on one such batch are nearly null on others, so a lift step's
   first-order effect on other data is small by that measurement. A held-out loss check of the lift step stays a cheap sanity check, not a
   requirement.]**
7. **Carried basis across batches** (16.3 b, superseded but still stated): a block Krylov with a different operator each step is not a
   Krylov method; averaged subspace iteration converges at a rate set by relative gaps, so slowly at the low end. Unproven.
8. Checked, not an issue: stepping k kept modes every step at a = c from the raw batch gradient injects a noise floor of roughly
   kappa c / (2 B (2 - c)) per mode in loss (kappa ~ 6e-6 from 10.7b, B 128): ~8e-9 per mode, ~8e-6 for k = 1,000, ~0.3 % of the loss.

### 15.5 Measurements that decide it (no long training; SOAP 24k, seeds 3 and 4; exact products)

All reuse the bases `basis_repro.py` is building (job 59979273, `$SCRATCH/basis_repro/*.pt`, 1,024-pair sets A and B).

- **R1. Search depth after removing the top.** With U = the top-k Ritz vectors of A (k on a grid, e.g. 50, 100, 200, 300), Lanczos on
  (I - U U^T) G_B (I - U U^T) from (I - U U^T) g_B, the same number of steps for each k: res / theta against theta (as in the 15.1 table),
  i.e. how much deeper the same products resolve once the top is projected out; and the leak, top of the projected operator against
  theta_{k+1}. ~200 products per k on 32 pairs. **[Audit, fork: 32 pairs is the batch size 13.2-13.3 found batch-specific; use >= 256
  pairs (reproducible above theta ~ 1, 13.3), or the depth measured is a batch's.]**
- **R2. Re-injection and lifetime over a few steps.** From the checkpoint, a few (~10) rule-0 steps that clear the top-k modes of A each
  step. After each step, on the next batch: the gradient coordinates on the kept modes (re-injection per step, against the frontier
  error) and the drift of kept and frontier vectors (angle to their refreshed version, against their gaps). This is the lifetime side of
  15.4.
- **R3. Clearing time at the frontier.** On ~48 vectors log-spaced in theta plus 8 random directions: s = ||J u||, kappa_u =
  ||f''[u, u]|| (nested jvp), and the measured single-direction radius from rho(t) on a log grid of t. With each mode's error e_u this
  gives the steps needed to clear it (16.1), the clearing-time side of 15.4.
- **R4. Regrowth after forgetting (proposed, not in frontier_probe.py yet).** Clear the kept modes once, then take N steps that do not
  touch them (steps on the complement only, (I - U U^T) g, sized to the same stage error as R2's steps) and track the kept coordinates on
  the fixed batch E: how many steps until a dropped mode's error is back to the size of the frontier's, by theta.
- **Curvature batch size (user, 2026-10-18; also 15.6 item 5).** The first run (fc0c974) uses 128 pairs for R1's search batch and 32 for
  R3. Rerun R1 and R2's frontier search at >= 256 pairs and R3 at >= 128; the 128-pair numbers then also show how batch-dependent the
  frontier is.
- **Batch noise per mode** needs no run: per-direction batch variance against signal is in 10.7b's data for 60 directions; R1's vectors
  give it at the frontier from the same batches.

Cost estimate: R1 ~4 x 200 products, R2 ~10 steps x (k inner products + ~20 products), R3 ~56 x 12 passes per seed: ~15-20 min of one
A100 for both seeds. Login GPU after basis_repro has saved the bases; permission asked per run.

## 16. Lift directions: the curvature expansion in the step (design proposal, 2026-10-18; derivations, nothing run; after 15)

**Order (user, 2026-10-18): the rough subspace (section 15) is fixed first; this section waits until it works. Parts (a), (b) and (d) of 16.3 are superseded by section 15; (c), the lift part, is what this section adds.**

Builds on 14 and 15 and adds what 14 did not have: the second-order term of the
expansion as part of the step, not as its error. Rule 0 throughout: no damping parameter mu; every mode moves until it is cleared or
reaches its Taylor radius.

### 16.1 The linear model's own Taylor radius brings spectral bias back (derivation)

Take a unit parameter direction u with u^T G u = lambda, so ||J u|| = s with lambda = (2/N) s^2, and a step t u. The output changes by
s t at first order and by (1/2) t^2 f''[u, u] at second order, so the stage error is

    rho(t) = t kappa_u / (2 s) ,     kappa_u = || f''[u, u] || .

At the limit rho_max the step is t_max = 2 rho_max s / kappa_u and the first-order output change it buys is

    s t_max = 2 rho_max s^2 / kappa_u = rho_max N lambda / kappa_u .

So in the linear model the fit per step along a direction is proportional to lambda / kappa_u. Unless kappa_u falls with lambda as fast as
lambda does, **the Taylor radius alone makes the rough end's progress per step proportional to its eigenvalue**: spectral bias without
any damping. Rule 0's "full Taylor-radius size" in a linear model is then not enough at the rough end; removing mu (10.8, 13.2) moves the
limit from mu to the radius, it does not remove it. (kappa_u against lambda is not measured: 13.4 and stage_curv measured f'' only along
the step.) This also restates 13.1: the 57-70 % of the residual below 1e-5 x the top is where the first-order output change per unit
parameter motion is smallest, so it is the part only the second-order term can move.

In the second-order model, f(theta + d) ~ f + J d + (1/2) f''[d, d], the f'' term is part of the prediction, and the model's validity is
set by the third-order remainder (13.4: the expanded model was exact to ~1e-8 in its subspace, remainder 0.001-0.007). Its radius is set
by the third derivative, not by s.

### 16.2 Lift directions (derivation)

Along a direction d with J d ~ 0, the expanded loss of a step t d is

    L(t) = (1/N) [ ||r||^2 + t^2 <r, f''[d, d]> + (t^4 / 4) ||f''[d, d]||^2 ] .

- It descends iff <r, f''[d, d]> < 0, i.e. d^T H_r d < 0 with H_r = (2/N) sum_i r_i grad^2 f_i, the residual-curvature term that
  Gauss-Newton drops (section 1, open question 8). Gradient and Gauss-Newton steps see nothing along d (g . d ~ 0, G d ~ 0).
- The minimum is at t*^2 = -2 <r, f''[d, d]> / ||f''[d, d]||^2 and removes (1/N) ||r||^2 cos^2(r, f''[d, d]): the share of the residual
  along f''[d, d]. f''[d, d] is not in J's range, so this is not limited by the range argument of 13.1.
- Rule 0 for this mode: t = min(t*, t_3), with t_3 the third-order radius. t* plays the role of a = 1 (never past the minimum, so no
  crossing and no bounce); otherwise the full radius.
- For a general d the loss is a quartic in t with coefficients <r, J d>, ||J d||^2 + <r, f''[d, d]>, <J d, f''[d, d]>, ||f''[d, d]||^2 / 4;
  the same rule applies to its first minimum.

**This is the lift.** After the step, for any w, w^T G w changes by (2/N) [2 t <J w, f''[d, w]> + t^2 ||f''[d, w]||^2] (the stage
identity in parameter space: Cross and Q terms). Along d itself the eigenvalue goes from ~0 to (2/N) t^2 kappa_d^2: a lift step creates a
resolved mode that the range part (16.3 a) then fits at full size. Feature learning as eigenvalue growth (THEORY 8, 20(iv)) is then a
step of the method, not something hoped for from the residual.

**[Audit, fork, withdrawn (15.6 item 6): the concern was that J d ~ 0 on one batch might not hold on others; 13.3 measures the
curvature along a batch's vectors on independent data to within 6 % at every theta (>= 256 pairs), so it does hold.]**
Finding them: directions with the largest second-order gain per unit of first-order cost, the generalised problem -H_r d = sigma (G + tau I) d
in the complement of the resolved basis (Lanczos with Hessian-vector products, `poly_step._hvp`, and G products), equivalently the
negative curvature of the full Hessian H = G + H_r away from G's range.

### 16.3 The method (proposal)

State carried between steps: a basis U (k orthonormal parameter vectors) with Ritz values theta; q lift directions; a staleness monitor.

(a) **Range part, every step, almost free.** Delta_R = -U F_t(theta) U^T g, with F_t the smooth rule-0 function of 14.1. Cost: one
    gradient plus k inner products (k = 1,000: ~3 GFLOP). a <= c <= 1 on every cached mode while theta tracks.
(b) **Basis maintenance, every step.** b products on that step's batch, carried across steps as a block (thick-restart) Krylov or
    subspace iteration. Each step uses a different batch, so the basis converges to the population curvature, not one batch's: this
    answers 14.2 without a separate large curvature batch. The depth lambda_min is where cached vectors stop being reproducible on
    fresh batches (Ritz residual above a tolerance), capped by memory: 13 MB per vector in fp32 (3.26M parameters), 1,000 vectors 13 GB.
    The top is in U (large gaps, stable), which deflates it; what lies between U and lambda_min is handled by a low-degree polynomial on
    (I - U U^T) G (I - U U^T), or found to be negligible (to be measured).
(c) **Lift part, at refresh.** q lift directions in the complement of U (16.2), then one joint expanded-model solve over
    span{Delta_R, lift directions} (the 13.4 machinery; (q + 1)(q + 2) / 2 nested products), each direction stepped to min(t*, t_3),
    third-order remainder <= epsilon.
(d) **Refresh by staleness** (14.3). The b products of (b) also give the Ritz residual ||G_B u - theta u|| / theta of a rotating sample
    of U on each batch; the lift part is redone when its predicted loss change disagrees with the measured one; U is extended when lift
    steps create new eigenvalues above lambda_min.

Parameters: c <= 1; epsilon (the Taylor radius, 0.1 from the theory); b, k and lambda_min (cost); q. No mu.

Cost per ordinary step: ~(1 + b) products, i.e. ~(1 + b) SOAP steps (0.14 s per product against 0.145 s per SOAP step), plus the
refreshes spread over their lifetime. The current polynomial step costs ~22 SOAP steps every step.

### 16.4 The tension: lifting invalidates the cache

A lift step is a kernel change by construction, so the more the method learns features, the faster U and theta go stale. The cache
drift of 13.2 (<= 2.4 % over 20 steps) was measured under damped steps and is a lower bound for this method. The staleness-triggered
refresh of (d) makes the cost follow the amount of feature learning; whether that leaves a net gain per unit time is the question the
design has to answer.

### 16.5 What decides it (missing; existing data checked)

1. kappa_u = ||f''[u, u]|| against lambda along Ritz vectors: does the linear radius force progress ~ lambda (16.1)? Not measured
   (13.4, stage_curv: f'' along the step only).
2. Lift directions: how negative H_r is outside the resolved range, and what share cos^2(r, f''[d, d]) a few directions reach. Not
   measured (THEORY 8 measured the Cross sign at n = 200 for gradient descent only).
3. Population basis depth: `basis_repro.py`, running (fork, job 59979273).
4. How long lift directions and theta persist under rule-0 steps (cache lifetime). Not measured.
5. sigma_g(lambda) for F_t (14.4 item 4).

1 and 2 need one stored checkpoint and no training (a nested product per Ritz vector; one Lanczos with Hessian-vector products): login
GPU, minutes. To be proposed only after the design is agreed.


## 17. Per-mode steps set by measured response (design, 2026-10-18; the current target, replacing 15; nothing run)

### 17.1 Why a representation of the kernel cannot carry stability

- Any approximation of the kernel gives some direction the wrong step size, and the error lands where the representation is weakest.
  Exact top modes plus a structured rest moves the problem to the mode underneath; it does not remove it (user, 2026-10-18). Measured
  every time it was tried: every stored representation (9.1, true top a 25-51 against 1), the cached Ritz step (13.2: 0.61-0.79 against
  0.5), the coupled top of inexact kept vectors (15.6 item 2).
- The exact route of 15 (Lanczos runs per step, M x P workspace, k stored modes) costs hundreds of products per step and ~4M bytes per
  parameter. It does not scale to large networks (discussion 2026-10-18), and the optimizer has to.
- So stability has to come from **measuring the step's effect**, not from representing the kernel accurately enough. Section 15 and 16
  stay as the record; the top-tracking of 15.3 remains an optional extra (17.3 item 4).

### 17.2 The per-mode response model

In any basis {u_k}, exact or not, a mode's gradient coordinate g_k = u_k . g evolves as

    g_k(t+1) = (1 - a_k(t)) g_k(t) + w_k(t) ,

with w_k the coupling the basis misses, batch noise and the kernel's change. **a_k is the step size the mode actually experiences**: it
includes every coupling the basis does not represent. Stability and rule 0 are statements about a_k, not about any eigenvalue:
- 0 < a_k <= c <= 1: the mode decays without flipping (below its own edge, section 1);
- a_k > 1: it flips; a_k > 2: it grows;
- a_k small: the mode is moving too slowly. Rule 0 says raise its step until a_k reaches c or the step reaches the Taylor radius.

**Measuring a_k.** Two estimators:
1. **Free, from consecutive training gradients.** Regress g_k(t+1) on g_k(t). Noisy, because consecutive batches differ; the noise is
   largest at the rough end (15.4, batch noise per mode).
2. **Same-batch, exact.** After the step, one extra gradient on the same batch at the new weights: a_k = 1 - g_k(after) / g_k(before).
   No batch noise, and it includes coupling and the nonlinear part of the step. Cost: one forward and backward per step, roughly doubling
   a step's compute, or every few steps.
In both, a_k is observed with noise that grows as |g_k| shrinks; its observation noise scales as 1 / g_k^2.

### 17.3 The design

1. **A cheap basis that scales.** Per-layer Kronecker eigenbasis, refreshed every R steps, as SOAP refreshes its basis. Memory about
   Adam's plus the factors; cost about a SOAP step. It does not need to be accurate: its errors appear in the measured a_k.
2. **A per-mode filter on the response.** State: the mode's step size eta_k and its response gain; observation: the measured a_k from
   17.2, weighted by g_k^2. A scalar Kalman filter per mode estimates a_k(t) and its uncertainty. **This is the Kalman filter's role from
   the theory: estimating each mode's response, which must stay at or below c.** It replaces the earlier uses (averaging gradient noise,
   section 6; gain from noise statistics, the per-mode Kalman run), which the theory did not predict.
3. **Control law (rule 0 by feedback).** eta_k is moved so that the predicted a_k reaches c: raised while a_k < c, cut at once when
   a_k > 1 (a flip). Growth is limited per step (the filter's uncertainty sets how far to trust a raise), and the step is capped by the
   Taylor radius through the measured stage error, shared over all modes. Rough modes are not shrunk by their eigenvalue: their measured
   a_k is small, so their step grows until a_k = c or the radius binds. Each mode stays below its own edge; a mode that starts to flip is
   caught within a step or two, whether it is the top or the one underneath.
4. **Step-aware prediction (section 6).** The filter predicts the effect of its own step on g_k. In the linear one-mode model this keeps
   the closed loop's roots real and nonnegative, so the controller does not ring. No momentum: the earlier per-mode Kalman run (b
   0.984-0.995) rang (lag 1 -0.18 to -0.23, OSCILLATION_BY_OPTIMIZER.md).
5. **Backstop.** Every R steps, a few warm-started power-iteration products on the actual step operator check that its top a is below 2
   with margin. This catches a collective direction whose flip is spread over many coordinates, each with too small a share for the
   per-mode test. If it fires, the modes the power vector loads on are cut.
6. **Optional: exact top tracking (15.3).** Where memory allows (k stored vectors), the stable top can be carried and stepped exactly.
   Not required by the design.

### 17.4 Issues

- **Basis refresh.** When the basis is refreshed or re-sorted, the per-mode states (eta_k, filter variance) belong to the old modes.
  SOAP's single vectors rotate unpredictably (1 - overlap 0.74 in 10 steps, F8), so the states cannot simply be copied by index. Candidate:
  carry eta as a smooth function of each mode's curvature estimate within a tensor, which is gap-free (14.1), and re-seed per-mode states
  from it after a refresh. Not worked out.
- **Lag.** Feedback acts after the response is seen, so a mode can flip for a step or two before it is cut. The polynomial step's
  one-step guarantee (10.2) is given up.
- **A coordinate is not a mode.** In an inexact basis, controlling a coordinate's response is not controlling a true eigen-direction. The
  backstop (item 5) covers what the per-coordinate test cannot see.
- **Rough-end signal.** a_k is hardest to measure where g_k is smallest. The filter's uncertainty there limits how fast rough steps can
  be raised; this is a depth limit set by measurement, not by design.
- **Interaction through the Taylor radius.** Raising many rough steps at once spends the shared radius; how to share it among modes is
  open.

### 17.5 Cost at scale

- Basis: as SOAP (per-layer factors and their eigenvectors).
- Per-mode state: eta_k and the filter's variance, 2 numbers per parameter (8 bytes in fp32), against Adam's 2 moments.
- Compute: about a SOAP step, plus 0-100 % for the same-batch estimator (17.2 item 2), plus a few products every R steps (backstop).
- Nothing grows with the number of modes resolved, and nothing stores full-size vectors beyond what SOAP stores. It scales the way SOAP
  does.

### 17.6 Related methods (to check)

Per-coordinate step-size adaptation from the sign of successive gradients is old: delta-bar-delta (Jacobs 1988) and Rprop (Riedmiller
and Braun 1993). The differences here, to be checked against that literature: the adaptation is in a curvature basis, the controlled
quantity is the measured response a_k with a target c, the response is estimated by a filter with a same-batch option, the step is capped
by the Taylor radius, and a global backstop covers coupling. Also to check: hypergradient step-size methods, and per-coordinate secant
(diagonal quasi-Newton) methods.

### 17.7 First measurements (existing data checked)

Existing: RingProbe saved decile autocorrelations only (`$SCRATCH/osc/ring/*/ring_s*.json`); OscProbe's per-mode lag-1 sums exist only
for smoke runs (`$SCRATCH/osc/smoke*/osc.pt`), with stiffness from the biased central-difference product. **Per-mode gradient series are
missing.**

- **M1 (offline check of the estimator).** From SOAP 24k (seeds 3, 4), a short resumed SOAP run (~300 steps) that saves, for a sample
  of ~4,096 modes spread over SOAP's eigenvalue deciles, the per-step gradient coordinates on the training batch and, on the same batch
  after the step, the same-batch coordinates. Questions:
  1. does the estimated a_k (both estimators) predict a mode's sign flips one or two steps ahead;
  2. does a controller that sets eta_k from it, replayed on the recorded per-mode responses, hold a_k <= c without damping the rough
     modes;
  3. how noisy a_k is against |g_k| (the rough-end signal limit).
  Cost: ~300 steps with one extra gradient each, a few minutes of one GPU.
- **M2 (after M1).** The controller in training from SOAP 24k, against the SOAP cooldown at equal wall time, with the oscillation probe
  and the backstop logged.

### 17.8 M1 result: in SOAP's basis a coordinate's response is not a property of the coordinate (2026-10-18)

`osc_probe.RespProbe` (65f3564) in the harness, SOAP b1 0.98, lr 4.24e-3, constant, from SOAP 24k, seeds 3 and 4, 400 steps (first 20
dropped), fp32; 16,380 modes of block 1 sampled evenly over the deciles of SOAP's diagonal stiffness a = lr lambda / sqrt(v), basis fixed
at the start. Measured per mode and step: a_k = 1 - g_k(after) / g_k(before) on the same batch. `resp_report.py`; outputs
`$SCRATCH/resp/m1/resp_s*.pt`, `resp_report_s*.json`. The two seeds agree to within ~0.02 in every entry.

| Decile of diagonal a (1.7e-3 .. 7.8e-2) | measured a_k: median [IQR] | share > 1 / > 2 | variance explained by the mode's own mean | lag-1 ACF of a_k | own weight change explains the gradient change (median R^2) | AUC of the filtered estimate for a flip next step (free estimator) |
|---|---|---|---|---|---|---|
| lowest | 0.72-0.77 [-0.14, 1.68] | 0.40-0.42 / 0.19-0.20 | 0.005-0.006 | -0.01 | 0.010-0.011 | 0.54 (0.51) |
| middle (5) | 0.83-0.86 [-0.10, 1.84] | 0.45-0.46 / 0.22 | 0.008-0.009 | -0.02 | 0.016-0.017 | 0.56 (0.52) |
| highest | 0.96-0.99 [0.00, 1.98] | 0.49-0.50 / 0.24-0.25 | 0.008-0.009 | -0.03 | 0.067-0.070 | 0.55 (0.52) |

- **a_k is not a property of the mode.** Its own time average explains < 1 % of its variance and it has no memory from step to step.
  Each coordinate's same-batch response is ~0.8 on average with a spread from about -0.1 to 1.9: 40-50 % of mode-steps overshoot (a > 1)
  and ~20 % would grow (a > 2) if it were a mode.
- **Coupling sets the response.** The mode's own weight change explains 1-7 % of its gradient change; the rest comes from other modes
  moving. The diagonal stiffness (1e-3 .. 1e-1) is 10-500x smaller than the measured response.
- **Not predictable from the past.** A filtered estimate predicts the next step's flip at AUC 0.54-0.57, the free estimator at 0.51.
- Noise: the spread grows as |g_k| falls (IQR -2.6 .. 4.1 in the smallest quintile), as expected.
- **Consequence for 17.3 in SOAP's basis:** per-coordinate feedback has nothing stable to control. Either a basis whose coordinates
  behave like modes, or the coupling removed at its source. M1b (running) tests the second: the top ~237 modes taken exactly
  (`hybrid_top.py`), SOAP for the rest, with SOAP fed either the full or the top-deflated gradient.

### 17.9 How many top modes to take exactly: the threshold k* (user confirmed, 2026-10-18)

The hybrid of M1b (top k modes exact at a = c, a per-mode optimizer for the bulk) needs k. The criterion is measured, not picked:

    a_top(k) = lr x lambda_max( P (I - U_k U_k^T) G (I - U_k U_k^T) ) ,

the largest step size any true direction experiences under the bulk optimizer's per-coordinate step sizes P (SOAP's or per-mode
Kalman's, from its own state), with the top k modes projected out. It is 9.1's "true top a" and the backstop quantity of 17.3 item 5.

- a_top(k) <= 1: no true direction overshoots. A coordinate's response is then its own up to bounded coupling, the step-aware model
  g_k(t+1) = (1 - a_k) g_k(t) holds, and per-mode feedback (17.3) is viable.
- 1 < a_top(k) < 2: directions overshoot but do not grow; feedback can correct them.
- a_top(k) > 2: some direction grows faster than feedback can react (the regime M1 measured in SOAP's basis, 17.8).

**k\* = the smallest k with a_top(k) <= 1** (2 as the hard limit). The margin follows from c: with target a = c, coupling may add up to
1 - c before a mode flips. Second check, from the M1 probe: the median self R^2 in the bulk should pass ~0.5 (the step-aware model
explains more than it misses; 0.01-0.07 at k = 0 in SOAP's basis). With momentum the hard limit is 2 (1 + b) / (1 - b) instead of 2;
the no-flip condition stays a_top <= 1 in the momentum-free step.

**Adaptive k.** The backstop computes a_top every R steps (warm-started power iteration, ~20 products), so k follows training: add top
modes while a_top > 1, drop them when it is well below. The remaining choice is the margin, which c sets.

**Measurement.** a_top(k) for k = 0, 50, 120, 240 (and all converged) at the per-mode Kalman checkpoint (v4, 24k, seeds 3 and 4) and at
SOAP 24k, from the saved optimizer state, ~20 products per k; ahead of the paired per-mode Kalman test.

### 17.10 Results of the hybrid and of a_top(k) (2026-10-18; seeds 3 and 4)

**M1b, hybrid** (`hybrid_top.py`, 237 top Ritz vectors of G, theta >= 1, fixed for the run, stepped exactly at a = 0.5; SOAP for the
rest; 400 steps from SOAP 24k at constant lr; validation on 512 pairs at steps 100 / 200 / 300 / 400):

| Arm | Validation | Per-coordinate response (median a, share > 1, self R^2) |
|---|---|---|
| plain SOAP (M1) | 2.69 / 2.78 / 2.79 / 2.84e-3 | 0.77-0.99, 0.40-0.50, 0.01-0.07 |
| hybrid, SOAP fed the full gradient (d0) | 2.62 / 2.74 / 3.94 / 4.51e-3: diverges | 1.04-1.16, 0.51-0.54, 0.001-0.007 |
| hybrid, SOAP fed the top-deflated gradient (d1) | 2.58 / 2.69 / 2.56 / 2.44e-3 | 0.51-0.75, 0.31-0.42, 0.008-0.042 |

- d0 diverges because the projection is one-sided: SOAP's preconditioner turns the top's gradient (93 % of the gradient's energy) into
  steps outside the top, (I - U U^T) P g. d1 is the consistent form, (I - U U^T) P (I - U U^T) g: SOAP never sees the top. **SOAP must
  be fed the deflated gradient** (the user's suggestion).
- d1 ends 14 % below plain SOAP on seed 3 (mid-run, constant lr). **Seed 4: d0 diverges to NaN by step 200 (as seed 3, faster);
  d1 runs smoothly to step 24,350 (validation 2.84 / 2.70 / 2.72e-3 at 100 / 200 / 300, train loss 2.4e-3) and then reaches NaN within
  50 steps: a sudden blow-up, not a drift.** Candidate mechanism, not tested: with the top deflated, SOAP's second moment v starves in the
  coordinates aligned with the top, so their step sizes 1 / sqrt(v) grow without bound; once the fixed U goes stale, gradient leaking back
  into those coordinates gets an enormous step. A floor on v (or refreshing U) would test it. The hybrid as built is not stable. The bulk overshoots less
  (share > 1 down from 40-50 % to 31-42 %), but its coordinates are still not modes (self R^2 <= 0.04).

**a_top(k) at SOAP 24k, seed 3** (`atop_scan.py`, G on 256 independent pairs, 30 Lanczos steps): 180 at k = 0 (SOAP's momentum edge at
b1 0.98 is 198), 133 at k = 20, 104 at k = 50, 86 at k = 120; at every k the next eigenvalues are close behind (k = 0: 162, 157, 153,
151; k = 120: 85, 83, 82, 75). **SOAP's step overshoots a broad band of true directions by 10-100x, not a few.** Removing the top of G
lowers it slowly. Whether removing the top of the step operator itself can reach a_top <= 1 depends on how many of its eigenvalues
exceed 1, which these 30 steps do not count (next measurement). **Completed for seed 3:** 58.9 at k = 240 and 58.0 with all 281
converged vectors removed (next 57.4, 53.7, 53.1, 52.3); seed 4: 166 at k = 0, 113 at k = 20. Removing every resolvable top mode of G
leaves SOAP's step 50-60x past a = 1: most of the overshoot is outside the modes Lanczos can resolve.

### 17.11 How many directions SOAP's step overshoots (2026-10-19; seed 3)

`atop_scan.py MODE=count` (6d02c34): stochastic Lanczos quadrature, 6 Gaussian vectors x 60 steps, on SOAP's own step operator
lr P^1/2 G P^1/2 (state of SOAP 24k, seed 3; G on 128 independent pairs). Number of true directions whose step size exceeds a threshold
(the +- is the spread over the 6 vectors only; the quadrature adds resolution error near each threshold):

| Top modes of G removed | a > 1 | a > 2 | a > 10 | a > 50 | a > 198 (SOAP's momentum edge) |
|---|---|---|---|---|---|
| 0 | ~22,000 | ~13,800 | ~1,600 | ~130 | 0 |
| 237 | ~22,700 | ~12,700 | ~1,560 | ~10 | 0 |

- **SOAP overshoots ~2 x 10^4 true directions** (a > 1), ~1.6 x 10^3 of them by more than 10x; none past its momentum edge (stable, but
  ringing). Removing the top 237 modes of G changes only the extreme tail (> 50: 130 -> 10); the bulk of the overshoot is elsewhere.
- **Removing the step operator's own top directions is not affordable:** reaching a <= 1 would take ~22,000 exact vectors (~290 GB at
  3.26M parameters). This closes 17.9's "remove until a_top <= 1" for SOAP's step: the overshoot is a property of SOAP's step-size rule
  across the bulk, not of a few modes.
- So the bulk's step-size rule has to change, which is what section 18 tests (per-coordinate c / d in a deflated, network-built basis).
  The deciding measurement there is the same count on that arm's step operator.

## 18. The basis for the bulk once the top is exact (fork, 2026-10-18; derivation plus a test, running)

**Question (user).** Assume the top n modes of the true kernel are taken exactly (17.9-17.10). Which cheap, scalable per-layer basis
(the SOAP / Muon class) is best for the rest, and can it beat SOAP's?

**What removing the top does for the bulk.** (1) It lowers the operator's top from ~195 to theta_{n+1} (~1-2 at n ~ 240-280), so the
bulk's dynamic range shrinks by ~100-200x. (2) It removes the directions that oscillate at the edge of stability; they carry ~93-98 % of
the gradient's energy (17.10, frontier_probe R1) and dominate any statistic built from training gradients. (3) It removes the collective
cross-layer directions: the directions that broke every per-layer representation were spread evenly over all 25 layers (kfac_exact:
6-9 % each), which is what the top modes are. If the cross-layer coupling sits mostly in the top, the global exact part takes exactly
what per-layer structure cannot represent. (Unmeasured: how much within-layer Kronecker error remains on the deflated operator.)

**SOAP's two weaknesses that the removal does not fix by itself.** Its basis comes from the training gradient's running second moments,
which see the top's oscillation unless fed the deflated gradient (17.10 d1) and then still change with the dynamics. Its scale 1/sqrt(v)
gives a step rate ~ sqrt(lambda) under the measured noise ~ curvature relation (slope 0.90-0.94, 10.7b): milder than gradient descent's
lambda, but still spectral bias, which rule 0 excludes.

**Proposal: an eigenvalue-corrected Kronecker basis of the deflated kernel, built from the network, not from the training dynamics.**
- Input factor A_l = sum a a^T from the forward activations: independent of the gradient, the residual and the oscillation.
- Output factor S_l from NPR random output cotangents u with their component along span(J U) removed, backpropagated: since
  U^T J^T (I - P_JU) u = 0, the probes sample the deflated kernel exactly (J U costs n forward products per refresh).
- Per-coordinate curvature d in the basis eig(S_l) x eig(A_l) from the same probes (EKFAC structure, George et al. 2018), step
  eta = c / d: every mode at a = c (rule 0), recomputed at each refresh so no per-coordinate state has to be transported (17.4).
- Why power -1 is affordable: a mode stepped at a = c from the raw batch gradient gets a stationary loss floor of about
  kappa c / (2 B (2 - c)) under noise variance kappa lambda / B, independent of lambda; equal rates down to the rough end cost no more
  noise per mode than at the top (~8e-9 per mode at kappa ~ 6e-6, B 128).
- The step-aware Kalman filter of section 6 on top: prediction x_hat^- = (1 - a_k) x_hat per coordinate, the per-tensor adaptive gain of
  the Kalman runs on the innovation. The state lives in parameter space, so refreshing the basis needs no transport.
- Muon (orthogonalised steps) matches rule 0's "equal size" half natively and never goes stale, but ignores curvature, so it cannot
  stop a mode crossing its minimum and has no persistent coordinates for per-mode control; it is the baseline to beat, not the design.

**Test (`optimizer/bulkstep.py`).** From SOAP 24k, 400 steps, the top modes (237 stored Ritz vectors, theta >= 1) exact at a = 0.5 in
every arm, the bulk fed the deflated gradient: (a) SOAP (17.10's d1, reproduced in this runner); (b) the deflated eigenvalue-corrected
K-FAC above; (c) the same scale and filter in SOAP's structure, eig E[G G^T] (x) eig E[G^T G], built from the same deflated probes (so the
basis is the only difference from (b)). Every bulk step is capped per coordinate by one Taylor-radius scalar from the measured stage error
(rho <= 0.1). Measured: validation and wall time, and each arm's per-coordinate response in its own basis (block 1): median a, share
> 1 and > 2, self R^2, lag-1 of the gradient coordinate. A basis whose coordinates behave like modes shows self R^2 well above SOAP's
0.01-0.07 (17.8) and few a > 1.

**Result** (job 59984534, `$SCRATCH/bulkstep/*.json`, `*.log`, code 5ed3b67; 236-238 exact top modes; validation on 512 held-out pairs
of this runner; response measured in each arm's own basis, block 1, 4,092 coordinates, steps 6-400):

| Arm | Validation, step 0 / 50 / 200 / 300 / 400 (x 1e-3) | Wall, 400 steps | Response: median a [IQR], share > 1 / > 2 | Self R^2 | Lag-1 of g |
|---|---|---|---|---|---|
| SOAP fed the deflated gradient, s3 | 2.85 / 3.30 / 3.22 / 3.27 / 3.08 | 220 s | 1.25 [0.29, 2.16], 0.58 / 0.29 | 0.002 | -0.41 |
| deflated K-FAC, power -1, step-aware Kalman, s3 | 2.85 / 2.14 / 2.07 / 2.15 / 1.99 | 416 s | 1.23 [0.30, 2.16], 0.57 / 0.28 | 0.048 | -0.39 |
| same, s4 | 2.78 / 1.87 / 1.80 / 1.93 / 1.69 | 425 s | 1.10 [0.19, 2.05], 0.53 / 0.26 | 0.046 | -0.31 |
| SOAP's structure from the same probes, s3 | 2.85 / 2.16 / 2.17 / 2.11 / NaN by 350 | - | - | - | - |

- **Same data, same top, same validation: the deflated K-FAC bulk ends 35 % below SOAP's bulk on seed 3** (1.99 against 3.08e-3), and
  falls 39 % on seed 4. SOAP's bulk in this runner rose above its start; 17.10's d1 (the harness) fell 14 %. The runners differ in
  clipping (here the deflated gradient is clipped at 1.0, there the full one) and validation set, so SOAP's row is this runner's
  reference only. Per wall time K-FAC costs 1.9x (eight refreshes of 23 s each, 237 forward products for J U plus 32 probes).
- **The hypothesis behind the design fails: the K-FAC coordinates do not behave like modes.** Their response is the same as SOAP's
  (median a 1.1-1.2, 53-58 % overshoot, 26-29 % past 2), with self R^2 0.05 against 0.002 and a negative lag-1 of -0.31 to -0.39. The
  validation curve is not monotone (s3: 2.02 at 250, 2.25 at 350, 1.99 at 400). Whatever the bulk gains, it is not per-coordinate
  stability; candidates are the power -1 scale (larger rough-end steps) and the step-aware filter, which this test does not separate.
- **The basis is the only difference between rows 2 and 4, and SOAP's structure diverged:** the Taylor-radius scalar collapsed from
  1.7e-4 at step 250 to 3e-7 at 300 (the stage error stayed above 0.1 as the step shrank) and the run reached NaN by 350 (the refresh's
  eigendecomposition then failed). Consistent with the Swin chat's concern (small d, step sizes c / d exploding where statistics are
  starved); K-FAC's input factor does not depend on the gradient, which may be why it did not.
- **a_top for this rule is not meaningful without the clip:** coordinates with a near-zero probe estimate of d get c / d without bound
  (smoke: 1e15). The per-coordinate clip is what holds the rule; the measured response above is the direct stability check, and the
  clipped share is now logged (`bulkstep.py`, after this run). `optimizer/atop_bulk.py` computes the unclipped a_top and counts.
- One seed per arm except K-FAC; 400 steps; constant settings (c 0.5, R 50, NPR 32 on 32 probe pairs).

**Result** (job 59984534, `$SCRATCH/bulkstep/*.json`, `*.log`; 236-238 exact top modes; 400 steps; validation on 512 pairs of two
held-out chunks, this runner's own set, not comparable in absolute value to the harness's):

| Arm | Validation, step 0 -> 100 -> 200 -> 300 -> 400 | Wall | Response in own basis (block 1): a median [IQR], share > 1 / > 2, self R^2, lag-1 of g |
|---|---|---|---|
| (a) SOAP fed g_b, s3 | 2.85 -> 3.33 -> 3.22 -> 3.26 -> 3.08e-3 | 220 s | 1.25 [0.29, 2.16], 0.58 / 0.29, 0.002, -0.41 |
| (b) deflated K-FAC + step-aware Kalman, s3 | 2.85 -> 2.13 -> 2.07 -> 2.15 -> 1.99e-3 | 416 s | 1.23 [0.30, 2.16], 0.57 / 0.28, 0.048, -0.39 |
| (b) same, s4 | 2.77 -> 1.80 -> 1.80 -> 1.93 -> 1.69e-3 | 425 s | 1.10 [0.19, 2.05], 0.53 / 0.26, 0.046, -0.31 |
| (c) SOAP structure from deflated probes, s3 | 2.85 -> 2.18 -> 2.17 -> 2.11e-3 at 300, then NaN at 350 | - | - |

- **The deflated K-FAC bulk makes the largest held-out progress seen from these checkpoints:** -30 % (s3) and -39 % (s4) in 400
  steps and ~7 min, against the polynomial step's -18 % in 200 steps and 698 s and the SOAP cooldown's -18 % at 1,163 s (13.2; different
  validation sets, so indicative only). Stage error 0.02-0.07 throughout; the Kalman gain fell from 1 to the floor 0.02 by step ~150.
- **The SOAP reference (a) is not a faithful reproduction of 17.10 d1:** this runner clips the deflated gradient at norm 1, the harness
  clips the full gradient first (the top is ~93-98 % of its norm), so here SOAP's bulk steps are far larger, and its validation rises.
  It cannot be used to rank (a) against (b); needed: the harness's clipping, and a SOAP-cooldown arm in this runner.
- **(c) matched (b) to step 300, then failed:** the Taylor-radius scalar collapsed (delta 1.7e-4 -> 3e-7 -> 1e-37) and the run went to
  NaN. Likely cause: the halving loop controls only the bulk, so a stage error from the exact top step cannot be reduced by halving
  delta, which then underflows. The same flaw is in (b), which did not hit it. The basis comparison (b) against (c) is therefore open.
- **In no arm do the bulk coordinates behave like modes.** Median a 1.1-1.25 against the planned 0.5, half of the coordinate-steps
  overshoot, a quarter would grow, self R^2 0.05 (K-FAC basis; 25x SOAP's 0.002 in this runner, below SOAP's 0.01-0.07 in the harness),
  lag-1 of the gradient coordinate -0.31 to -0.41 (sign alternation). With the top exact and the bulk fed the deflated gradient, coupling
  still sets each coordinate's response. The loss falls anyway, so the step's aggregate effect is better than its coordinates.
- Next: the top step inside the stage-error control; the harness's clipping for SOAP; a SOAP-cooldown arm; then the basis comparison
  (b) against (c) and a second seed for each. One seed per arm for (a) and (c).


### 17.11 How many directions SOAP's step overshoots, and which basis can be fixed (2026-10-19)

**Count** (`atop_scan.py MODE=count`, SOAP 24k seed 3, SOAP's own step at its lr from the saved state, G on 128 independent pairs,
stochastic Lanczos 6 x 60): eigenvalues of the step operator above 1 / 2 / 10 / 50 / 198:

| Top modes removed | > 1 | > 2 | > 10 | > 50 | > 198 (momentum edge) |
|---|---|---|---|---|---|
| 0 | 22,041 +- 62 | 13,835 +- 70 | 1,601 +- 17 | 132 +- 7 | 0 |
| 237 | 22,696 +- 71 | 12,652 +- 55 | 1,564 +- 18 | 10 +- 1 | 0 |

(+- is the spread over the 6 vectors; the quadrature's resolution near each threshold is not included.) **SOAP's step overshoots ~22,000
true directions, ~13,000 by more than 2x.** Removing the 237 resolvable top modes only removes the extreme ones (> 50: 132 -> 10). This
is SOAP's basis together with its step-size rule (lr / sqrt(v) near its momentum edge), not a basis alone; far beyond what Lanczos can
remove. Which basis, at a per-coordinate curvature scale eta = 1 / d, has few overshooting directions is measured next
(`basis_compare.py`: SOAP's basis, deflated K-FAC, deflated Shampoo structure; fixability count and probe stability).

### 17.12 Basis comparison and the cost of removing coupling exactly (2026-10-19; seed 3; depth runs pending)

`basis_compare.py` (12aea2d, 51621cc), SOAP 24k s3, exact top 236 removed, eta = 1 / d per coordinate (d from 64 deflated output probes
on 32 pairs), S = P^1/2 (I - U U^T) G (I - U U^T) P^1/2 on 128 independent pairs. Floor on d as a multiple of each layer's median d.

| Basis | floor 1e-3 / 1e-4 / 1e-5: eigenvalues of S above 1 | top of S | stability across probe sets (vector / within 5 % band) |
|---|---|---|---|
| SOAP's (from the saved state) | 431,052 / 431,048 / 431,051 | 1,758 | - |
| deflated K-FAC (probes) | 122,004 / 756,872 / 774,753 (+- 50-55 %) | ~1.9e9 | 0.348 / 0.649 |
| deflated Shampoo structure (probes) | 3,156 / 3,876 / - | ~2.0e9 | 0.068 / 0.044 |

- Probe-built bases: the count is identical at every threshold and the top is ~1e9: a few coordinates with near-zero probe-estimated d
  dominate, and the count follows the floor. For K-FAC the deflated gradient's energy itself sits at S ~ 1e8-2e9 (floor 1e-5): the
  gradient lives where the probes see no curvature. Shampoo structure is not reproducible across probe sets (0.04 within bands): dropped.
- **SOAP's basis does not depend on the floor**, so its numbers are the basis plus the per-mode scale, not an artefact.
- **Where the step's input sits** (Lanczos from P^1/2 (I - U U^T) g, SOAP's basis, floor 1e-5): energy quantiles 10 / 25 / 50 / 75 / 90 %
  at S = 52.6 / 138 / 347 / 642 / 991, top 1,758. **90 % of the preconditioned gradient's energy lies within a factor 33 of the top of S.**
  A nonnegative-residual polynomial in S (section 10.2, a <= 1 for every true direction, coupling included) resolves down to ~4 top / d^2,
  so reaching the 10 % quantile needs d ~ 2 sqrt(33) ~ 12 products. In G itself the same energy spans ~1e5 (13.1). The per-coordinate
  scale in SOAP's basis compresses the step-relevant spectrum ~3,000x; the exact polynomial then removes the coupling the basis gets
  wrong. Caveats: one seed and checkpoint; the bottom 10 % of the energy is lumped by 60 Lanczos steps; this is the gradient's measure,
  not the residual's (13.1's out-of-range part is not touched by any step in G's range).

### 17.13 The polynomial-in-S step in the theory's terms (derivation, 2026-10-19)

- **What it acts on.** The step -T q(S) T (I - U U^T) g has, in output space, the kernel K_P = J T q(S) T J^T: a function of the
  preconditioned kernel (THEORY Thm 17(i): any per-coordinate metric P is a choice of K_P; S = T G~ T has K_P's nonzero spectrum).
  There is no explicit bulk basis: each eigen-direction of K_P (deflated) gets the rate a(s) = C s q(s). The "bulk modes" are K_P's
  eigen-directions, used implicitly; as a function of K_P the step is stable without gaps (section 5, 14.1) even where single vectors
  are not.
- **What the degree has to resolve: the roughness ratio.** The rough part of the error (the Krylov functional of Part I: the slow part
  of the current error under the current kernel) loses energy at a rate bounded by sigma_R^2 = the top of the kernel on it (Thm 1 / Cor 1).
  Under the step's kernel K_P with the polynomial, that part moves at the full rate C iff sigma_R(K_P)^2 >= 4 Lambda / d^2, i.e.
      d >= 2 sqrt( Lambda(K_P) / sigma_R(K_P)^2 ) .
  So **the design objective for the basis and the per-coordinate scale is the ratio Lambda / sigma_R^2 of the preconditioned kernel**:
  the smaller, the cheaper rule 0 is for the rough part. 17.12's spread (top / 10 % energy quantile of the preconditioned gradient,
  33 for SOAP's basis) is an empirical proxy; with it, d ~ 12. Measuring sigma_R(K_P) directly (the Rayleigh quotient of K_P on the
  slow part of the residual) is the theory's version of the same number.
- **What no step in K_P's range reaches.** The held rough error outside J's range (13.1: 57-70 % below 1e-5 x the top) is untouched by
  any P (same range). Only the kernel's growth reaches it; Thm 52 says lifts along the current residual never slow it, to all orders
  (section 16, deferred).
- **Why stabilising matters, in the theory.** Thm 48: the only coupling between the fit and unfit parts of the error is the leakage L,
  bounded by the cross-front rotation rate rho = ||A_uf||. Oscillating steps (the edge-of-stability bounce) drive oscillating kernel
  changes and so rotation across the front; holding every true direction at a <= 1 removes that source. Measurable target: rho (or the
  leakage) per unit of loss decrease, polynomial-in-S step against SOAP.

### 17.14 One step of the polynomial-in-S step (2026-10-19; seeds 3 and 4; mu sweep and seed 4 at 128 pairs pending)

`polys_step.py` (1caae1e), SOAP 24k s3: exact top (236 modes, C 0.5) plus the bulk polynomial in S (SOAP's basis, 1 / d, S on 32 of the
128 step pairs), loss on the step batch and on 256 held-out pairs, the step halved while the stage error > 0.1:

| Arm | Step batch | Held-out | Stage error (scale) | Products |
|---|---|---|---|---|
| top only | -4.55 % | -4.15 % | 0.017 (1) | 0 |
| top + bulk, d 8 | -9.56 % | **-6.58 %** | 0.033 (1) | 7 |
| top + bulk, d 12 | -7.56 % | -4.67 % | 0.052 (0.5) | 11 |
| top + bulk, d 16 | -5.36 % | -2.99 % | 0.064 (0.25) | 15 |
| top + bulk, d 24 | -2.28 % | -1.06 % | 0.057 (0.0625) | 23 |

- Degree 8 is best and higher degree is worse: the step grows (|step| ~2.5 against 0.005 for the top) and the stage error forces halving.
- **The guarantee holds on the curvature batch but not on other data**: at d 16 the bulk step operator's top step size is 0.42 on B
  (<= C = 0.5, as designed) and 11.6 on independent pairs. Directions weak on the 32-pair curvature batch get q(s) ~ 1 / mu.
- Remedies being measured: curvature on 128 pairs (the whole step batch), and mu raised above the degree's resolution (a damping, which
  rule 0 excludes; tried at the user's request).

**Depth curve, first point** (`basis_compare.py FLOORTOP=1e-2`): the deflated K-FAC basis with d floored at 1 % of the top has only 3 +- 1
step-operator eigenvalues above 1 (top 1.15), spread of the preconditioned gradient 29.6. The floor sets every coordinate with
curvature below ~1.9 to one rate, so this is mostly a global rate in the bulk (sigma_r.py shows its roughness ratio equals plain G's).

**Seed 4** (same setup): top only -9.57 % held-out; + bulk d 8 -12.10 %; d 12 -7.93 %; d 16 -4.76 %; d 24 -1.55 %. Bulk step operator's
top step size at d 16: 0.433 on B, 12.4 on independent data. Same pattern as seed 3.

**Curvature on all 128 step pairs** (seed 3): + bulk d 8 -9.29 % held-out (-15.30 % own batch), d 12 -6.45 %, d 16 -7.34 %, against
-6.58 / -4.67 / -2.99 % with 32 pairs; 16-23 s per arm against 3-6 s. A 4x larger curvature batch adds ~3-4 points held-out at d 8 and
removes most of the degree penalty, for ~5x the time; the own-batch / held-out gap stays (~6 points).

**The exact top alone** gives -4.2 % (s3) and -9.6 % (s4) held-out in one step at no product cost (projections only). At this checkpoint
that is error SOAP's edge-of-stability bounce leaves in the top; in training it would be removed once and then only the re-injected
part each step.

**Roughness ratio of the step's kernel** (`sigma_r.py`, s3, residual on 32 pairs, top projected out; Krylov depth M):

| Metric | Lambda / sigma_R^2 at M = 8 / 16 / 32 | degree needed 2 sqrt(ratio) at M = 16 / 32 | rough share of the residual at M = 16 / 32 |
|---|---|---|---|
| G (no preconditioner) | - / 338 / 543 | 37 / 47 | 0.65 / 0.55 |
| SOAP's basis, 1 / d | 93 / 169 / 418 | 26 / 41 | 0.34 / 0.22 |
| deflated K-FAC, floor 1e-2 / 1e-3 / 1e-4 x top | - / 338 / 329 / 275 (M 16) | 37 / 36 / 33 (M 16) | 0.58-0.65 |

- SOAP's basis at 1 / d halves the roughness ratio of G and removes about twice as much of the residual at the same Krylov depth. The
  deflated K-FAC basis is barely better than no preconditioner.
- The residual's rough part is far more spread than the gradient's (17.12's spread of 33 is weighted by sqrt(lambda)): rule 0 for the
  rough part of the residual costs a degree of ~25-40 even in SOAP's basis.
- Seed 4 and SOAP's basis at powers 0.5 / 0.75 and SOAP's own metric ran out of GPU memory on the shared login node; rerunning.

### 17.15 The floor sets everything: mu sweep and depth curve (2026-10-19; seed 3; seed 4 at 128 pairs)

**mu sweep** (`polys_step.py MUF`, s3, S on 32 pairs, mu = MUF x 4 Lambda / d^2; held-out loss after one step; top only -4.15 %):

| d, MUF | mu / Lambda | held-out | step norm | stage error (scale) | top step size of the bulk operator, B / independent |
|---|---|---|---|---|---|
| 8, 1 | 1/16 | -6.58 % | 2.56 | 0.033 (1) | - |
| 16, 4 | 1/16 | -6.65 % | 2.71 | 0.035 (1) | - |
| 16, 1 | 1/64 | -2.99 % | 2.23 | 0.064 (0.25) | 0.42 / 11.6 |
| 8, 4 / 16, 16 | 1/4 | -4.99 % | 0.76 | 0.017 (1) | - |
| 8, 16 / 16, 64 | 1 | -4.39 % | 0.20 | 0.017 (1) | 0.20 / 0.21 |

- **The floor mu, not the degree, sets the step.** Equal mu gives equal results whatever the degree (d 8 x1 = d 16 x4). Below
  mu ~ Lambda / 16 the step overgrows directions weak on the curvature batch (11.6 on independent data at Lambda / 64) and is halved;
  above, it is damped toward a plain step. At mu = Lambda the guarantee transfers (0.21 on independent data); at the best mu
  (Lambda / 16) it was not checked.
- Seed 4 with curvature on all 128 pairs: d 8 -14.41 % held-out (-12.10 % on 32 pairs, top only -9.57 %); at d 16 the top step size on
  independent data is 24.8. A larger curvature batch raises the gain but does not make the guarantee transfer.

**Depth curve** (`basis_compare.py FLOORTOP`, s3: per-mode rate 1 / d for every coordinate with d above F x the top (194), one rate below;
eigenvalues of the step operator above 1 / 2 / 5 / 10 / 50, and its top):

| F | K-FAC | SOAP's basis |
|---|---|---|
| 1e-2 | 3 / 0 / 0 / 0 / 0, top 1.15 | 5 / 0 / 0 / 0 / 0, top 1.15 |
| 1e-3 | 911 / 392 / 66 / 0 / 0, top 9.9 | 945 / 422 / 90 / 4 / 0, top 10.8 |
| 1e-4 | 3,760 / 1,817 / 770 / 295 / 0, top 43.6 | 4,181 / 2,458 / 996 / 443 / 4, top 63.5 |

- **The removal cost grows with depth: a few directions at 1e-2, ~400-900 at 1e-3, ~2,000-4,000 at 1e-4.** K-FAC and SOAP's basis are
  close; K-FAC slightly fewer. Per-mode rates down to ~1e-3 x the top are fixable by removing a few hundred directions (> 2 at c = 0.5);
  deeper is not affordable by removal.
- Both views agree: one damping level (mu ~ Lambda / 16 in S, a depth of ~1e-3 in curvature) is where the per-mode treatment stops
  paying, set by how well curvature measured on one batch transfers.

### 17.16 First training test of the exact top + polynomial in S (2026-10-19; job 59988228, code 43e3bbd)

`swin_kalman.py --polys` (`polys_opt.py`): from SOAP 24k at constant lr, 300 steps; exact top (236-238 modes, C 0.5), bulk polynomial
d 8 at mu = Lambda / 16 in SOAP's basis with 1 / d per coordinate (64 deflated probes, refreshed every 100 steps), S on 32 of the 128
step pairs, stage-error halving. Validation on the harness's 512 pairs; SOAP baselines at constant lr in the same harness (seed 3:
`$SCRATCH/poly/run/res/soap_const_s3.jsonl`, 10.8; seed 4: this job).

| Seed | Method | Validation at ~600 s of training | Per step |
|---|---|---|---|
| 3 | exact top + polynomial in S | **1.933e-3** (300 steps, 589 s; 2.19 at step 50) | 1.7 s + refresh 25 s / 100 steps |
| 3 | SOAP, constant lr | 2.77-2.86e-3 (about 4,000 steps) | 0.145 s |
| 4 | exact top + polynomial in S | 2.30e-3 at step 50, then **blew up** (84e-3 at step 100, 58e-3 at 300) | 1.8 s |
| 4 | SOAP, constant lr | 2.88-3.07e-3 | 0.145 s |

- **Seed 3: 31 % below SOAP at equal wall-clock time,** and still falling at the end (SOAP at constant lr is flat at its edge). One seed,
  constant lr, 300 steps: a lead, not a result; the tuned WSD comparison is still to be made.
- **Seed 4's blow-up (step 55):** the warm-started power estimate of the top of S (3 iterations per step) swung between 3,000 and
  20,000, so Lambda was often below the true top; directions above Lambda lie outside the Chebyshev interval and are amplified (the
  10.7 audit's warning). At step 55 the bulk step had norm 12,500 and stage error 1.01 after six halvings, and was applied anyway.
- **Fix (commit after 43e3bbd):** Lambda is a running upper bound (max of 1.5 x the estimate and 0.98 x the previous Lambda), and a bulk
  step still outside the Taylor radius after halving is rejected (only the exact top is taken) with Lambda doubled. Rerun pending.

### 17.17 How much damping stability needs: floor and eta sweep (2026-10-19; one step, seeds 3 / 4)

`polys_step.py ARMS` (43c88d1), d 16, S on 32 pairs; Delta = -Pj T [C q(S) + eta r(S)] T Pj g with eta = k / mu (the eta term moves the
part below the floor at a preconditioned-gradient rate). Held-out loss after one step (top only: -4.15 % / -9.57 %) and the largest step
size of the bulk step on the curvature batch B and on independent pairs:

| mu / Lambda, k | held-out s3 / s4 | largest step size on B (s3 / s4) | on independent data (s3 / s4) |
|---|---|---|---|
| 1/64, 0 | -2.99 % / - (halved) | 0.42 / 0.43 | 11.6 / 12.4 |
| 1/32, 0 | -7.99 / -7.84 % | 0.42 / 0.42 | 6.3 / 6.9 |
| 1/16, 0 | -6.65 / -12.17 % | 0.43 / 0.42 | 3.3 / 3.6 |
| **1/8, 0** | **-5.65 / -11.18 %** | 0.42 / 0.42 | **1.67 / 1.79** |
| 1/4, 0 | -4.99 / -10.50 % | 0.33 / 0.36 | 0.85 / 0.94 |
| 1/16, 0.5 | -4.95 / -8.27 % | 0.85 / 0.85 | 6.6 / 6.9 |
| 1/16, 1 | -5.99 / -5.09 % | 1.26 / 1.27 | 9.8 / 9.9 |
| 1/8, 1 | -8.05 / -13.53 % | 1.17 / 1.21 | 5.0 / 5.5 |
| 1/4, 1 | -6.48 / -12.07 % | 1.04 / 1.02 | 2.5 / 2.8 |

- The two seeds agree on every stability number to within ~10 %.
- **The lowest floor that keeps every direction on fresh data below 2 (overshoot that still shrinks) is mu ~ Lambda / 8**: -5.7 % and
  -11.2 % held-out, 1.4-1.6 points above the exact top alone on s3 and s4. Lower floors gain more in one step and overshoot fresh data
  3-12x.
- The eta term (not damping the part below the floor) raises the one-step gain (mu = Lambda / 8, k = 1: -8.1 / -13.5 %) but pushes
  fresh-data step sizes to 5-5.5, and on B itself above 1. Its best stable-ish point is mu = Lambda / 4, k = 1 (2.5-2.8 on fresh data).
- One-step numbers; whether exceeding 2 on fresh data matters over training is what the 4-GPU run (Lambda / 16 against Lambda / 8, job
  60007403) shows.

### 17.18 Training to SOAP's cooldown length (2026-10-19; job 60007403, 4 GPUs, code 43c88d1 + fix 8376fd0)

From SOAP 24k, ~1,160 s per arm, validation on the harness's 512 pairs (validation loss x 1e-3 at the wall-clock time shown):

| Arm | ~300 s | ~600 s | ~850 s | end (~1,160 s) | rejected steps |
|---|---|---|---|---|---|
| exact top + polynomial in S, s3, mu = Lambda/16 | 2.058 | 1.947 | 1.897 | 1.868 | 2 / 560 |
| same, s4, mu = Lambda/16 | 2.184 | 2.046 | 2.006 | 1.967 | 4 / 560 |
| same, s4, mu = Lambda/8 | 2.227 | 2.079 | 2.040 | 1.999 | 2 / 560 |
| SOAP, linear cooldown over 8,000 steps, s3 (10.8) | 2.498 | 2.133 | 1.770 | **1.387** | - |
| SOAP, same cooldown, s4 | 2.710 | 2.289 | 1.756 | **1.469** | - |

- **The fix works:** seed 4 no longer blows up; 2-4 of 560 bulk steps were rejected.
- **The method leads SOAP's cooldown for the first ~600 s (by 9-11 %) and loses it after ~800 s; at the end it is 35 % behind on both
  seeds** (1.87 vs 1.39, 1.97 vs 1.47). Its own decrease slows: -4 % from 600 s to 1,160 s, against SOAP's -35 %.
- The method ran at constant step settings (no decay); the schedules are not matched. But its flattening while SOAP keeps falling is
  the stall pattern of 10.8 again, at a lower level.
- Lambda/16 (overshoots fresh data ~3x in the one-step test) ends slightly ahead of Lambda/8 (stable on fresh data): 1.967 vs 1.999.

### 17.19 Removing the top of S itself does not lower the usable floor (2026-10-19; job 60007899; seeds 3 / 4)

`polys_step.py STOPK` (fcbf789): Lanczos on the preconditioned operator S (400 steps, 320-322 converged Ritz pairs; 106 / 176 Ritz values
above Lambda/8, 228 / 255 above Lambda/16), the top k removed and stepped exactly, then the floor sweep on the rest (mu relative to
the remaining top). Held-out loss after one step and the largest step size on independent data:

| k removed | top of the remaining S (s3 / s4) | mu = rest / 8: held-out, fresh-data step size | rest / 16 | rest / 32 |
|---|---|---|---|---|
| 0 | 7,447 / 5,784 | -5.65 / -11.16 %, 1.7 / 1.8 | -6.64 / -12.14 %, 3.2 / 3.5 | -7.93 / -13.29 %, 6.1 / 6.3 |
| 50 | 1,196 / 1,231 | -5.24 / -8.05 %, 9.8 / 8.1 | -1.85 / -4.96 %, 18.8 / 15.3 | -1.22 / -1.56 %, 35 / 28 |
| 100 | 930 / 926 | -3.05 / -4.58 %, 12.5 / 10.4 | -1.04 / -2.77 %, 24 / 20 | -0.69 / -0.86 %, 44 / 35 |
| 200, 300 | ~790-835 | -3.2 / -4.7 %, 14.6 / 11.8 | ~ -1.1 / -2.9 %, 28 / 22 | ~ -0.8 / -0.9 %, 51 / 40 |

- Removing 50 of S's top drops it ~5-6x, but the floor moves down with it and the fresh-data overshoot grows from ~1.7 to ~8-10 at
  the same relative floor; the stage error then halves the bulk and the held-out gain falls. Beyond k ~ 100 the remaining top stays
  at ~800-900 although the removed values fall to ~180-600: the Ritz vectors do not deflate S cleanly below that level.
- **So the usable floor is set in absolute terms, at ~900-1,400 in S units (Lambda_0 / 8 for these checkpoints), by how well the
  32-pair curvature transfers to other data, not by the outliers at S's top.** Removing the preconditioner's outliers does not help;
  the limit is the curvature batch.

### 17.20 The undamped run with 256 curvature pairs (2026-10-19; job 60008406, 4 GPUs data parallel, code 55bbeb1)

Seed 3, from SOAP 24k, 260 steps: exact top + polynomial in S with the floor at Lambda/32 and no damping below it (eta 1), bulk-step
averaging (beta 0.5), decoupled weight decay 4.24e-5 per step, curvature on 256 pairs (64 per GPU, extra draws), stage-error scaling
of the bulk only. Validation (x 1e-3) at wall-clock time:

| | ~300 s | ~600 s | ~850 s | ~1,140 s |
|---|---|---|---|---|
| undamped, 256 pairs (this run) | 2.03 | 1.97 | 1.89 | **1.869** |
| damped (mu = Lambda/16), 32 pairs (17.18) | 2.06 | 1.95 | 1.90 | 1.868 |
| SOAP cooldown (10.8) | 2.50 | 2.13 | 1.77 | **1.387** |

- No rejected steps; 4.0 s per step. **The bulk was scaled back by the stage-error check on 73 % of the steps** (median stage error
  0.062): without the floor, the Taylor radius is the binding limit.
- **Same end point as the damped 32-pair run at equal wall-clock time** (1.869 vs 1.868), reached in 260 steps instead of 560: more
  progress per step, the same per second. Both flatten while SOAP's cooldown keeps falling; it ends 35 % lower.

### 17.21 Audit: what differs between the polys runs (17.16-17.20) and the SOAP baselines (user request, 2026-10-19)

The user asked whether the only difference from SOAP is the exact removal of the top modes. **It is not.** The polys optimizer is a
different optimizer that reuses SOAP's basis; every difference below was a design choice made in this note, none was a tuning of a
shared hyperparameter, and none was agreed as "SOAP minus the top". Same in both: the harness, data stream, gradient batch (128),
checkpoint (SOAP 24k), validation set (512 pairs), loss (MSE).

| | SOAP baseline (10.8 cooldown, 17.18 s4) | polys (17.16-17.20) |
|---|---|---|
| Top ~236 modes | in SOAP's step like everything else | exact per-mode step at a = 0.5 |
| Step size rule | lr 4.24e-3 x SOAP's Adam step in its basis | no lr: c = 0.5 with a Chebyshev polynomial in S; floor mu |
| Curvature scale per coordinate | 1 / sqrt(v) (gradient second moment, beta2 0.95) | 1 / d (probe curvature, power -1; d floored at 1e-4 x layer median) |
| Momentum | EMA beta1 0.98 | none (17.20: bulk averaging beta 0.5) |
| Basis | refreshed every 10 steps from gradient factors (beta 0.95) | SOAP's basis frozen at step 24,000 |
| Schedule | linear decay of lr to 0 over 8,000 steps (cooldown) | constant (no decay) |
| Gradient clipping | global norm 1.0 | none |
| Weight decay | decoupled, 0.01 x lr per step | none (17.16-17.18); 4.24e-5 per step (17.20) |
| Step limit | none beyond lr | stage error <= 0.1, bulk halved / rejected |
| Precision | TF32 matmuls | fp32 in the step |
| Curvature data | none | 32 pairs of the step batch (17.20: 256 pairs, extra draws) |

- **So 17.18's "35 % behind SOAP's cooldown" compares two different optimizers with different schedules, not SOAP with and without
  the top.** The schedule difference alone (cooldown vs constant) is large: SOAP at constant lr stays at 2.8-3.0e-3 (10.8), the
  cooldown reaches 1.39e-3.
- The controlled comparison "SOAP minus the top" is M1b's arm d1 (`hybrid_top.py`): SOAP's own step, state and settings, fed the
  top-deflated gradient, with the top stepped exactly. It ran 400 steps at constant lr (seed 3: 14 % ahead of plain SOAP; seed 4:
  NaN after 350 steps, 17.10) and has never been run with the cooldown schedule.
- **Oscillation of the polys runs is not measured.** The guarantee (a <= C on the curvature batch) and the absence of blow-ups are
  established; per-mode sign alternation (OSCILLATION_BY_OPTIMIZER.md's probe) was not run on any polys run.

## 19. Exact top in function space plus a Muon bulk (fork, 2026-10-19; design, smoke passed, run pending)

### 19.1 Why (user, 2026-10-19)
The goal restated: remove the edge-of-stability bounce of the large modes; the small modes may bounce. Existing data say the top of G
is the right basis for that: removing G's top lowers SOAP's top step size from 180 to 58 against its momentum edge 198 (17.10), the
top is reproducible across data and transfers its curvature within 6 % (13.3), and its Ritz vectors drift <= 2.4 % over 20 steps
(13.2). The top of SOAP's own step operator is not: its top-8 subspace turns to cosine 0.44 within 20 steps (facts note, OscProbe
smoke). Every blow-up so far has one cause, a division by a small, badly measured scale: SOAP's 1 / sqrt(v) starving in the top-aligned
coordinates (17.10 seed 4), the polynomial's 1 / d from 64 probes and the floor it forces (17.17, 17.19), an underestimated Lambda
(17.16 seed 4). A larger curvature batch did not make the guarantee transfer (17.15: fresh-data step size 24.8 against 12.4 with 4x the
pairs), and inverting a sampled operator down to a floor mu needs its sampling error below mu (pairs ~ d^4 for the undamped floor).
So nothing is inverted at the rough end: the bulk takes a step that is flat in the spectrum and divides by nothing (Muon), and
curvature is used only where it is measurable, the top.

### 19.2 The method and its LLM-scale form (`topmuon.py`)
- **Top, in function space.** A fixed probe batch (NP pairs) and a fixed CountSketch of its outputs (SK buckets per pair, random signs,
  E[S S^T] = I) give A = S^T J_p and the sketched Gauss-Newton operator G_s = (2/N) A^T A (unbiased for G on the probe). Its top
  eigenvectors are stored in output space, u_k (NP SK numbers each); the modes v_k = A^T u_k / sqrt(N lam_k / 2) are implicit and move
  with the network (A is evaluated at the current weights). **No n x k basis is stored**; a refresh holds one parameter vector at a time.
- **Top step:** -sum_k (C / lam_k) gamma_hat_k v_k, gamma_k = v_k^T g, with the per-mode step-aware Kalman filter (prediction
  (1 - C) gamma_hat, per-mode adaptive gain on the innovation correlation). Modes used: lam >= THMIN (1) and residual <= 0.1 lam.
- **Bulk:** Muon (Nesterov momentum 0.95, Newton-Schulz per tensor as a matrix, a vector normalised) on the deflated gradient
  (I - P) g, its step projected again ((I - P) step, two-sided). Per-tensor rates fixed at the start so that the update RMS equals
  SOAP's at the checkpoint; one bulk multiplier s set by the stage error on the probe (halved while > 0.1, x1.5 up to 1 when < 0.025).
- **Refresh** every RT seconds of training: one power step and Rayleigh-Ritz on the current K_s (2 KB products); the old basis's residual
  on the new kernel is logged (staleness); the Kalman state is transported with V_new^T V_old = U_new^T K_s U_old / sqrt(lam lam').
- **LLM scale.** Memory: Muon's momentum (n) plus NP SK x KB numbers and the probe inputs; nothing of size n x k. Per step on the probe:
  4 JVPs, 3 backward passes, >= 2 forwards (overhead ~ NP / batch); JVPs by forward mode or double backward. Refresh 2 KB products
  per RT. For cross-entropy the sketch becomes one sampled-label cotangent per token (the Monte Carlo Fisher), so the output space is
  tokens x samples. Data parallel: the probe and U shard together; the projections are all-reduces of length KB. The stored Ritz vectors
  used to start the block here (INIT=stored) are a one-time shortcut; INIT=rand (subspace iteration from a random block) is the scalable
  start and has not been tested at full size.

### 19.3 Smoke (login GPU, from SOAP 24k, a few steps each; not results)
| Arm (probe 32 pairs x 32 buckets unless noted) | validation x 1e-3 | top's response a, held out (median, share > 2) |
|---|---|---|
| top only, 23 modes (theta >= 20), probe 8 / 32 pairs, s3 | 2.854 -> 2.825 / 2.824 in 3 steps | same batch 0.37 / 0.48 (target 0.5) |
| top (149 modes used, lam >= 1.29) + Muon, s3 | 2.854 -> 2.599 in 6 steps, s settles at 0.125 | 1.2-1.4, 0.25-0.38 |
| Muon alone, no stage-error control, s3 | 2.854 -> 31.1 in one step | - |
| Muon alone with the control, s4 | 2.86 -> 2.77-3.75 (fluctuating), s 0.25 | - |
| top (22 modes) + SOAP, s4 | 2.86 -> 2.46 in 3 steps | 0.55-1.13 |
- The function-space top holds the top at a ~ C on its own (0.48 at 32 probe pairs). With the Muon bulk the top's held-out coordinates
  are kicked by the bulk step (median a 1.2-1.4): the implicit modes are eigenvectors of the probe's G_s, not of the population's, and
  Muon's flat step is large along the residual. With the error in the top removed the ratio a = 1 - gamma_after / gamma_before is
  ill-conditioned, so the run also logs the top error energy on 128 held-out pairs, sum gamma^2 / (2 lam), in every arm (the top is
  built for diagnostics in the arms that do not step it): the comparison for the goal.
- The first stage-error version estimated A D_top from K_s U = U Lambda, wrong by up to the 10 % residual: rho stayed at 0.1-0.2 and
  the bulk multiplier collapsed to 2e-7. Fixed with exact JVPs.
- Cost: 1.3 s per step at 32 probe pairs against SOAP's 0.145 s; a refresh of a 269-block 153 s.

### 17.22 Why "SOAP minus the top" blows up on seed 4 (diagnosis, 2026-10-19; login GPU, per-step logs)

`hybrid_top.py` (deflate 1: SOAP's own step, state and settings, fed the top-deflated gradient; 238 stored top vectors, theta >= 1,
fixed from step 24,000, stepped exactly at a = 0.5). Seed 4 reproduces: validation 2.72e-3 at step 24,300, 9e24 at 24,400.

- **Onset ~24,300, in the top, not in SOAP's bulk:** the gradient norm rises from its median 0.058 to ~1.0 within ten steps with 97 %
  of it on the top vectors; SOAP's bulk step stays at norm ~0.45 with no outlier tensor.
- **The top modes oscillate from the start:** the ten largest-curvature top modes flip sign on 76-79 % of steps (all 238: median 57 %;
  random 50 %).
- **Mechanism: SOAP's bulk step kicks the top through the imperfect deflation.** The bulk step is ~40x the top step (0.45 vs ~0.01).
  It is Euclidean-orthogonal to U but not G-orthogonal: U^T G bulk = R^T bulk with R the Ritz residuals (up to 0.1 theta) and the drift
  since step 24,000. Measured: this kick is 2x to >100x the top modes' own gradient. The fixed-theta top step corrects one step late, so
  the top oscillates, and as U goes stale the kicks grow until it diverges.
- **Step-aware correction (one product per step, U^T G bulk added to the top target) does not fix it:** with the kick weighted by c it
  diverged sooner (NaN by 24,300; top flips 61 %); cancelling the kick in full (estimated on all 128 pairs) diverged within 100 steps.
  Cancelling a kick 2x the gradient needs the curvature along U on the current batch (U^T G U), and the stored theta are from another
  set and 300 steps earlier.
- **Consequence:** "SOAP minus the top" is not stable unless U and its curvature are kept current (a block refresh of U^T G U: ~238
  products per refresh) or the bulk step is made G-orthogonal to U (needs the same matrix). As built, the controlled comparison cannot
  run on seed 4.

### 19.4 First run: the adaptive gain switches the top off (2026-10-19; job 60010584, code 5e72f64)
From SOAP 24k, 1,000 s of training per arm on one node (4 arms, one GPU each), probe 32 pairs x 32 buckets, block 200, THMIN 1,
refresh every 400 s. Validation x 1e-3 (bulkstep.py harness, 512 pairs) at the wall time shown; top error energy on 128 held-out pairs,
sum gamma^2 / (2 lam), and the share of top modes whose held-out coordinate changes sign over a step (median over diagnostics in each
quarter of the run):

| Arm | val at 50 / 100 / 300 / 600 / 800 / 1000 s | median val, last 40 % | top energy by quarter | sign flips by quarter | s / step |
|---|---|---|---|---|---|
| SOAP as it is, s4 | ~2.7 / 2.67 / 2.64 / 2.52 / 2.58 / 2.14 (last point; 2.48-2.58 before) | 2.58 | 3.0 / 3.2 / 2.8 / 3.8e-4 | 0.47-0.57 | 0.32 |
| Muon alone (stage-error control), s4 | 2.81 / 2.66 / 2.48 / 2.38 / 2.41 / 2.42 | 2.39 | 15 / 9.7 / 8.5 / 7.7e-4 | 0.56-0.63 | 0.42 |
| top + Muon, s4 | 2.38 / 3.29 / 3.03 / 2.08 / 2.02 / 2.07 | 2.05 | 69 / 90 / 1.7 / 1.6e-4 | 0.88 / 0.90 / 0.56 / 0.64 | 0.90 |
| top + Muon, s3 | 2.50 / 3.16 / 2.96 / 2.37 / 2.34 / 2.93 | 2.37 | 35 / 45 / 2.6 / 1.7e-4 | 0.83 / 0.84 / 0.77 / 0.72 | 0.91 |

- **The per-mode adaptive Kalman gain switches the top off.** On s3 the median gain falls 1.0 -> 0.47 -> 0.19 -> 0.08 over the first 60
  steps and sits at KMIN = 0.02 for most of the run. With the gain near zero the filtered coordinate follows the prediction
  (1 - C) gamma_hat and decays, so the top is no longer stepped, while the bulk keeps kicking it: the top error energy rises ~40x
  (1e-4 at step 0 to 4e-3 by step 92) and validation goes from 2.38-2.50 at ~50 s to 3.2. The refresh at 400 s resets the gains to 1
  (transport): validation drops at once to 2.05 (s4) / 2.35 (s3) and the top energy falls below SOAP's (1.6-1.7e-4 against ~3e-4);
  the gain decays again and s3 rises to 2.9-3.2 at ~930 s.
- Why the rule fails here: it lowers the gain when consecutive innovations are anticorrelated, reading them as measurement noise. Here
  they are kicks from the bulk step (process noise) followed by the correction, which is exactly when the gain must stay high.
- **The top's basis goes stale within 400 s:** median residual of the modes in use on the new kernel 0.41-0.63 x lam in the top arms
  (0.17-0.35 in the arms that do not step the top). A refresh costs 51 s (block 200, 400 products).
- With the gains at 1 (after the refresh, before they decay) the hybrid is the best arm: 2.02-2.08 on s4 against SOAP's 2.48-2.58 and
  Muon's 2.38-2.42 over the same wall time, and the lowest top energy. One seed of SOAP in this runner, constant settings, short runs:
  a lead, not a result.
- Muon alone kicks the top 2-5x more than SOAP (top energy 7.7-15e-4), as the smoke said: a flat bulk step needs the top removed.
- Next (needs a run): the gain held at 1 (KFIX=1, the step on the raw top gradient) and refreshes every ~150 s; s3 and s4.

### 19.5 Changes after 19.4 (2026-10-19; smoke passed)
- **Per-mode gain from measured noise (GAIN=noise, default).** The scalar Kalman gain K_k = P^- / (P^- + R) = 1 - R_k / S_k, with R_k the
  measurement-noise variance of the mode's coordinate from the two halves of the batch, (gamma^(1) - gamma^(2))^2 / 4, and S_k the
  innovation variance (both smoothed). Kicks from the bulk raise S_k and so the gain; only batch noise lowers it. One extra JVP per step.
  In the smoke the gain stays at 0.97-1.00: the measurement noise of the top coordinates is small against their innovations (consistent
  with section 12), so a separate KFIX = 1 control is not needed.
- **Streaming subspace iteration (SWEEP = 100 steps):** each step computes ceil(KB / SWEEP) columns of K_s U_next on the step's probe
  graph; at the end of a sweep, Rayleigh-Ritz on the swept span gives the modes used next (staleness = median residual / lam of those),
  and one power step gives the next span. KB products per sweep, spread over the steps: the LLM-scale form of the refresh.
- **Bounce metric:** the lag-1 correlation of consecutive changes of the held-out top coordinates (fixed 128 held-out pairs, so batch
  sampling does not enter), energy-weighted. In the linear model a mode with step size a gives -a / 2: ~0 for a small step, -0.25 at
  a = 0.5, -1 for the period-2 bounce. In the smoke (23 modes, probe 8 pairs, THMIN 20) it reads -0.6 to -1.1: the bulk still kicks the
  top into an a ~ 1-2 response. 19.3's sign-flip share is kept but is not a bounce measure.
- Fix: the KFIX edit of 52dec4e swallowed the definitions of DIAGT, VAL_EVERY and BS into a comment (the script would not have run).

### 19.6 Run 2: with the gain at ~1 the top step itself diverges (2026-10-19; job 60014149, code 75a12a9)
All three arms that step the top reached NaN within 28-59 steps (top + Muon s3 / s4, top + SOAP s4); SOAP alone (s3) ran on.
- **The divergence is in the top step, not the bulk.** Before each blow-up the stage error rises while the bulk multiplier s is halved to
  1e-10, and the loss still grows ~10-100x per step: the top step is outside the stage-error control (only the bulk is halved).
- **Mechanism:** with the noise-based gain at 0.98-1.00 the top step is -(C / lam_k) gamma_k v_k on the raw coordinate. A mode whose
  curvature on the 32-pair sketched probe underestimates its curvature on the training data by more than 2 / C = 4 has a > 2 and grows
  geometrically. The modes used reach down to lam ~ 1.3, where even 256 exact pairs only just resolve the basis (13.3). In 19.4 the
  collapsed gain (0.02-0.2) throttled the top step, which is why that run did not diverge.
- **Before the divergence the top is controlled as designed:** top + SOAP s4 at step 30 (36 s): validation 2.28e-3, top energy on
  held-out data 1.3e-5 (SOAP alone: 2.4-3.7e-4), held-out lag-1 -0.06 (no bounce; SOAP alone -0.32 to -0.45, i.e. a ~ 0.6-0.9).
- The same lesson as 17.17-17.19 and 19.1, now for the top: C / lam inverts a measured curvature, and a mode may only be inverted where
  that measurement holds on other data. Fixes (not built): (1) admit a mode only if its curvature transfers (Rayleigh quotient on a
  second probe set at each sweep, within a margin set by 2 / C); (2) per-mode step from the measured response: each mode's realized
  a_k from consecutive coordinates (the innovation), its curvature estimate corrected toward lam_k a_k / C; (3) the top step inside the
  stage-error control as a safeguard.

### 19.7 Transfer check, response feedback, top safeguard (2026-10-19; built, two smokes at full size; corrects 19.6)
Built (`topmuon.py`): (1) a candidate mode is stepped only after its curvature is checked on a second probe set (32 pairs, own sketch;
admitted if second / probe <= TRANS = 2); (2) per-mode step corrected from its measured response (RESP); (3) the top step alone kept
inside the Taylor radius (RHOTOP, a safeguard); plus the spectrum of the whole top block's step operator on the second set, coupling
included, M2 = C Lam_s^-1/2 (V^T G_2 V) Lam_s^-1/2. Smokes on the login GPU, s4, theta >= 1, block 270, probe 32 pairs:
- **Every candidate passes the transfer check** (154 of 154; second / probe median 0.68, max 1.13), and **the top block is stable on
  independent data with its coupling: largest step size 0.91 (diagonal 0.5), none above 1.** 19.6's mechanism (probe-underestimated
  curvature of single modes) is therefore wrong as stated. More likely, run 2's divergence was the top step leaving the Taylor radius
  (its stage error rose to 0.9-1.4 while the bulk multiplier went to 1e-10, and nothing limited the top step), which RHOTOP now guards.
  In the 60-step smoke with the safeguard nothing diverged; the top multiplier stayed at 1.
- **The response feedback switches the top off** (the 19.4 failure in another form): within 20 steps 99 % of modes hit the cap (step
  cut 16x), yet the top kept bouncing (held-out lag-1 -0.6 to -1.3) and its energy rose 1e-4 -> 4e-3. The feedback reads motion driven
  by the bulk as the mode's own overshoot. Not usable as built (RESP=0 in runs).
- **The open problem is the bulk kicking the top.** The bulk step is orthogonal to the modes as the probe defines them, but on other data
  a mode's curvature vector G v_k has a component outside the probe's span, and a flat step (Muon) is large along it. Evidence: Muon
  alone leaves 2-5x SOAP's top energy (19.4); top + Muon bounces in every test; top + SOAP was quiet at step 30 in run 2 (lag-1 -0.06,
  top energy 1.3e-5, 20x below SOAP) before the then-unguarded top step diverged. SOAP's curvature-scaled step is small exactly where
  the coupling is.

### 17.23 The controlled test: SOAP with and without an exact top, same cooldown (2026-10-19; job 60015578, 4 GPUs)

All four arms: SOAP's own settings (lr 4.24e-3, b1 0.98, wd 0.01, clip 1.0, TF32), the same linear cooldown over 1,000 steps from SOAP
24k, the same data stream and validation set. Hybrid = SOAP fed the top-deflated gradient, 237/238 stored top vectors refreshed every 25
steps by Rayleigh-Ritz at the current weights, the bulk's push on the top cancelled from the residuals (`hybrid_top.py --hyb_refresh 25`).
Validation (x 1e-3) at equal steps:

| step | 24,200 | 24,400 | 24,600 | 24,800 | 24,900 | 24,950 | 25,000 |
|---|---|---|---|---|---|---|---|
| SOAP minus the top, s3 | 2.606 | 2.326 | 2.131 | 1.912 | 1.832 | 1.743 | (time limit) |
| SOAP, s3 | 2.728 | 2.386 | 2.155 | 1.931 | 1.853 | 1.765 | 1.713 |
| SOAP minus the top, s4 | 2.737 | 2.524 | 2.274 | 2.027 | 1.909 | 1.837 | (time limit) |
| SOAP, s4 | 2.733 | 2.492 | 2.291 | 2.031 | 1.929 | 1.848 | 1.806 |

- **Stable on both seeds** with the refresh (no blow-up through ~990 steps).
- **At equal steps the exact top is ~1 % ahead at the end** (24,950: -1.2 % s3, -0.6 % s4; 24,900: -1.1 / -1.0 %), up to -4.5 % early on
  s3 and none on s4. The pre-set criterion was "clearly below SOAP on both seeds, more than the ~3 % seed noise": **not met.**
- **Cost:** the hybrid did not finish 1,000 steps in 25 min (time limit at ~990 steps), against ~3 min for SOAP: ~8x per step, mostly the
  238-product refresh every 25 steps. At equal wall-clock time it is far behind.
- The oscillation probe finished for SOAP only (`$SCRATCH/ctrl_top/ring/soap_s*/ring_s*.json`); the hybrid arms hit the time limit before
  writing theirs.
- **Reading:** taking the top modes out of SOAP exactly, with everything else equal, buys ~1 % per step at ~8x the cost. The
  stabilisation of the top is real (17.22 oscillation measurements, no blow-up), but it is not where SOAP's remaining loss is.

### 19.8 Run 3: SOAP vs Muon bulk under the function-space top (2026-10-19; job 60015993, code 142466c; line stopped)
Four arms, 1,000 s each from SOAP 24k: top (noise gain, streaming sweeps of 100 steps, transfer check, top safeguard, RESP=0) with a
SOAP or a Muon bulk, seeds 3 / 4. Validation x 1e-3 at ~100 / 300 / 600 s / end; median of the second half:
| Arm | validation | 2nd half | top energy held out, 1st / 2nd half | held-out lag-1, 1st / 2nd half | modes stepped start / mid / end |
|---|---|---|---|---|---|
| top + SOAP s3 | 2.49 / 4.24 / 4.26 / NaN at step 451 | 4.35 | 1.1e-4 / 1.9e-4 | -0.98 / - | 149 / 18 / 1 |
| top + SOAP s4 | 3.38 / 4.85 / 2.92 / 2.14 | 2.33 | 2.4e-4 / 2.1e-5 | -0.96 / -0.75 | 154 / 6 / 26 |
| top + Muon s3 | 2.62 / 2.41 / 2.89 / 2.58 | 2.61 | 5.2e-4 / 3.6e-4 | -1.03 / -1.00 | 149 / 34 / 29 |
| top + Muon s4 | 2.20 / 2.41 / 3.24 / 2.90 | 2.87 | 7.3e-4 / 1.4e-3 | -0.98 / -1.01 | 154 / 32 / 13 |
- The top bounces in every arm (lag-1 ~ -1, the period-2 signature) while its block is stable on its own (19.7): the bounce is driven
  by the bulk's kicks through the imperfect deflation. No arm beats SOAP alone in this runner (2.48-2.58 on s4, 19.4).
- The streaming Rayleigh-Ritz keeps the used modes current (median residual 0.05-0.08 lam) but its converged set collapses from ~150
  to 1-34 modes after the first sweep: one power step per 100 steps does not keep a 270-block converged at the 0.1 lam criterion.
- Not continued: the user stopped the per-mode line (decision at the top of this note). Summary in PER_MODE_OPTIMIZER_FINDINGS.md 3.
