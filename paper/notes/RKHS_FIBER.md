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
