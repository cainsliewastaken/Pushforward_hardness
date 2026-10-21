# Depth-recursive roughness and moves on the output fibre: where a held direction can be lifted, and at what cost (2026-10-20)

Status: theory only; nothing run. Builds on RKHS_MULTILAYER (the state's RKHS, layer kernels, new functions), LIFT_OBJECTIVE (the
held rough error as the cooldown's objective) and COOLDOWN_SERIES (the cooldown as a sub-chain). Conventions THEORY's: L = (1/2n)||E||^2,
Psi = J, K = Psi Psi^T / n, phi = <e, f>, M_e = grad^2 phi. Layer l: h_l = W_l a_{l-1}, a_l = sigma(h_l); theta_{<l} the parameters below W_l,
theta_{>l} those above; B_l(x) = d f(x) / d h_l (ny x H_l). The goal is the user's: find the best way to move the state's RKHS toward new
multi-layer features on the data that the cooldown then regresses on, with the output fibre (the "error manifold") as the constraint
and the cost of every object stated.

## 1. The function-space picture, and which manifold is the error manifold

Gradient flow in theta is a Riemannian gradient flow in function space on the data: f' = -K_theta grad_f L, so the kernel is the inverse
of the metric that the parameterisation induces on functions, and ||h||_theta^2 = n h^T K_theta^{-1} h is the cost of the function h in
that metric. Regression in H_theta (the cooldown's lazy term) is the flow with this metric frozen; the held rough error is the part of
E that is expensive in it; feature learning is the change of the metric. Two manifolds in parameter space are candidates for "the
error manifold":
- the OUTPUT FIBRE f^{-1}(f(theta)), tangent space ker J, dimension P - N when P > N: on it the outputs on the data, hence E and L, are
  unchanged, and the metric (the kernel) is free to change. On a batch of N_B outputs it has dimension >= P - N_B (1.16 M on a 32-pair
  batch of the Swin, P = 3.26 M); on the whole training set, N > P and the exact fibre is empty;
- the LOSS LEVEL SET {L = const}, a hypersurface, tangent space g^perp: on it error is traded between samples at fixed loss.
The cooldown's return of a displacement is governed by neither exactly but by the linearised flow map (COOLDOWN_SERIES 5), whose
generator is (J^T J + M_E) / n. On the fibre the first term vanishes identically, so a fibre displacement v is acted on by M_E / n alone:
contracted if <E, f''[v, v]> > 0, kept if = 0, grown if < 0. This is the exact sense in which the fibre is the right manifold: it is
where "what survives the cooldown" is decided by the residual Hessian of the residual and by nothing else.

## 2. The layer-pair structure of the feature change along a held direction (derived)

Write phi = <e, f> for the unit output direction e, split e into per-sample blocks e_i, and define the BACKPROPAGATED PATTERN of e at
layer l,
    d_i^{(l)}(e) = B_l(x_i)^T e_i  in R^{H_l}     (one backward pass of e; the per-tensor blocks of J^T e are sum_i d_i a_i^T, the layer
                                                   leverage profile of RKHS_MULTILAYER 5).
Then d phi / d W_l = sum_i d_i^{(l)} a_{l-1}(x_i)^T, and differentiating once more gives the (W_l, theta_{<l}) block of M_e:
    M_e[W_l, theta_{<l}] delta  =  sum_i  d_i^{(l)} (J^{a}_i delta)^T   +   sum_i  (d d_i^{(l)} / d theta_{<l} . delta) a_{l-1}(x_i)^T ,        (1)
with J^a_i = d a_{l-1}(x_i) / d theta_{<l} the REPRESENTATION JACOBIAN of the sub-network below layer l. The first term is the
representation's change paired with the held pattern; the second is the backward signal's change through the slopes sigma'(h_m), m >= l,
which depend on theta_{<l} through h_l; it vanishes almost everywhere for piecewise-linear sigma and is a slope-curvature term for GELU.
The mirror block (W_l, theta_{>l}) is sum_i (d d_i^{(l)} / d theta_{>l} . delta) a_{l-1}(x_i)^T: the backward signal's change paired with the
existing representation. THEORY Theorem 11 is (1) evaluated along the gradient step (delta = -grad L), where the sum collapses to the
rank-<= ny core; (1) is the same structure for an arbitrary displacement.

## 3. Depth-recursive held-ness (the statement the structure gives)

The lift of e through layer l's features by a lower displacement delta (unit norm, stage length t) is, to the lowest order in Q and with
the slope term dropped,
    Q_e^{(l)}(t delta)  =  (t^2 / n) || sum_i d_i^{(l)} (J^a_i delta)^T ||_F^2  =  (t^2 / n) delta^T [ J^{aT} (D^{(l)} (x) I) J^a ] delta ,     (2)
where D^{(l)} = [ d_i^{(l)} . d_j^{(l)} ]_{ij} is the Gram matrix of the backpropagated pattern across samples. The operator in brackets is
the sub-network's tangent kernel in parameter space with the samples weighted by D^{(l)}; its top eigenvalue is the LIFT CAPACITY of
layer l for e,
    kappa_l(e) = lambda_max( J^{aT} (D^{(l)} (x) I) J^a ) ,                                                                              (3)
the leverage of the pattern d^{(l)}(e) in the representation RKHS below l, in the operator sense. Hence:

PROPOSITION (depth-recursive held-ness). Within a stage of length t, the lift of e available through layer l from the layers below is at
most (t^2 / n) kappa_l(e) (plus the slope term and the mirror block). An output direction is held at the output when sum_i a_i (x) d_i
is small at every layer, i.e. its backpropagated patterns are uncorrelated with every layer's representation on the data; it can be
LIFTED at layer l in one stage only if its pattern is not held one level down, i.e. kappa_l(e) is not small: the sub-network below l
can produce a representation change correlated with d^{(l)}(e) across the samples. Roughness is therefore recursive in depth: a direction
is DEEPLY held when its pattern is held at every depth, and shallowly held when some layer's sub-network reaches its pattern. The Cross
term (first-order lift) is weighted by the existing overlap sum_i a_i d_i^T (the spike, RKHS_MULTILAYER 4); Q is what lifts a deeply
held direction, and (2)-(3) say by how much and through which layer.
Proof. (2) is (1) squared; (3) is the Rayleigh quotient; the bound is the top eigenvalue times t^2. []

What this adds to the paper: the held rough error has a depth profile. For each layer, two numbers: the leverage the held direction
already has there (the layer profile, one backward pass) and the leverage its pattern could gain there (kappa_l, a power iteration on
the block (1), two backward passes per iteration on the batch). The single-layer network has no "below", kappa = 0, and the RKHS is
fixed: Theorem F of RKHS_MULTILAYER 7 again.

## 4. The fibre move: a new representation function with the output held fixed (construction)

The lower displacement delta_{<l} that realises (2) changes the output (J_{<l} delta_{<l} != 0) and the fit returns it. On the fibre it is
compensated: choose delta_{>=l} so that J delta = 0 on the batch, least norm,
    delta_{>=l} = - J_{>=l}^+ J_{<l} delta_{<l}      (a Krylov solve in the upper layers' kernel J_{>=l} J_{>=l}^T / n on the batch),        (4)
and v = (delta_{<l}, delta_{>=l}). In RKHS terms: add the function phi(x) = J^a(x) delta_{<l} to the representation of layer l-1 and
re-fit the layers above so that the network's function on the data is unchanged. Properties, each from the identities above:
- E and L are unchanged on the batch, so the error part of grad F_gamma (LIFT_OBJECTIVE (2)) does not act, and the change of the held
  rough error is through the kernel alone: the move is a pure lift, d F_gamma = -(2/n)^2 <a, dK E_gamma>-type term with dK = Cross + Q
  of the move;
- the cooldown's action on v is M_E v / n alone (section 1): the move is kept by the cooldown iff <E, f''[v, v]> <= 0, which is the
  sign of the second-order output change along the residual and is computable (one forward-over-forward product);
- its lift on the held direction is the full Q_e(v) = (1/n) ||M_e v||^2 to lowest order, with the layer-l part given by (2) and the
  compensation's own contribution through the mirror blocks.
The fibre move is thus a definite object: pick the layer by kappa_l(E_gamma / ||E_gamma||), take the top eigenvector of (3) as
delta_{<l}, compensate by (4), check <E, f''[v, v]> <= 0, step to the second-order radius, and the cooldown regresses on the new kernel.
Nothing in it is a stored basis or a per-parameter state; the costs are in section 6.

## 5. Generalisation: the recursion one level down decides whether the new function is a feature

A fibre move is on the fibre OF THE BATCH. On a new input x the output changes by J(x) v, which is not zero: it is the discrepancy
between the compensation fitted on the batch and the lower change's effect on x. In the RKHS reading the new representation function
phi = J^a(.) delta_{<l} is an element of the sub-network's tangent RKHS chosen to correlate with the pattern d^{(l)} on the batch, and the
compensation is a regression in the upper layers' RKHS on the batch; the off-batch output change is the generalisation error of that
regression, small when phi is a smooth function for the upper layers' kernel on the population. So the question "is the new function a
feature or batch noise" is the same roughness question one level down: the pattern d^{(l)}(e) must be learnable by the sub-network below
l (kappa_l large) AND the resulting phi must be cheap for the layers above on the population. The transfer measurement of LIFT_STEP 8
(lift carried to an independent batch at x1.11-1.34 of the x1.17-1.41 on the probe batch) is the only number on this; it was for an
uncompensated move.

## 6. Computational feasibility (per lift step, on a probe batch of N_B outputs; refreshed every R steps)

| object | cost | state |
|---|---|---|
| held direction e = E_gamma / ||E_gamma|| | Lanczos m on K: 2m Jacobian products (the existing probe: 48 steps, 12 s on an A100 for 32 pairs) | one output vector on the batch |
| backpropagated patterns d^{(l)}(e), all layers; layer leverage profile | one backward pass of e | none |
| lift capacity kappa_l(e) of a chosen layer | power iteration on block (1): two backward passes per iteration, warm-started | one parameter vector |
| compensation (4) | CG on the upper layers' kernel: a few tens of Jv / J^T products | one parameter vector |
| survival check <E, f''[v, v]> and the second-order radius | one forward-over-forward product and a short scan | none |
| the step itself | one parameter update | none |
Memory is two parameter vectors at most, no stored modes; every item is a Jacobian-type product on a small fixed batch, so the cost
is a constant number of forward/backward passes per lift step, independent of the model's size beyond that of a step. The expensive
item is the Lanczos for e, which is amortised over R steps because the held part is held. At LLM scale the probe batch is small and
the costs above are a few dozen passes on it per R steps.

## 7. What the theory can prove here, and what it cannot

- Provable from the identities: the block structure (1); the bound (2)-(3) on the lift through a layer; that a fibre move has no error
  part and is acted on by M_E alone during the cooldown; that the held rough error of the state after a fibre move changes by the lift
  alone. These are the statements that make "nudge the RKHS functions toward new multi-layer features" a theorem-bearing object.
- Not provable without an input: the size of kappa_l for the held residual of a given network (a measurement per state), the sign of
  <E, f''[v, v]> along the best move (a measurement), and the generalisation of the move (the roughness question one level down, which
  needs the population kernel or a held-out batch).
- What would close the lift question for a network: kappa_l(E_gamma) small at every layer. Then the held residual is deeply held, no
  one-stage move at any depth lifts it, and the only levers left are the ones that change the sub-networks' own kernels, i.e. the
  parameterisation. What would open it: one layer with kappa_l large and a move with <E, f''[v, v]> <= 0 that transfers to an independent
  batch. Both are the same measurement, on a stored checkpoint, with the code of lift_probe.py plus the block (1).

## 8. Relation to the earlier proposals

The lift step of LIFT_STEP 8-12 was the top eigenvector of M_e with 237 output modes deflated: the right operator, the whole-network
version of (3) without the fibre constraint, and it was returned because it changed the output (w^T G w ~ 1). The fibre move is the
same eigenproblem restricted to ker J by construction (the compensation), so the fit has nothing to return on the batch, and its
survival of the cooldown is the sign of <E, f''[v, v]>, which the lift quartic already measured negative along the uncompensated
direction (LIFT_STEP 8: <r, f''[w, w]> / N = -0.15 / -0.09). The gauge of RKHS_MULTILAYER 5 is the fibre move with delta_{<l} a rescaling
(phi proportional to the existing representation): no new function, only a norm change. The second-order fitter of LIFT_OBJECTIVE 8
is a different object (a better regression step, not a move of the RKHS).

## 9. Measurement (2026-10-20; `fiber_probe.py`; `$SCRATCH/kx_tests/fiber_probe_soap24000_s{3,4}.json`, logs `$SCRATCH/kx_tests/lift/fiber_*`)

Settings: SOAP 24k, seeds 4 and 3; probe batch B of 16 pairs (N = 1.05 M outputs), independent batch I of 16, held-out H of 128; the held
direction e = the Krylov-slow part of B's residual at gamma = 1e-3 x top (Lanczos 48); e holds 0.75 / 0.81 of the residual's energy with
leverage ell^2 = 1.06e-2 / 1.08e-2 (I's own: 1.21e-2 / 1.18e-2); <e, r> = 49.9 / 49.5. Splits after the embedding (4 tensors), after each
block (20, 36, 52) and before the head (68). Lift capacity by 10 power iterations on P M_e^2 P; compensation by 30 CG iterations on the
upper block's normal equations; scans of 12 points to t = 1 with stage error 0.1; fp32 exact products; 2-3.5 min per seed on an A100.

**Layer leverage profile of e** (share of ell^2): embedding 0.05, block 0 0.34, block 1 0.24, block 2 0.22-0.24, block 3 0.10-0.12, head 0.03,
the same on both seeds. The held direction's leverage sits in the early blocks.

**Lift capacity and the fibre move**, seed 4 / seed 3 (one move at the second-order radius; "I" = the leverage of I's own slow direction):

| below the split | kappa_s / unrestricted | compensation left ||Jv|| / ||J delta||, B / I | loss curvature v^T G v | t_2 | leverage of e after, B (predicted) / I | <e, r> | loss B / I / H |
|---|---|---|---|---|---|---|---|---|
| embedding | 0.10 / 0.05 | 0.017 / 0.020 (both) | 6.4e-3 | 0.60 / 0.45 | x1.25 (1.28) / x1.29; x1.19 (1.17) / x1.20 | 49.4 / 49.1 | +47 / +68 / +63 %; +27 / +33 / +32 % |
| + block 0 | 0.39 / 0.45 | 0.28 / 0.41 (both) | 0.07-0.08 | 0.27 / 0.10 | x1.38 (1.70) / x1.61; x1.50 (1.67) / x1.47 | 49.6 / 49.1 | +92 / +191 / +172 %; +12 / +18 / +18 % |
| + block 1 | 0.86 / 0.89 | 0.53 / 0.55; 0.54 / 0.59 | 0.13-0.17 | 0.059 / 0.062 | x3.35 (3.99) / x2.95; x3.74 (4.17) / x2.81 | 49.3 / 48.9 | +7 / +9 / +8 %; +7 / +8 / +8 % |
| + block 2 | 0.97 / 0.98 | 0.83 / 0.85; 0.91 / 0.93 | 0.25-0.39 | 0.034 / 0.025 | x3.46 (3.98) / x3.13; x3.68 (4.02) / x3.21 | 49.5 / 49.1 | +3 / +3 / +4 %; +2 / +2 / +2 % |
| all but the head | 1.00 / 1.00 | 0.89 / 0.93; 0.93 / 0.97 | 3.7e-3 / 5.2e-3 | 0.28 / 0.22 | x3.50 (3.97) / x3.15; x3.79 (4.18) / x3.32 | 49.5 / 49.1 | +1.6 / +1.8 / +2.5 %; +2.2 / +2.6 / +2.3 % |

- **The held direction is not deeply held.** Its lift capacity is large below every split (Q_e per unit step 4e3-8e4 x ell^2) and 86-89 % of it
  lies below block 2; the embedding alone carries 5-10 %. A single move lifts e's leverage x3.5-3.8 on B and x3.1-3.3 on the independent
  batch at a loss cost of 2-3 % (the last two splits), with the stage identity's first-order prediction 12-15 % above the measurement
  (the m >= 2 terms of COOLDOWN_SERIES 3). Against LIFT_STEP 8's x1.2-1.4 at 1-7 % cost, the transfer to I is the same and the lift is 2.5x.
- **The feature term is negative at every split but the first** (<r, f''[v, v]> / N = -5.7e-4 ... -5.6e-2), and at the last split the loss
  curvature along the move (2 c_2 = 2.8e-3 / 3.5e-3) is below ell^2(e) (1.06e-2 / 1.08e-2): by the survival condition of LIFT_OBJECTIVE 5 the
  cooldown drains e faster than it returns this move.
- **The compensation is exact at the embedding and fails above block 1**, as the parameter counts say it must (the layers above block 2
  have ~1 M parameters against 1.05 M outputs; the head 16 k): the moves at the last two splits are not on the fibre; their small loss
  cost comes from the solve inflating the head component 35-44x along near-null head directions, which is why their curvature is small.
  The embedding move is on the fibre on B and on I alike (1.7 % / 2.0 % of the output change left), lifts x1.2-1.3 and transfers, but its
  radius is long (0.45-0.60) and the loss cost at the radius is 27-47 %; within a 2 % loss budget it lifts x1.01. The fibre move at the
  embedding is real and cheap in lift per unit loss only at tiny steps.

**The held direction's own gradient**, u = J^T e / ||J^T e|| (the error part of grad F_gamma, LIFT_OBJECTIVE (3); first-order output change K e,
small because e is held: u^T G u = 78 / 41 x ell^2 against the gradient's ~10^4 x ell^2), one step of -t u, the theory's predictions computed
from the quartic's c_1, c_2 and from ell^2 BEFORE the step (the quadratic-model step t* = -c_1 / 2 c_2 and its loss change -c_1^2 / 4 c_2; the
drain of e at the equality rate of the paper's Prop. rates (a), d<e, E>/dt = -sqrt(N ell^2 / 2) per unit path length):

| seed | predicted t*, loss change on B | scan: best t, loss change on B / on H | leverage of e at that t | predicted <e, r> at t = 0.081 | measured |
|---|---|---|---|---|---|
| 4 | 0.042, -25.9 % | 0.043, -25.8 % / -14.4 % | x1.27 | 43.8 | 43.7 |
| 3 | 0.050, -21.3 % | 0.043, -20.9 % / -8.6 % | x1.28 | 43.3 | 43.3 |

- **Every number was predicted before the step**, to three digits for the drain and to 1 % for the loss. This is the equality case of the
  paper's rate statement: a step along J^T e lowers <e, E> at exactly the rate ||e||_K per unit path length, the fastest any step can.
- **What the 21-26 % is.** The held direction's own energy fell 9.5 / 9 points (exactly its leverage's worth); the rest is fast-mode error
  removed because this direction's curvature (0.41 / 0.22) allows a step 20x longer than the raw gradient's exact step (LIFT_STEP 8's
  line search: s = 2.1e-3 / 8.4e-4, held-out -7 % / -1.3 %). It is the per-mode idea in one direction: a greedy step whose length is set by
  the slow part's stiffness. The fair comparison is SOAP's own preconditioned step from the same state, not the raw gradient; the
  held-out gains (-14 % / -9 %) are an upper bound on what a one-direction slow step adds to a good preconditioned step.
- **Overshoot.** Past t ~ 0.05 the fast components of J u overshoot (rho_1 = 0.12 at 0.081) and the held-out loss rises (+14 % / +6 % at 0.081
  while B still falls): the step is one-dimensional and its fast leakage bounces like any Euler step.
- The first-order lift along u is the Cross term, 2 cos ||M_e u|| / ||J^T e|| per unit path (RKHS_MULTILAYER 4): x1.27 / x1.28 at t = 0.043,
  x1.8 at 0.081, x4 / x2.2 at the second-order radius 0.17 / 0.18 (predicted 5.1 / 3.4: the higher terms again).

**Reference directions, seed 4** (`fiber_probe_soap24000_s4_dir2.json`; the predictions were computed from the saved c_1, c_2 before the scans were
read, per the protocol adopted 2026-10-20): the plain gradient, predicted t* = 0.0021 and -7.3 % on B, measured 0.0019, -7.2 % on B, -6.8 % on H,
leverage of e x1.02; a random unit direction, predicted -0.1 %, measured -0.1 % / -0.2 %, x1.00. The held direction's gradient (-25.8 % /
-14.4 %) beats the gradient's best step 3.6x on B and 2.1x held-out, and the ratio is the ratio of curvatures (u^T G u / ell^2 = 78 against
8,950 for the gradient): the same first-order reachable error per direction, c_1^2 / 4 c_2, with the gradient's length set by the top modes.
Predicted, confirmed. **Seed 3** (`..._s3_dir2.json`, same protocol): the gradient, predicted t* = 0.0008 and -1.5 %, measured 0.001, -1.4 % on B,
-1.0 % on H; random, predicted -0.2 %, measured 0.0 %; the held direction's gradient -20.9 % / -8.6 % (predicted -21.3 %). On seed 3 the ratio is
15x on B and 9x held-out, with curvatures 41 against 11,900 x ell^2. Predicted, confirmed on both seeds. Nothing here compares with SOAP's own
step, which is the next measurement.

**Already in the record (found 2026-10-20 on the user's check, before any rerun).** The slow step above is STABLE_PER_MODE 13.2's "one fresh big
step" of 2026-10-18 in another parameterisation: a Krylov / polynomial step reaching lambda ~ 0.01 from SOAP 24k gave -21.6 % on its own 32-pair
batch and -10.8 % held out (-14.5 % / -12.1 % with 256 curvature pairs, 361 products), against -4.5 % / -3.5 % for the per-mode line's own
degree-20 step; its cached-step follow-up (`cachestep.py`) kept lowering the own-batch loss while the held-out loss stopped. Today's -26 % / -14 %
and -21 % / -9 % on 16 pairs are the same step with the same two-to-one own-to-held-out ratio; 13.2's reading (the rough end of a small batch
is largely that batch, 13.3) stands. What today adds to 13.2 is the prediction-first exactness (the drain of e at the equality rate, the loss
from c_1, c_2) and the lift accounting (x1.27 / x1.28 on e's leverage per step), which 13.2 did not track; what remains untested from the
objective is the twice-filtered error part J^T a (no fast leakage, LIFT_OBJECTIVE (2)), the population-level slow direction (a probe set of
>= 256 pairs, 13.2's own remedy), and, separately, the lift move of this section, which 13.2 did not have. The single-step comparison with the
raw gradient proposed as "step 1" after this measurement is retired as a duplicate of 13.2.

## 10. Test: does the surviving move compound under fitting, and does the drain follow? Definitions and predictions, written before the run (2026-10-20)

Setting: SOAP 24k, seed 4; probe batch B of 16 pairs (N = 16 x 65536 outputs), independent batch I of 16, held-out H of 128; fresh 32-pair
fit batches; fp32 exact products. All quantities are on B unless named otherwise. Script: `optimizer/lift_compound2.py`.

Definitions (each symbol is one computable object):
- r = f(theta) - Y on B, the residual; K = (2/N) J J^T; G = (2/N) J^T J; for a unit output vector e, J^T e = grad_theta <e, f>; M_e = grad_theta^2 <e, f>.
- e_0 = E_gamma / ||E_gamma|| at cycle 0, E_gamma = gamma (K + gamma)^-1 r with gamma = 1e-3 x the top eigenvalue of K (Lanczos 48 from r). e_0 is
  FIXED for the whole run. e_I: the same on I, fixed. The LEVERAGE of e_0 is ell^2 = (2/N) ||J^T e_0||^2. The HELD COMPONENT is <e_0, r>.
- MOVE (lift arm only, once per cycle): the displacement t v_hat with v_hat = (delta + y) / ||delta + y||, where delta is the unit top eigenvector
  of P M_{e_0}^2 P (P = the projector onto the parameters below the head; 8 warm-started power iterations), y is the least-squares head
  compensation, y = argmin over head parameters of ||J_head y + J delta|| (30 CG iterations on the normal equations), the sign of t is the sign
  of <M_{e_0} v_hat, J^T e_0> (continue the displacement of J^T e_0; quartic sign if that inner product is below 0.02 in cosine), and |t| = t_2,
  the second-order radius: the largest t on a 12-point scan to 0.4 at which ||f(theta + t v_hat) - f(theta) - t J v_hat - (t^2/2) f''[v_hat, v_hat]|| / ||t J v_hat + (t^2/2) f''|| <= 0.1.
  The move's PREDICTED LEVERAGE is (2/N) ||J^T e_0 + t M_{e_0} v_hat||^2 (the stage identity to first order in the feature change).
- FIT STEP (both arms, 5 per cycle): d = the 10-iteration conjugate-gradient solution of G_f d = -g on a fresh 32-pair batch (the Gauss-Newton
  step on that batch), scaled by s in {1, 1/2, ..., 1/16} so that the first-order stage error ||f(theta + s d) - f(theta) - s J d|| / ||s J d|| on 4
  of its pairs is <= 0.1.
- SLOW STEP (both arms, 1 per cycle, after the fit steps): -t u with u = J^T a / ||J^T a||, a = gamma (K + gamma)^-2 r (the error part of the held rough
  error's gradient, LIFT_OBJECTIVE (2), computed from a fresh Lanczos 48 at the current state; "twice-filtered" because its output change
  J J^T a has the spectral weight lambda gamma / (lambda + gamma)^2, which vanishes on the fast modes), with t = -c_1 / (2 c_2) from
  c_1 = 2 <r, J u> / N and c_2 = (||J u||^2 + <r, f''[u, u]>) / N (the quadratic model's minimiser), halved while the first-order stage error exceeds 0.1.
  Its PREDICTED LOSS CHANGE on B is -c_1^2 / (4 c_2); its PREDICTED CHANGE OF THE HELD COMPONENT is -t <e_0, J u>.
- RETURNED FRACTION of a move: (ell^2 after the move - ell^2 after the cycle's fit and slow steps) / (ell^2 after the move - ell^2 before it).
- Control arm: the same 5 fit steps and 1 slow step per cycle on the same batches, no move. 10 cycles per arm.

Predictions (what the theory says the numbers will be; each is falsified by the stated measurement):
P1. The fit does not return the move. The move's loss curvature along v_hat is 2 c_2 = 2.8e-3 (section 9); a 10-iteration conjugate-gradient step
    on a 32-pair batch acts on directions of curvature above ~1 (its Krylov reach) and the slow step is along J^T a, nearly orthogonal to v_hat
    (cos(v, g) = 0.00 in section 9). So the returned fraction is below 0.2 per cycle (section 12's move, curvature ~1, had 0.75-0.9), and the
    leverage of e_0 in the lift arm after k cycles is at least 0.8^k x prod_j (realized factor of move j) times the control's; with the
    realized factor 3.5 at k = 1 (predicted 4.0; the 12-15 % gap is the m >= 2 terms), the lift/control ratio exceeds 2.8 after one cycle
    and grows geometrically while the move's direction persists, cos(delta_k, delta_{k-1}) >= 0.9.
P2. The drain follows the leverage. The slow step lowers <e_0, r> by t <e_0, J u>, and <e_0, J u> scales as the leverage of e_0 to the power
    one half when u has the same alignment with J^T e_0 in both arms (the equality case of the paper's Prop. rates: along J^T e_0 the rate is
    sqrt(N ell^2 / 2) per unit path). So the slow step's drain of the held component in the lift arm is 1.9x the control's after one move
    (sqrt(3.5)) and 3.5x after two.
P3. The slow step's realised loss change on B is within 10 % of -c_1^2 / 4 c_2 and its held-out loss does not rise at the step taken
    (the once-filtered step of section 9 rose on H at t = 0.081 because its output change J J^T E_gamma carries the fast components of E_gamma;
    the twice-filtered step's output change carries lambda gamma / (lambda + gamma)^2 of each mode).
P4. Loss. Each move costs <= 2 % on B, I, H (section 9); the lift arm's held-out loss after each cycle is within that of the control's plus
    whatever extra drain P2 delivers. If P1 and P2 hold and P4 fails, the lift is on B's direction only (13.3's objection carried to the lift).
Falsification: P1 fails if the returned fraction exceeds 0.5 or the ratio does not grow; P2 fails if the drain ratio stays near 1 while the
leverage ratio grows; P3 fails if the held-out loss rises at the slow step.

### 10.1 Result (2026-10-20; `$SCRATCH/kx_tests/lift_compound2_soap24000_s4_{lift,ctrl}.json`, logs `$SCRATCH/kx_tests/lift/lc2_*`; 362 s + 325 s on an A100)

| cycle | move: leverage factor (first-order prediction) | returned fraction | leverage of e_0, lift / control (x start) | ratio | <e_0, r> lift / control | slow step's drain, lift / control (predicted at the step taken) | loss H, lift / control (start 2.97e-3) | loss B, lift / control (start 2.84e-3) |
|---|---|---|---|---|---|---|---|---|
| 0 | x3.54 (4.01) | 0.73 | 1.69 / 1.51 | 1.12 | 44.4 / 44.4 | -3.81 / -3.82 (-3.82 / -3.82) | 2.46 / 2.45e-3 | 1.99 / 1.98e-3 |
| 2 | x2.27 (2.83) | 0.73 | 2.64 / 2.10 | 1.26 | 38.0 / 38.5 | -4.28 / -4.22 (-4.28 / -4.23) | 2.74 / 2.58e-3 | 1.78 / 1.70e-3 |
| 5 | x1.57 (1.58) | 0.93 | 2.90 / 2.59 | 1.12 | 34.9 / 35.2 | -1.89 / -1.83 (-1.90 / -1.84) | 2.94 / 2.52e-3 | 1.75 / 1.50e-3 |
| 9 | x1.58 (1.58) | 0.93 | 3.41 / 2.92 | 1.17 | 32.1 / 33.0 | -1.27 / -1.36 (-1.29 / -1.37) | 3.73 / 2.47e-3 | 2.05 / 1.39e-3 |

Verdicts against section 10's predictions:
- **P1 failed.** The returned fraction is 0.73-1.11 per cycle (predicted < 0.2) and the lift / control ratio is flat at 1.12-1.26, the x1.15 of
  LIFT_STEP 12 again. The move's direction persisted (cos with the previous cycle's 1.00 except one flip at cycle 3) and its first-order
  prediction held (12-15 % high at x3.5, exact at x1.6), so the move did what the stage identity says; the five fit steps took it back.
  The flaw is in P1's derivation: it used the gradient-flow return rate exp(-lambda t) for a fitter that is a Gauss-Newton step, which
  removes the whole component of a displacement on the subspace it fits regardless of curvature. The move's output change is small in norm
  (2 c_2 = 2.8e-3) but sits on fast modes (89 % of it uncompensated), and a Gauss-Newton step on a fresh batch removes it. Corrected survival
  condition for a regression of rate gamma: the spectral measure of J v_hat in K below gamma (one Lanczos from J v_hat), not the curvature.
- **P2 failed.** The slow step's drain of <e_0, r> is the same in both arms at every cycle (-3.81 / -3.82, ..., -1.27 / -1.36); <e_0, J u> in the
  lift arm fell to 0.42 of the control's by cycle 9 while its leverage was 1.17x: the lift rotated J^T e_0 away from the slow step's direction
  rather than lengthening it along it.
- **P3 half.** Every slow step's loss change and drain matched the quadratic model at the step taken to three digits in both arms (the log's
  "predicted" column used the unhalved step; the comparison at the step taken is in the table). The held-out loss rose at every slow step of
  the lift arm after the first; the control's held-out loss fell 17 % over the run while its probe-batch loss fell 51 %.
- **P4 failed.** The lift arm's held-out loss ended 26 % above the start and 51 % above the control's.

Reading. (i) Each step's effect is predicted by the theory to the digits shown; the scheme built from the steps fails, and the failure is the
alternating structure: a lift move followed by a loss fit is a perturbation of the loss trajectory, and the fit returns it (the user's point
of 2026-10-20: a main phase driven by a different objective is a different trajectory, which this test does not probe). (ii) The slow step,
a consistent displacement along the held direction's own gradient, lifted the fixed e_0 x2.9 in the control by itself (the first-order Cross
term of a consistent drive), more than the moves netted; but both arms fit the 16-pair probe batch (B down 30-51 %, H flat or up): 13.3's
batch-specificity holds for the lift and for the twice-filtered slow step alike, so any objective built from a probe batch's slow residual
must use a population-level slow direction (>= 256 pairs, or an average over rotating batches). (iii) The alternating lift-and-fit line is
closed with this; the open design is a main phase that descends F_gamma itself (section 10.2).

### 10.2 Design for the next run (not built, not run): a main phase driven by the held rough error

Drive: SOAP fed d_t = (1 - mu) grad L + mu m_t, with m_t = beta m_{t-1} + (1 - beta) grad F_gamma(theta_t; B_t), grad F_gamma = error part + lift part
(LIFT_OBJECTIVE (2)), computed on a fresh 32-pair probe batch B_t every R = 50 steps (Lanczos 48 for E_gamma and a; two J^T products; two
residual-Hessian products), gamma = 1e-3 x the top of K. The EMA m_t is the estimator of the population-level gradient of F_gamma (its
batch-specific component averages out; 13.3, section 10.1 (ii)) and the carrier of a consistent displacement (Theorem 12). mu in {0, 0.5, 1};
beta set so that the EMA's memory (1 / (1 - beta) refreshes) is shorter than the rotation time of E_gamma along the run, measured as
cos(E_gamma(t), E_gamma(t - Delta)) on a fixed probe set. Main phase: 2,000 steps from a stable-phase SOAP checkpoint; then the identical
1,000-step loss cooldown for every arm.
Predictions: (a) F_gamma at the end of the main phase, on a fixed 256-pair probe set, is lower for mu > 0 than for mu = 0 (it is what the drive
descends); (b) the leverage of that probe set's held direction is higher for mu > 0; (c) the final loss after the cooldown: no prediction
(the cooldown from a different region ends at a different minimum; THEORY 5, 6, 14). (c) is the result. Cost: ~3x a SOAP step while the
lift part is evaluated; 3 arms x 2 seeds on one GPU node, ~30 min (an allocation; needs the user's yes with the account).

### 10.3 The drive's consistency across probe batches (2026-10-20; `fgamma_consistency.py`; `$SCRATCH/kx_tests/fgamma_consistency_soap24000_s4.json`)

Seed 4, SOAP 24k; two independent probe batches per size; Lanczos 32; gamma = 1e-3 x top. Cosine between the two batches' vectors:

| pairs | grad F_gamma | error part (2/N) gamma J^T a | lift part | filtered drive | J^T E_gamma | loss gradient | ell^2 of e (per batch) | seconds per batch |
|---|---|---|---|---|---|---|---|---|
| 16 | 0.40 | 0.34 | 0.60 | 0.31 | 0.43 | 0.94 | 1.2e-2 | 15 |
| 64 | 0.67 | 0.58 | 0.90 | 0.55 | 0.69 | 0.99 | 7.2e-3 | 50 (filter included) |
| 256 | 0.83 | 0.80 | 0.96 | - | 0.88 | 0.99 | 5.8e-3 | 70 (no filter) |

- The lift part is the population-level component of the drive (0.90 at 64 pairs, 0.96 at 256); the error part is the batch-specific one
  (0.34 at 16 pairs: the slow residual of a small batch is that batch, STABLE_PER_MODE 13.3, section 10.1). The filter removes a
  batch-dependent output change and lowers the consistency.
- The held direction's leverage falls with the probe size (1.2e-2 -> 5.8e-3): a larger probe resolves a slower held direction.
- Consequence for the drive: run the LIFT PART alone on 64-pair probes (c = 0.90; an EMA with beta = 0.9 is population-dominated within
  two refreshes), leave the slow residual's fitting to the optimizer, and do not filter. The smoke's cos_gF_prev of 0.18 then negative
  (16 pairs, full gradient, after the drive had moved theta) is consistent with this table.

### 10.4 The run (proposed 2026-10-20; not run): a main phase driven by the lift part of grad F_gamma, then the standard cooldown

Arms, seeds 3 and 4, from SOAP 24k: control (mu = 0, plain SOAP); drive with t = 0.02 and t = 0.05 per refresh (`--fgamma_every 100
--fgamma_nb 64 --fgamma_part lift --fgamma_t T --fgamma_check 1`), 2,000 main-phase steps at the constant learning rate (steps 26000), the
final state saved; then the identical cooldown for every arm (resume from the main phase's final state, decay over 1,000 steps, no
drive). Scoring: F_gamma, the slow share and the leverage of the held direction on a FIXED 256-pair probe set (the keys of 10.3) at the end
of the main phase and at the end of the cooldown; the validation loss along both stages.
Predictions, written before the run: (a) F_gamma at the end of the main phase is lower in the drive arms than in the control, by a factor
between 0.5 and 0.9 at t = 0.02 (per refresh the first-order change is -t |lift part| x c ~ -0.02 x 2.6e-3 x 0.9 relative to F_gamma ~ 2.3e-3,
i.e. ~ -2 % per refresh over 20 refreshes, against the control's own drift), more at t = 0.05 unless the check shows the step past the
direction's radius (realised / predicted dF below 0.5); (b) the 256-pair held direction's leverage is higher in the drive arms at the end of
the main phase; (c) the validation loss after the cooldown: NO PREDICTION (a different trajectory ends at a different minimum; THEORY 5, 6,
14); this is the result. Falsification of the design: (a) fails if F_gamma in the drive arms is not below the control's beyond the seed-to-
seed spread of the control (measured by the two seeds).
Cost: refresh ~30 s at 64 pairs without filter, 20 refreshes per arm (~10 min) plus 2,000 SOAP steps (~6 min) plus the cooldown (~3 min)
and scoring (~2 min): ~20 min per arm, 6 arms on 4 GPUs in two waves: one GPU node, interactive QOS, ~1 h.

**10.4, verdict before the run (smoke, 2026-10-20; `$SCRATCH/kx_tests/fg_smoke/l002,l005.jsonl`).** With the lift part alone on 64-pair probes,
the directional check at every refresh gives, for a step of 0.02 along -m_hat: F_gamma predicted -2 %, realised +11 %; probe loss +75 %
(2.9e-3 -> 5.1e-3); validation over 30 steps within noise at t = 0.02 and +6 % at t = 0.05. The lift part's output change on the fast modes
dominates the step as soon as it leaves the linear regime, and its consistency across batches (0.90) does not make it a descent
direction. The design of 10.4 is falsified by its own check and is not run. Standing after the smokes: the filtered full drive
(error part + lift part, fast output change removed), which at its first refresh lowered F_gamma 3.6 % and the probe loss 4 % at 0.02 and
over 30 steps at 16 pairs moved nothing on the rotating probe batches; its population consistency is 0.55 at 64 pairs. The harness now
scores F_gamma on a fixed probe set (`--fgamma_score_every`), so a longer login-GPU smoke of that variant (300 steps, refresh every 50,
64 pairs, control with mu = 0) can be read against a constant yardstick; prediction for it: F_gamma on the fixed set falls below the
control's by 5-15 % over 6 refreshes at t = 0.02 if the first-refresh descent persists, and does not if the drive is batch fitting.

### 10.5 The drive under the exact kernel step (built 2026-10-20; `lift_compound3.py`; predictions written before the run; NOT run)

No SOAP anywhere (the user's rule): the fitter is the exact kernel step of the stage (10-iteration CG Gauss-Newton on fresh 32-pair batches,
stage-error guard), 5 per cycle; the drive is refreshed once per cycle on a fresh 64-pair probe batch into an EMA (beta 0.7) and applied as
one nudge of T along -m_hat; scoring after the fit and after the nudge on a FIXED 64-pair set S (the same in every arm): F_gamma, slow share,
loss, the leverage of the fixed e_S and <e_S, r_S>; losses on I and H. Arms: control (fit only); the unmodified drive at T = 0.005 and 0.02;
the drive with the fast part of its output change subtracted at T = 0.02. 20 cycles = 100 exact fit steps. Timing (one full cycle of the
heaviest arm on an A100): 86 s; a drive arm ~30 min, the control ~17 min.
One full-size cycle of the subtracted arm (`$SCRATCH/kx_tests/lc3_time1.json`): check at 0.02: dF predicted -3.0 %, realised -2.6 %, probe loss
-3.2 %; the nudge on S: F_gamma x0.991, leverage of e_S x1.001, loss x0.989; the five fit steps: F_gamma on S x0.968, leverage of e_S x1.45
(the half-bounce jump of LIFT_STEP 12), loss S x0.834.
Predictions: (a) control: F_gamma on S falls 1-3 % per cycle from the fit alone; e_S's leverage jumps ~x1.45 in cycle 0 and is then flat
within 10 % (LIFT_STEP 12). (b) subtracted drive at 0.02: F_gamma on S ends 10-20 % below the control's (20 nudges of ~-0.9 % if they stay
consistent); e_S's leverage no higher than the control's (the subtraction removes the output-visible part, where the lift capacity is):
this arm is a slow-residual fitter, not a lift. (c) unmodified drive at 0.02: F_gamma on S ends below the control's by a comparable amount
if the five fit steps repair each nudge's fast error (the single-step check gave -1.7 % F_gamma, +20 % probe loss at 0.02); e_S's leverage
above the control's by up to 2 % per nudge IF the lift of the output-visible part survives the fit, else equal; loss on H above the
control's by the unrepaired part. (d) the 0.005 arm: a quarter of (c). Falsification: the design has content only if some arm ends with
BOTH lower F_gamma and higher e_S leverage than the control beyond cycle-to-cycle scatter; a lower F_gamma with equal leverage is the
error part doing what the fit does, and the F_gamma-drive line closes.

### 10.5 The drive under the exact kernel step, no SOAP (designed 2026-10-20; `lift_compound3.py`; not run)

The user's rule for theory tests (no SOAP as the fitter) applies; the harness runs of 10.4 are superseded. Cycles from SOAP 24k, seed 4:
five exact kernel steps (10-iteration CG Gauss-Newton on fresh 32-pair batches, stage-error guard), then in the drive arms a refresh of
grad F_gamma on a fresh 64-pair probe batch into the EMA m (beta 0.7), the directional check at 0.02, and one nudge theta <- theta - T m / |m|.
Scoring on one fixed 64-pair set (the same in every arm) after the fit steps and after the nudge: F_gamma, the slow share, the loss, the
leverage of the fixed direction e_S, <e_S, r>; the losses on I (16) and H (128). Arms: control (fit only); the unmodified drive at T = 0.005
and 0.02; the drive with its fast output change subtracted (d' = d - (2/N) J^T K^+ P_{>gamma} J d) at T = 0.02. 20 cycles; 86 s per cycle for
the heaviest arm on an empty A100 (one full-size cycle run as the timing check).
What the timing cycle measured (one cycle, the subtracted drive): the five fit steps take the fixed set's F_gamma x0.977 and its loss x0.84,
and raise the leverage of e_S x1.45 (the fit's own consistent displacement, as in 10.1); the nudge of 0.02 takes F_gamma x0.991 and the loss
x0.989; the check on the probe batch gave -2.6 % (predicted -3.0 %) with the probe loss -3.2 %.
Predictions for 20 cycles, written before the run. (a) If the nudges' effect on F_gamma accumulates, the subtracted-drive arm ends with
F_gamma on the fixed set at 0.991^20 ~ 0.83 of the control's; if the fit steps return it as they returned the moves of 10.1, the ratio is
0.95-1.0. The test distinguishes the two at a ratio of 0.9. (b) The unmodified drive at 0.02: the check will show the probe loss rising
(+20 % at 0.02 in the 16-pair smoke; the amount at 64 pairs is part of the measurement); by 10.1 the fit steps return its fast part, and
the question the user asked, whether a small nudge with exact fitting in between accumulates lift that the subtraction would have
removed, is answered by this arm against the subtracted one: the same ratio at the end, or a different one. At 0.005 the expectation is
one quarter of the 0.02 effect. (c) The leverage of e_S rises in every arm from the fit's own displacement (x1.45 per cycle initially);
the drive arms' excess over the control is the lift the drive adds and keeps.
Cost: 4 arms x ~30 min: ~2 h sequential on a login GPU, or one GPU node (4 GPUs, one arm each) for ~40 min.

**10.5, addendum (2026-10-20, before the arms finished): two momenta.** The one-EMA drive (beta 0.7 on the whole gradient) left the fixed
direction's leverage at a steady x2 over the control through cycle 5 (3.4, 3.0, 3.1, 3.9, 3.1 against 1.5) with cos(grad F_gamma, previous)
0.13 along the run: by Theorem 12 the survivors of successive nudges are not aligned and the sum inside the square does not build. Added
arms (queued after the running ones, same fitter, same T = 0.02, unmodified drive): (e) two EMAs, beta_err = 0.5 on the error part and
beta_lift = 0.95 on the lift part, nudge along -(m_err + m_lift); (f) one EMA with beta = 0.95 on the whole gradient (memory length alone).
Logged: cos(m_k, m_{k-1}) for each momentum and cos(m_lift, the current lift part).
Prediction: with cos(m_lift,k, m_lift,k-1) >= 0.95, the fixed direction's leverage in (e) rises above the x2 plateau and keeps rising with the
cycle count (the aligned case of Theorem 12), visibly by cycle 20, if the survivors of aligned nudges are themselves aligned; if it stays
at x2 the survival is batch-specific (each nudge's survivor is removed on the next batch regardless of alignment) and the ceiling is the
batch (13.3). Arm (f) separates memory length from separation: if (f) matches (e), the separation is not what matters; if (f) lags
(the error part's long memory tracks a residual the drive is draining), the separation is. Risk logged as cos(m_lift, current lift part):
if it falls along the run the lift direction rotates faster than the memory.

### 10.6 The floor's second-order lift capacity at 24k, with the constraint curvature (predictions written before the run; `floor_capacity.py`)

Setting (the mathematics of 2026-10-20's reset): near a low-loss state the weight space splits into WALLS (the row space of P_{>gamma} J, the
parameter images of the fast output modes, large loss curvature) and the FLOOR (its orthogonal complement, Pi = I - (2/N) J^T K^+ P_{>gamma} J,
plus ker J), with gamma the cooldown's rate. Gradient descent at the edge of stability bounces across the walls (fitting) and drifts along
the floor in the direction that reduces sharpness (Damian, Nichani, Lee 2022; Arora, Li, Panigrahi 2022; our LIFT_STEP 11: the top of K
280 -> 195 at constant lr with the held leverage flat). The user's program is the floor drift with a different objective: the error the
cooldown leaves. Its first-order direction is -Pi grad F_gamma, the subtracted drive at gamma (the threshold is the cooldown's rate by
definition, not a tuning); its all-orders form is COOLDOWN_SERIES (13). The first-order KKT condition for the held leverage on the floor is
Pi grad ell^2(e) = 0; measured near zero at 24k by the cut's removal of the lift. The second-order content is the Lagrangian Hessian on
the floor, H_L = (4/N)(M_e^2 + grad^3 phi[., ., J^T e]) - M_{P lambda}, lambda = (2/N) K^+ P J grad ell^2 the multipliers, and the FLOOR CAPACITY is
kappa_floor = lambda_max(Pi H_L Pi): the lift per unit squared step available to a feasible second-order move.
Predictions: (a) kappa_floor / lambda_max((4/N) M_e^2) < 0.1 at 24k (the fibre probe's compensable move lifted x1.2 at the embedding and the
cut at gamma removed the lift; the floor carries little of M_e's weight); (b) the constraint curvature term along the floor's top direction
is of the same order as the M_e^2 term (both second order in the step; no reason for either to dominate) and the third-derivative term is
smaller by the ratio ||J^T e|| ||grad^3 phi|| / ||M_e||^2; (c) a step of 0.05 along the floor's top direction changes ell^2(e) on B by at most
x1.05 and the loss on B by less than 2 % (floor: no fast output change), and transfers to I's slow direction at the same order; (d) the
first-order KKT residual ||Pi grad ell^2|| / ||grad ell^2|| is below 0.3. Falsification: a kappa_floor above 0.3 of the unconstrained value with
a realised lift above x1.2 at 0.05 means the floor carries usable second-order lift that the first-order drive did not point at, and the
second-order floor direction is the drive to use.

### 10.5, results of the 20-cycle arms at 24k on the login GPU (2026-10-20; `$SCRATCH/kx_tests/lift_compound3_soap24000_s4_{ctrl,t0.02,t0.02_filt,t0.005}.json`)

Each cycle = 5 exact fit steps (+ 1 nudge in the drive arms); scored on the fixed 64-pair set S; ratios are arm / control at the same cycle.

| cycle | arm | F_gamma on S | <e_S, r> | leverage of e_S | loss on H | per-nudge on S: F_gamma, leverage, loss | check on the probe batch: dF predicted / realised, probe loss |
|---|---|---|---|---|---|---|---|
| 4 | unmodified 0.02 | 0.982 | 0.965 | 2.44 | 1.19 | x0.998, x2.29, x1.20 | -1.8 % / -1.2 %, +19 % |
| 9 | unmodified 0.02 | 0.975 | 0.960 | 1.84 | 1.31 | x1.000, x1.66, x1.35 | -2.0 % / -1.4 %, +33 % |
| 14 | unmodified 0.02 | 0.972 | 0.959 | 1.58 | 1.26 | x1.001, x1.60, x1.30 | -1.9 % / -1.4 %, +29 % |
| 19 | unmodified 0.02 | 0.971 | 0.961 | 1.30 | 1.59 | x1.002, x1.19, x1.67 | -2.1 % / -1.3 %, +63 % |
| 4 | floor (subtracted at gamma) 0.02 | 0.979 | 0.969 | 1.07 | 0.980 | x0.996, x1.011, x0.999 | -1.5 % / -1.3 %, -1.4 % |
| 9 | floor 0.02 | 0.971 | 0.962 | 1.10 | 0.973 | x0.998, x0.996, x1.001 | -1.8 % / -1.6 %, -1.6 % |
| 14 | floor 0.02 | 0.967 | 0.963 | 1.09 | 0.973 | x1.000, x1.001, x1.005 | -1.8 % / -1.5 %, -1.5 % |
| 4 | unmodified 0.005 | 0.993 | 0.991 | 1.23 | 1.00 | x0.998, x1.22, x1.01 | -1.9 % / -1.4 %, +15 % |
Control at cycle 19 (x start): F_gamma 0.915, <e_S, r> 0.907, leverage 1.64, loss H 0.773.

- **The unmodified drive is not at a steady state.** Its per-nudge loss cost rises from 19 % to 63 % over 20 nudges, the held-out loss ends 59 %
  above the control's, and its leverage advantage decays from x2.4 to x1.3: the fit stops repairing the fast error as the state degrades.
  Prediction (c) fails on the loss and on accumulation; its F_gamma is 2.9 % below the control's.
- **The floor drive (subtracted at gamma) is small, free and consistent**: F_gamma 3.3 % below the control's, the held component 3.7 points lower,
  the loss 2.7 % lower, the leverage within the control's scatter (+9 %), at every cycle. Prediction (b) had the sign right and the size
  three times too large: the per-nudge effect on S (-0.4 %) is a quarter of the effect on the nudge's own probe batch (-1.5 %), the
  batch-specificity of the error part at 64 pairs (10.3: consistency 0.58).
- **The quarter nudge** gives a quarter of the leverage advantage at no loss cost (prediction (d)).
- Reading (the mathematics of the 2026-10-20 reset): at 24k the first-order KKT residual of the held leverage on the floor is small, so the
  floor drive, the principled direction, is weak there, and the wall-climbing drive buys a transient lift at a loss cost the fit cannot
  keep repairing. Whether the floor is wider at an earlier state is the 18k / 12k test (queued); whether momentum changes the unmodified
  drive's decay is the node run.

**10.6, result (2026-10-20; `$SCRATCH/kx_tests/floor_capacity_soap24000_s4.json`; 16 pairs, Lanczos 32 for the projector, 12 for the floor eigenproblem, 352 s).**

| quantity | predicted | measured |
|---|---|---|
| first-order KKT residual ||Pi grad ell^2|| / ||grad ell^2|| | < 0.3 | 0.223 |
| kappa_floor / lambda_max((4/N) M_e^2) | < 0.1 | 17.9 / 1516 = 0.012 (no-curvature value 18.8; Ritz residuals 1e-7) |
| terms along v*: M_e^2 / third derivative / constraint curvature | comparable | +14.4 / -0.008 / -0.017 (|lambda| = 1.5e-4) |
| step 0.02 along +-v*: ell^2(e) on B; loss B; loss H | - | x1.23, x1.29; x1.001, x1.009; x1.002, x1.009 |
| step 0.05: ell^2(e) on B; I's slow direction; loss B; loss H | <= x1.05; -; < 2 % | x2.46, x2.65; x1.33, x1.44; x1.020, x1.039; x1.024, x1.041 |
| step 0.1: ell^2(e) on B; I; loss B | - | x6.05, x6.62; x2.20, x2.54; x1.10, x1.14 |
| fast share of J v* | ~0 | 0.574 (the Lanczos-truncated projector) |
| cos(v*, grad ell^2) | - | -0.06 |

- (a) and (d) held; (b) failed (the multipliers are tiny, so the curvature terms are negligible and the floor's second-order problem is
  Pi M_e^2 Pi to 2 %); (c) failed in the direction that matters, and the failure is mine: I predicted the ratio and not the number it
  implies. kappa_floor = 17.9 is Q_e = 662 x ell^2 per unit squared step, i.e. x1.26 at 0.02 and x2.66 at 0.05 (the second-order prediction,
  exact to 5 %), at a loss cost of 0.1-0.9 % and 2-4 %, transferring to the independent batch at x1.04-1.08 and x1.33-1.44.
- **The floor's second-order direction is nearly orthogonal to the first-order drive** (cos -0.06): the floor drive of 10.5 followed grad F_gamma
  projected, whose floor component the KKT condition makes small (residual 0.22), and missed the second-order term, which is large.
- **Against the wall drive**: the same lift (x2.5 per nudge at 0.05) for a tenth of the loss cost (2-4 % against 13-20 % at 0.02, which is
  itself x1.8-3.3), with transfer. Whether the fit returns it is the open question: 57 % of v*'s output change is still on fast modes, so
  the projector must be tightened (the K^+ P J solve at 64 Lanczos steps, or applied twice) and the return fraction measured under the
  exact fit steps (lift_compound4.py, next). Prediction for that test, written here: with the projector tightened to a fast share below
  0.2, the return fraction of a 0.05 nudge along v* under 5 exact fit steps is below 0.5 (the wall drive's was 0.75-0.9), the lift of the
  fixed e_S per cycle is x1.3-1.4 (the transfer figure), and it accumulates across cycles if cos(v*_k, v*_{k-1}) stays above 0.9.

### 10.5, the node run (2026-10-20, job 60062752, m5326, 1 node, cancelled at cycle 48 of 120 once the answer was fixed; `$SCRATCH/kx_tests/lc3node/*.json`)

Control, one-EMA drive (beta 0.7), two-EMA drive (beta_err 0.5, beta_lift 0.95), one-EMA drive (beta 0.95); T = 0.02, unmodified first-order drive;
5 exact fit steps per cycle; 100 drive cycles + 20 cooldown cycles planned. Arm / control at equal cycles on the fixed set S:

| cycle | arm | F_gamma | leverage of e_S | <e_S, r> | loss H | per-nudge lift of e_S | cos(m_k, m_{k-1}) (lift momentum for the two-EMA arm) |
|---|---|---|---|---|---|---|---|
| 9 | one EMA 0.7 / two EMAs / one EMA 0.95 | 0.975 / 0.984 / 1.000 | 1.86 / 3.91 / 3.16 | 0.960 / 0.962 / 0.947 | 1.28 / 1.35 / 1.23 | x1.69 / x3.26 / x2.60 | 0.77 / 1.00 / 1.00 |
| 19 | " | 0.970 / 0.972 / 0.999 | 1.39 / 1.91 / 2.45 | 0.961 / 0.965 / 0.927 | 1.54 / 1.28 / 1.53 | x1.27 / x1.70 / x1.98 | 0.72 / 1.00 / 0.99 |
| 29 | " | 0.964 / 0.969 / 0.983 | 1.20 / 1.23 / 1.50 | 0.957 / 0.963 / 0.924 | 1.22 / 1.15 / 1.70 | x1.07 / x1.11 / x1.25 | 0.65 / 0.99 / 0.98 |
| 39 | " | 0.969 / 0.967 / 0.970 | 1.00 / 0.97 / 1.04 | 0.955 / 0.963 / 0.929 | 1.22 / 1.09 / 1.64 | x0.96 / x0.90 / x0.90 | 0.68 / 0.99 / 0.98 |
| 47 | " | 0.968 / 0.967 / 0.968 | 1.10 / 0.99 / 1.28 | 0.952 / 0.961 / 0.927 | 1.16 / 1.07 / 1.62 | x1.00 / x0.90 / x1.11 | 0.69 / 0.99 / 0.98 |

- Momentum in the lift, with the nudges aligned at cosine 0.99 cycle after cycle, accumulates nothing: every variant's leverage advantage
  decays to the control's by cycle 40, and the nudge itself stops lifting (x0.9-1.1 per nudge at cycle 47, from x1.7-3.3 at cycle 9) as the
  state moves. F_gamma ends 3 % below the control's in every arm (the error part's slow fit), the loss 7-62 % above. The addendum's prediction
  (the aligned case of Theorem 12 builds) fails: the survivors of aligned nudges are not aligned, because what survives is batch-specific
  and the fit removes it on the next batches regardless of alignment (13.3). The first-order drive is closed in its one-EMA, two-EMA and
  long-memory forms. Cancelled at cycle 48 to stop spending the node on a fixed answer.

### 10.6, the return test on the node (2026-10-20, job 60065945, m5326, 1 node, 4 arms, 15 min; `lift_compound4.py`; `$SCRATCH/kx_tests/lc4node/{ctrl24,v24,ctrl18,v18}.json`)

Per cycle 5 exact fit steps (CG-10 Gauss-Newton, 32 fresh pairs each, stage guard rho <= 0.1), then on the drive arm the floor's
second-order direction v* (top Ritz vector of Pi (4/N) M_e^2 Pi on a fresh 16-pair probe, 48-step Lanczos in Pi, warm-started, two more
projector passes, sign continued) nudged by T = 0.05; 10 drive cycles, 3 cooldown cycles (fit only); scoring on the fixed 64-pair set S.
The projector tightened as planned: the fast share of J v* is 0.02-0.12 (was 0.57 in 10.6). Drive arm / control at equal cycles:

| state | cycle | F_gamma | leverage of e_S | <e_S, r> | loss S | loss H | per-nudge lift of e_S on S | returned fraction | cos(v*_k, v*_{k-1}) |
|---|---|---|---|---|---|---|---|---|---|
| 24k | 4 | 1.053 | 1.75 | 0.995 | 1.092 | 1.096 | x1.51 | 0.45 | 0.34 |
| 24k | 9 (last drive) | 1.106 | 3.28 | 0.986 | 1.147 | 1.158 | x1.25 | 0.52 | 0.57 |
| 24k | 12 (after cooldown) | 1.043 | 1.71 | 0.996 | 1.052 | 1.055 | - | - | - |
| 18k | 4 | 1.047 | 1.71 | 0.997 | 1.084 | 1.089 | x1.42 | 0.98 | 0.33 |
| 18k | 9 (last drive) | 1.094 | 2.62 | 0.993 | 1.140 | 1.138 | x1.24 | 0.80 | 0.50 |
| 18k | 12 (after cooldown) | 1.035 | 1.79 | 0.997 | 1.044 | 1.042 | - | - | - |

Absolute, x start, 24k: control loss H 0.831 -> 0.774 and F_gamma 0.977 -> 0.926 over 13 cycles, leverage of e_S 1.45-1.67 throughout;
drive arm loss H 0.858 -> 0.905 over the 10 drive cycles (rising), F_gamma 0.990 -> 1.031 (rising), leverage of e_S 1.16 -> 4.80; in the
3 cooldown cycles loss H 0.905 -> 0.816, F_gamma 1.031 -> 0.966 (decrements 0.032, 0.019, 0.014), leverage 4.80 -> 2.70 (x0.8 per fit-only cycle).
- Predictions scored. Returned fraction below 0.5: FAILED (0.36-0.98, median 0.6). Lift of e_S per cycle x1.3-1.4: held early (x1.4-1.6),
  decaying to x1.25 by cycle 9. Accumulation only if cos(v*_k, v*_{k-1}) > 0.9: WRONG CONDITION; cos is 0.2-0.6 and the leverage
  accumulates anyway (x3.3 the control's at cycle 9), because Theorem 12 makes the lift a state function of the net displacement and the
  surviving halves of the nudges add whatever their mutual angle.
- The nudge's cost is held error by construction. The nudge's output change t J v* has fast share 0.02, so its energy t^2 ||J v*||^2 / N lands
  on the slow modes: on S it raises the loss and F_gamma by the same absolute amount (loss x1.03-1.07, F_gamma x1.01-1.04 per nudge, the
  ratio of the two being the slow share 0.8). Gram-Schmidt against the fit's subspace makes the nudge's error invisible to the fit, which is
  the same statement as: it adds error the fit cannot remove at its rate. The fit's 5 steps recover part of it; the net drift is +0.5 % of
  the loss and +0.4 points of F_gamma per cycle.
- The cooldown converts. With the leverage stock x3 the control's, the drive arm's F_gamma fell 0.065 in 3 fit-only cycles against the
  control's 0.006, ten times the control's rate, while the stock decayed x0.8 per cycle. The decrements fall geometrically (ratio ~0.7);
  their sum, 0.032 / 0.3 ~ 0.11, equals the 0.105 deficit the drive built. At this budget the drive is break-even at best: the held error
  it adds is the held error the lift later removes, within the measurement. Not an identity; a number at 24k and 18k.
- Verdict. The direction is right (lift accumulates through the fit, transfers, costs no fast error); the amount per cycle is wrong: 0.05
  per cycle adds held error faster than the fit removes it, so the loss rises during the drive and the cooldown only pays the debt back.

### 10.7 The loss-budgeted floor drive (designed 2026-10-20; `lift_compound4.py` with EPS > 0; predictions written before any run; NOT run)

The user's requirement: the loss stays low or decreasing during the drive; lift is taken only as much as the loss allows; the direction
estimate keeps being updated when the nudge is small or zero. In the objects of this note:
- BUDGET. Cycle k's fit steps take the loss on S from L_{k-1} (end of cycle k-1) to L_k^fit; the fit's progress is Delta_k = L_{k-1} - L_k^fit.
  The nudge may spend at most eps Delta_k of it, 0 < eps < 1. Then L_k = L_k^fit + c_k <= L_{k-1} - (1 - eps) Delta_k < L_{k-1}: the loss on S is
  non-increasing every cycle by construction, up to the error of the cost model below. When the fit makes no progress (Delta_k <= 0) the nudge is
  zero. When the fit only recovers the previous nudge (Delta_k ~ c_{k-1}) the budget shrinks geometrically: the gate is self-limiting.
- COST MODEL (exact on S to second order in t, the loss being quadratic in the output change): along the unit floor direction v with step t,
  c(t) = t (2/N_S) <r_S, J_S v> + t^2 (1/N_S) ||J_S v||^2, one Jacobian-vector product on S. The step is the larger root of c(t) = eps Delta_k,
  clipped to [0, T]: t_k = min(T, (-b + sqrt(b^2 + 4 a eps Delta_k)) / (2 a)), a = ||J_S v||^2 / N_S, b = (2/N_S) <r_S, J_S v>.
- DIRECTION. v* as in 10.6, warm-started from the previous cycle's v* with ML power steps on Pi (4/N) M_e^2 Pi every cycle, whether or not
  t_k > 0. This is the "momentum for the lift" of the user's description: a running estimate of the direction, not a momentum on the step
  (no EMA of displacements; 10.5 closed those).
- One parameter, eps; T remains the cap. Control: eps = 0 with LIFT = 0 (fit only).
Predictions (from 10.6's numbers at 24k: the control's Delta_k is 0.3-1.5 % of the loss per cycle, the nudge's cost at 0.05 is 3-7 %, the
cost quadratic in t, the lift ratio (1 + 4.1 t)^2 per nudge, the returned fraction ~0.6, the stock's decay x0.8 per fit-only cycle):
(a) with eps = 0.5, t_k = 0.009-0.016, one third to one sixth of the cap; (b) the loss on S is non-increasing every drive cycle (the cost
model's error is below 3 %: 10.6's predicted and realised probe lifts agree to 3 %) and the loss on H ends within 1 % of the control's;
(c) the per-nudge lift of e_S is x1.07-1.13 and the leverage of e_S at cycle 9 is x1.3-1.6 the control's (ungated: x3.3); (d) F_gamma
tracks the control within 1.5 points during the drive and, after 3 cooldown cycles, ends 0-2 % below the control's (the x1.3-1.6 stock
converting at 1.5-2 times the control's rate for 3 cycles). Falsification: (b) fails if the loss on S rises in any drive cycle by more than
the cost model's error; (d) fails in the useful direction if F_gamma ends more than 3 % below the control's after cooldown, and in the
useless direction if it ends above the control's. The written expectation is small and free, like the first-order floor drive of 10.5
(F_gamma -3.3 %, loss -2.7 %): the budget caps the stock, and 10.6 says the stock is what the cooldown converts.

### 10.8 Gradient descent on the loss with lift steps, then a decay, against gradient descent alone (designed 2026-10-20; `lift_sgd.py`, `launch_lsgd_node.sh`; predictions written before the run)

Why: 10.6's test was 65 exact fit steps (2080 pairs; the SOAP run saw 3.07 million). The net effect of lift is an integral over the
cooldown of the extra removal rate, Theorem 19's exp(-integral lambda dt), paid for by held error added up front; 65 steps cannot measure its
sign. The user's question is whether lift steps plus a cooldown beat training on the loss alone, at training length, with the plain
fitter. SOAP is not part of this test.
Setting: the SOAP 18k state of seed 4 (its run: batch 128, lr 4.24e-3 held throughout, no decay); from it, plain SGD on fresh 128-pair
batches, no momentum, no weight decay, lr 5e-3 (the top of K at 18k is 222, the edge of stability 2/222 = 9e-3; 60 steps at 5e-3 on the login
GPU: loss H x0.913, no instability) held for 4800 steps, then linear to 0 over 1200 (the decay = the cooldown; integrated lr of the decay
A = 3.0). LIFT STEP every KL steps during the held phase: a fresh 16-pair probe batch, its held direction e, the floor direction v* as in
10.6 (fast share of J v* ~0.02-0.1), the SIGN chosen so that the first-order loss change t (2/N) <r, J v*> is negative (10.6's lift is 662
ell^2 per unit squared step, second order and even in the sign; 10.6 continued the sign and so paid the linear loss term with a random
sign), the weights displaced by T v*. Scoring on one fixed 64-pair set S in every arm: every 25 steps the leverage of the fixed e_S and
<e_S, r> (one J^T product), every 100 steps F_gamma and the slow share; the held-out loss on H (256 pairs) every 500 steps and at the end.
Arms: control; T 0.05 every 100 (48 lift steps); T 0.05 every 500 (9); T 0.02 every 100. The result is the end-of-decay loss on H.
Predictions:
(1) The leverage stock persists under SGD: the lift sits below gamma ~ 0.2 where SGD at 5e-3 removes at most 0.1 % per step, so one lift
    step's leverage decays with a lifetime of order 1000 steps (10.6's exact fitter: x0.8 per 5 steps). In the 0.05-every-100 arm the leverage
    of e_S measured just before each lift step grows across lift steps and is above twice the control's by step 2000.
(2) The drive arm's loss on S during the held phase is above the control's by 3-10 %: the error each lift step adds is on the slow modes.
    The sign choice cuts each lift step's added loss by between a third and all of it (measured: b T against a T^2 at each lift step; 10.6
    had a T^2 = 3-5 % of the loss at T = 0.05).
(3) The end: the decay removes held error as exp(-lambda A); a leverage ratio of 2 on the held direction doubles its lambda; if that lambda is
    near gamma ~ 0.2 the drive arm's held error ends a factor exp(-0.2 x 3) ~ 0.55 below the control's relative to an added-error ratio of
    1.05-1.10: held error -40 %, loss on H a few % below the control in the 0.05-every-100 arm; the 0.02 arm less; the every-500 arm much less.
    Least certain: it assumes the held direction's lambda is near gamma; if it is well below, neither arm removes it in this decay and the
    result is a wash (the 100-step F_gamma scores show which).
(4) Failure reads: the leverage before each lift step not growing (the stock does not persist under SGD; (1) wrong); every drive arm's
    end-of-decay loss on H at or above the control's ((3) wrong: no conversion at this A); a divergence (loss S > 10 x start stops the arm).
Cost: an SGD step ~0.1 s at TF32 (the probe and scores stay fp32), a lift step ~1000 passes on 16 pairs; the every-100 arms are the slowest.
Run as approved (2026-10-20, m5326, 1 node, 4 GPUs, interactive, 1 h): NSTEP = 3000, NHOLD = 2400 (decay 600 steps, A = 1.5), so the
every-100 arms take 24 lift steps and the every-500 arm 4; prediction (3) scales to exp(-0.2 x 1.5) ~ 0.74: held error -25 % in the
0.05-every-100 arm, the loss on H 1-3 % below the control. Login timing on a shared GPU: one real-size lift step at 18k ~100 s, lift on
the probe x2.2 (predicted x2.35), cost 4.0 % of the probe loss, of which the sign term was 8 % of the quadratic term (prediction (2)'s
"a third to all" already doubtful); on S after it: leverage of e_S x1.345, F_gamma x1.015.
Result (2026-10-20, job 60067871; the first 10 min lost to a data-stream fault, fixed in `lift_sgd.py` as the SOAP script's chunk
buffer; relaunched in the same allocation; cancelled by the user at step 600 of the every-100 arms once (1) had failed;
`$SCRATCH/kx_tests/lsgd_node/*.json`):
- (1) FAILED. The leverage of e_S jumps to x1.6-1.7 the control's at each 0.05 lift step and is back to x1.0 within 25-100 SGD steps
  (0.05 every 100: x1.58 at step 100 -> x1.00 at step 200, x1.43 at 300 -> x1.11 at 400, x1.68 at 500 -> x1.06 at 600; 0.05 every 500:
  x0.91-0.96 for the 400 steps after its first lift step, x1.00 after the second; 0.02 every 100: the same at a third of the size). The
  lifetime of the lift under SGD at 5e-3 is ~50 steps, not ~1000. The control's own leverage of e_S grew x1.30 by step 2200.
- (2) held in size: each 0.05 lift step costs 1-4 % of the probe loss; the sign choice cancels 6-68 % of the quadratic term (alternating
  with the direction's orientation, cos(v*_k, v*_{k-1}) = 0.2-0.3), not the third-to-all written. The 0.05-every-100 arm's loss on S
  is 7-9 % above the control's, its F_gamma +2.8-3.8 %, loss H +9 % at step 600; the 0.02 arm +1.7 % / +0.7 % / +1.6 %; the every-500
  arm +2-3 % throughout.
- (3) not reached; with the stock gone between lift steps there is nothing for the decay to convert.
- The lift step itself does what 10.6 measured: x2.4-3.0 on the probe at 0.05 (predicted within 7 %), x1.23-1.32 at 0.02, fast share of
  J v* 0.03-0.13.
WHY THE STOCK DIES, from the chain: a weight displacement delta under gradient descent evolves, to first order, by the linearised flow
map, delta(k) = exp(-lr k grad^2 L) delta(0) (Prop. 29; generator the full loss Hessian G + M_E, G = (2/N) J^T J the Gauss-Newton part, M_E
the residual Hessian). The floor projector Pi removed only the component in the row space of P_{>gamma} J, i.e. the part of G above
gamma = 0.22, which is the threshold for an integrated learning rate 1/gamma = 4.5. Fifty SGD steps at 5e-3 are an integrated learning
rate of 0.25 and remove every Hessian eigencomponent above mu ~ 4; the observed lifetime says v* has most of its weight on Hessian
eigenvalues of that order, which G alone (0.085 along v*: the quadratic cost a = ||J v*||^2 / N = 0.042) cannot supply: it is M_E, the
residual Hessian, which the floor projector does not see. Lift is a state function (Theorem 12), so the lift of the relaxing component
relaxes with it.

### 10.9 The lift that outlives gradient descent: the flow-map direction (designed 2026-10-20; `lift_horizon.py`; predictions written before the run)

The object. Under gradient descent a weight displacement delta relaxes, to first order, by the linearised flow map (Prop. 29):
delta(tau) = Phi_tau delta(0), Phi_tau = exp(-tau H), tau the integrated learning rate, H = grad^2 L = (2/N)(J^T J + M_r) the full loss
Hessian on the batch (Gauss-Newton part and residual Hessian M_r v = grad <grad <r, f>, v>). Lift is a state function (Theorem 12), so the
lift that remains after tau is that of Phi_tau delta, and the direction whose lift outlives the next tau of training is
   v_tau = top eigenvector of Phi_tau M_e^2 Phi_tau,   surviving lift capacity kappa_tau = lambda_max(Phi_tau M_e^2 Phi_tau) = (4/N) ||M_e Phi_tau v_tau||^2.
tau = 0 is the unconstrained lift direction (10.6: everything returned at once); the floor direction of 10.6 is the limit in which H is
replaced by its Gauss-Newton part with a hard cut at gamma. There is no threshold: the weight on each Hessian eigencomponent mu is
exp(-tau mu), and tau is the schedule's remaining integrated learning rate, read off the schedule. Phi_tau v is computed by a 20-step
Lanczos of H from v (Phi_tau v = ||v|| Q exp(-tau T) e_1); Ritz values below 0 (transient negative curvature, Prop. 29) are given weight 1,
not growth. Cost: one Hessian-vector product is ~5 passes (J^T J v and M_r v), one Phi_tau ~100 passes, the power iteration for v_tau
(6 steps, 2 Phi + 2 M_e each) ~1300 passes on 16 pairs.
The test (one node, 4 GPUs, 18k, the same probe batch and the same training stream in every arm): per GPU one direction (the floor
direction Pi of 10.6 as reference; v_tau at tau = 0.25, 1, 4 = 50, 200, 800 SGD steps at 5e-3), the quadratic form v^T H v split into its
Gauss-Newton and residual-Hessian parts, kappa_0 and kappa_tau, then a 0.05 step along the direction followed by 200 SGD steps on the
stream, scoring the leverage of e_S and the loss on S every 10 steps, against a control of 200 SGD steps from the same state.
Predictions:
(P1) The relaxation of the floor direction's lift is the Hessian's: v*^T H v* = 3-6 at 18k, of which the Gauss-Newton part is below 0.1
     (a = 0.042 measured in 10.8) and the residual Hessian the rest; the survival curve of its lift, lift(k) / lift(0), is close to
     exp(-lr k v*^T H v*): half-life 25-50 steps, matching 10.8.
(P2) kappa_tau falls with tau: below 0.3 kappa_0 at tau = 0.25, below 0.1 kappa_0 at tau = 1, below 0.02 kappa_0 at tau = 4 (a guess from
     the floor's 0.012 of the unconstrained value in 10.6, which is a tau ~ 4.5 cut on G alone).
(P3) v_tau's lift survives its horizon: lift(k) / lift(0) >= 0.5 at k = 200 for tau >= 1, against <= 0.1 for the floor direction; its loss
     cost at 0.05 is at most the floor direction's (the output change of a direction in the slow Hessian space is small).
(P4) Decision rule, written now: if kappa_tau at tau = 4 is at least 0.05 kappa_0 and (P3) holds, the training-length arms of 10.8 are rerun
     with v_tau (tau = the remaining held-phase integrated lr) and the loss budget; if kappa_4 is below 0.01 kappa_0, the lift that gradient
     descent at this rate does not undo is too small to matter, and the held-phase lift program under plain GD is closed at this state.

### 10.5, the floor drive at 18k and 12k (2026-10-20, login GPU, `lift_compound3.py` FILT=1 T=0.02, 20 cycles of 5 exact fit steps; `$SCRATCH/kx_tests/lift_compound3_soap{18000,12000}_s4_{ctrl,t0.02_filt}.json`)

Floor drive / control at cycle 19 (fixed set S): 18k: F_gamma 0.965, leverage of e_S 1.09, <e_S, r> 0.960, loss S 0.967, loss H 0.964;
12k: 0.964, 1.12, 0.959, 0.971, 0.967. The same as 24k (0.967, loss 0.973): the first-order floor drive is a 3.5 % gain in held error
and 3.3-3.6 % in loss at every stored state, under the exact fitter, 65-100 fit steps. Small and repeatable; not the lift program.
Round 1 result (2026-10-20, job 60068955, 18k, probe 16 pairs, 0.05 step, 200 SGD steps at 5e-3; `$SCRATCH/kx_tests/lhz_node/r1_*.json`):

| direction | kappa / kappa_0 | v^T H v (GN, M_r) | fast share of J v | lift of e_S on S at the step | survival of that lift at 50 / 100 / 200 steps | loss S lifted / control at 200 |
|---|---|---|---|---|---|---|
| floor (Pi, 10.6) | 0.015 | 0.085 (0.095, -0.010) | 0.12 | x1.28 | 0.31 / 0.02 / -0.05 | 1.028 |
| v_tau, tau 0.25 | 0.201 | 1.85 (3.29, -1.44) | 0.997 | x3.10 | 2.84 / 1.79 / 0.73 | 1.029 |
| v_tau, tau 1 | 0.065 | 0.25 (0.71, -0.46) | 0.958 | x7.05 | 0.78 / 0.57 / 0.35 | 1.047 |
| v_tau, tau 4 | 0.032 | 0.10 (0.33, -0.23) | 0.903 | x5.56 | 0.68 / 0.53 / 0.37 | 1.041 |

(kappa_0 = 1217, the unconstrained lift capacity; survival = (lifted - control leverage of e_S) / the gain at the step.)
- (P1) FAILED. The floor direction's quadratic form v^T H v = 0.085 predicts a lifetime of 2400 steps; the lift is half gone at 30 steps.
  The relaxation of the lift is not the relaxation of the displacement's norm along v: the lift is carried by the component of Phi delta
  in M_e's large directions, and the average curvature along v says nothing about it. The residual-Hessian part is negative along every
  direction here (-0.01 to -1.4): these are transient negative-curvature directions in Prop. 29's sense, not positive ones.
- (P2) held at tau 0.25 and 1 (0.20 < 0.3, 0.065 < 0.1), failed at tau 4 (0.032 > 0.02): the surviving capacity falls as roughly tau^-0.7, not
  exponentially.
- (P3) failed by the number (0.35-0.37 at 200 steps for tau >= 1, not >= 0.5), held in the comparison (the floor direction: -0.05). The
  tau = 0.25 direction's lift GROWS for 40 steps after the step (to 2.96 x the gain) before relaxing, 0.73 at 200: SGD's own response to the
  fast error the step added has positive lift, the opposite of the exact fit's return in 10.6 (0.5-0.9); the mechanism that returned the
  lift under one Gauss-Newton step is not what 50 small steps do, and this is not understood.
- The loss cost that persists is 3-5 % for every direction, the floor one included: it is the slow part of the output change, the same
  held error added as in 10.6. The flow-map directions buy 3-7 x the lift of the floor direction for the same persistent cost, with the
  fast part of their output change (0.9-1.0 of it) removed by SGD within the 200 steps at no lasting cost.
- (P4): kappa_4 / kappa_0 = 0.032 sits between the rule's two thresholds; the surviving lift (x2.5-3.1 on S at 200 steps for 3-5 % loss)
  is the largest measured under any fitter, so the training-length arms are rerun with v_tau.

### 10.10 Round 2: training length with the flow-map direction and the persistent-cost budget (designed 2026-10-20; `lift_sgd.py` MODE=tau; predictions before the run)

Design: as 10.8 (18k, SGD 5e-3, batch 128, 3000 steps, 2400 held then linear decay; lift steps every KL during the held phase; the same stream
and scoring), with the direction v_tau at tau = lr x KL (the lift that survives until the next lift step; the horizon is the schedule's, not a
tuning), warm-started from the previous v_tau, sign by the first-order loss change, and the LOSS BUDGET of 10.7 applied to the PERSISTENT
cost: c(t) = t (2/N_S) <r_S, J_S Phi v> + t^2 ||J_S Phi v||^2 / N_S (the output change that survives tau; the fast part SGD removes at no
lasting cost), at most EPS x the loss drop on S over the previous interval; t <= T. Arms: control; tau 0.5 every 100 at fixed T = 0.05;
the same with EPS = 0.5; tau 0.25 every 50 at fixed T = 0.05.
Predictions: (a) the leverage of e_S in the fixed-T every-100 arm, read just before each lift step, is above x2 the control's by step 1000
and keeps growing (round 1: 0.73 of each step's gain survives 200 steps, so the stock accumulates, Theorem 12); (b) that arm's loss on S
during the held phase is 5-15 % above the control's (24 steps x 3-5 % persistent cost, partly removed by the 100 steps between); (c) the
budgeted arm's loss on S is non-increasing cycle to cycle and ends within 1 % of the control's, with t_k = 0.01-0.03 and a stock of
x1.3-1.8; (d) the end-of-decay loss on H: the fixed-T arm ends 0-4 % ABOVE the control (its added error is not converted in a 600-step decay,
A = 1.5), the budgeted arm 0-2 % BELOW; the every-50 arm like the fixed-T every-100 arm with twice the stock and twice the cost.
Falsification: (a) fails if the pre-lift-step leverage ratio is below 1.5 at step 1000 (the stock does not accumulate under repeated steps,
as the aligned first-order nudges in 10.5 did not); (d) fails in the useless direction if every drive arm ends above the control on H.

### 10.11 The exchange rate, and the lift-preserving fitter (designed 2026-10-20 during round 2; `lift_horizon.py` PROJ=1; predictions before the run)

The exchange rate of a lift step, from the measured rates at 18k: it REMOVES, over its lifetime, (held error along e) x lambda_e x (rate
increase) x (lifetime in integrated lr) = 2.8e-3 x 0.0084 x (3-6) x 1 ~ 2-3 % of the loss; it ADDS persistently 3-5 % (round 1). Break-even,
and independent of the step size, since lift and cost are both second order in t. The budget ratio eps sets the amount, not the rate. The
rate moves only with the persistent cost per step, lambda_e, or the LIFETIME: the lift relaxes at ~1 per unit integrated lr (round 1) while
it works at lambda_e ~ 0.03 (lifted), thirty times slower.
The lifetime is the fitter's doing: SGD's step delta = -lr g changes the leverage by <grad ell^2(e), delta> to first order, with grad ell^2(e) =
(4/N) M_e J^T e at the current state; the relaxation is the negative part of that. LIFT-PRESERVING FITTER: g' = g - max(0, <g, u>) u, u =
grad ell^2(e) / ||grad ell^2(e)|| refreshed every PU steps, e the held direction of the lift step's probe batch. To first order the leverage of
e is non-decreasing under the projected fitter; the fitter loses the loss progress along one direction nearly orthogonal to the gradient
(cos(grad ell^2, grad L) = -0.06 to -0.10, LIFT_STEP 8). This is the Gram-Schmidt of 2026-10-20 applied to the fit instead of the lift step:
the fit is orthogonalised against the lift's gradient, not the lift against the fit's subspace (which killed the lift, 10.6, round 1). Cost:
one M_e product per PU steps (~3 passes), ~30 % overhead at PU = 10.
Round 3 (survival, as round 1, PROJ=1, PU=10; 4 arms: projected control, v_tau at tau 0.25 / 1 / 4 under the projected fitter; compared with
round 1's unprojected curves and plain control). Predictions: (a) the lift's survival at 200 steps is above 0.9 for every tau (round 1: 0.35-0.73),
and the floor direction's would be too (not run); (b) the projected control's loss on S at 200 steps is within 1 % of the plain control's (the
removed component carries under 5 % of ||g||^2); (c) the lifted arms' loss at 200 steps is 3-5 % above the projected control's, the persistent
cost unchanged (the projection changes what the fitter removes along one direction, not the error the lift step added). Falsification: (a)
fails if any tau's survival at 200 steps is below 0.6: the relaxation is not first order in grad ell^2(e) at the current state; (b) fails if the
projected control loses more than 3 % of the loss progress: the lift's gradient is not nearly orthogonal to the loss gradient along the
training path, and the projection is a tax on fitting.
If (a) and (b) hold: round 4 = round 2's arms under the projected fitter with the budget, and the exchange rate recomputed with the new
lifetime; the budget ratio is then set where marginal removed = marginal added, not chosen.
Round 3 result (2026-10-20, job 60068955; `$SCRATCH/kx_tests/lhz_node/r3_*.json`; PU = 10, one GPU, sequential):

| direction | survival at 50 / 100 / 200 steps, projected fitter | same, plain fitter (round 1) | share of ||g||^2 removed, lifted run | loss S lifted / control at 200 |
|---|---|---|---|---|
| floor (Pi) | 0.77 / 0.59 / 0.58 | 0.31 / 0.02 / -0.05 | 0.035 | 1.029 |
| v_tau, 0.25 | 2.84 / 2.35 / 2.06 | 2.84 / 1.79 / 0.73 | 0.062 | 1.058 |
| v_tau, 1 | 0.83 / 0.76 / 0.70 | 0.78 / 0.57 / 0.35 | 0.193 | 1.067 |
| v_tau, 4 | 0.89 / 0.85 / 0.81 | 0.68 / 0.53 / 0.37 | 0.224 | 1.056 |

The projected control: 0.12 % of ||g||^2 removed, loss S at 200 steps equal to the plain control's to 1e-4, leverage of e_S +2.5 %.
- (a) failed by the number (0.58-0.81, not > 0.9; 2.06 for tau 0.25), held in kind: the survival doubled for every direction and the
  remaining relaxation is slow (tau 4: 0.85 at 100 -> 0.81 at 200, a lifetime of ~4000 steps, A ~ 20, from ~200). The relaxation is
  mostly first order in grad ell^2(e) at the current state; the rest is second order or along other probes' held directions.
- (b) held: the projection is free for the control (0.12 % of ||g||^2).
- (c) failed: the lifted runs' loss is 5.6-6.7 % above the control, not 3-5 %, because in the LIFTED state the gradient has a large
  component along grad ell^2(e): 6-22 % of ||g||^2, removed on nearly every step. That is the fight between error and lift made explicit:
  keeping the lift forbids a fifth of the fitter's descent in the lifted state. The exchange rate moves by the lifetime ratio (~10-20 x)
  and against it by the forbidden descent (~20 % of the fitter's rate while lifted).

### 10.12 Round 4: training length, projected fitter, long decay (designed 2026-10-20; predictions before the run)

Design: 18k, SGD 5e-3, batch 128; 1500 held steps with lift steps every 100 (tau = 0.5, 15 lift steps), then a 3000-step linear decay
(A = 7.5; the user's requirement that the decay run until the lift is spent or gone: the stock's lifetime under the projected fitter is
A ~ 20, the held direction's removal 1 - exp(-lambda_e A) with lambda_e 0.0084 x the stock); the projected fitter (PU = 10) in every drive arm.
Arms: control (plain SGD; round 3: the projected control is the same to 1e-4); T = 0.05 fixed; T = 0.05 with the budget EPS = 0.5 on the
persistent cost; T = 0.02 fixed. Scoring as 10.8. The result is the end-of-decay loss on H.
Predictions: (a) the stock accumulates under the projected fitter: the leverage of e_S just before each lift step is above x3 the control's
by step 1000 and x4-6 at 1500 in the 0.05 arm (round 2's plain-fitter steady state was x2-4, not growing); it is still above x2 at the end of
the decay; (b) the 0.05 arm's loss on S just before each lift step is 8-15 % above the control's at step 1500 (the persistent cost plus the
forbidden descent), the budgeted arm's within 2 %, the 0.02 arm's 3-6 %; (c) the end-of-decay loss on H: a stock of x4 held over A = 7.5
removes 1 - exp(-0.0084 x 4 x 7.5) = 22 % of the held error along e against the control's 6 %; if the lift is as broad as its transfer to
e_S suggests, the slow error (0.8 of the loss) falls by ~15 % more than the control's, against the 8-15 % added: the 0.05 arm ends within
+-5 % of the control, the budgeted arm 0-3 % below, the 0.02 arm 0-5 % below. Decision: any arm 3 % or more below the control on H at the end
is the first positive result of the program and is rerun at 24k and with a second seed; every arm above the control means the held error
does not convert at this lambda_e even with the stock held, and the program is closed at this learning rate.
Round 2 result (2026-10-20, job 60068955; `$SCRATCH/kx_tests/lhz_node/r2_*.json`; the every-50 arm stopped at step 400 with its loss 20-25 %
above the control's, to free the GPU). End of decay (step 3000), arm / control: fixed 0.05 every 100: loss H 1.051, loss I 1.052, F_gamma 1.020,
leverage of e_S 1.63; budgeted (EPS 0.5): loss H 1.001, F_gamma 1.000, leverage 1.01. Control's loss H 2.60e-3 (x0.824 its start).
Trajectory of the fixed arm just before each lift step (loss S / leverage of e_S vs control): step 475: 1.075 / 2.48; 975: 1.139 / 3.99; 1475:
1.125 / 2.43; 1975: 1.083 / 1.62; 2375: 1.100 / 1.51; through the decay 2600: 1.081 / 2.27, 2800: 1.056 / 1.73, 3000: 1.051 / 1.63. The
budgeted arm's steps shrank 0.027 -> 0.004 as the fitter's progress per interval shrank; its stock x1.44 at 475 -> x0.99 at 2375.
- (a) FAILED: the stock peaked at x4.0 (step 975) and declined to x1.5 by the end of the held phase while the per-step lift on the probe
  stayed x5.6-7.3: the lift of e_S by later steps fell (x4.5 -> x2.0 per step on S) as the state moved away from e_S's own probe, and the
  plain fitter relaxed it in ~200 steps; the stock is a steady state of replenishment against relaxation, not an accumulation.
- (b) held (loss S 7.5-14 % above). (c) held for the loss (within 0.8 %), the stock as predicted early (x1.4-1.8) then gone.
- (d) the fixed arm +5.1 % on H (predicted 0-4 % above: worse by one point); the budgeted arm +0.1 % (predicted 0-2 % below: FAILED, nothing
  either way). The plain fitter does not convert the lift: at the exchange rate of 10.11 the fixed arm pays 5 % net and the budgeted arm,
  spending only what the fitter's own progress allows, has nothing to convert.

### 10.13 Round 5: the turning point (designed 2026-10-20; `lift_sgd.py` LRC, PROJC; predictions before the run)

The user's requirement: the comparison is meaningful only once the lift has been removed, spent or relaxed, so that the lifted arm is
"just SGD again"; the turning point is where, if ever, its loss crosses below the control's. A decay to zero cannot reach that point:
relaxation and removal both scale with the learning rate (Theorem 19, Prop. 29), so the integrated learning rate is the clock and a schedule
ending at zero stops the clock with the stock unspent (round 2: stock x1.6 at the end, held-error ratio flat for the last 0.6 of
integrated lr). Round 5 uses a constant-rate cooldown so the clock is uniform, long enough to spend or relax the stock, and reads the curves.
Design: 18k, SGD 5e-3, batch 128; 1500 held steps with lift steps every 100 (v_tau, tau 0.5, T = 0.05, the projected fitter PU = 10), then
6000 steps at the constant rate 2.5e-3 (A = 15; the stock's lifetime under the projected fitter is A ~ 20, under the plain fitter A ~ 1).
Arms: control (plain SGD throughout, same schedule); control with the projected fitter throughout (to separate the projection's own effect
over 7500 steps); lift with the projection kept ON through the cooldown (the stock is spent by removal only: the most the lift can convert);
lift with the projection OFF in the cooldown (the stock relaxes as well as converts: the practical case, "just SGD again"). Scoring every 25
(leverage, loss S), 250 (F_gamma, loss H).
Predictions: (1) proj-ON cooldown: the stock ratio stays above 2 through A = 15; the held-error ratio, +10-15 % at the end of the held phase,
falls below 1 by A ~ 2 (step ~2300; round 2's decay converted 9 % of the held error per unit A at a stock of 2) and reaches ~0.7 by A = 15;
the loss-H ratio crosses 1 between A = 2 and 4 (steps 2300-3100), once the non-held residue (round 2: 3 points) is removed at the fast rate,
and ends 5-15 % BELOW the control. (2) proj-OFF cooldown: the stock ratio is back to ~1.1 within 400 steps (A = 1); the loss ratio bottoms at
+2-5 % and never crosses 1: the turning point does not exist under the plain fitter at this exchange rate. (3) the projected control equals
the plain control within 0.5 % throughout. Falsification: (1) fails if the loss-H ratio of the proj-ON arm is above 1 at A = 15 with the stock
still above 1.5 (the lift converts held error but the loss penalty sits elsewhere, e.g. in the changed kernel's fast error); (2) fails in the
useful direction if the proj-OFF arm crosses 1.
Round 4, the 0.02 arm (2026-10-20; `$SCRATCH/kx_tests/lhz_node/r4_T02_proj.json`; the 0.05 arms finish later):
- DESIGN ERROR found and fixed: the sign rule "first-order loss change negative" (SIGN=1) flips the direction's orientation on alternate
  lift steps, and the first-order lift term <M_e v, J^T e_S> t is odd in the sign, so each step undid the previous one's lift of e_S: the
  stock just before each lift step alternated 4.9, 0.9, 4.7, 0.9, 4.4, 1.1, ... through the held phase. The loss sign term was 6-8 % of the
  quadratic term and bought nothing. Replaced by SIGN=2, the sign with <M_e v, J^T e> > 0 (10.6's continuity, made exact). The 0.05 arms of
  round 4 ran with the old rule; round 5 runs with the new one.
- THE DECISIVE MEASUREMENT: the error along the lifted direction, <e_S, r>, through the decay. The projected fitter held the stock at
  x3.2-3.7 the control's for the whole 3000-step decay (A = 7.6), and <e_S, r> fell by 0.6 % in the lift arm against 1.3 % in the control
  over the same span (106.4 -> 105.7 vs 107.6 -> 106.5). Three times the leverage on e_S, no faster removal of the error along e_S. F_gamma
  ratio 1.016 -> 1.011, loss H 1.042 -> 1.026: the arm ends +2.6 % on H.
- Why, in the chain's terms: under SGD on fresh batches B the change of the residual on S is dE_S = -lr J_S J_B^T E_B, so the removal of the
  error along e_S per unit lr is <J_S^T e_S, J_B^T E_B>: the inner product of the held direction's feature vector with the TRAINING
  GRADIENT. The leverage (2/N)||J_S^T e_S||^2 = e_S^T K_S e_S is the rate only for gradient flow on S itself (Theorem 19 on one batch). The
  lift raised ||J_S^T e_S|| x1.8 by adding feature directions M_e delta that do not overlap the training gradients of other batches (13.2:
  the slow directions are batch-specific), so the rate did not move. Lift as defined, the leverage of a batch's held direction, is not the
  removal rate under SGD; the removal rate is the cross term between the held direction's features and the residual's, across batches.
  `lift_sgd.py` now records it every 25 steps (rate_eS = <J_S^T e_S, g_B>, and its cosine); round 5 reports it in every arm.
Round 4 complete (2026-10-20 21:09; `$SCRATCH/kx_tests/lhz_node/r4_*.json`). End of the 3000-step decay (A = 15 in all), arm / control:

| arm (projected fitter) | loss H | F_gamma | stock through the decay | <e_S, r> | lift steps' share of ||g||^2 removed |
|---|---|---|---|---|---|
| 0.02 every 100 | 1.026 | 1.011 | 3.7 -> 3.3 | 0.992 | 0.48 |
| 0.05 every 100 | 1.018 | 1.009 | 1.5 flat | 0.997 | 0.08 |
| 0.05 every 100, budget 0.5 | 1.022 | 1.010 | 3.1 -> 2.6 | 0.994 | 0.42 |

(The 0.05 arms ran with the alternating sign rule; the fixed 0.05 arm's stock had just been undone at 1475 (2.85 after 2.4 and 1.1 alternation).)
- (a) failed (the stock alternated, the design error above), (b) held (loss S +14.5 % at 1475 for the fixed arm, +1.9 % budgeted, +2.1 %
  for 0.02), (c) FAILED in the useless direction: every arm ends above the control on H by 1.8-2.6 %, with the stock held at 1.5-3.7 x
  through a decay of A = 7.6 and the error along e_S removed no faster than the control's (ratio 0.992-0.997, flat from step 2000).
- By 10.12's decision rule the held-phase lift program at this learning rate is CLOSED: the stock is held, the decay is long, and the
  held error does not convert, because the leverage of a batch's held direction is not the removal rate under SGD (the cross term
  <J_S^T e_S, J_B^T E_B> is; see the 0.02 arm's entry). Round 5 (the turning point, constant-rate cooldown, removal rate recorded) runs
  to complete the record.

### 10.14 The cross term and the probe size (designed 2026-10-20 during round 5; `lift_cross.py`; predictions before the run)

Round 5 at step 1250 (`r5_lift_proj*.json`): the removal rate of the error along e_S by the training gradient, <J_S^T e_S, g_B>, is +0.13-0.5
in the control and -1.5 to -4.7 in the lift arms between lift steps, with the stock x2-4.7: in the lifted state SGD puts error BACK along
e_S, faster the larger the stock. Each lift step lowers <e_S, r> by ~5 % and the next 100 SGD steps restore it to within 1 %. Reading: a
16-pair probe's held direction is batch-specific (13.2: error-part consistency 0.58 across 64-pair batches); its lift is an output change
the population's residual contradicts, and the raised leverage is what the population uses to undo it. The cross term, not the leverage,
is the removal rate (10.12), and the lift of a batch-specific direction makes it negative.
Test (static, one GPU, 18k): the POPULATION held direction e_P = the Krylov-slow part of the residual on a 512-pair batch P; for probe size
NB in {16, 64, 256}: e_NB and the unconstrained lift direction v_NB (top eigenvector of M_e^2, 8 power steps; the flow map matters for
survival, not for this sign); step 0.05 along v_NB (sign by the first-order lift); measured before and after the step: the leverage of e_P,
the cross term <J_P^T e_P, g_B> averaged over 8 fresh 128-pair training batches B, and the same cross term for e_NB itself.
Predictions: (a) the leverage of e_P rises with every NB (x1.2-2 at 16, more at 256: the transfer of 10.6 and round 1); (b) the change of
the cross term of e_P is NEGATIVE at NB = 16 (round 5), near zero at 64, POSITIVE at 256 if the batch-specificity reading is right; (c) the
cross term of e_NB itself turns negative after the step at NB = 16 and 64. Decision: (b) positive at 256 means the program continues with
the population's held direction (probe 256+, cost x16 per lift step) and the predictions of 10.13 rewritten for it; (b) negative or zero at
256 means lifting a held direction adds leverage the population uses against it at any probe size, and the lift program is closed as a
whole, the cross term <J^T e, J^T E> across batches being the objective that remains.
Result of 10.14 (2026-10-20, `$SCRATCH/kx_tests/lhz_node/lc.json`; population held direction e_P on 512 pairs, 8 training batches of 128; one 0.05
step along the unconstrained lift direction of an NB-pair probe):

| probe NB | leverage of e_P after the step | cross term <J_P^T e_P, g_B> against the pre-step gradients (the features' change alone), 10.02 before | cos(J_P^T e_P, g_B), 0.198 before |
|---|---|---|---|
| 16 | x3.07 | 7.02 (-30 %) | 0.079 |
| 64 | x3.01 | 7.60 (-24 %) | 0.087 |
| 256 | x3.06 | 11.17 (+11 %) | 0.126 |

- (a) held: the lift transfers fully to the population direction at every probe size. (b) held in sign: the removal rate of the population's
  held error FALLS by a quarter to a third for probes of 16 and 64 pairs and RISES by 11 % at 256; the sign flips between 64 and 256. The
  added feature directions are mostly orthogonal to the training gradient at every size (the cosine falls from 0.198 to 0.08-0.13); at 256
  the norm's growth outweighs the lost alignment, at 16 and 64 it does not. (c) not separable (the post-step cross term is dominated by the
  step's own added fast error being removed: +280-320).
- Decision by the written rule: the program continues with the population's held direction, probe 256, and the gain available per lift
  step is +11 % of the removal rate, not the x3 the leverage suggests. Every training run today used 16 pairs (a cost choice carried from
  the measurement scripts into the tests: wrong for a test, as the user said).

### 10.15 The run as specified by the user (designed 2026-10-20 22:00; predictions before the run)

Probe 256 pairs; the unconstrained lift direction (10.14's; the flow-map direction at 256 pairs costs ~20 min per step and the projected
fitter keeps even the floor direction's lift, round 3); sign by the first-order lift; the projected fitter (PU = 10) throughout; 1000 held
steps at 5e-3 with a 0.05 lift step every 100 (10 steps); then a constant-rate cooldown at 2.5e-3 that STOPS when the stock ratio to the
control is <= 1.05 and the loss-S ratio has changed by <= 0.2 % over 1000 steps, cap 6000 steps (A = 15); the control runs the same
schedule to the cap. Scoring every 25 steps with the cross term.
Predictions: (a) the stock accumulates to x3-6 by step 1000 and does not relax in the cooldown (projection on); (b) the lift arm's cross
term (rate_eS) during the cooldown is 10-40 % above the control's (the +11 % per step partly adding); (c) the loss-S ratio enters the
cooldown at +5-10 % and falls toward 1 at the extra removal rate, 0.0034 x 0.3 x A of the held error: ~1.5 % of the held error over A = 15,
about 1 % of the loss; it does NOT cross 1 and ends +3-8 % above the control; the stop fires on the plateau, not on the stock. A crossing
below 1 falsifies (c) in the useful direction and is the first positive result; the written expectation is that the correct run of the
method as defined fails by the exchange rate, with the cross term now measured as the reason.
Round 5 result (2026-10-20 21:55; `$SCRATCH/kx_tests/lhz_node/r5_*.json`; 16-pair probe, v_tau at tau 0.5, SIGN=2, projected fitter in the held phase;
1500 held + 6000 at the constant rate 2.5e-3, A = 7.5 + 15). Arm / control through the cooldown:

| step (A) | proj ON in the cooldown: stock, loss S, F_gamma, loss H | proj OFF: stock, loss S, F_gamma, loss H |
|---|---|---|
| 1475 (7.4), before the last lift step | 3.44, 1.147, -, - | 3.44, 1.147, -, - |
| 2000 (8.8) | 1.72, 1.058, 1.021, 1.064 | 1.20, 1.052, 1.019, 1.057 |
| 3000 (11.3) | 1.53, 1.027, 1.013, 1.032 | 0.97, 1.020, 1.010, 1.024 |
| 5000 (16.3) | 1.56, 1.013, 1.007, 1.017 | 0.98, 1.009, 1.005, 1.011 |
| 7500 (22.5) | 1.42, 1.009, 1.005, 1.012 | 0.99, 1.005, 1.003, 1.006 |

Removal rate of the error along e_S by the training gradient, mean over the cooldown: -0.07 (proj ON), -0.08 (proj OFF), control +0.16.
The projected control: loss equal to the plain control's within 0.1 % throughout, stock 1.1-1.2 (the projection alone lifts e_S by 20 %).
- THERE IS NO TURNING POINT. With the projection off the arm is "just SGD again" by A ~ 2.5 (stock 1.0 at step 2500) and its loss converges to
  the control's FROM ABOVE, +3.0 % at A = 10, +0.5 % at A = 22.5, still falling and never crossing: the excess is the error the lift steps added
  being removed at the slow rate, and the lift they built removed nothing extra (the removal rate along e_S is below the control's throughout).
  With the projection on, the stock is held at 1.4-1.6 and the loss converges more slowly (+0.9 % at the end): holding the lift costs more
  than the lift returns.
- Predictions of 10.13: (1) FAILED on every count (stock 1.5 not > 2: the projection could not hold a 15-step stock, only a 1.5x one; the
  held-error ratio never below 1; loss H +1.2 % at the end, not 5-15 % below); (2) held (stock back at 1.0 within 1000 steps; never crosses;
  the "bottom at +2-5 %" was instead a slow convergence to 1 from above); (3) held (0.1 %).
- Together with 10.14: the leverage of a 16-pair probe's held direction is batch-specific, the lift step's output change is reversed by the
  population and the raised leverage speeds the reversal; the population's held direction (probe 256) gains 11 % of removal rate per lift
  step. The run as specified (10.15, probe 256) is the last test of the method as defined.

### 10.16 The whole-error lift, per step, first-order free, with momentum (designed 2026-10-20 22:35; `lift_whole.py`, `lift_sgd.py` WHOLE; predictions before the run)
[Truncated forms (first/second/third order) appear below; the framework without any truncation is 10.22, which supersedes every order-limited claim here. The measured numbers stand.]

The user's objective: raise the error-weighted average of K's spectrum, <E, K E> / <E, E> = sum lambda_j E_j^2 / sum E_j^2 (the residual's
Rayleigh quotient on the kernel; the removal rate of the loss per unit integrated lr), over the whole error, in directions that do not
change the error, with momentum. <E, K E> = (N/2) ||grad L||^2, so its gradient at fixed E is 2 (G + M_E) g: the Gauss-Newton part moves the
outputs along the error's own modes (the part the fit returns); the LIFT PART u = M_E g is one residual-Hessian product per step.
Static measurement at 18k (`$SCRATCH/kx_tests/lhz_node/lw.json`, four 128-pair batches): g^T G g / ||g||^2 = 113-120; g^T M_E g / ||g||^2 = +0.35
to +0.43 (the first-order loss change of a step along u is 0.4 % of the descent per unit of GN curvature: the budget tau / lr = ||g||^2 /
g^T M_E g = 2.3-2.9); cos(u, g) = +0.39 to +0.52; the lift of the whole residual's direction e = E / ||E|| per unit step: along u +39 to +46,
along -g (GD's own step) -18 to -22 (GD is ANTI-lift on its own error: the sharpness-reduction drift measured directly; u counters it at
twice the rate); cos(u_k, u_l) across batches 0.97-0.98 (every held-direction drive today was 0.58-0.90). Predictions scored: the budget
loose (held), ||M_E g|| / ||g|| ~ 30 (FAILED: 0.82-0.88, a units error in the prediction).
THE STEP: delta = -lr g + tau m_perp, m = EMA_beta of u, m_perp = m - <m, g-hat> g-hat (the Gram-Schmidt of 2026-10-20 against the gradient:
first-order loss change zero exactly, ~3/4 of u's lift kept: 44 - 0.5 x 20 = 34 per unit step), tau = RHO lr ||g|| / ||m_perp|| (a fixed
fraction RHO of the GD step's length). Second-order loss terms are not controlled by the rule; the realised loss measures them. Cost ~3
passes per step. Kept on through the cooldown (it is first-order free).
Predictions: (a) the Rayleigh quotient of the residual on S (recorded every 250 steps) in the lifted arm exceeds the control's by >= 30 %
within 500 steps and stays above through the cooldown (per step at first order: +34 x RHO lr ||g|| ~ +0.027 RHO on ell^2(e) ~ 4, i.e.
+0.3 %/step at RHO = 0.5, against the control's own drift); (b) the loss on S stays within 1 % of the control's during the held phase
(first-order neutral; RHO <= 0.5 keeps the added step inside GD's own second-order stability); (c) if (a) holds, the cooldown's loss on H
ends 1-3 % BELOW the control's and F_gamma below by more (the quotient is the removal rate); (d) the removal rate along e_S, rate_eS, is
above the control's. Falsification: (a) fails if the quotient does not separate from the control's within 500 steps (the lift is undone
within the step, by the next step's GD anti-lift or the second-order terms), and the per-step whole-error lift is closed; (b) fails if
the loss on S is 3 % above the control's, and RHO is too large (second-order cost).
Run: 18k, SGD 5e-3, 1500 held + 3000 at 2.5e-3; control and the lifted arm (RHO = 0.5, beta = 0.9) on the two free GPUs of job 60068955.

### 10.17 The gauge objection (2026-10-20 22:20): "raise the spectrum of K at zero change of the error" has non-learning solutions

In this Swin (swin_turb.py): the q and k projections are followed by RMSNorm (QK-norm), so W_q -> c W_q and W_k -> c W_k leave the function
unchanged and scale their blocks of J by 1/c: tr K rises by 1/c^2 - 1 at exactly zero change of the error, with no feature learned. In every
block the RMSNorm gain g and the linear that follows it can trade scale (g -> c g, W -> W / c) at zero change of the function, and tr K changes by
(c^2 + 1/c^2)/2 - 1 >= 0 along that line. There is no final norm before the head, so the residual stream as a whole is not scale-invariant.
Consequences: (i) an objective of the form "raise <E, K E> (or tr K) in directions that do not change the error" is maximised along these
gauge lines, which is a change of effective learning rate on those blocks, not feature learning; (ii) gradient descent is orthogonal to the
scale-invariant weights, so their norms grow monotonically without weight decay and K's quotient on the error falls for that reason alone
(our SGD controls have no weight decay; the SOAP run had 0.01); (iii) the anti-lift of GD's own step (-20 per unit step, 10.16) and the lift of
M_E g (+44) are each an unmeasured mixture of feature change and this bookkeeping. The score now records the squared norms of the q/k
projections, the norm gains, the other linears and the head/embedding, so the next run separates them: a lift that is a norm change in the
scale-invariant groups is a learning-rate change and is to be compared with weight decay, not claimed as feature learning.
What the theory makes gauge-invariant: the function f and its changes; the kernel's action on functions, K as an operator on outputs, with
lambda measured against the schedule's integrated lr (lambda A). A rescaling of a scale-invariant block by c multiplies its contribution to K
by 1/c^2 and is exactly equivalent to multiplying that block's learning rate by 1/c^2.
10.16, correction before reading (2026-10-20 22:35): the combined step delta = -lr g + tau m_perp has first-order lift (-20 + 34 rho) per unit
of gradient step at the stored state (GD's own -20 plus rho times u_perp's +34), so rho = 0.5 is still anti-lift (-3 per step against GD's
-20) and prediction (a)'s +30 % was arithmetic that ignored GD's own term. Positive first-order lift needs rho > 0.6; a second arm at rho =
1.5 (+31 per step) runs on the same control, same prediction (a) for it. Also: the static numbers of `lw.json` are at the stored SOAP state,
whose residual on S has kernel quotient 3.66; after 500 SGD steps the quotient is 0.12 (the fast error gone, 95-99 % of the residual's
energy held), so the rates at the state where the run lives are not those numbers.

### 10.18 Theory: which added error is free, and why gradient descent's feature learning survives when the lift steps' did not (2026-10-20, written before any measurement)
[Truncated forms (first/second/third order) appear below; the framework without any truncation is 10.22, which supersedes every order-limited claim here. The measured numbers stand.]

Objects (one batch, N outputs): residual E, Jacobian J, kernel K = (2/N) J J^T with eigenpairs (lambda_j, u_j); a step delta changes the outputs
by J delta + (1/2) f''[delta, delta] + ... and the feature vector of any output direction u by M_u delta + ..., M_u = grad^2 <u, f>; the kernel on u by
Cross_u(delta) + Q_u(delta) = (4/N) <M_u delta, J^T u> + (2/N) ||M_u delta||^2 (the stage identity; Q >= 0). The remaining schedule has integrated
learning rate A_rem. Split weight space by what the step does to the outputs: the WALL part delta_w, whose output change lies on the modes the
remaining schedule removes (lambda_j A_rem >> 1: the row space of P_fast J), and the FLOOR part delta_f, whose output change lies on the modes it
does not (lambda_j A_rem << 1) or is zero. (The names are the ones used today; the content is lambda against 1/A_rem, Theorem 19, nothing
geometric.)

PROPOSITION A (the cost of added error is its spectral location). An output change of energy c_j on mode j costs c_j exp(-2 lambda_j A_rem) in the
loss at the end of the schedule (Theorem 19, frozen kernel; the chain's correction is the rotation remainder). So the error a wall move adds is
free, exp(-2 lambda_fast A_rem) ~ 0 within tens of steps at any rate, and the error a floor move adds is held: a fraction exp(-2 lambda_slow
A_rem) of it, 0.5-1 for the schedules run today, is still there at the end. The measured persistent costs: GD's step adds output change
-lr K E, whose slow share is ~lambda_slow / lambda_fast ~ 1e-4 (free); the floor direction's output change was 98 % slow (3-5 % of the loss,
all persistent); the flow-map directions' was 90-100 % fast (removed within 200 steps at no lasting cost) with a 5-10 % slow share of an
output change of 120 % of the loss (the 3-5 % persistent cost). The user's "error involved in feature learning" and "the error we were
adding" differ by WHERE the error sits, not by how much: GD's is wall error, ours had a floor part.

PROPOSITION B (what the fit returns is first order; what survives is second order). The next fit steps remove the output change of delta_w by
the displacement -J'^T (J' J'^T)^+ P_fast J delta_w with J' the Jacobian AFTER the move; this reverses delta_w to first order, so Cross_u(delta_w) is
returned, and leaves a net displacement of second order in delta, whose lift is of the order of Q_u(delta_w). So the lift of a wall move that
survives the fit is its Q, second order, plus the Cross of the second-order net displacement; the lift of a floor move is not reversed by the
fit (the fit does not see it) but relaxes by the linearised flow (round 1) and by the population's gradients (round 5). This is LIFT_STEP 12's
"returned fraction" (0.75-0.9 for the first-order wall drive; its Cross) and 10.6's 0.4-0.5 surviving (its Q), read correctly.

COROLLARY (gradient descent's feature learning). GD's step is a pure wall move, delta = -lr g: its error is free (A), its first-order lift of the
error it removes is negative (Cross_e < 0, -20 per unit step measured, 10.16) and is in any case returned (B), and what it keeps is Q_e =
lr^2 (2/N) ||M_e g||^2: feature learning by GD is second order in the step, which is why it needs large steps, the edge of stability, the
bounce: the bounce is a wall oscillation whose Q accumulates while its error is free. That is the user's picture of this morning in the
chain's terms, and it says why the lift program failed: every direction built today either removed the wall part (the floor projector: no
free lift, held error) or carried a floor part (the flow map: free wall lift with a held-error tax), and in both the Cross we aimed at was
the part the fit returns.

THE DIRECTION THE THEORY GIVES. A wall move chosen for Q, not for Cross: delta = T J^T w with w an output vector on the fast modes, so that the
added error is free by construction, and w chosen to maximise the surviving lift per unit of added (free) error:
   w* = argmax ||M_e J^T w||^2  s.t.  w^T K w = 1   (the generalised eigenproblem (J M_e^2 J^T) w = mu K w on the fast subspace),
with the step size T set by stability (T ||J w*|| at most the bounce amplitude the schedule tolerates, the analogue of lr lambda <= 2) and the
Taylor radius, not by a loss budget: there is no persistent cost to budget. GD's own g = (2/N) J^T E is one such w (w = E on the fast modes); the
gain of the designed move over GD's is the ratio of the two Rayleigh quotients, mu* / mu_g. Cost: w lives on the fast subspace (tens of
modes), each operator application is J^T, M_e twice, J (~8 passes); a 30-step Lanczos is ~250 passes, less than the floor projector.
Batch-specificity of e is harmless here: a wall move whose lift is batch noise costs nothing lasting.

PREDICTIONS, before the measurement (static, at the SGD steady state 500 steps after 18k, not at the stored SOAP state whose residual is
fast-rich): (a) mu* / mu_g >= 3 (GD's direction is set by the error, not by M_e; the top of M_e^2 on the wall subspace is elsewhere); (b) the
designed move's output change has slow share < 1e-2 and its persistent cost after 200 SGD steps is below 0.3 % of the loss (free error); (c)
its lift of the population held direction e_P survives 200 SGD steps at a fraction comparable to GD's own Q (not measured yet; the
comparison is with the first-order wall drive's 0.1-0.25); (d) the first-order loss change of the move is of either sign and small (it is
orthogonal to g to the extent w* is orthogonal to E on the fast modes). Falsification: (a) fails if mu* / mu_g < 1.5: GD's bounce is already
within a factor of the best wall move and the edge of stability is, to that factor, the optimal feature learner per unit of free error, which
closes the program with a theorem-shaped statement; (b) fails if the persistent cost exceeds 1 %: the wall/floor split at the schedule's
rate is not clean enough for the fast error to be free.
10.16 results (2026-10-20 22:45; `$SCRATCH/kx_tests/lhz_node/r7_*.json`; 1500 held + 3000 at 2.5e-3, against the same control):
- rho = 0.5: NOTHING. Loss S / control 1.000-1.003 throughout, loss H 0.999-1.004, F_gamma 0.998-0.999, the residual's kernel quotient equal to or
  below the control's (0.076 vs 0.096 at the end; 0.06-0.18 vs 0.10-0.18 along the way), leverage of e_S x1.0-1.09. (a) FAILED (no separation);
  (b) held (the loss unchanged). At the SGD steady state cos(u_t, m_t) is 0.45-0.65 per step (the 0.98 consistency was measured at the stored
  SOAP state, whose residual is fast-rich): the direction is far noisier where the run lives. Read with Prop. B of 10.18: u_perp's lift is first
  order (Cross), which the next steps return; a per-step first-order lift at a size below GD's own anti-lift leaves no trace, as measured.
- rho = 1.5: DIVERGED at step 250 (loss nan). The step 1.5 x the GD step along u_perp has fast-mode output change beyond the stability limit:
  the second-order cost, (b)'s failure mode. The per-step whole-error lift is closed: neutral at 0.5, unstable at 1.5.
- The probe-256 run (10.15) converges to the control from above (+1.4 % on H at step 5750 of 7000), as round 5 did: no turning point.

### 10.18, AUDIT (2026-10-20 23:05, at the user's request): Proposition B and the designed wall move are mis-stated
[Truncated forms (first/second/third order) appear below; the framework without any truncation is 10.22, which supersedes every order-limited claim here. The measured numbers stand.]

- Prop. B's "second-order Q survives the reversal" is wrong. phi_e(theta) = e^T K(theta) e is a function of theta; an exact reversal -d
  returns it exactly, Q included (Theorem 12). What survives a move followed by a reversal is the first-order lift of the second-order
  NET displacement delta_net (for a fit: (J'^T - J^T)(J J^T)^-1 J d - J^T (J J^T)^-1 f''[d, d] / 2 + ..., second order in d, direction set by f'';
  for a period of the edge oscillation: the self-stabilisation drift -(eta/2) |d|^2 grad lambda_1). The exact-fit survivals of 0.4-0.6 (10.6)
  are <grad phi_e, delta_net> / (Cross + Q), not Q / (Cross + Q).
- Hence "GD's feature learning is Q from the bounce" (the corollary) is wrong: it is grad phi_e . drift, and at the edge the drift is
  -(eta/2) |d|^2 grad lambda_1, so the edge lifts e iff <grad phi_e, grad lambda_1> < 0. That inner product is two products
  ((4/N) M_e J^T e against (4/N) M_{v_1} J^T v_1) and is the measurement that says whether the edge learns the held directions at all.
- Hence the designed wall move's objective (max ||M_e J^T w||^2 per unit free error) targets a quantity that is returned with the move;
  the right objective is <grad phi_e, delta_net(w)> with delta_net quadratic in w, a different operator (it contains f'' and the reversal).
  The ratio mu* / mu_g of `lift_wall.py` therefore does not measure what 10.18 said; its 200-step survivals under SGD are still a direct
  measurement of what a one-sided wall move leaves behind, which under an inexact (SGD) reversal includes a decaying first-order part.
- "A preconditioner widens the bounce and sums the lift over more modes" is unsupported after the correction (the drift, not Q, carries
  the lift); retracted to a conjecture.
- THEORY.md Theorem 55's even-order expansion is withdrawn (correction inserted before section 25); its variational lower bound stands.
10.18 measurement (2026-10-20 23:02; `$SCRATCH/kx_tests/lhz_node/wall.json`; SGD steady state 500 steps after 18k; probe 128, fast subspace 43
Ritz modes above 1.0, residual energy on it 0.001; population e_P on 512): one-sided wall moves, output change on the fast subspace (slow
share 0.000-0.044), sized by added fast error 0.1 x and 1 x the loss, designed (top of the mis-targeted operator, mu*/mu_g = 1.93) and GD's own
direction: immediate lift of e x1.17 / x2.78 (designed), x1.11 / x1.92 (GD's); of e_P x1.20 / x2.85, x1.13 / x2.25; loss x1.09 / x1.98 at the
move; after 200 SGD steps: loss / control 1.0000 (free error, Prop. A holds to 1e-4), survival of the lift 0.00-0.07 (the move's lift,
first and second order, returned; <grad phi_e, delta_net> ~ 0 for these directions), <e_P, r> / control 1.0000. Consistent with the audit:
free error exists and a one-sided move buys nothing with it.
10.15 result (2026-10-20 23:02; `$SCRATCH/kx_tests/lhz_node/r6_lift256.json`): probe 256, 10 lift steps of 0.05 along the unconstrained direction
under the projected fitter; the loss reached x3.36 of its start at step 1000 (the unconstrained direction's fast error, which the projection
forbids the fitter from removing while lift steps continue), recovered in the cooldown; against the control through the cooldown (A 6.2 ->
20): stock 2.6 -> 2.1 (held by the projection), loss H 1.034 -> 1.012, F_gamma 1.011 -> 1.005, converging to the control from above, never
below; the stopping rule never fired (the stock never relaxed). The run as the user specified ends +1.2 % on H. Closed, with 10.18's
audit as the reason: the lift of the stock is a first-order quantity the training reverses, and the error it added was partly held.
Node 60068955 released 23:04 after 3 h 15 min: rounds 1-7, the probe-size, whole-error and wall measurements.

### 10.19 The coupling matrix: which error learns the held features (designed 2026-10-20 23:20; `lift_couple.py`; predictions before the run)
[Truncated forms (first/second/third order) appear below; the framework without any truncation is 10.22, which supersedes every order-limited claim here. The measured numbers stand.]

From the net-displacement identity (10.18 audit): a move delta that creates error along the output direction u (u = (J J^T)^-1 J delta) and is
then fixed leaves, to second order, delta_net = delta_null - M_u delta - (1/2) J^T (J J^T)^-1 f''[delta, delta]; for a move along u's own feature
vector, delta = T J^T u, the surviving change of the kernel form of a direction e is
      Delta phi_e = -(4/N) T^2 <M_e J^T e, M_u J^T u> + (f'' term) = -(4/N) T^2 C_{eu} + ...,   C_{eu} = <M_e J^T e, M_u J^T u>.
C_{uu} = ||M_u J^T u||^2 > 0: fixing an error along u flattens u (the self-stabilisation at the edge is u = v_1, the first-order flow term -20
per unit step along the residual is the same flattening at first order); e is LIFTED by fixing u's error iff C_{eu} < 0 (level repulsion of
kernel forms; Cor. 38 is the eigenvalue version). The edge's action on e is -(eta/2)|d|^2 <grad phi_e, grad lambda_1> = -(eta/2)|d|^2 (16/N^2)
C_{e v_1}.
Measurement (one node; m5326, 4 GPUs, 1 h; the SGD steady state 500 steps after 18k, deterministic): probe X of 128 pairs; the fast Ritz
modes u_j of K (Lanczos from a random start, theta_j > 1, ~40 modes); held directions e (the probe's Krylov-slow part) and e_P (512-pair
population); a_e = M_e J^T e, b_j = M_{u_j} J^T u_j; the matrix C_{ej} = <a_e, b_j> and its cosines; then, on the 4 GPUs, wall moves delta = T J^T u_j
with the added fast error 0.3 x the loss for j = v_1, the most anti-coupled mode, the most positively coupled mode, and GD's own direction
(w = P_fast E), each followed by 200 SGD steps against the same control: the measured residue Delta phi_e (lifted - control at 200) against
the prediction -(4/N) T^2 C_{ej}, and e_P's response.
Predictions: (a) C_{jj} > 0 for every j (a norm; trivial, a check of the code); (b) C_{e v_1} < 0: the control's phi_e was flat over 3000 steps
while the first-order flow term along the residual is negative, so the second-order terms are net positive, which needs the edge term
positive, i.e. the top mode anti-coupled to e (a guess from the sign bookkeeping, not derived); (c) |cos(a_e, b_j)| < 0.3 for most j and
above 0.3 for a few (weak generic coupling); (d) the measured residue after 200 SGD steps matches -(4/N) T^2 C_{ej} in sign for the two
extreme modes and within a factor of 3 in size (the f'' term and SGD's inexact fix are the slop); the wall moves of 10.18, for which the
residue was 0-5 % of the immediate lift, had |C_{ew}| T^2 (4/N) below 0.05 of their first-order lift. Falsification: (d) fails if the residue's
sign disagrees with -C_{ej} for either extreme mode: the second-order identity is then not the mechanism and the "which error" question has
no answer at this order; (b) failing is a result, not a failure of the theory.

### 10.20 The model: error that is removed and error that learns (2026-10-20 23:35; merges the side chat's point 3 with the net-displacement identity)
[Truncated forms (first/second/third order) appear below; the framework without any truncation is 10.22, which supersedes every order-limited claim here. The measured numbers stand.]

Objects: residual E; features J^T u; M_u = grad^2 <u, f>; for a held direction e its LEVERAGE phi_e = (2/N) ||J^T e||^2 and its REMOVAL RATE
rho_e = <J^T e, J^T E> (the change of <e, E> per unit lr under -lr grad L, up to 2/N; the cross term of 10.12). A step delta creates error J delta
and changes features by M_u delta for every u.
CLAIM 1 (first order: created error learns nothing). The fit reverses the row-space part of delta exactly to first order, so every first-order
feature change that came with created error is undone; what survives at first order is grad phi_e . delta_null (output-free moves: capacity
0.012 of the unconstrained, 10.6; relaxed by the flow term, round 1). This is "error that just gets removed", all of it at this order.
CLAIM 2 (second order: fixed error learns by level repulsion). Error created along u by delta = T J^T u and fixed leaves delta_net = -T^2 M_u J^T u +
(1/2) J^T (J J^T)^-1 f''[delta, delta] + O(T^3); it flattens u (C_uu = ||M_u J^T u||^2 > 0) and changes phi_e by -(4/N) T^2 C_eu, C_eu = <M_e J^T e, M_u J^T u>.
Error along u LEARNS e iff C_eu < 0; second order in the amplitude; free iff u is fast (Prop. A). The edge's self-stabilisation is u = v_1 and
its action on e is -(eta/2)|d|^2 (16/N^2) C_{e v_1}. C is the complete description at this order and is measured in 10.19.
CLAIM 3 (gradient descent's own first-order term; the side chat's point 3). GD's step delta = -eta g is the fix, not a created error, so its
feature change is first order and enters rho_e directly:
      Delta rho_e = <M_e delta, J^T E> + <J^T e, M_E delta> + <M_e delta, M_E delta>
                  = -eta (2/N) [ <e, f''[J^T E, J^T E]> + <E, f''[J^T e, J^T E]> ] + eta^2 (2/N)^2 <M_e J^T E, M_E J^T E>.
For e = E the first bracket is the measured -20 per unit step (g^T M_E g > 0, 10.16): GD lowers its own removal rate at first order; the last
term is ||M_E delta||^2 >= 0 when e is the residual and ~0 when e is the slow part and the gradient is dominated by fast features. Q enters
the removal rate ONLY through <M_e delta, M_E delta>: that is why every designed lift raised phi_e without raising rho_e (probe 256: phi x3,
rho +11 %; the stock of rounds 2-6: leverage x2-5, removal rate of e_S below the control's), and why the whole-error direction is the one in
which second-order lift is removal rate.
CONSEQUENCES. (i) The quantity to target is rho_e summed over the error's directions, <E, K E> = sum_e rho_e (the side chat's point 4), not
phi_e; (ii) a preconditioner raises <E, (2/N) J P J^T E> at zero added error, so the bar for any feature-route method is SGD + preconditioner,
tuned against tuned; (iii) "unweighted" tr K rewards the gauge directions (10.17); (iv) the open signs: C_{e u} for the fast modes (10.19,
running) and the third-derivative bracket of Claim 3 for held e (two f'' products), which decides whether GD's own flow learns or unlearns the
held directions at first order.
Refinements to the side chat's points: its 2 ("Q >= 0 accumulating" in GD's own growth) is the second-order part of GD's NET path, fine; the
Q of any reversed move does not accumulate (the audit); its 1 and 4 stand; batch noise enters only as the eta^2 tr(grad^2 phi Sigma) term of
10.16's budget, a source, not the mechanism.
10.19 result (2026-10-20 23:32, job 60078978, m5326, 4 GPUs, 12 min; `$SCRATCH/kx_tests/couple_node/{matrix,m_v1,m_anti,m_pos}.json`; the first
move runs had the control and the lifted run on different data in their first 100 steps, a flaw fixed in `lift_couple.py` before the
reruns; the GD-direction move failed on a shape error, fixed after; `lift_horizon.py` and `lift_wall.py` carry the same stream flaw at the
~1 % level, which does not change their conclusions):
THE MATRIX (SGD steady state, probe 128, 43 fast modes theta 1.0-221, e the probe's held direction, e_P the 512-pair population's, cos(a_e, a_P)
= 0.969): cos(a_e, b_j) ranges -0.064..+0.224, mean +0.09, NONE above 0.3 in magnitude; the top mode v_1: cos +0.046 (C_{e v_1} = +2.7e13 > 0);
the most anti-coupled mode is j = 39 (theta 2.6, cos -0.064), the most coupled j = 8 (cos +0.224). Against e_P the same picture (range
-0.053..+0.237, top mode +0.036).
THE RESIDUES (added fast error 0.3 x the loss, 200 SGD steps, control on the same stream): v_1: immediate lift x1.025, residue of phi_e +1.5e-7
against predicted -1.0e-7 (both 4e-5 of ell^2: zero); mode 8: x1.222 immediate, residue +3.4e-7 against predicted -3.0e-6 (both below 1e-3 of
ell^2: zero at the resolution); mode 39: x1.258 immediate, residue +1.21e-4 (3.4 % of ell^2) against predicted +3.2e-5, sign right, 4 x larger,
of which the slowly fixed first-order part (theta 2.6 at lr 5e-3: exp(-2.6) = 7 % of the immediate 9.1e-4 still unfixed at 200 steps, 6.6e-5)
accounts for the difference; loss / control 1.0015 (its error not yet free at 200 steps).
Scored: (a) trivial; (b) FAILED: C_{e v_1} > 0, the edge's drift flattens the held direction slightly rather than lifting it; (c) half: all
couplings weak, none above 0.3; (d) held for the anti-coupled mode (sign and size once the unfixed first-order part is added), unresolvable at
the noise level for the coupled mode (both prediction and measurement below 1e-3 of ell^2).
READING. Claim 2's channel exists and the identity describes it (mode 39), but at this state it is weak everywhere: |cos| <= 0.22, the
second-order residue of a move carrying 30 % of the loss as fast error is at most 1 % of e's leverage, and the top mode, the one the edge
bounces, is slightly on the wrong side. Feature learning of the held direction by plain SGD (+30 % leverage over 2200 steps in the control)
is therefore NOT the second-order residue of the fast error's removal; by elimination it is Claim 3's first-order term along the control's
own path (sign for held e unmeasured: the bracket <e, f''[J^T E, J^T E]> + <E, f''[J^T e, J^T E]>) and the noise term eta^2 tr(grad^2 phi_e
Sigma) of 10.16. Those two are the next static measurement (a few f'' products and ~8 batch gradients), and together with 10.19 they close
the per-step budget for phi_e; nothing in 10.19 points to a fast mode whose bouncing would learn the held direction.

### 10.20, the series form (2026-10-20 23:45, at the user's request: no truncations; the claims above are the first coefficients)
[Truncated forms (first/second/third order) appear below; the framework without any truncation is 10.22, which supersedes every order-limited claim here. The measured numbers stand.]

STATE FUNCTION, exact. For any direction e and any net displacement delta_net,
      phi_e(theta + delta_net) - phi_e(theta) = (2/N) [ 2 <J^T e, Delta J^T e> + ||Delta J^T e||^2 ],
      Delta J^T e = sum_{k >= 1} (1/k!) grad^{k+1} <e, f> [delta_net^k, .]
(the stage identity with the full feature change; Cross + Q exactly at all orders; M_e delta is the k = 1 term). Everything about "which
error learns" is a statement about delta_net, which is itself a series in the move delta.
SERIES A (exact fit). The fit returns the fast outputs: P_fast f(theta + delta_net) = P_fast f(theta), i.e.
      sum_{k >= 1} (1/k!) P_fast f^{(k)} [delta_net^k] = 0,   delta_net = sum_{k >= 1} delta^{(k)},
solved order by order with the pseudoinverse J^T (J J^T)^-1 on the fast subspace: delta^{(1)} = the part of delta with no fast output change
(Claim 1); delta^{(2)} = -M_u delta - (1/2) J^T (J J^T)^-1 f''[delta, delta], u = (J J^T)^-1 J delta (Claim 2; C_eu is the coefficient of delta^{(2)} in the
k = 1 term of the state-function series); delta^{(k)}: P_fast J delta^{(k)} = -(the products of f^{(2)}, ..., f^{(k)} with delta^{(j)}, j < k, at total order k).
SERIES B (gradient descent; no exact fit). Phi_tau the training map over the next integrated lr tau:
      phi_e(Phi_tau(theta + delta)) - phi_e(Phi_tau(theta)) = sum_{k >= 1} (1/k!) D^k (phi_e o Phi_tau) [delta^k],
k = 1: grad phi_e . D Phi_tau delta, D Phi_tau = exp(-tau grad^2 L) with the Hessian frozen (Prop. 29; round 1's direction); k = 2:
(1/2) delta^T grad^2 (phi_e o Phi_tau) delta, which contains the transported Q and third-derivative terms and grad phi_e . D^2 Phi_tau [delta, delta],
the curvature of the flow along the move (at the edge: the self-stabilisation drift); k >= 3: the higher derivatives of the flow map, the
Dyson series of THEORY section 16 applied to phi_e. Series A is the tau -> infinity limit of series B on the fast modes with the slow modes
frozen. Along the control's own trajectory delta is GD's own step and series B is the per-step budget of 10.16 (flow, edge, noise terms)
without truncation.
MEASURED, in these terms: the k = 1 term of series A is reversed (93-100 % return); the leading coefficient of its k = 2 term, C_eu, is
within +-0.22 in cosine for every fast mode and matches the resolvable residue (10.19); nothing in series A reachable with a move carrying
30 % of the loss exceeds 1 % of phi_e. The +30 % of phi_e under plain SGD is in series B along the control's path: the first-order
third-derivative contraction with the error and the second-order noise term, unmeasured.

### 10.21 No fast/slow split (2026-10-20 23:55, the user's objection): the continuous forms of Prop. A and series A

The theory has no threshold: Theorem 19 weights mode j by exp(-lambda_j A), Prop. 29's linearised flow is exp(-tau grad^2 L). The split
("walls / floor", P_fast, "free / held") entered in 10.18 as shorthand and in series A's fibre condition as the model of the exact fitter,
whose Krylov reach is a property of the instrument, not of training. Continuous forms, which replace them:
- COST of created error: output change of energy c_j on mode j costs c_j exp(-2 lambda_j A_rem) at the end of the schedule: one weight per mode
  from 1 to 0, no classes.
- REVERSAL of its feature change: under the linearised flow with the Gauss-Newton Hessian G = (2/N) J^T J (same nonzero spectrum as K), a move's
  component on mode j decays as exp(-lambda_j tau), so the first-order feature change it carried survives with the weight exp(-lambda_j tau):
  THE SAME weight the error itself survives with. Hence, at first order, the feature change attached to created error outlives the error by
  exactly nothing, mode by mode, at every lambda; what outlives the error is only the kernel-of-J part (the lambda = 0 end of the continuum;
  its capacity, measured at a threshold in 10.6, is a tail integral). The residual Hessian M_E in grad^2 L couples modes and is the one
  quantitative correction (round 1: the flow-map direction's survival against the kernel-only prediction).
- Series A with P_fast is the exact-fitter instrument; series B (the flow map at every tau) is the continuous statement and contains it as a
  limit. The coupling matrix C_eu is per mode and unchanged; "free" for a mode u means exp(-2 lambda_u A_rem) small, a number, not a class.
The model of 10.20 reads, without the split: error that is removed and error that learns are not two kinds but the two ends of one weight on
each mode's share of the same displacement.
10.21, exact form (2026-10-21 00:05; replaces "at first order" above). Delta(t) = the difference between the trajectories from theta + delta and
from theta under the same flow theta' = -grad L. By the mean-value form of the gradient, exactly,
      d Delta / dt = -Hbar(t) Delta,   Hbar(t) = int_0^1 grad^2 L(theta(t) + s Delta(t)) ds,   Delta(tau) = Texp(-int_0^tau Hbar dt) delta,
all orders in delta and in the network; likewise the surviving error is Jbar Delta(tau) and the surviving feature change is grad-bar phi_e .
Delta(tau), with Jbar and grad-bar phi_e the segment-averaged Jacobian and kernel-form gradient. Hence the error and the feature change a
move carries are two linear images of ONE transported displacement, and the feature change that outlives its error is exactly
      grad-bar phi_e . P_{ker Jbar} Delta(tau).
The frozen Gauss-Newton Hessian keeps the row space and the kernel of J separate, so in that model nothing outlives its error (the per-mode
exp(-lambda_j tau) picture, exact there); what moves displacement into ker Jbar is the non-Gauss-Newton part of Hbar (the residual Hessian
and above, averaged along the path). That rotation is the exact mechanism of lasting feature change from a move; the flow-map direction
of 10.9 exploits it; its size at this state is the measured survivals (0.35-0.81 for the flow-map directions, < 0.07 otherwise).


### 10.22 The framework without truncation (2026-10-21 00:15; supersedes every order-limited statement in 10.16-10.21; nothing below is an approximation)

Objects. Weights theta in R^P; outputs f(theta) in R^N on a batch; residual E = f - Y; J = df/dtheta; K = (2/N) J J^T; for a unit output
direction u: its feature vector J^T u = grad <u, f>, its kernel form phi_u(theta) = (2/N) ||J^T u||^2, its removal rate rho_u(theta) = <J^T u, J^T E>;
g = grad L = (2/N) J^T E. All statements hold for the actual network, every derivative included.

(1) CHANGE OF A KERNEL FORM UNDER ANY DISPLACEMENT, exact. For any delta,
      phi_e(theta + delta) - phi_e(theta) = (2/N) [ 2 <J^T e, D> + ||D||^2 ],   D = J^T e (theta + delta) - J^T e (theta),
with D the full change of the feature vector (no series needed to state it; its Taylor series, if written, is sum_{k>=1} (1/k!) grad^{k+1}<e,f>[delta^k, .]).
Along any path theta(t), phi_e(T) - phi_e(0) = int_0^T grad phi_e(theta(t)) . theta'(t) dt, exactly; under theta' = -eta P grad L this is
-eta int <grad phi_e, P grad L> dt. Over discrete steps it is the sum of (1) per step. These two forms carry everything: reversal, drift, noise.

(2) CHANGE OF A REMOVAL RATE, exact. rho_e' - rho_e = <J'^T e, J'^T E'> - <J^T e, J^T E> with J' = J(theta + delta), E' = E + f(theta + delta) - f(theta):
      = <D_e, J^T E> + <J^T e, D_E> + <D_e, D_E> + <J'^T e, J'^T (f(theta + delta) - f(theta))>,   D_u = J'^T u - J^T u,
the three feature terms at the old residual and the term from the residual's own change (the removal itself).

(3) THE TRANSPORTED DISPLACEMENT, exact. Two trajectories of the same flow theta' = -grad L from theta and from theta + delta differ by
Delta(t) with d Delta / dt = -Hbar(t) Delta, Hbar(t) = int_0^1 grad^2 L(theta(t) + s Delta(t)) ds (mean-value form), so
      Delta(tau) = Texp( -int_0^tau Hbar(t) dt ) delta.
The surviving error is Jbar Delta(tau), the surviving feature change is grad-bar phi_e . Delta(tau) (segment-averaged Jbar, grad-bar), and
the feature change that outlives its error is grad-bar phi_e . P_{ker Jbar} Delta(tau). What moves displacement into ker Jbar is the part of
Hbar beyond (2/N) J^T J (the residual Hessian and all higher derivatives, averaged along the path); with Hbar = (2/N) J^T J frozen, row space and
kernel stay separate and nothing outlives its error. For discrete steps replace the flow by the composition of step maps; the statement is
the same with Hbar the segment-averaged Hessian of each step.

(4) COST OF CREATED ERROR, exact (Theorem 19). An output change c added at time t_0 contributes Texp(-int_{t_0}^T K(t) dt) c to the residual at T
(the chain's time-ordered exponential with K along the path; the rotation remainder is the chain's correction to the frozen form), and its
cost in the loss at T is the energy of that vector plus its cross term with the rest of the residual. With K frozen this is sum_j c_j^2
exp(-2 lambda_j A); no classes of modes anywhere.

(5) A MOVE, FIXED. Fixing by the flow is (3). Fixing by an exact fit of the outputs on a subspace S of output space (the instrument of
10.6-10.8) is the fibre condition P_S f(theta + delta_net) = P_S f(theta), an exact implicit equation for delta_net; its Taylor coefficients
are the delta^{(k)} of 10.20 and C_eu is the leading coefficient of (1) evaluated on delta_net; the exact object is (1) on the exact delta_net.

(6) THE EDGE, exact. Over two steps theta_{k+2} - theta_k = -eta [grad L(theta_k) + grad L(theta_{k+1})]; the change of any kernel form is (1)
with D taken between theta_k and theta_{k+2}. "The drift" is this two-step net displacement; the formula -(eta/2)|d|^2 grad lambda_1 is its
leading Taylor coefficient under the period-2 hypothesis (Damian-Nichani-Lee), not the statement.

(7) NOISE, exact. Over the batch distribution, E[phi_e(theta + delta) - phi_e(theta)] = E[(2/N)(2 <J^T e, D> + ||D||^2)] with D the full feature
change of the batch step; eta^2 tr(grad^2 phi_e Sigma)/2 is its leading coefficient.

(8) PRECONDITIONERS, exact. A metric P changes the step to -eta P g: the output change is f(theta - eta P g) - f(theta) (leading coefficient
-eta K_P E, K_P = (2/N) J P J^T), the feature change is (1) with delta = -eta P g, and the run's feature learning is (1)'s path integral
-eta int <grad phi_e, P grad L> dt along P's own trajectory. A metric improves lasting feature learning of e exactly to the extent that its
trajectory's displacement has a component in ker Jbar along grad-bar phi_e, by (3).

(9) WHAT IS MEASURED. Every number in 10.6-10.19 is a value of one of (1)-(8): the survivals are grad-bar phi_e . Delta(tau) / (the move's
own (1)); the coupling matrix is the leading coefficient of (5); the probe-256 cross term is (2) with the residual's change removed; the
budget of 10.16 is (1) per step split by the origin of the displacement. The theory has no fast/slow split, no truncation and no projector;
the exact fitter's projector is the instrument's.


### 10.23 Independent audit of 10.16-10.22 (2026-10-21 00:30; an adversarial agent, numpy checks on a 2-layer toy net; corrections applied)

WRONG, corrected:
1. Series A's second-order term (10.19, 10.20 Claim 2, 10.20 series form; three mutually inconsistent signs). The fibre condition fixes only
   the fast-row-space part of delta^{(2)}; the null-space part, which is the whole surviving displacement, is set by the FIT'S PATH. A
   one-shot post-move pseudoinverse gives delta_net^{(2)} = -(I - P) M_u delta + J^T G^-1 (f''[delta, J^T u] - (1/2) f''[delta, delta]) (the variation of
   (J J^T)^-1 contributes: it projects M_u delta onto the null space and flips the f'' sign), and that step is not a converged fit. A CONVERGED
   Gauss-Newton fit of delta = T J^T u gives
         delta_net = -T^2 (I - P_row,fast) M_u J^T u + O(T^3),   no f'' term;
   a gradient-descent fit at step eta gives, per eigenmode u_j, the coefficient c_j = 1/(2 - eta lambda_j) (1/2 for gradient flow, 1 for one
   Newton step; lambda_j/(lambda_j + lambda_k) on the (j, k) cross terms in the flow limit). Toy: GN ratio 0.99-1.00, cosine 0.9996+; flow
   ratio 0.497; the notes' formula cosine 0.71-0.92 with the truth. In 10.22's language: the leading coefficient of (5) is
   -c_u T^2 (I - P) M_u J^T u, path-dependent through c_u.
2. Claim 2 / 10.19's coupling. Delta phi_e = -(4/N) c_u T^2 <(I - P) M_e J^T e, M_u J^T u>: the 4/N is right, the coupling must be PROJECTED off the
   fast row space (toy: 4-13 % of the norm), and c_u = 1/(2 - eta lambda_u) is 0.50-1.1 at the measured eta lambda (lr 5e-3, Ritz 1-221), not
   1. Rescored: mode 39's residue is 8 x the corrected prediction, not 4 x; the unfixed first-order part accounts for 63 % of the gap; (d) "within
   a factor of 3" was NOT met. "C_uu > 0 hence fixing u flattens u" stands with the projected norm.
3. The Theorem 55 correction's drift. Factor: with d the full step the oscillation-induced drift is -(eta/4)|d|^2 grad^3 L[d-hat, d-hat] (the
   -(eta/2) was Damian-Nichani-Lee's per-step form with the half-amplitude replaced by the full step; numerically confirmed). Incomplete: the
   per-period displacement also contains the ordinary descent -2 eta grad L(c), which is the "-20 per unit step" first-order term, not O(|d|^4).
   Identification: the edge oscillates along the top eigenvector u of grad^2 L (weight space); grad^3 L[u,u] = grad lambda_max(grad^2 L), equal to
   grad phi_{v_1} only in the Gauss-Newton approximation, the M_E part adding (2/N)(J^T f''[u,u] + T_E[u,u]) of the same order. "iff" holds only up
   to the rotation term O(eta^2 |d|^4). The "-rot_k" in the lower bound is spurious. THEORY.md's block corrected accordingly.
4. Claim 3's second order. Delta rho_e at fixed E has, at O(eta^2), also (1/2)<T_e[delta,delta], J^T E> + (1/2)<J^T e, T_E[delta,delta]> (third
   derivatives), of the same order as <M_e delta, M_E delta>; "Q enters the removal rate only through <M_e delta, M_E delta>" is NOT established.
   For e = E: Delta rho_E = -eta N g^T M_E g + O(eta^2); the "-20" is the lift of phi_{E/||E||} per unit step length, a different normalisation
   (sign agrees). 10.22 (2) is the exact form and is unaffected.
5. Theorem 54's normalisation: |g_v|^2 = phi_v / n (not phi_v); d^T grad^2 phi d = (2/n)|S(v) d|^2 + 2 <g_v, T(v)[d,d]>; Theorem 55's Q should be
   |S(v_1) d|^2 / n. Corrected in THEORY.md.
6. The sign of the first term of delta_net in the 10.18 AUDIT block (should be -M_u d); the three versions of delta_net are superseded by 1.
7. Theorem 12 as used: "lift is a state function" is the definition of phi_v(theta) = v^T K(theta) v; Theorem 12 is that fact as a telescoping
   sum. The uses are consistent with it FOR A FIXED e; the held direction e = E_gamma / ||E_gamma|| and v_1 move with theta, which nothing in
   10.18-10.22 accounts for. (Open.)
8. The edge term (16/N^2) C_{e v_1}: the arithmetic is right; it inherits 3 (eta/4, grad lambda_max(grad^2 L), the missing descent term).
9. 10.19's C_uu should be the projected norm; prediction (b) applied an edge formula to an SGD control at eta lambda_1 ~ 1.1, not at the edge.
VERIFIED: the Theorem 55 withdrawal (no d-dependence of the frozen form over a period; the variational lower bound); Prop. A's exp(-2 lambda A)
(dE/dt = -K E with K = (2/N) J J^T; energies exp(-2 lambda A)); rho_e and its fresh-batch form <J_S^T e, g_B>; grad phi_u = (4/N) M_u J^T u, Cross
and Q as in section 25; <M_e a, b> = <e, f''[a, b]> and Claim 3's first-order rewriting; Claim 1 (delta^{(1)} = the no-fast-output-change part);
the exact state-function form; the 16/N^2 arithmetic; Prop. 29 as a Lyapunov statement.
STATUS AFTER THE AUDIT. The exact framework of 10.22 stands with (5) and (6) read through corrections 1 and 3: the lasting displacement of a
fixed move is -c_u T^2 (I - P) M_u J^T u + O(T^3) with c_u set by the fitter's path, which is 10.21's statement (the non-Gauss-Newton part of
the averaged Hessian rotates displacement into ker J) with its coefficient now known; the measured couplings of 10.19 were unprojected and
unscaled and are to be recomputed with (I - P) and c_u before any sign is read from them; the "which error learns" answer is unchanged in
form (projected coupling, second order in the amplitude, free when fast) and weaker in evidence (the one quantitative check missed by 8 x).

### 10.24 The tilt preconditioner: a test of the rotation mechanism (designed 2026-10-21 00:50; `lift_sgd.py` MODE=tilt; predictions before the run)

From 10.21-10.23: a row-space displacement x present while the residual E is being fixed is rotated into the kernel of J by the residual
Hessian, d_last = -c (I - P) M_E x (c the exposure, 1/(2 - eta lambda) per mode for a fit of its own error, ~1/lambda for a displacement the
existing residual acts on), and only d_last outlives the error. Its effect on a direction e's kernel form is <grad phi_e, d_last> = -c (4/N)
<a_e, (I - P) M_E x>, a_e = M_e J^T e. THE TILT: add to every step the row-space displacement
      x = -s y,   y = P M_E (I - P) a_e,   s = rho eta ||g|| / ||y||,
so that the lasting lift per unit exposure is +c s (4/N) ||y||^2, a norm: positive in sign by construction. No threshold: P and I - P are the
smooth flow-map pair, (I - P) v := Phi_tau v = exp(-tau G) v with G = (2/N) J^T J on the batch and tau = eta x 100 (what survives 100 steps of
removal), P v := v - Phi_tau v; Phi_tau by a 12-step Lanczos (series B's k = 1 operator). Two choices of e: the current batch residual's own
direction (e = E / ||E||: the whole error, a_E = M_E J^T E, everything on the training batch, refreshed every 10 steps) and the FIXED scoring
direction e_S (a_S = M_{e_S} J_S^T e_S on S: the cleanest test of the theory, since 10.22 is a statement about a fixed direction; "teaching to the
test" on purpose). Cost ~6 passes per step. Kept on through the cooldown.
Run: 18k, SGD 5e-3, 1500 held + 3000 at 2.5e-3, scoring as 10.8; arms: control; tilt e = E, rho 0.5; tilt e = E, rho 1; tilt e = e_S fixed, rho
0.5. Diagnostics at the start of each tilt arm: ||y|| / ||g||, cos(y, g), ||(I - P) a_e|| / ||a_e|| (the kernel share of the leverage gradient),
and GD's own first-order term <a_e, g>.
Predictions: (a) the fixed-e_S arm's leverage of e_S exceeds the control's by x1.3 at step 1500 and keeps rising through the cooldown (the
lasting lift is a sum of non-negative terms; the control's own growth is +30 % over 2200 steps); (b) the loss on S stays within 2 % of the
control's at rho 0.5 and 5 % at rho 1 (the tilt's output change is removed within ~100 steps by construction of P); (c) the e = E arms raise the
residual's kernel quotient above the control's by >= 10 % by step 1500 (weaker: e moves with theta, the audit's open item); (d) end of the
cooldown: held-out loss 1-3 % below the control if (a) and (c) hold, within 1 % otherwise. Falsification: (a) fails if the e_S leverage ratio
is below 1.1 at step 1500: then the rotation coefficient c is too small in practice (the tilt's displacement is removed before M_E has
rotated it) or M_E's non-Gauss-Newton rotation is negligible at this state, and the mechanism, though derived, does not carry a method.
10.24 result (2026-10-21 01:02, job 60080-series tilt_node, m5326, 4 GPUs; the tilt arms ran at 3 s/step, four times my estimate, so the
held phase finished and the cooldown did not; node released at step 1500; `$SCRATCH/kx_tests/tilt_node/*.json`). Arm / control at step 1500
(end of the held phase), with the trajectory of the fixed-e_S arm's leverage at 250-1500: 1.75, 1.80, 1.79, 1.76, 1.66, 1.58:

| arm | leverage of e_S | loss S | loss H | F_gamma | <e_S, r> | removal rate of e_S error, arm / control | residual's kernel quotient, arm / control |
|---|---|---|---|---|---|---|---|
| tilt, fixed e_S, rho 0.5 | 1.579 | 1.0040 | 1.0055 | 1.0014 | 0.998 | -1.03 / +0.36 | 0.180 / 0.173 |
| tilt, whole error, rho 0.5 | 1.010 | 1.0007 | 1.0011 | 1.0000 | 1.000 | +0.43 / +0.36 | 0.221 / 0.173 |
| tilt, whole error, rho 1 | 1.024 | 1.0008 | 1.0015 | 1.0000 | 1.000 | +0.41 / +0.36 | 0.254 / 0.173 |

Diagnostics at the first refresh: kernel share of a_e 0.17-0.21; cos(y, g) +0.50 / +0.62 (whole error) and -0.12 (fixed e_S).
- (a): the number held (1.58-1.80 > 1.3) and "keeps rising" FAILED: the stock reached 1.8 by step 500 and declined to 1.58 by 1500: a steady
  state of the tilt's per-step rotation against SGD's own flow term, which grows with the stock (the measured removal rate along e_S,
  -1.0 against +0.4, is that term: the lifted feature vector points against the training gradient). (b) held (loss within 0.6 %). (c) FAILED
  through step 1250 (quotient at or below the control's); at step 1500 the whole-error arms' quotient is above the control's (0.22-0.25 vs
  0.17), one point, after five at or below: not a separation. (d) not reached; by the removal rate it would not have been met.
- The guaranteed sign of 10.24 (positive lasting lift of the fixed direction) is confirmed; the link from that quantity to the loss is where
  the proposal was wrong: phi_e is the removal rate only for gradient flow on the batch that defines e; under SGD on fresh data the rate is
  the cross term <J^T e, J^T E_B>, which the tilt LOWERED. This was known from 10.12 before the tilt was proposed; the proposal's guarantee was
  true and about the wrong quantity. The whole-error arms are inert because the target direction moves with every batch (the audit's open
  item 7) and the deposits do not add.
- A guarantee of the same kind for the removal rate itself exists on paper (a_e -> grad rho_e = M_e J^T E + M_E J^T e gives a lasting change
  of rho_e of +c s ||P M_E (I - P) grad rho_e||^2 on the batch where E is measured) and does not settle the two things that decided today's
  runs, the batch residual against the population's and the size against SGD's own flow term; both are measurements to make before any
  proposal, as the user required.
