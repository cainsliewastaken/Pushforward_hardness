# An objective that cares about lift, derived from the chain (2026-10-20)

Status: theory only. Nothing in this note has been run; the one measurement it calls for is stated in section 6 and not done.
The "first order" statements of sections 2 and 5 are the leading terms of the exact series in COOLDOWN_SERIES.md (2026-10-20), which
replaces them; the survival condition's all-orders form is the propagator of the full loss Hessian G + (2/N) M_E, not of G alone.
Conventions as in the probes: loss L = (1/N) ||E||^2, kernel K = (2/N) J J^T on the batch, G = (2/N) J^T J, gradient g = grad L =
(2/N) J^T E, leverage of a unit output direction e: ell^2(e) = e^T K e = (2/N) ||J^T e||^2, residual Hessian M_u = grad^2 <u, f> (THEORY 25),
phi = <e, f(theta)> so that J^T e = grad phi and M_e = grad^2 phi.

## 1. The question

Training is a main phase followed by a cooldown. Gradient descent on L chooses each step by the error now. The question is whether the
chain gives a different objective for the main phase, one whose gradient contains the lift, and what that objective's descent
direction is. The claim to be examined, not assumed: the right objective is the held rough error.

## 2. Where the held rough error comes from: the cooldown's first stage

Take the main phase to end at theta_T with residual E and kernel K. The cooldown is gradient flow on L of duration tau (a decaying
learning rate integrates to some tau). Its first stage in the chain, with the kernel frozen at K(theta_T), is

    dE/dt = -K E,    E(tau) = exp(-tau K) E,

so the error the cooldown leaves is the roughness function of the residual at rate 1/tau, and its energy is

    F_tau(theta) = (1/N) || exp(-tau K(theta)) E(theta) ||^2 .

The notes' Krylov form uses the resolvent filter gamma / (lambda + gamma) in place of exp(-lambda tau), with gamma ~ 1/tau:

    F_gamma(theta) = (1/N) || E_gamma ||^2,    E_gamma = gamma (K + gamma)^-1 E .                                   (1)

Either way this is the held rough error of THEORY 20(viii) evaluated at theta_T, and it is the final error to FIRST order in the
cooldown's own kernel change. That is the whole basis for taking it as the objective: not a belief about which error matters, but the
first term of the chain started at theta_T. The next term is what section 5 is about.

What the record says about the first-order claim: along SOAP's run the leverage of the held part is flat over 18,000 steps (LIFT_STEP 11),
and under exact fitting from a SOAP state it jumps once (the half-bounce displacement) and is then flat for 145 steps while the loss falls
24 % (LIFT_STEP 12, control arm). So on the fit's own path the kernel on the held part does not move, and (1) is the cooldown's error
there. The §12 lift arm is the case where it fails, treated in section 5.

## 3. The gradient of the held rough error: an error part and a lift part

F_gamma depends on theta through E (the residual: fitting) and through K (the kernel: features). Differentiate (1). With
d(K + gamma)^-1 = -(K + gamma)^-1 dK (K + gamma)^-1 and dE = J dtheta,

    dE_gamma = gamma (K + gamma)^-1 J dtheta  -  (K + gamma)^-1 dK E_gamma .

Write a = (K + gamma)^-1 E_gamma (another Krylov function of the same residual, gamma (K + gamma)^-2 E). For output vectors u, v the
kernel's change is <u, dK v> = (2/N) [ (J^T v)^T M_u + (J^T u)^T M_v ] dtheta, because d(J^T u) = M_u dtheta. Then

    grad F_gamma = (2/N) [ gamma J^T a  -  (2/N) ( M_a J^T E_gamma + M_{E_gamma} J^T a ) ] .                              (2)

The first term is the ERROR PART: the gradient of the loss with the residual filtered twice to its slow part, i.e. "fit the held
residual". The second is the LIFT PART: residual Hessians of the slow residual applied to its own parameter-space gradient, i.e. the
direction along which the kernel on the slow residual grows fastest. In the held limit, where K is small against gamma on E_gamma so
that a ~ E_gamma / gamma, and with e = E_gamma / ||E_gamma||,

    grad F_gamma  ~  (2/N) J^T E_gamma  -  (2 ||E_gamma||^2 / (N gamma)) grad ell^2(e),    grad ell^2(e) = (4/N) M_e J^T e .          (3)

So descending the held rough error is: fit the slow residual, plus ascend the leverage of the held direction, the second weighted by
the held energy per output over the cooldown rate. The lift part is the steepest ascent of ell^2(e), the Cross term of the stage
identity (THEORY 8) for the held direction, and ell^2 is a state function of theta, so this ascent integrates exactly along any path:
the lift over a window is ell^2 at the end minus ell^2 at the start (LIFT_STEP 12). Q, the second-order term along which sections 8
and 12 steered, does not appear in (2); it is the next order in the stage length and vanishes in the small-stage limit.

Gradient descent on L is (3) with the lift part deleted and the residual unfiltered. Its direction is set by the fast modes, which carry
nearly all of g (the top 238 modes hold 95 % of the gradient's energy at SOAP 24k, LIFT_STEP 12 log), and its lift on e is whatever
that path happens to produce: large per step, cancelling over the bounce, nil in net (LIFT_STEP 11).

## 4. The direction, and what it does not need

The descent direction of (3) is

    d = -(2/N) J^T E_gamma  +  (2 ||E_gamma||^2 / (N gamma)) (4/N) M_e J^T e .                                            (4)

- It is a state-function descent: a step of any length that lowers F_gamma is admissible, and F_gamma is computable on a probe batch
  by one Lanczos on K (the slow part) at the cost of 2 m Jacobian products. The Taylor radius bounds the validity of (4) as a predictor
  of the change, not the step. Leaving the radius is allowed if F_gamma is evaluated, not predicted.
- Momentum adds nothing to (4). Heavy-ball momentum is a filter that keeps the consistent part of a step sequence and discards the
  alternating part; it is a net-displacement estimator, which is why it removes the bounce's wasted lift, and it creates no lift of its
  own (LIFT_STEP 12: lift is the endpoint). A momentum on the lift part accumulates a consistent displacement along it, which is what a
  compounding lift needs, but the direction is still (4).
- Cost at scale: e and a come from one Lanczos on a probe batch every R steps (the held part changes slowly: it is held), and the lift
  part is two double-backward products on that batch per step. No stored modes, no per-parameter state beyond the step.

## 5. The second-order correction: the cooldown returns what the loss opposes

Section 12 measured the term that (1) drops. A displacement delta inserted by the main phase along a direction with loss curvature
lambda_delta (its Rayleigh quotient in G) is relaxed by the cooldown as exp(-lambda_delta t), because the cooldown is gradient flow on
L and the stage minimum along delta is where delta started. The lift M_e delta relaxes with it. During the cooldown the held direction's
leverage is ||grad phi + M_e delta exp(-lambda_delta t)||^2, and the energy it keeps is set by the integral of that over the cooldown.
So the lift survives only where lambda_delta is below the cooldown's own rate:

    survival:  lambda_delta  <  gamma  (and, for the lift to act on e before it is gone, lambda_delta  <  ell^2(e)) .                 (5)

The corrected objective is (1) with the kernel evaluated after the cooldown's reversal, and its lift part is the ascent of ell^2(e)
restricted to the flat subspace of G:

    d_2 = -(2/N) J^T E_gamma  +  (2 ||E_gamma||^2 / (N gamma)) P_{lambda < gamma} grad ell^2(e) .                              (6)

This is what sections 8 and 12 did not do. The lift direction there was the extreme eigenvector of M_e (maximal Q per unit length),
whose Rayleigh quotient in G was ~1 (LIFT_STEP 8: w^T G w = 1.06-1.09) against gamma ~ 0.2 and ell^2 ~ 0.01: an output-visible move,
returned by the exact fit at rate ~1, a hundred times faster than e is fitted. The x1.15 that survived is the part of those thirty
displacements that happened to lie below the fit's reach. The record is consistent with (5), and (5) was never the selection rule.

## 6. What survives, in the chain's terms, and what decides it

A displacement v with v^T G v < gamma changes the output by (2/N) ||J v||^2 < gamma: it is output-invisible at first order. So the lift
that survives a cooldown is the change of the Jacobian along the level set of the output map: Q with J v ~ 0. That is the chain's
description of feature learning without fitting. It is not empty in general: every continuous symmetry of the network (layer-wise
rescaling of a ReLU or linear pair; the scale directions in front of a normalisation) is a v with J v = 0 exactly along which J, and
hence the leverage of each output direction, changes; and the batch's null space, of dimension at least n - N, is output-invisible on
the batch. Whether M_e has weight there, i.e. whether the held direction's Jacobian moves under output-invisible parameter changes,
is a property of the parameterisation at that state. The chain reduces the question to one number per state,

    r(theta) = || P_{lambda < gamma} M_e J^T e || / || M_e J^T e || ,                                                       (7)

the share of the held direction's leverage ascent that lies in the flat subspace, against the gain needed for a given lift per
stage (for a 10 % lift of ell^2 per stage of length T2: || P M_e J^T e || / || J^T e ||  >  0.1 ell^2 / (T2 (4/N) ||J^T e||)). If r is
near zero the held direction cannot be lifted by any step that a cooldown does not undo, and the lift line is closed as a theorem
about this network rather than as a failed design. If r is of order one, (6) is the direction and nothing in the record has tested it.

(7) is one residual-Hessian product and one Lanczos on G from it, on a stored checkpoint. `optimizer/lift_direction.py` computes it
and the spectral measure of each part of (2); it has only been smoke-tested (4 pairs, 8 Lanczos steps, seed 4: the ascent direction
had no energy below lambda = 1 and 70 % above 10, a code check, not a measurement), and it is not run at full size by the user's
instruction to develop the theory first.

## 7. Summary of the claims and their status

| claim | status |
|---|---|
| the error a cooldown leaves is the held rough error F_gamma(theta_T), to first order in the cooldown's kernel change | chain, first stage from theta_T; the first order holds on the fit's own path (LIFT_STEP 11, 12 control) |
| grad F_gamma = error part + lift part, (2)-(3); the lift part is the steepest ascent of the held direction's leverage | derived here |
| the lift is a state function: net lift = ell^2 at the end - at the start, along any path | THEORY 12 + LIFT_STEP 12 |
| the cooldown returns displacement with curvature above its rate; the lift part must be filtered to the flat subspace, (5)-(6) | the second-order term, measured in LIFT_STEP 12, derived here |
| the surviving lift is the Jacobian's change along output-invisible moves; whether it exists is r(theta) of (7) | derived; r not measured |
| sections 8 and 12 steered along Q in an output-visible direction, which (5) says is returned | consistent with the record |

## 8. What the late stage leaves open: the stage order (2026-10-20, after the user's objection to "SOAP is at the Taylor radius")

The record's late-stage statements are about FIRST-ORDER steps under the FIRST-ORDER stage model: SOAP's bulk step has stage error
0.02-0.05 at tolerance 0.1 and a doubled first-order step breaks it (LIFT_STEP 9); no step direction lifts the held direction beyond
what fitting leaves (LIFT_STEP 8, 11, 12); removing the bounce is worth ~1 % (ROLLOUT_QUALITY 8). None of this bounds a step chosen on a
higher-order stage model. The chain's own statements go the other way: Theorem 16's radius is the length at which the linear term
alone is accurate, Cor. 34 is the order-2 criterion, and Theorems 26-28 say the chain converges for any stage length inside the
analyticity radius if the orders are kept (infinite for GELU and softmax; finite, set by the normalisation's variance, for a layer
norm). The one measurement: along the lift direction t_2 / t_1 = 2.1-2.6 (LIFT_STEP 8); along the fit direction, unmeasured.

Late in training the residual sits on slow modes, where the error removed per stage is proportional to the displacement, so the
late stage's throughput scales with the admissible displacement per stage, i.e. with the stage order kept. The method this motivates,
untried: a SECOND-ORDER FITTER, the step d chosen so that f + J d + (1/2) f''[d, d] matches the target on the batch (in place of
f + J d), solved by a few inner iterations on the slow Krylov subspace of the batch, at the cost of one forward-over-forward
product per step beyond the gradient; the guard then measures the second-order stage error rho_2 (as lift_probe's scan does) and
the step runs to t_2 instead of t_1. If the 2.1-2.6 carries over to the fit direction it halves the late stage's step count for the
same held rough error. The chain's Euler-versus-direct distinction (THEORY 11) is separate: on the slow modes the two coincide to
first order, and the gain here is from the nonlinearity of f in theta, not from the integrator.

The claim to retire: "nothing else in the late stage is available to a step rule". What is established is narrower: among
first-order steps on this network late in training, SOAP is within ~1 % of the per-stage optimum and no first-order direction
choice helps; the stage order, the cooldown's gain A (section 6 of COOLDOWN_SERIES) and the gauge (RKHS_MULTILAYER 5) are the three
late-stage levers the theory names, all untested.

## 9. Momentum in the lift: the negative-curvature feature step (2026-10-20, from the user's thought experiment)

Conventions THEORY's: L = (1/2n) ||E||^2, grad L = (1/n) J^T E, grad^2 L = (1/n) (J^T J + M_E), M_E = sum_k E_k grad^2 f_k.

1. First-order methods have no velocity along output-invisible directions. The gradient's component along a unit v is
   <E, J v> / n, which is zero whenever J v = 0 (and small whenever v lies on small eigenvalues of G). Momentum on the gradient
   changes which displacement is consistent, not which subspace is reachable: with or without it, every first-order method and every
   Gauss-Newton step (the exact kernel step, SOAP, Adam, the per-mode line) moves only through J^T J.
2. The second-order loss along a unit direction splits into an output cost and a feature term,
       L(theta + t v) = L + (t/n) <E, J v> + (t^2 / 2n) [ ||J v||^2 + <E, f''[v, v]> ] + O(t^3),
   and the feature term is negative when the new functions f''[v, .] point against the residual: "lift in the correct direction".
   MEASURED (LIFT_STEP 8, the lift quartic's c_2 in the probe's (1/N) units): along the lift direction w, ||J w||^2 / N = 0.54 / 0.53 and
   <r, f''[w, w]> / N = -0.15 / -0.09 (seeds 3 / 4). The lift direction was error-reducing through its new functions on both seeds
   and lost to its first-order output cost alone; the quartic's descending branch was absent because 0.54 > 0.15, not because the
   feature term was absent. The probe's w was the most negative eigenvector of M_e with 237 modes deflated (m_1 = -4097 / -2685):
   the right operator under the wrong constraint (w^T G w ~ 1 left).
3. The direction that minimises output cost plus feature term jointly is the most negative eigenvector of the full Hessian
   (1/n)(J^T J + M_E) (the held version: with M_{E_gamma}, the M part of the held rough error's Hessian). Its properties, from the
   theory: (a) invisible to every method built on J^T J alone; (b) not returned by the cooldown but amplified, since Proposition 29's
   linearised flow map expands along negative curvature (COOLDOWN_SERIES 5); (c) its lift on e is Q_e = ||M_e v||^2 / n, large because
   v is chosen by M_E; (d) its loss change is second order and negative, so no fitter opposes it.
4. Momentum belongs on this direction. The held residual persists, so M_{E_gamma} and its most negative direction persist across
   steps; accumulate it sign-aligned, m <- beta m + v, and step along m to the second-order radius t_2. The displacement is consistent
   (kept by Theorem 12), loss-decreasing (not opposed by the fit), and grown by the cooldown. This is the "momentum in the lift" that
   survives all three mechanisms of this note. Cost: one Hessian-vector product (double backward of the loss, or of <E_gamma, f>) per
   power iteration, warm-started, so a few per step; one extra parameter vector. Scales as momentum does; no stored modes.
5. The training picture: a main phase of interleaved FIT steps (first order or exact; they drain what the current kernel reaches) and
   FEATURE steps (negative curvature of the held rough error's Hessian, with momentum; they build what the kernel does not reach),
   then a cooldown that fits at the lifted kernel and continues the feature displacements. Neighbours in the literature: negative-
   curvature descent / saddle escape, held to be irrelevant late in training because the Hessian is nearly positive there; the chain
   reads the negative directions as the places where new functions remove error, in the subspace first-order methods cannot enter,
   selected by the held residual.
6. Not known, in order: whether the Hessian at SOAP 24k has negative directions with large ||M_e v|| (the probe's c_2 numbers say the
   feature term is there; the output cost after deflating further is the question); whether their second-order error reduction
   transfers off the batch (the probe's lift transferred at x1.11-1.34 to an independent batch; the loss change with J w ~ 0 was never
   measured); the worth of one feature step against one fit step. None of this has been run (user: develop the theory first).

CORRECTION to section 9 (2026-10-20, after the user's objection). Section 9 is not a lift direction and is not derived from the lift
objective. Minimising ||J v||^2 + <E, f''[v, v]> over directions is Newton's method with the full Hessian in place of Gauss-Newton's
J^T J, and following its negative directions is saddle-free Newton (Dauphin et al. 2014) / negative-curvature descent: the order-2 stage
model of the loss, i.e. the same object as section 8's second-order fitter. The lift of e along v is ||M_e v||^2 / n; the feature term is
v^T M_e v, the second-order change of the ERROR; a direction can have either without the other. Section 9 is therefore a second-order
error step whose displacement changes the kernel as every displacement does; its survival of the fit is because it lowers the loss,
which is the lift problem avoided, not solved. What section 9 keeps: items 1-2 (identities and the measured sign of the feature term)
and the identification with section 8. What it loses: the reading of items 3-5 as "momentum in the lift" and as a new direction.
What the theory derives about momentum in the lift (Theorem 12): a momentum carries lift exactly when it makes the stage feature
changes M_e Delta theta_s along e add up; heavy-ball momentum on the error gradient does this (it keeps the persistent part of the step),
SOAP already runs with beta_1 = 0.98, and 18,000 steps of it netted nothing on the held leverage (LIFT_STEP 11) because the persistent
part of the gradient is the slow drive, whose lift is 20x the bounce's smaller (LIFT_STEP 10). The one lift-carrying velocity beyond
that is the filtered gradient of the cooldown's gain A, equation (6) / COOLDOWN_SERIES (11), whose content is the unmeasured number r.
There is no third derived direction.
