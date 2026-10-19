# A per-mode optimizer that is stable with respect to its own movement (theory note, 2026-10-18, revision 3)

Status: **theory for discussion. No experiments, nothing built.** Swin on 2D turbulence is the target setting, but nothing below
depends on the architecture. Terms as in `paper/notes/THEORY.md` (training kernel, stage, stage identity, Taylor radius, chain, moving
frame, rotation remainder, sharpening, edge of stability). "Toward the rough end" = small eigenvalue, "toward the smooth end" = large;
positions on a continuous spectrum, not groups. a = eta lambda is a mode's step times its eigenvalue.

History: revision 2 added section 6 (momentum and the Kalman gain) after the fork's review; the fork then added the measured result under
open question 1. Revision 3 applies an independent audit (2026-10-18): it corrects the filter's prediction sign, the citations of
Theorems 17 and 55, the trust-region claim, the norm of the gap-free bound, and several overstatements. **One finding is deferred and
marked NEEDS WORK** (section 3): the one-step-ahead condition bounds each mode's own curvature, while stability is set by the top
eigenvalue of the coupled step operator after the kernel changes.

## 0. The idea

1. Every mode gets its own step size, set from its own eigenvalue so that the mode moves toward its minimum without crossing it.
2. The step size is meant to stay valid **after** the step, so that sharpening cannot carry the step to the edge of stability. Section 3
   gives a per-mode version of this condition; it is not sufficient as it stands, because the change of the kernel couples the modes
   (NEEDS WORK, section 3).
3. Toward the rough end the eigenvalue is small and the step it allows is large; the step is limited by its measured stage error along
   the step. This does not by itself bound the Jacobian change along every mode (section 3).
4. The curvature is carried forward by the change the step itself causes. The curvature is still estimated from samples (a batch,
   random output probes), but its change between steps is predicted from the known step, not re-estimated.
5. Momentum is replaced by a per-mode Kalman filter whose prediction includes the effect of its own step. In the linear one-mode model,
   with the step's effect predicted exactly and a <= 1, the step and the filter together have only real, nonnegative closed-loop roots:
   noise is averaged without sign alternation, at any gain (section 6 for the conditions).

This is separate from SOAP. SOAP's basis is the eigenbasis of the gradient's second moment, re-estimated every few steps, and its single
vectors rotate unpredictably (1 - overlap 0.74 in 10 steps; rotation correlates with 1 / gap, Spearman +0.32 to +0.39; facts note F8).
That is why it is not the basis here (the user's reason, 2026-10-18): a basis whose motion were predictable would be usable whatever the
size of its eigenvalues. A separate measured fact, which applies to any candidate basis and is open question 1: SOAP's basis does not
diagonalise the step operator (largest diagonal entry lr lambda_ii / sqrt(v) 30-147, top eigenvalue 164-509; facts note F14), so a
per-mode step set from a basis's diagonal keeps the top below its edge only if that basis contains the operator's large
eigen-directions.

The size of an eigenvalue is not an obstacle: the rule follows each eigenvalue wherever it is. That the small eigenvalues rise as
training proceeds is an **assumption** here. The stage identity's Q term is positive semidefinite at every stage (exact, THEORY section 8),
so the tail is lifted wherever the Cross term is not negative; the sign of Cross was measured on a gradient-descent reference run at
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

- Every mode carries a short-period oscillation (lag 2 strongly negative; a cycle of about 4 steps in the per-mode Kalman run). At the
  level of decile medians it is not the modes' own momentum ringing (predicted own periods 164 steps or more; no ringing seen there).
  Individual modes reach own periods of 5-16 steps (diagonal a up to 30-147 in SOAP's basis), which decile means cannot exclude.
- Its origin is not established. **Without momentum, the edge of stability is the leading candidate:** with the top a held below 2 there
  is no oscillation (|autocorrelation| <= 0.04 at every lag), and held near 3 every mode flips sign each step (F13). This is one seed, one
  run per arm, run in a reimplementation outside the training harness, and the lr differs ~190x between the arms, so lr is not
  separated from the top a. F12's no-momentum arm at the training lr (far past its edge) shows a different pattern (lag 1 ~ 0, lag 2 ~
  -0.25), not the period-2 flip.
- **With momentum the runs are below their linear edge** (F14, converged Lanczos on the full operator at the 24k checkpoints): top a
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
curvature is carried (section 5) and (iv) how noise is handled without momentum (section 6).

How this relates to Adam (the project requires new theory to cover Adam): Adam is the special case of a fixed diagonal preconditioner
P = 1 / (sqrt(v) + eps) with one global lr, so its per-direction a is set by lr and v, not by the curvature, and it runs at its own edge
(THEORY section 10.4). This rule replaces both: the step size per mode comes from the curvature. The stage identity and the bounds
below are stated for G, the plain kernel; a preconditioned version would carry the dP term of the CORRECTION to Theorem 17.

## 3. Stable with respect to its own movement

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

**NEEDS WORK: the change of the kernel couples the modes, and the per-mode condition does not control that (audit, 2026-10-18).** The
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
from the other side: with a per-layer Kronecker representation, the true top a stays near 1 only when mu is near the top eigenvalue.

## 5. Carrying the curvature by the step's own effect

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

**What momentum is for here is noise, and that is the Kalman filter's job.** Per mode, the state is the population gradient coordinate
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

**Noise injected by the step.** If the step used the raw minibatch gradient, each step would inject a n into the state:
x(t+1) = (1 - a) x(t) - a n(t), a process noise of a^2 R per step for every mode (at a = c ~ 0.8 about 0.64 R), not a stage-error term.
With the step on the estimate, the injected term is a e, the estimation error, which is what the closed-loop matrix above carries; the
residual process noise w is the coupling and curvature-change part.

**The gain** follows from the Riccati recursion for this model. With r = Q / R (process over observation noise), the steady-state gain is
K = (r + sqrt(r^2 + 4 r)) / (2 + r + sqrt(r^2 + 4 r)) (r = 1e-4: 0.00995; r = 1: 0.618). R_k is measured; Q_k has to be estimated, so the
choice of b moves to the estimate of Q, it does not disappear.

**The filter state rotates with the modes.** x_k, R_k, Q_k and K_k are per eigenvector, so they are not functions of G: inside a
cluster of nearly equal eigenvalues the filter state rotates with the vectors, which brings back the gap division that section 5 avoids
for the update. The filter state needs its own transport rule (open question 6).

**Status of these statements.** Both closed loops are exact for the linear one-mode model. Whether the oscillation measured in the
current runs is this linear ringing is not established (section 1), and the projection test that would decide it is not pursued. The
current Kalman runs update C <- C + K (g - C), which is the random-walk prediction, i.e. EMA momentum with an adaptive gain; their
per-mode gains cannot supply the missing prediction step, which is consistent with the measured independence of the oscillation from the
per-mode gain, but does not prove that the prediction step would remove it.

## 7. What the theory guarantees and what it does not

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

1. **Representation of G.** Does a per-layer Kronecker representation, with eta_k = c / lambda_k set from it, give a step operator
   whose true top a (by Lanczos on the full operator) is at or below the intended threshold? If not, which layers or cross-layer
   directions carry the rest, and how are they represented?
   **Measured (fork, 2026-10-18): no, for the per-layer Kronecker form.** SOAP checkpoints 24k seeds 3 and 4, 6k seed 3; nothing trained
   (`optimizer/kfac_topa.py`, `$SCRATCH/kx_tests/kfac_topa_s{3,4}.json`, `kfac_topa_full.log`). Per Linear / Conv2d layer, bias folded in:
   A = input second moment, S = output-cotangent second moment from 32 Gaussian output probes, modes = products of their eigenvectors;
   lambda per mode either sigma_i alpha_j (one scale per layer, trace-matched) or the measured Gauss-Newton diagonal in that basis; the
   RMSNorm gains elementwise. eta_k = c / (lambda_k + mu), c = 1, mu = delta x the true top eigenvalue of (2/N) J J^T (183-236). True top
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
   - Not checked: an exact layer block (rather than its Kronecker factorisation) as a reference; checkpoints of the Kalman runs.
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
