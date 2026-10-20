# Regression in the state's RKHS and the learning of new kernel functions, for a multi-layer network (2026-10-20)

Status: theory only; nothing run. Conventions as in LIFT_OBJECTIVE.md. The purpose is to say, in the chain's terms, what "regression on
the learned functions" and "learning new kernel functions" are for a network of several layers, where the one-layer RKHS picture (fixed
features, kernel regression) is the boundary case, and to show that the three kinds of displacement of LIFT_OBJECTIVE 5-6 and the
discussion after it (the fit's own, the loss-opposed, the output-invisible) are three faces of one coupled system rather than three
processes.

## 1. The state's RKHS

Network f(x; theta) with parameter tensors theta_1, ..., theta_L. The FEATURES at the state theta are the functions
psi_k(x) = d f(x) / d theta_k, one per parameter, and the TANGENT SPACE T_theta is their span in function space. The training kernel on
the data is K_theta = (2/N) sum_k psi_k psi_k^T, and the RKHS of K_theta is T_theta with the norm

    ||h||_theta^2 = min { ||v||^2 : h = sum_k v_k psi_k } = sum_j <h, u_j>^2 / lambda_j

(u_j, lambda_j the eigenfunctions and eigenvalues of K_theta on the data). A function is cheap in H_theta when it lies along the
large-eigenvalue eigenfunctions. The held rough error E_gamma = gamma (K + gamma)^-1 E is the part of the residual that is EXPENSIVE in
H_theta: the part on eigenvalues below gamma, whose representation costs norm ||E_j||^2 / lambda_j.

By layer: with h_l = W_l a_{l-1}(x) and a_l = sigma(h_l), the features of layer l factor as

    psi^{(l)}(x) = B_l(x) a_{l-1}(x)^T,   B_l = d f / d h_l   (the backward signal),   a_{l-1}   (the forward activation),

so the kernel is a sum of layer kernels, each the product of a backward and a forward kernel,

    K_theta = sum_l K^{(l)},   K^{(l)}(x, x') = (2/N) (B_l(x)^T B_l(x')) (a_{l-1}(x)^T a_{l-1}(x')),

and H_theta is the sum of the layer RKHSs (norm = the infimum over decompositions h = sum_l h_l of sum_l ||h_l||^2_{(l)}).

## 2. Regression: the stage at a frozen state

Gradient flow on the loss with the features held fixed is kernel gradient descent in H_theta: after time tau the residual is
exp(-tau K_theta) E, and its limit is the minimum-H_theta-norm interpolant of the residual on the data. The exact kernel step
(Gauss-Newton; the per-mode line; LIFT_STEP 12's fit step) is that interpolant, reached in one step, valid inside the Taylor radius. The
Euler step with ell = eta lambda_j > 1 overshoots it on the fast eigenfunctions (the bounce). All of section 2 is the one-layer RKHS
theory, and it is exact for a network whose features do not depend on theta: a network linear in its parameters, or one in which only
the last layer trains. For such a network H_theta is fixed for all time, the held rough error drains at its initial leverage forever,
and spectral bias is a theorem rather than a tendency.

## 3. New kernel functions: the stage identity read in function space

A displacement delta changes the features to first order by

    d psi_k = f''[ e_k, delta ] = sum_j (d^2 f / d theta_k d theta_j) delta_j ,

a NEW FUNCTION for each k; the next stage's tangent space is the span of psi + d psi. The stage identity K(t + alpha) - K(t) = Cross + Q
(THEORY 8) is this change read on the kernel:

    Cross = (2/N) (psi d psi^T + d psi psi^T)      the existing functions rotated and rescaled by their overlap with the new ones,
    Q     = (2/N) d psi d psi^T                     the Gram matrix of the new functions themselves.

For a network linear in theta, f'' = 0 and both vanish: section 2 is all there is. For a network of several layers the second derivative
is nonzero ACROSS tensors (f is multilinear in the layer weights up to the nonlinearities) and, within a tensor, only through the
curvature of the nonlinearity that follows it (zero for piecewise-linear activations). In the layer factorisation:

- a displacement delta_j in layer j < l changes the forward factor of every later layer, d psi^{(l)} = B_l (d a_{l-1})^T: layer l
  acquires new functions with the same backward signal and new activations;
- a displacement delta_j in layer j > l changes the backward factor of every earlier layer, d psi^{(l)} = (d B_l) a_{l-1}^T: layer l
  acquires new functions with the same activations and a new backward signal;
- a displacement in layer l itself changes psi^{(l)} only through sigma'' at the layer's own pre-activation.

So, in one sentence: **the regression step of one layer is the feature-learning step of every other layer.** That is the whole
difference between one layer and many, and it is why the three pieces are connected in practice. The fit moves theta_j to reduce the
residual in H^{(j)}; that same move creates new functions in every H^{(l)}, l != j; the next stage regresses on those. The chain is the
bookkeeping of this coupling, stage by stage, and it never separates the two: a stage's regression is Cross + Q of the next stage.

## 4. The lift of a direction, and why the held direction is learned last

The leverage of a unit output direction e is its overlap with the features, ell^2(e) = (2/N) sum_k <e, psi_k>^2 = (2/N) ||J^T e||^2.
Under a displacement delta,

    d ell^2(e) = (4/N) sum_k <e, psi_k> <e, d psi_k>  +  (2/N) sum_k <e, d psi_k>^2  =  Cross_e + Q_e ,

and sum_k <e, d psi_k> e_k = M_e delta: the k-th component of M_e delta IS the overlap of the new function created in parameter
direction k with e. So the first-order lift of e is the overlap of the new functions with e WEIGHTED BY THE OLD OVERLAP, and the
second-order lift is the new functions' own energy along e. Two consequences:

- **First-order feature learning is proportional to leverage.** A direction the features already reach is lifted at first order by
  any displacement whose new functions overlap it; a held direction, with <e, psi_k> ~ 0 for all k, gets only Q_e, second order in the
  displacement. This is the spike (THEORY 8-10) stated in RKHS terms: the fit's own feature learning enlarges what the features already
  reach, and the held rough error is held because its lift starts one order later. It is also why the gradient, whose displacement is
  the fit's, lifts the held direction only incidentally (LIFT_STEP 11).
- **New functions along a held direction must come from other layers.** By section 3, <e, d psi^{(l)}_k> for a held e is nonzero only
  through the cross-layer second derivative: the activations or the backward signals of layer l must change, by a displacement in
  another layer, in a way that points along e. The Taylor radius bounds that displacement per stage, and the fit returns it unless it
  lowers the loss or leaves the output alone (LIFT_OBJECTIVE 5-6). So the held direction is learned only by the cross-layer new functions
  of displacements the loss does not take back.

## 5. The output-invisible moves in RKHS terms: norm change without new functions

A continuous symmetry of f (for a homogeneous sigma: W_l -> c W_l, W_{l+1} -> W_{l+1} / c) leaves f, every h_m for m > l and every
backward signal above l unchanged, scales a_l by c and B_l by 1/c, and therefore scales K^{(l+1)} by c^2 and K^{(l)} by 1/c^2. The span
of H_theta is unchanged; its norm is not: the same function is cheaper in one layer's RKHS and dearer in the neighbour's. So the
gauge moves the kernel's eigenvalues, not its eigenfunctions, by shifting weight between adjacent layer kernels. A direction e is
lifted by the gauge exactly when its overlap is unevenly distributed across the layers: with ell^2_l(e) = (2/N) ||d phi / d theta_l||^2
the per-layer leverage profile of e, the rescaling above changes ell^2(e) by (c^2 - 1) ell^2_{l+1}(e) + (1/c^2 - 1) ell^2_l(e). Weight
decay drives c toward balanced layer norms regardless of e; the lift objective of LIFT_OBJECTIVE (6), restricted to the gauge, drives it
toward the layers that carry the held direction. The share r of LIFT_OBJECTIVE (7), on the symmetry directions, is a statement about
how uneven the held direction's layer profile is. That profile is one J^T product split by tensor; it is not measured.

## 6. Summary of the correspondence

| chain / paper | RKHS reading, multi-layer |
|---|---|
| stage at a frozen kernel; exact kernel step; Euler bounce | kernel regression in H_theta; its minimum-norm interpolant; overshoot on the fast eigenfunctions |
| held rough error E_gamma | the part of the residual that is expensive in H_theta (eigenvalues below gamma) |
| stage identity, Cross and Q | existing functions rotated and rescaled; the Gram matrix of the new functions d psi = f''[., delta] |
| f'' = 0 (one layer, or linear in theta) | fixed RKHS; spectral bias as a theorem |
| cross-layer second derivative | the regression step of layer j is the feature-learning step of layer l != j |
| spike; held direction lifted at second order | first-order feature learning is proportional to the current leverage |
| M_e delta | the overlaps of the new functions with e |
| output-invisible moves (gauge) | norm change of H_theta without new functions: weight shifted between adjacent layer kernels |
| r(theta), on the symmetry directions | the unevenness of the held direction's per-layer leverage profile |
