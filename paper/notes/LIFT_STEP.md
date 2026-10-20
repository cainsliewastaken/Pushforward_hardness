# The lift step: growing the kernel along the held rough error on purpose (proposal, 2026-10-19; nothing run)

Status: **tested and rejected at one checkpoint (2026-10-19, section 8).** The one-checkpoint measurement (`optimizer/lift_probe.py`,
login20 GPU, seeds 3 and 4, ~85 s each) fails the kill readout: outside the resolvable top the residual Hessian of the held direction
has no direction that lifts it appreciably better than the gradient direction does (lift efficiency 1.17 and 0.53 against a
threshold of 10). Sections 1-7 are kept as the record of the design and its reasons. Nothing has been trained. Written after reading the whole optimizer record (PER_MODE_OPTIMIZER_FINDINGS.md, STABLE_PER_MODE_OPTIMIZER.md 9-19,
KALMAN_PLAN.md, OPTIMIZER_THEORY.md, LIFT_GRADIENT.md, LOOKAHEAD_THEORY.md, COLLECTIVE_RULE.md, THEORY.md 8-24) and the raw
frontier-probe output (`$SCRATCH/frontier/fp_s{3,4}.json`, whose R3 part was never written into a note). Terms as in THEORY.md;
the new names are defined in THEORY.md section 25. Numbers are the Swin on 2D turbulence at the SOAP 24k checkpoints unless stated.

## 1. What the record says, read as one statement

Every optimizer tried so far is a first-order step: a function of the current Jacobian applied to the current residual (SOAP's
step in its basis, the exact top, the polynomial in G or in S, the EKF, Muon, the Kalman momentum). The chain says what such a
step can and cannot do, and the record confirms it point by point:

1. **Most of the error is where no first-order step reaches.** 57-70 % of the residual's energy lies below 1e-5 x the top
   eigenvalue of the kernel, for P = I, diag(G)^-1/2 and diag(G)^-1 alike (13.1). Any preconditioner P gives the kernel
   K_P = J P J^T, whose range is J's range (THEORY Thm 17(i)); so this part is reachable only by a change of J, i.e. the lift.
   This is the held rough error of the paper in its Krylov form (THEORY 20(viii)): the slow part E_gamma = gamma (K + gamma)^-1 E
   of the current error under the current kernel.
2. **The first-order machinery is close to its ceiling.** The exact top plus a polynomial in S removes the reachable part in
   ~50 steps and then stalls (10.8, 17.18, 17.20: 1.87e-3 whether damped on 32 pairs or undamped on 256 pairs). SOAP with the top
   taken exactly gains ~1 % per step (17.23). The per-mode line stopped there (decision 2026-10-19).
3. **What SOAP's cooldown harvests, the stable methods never produce.** SOAP at constant lr sits at 0.91 of its momentum edge
   (KALMAN_PLAN 4b) and reaches 2.79e-3; its 8,000-step cooldown reaches 1.39e-3 (10.8). The polynomial step reaches 2.2e-3 fast and
   stays there, with the top eigenvalue flat at 194-199 for the whole run: no sharpening, no lift (10.8). In the chain's terms the
   stage increment is Cross + Q with Q = dPsi dPsi^T / n second order in the step (THEORY 8): SOAP's large, oscillating steps at the
   edge produce a large Q every step and lift the kernel along whatever the residual drives; its cooldown then fits what was
   lifted. The stable per-mode steps are efficient at first order and produce almost no Q. Section 11's "laziness" risk is the
   measured outcome.
4. **The lift of gradient descent is mostly wasted.** On the n = 200 testbed the measured stage increments act on the residual
   5x transversally for every 1x along it, and a quarter of the stages lower the kernel on the residual; a lift of the measured
   strength made purely along the residual would beat the lazy error 3-10x more than the network does (THEORY 23.3). Theorem 52
   proves that a lift along the current residual never slows it, to all orders, and Prop. 53 extends this to u = M e with M PSD
   commuting with K, which is exactly the Krylov-slow part E_gamma (M = gamma (K + gamma)^-1).
5. **The second-order regime is real exactly where the held error sits.** The frontier probe's R3 (fp_s3/s4.json; 46 directions
   on 32 pairs, exact nested products) measured s = ||J u||, kappa_u = ||f''[u, u]|| and the radii of the linear and quadratic
   models along Ritz vectors of G from theta 194 down to 5e-5 and along random directions:
   - kappa_u ~ lambda^0.57-0.60, so kappa_u / s ~ lambda^0.07-0.10: the second derivative along a mode keeps pace with its
     leverage all the way down (REPORT 57's s^0.14-0.19 at width 160, now on the Swin);
   - for every resolved mode (theta >= 0.15) the quadratic model's radius is 1.0-3.1x the linear one, and the completion
     distance |e| / s is 1e-4 .. 6e-3: these modes are fit to within the batch noise and the second order buys nothing there;
   - **at the rough end (theta 5e-5) the quadratic radius is 14-18x the linear one, the completion distance is 1.43-1.47 (6.4 and
     4.9 linear-radius steps, 0.35 of one quadratic-radius step), and at the quadratic radius the second-order output change
     is 2.7-3.7x the first-order one**; the self-lift of that direction's eigenvalue at the quadratic radius is (1 + 3.7)^2 ~ 20x.
   So the linear model under-uses the rough end by ~4x in output change per step and ignores a 20x eigenvalue growth, which is
   16.1's "the linear radius brings spectral bias back" with its remedy attached: the second-order model does not.

The missed piece is therefore not a better basis for J. It is that the step should contain a part whose purpose is to change J
along the held rough error, chosen from the second derivative of the network, with the chain's stage identity as its objective.

## 2. The objects (THEORY.md section 25)

On a batch with residual E (N outputs), kernel K = (2/N) J J^T, G = (2/N) J^T J, and the Krylov-slow part E_gamma at rate gamma:
- the **held direction** e = E_gamma / ||E_gamma||, with leverage ell(e)^2 = e^T K e = (2/N) ||J^T e||^2 (small by construction);
- the **residual Hessian** M_e = grad_theta^2 <e, f(theta)> (P x P, symmetric, indefinite; the second derivative of the network
  contracted with the held direction). M_e d is one reverse-over-reverse product; this is the "collective lift matrix" of
  COLLECTIVE_RULE.md 1 and LIFT_GRADIENT.md 1, never measured on the Swin;
- the **stage identity along e** for a step d (THEORY 8, exact to second order in d):
      ell(e)^2  ->  (2/N) || J^T e + M_e d ||^2  =  ell^2 + (4/N) <J^T e, M_e d> + (2/N) ||M_e d||^2   (Cross + Q);
  for a held direction Cross ~ 0 and the lift is Q_e(d) = (2/N) ||M_e d||^2, second order and sign-independent;
- the **lift direction** w = the unit top singular vector of M_e (its eigenvector of largest |eigenvalue|, m_1): the direction
  along which one unit of path lifts e most. Lemma 1 of LOOKAHEAD_THEORY.md states the bound and names this direction; nothing
  in the record uses it as a step;
- the **lift efficiency** of a direction u: ||M_e w||^2 / ||M_e u_hat||^2. For u = the gradient this is how much a targeted lift
  step beats the incidental lift of a gradient step of equal length;
- the **along-residual gain** a and **transverse fraction** tau of THEORY 22 for the stage increment Q_e: a = (2/N) ||M_e d||^2
  on the held direction, and the increment's action on e is Q e = (2/N) f''[d, M_e d] (one nested forward-over-forward product),
  tau = ||Q e - a e|| / a. Theorem 51's exact identity makes e^-A, A = int a, the gain over the lazy error; Thm 52 / Prop. 53 say
  the lift is harmless when tau is small;
- the **second-order Taylor radius** t_2 along w: the length at which the quadratic model f + t J w + 1/2 t^2 f''[w, w] departs
  from f(theta + t w) by 10 % (the order-2 stage criterion of THEORY Cor. 34), against the linear radius t_1 (16.1's rho);
- the **lift quartic**: with J d = t J w and f''[d, d] = t^2 f''[w, w], the model loss along w is
      L(t) = (1/N) [ ||E||^2 + 2 t <E, J w> + t^2 (||J w||^2 + <E, f''[w, w]>) + t^3 <J w, f''[w, w]> + (t^4 / 4) ||f''[w, w]||^2 ]
  (STABLE 16.2), four scalars from two products; its sign and first minimiser choose the sign and the length of the lift.

## 3. The method: lift-and-fit

One stage = one lift step + the fitting steps of any first-order optimizer (SOAP as it is; the exact top + polynomial; the EKF).

1. **Target.** Every R steps, on a probe batch: the slow part E_gamma of the residual (Lanczos from E in output space, the
   Krylov functional at gamma; ~MS products; the machinery of sigma_r.py), hence e.
2. **Direction.** Lanczos on M_e in parameter space (ML products of one reverse-over-reverse each) for its extreme eigenpairs of
   both signs; w = the largest |m|, projected against the gradient direction (free). The projection is not optional: the smoke of
   the probe showed that a gradient component of cos 0.1 in w lets the lift quartic stop at a tiny first-order optimum
   (t* ~ 0.4 t_2) and the step then measures a fit, not a lift. The stored top modes of G are projected out of M_e before the
   Lanczos (DEFL=1 in the probe): the smoke's undeflated direction had w^T G w ~ 10 (top 194), i.e. a large first-order output
   response that costs t^2 ||J w||^2 / N without reducing the residual; the lift is wanted where the kernel is weak. The exact
   formulation is the generalised problem M_e^2 d = sigma (G + tau I) d (largest lift per unit first-order output change), of which
   the deflation is the cheap first version.
3. **Length and sign.** Two nested products give the lift quartic; t = the quartic's first minimiser, capped at the
   second-order radius t_2 (a scan of forwards, or the third-order term from one more product). If the quartic has no descending
   branch within t_2 the step is still taken at the length that keeps the model loss increase below a fraction of the first-order
   fit's expected decrease (the lift is paid for by the fit that follows; Prop. 4 of LOOKAHEAD_THEORY: lift-then-reduce wins when
   L Lambda_rem > ell_0, i.e. little leverage now and path left, which is the held error late in training).
4. **Fit.** The ordinary steps. After the lift the held direction has leverage ell' ~ t m_1 sqrt(2/N) along the parameter
   direction p = M_e w / ||M_e w||; a GN step along p (a one-dimensional ridge, one product) removes its reachable part at once,
   and SOAP's basis picks it up as the gradient along p appears. The joint quartic over span{w, p, -g} (13.4's expanded-model
   solve, with directions outside J's range this time) is the refinement.
5. **Guards.** The top eigenvalue of G by a warm power iteration before and after each lift (the fit's edge, KALMAN_PLAN 4b); the
   transverse fraction tau of each lift (reject if > 1); the realized lift of e on an independent probe set (transfer).

Cost per lift: MS + ML + ~6 products, each 1-3 passes on the probe batch; at R = 25-100 that is 0.5-3 passes per training step on
top of the fitter, comparable with a Kalman or polynomial step and far below the per-mode line's hundreds of products per step.
Memory: w, p and the Lanczos workspace (a few parameter vectors); nothing of size n x k. It scales as SOAP does, and it can run
as a late-stage addition to any optimizer, which is the user's fallback framing.

## 4. Why this is not what was tried

- **The lookahead gradient (LIFT_GRADIENT.md) is the Cross term, not Q.** S_v = 2 M_v J^T v is the gradient of the leverage of a
  direction that already has leverage; added to the step it ascended the loss at first order (cos(g, S) = +0.1 to +0.3) and lost
  at every kappa in a width-128 MLP where nothing learned on rough in 800 steps. The lift step acts where J^T e ~ 0, so S_e ~ 0
  and the first-order cost is zero by construction; its cost is second order and chosen by the quartic.
- **The concave-mode criterion (LOOKAHEAD Thm 7; "no concave modes", REPORT 61 item 14) is about the diagonal of M_E in a
  Kronecker basis of in-range modes.** The lift needs the row norm ||M_e d||, not the diagonal: a direction with d^T M_e d = 0
  can have ||M_e d|| = |m_1| ||d|| (two eigenvectors of opposite sign). "No concave modes" says nothing about the lift.
- **13.4's expanded-model solve searched span{D, -g, H g, previous step}, all in J's range, with steps inside the linear
  radius**, and found f'' did no work there. The lift directions are outside the range and the steps go to the second-order radius.
- **Section 16 proposed lift directions with <r, f''[d, d]> < 0 and was deferred behind the frontier design**, which was then
  stopped. The present proposal differs in the objective (the along-residual gain of the stage increment, Thm 51, rather than
  second-order descent), the direction (the top singular vector of M_e rather than negative curvature of H_r), and the guards.
- **The literature's closest relative is the tensor method for nonlinear least squares** (Schnabel and Frank 1984; Bouaricha
  1997): a Gauss-Newton model augmented by a low-rank second-order term and minimised as a quartic. Those build the term from
  secant information along past steps and aim at faster local convergence. Here the second-order term is chosen by the roughness
  functional (the slow part of the error under the current kernel) and aimed at kernel growth, with the chain's accounting
  (Thm 51's gain, Thm 52's safety, Cor. 38's side effect on the top) as its justification. Sharpness-aware methods go the other
  way (they flatten). The edge-of-stability literature treats sharpening as a by-product; here it is the step.

## 5. What decides it, from one checkpoint (`optimizer/lift_probe.py`; built, smoke only)

Stored SOAP 24k checkpoints, seeds 3 and 4, exact products, fp32; probe batch B (NB pairs), independent batch B' (NI pairs),
held-out loss on NH pairs. Readouts, in the order they can kill the idea:

| # | Readout | Decides | Threshold stated before the run |
|---|---|---|---|
| 1 | lift efficiency ||M_e w||^2 / ||M_e g_hat||^2 (and against a random direction and the top eigenvector of G), with w^T G w against the top of G | whether a targeted lift beats the gradient's incidental lift, at a small first-order output response | >= 10, else the gradient already lifts as well as anything and the idea dies; w^T G w well below the stored top's theta ~ 1 |
| 2 | leverage of e before / after a lift step at t = min(t*, t_2), on B and on the independent B' (its own slow part) | the lift exists and transfers | ell'^2 / ell^2 >= 4 on B', within 2x of B's |
| 3 | transverse fraction tau of the lift, against tau of a step along the gradient | the lift is at least as much along the residual as GD's own increments (5x transverse at n = 200, THEORY 23.3) | tau(lift) <= tau(gradient step); an absolute tau <= 1 is not expected of any step |
| 4 | top eigenvalue of G before / after the lift (power iteration) | the fit's stability | change < 5 % per lift |
| 5 | second-order radius t_2 against the linear radius t_1 along w, and the quartic's first minimiser | the lift can be long enough to matter | t_2 / t_1 >= 3 (the R3 value at the rough end is 14-18) |
| 6 | share of the residual's energy below 1e-3 and 1e-5 x the top on B, before / after the lift | the held part moves up the spectrum | reported; a fall of a few points is the expected size |
| 7 | held-out loss: lift then a GN step along p, against a GN step along p without the lift and against a line search along -g | the fit can harvest what was lifted | reported, not a kill criterion at one step |

Cost: about 32 + 32 + 32 output-space products, 30 residual-Hessian products, ~6 nested products, 2 x 15 power steps and ~30
forwards on B and on the held-out set: a few minutes of one A100 per seed. Login GPU use of that size needs a yes.

If 1-5 pass, the training test is the controlled one: SOAP with its own 1,000-step cooldown from SOAP 24k, with and without a lift
step every R steps (R = 25 and 100), seeds 3 and 4, everything else identical (the 17.23 protocol); criterion > 3 % lower final
validation on both seeds; diagnostics: the top eigenvalue, the held share of the held-out residual's energy along the run, and
the oscillation probe. One node, 4 arms, ~30 min.

## 6. Two cheaper cousins (lower confidence; stated for completeness)

- **Drive steering.** The kernel at T is the squared accumulated feature change along the drive history (THEORY Thm 12-13), and
  each stage's lift is targeted at the Gram-smoothed integrated residual of that stage's batch (Thm 11). Choosing the batch
  composition by each sample's energy on the slow part of the residual steers which directions the incidental lift of an
  ordinary optimizer goes to, at no product cost (E_gamma per sample from the probe set every R steps; selection within the
  harness's 16-chunk buffer). OPEN_PROBLEMS.md C ("data ordering") names the identity; nothing has used it as a step. It does not
  make the lift along the residual (tau stays whatever gradient steps give), so it is a smaller effect than the lift step.
- **Longer steps along the unresolved rough lumps.** R3 says the completion distance of the theta ~ 5e-5 Ritz direction is inside
  its quadratic radius and far outside its linear one; a quadratic-model line search along the gradient-started Krylov lumps of
  the rough end would clear their first-order part in one step. But those lumps are set by the start vector, not the data (13.3),
  so this is a batch-fitting risk; it folds into the lift step's quartic over span{w, p, -g} rather than standing alone.

## 7. What this does not claim, and what the smoke already warns of

No training has been run; every number above is either from the record or from the frontier probe's R3 output. The probe's smoke
(seed 3, 4 pairs, 6 Lanczos steps on K and on M_e, `$SCRATCH/kx_tests/lift_probe_soap24000_s3_smoke.json`) is a code check, not a
measurement, but its pattern is the one to watch for in the full run: the undeflated lift direction had lift efficiency 17 against
the gradient with w^T G w ~ 10 (a large first-order output response), and after projecting out the 237 stored top modes the
efficiency fell to ~1 with w^T G w ~ 1, the lift step at its second-order radius raised the batch loss 5 % and the held-out loss
7 %, and a GN step along p did not recover it. If the full run (32 pairs, 30 Lanczos steps, converged extreme pair) reproduces
that, then outside the resolvable top the network's second derivative lifts the held direction no better along its own best
direction than along the gradient, and the proposal fails at readout 1 as stated. The consistency checks passed at 1.0000, the
stage identity's prediction of the lifted leverage matched to 4 % (undeflated) and 4 % (deflated), and the slow part at 6 Lanczos
steps was not slow (leverage 0.22 at gamma x top = 0.2): the full run needs MS >= 48 so that e is held. The size of
m_1 against G's spectrum at the rough end is the one quantity the whole proposal rests on and it has not been measured (16.5
item 2). If the residual Hessian of the held direction is as small along its own top direction as it is along the gradient
(readout 1 near 1), the kernel can only be grown incidentally and the proposal reduces to drive steering.

## 8. Result of the probe (2026-10-19; SOAP 24k, seeds 3 / 4; `$SCRATCH/kx_tests/lift_probe_soap24000_s{3,4}.json`, logs in `$SCRATCH/kx_tests/lift/`)

Settings: B 32 pairs, I 32 independent pairs, H 128 held-out pairs; Lanczos 48 steps on K from the residual, 30 on M_e; gamma = 1e-3 x top;
237 / 238 stored converged top modes projected out of M_e, the gradient projected out of w; fp32, exact products; 85 / 88 s on an
otherwise empty A100 (a first attempt on a shared login GPU ran out of memory and was moved; the double-backward chunk is 4 pairs).
Every consistency check (<e, f''[w, M w]> = ||M w||^2, the stage identity's prediction of a) came out at 1.0000 on both seeds.

The held direction is held: the slow part at gamma = 1e-3 x top holds 0.83 / 0.77 of the batch residual's energy with leverage
8.9e-3 / 8.5e-3 (4.5e-5 of the top, 194.5 / 199.8); 0.78 / 0.73 of the energy lies below 1e-5 x top (13.1 again, now from the
residual's own Lanczos).

| # | Readout | Threshold | Seed 3 | Seed 4 | Verdict |
|---|---|---|---|---|---|
| 1 | lift efficiency against the gradient / random / top eigenvector of G; w^T G w | >= 10; w^T G w well below theta ~ 1 | 1.17 / 6.7e4 / 3.0; 1.09 | 0.53 / 2.6e4 / 0.85; 1.06 | **fails** |
| 2 | leverage of e after the lift, B (predicted) / I | x >= 4 on I, within 2x of B | x1.17 (x1.40) / x1.11 | x1.41 (x1.54) / x1.34 | **fails** (real, transfers, small) |
| 3 | transverse fraction tau, lift / gradient step | tau(lift) <= tau(gradient) | 13.9 / 31.6 | 10.3 / 48.4 | passes |
| 4 | top eigenvalue of G before -> after | change < 5 % | 194.2 -> 194.5 | 199.8 -> 199.5 | passes |
| 5 | t_2 / t_1 along w; quartic minimiser | >= 3; a descending branch | 2.1-2.3; none (c_2 = 0.54 - 0.15 > 0) | 2.6; none (0.53 - 0.09 > 0) | fails |
| 6 | energy below 1e-3 / 1e-5 x top, before -> after; slow share | reported | 0.854 -> 0.844 / 0.780 -> 0.772; 0.826 -> 0.816 | 0.825 -> 0.753 / 0.732 -> 0.694; 0.772 -> 0.732 | a few points, as expected |
| 7 | held-out loss change: lift; lift + GN along p; p alone; -g alone; lift then -g | reported | +1.2 %; +0.8 %; -0.2 %; -1.3 %; +0.4 % | +6.8 %; +6.6 %; 0.0 %; -6.9 %; +0.3 % | the fit does not recover the lift's cost |

What the numbers say.
- **Outside the resolvable top the residual Hessian of the held direction offers no privileged direction.** Its extreme eigenvalue
  there (|m_1| = 4,097 / 2,684, Lanczos converged to 1e-15 / 1e-8) gives ||M_e w|| = 6,369 / 3,289 against ||M_e g_hat|| = 5,901 / 4,508
  along the gradient direction and ||M_e w|| / ||M_e u_rand|| ~ 160-260 for a random direction: the gradient direction already sits
  among the best lift directions, and a search for a better one buys a factor of 1 (0.5-1.2). The lift a gradient-sized step
  produces is the lift available per unit of path; Lemma 1 of LOOKAHEAD_THEORY's bound is nearly attained by the gradient itself.
- **The large residual-Hessian directions are the top modes.** Without the deflation m_1 = 33,200 / 27,300 (8-10x larger), but that
  direction has Gauss-Newton curvature 7.2 / 8.5 (inside the stored top, theta >= 1) and cos(w, g) of -0.10 / -0.06. The directions
  along which the network bends most toward the held error are the ones the kernel already resolves, so stepping them is a fit,
  not a lift. After deflation w^T G w = 1.09 / 1.06: the best remaining direction sits exactly at the deflation edge.
- **A lift step costs loss at second order and is not recovered.** With the gradient projected out, c_2 = ||J w||^2 / N + <r, f''[w,w]> / N
  = 0.54 - 0.15 / 0.53 - 0.09 > 0 on both seeds: the first-order output response of w (orthogonal to the residual, so pure cost)
  exceeds the second-order descent. A step to the second-order radius raised held-out loss 1.2 / 6.8 %; a GN step along the lifted
  parameter direction p afterwards recovered 0.4 / 0.2 points, and -g after the lift ended above -g alone by 1.6 / 7.2 points.
- **The lift is real, transfers, and is small:** x1.17 / x1.41 on B against the stage identity's x1.40 / x1.54 (the third-order term),
  x1.11 / x1.34 on independent data; the top eigenvalue did not move; tau is 2-5x smaller than a gradient step's.

Consequence. The proposal's premise, that the kernel can be grown along the held rough error much faster by choosing the direction
than by gradient steps of equal length, is false at these checkpoints. What remains true is weaker and worth one sentence in the
paper: outside the top, Q_e(d) = (2/N) ||M_e d||^2 is nearly direction-independent among gradient-like and residual-Hessian
directions and ~1e4-1e5 times larger than for a random direction, so the lift of the held error per step is set by the step's
length, hence by the Taylor radius, not by its direction; a stable fitter that runs far inside the radius (the polynomial step at stage
error 0.006 against a limit of 0.1, 10.8) forgoes the lift for that reason alone. Whether running a stable fitter at the radius
recovers SOAP's lift is a question for a training run, not for this probe. The lift step as a method is dropped.

## 9. The bulk step multiplied toward its edge: SOAP minus the exact top with the bulk x1 / x2 / x3 (2026-10-19; job 60021429)

Question (user: "a lower error than SOAP, more FLOPs allowed"): with the top taken exactly, can the bulk step be run harder, toward the
Taylor radius and the bulk's own linear edge (the deflated step operator's top is 58 against the momentum edge 198 at SOAP's lr, 17.10)?
Setup: the 17.23 protocol (SOAP's settings, the same 1,000-step linear cooldown from SOAP 24k, seeds 3 / 4); hybrid = 237 / 238 stored top
vectors refreshed every 50 steps, SOAP on the deflated gradient, the bulk's push on the top cancelled; the bulk step x MULT with the
stage-error guard (the multiplier halved while the step's relative Taylor remainder on 16 pairs exceeds 0.1; `hybrid_top.py --hyb_mult
--hyb_rho`, `launch_bulkmult.sh`). m5326, 1 node, 4 GPUs, interactive, 50 min used; `$SCRATCH/bulkmult/{res,log}`. Validation x 1e-3:

| arm | s3 final | s4 final | stage error median / max | multiplier actually used (median, min) | steps with a halving | s/step |
|---|---|---|---|---|---|---|
| SOAP (rerun, this commit) | **1.713** | **1.806** | - | - | - | 0.137 |
| hybrid x1 (the 17.23 arm at refresh 50) | 1.706 | 1.825 | 0.023 / 0.046, 0.026 / 0.049 | 1, 1 | 0 % | 0.89 |
| hybrid x2 | 1.875 | diverged (NaN at step 24,600) | 0.036 / 0.092; 0.072 / 0.48 | 2, 0.25; 0.5, 0.125 | 25 %; 67 % | 0.92 |
| hybrid x3 | 2.007 | 2.205 | 0.052 / 0.096; 0.070 / 0.098 | 0.75, 0.19; 1.9, 0.38 | 55 %; 50 % | 0.96 |

- **Every multiplied arm ends above SOAP** (+9 % to +22 %, one divergence); the x1 control reproduces 17.23 (-0.4 % / +1.0 % against SOAP,
  inside the noise) at 6.5x SOAP's cost per step.
- **SOAP's own step is already at the Taylor radius.** The x1 hybrid's stage error is 0.02-0.05 per step; at x2 the guard had to halve
  the bulk on 25-67 % of the logged steps and on seed 4 held it at 0.25-0.5 for the first 250 steps (below SOAP's step), and at x3 the
  multiplier actually used had median 0.75 (s3) and 1.9 (s4). The divergence (m2_s4): the gradient norm rose 0.04 -> 6.7 within 50
  steps while the guard was at 0.125 with the stage error still 0.48; the step had left the region where any multiplier is linear.
- So the "run a stable fitter at the Taylor radius" lead of section 8 is closed: the radius is where SOAP runs, and nothing can be
  multiplied up to it. The guard is a working safety (no arm with a halving budget below 4 blew up except through the mechanism
  above), not a source of progress.

## 10. Steering the drive toward the held error (2026-10-19; `drive_check.py`; seeds 3 / 4; closes idea 1 of the "better network" list)

Does the drive built from the Krylov-slow part of the residual, J^T E_gamma, lift the held direction e more than the ordinary drive
J^T E? One checkpoint, 32 pairs, exact products, both drives as unit parameter vectors; ||M_e d_hat|| and, independently of the
Hessian machinery, the realized leverage of e after a step of t = 0.005 / 0.01 along each drive (fresh J^T e), split into its sign-even
part (the lift Q) and sign-odd part (Cross):

| seed | gamma / top | ||M_e d_hat||: J^T E / J^T E_gamma / J^T (E - E_gamma) | lift efficiency gamma / E | realized Q at t = 0.01, E / E_gamma (predicted) | cos(d_gamma, d) |
|---|---|---|---|---|---|
| 3 | 1e-3 | 5,901 / 1,244 / 5,929 | 0.044 | +3.04e-3 / +1.38e-4 (+3.32e-3 / +1.48e-4) | +0.21 |
| 3 | 1e-2 | 5,650 / 3,659 / 5,612 | 0.42 | - | +0.39 |
| 4 | 1e-3 | 4,508 / 901 / 4,520 | 0.040 | +1.64e-3 / +6.8e-5 (+1.94e-3 / +7.7e-5) | +0.18 |
| 4 | 1e-2 | 5,402 / 2,737 / 5,453 | 0.26 | - | +0.43 |

- **The slow-part drive lifts the held direction 20x less than the gradient drive at gamma = 1e-3 (2.5-4x less at 1e-2), and fits 2-5x
  less at first order.** The realized leverage changes match the stage identity's Q and Cross terms to 5-15 % on both seeds and both
  step lengths, so this is the network, not the machinery.
- **The drive that lifts the held error is the fast part's drive**, indistinguishable from the full gradient (within 1 %). In the chain's
  terms: J^T E_gamma is, up to scale, J^T e, the steepest direction for the first-order (Cross) change of e's leverage, which is not a
  direction of large second-order (Q) change; and the stage lift is targeted at the activation-Gram-smoothed residual (Thm 11), so a
  direction that is rough on the data is lifted weakly however hard it is driven. Together with section 8: neither the second
  derivative's best direction nor the residual's own held part gives a drive that grows the kernel toward the held error faster than
  the gradient already does. The held error is lifted as a by-product of fitting what is fittable.
- Consequence for the "better network" list: idea 1 (re-weighting the residual toward its held part) is closed at the checkpoint;
  idea 2 (ordering / sample selection) is not tested by this, since it changes which samples drive, not the weighting of the residual's
  spectrum on a given batch, but the same mechanism (Gram smoothing) says a sample whose error is rough on the data lifts little.

## 11. The lift along SOAP's own run: the held residual's leverage does not grow (2026-10-19; `lift_rate.py`; `$SCRATCH/kx_tests/lift_rate_soap.json`)

SOAP checkpoints at steps 6k / 12k / 18k / 24k (the constant-lr stable phase), seeds 3 / 4 / 5, one fixed probe batch of 32 pairs for every
checkpoint, Lanczos 48 from the residual, exact products, 12 s per checkpoint on an empty login GPU. Held direction e = the Krylov-slow part at
the ABSOLUTE rate gamma = 0.2 (about 1e-3 of the 24k top; absolute so that "held" means the same thing at every checkpoint).

| seed | step | loss B / H (x1e-3) | top of K | energy below lambda = 0.01 / 1 | held share | held leverage e^T K e | (2/N)||M_e g_hat||^2 | along the top eigenvector |
|---|---|---|---|---|---|---|---|---|
| 3 | 6k | 4.38 / 4.77 | 279 | 0.72 / 0.86 | 0.75 | 9.7e-3 | 92 | 166 |
| 3 | 12k | 3.25 / 3.61 | 236 | 0.74 / 0.89 | 0.78 | 9.8e-3 | 48 | 37 |
| 3 | 18k | 2.84 / 3.21 | 215 | 0.73 / 0.86 | 0.78 | 8.8e-3 | 82 | 13 |
| 3 | 24k | 2.49 / 2.81 | 195 | 0.78 / 0.93 | 0.83 | 9.1e-3 | 33 | 35 |
| 4 | 6k -> 24k | 5.13 -> 3.31 | 261 -> 200 | 0.62 -> 0.61 / 0.72 -> 0.73 | 0.64 -> 0.65 | 1.01e-2 -> 1.01e-2 | 31 -> 18 | 119 -> 11 |
| 5 | 6k -> 24k | 4.48 -> 2.85 | 278 -> 198 | 0.71 -> 0.69 / 0.82 -> 0.82 | 0.73 -> 0.73 | 9.7e-3 -> 9.0e-3 | 126 -> 29 | 84 -> 5 |

- **The kernel on the held residual does not grow during SOAP's stable phase.** The held direction's leverage is 0.9-1.0e-2 at every
  checkpoint of every seed (within 10 % over 18,000 steps), its share of the residual is constant or rising, and the energy below any fixed
  eigenvalue keeps its share while the total falls 1.6-1.8x. The top eigenvalue FALLS, 260-280 -> 195-200: no progressive sharpening at
  constant lr in this phase (consistent with THEORY 8's "lambda_1 drifts down once its drive is spent" and with weight decay, OPEN_PROBLEMS A1).
- **The per-step second-order lift is large and cancels.** At 24k a step of length 0.01 along the gradient drive changes e's leverage by
  +3e-3 (realized, section 10), a third of its value, and the rate (2/N)||M_e g_hat||^2 is 18-126 per unit step squared; yet the net change
  over 18,000 steps is nil. Theorem 12 says why the two are consistent: the kernel at T depends on the SUM of the stage Jacobian changes,
  and consecutive steps at the edge of stability alternate, so their Jacobian changes cancel to first order in the step (THEORY Thm 55:
  the odd orders cancel over a period). The incidental lift of a bouncing optimizer is not a net lift. This retracts section 1 item 3's
  reading ("SOAP's large, oscillating steps produce a large Q every step and lift the kernel along whatever the residual drives"): the
  per-step Q is real, the accumulated lift on the held residual is not.
- **So the late stage is a frozen-kernel regime on the residual.** With the leverage of the slow part flat and the top falling, the
  cooldown's gain (2.5 -> 1.71e-3 in 1,000 steps, -> 1.39e-3 in 8,000; 10.8, 17.23) is first-order fitting at a fixed kernel: the bounce
  energy in the top, and the band 0.01 < lambda < 10 (15-20 % of the residual's energy here), which many cheap steps at a decaying lr fit
  and which the per-mode fitters damped with their floor at Lambda/8-Lambda/16 (12-25 in these units). 13.2's "SOAP drains the rough end
  by throughput" is this statement. The stall of the per-mode line and the gap to SOAP's cooldown are then both first-order facts about
  the mid band, and none of the lift machinery of this note bears on them.
- **What this gives the paper.** In the late stage the held-rough floor of Part I with the Krylov functional is not a bound but the value:
  the kernel on the residual is frozen to 10 % over 18k steps, so the error at the end of a cooldown is a computation from the residual's
  spectral measure at the decay start and the schedule (the fixed-basis case of Prop. 6 / Thm 36, now with its hypothesis measured rather
  than assumed). That is a prediction of the late error from the current state, which the chain says is the only kind available, and it
  is cheap to test: a gradient-descent cooldown from a checkpoint against sum_i tau_i ||r||^2 exp(-2 theta_i sum_t lr_t) from one Lanczos.
- The lift rate along the gradient falls 2-4x over the stable phase and the rate along the top eigenvector 10-15x; with no net lift,
  neither sets a schedule. The schedule question is the first-order one above.

## 12. Does the lift compound? The fit returns it (2026-10-20; `lift_compound.py`; `$SCRATCH/kx_tests/lift_compound_soap24000_s4_{lift,ctrl}.json`, logs in `$SCRATCH/kx_tests/lift/compound_*`)

Section 8 tested one lift step against a x4 threshold meant for one step, and section 11 found that the gradient's own per-step lift
(x1.3) sums to nothing over 18,000 SOAP steps because alternating steps cancel (Theorem 12: the net lift on e is M_e times the net
displacement). Whether a lift direction held consistently across stages compounds (x1.2 per stage, uncancelled, would be x6 after ten)
had not been tested. This run tests it, with no SOAP and no Euler overshoot anywhere.

Setting: SOAP 24k seed 4 (the larger single-step lift of section 8, t_2 = 0.022). The held direction e = the Krylov-slow part of the
32-pair probe batch's residual at gamma = 1e-3 x top (Lanczos 48), FIXED at the start, so that the leverage tracked is the length of the
gradient of the one scalar phi = <e, f(theta)>. 30 cycles of: one lift step t w, with w the extreme eigenvector of P M_e P (P projecting
out the 238 stored top modes, refreshed by Rayleigh-Ritz every 10 cycles; Lanczos 20 at cycle 0, then 8 warm-started power iterations),
projected against the gradient, t = 0.02 halved while the second-order stage error exceeds 0.1, and the SIGN CHOSEN TO CONTINUE THE
DISPLACEMENT of J^T e (sign <M_e w, J^T e>; the smoke showed the loss-preferred sign flips after the first lift and undoes it); then
5 fit steps, each the exact kernel step of the stage on a fresh batch of 32 pairs (Gauss-Newton, G d = -g by 10 conjugate-gradient
iterations), halved while its stage error exceeds 0.1. The control: the same 150 fit steps on the same batches without the lift steps.
Per cycle: the leverage of e before / after the lift (and the stage identity's prediction) and after the fit, <e, r>, the loss on the
probe batch, 32 independent and 128 held-out pairs, cos(w, w_0), the top of G and the slow share every 5 cycles. 30 s per cycle, 13 GB,
fp32 exact products on an empty A100 (login20); 923 s lift arm, 668 s control. A first version with a plain gradient step on the
deflated bulk diverged in the smoke (whatever the stored basis leaks of the top gets a step ~100x too large) and was replaced by the
exact kernel step before any full run.

| cycle | lift step on e's leverage (realized; predicted) | lift arm after the fit, x start | control after the fit, x start | lift / control | <e, r> lift / control (start 70.9) | held-out loss lift / control (start 2.97e-3) | cos(w, w_0) | cos(M_e w, J^T e) |
|---|---|---|---|---|---|---|---|---|
| 0 | x1.43 (x1.52) | x1.30 | x1.29 | 1.00 | 68.7 / 68.6 | 2.48 / 2.47e-3 | 1.00 | +0.02 |
| 4 | x1.42 (x1.56) | x1.41 | x1.38 | 1.02 | 66.6 / 66.4 | 2.40 / 2.39e-3 | 0.99 | +0.16 |
| 9 | x1.45 (x1.64) | x1.44 | x1.32 | 1.09 | 65.4 / 65.3 | 2.33 / 2.32e-3 | 0.99 | +0.29 |
| 14 | x1.42 (x1.63) | x1.56 | x1.40 | 1.11 | 64.8 / 64.6 | 2.31 / 2.29e-3 | 0.98 | +0.34 |
| 19 | x1.50 (x1.73) | x1.64 | x1.43 | 1.14 | 64.2 / 64.1 | 2.31 / 2.29e-3 | 0.98 | +0.35 |
| 24 | x1.36 (x1.54) | x1.79 | x1.53 | 1.17 | 63.8 / 63.7 | 2.28 / 2.27e-3 | 0.98 | +0.32 |
| 29 | x1.22 (x1.27) | x1.61 | x1.39 | 1.15 | 63.5 / 63.3 | 2.26 / 2.25e-3 | 0.98 | +0.39 |

- **Each lift step works and the fit returns it.** Every one of the 30 lift steps raised e's leverage by x1.2-1.5 (the stage identity's
  prediction within 7-15 %, the gap growing with the accumulated displacement), the direction persisted (cos(w, w_0) >= 0.97 over the run,
  so the third derivative does not rotate it away), and the sign continued the displacement every cycle (cos(M_e w, J^T e) rose from
  +0.02 to +0.39). The five exact fit steps that follow take back nearly all of it: the net gain of the lift arm over the control is
  1.00 -> 1.09 (cycle 9) -> 1.14 (cycle 19) -> 1.15 (cycle 29), saturating from cycle ~13 at x1.15 after thirty lifts whose own product
  is ~x10^4. Nothing compounds.
- **The mechanism is the loss.** The lift direction is loss-neutral at first order and costs loss at second order (the probe batch loss
  rises 6-8 % per lift step; the loss-preferred sign is the reverse of the lift's from cycle 1 on). The exact fit step minimises the
  stage's quadratic model, whose minimum in the lifted direction is back where the step started, so it reverses the displacement, and
  with it the lift (Theorem 12 once more: net lift = M_e x net displacement). What survives a fitter is the part of the displacement
  the loss does not oppose, and a direction with w^T G w ~ 1 (section 8) is not flat. The x1.15 that survives is that part.
- **The exact fit lifts e once, by the bounce's half-amplitude, and then not at all.** The control's leverage jumps x1.29 in the FIRST
  five exact steps and is flat afterwards (x1.29 -> x1.39 over the next 145 steps, within the cycle-to-cycle scatter of +-0.07), while
  its held-out loss falls 2.97e-3 -> 2.25e-3 and the probe batch's slow share rises 0.77 -> 0.93 (the fit drains the fast part). The
  first exact step from a SOAP state takes the half-bounce displacement that SOAP's alternation never nets, which is section 11's
  per-step x1.3 realised once and kept; after that, fitting at a frozen kernel moves the slow direction's gradient no further. The
  held error along e fell 10 % in 150 exact steps in both arms (70.9 -> 63.5 / 63.3), at the rate its leverage allows, and the lift arm's
  15 % extra leverage bought no extra drain within the run.
- **Cost.** The lift arm's held-out loss is 0.5-1 % above the control's at every cycle (the unreturned part of the lift's loss cost).

Consequence. The lift step is tested in all three forms now: the single step (section 8, x1.2-1.4), the gradient's own lift along SOAP's
run (section 11, x1.3 per step cancelling to nothing), and a consistent direction with the Euler overshoot removed from everything
(this section, x1.15 net after thirty steps, saturated). A displacement the loss opposes is returned by any fitter that reaches the
stage minimum, and a displacement the loss does not oppose has no lift on e that is larger than the gradient's. The lift of the held
direction is not a choice available to the step; it is set by the net displacement that fitting leaves behind, which is the
network's. The line is closed on its own terms.
