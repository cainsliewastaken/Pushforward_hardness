# The cooldown to all orders: the held rough error as the leading term of a convergent series (2026-10-20)

Status: theory only; nothing run. Replaces the "first order" statements of LIFT_OBJECTIVE 2 and 5 and RKHS_MULTILAYER 7 by the full
series. Conventions as in LIFT_OBJECTIVE: L = (1/N) ||E||^2, K = (2/N) J J^T, G = (2/N) J^T J, M_u = grad^2 <u, f>, phi = <e, f>.
Every series below is infinite; where it is truncated elsewhere in the notes the truncation is named here as such. D^m f denotes the
m-th derivative of f in theta, a symmetric m-linear map; D^m f [Delta^k, .] is its contraction with k copies of Delta.

## 1. The cooldown is an exact chain

A cooldown is gradient flow on L from the state theta_T reached by the main phase (a decaying learning rate integrates to a flow time
tau; the Euler form adds the bounce and nothing else to what follows). Along it

    d theta / dt = -(2/N) J^T E,        d E / dt = J d theta / dt = -K(theta(t)) E .                                                 (1)

The second equation is exact: the residual is propagated by the kernel along the path, and the kernel along the path is what the
chain expands. Write U(t, s) for the propagator, d U(t, s) / dt = -K(t) U(t, s), U(s, s) = I, so E(tau) = U(tau, 0) E_0. Since K(t)
is positive semidefinite at every t, ||U(t, s)|| <= 1: the cooldown never increases the residual's norm, whatever the kernel does.

## 2. The series about the frozen kernel

Let K_0 = K(theta_T) and Delta K(t) = K(theta(t)) - K_0, the kernel increment along the cooldown. Then (Dyson's expansion of U)

    E(tau) = sum_{n >= 0} (-1)^n  integral_{tau > s_1 > ... > s_n > 0}  e^{-(tau - s_1) K_0} Delta K(s_1) e^{-(s_1 - s_2) K_0} ... Delta K(s_n) e^{-s_n K_0} E_0  ds_1 ... ds_n .   (2)

The n = 0 term is e^{-tau K_0} E_0: the roughness function of the residual at the end of the main phase, the held rough error at rate
1/tau. The n-th term carries n kernel increments, each acting on the residual as drained by the frozen kernel up to that time and
propagated by the frozen kernel afterwards. Because every e^{-s K_0} is a contraction,

    || n-th term ||  <=  ( tau sup_t ||Delta K(t)|| )^n / n!  ||E_0|| ,                                                                (3)

so (2) converges absolutely for every tau, and the error of keeping the terms up to n is at most sum_{k > n} (tau ||Delta K||_inf)^k / k!
times ||E_0||. The held rough error is not an approximation to the cooldown's error; it is the leading term of a series whose terms
are bounded by (3), and the whole series is what the main phase sets through theta_T.

## 3. The kernel increment to all orders in the displacement

Along the cooldown theta(t) = theta_T + Delta(t). The Jacobian at a displaced state is its Taylor series,

    J(theta_T + Delta) = sum_{m >= 0} (1/m!) D^{m+1} f (theta_T) [Delta^m, .] ,                                                        (4)

convergent for ||Delta|| below the radius of analyticity of f at theta_T (infinite for entire activations such as GELU and softmax;
the distance to the next kink for a piecewise-linear one; set by the normalisation's variance for a layer norm). Hence

    Delta K  =  (2/N) sum_{(m, m') != (0, 0)}  (1/(m! m'!))  D^{m+1} f [Delta^m, .]  ( D^{m'+1} f [Delta^{m'}, .] )^T .                      (5)

The stage identity K(t + alpha) - K(t) = Cross + Q (THEORY 8) is (5) sorted by whether a factor is the unchanged Jacobian: Cross is the
sum of the terms with min(m, m') = 0 (the existing features paired with the new ones, to every order in the displacement), Q is the sum
with m, m' >= 1 (the new features paired with themselves, to every order). The lowest Cross term, (2/N) (J (M Delta)^T + (M Delta) J^T)
with M Delta the first-order feature change, is what LIFT_OBJECTIVE 3 and RKHS_MULTILAYER 3 wrote as "Cross"; the lowest Q term,
(2/N) (M Delta)(M Delta)^T, is what they wrote as "Q". The rest of (5) is the same two objects at higher order, and nothing else.

## 4. The leverage of a direction to all orders

For a unit output direction e, J^T e = grad phi and

    grad phi (theta_T + Delta) = sum_{m >= 0} (1/m!) D^{m+1} phi (theta_T) [Delta^m] ,       ell^2(theta_T + Delta) = (2/N) || grad phi (theta_T + Delta) ||^2 .   (6)

This is the exact statement that the lift is a state function (LIFT_OBJECTIVE 3): ell^2 is a function of the endpoint, expanded here
in the displacement from theta_T. The m = 1 term is M_e Delta; "M_e constant" in the earlier notes meant keeping m <= 1 in (6).

## 5. An inserted displacement through the cooldown: the variational series

Let the main phase end at theta_T + delta instead of theta_T. Write Delta^0(t) for the cooldown from theta_T and Delta(t; delta) for the
cooldown from theta_T + delta; their difference D(t) = Delta - Delta^0 obeys, by Taylor's expansion of grad L about the unperturbed path,

    d D / dt  =  - sum_{q >= 1} (1/q!) D^{q+1} L (theta(t)) [D^q] ,     D(0) = delta ,                                                      (7)

whose solution is a series in delta, D = sum_{q >= 1} D_q[delta^q], with

    D_1(t) = V(t, 0) delta ,     d V(t, s) / dt = - grad^2 L (theta(t)) V(t, s) ,     V(s, s) = I ,                                            (8)
    D_2(t) = - integral_0^t V(t, s) (1/2) D^3 L (theta(s)) [D_1(s), D_1(s)] ds ,   and so on through the variational hierarchy.

The exact Hessian of the loss is

    grad^2 L  =  G + (2/N) M_E ,     M_E = grad^2 <E, f> = sum_k E_k grad^2 f_k ,                                                        (9)

the Gauss-Newton term plus the residual Hessian of the residual itself. V is the time-ordered exponential of minus this along the
unperturbed cooldown. G contracts every direction in its range at the rate of its eigenvalue: that is "the cooldown returns what the
loss opposes" (LIFT_OBJECTIVE 5), and e^{-lambda t} is its frozen, first-order form. M_E is indefinite: along its negative directions
the cooldown moves AWAY from the unperturbed path, so an inserted displacement there is amplified, not returned. The survival condition
to all orders is therefore: a displacement survives the cooldown as the slowly-contracted or expanded part of V(tau, 0) delta, plus the
higher D_q, and "flat" means flat for the propagator of the full Hessian along the cooldown, not for G at theta_T.

The lift the displacement carries at the end of the cooldown is (6) evaluated at Delta^0(tau) + D(tau; delta), a double series in the
unperturbed displacement and in delta. Its first-order term in delta is (4/N) < grad phi (theta(tau)), M_e (theta(tau)) V(tau, 0) delta >,
every factor evaluated at the END of the unperturbed cooldown. The first-order survival statement of LIFT_OBJECTIVE 5 is this with V
replaced by e^{-tau G} and the end-state factors by their values at theta_T.

## 6. The gradient of the cooldown's error to all orders: the costate

The objective of the main phase is the cooldown's error as a function of its starting state,

    F(theta_T) = (1/N) || U(tau, 0) E(theta_T) ||^2 ,                                                                                    (10)

with U built from the kernel along the cooldown that starts at theta_T. Its variation under theta_T -> theta_T + d theta is exact at first
variation by Duhamel's formula for the propagator of a linear equation with a varying generator:

    d E(tau) = U(tau, 0) J d theta  -  integral_0^tau U(tau, s)  dK(s)  U(s, 0) E_0  ds ,                                                   (11)

where dK(s) is the variation of the kernel at time s, which is the first-order term of (5) at the state theta(s) applied to the
transported displacement V(s, 0) d theta. With the COSTATE lambda(s) = U(tau, s)^T E(tau), which solves d lambda / ds = K(s) lambda backward
from lambda(tau) = E(tau), and with the identity <u, dK v> = (2/N) [ (J^T v)^T M_u + (J^T u)^T M_v ] d Delta of LIFT_OBJECTIVE 3,

    grad F  =  (2/N) J^T lambda(0)   -   (2/N)^2  integral_0^tau  V(s, 0)^T [ M_{lambda(s)} J^T E(s)  +  M_{E(s)} J^T lambda(s) ]  ds .          (12)

The first term is the ERROR PART to all orders: the residual at the end of the cooldown, transported back through the whole cooldown and
pulled back by the Jacobian. The second is the LIFT PART to all orders: at every time s of the cooldown, the sensitivity of the kernel
to the displacement, tested against the costate and the residual at that time, transported back to theta_T by the adjoint of the
flow's linearisation. LIFT_OBJECTIVE (2) is (12) with U and V frozen (lambda(s) = e^{-(tau - s) K_0} E(tau), E(s) = e^{-s K_0} E_0,
V = I) and with the filter e^{-lambda tau} replaced by the resolvent gamma / (lambda + gamma); the resolvent is the exponential averaged
over cooldown lengths, and the two differ only in the shape of the filter. (12) is the Pontryagin gradient of the cooldown viewed as
a control problem in its initial state; the lift part is the integrated costate-weighted kernel sensitivity.

## 7. What the series says that the truncation did not

- **The held rough error is the leading term, with a bound, not an assumption.** By (3) the cooldown's error is within
  (e^{tau ||Delta K||_inf} - 1) ||E_0|| of the frozen prediction, and tau ||Delta K|| is a measurable number along any cooldown. Where the
  record found the frozen form accurate (LIFT_STEP 11, 12 control) it found tau ||Delta K|| small on the held part; where it found it
  wrong (LIFT_STEP 12 lift arm) the first Dyson term was the un-lift.
- **Cross and Q are all there is, to every order.** (5) contains no other object: the whole kernel increment is the Jacobian's Taylor
  series paired with itself. The chain's two names are complete.
- **What the cooldown returns is set by the full Hessian, which is indefinite.** (8)-(9): G returns, M_E can amplify. A displacement
  along a negative-curvature direction of the residual Hessian of the residual is a displacement the cooldown continues on its own.
  That is where the cooldown's own feature learning lives, and it is the one place a main-phase displacement is not merely kept but
  grown. LIFT_OBJECTIVE 5-6 read "flat" as "small for G"; the all-orders reading is "slowly contracted by V", which includes the
  negative directions of M_E.
- **The objective's gradient is a costate integral, and the lift part is a transported Cross term.** (12): the lift enters the gradient
  through the first-order kernel sensitivity at every time of the cooldown, weighted by how much of the residual is still there (E(s))
  and how much of it will still be there at the end (lambda(s)). A lift that acts only after the residual it would help has drained,
  or on a residual that drains anyway, is weighted to nothing. This is the all-orders form of "lift only the held part".
- **Where the truncations sit.** LIFT_OBJECTIVE 2: n = 0 of (2). LIFT_OBJECTIVE 3 and RKHS_MULTILAYER 3-4: m <= 1 of (4) and (6),
  the lowest term of each of Cross and Q in (5). LIFT_OBJECTIVE 5: q = 1 of (7) with V frozen to e^{-tau G}. LIFT_OBJECTIVE (2): (12) with
  U, V frozen and the resolvent filter. None of these is needed for the statements of this note; they are what a measurement
  evaluates first.
