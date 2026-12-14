#!/usr/bin/env python
"""d4_onestep.py -- D4MSE (contract bs_optimizer/active/inbox/2026-12-14_D4MSE.md): with YLOSS=mse the D4 rev 2.8 objects on
squared error (l = 0.5 sum_O (z - y)^2, mean over positions; O = 256; H = I, so G = Psi_D^T Psi_D / N is the kernel on D, not a
Gauss-Newton approximation), published SOAP at rate 0.015 (F1c), MINRES 1000 iterations, F1c's mse_s5.json as the replay
reference (bitwise, or <= 1e-4 relative and labelled 'not bitwise'), token and target md5 of the pool recorded and, given
YD4POOLREF=<an earlier replay's results.json>, asserted; a threshold hit at k = 150 is flagged and does not stop; no CE-only
pins, references or strings; per state the two terms of D_A3 - D_A2 (Method 9) and after the rule the h reading.  YLOSS=ce is
unchanged; the text below is the CE contract's.

d4_onestep.py -- D4 rev 2.8, code_r26b (contract bs_optimizer/active/inbox/2026-12-01_1430_active-admin-am4_D4-5W-gain-on-SOAP-rev2.7.md,
md5 c1c77993d0fbb6e14c9ea96851dbfaef; file name kept).  code_r26b = code_r26 + (a) theory S-D4: D_X's linear term is n + h
(theory/THEORY.md Theorem 4.13(1); h_i = (G~+x~)_i . (Pi m- - c* G G~+m-)_i, Pi m- = x - Pi x~ by Lemma 4.11); h is held at its
full-data value in D_X(-j); records without h and with h(-j) = h - h[e_j]/7; (b) rev 2.7: the 1e-4 floor on the
resolved-positive side only, the verdict-without-floor column, a state where the two differ reads indeterminate.  Gains, arms,
thresholds, states unchanged.  The D_X formula in the rev 2.6 text below is replaced by this.
Earlier header (code_r26): D4 rev 2.6 (contract bs_optimizer/active/inbox/2026-12-01_1317_active-admin-am4_D4-5W-gain-on-SOAP-rev2.6.md,
md5 e906bb8476c06c30b24962d4f4d704af: rev 2.5 + theory musts M1 (the rule reads the coupled D_X jackknife) and M2 (a non-PD
noise-corrected M reads indeterminate with a column-0 INVESTIGATE line, no exit), D4_theory.md 5845f70).  From D4 rev 2.5 (contract bs_optimizer/active/inbox/2026-11-30_1842_active-admin_D4-5W-gain-on-SOAP-rev2.5.md, md5
7f2425ab1416f160ac78f567f01c947a, CONSOLIDATED ALL_FOUR_PASS; code_r25 from the installed rev 2.2 code adc97393 (code_r22): the
onestep stage only (rev 2.5 reuses repro_r22's states); the replay stage is unchanged.  rev 2.5 changes (contract Method 1-3, TEST,
Decision): x on 8 disjoint groups of 128 of D, saved; the noise-corrected P^_c = x~x~^T - C^ in every target (A1-A3); the
delete-one 8-group jackknife of the Phi_1 decrease difference D_A3 - D_A2 at leave-one-group-out gains (z'_c, SE_c,
XNOISE-DOMINATED); per-size noise of x (TEST); rev 2.2's x half-split stop removed (rev 2.4/2.5: no stop constant), printed
as a record.  Rev 2.2 header follows.
rev 2.2: code_r22 from the rev 2 code f48984b0: c* on set D, the E12 tests,
per-sequence losses, cam's fixes 2-3, the root test on the unit direction via rootR.norms).  Why question: at SOAP's preconditioner G~ and a common step
scale, does the order-1 loss target g*_{G~,c} = tr(Pi G~+ P) / (c tr(G~+ G G~+ S)) (MEMORY_GAIN §10.3(b)-(c), Theorem 5W; a
design choice, not the theory's step, CHARTER L409) buy more one-step decrease on unseen sequences than the pooled target
g*_I = tr P / tr S (Theorem 5)?  MEASURE-ONLY: one step at replayed states, oracle quantities, no training run.  CE only,
single-problem (synthetic bench), 1 seed (5), 4 states (3 in the rule), preliminary.

  replay  OUT                  published SOAP (soap.py d90c23e2..., unmodified), CE, rate 0.025, seed 5, the loop of
                               a1late_state.py (= a1s1a.py L199-219), torch defaults (TF32 as F20's path; flags logged), calls
                               1 .. max(K)+1.  Read-only hooks save, for each state k: theta_k (the weights after k calls: the F20
                               pin convention), SOAP's state after call k (exp_avg = m-, exp_avg_sq = v^, Q_L/Q_R, step) = "the end
                               of step k-1" in the contract's numbering (the step from theta_k is the contract's step k = bench
                               call k+1), call k+1's batch gradient and theta_{k+1}.  Checks: pins theta_150, d_SOAP_150, theta_500,
                               d_SOAP_500 bit-exact (GPU), held-out at k = 500 == 2.5505597591400146 (F20), F1c's logged held-out
                               at every k (sweep0b ce_s5.json; at k = 300, 550 the only reference: replay identity, no contract
                               pin), SOAP's call k+1 rebuilt from the saved state (rel < 1e-4).  Pass line: "D4 REPRO OK".
  onestep STATES OUT           per state k, with x, G and Pi on ONE set D (1024 sequences, seed 31001), set A (1024, seed 31021)
                               for scoring only (c* is read on D), 64 readings of 32 sequences (seeds 41000-41063); sets drawn TF32 OFF;
                               every product in float64.  Per-sequence losses on A per arm and batch are saved to
                               OUT/perseq_k<k>.pt (md5 in results.json).  Pass line: "D4 ONESTEP DONE".

Objects (contract Method; file:line in TRACE.md):
  c        SOAP's step size of call k+1 without the preconditioner: lr_call * sqrt(1 - 0.95^t) / (1 - 0.9^t), t = k (soap.py
           L178-182; SOAP skips call 1).  Printed beside the contract's 0.0188 / 0.0125 / 0.0042 / 0.0021.
  G~+      SOAP's preconditioner without c, PREDICTABLE given I_{t-1}: v -> Q ((Q^T v Q) / (sqrt(v^) + 1e-8)) Q^T with v^ the saved
           exp_avg_sq (before call k+1's reading).  [SOAP's own call k+1 divides by sqrt(0.95 v^ + 0.05 gp^2): not predictable;
           the difference is printed for the training batch.]  Symmetric PSD by construction.
  m-       SOAP's first moment after call k, mapped back to weights (prior mean of x; bias factor 1 - 0.9^k = 1 to 1e-7 at k >= 150,
           and it is inside c).  [truncation: transport dropped, DESIGN M2]
  x        the gradient of the mean CE on D (stand-in for the full-data gradient); half-split error ||x_1 - x_2|| / 2 printed.
  G        CE Gauss-Newton Psi^T H_l Psi / n on D [truncation: loss to order 2] (stepgap.Gv).  Half-split error at v = G~+ x~.
  Pi x~    Pi = G G+ of THIS G: a least-squares solve (MINRES, Paige-Saunders, on the symmetric singular G; ESTIMATORS E9 "least
           squares", not plain CG on an inconsistent system); Pi x~ = x~ - r, r the true final residual.  Printed: range residual
           ||(I - Pi) x~|| / ||x~||, the normal-equation residual ||G r|| / ||G x~||; the consistent solve on x gives G+ x and
           ||r_x|| / ||x|| (an upper bound on ||(I - Pi) x|| / ||x||, which is 0 in exact arithmetic on one set).
  x~       x - m-.  P^ = x~ x~^T (one realised draw, oracle).
  Sigma^   the within-state covariance of the 64 readings (E1-type estimate of Cov xi; a stand-in on CE).  LEAVE-ONE-OUT: batch
           b's arms use Sigma^_{-b} (the other 63 readings), so b's own reading never enters its gain (CARRY, am2).  The
           predictions (expected Phi_1 excess) use the full Sigma^ (stated).
  g*_I     per tensor tr P^_ii / (tr P^_ii + tr Sigma^_ii) (Theorem 5 per tensor; W = I is block-diagonal, so exact per tensor).
  g*_{G~,c} per tensor, one scalar gain per tensor [MEMORY_GAIN mark: scalar gain per tensor]: the minimiser over the gain vector
           D(g) of §10.3(b)'s expected Phi_1 excess at scale c, i.e. c M g = n with M_ij = tr(G~+_i G_ij G~+_j S_ji) and
           n_i = tr([P Pi G~+]_ii) = (Pi x~)_i . (G~+ x~)_i (§10.2(c)'s block expansion applied to §10.3(b); cross-tensor blocks
           KEPT).  Printed beside it: the decoupled form n_i / (c M_ii) [truncation: cross-tensor blocks dropped, §10.2(c)] and
           the one-block scalar sum(n) / (c sum(M)) (§10.3's "one tensor block").  M from per-tensor forward-mode products on D.
  c*       O4's eta* (DESIGN O4) for the batch-mean A2 direction u = -mean_b G~+ m_b(g*_I) at unit scale, read on set D
           (x and u^T G_D u on D; independent of the scoring set A, as theory/ESTIMATORS.md E12's setting requires; contract
           rev 2.2 CHANGES 1c), held for all 64 batches [oracle; truncation: first order, §10.3(c); R dropped], capped at
           0.999 rho^_32(u) (root test, order 32, first 256 rows of D, on the unit direction u/|u| and rescaled, BEST_STEP
           Thm 3.1; a labelled guard on the estimate, CHARTER L391/L395; "cap-set (at 0.999·rho^_32)" when it binds).
           rho^ NaN or <= 0: INVESTIGATE (c*'s cap undefined); rho^ unbounded: "no cap".  Printed beside r_lin(c* u) ("inside the r_lin estimate", never "inside R").
  arms     per batch b, m_b = m- + D(g) nu_b, nu_b = x^_b - m-, d = -s G~+ m_b:  A0 g = 0.1 (SOAP's 1 - beta1) at s = c;
           A1 g*_I at c; A2 g*_I at c*; A3 g*_{G~,c*} at c*.  Rule: A3 - A2 (weighting); reported: A2 - A1 (scale), A1 - A0
           (memory vs SOAP).
  scores   real-loss one-step decrease L_A(theta) - L_A(theta + d) on set A (per-sequence CE, float64).  Every test the
           decision reads is by theory/ESTIMATORS.md E12: per-unit contrasts over the units (batch b, sequence s) (E12 (a) 3);
           the crossed two-term SE^2 = Var_b(batch means)/64 + Var_s(sequence means)/1024, conservative by sigma_e^2/(64*1024)
           (E12 (b), exact identity, C1), with the MS_e-corrected SE printed beside it; resolvability of A2's decrease first
           (E12 (d); floor 1e-4 nat, KG1); "2 SE" is E12 (e)'s per-state convention, no family-wise claim.  The batch-only
           paired SE (sd / 8) is kept as a record.  Phi_1(d) = x.d + 1/2 d^T G d on D (from the per-tensor Grams; (H3) d^T G d > 0 counted).
           Phi_1's predicted excess per arm [exact for Phi_1 given the oracle P^, Sigma^]: §10.3(b)'s
           1/2 mu^T G mu + 1/2 [s^2 g^T M g - 2 s g^T n + tr(B P^)], mu = (s G~+ - G+) m-, printed as its ARM-DEPENDENT part
           1/2 (s^2 m-^T G~+ G G~+ m- - 2 s (G~+ m-).(Pi m-)) + 1/2 (s^2 g^T M g - 2 s g^T n): differences between arms are
           exact; the dropped constant 1/2 (m-^T G+ m- + x~^T G+ x~) and Phi_1(d_GN) = -x.G+x/2 depend on G's near-null
           eigenvalues and are Krylov (MINRES) estimates, printed once and used in no comparison.
  r_lin    each scored step's linearised source rate on its own batch (series.taylor order 1; F21's method; an ESTIMATE):
           r_lin < 1 = "inside the r_lin estimate"; otherwise "left R or unclassified".  A non-finite loss stops the run
           (NONFINITE line), classified per E10 item 5 / CHARTER L387, L390.
rev 2.5 objects (contract rev 2.5 Method 1-3, TEST, Decision):
  x_j      the mean CE gradient on group j of D (8 disjoint groups of 128 in index order); x = mean_j x_j (= rev 2.2's x); the
           group means are saved to OUT/x_groups_k<k>.pt (md5 in results.json); e_j = x_j - x.
  C^       (1/(8*7)) sum_j e_j e_j^T, unbiased for Cov eps of the 1024-mean (exact; groups i.i.d. draws from D's sampling).
           P^_c = x~x~^T - C^ replaces x~x~^T in every target [stand-in: one realised draw minus an 8-group noise estimate, 7 dof].
           Only weighted traces enter: tr C^ (A1, A2: per tensor), tr(Pi G~+ C^) in n, tr(G~+ G G~+ C^) in M (per-tensor Grams
           of the 8 tangents G~+ e_j on D).  Pi e_j = e_j is used [exact: each x_j is a CE gradient on rows of D, Psi_D^T r/N with
           r summing to zero over the classes at every position, so it lies in range(Psi_D^T H_D) = range(G_D); the printed
           ||r_x||/||x|| bounds the numerical part], so no further least-squares solve is needed.
  D_X(g)   (code_r26 M1, D4_theory.md 5845f70 decision 1) the COUPLED Phi_1 decrease at the fixed c*: c* g^T n - 1/2 c*^2 g^T M g,
           M's cross-tensor blocks kept (MEMORY_GAIN §10.2(c), §10.3(b); A3's coupled target is its stationary point), with n, M
           the full-data noise-corrected ones (the same M for both arms: same G~, same c*; W-D4).  The per-tensor sum
           sum_i [b_i g_i - 1/2 a_i g_i^2], b_i = c* n_i, a_i = c*^2 M_ii (block-diagonal truncation), its jackknife and
           g+ = b/a per tensor are printed as records; the rule never reads them.
  jackknife  for each group j: the arm's own target recomputed from the other 7 groups (x(-j), C^(-j); A2: g*_I with tr P^_c(-j);
           A3: n(-j), M(-j) with the LOO-over-groups Q_P and Q_C), the batch Sigma^ (full) and c* fixed; Delta = D_A3 - D_A2 at
           the full-data gains, Delta(-j) at the leave-one-out gains; bias_jk = 7 (mean_j Delta(-j) - Delta); Var_jk =
           (7/8) sum_j (Delta(-j) - mean_j Delta(-j))^2 [first order in SD; Phi_1 truncation; law-free].
  rule     z'_c = mean z' - bias_jk; SE_c^2 = SE(z')^2 + Var_jk (z' on set A, the groups on D: disjoint data, no covariance);
           '5W ahead' if z'_c >= 2 SE_c, 'not ahead' if <= -2 SE_c, else indeterminate; XNOISE-DOMINATED (a record) when
           SD_jk(Delta) > SE(z').  Printed beside, records only: SD_jk(g^_X), the first-order propagation SD_prop(g^_X) through
           C^, kappa_g (excess kurtosis of the 8 first-order group influences) and the moment form 2/7 + kappa_g/8; at
           XNOISE-DOMINATED states also the side read at t_7 = 2.36 SE_c (tm5 W-D7; the rule reads 2 SE_c as the contract writes),
           and at every state the Satterthwaite dof of SE_c (tm5 G7; batch B-1, sequence F-1 and jackknife 7 dof; a record).
           Non-PD M (code_r26 M2, decision 2): where M with P^_c has smallest eigenvalue <= 0 the state reads 'indeterminate
           (M with P^_c not positive definite)', stays among the rule's states, counts for no side, and prints a column-0
           'INVESTIGATE k=..' line (min eig, tr Q_C, tr Q_Sigma) without exiting; the A3 <= A2 check prints 'not applicable'.
           A per-tensor tr P^_c < 0 alone is a record, never this path.
  TEST     the noise norm n^(m) = sqrt(tr Cov) of a size-m mean, separately per size from the spread of means of that size:
           m = 128 from the 8 group means (7 dof), 256 from 4 pair-means (3 dof), 512 from 2 half-means (1 dof), each with its
           effective dof (k-1)(tr C^_m)^2/tr(C^_m^2); ratio to the 1/sqrt(m) line through m = 128; > 30% off is printed
           'NOISE SCALING OFF (dof n)', a record only; |D| = 1024 has no replicate inside D (not estimated).
Stops (contract rev 2.5 RUN PLAN 2, rev 2.2's other checks): INVESTIGATE if G's half-split error > 0.2, the normal-equation
residual of the x~ solve > 0.1, or ||r_x|| / ||x|| > 0.05, or rho^_32 NaN or <= 0 (c*'s cap undefined); also (code checks, a
code fault if hit) u^T G_D u <= 0, eta* <= 0, the exact Phi_1 check A3 <= A2 at c*.  x's half-split error is a record (rev 2.2's
0.1 stop removed by rev 2.4/2.5).  Non-finite: NONFINITE.  Smoke (YD4SMOKE=1, tiny model): thresholds are printed, not stops.
Env: YDEV (required), YLOSS=ce, YSEED=5; smoke-only overrides YD4STATES YD4NB YD4BSZ YD4ND YD4NA YD4LSIT YD4NRHO YD4DENSE
YD4FORCE YD4HOOKCHECK YD4FORCENANRHO (forces rho^_32 = NaN: the negative test of the INVESTIGATE stop); any mode: YD4ROWS (rows per forward-mode chunk; memory only) and YD4A3 (A3's per-tensor target:
coupled = the exact minimiser over D(g), default; decoupled; oneblock; logged, part of the RUN line).
D4.u2 (bs_optimizer/theory/inbox/D4.u2.md, Method 1): YD4DUMP=1 (default 0; any mode) saves after each state OUT/gain_k<k>.pt
with the arrays of Theorem 4.13(1)'s Phi_1 for the gain split (d4_gain_split.py): names, c, c*, xd_m, xd_b, Gmm, Y, C, the NB
leave-one-batch-out g*_I vectors, the one-block g*_I and the batch-mean Phi_1 changes of A0 and A1 (md5 in results.json,
states[k].gain_dump).  It only adds that file and that record; no number of the run changes.
D4.m1.u1 (bs_optimizer/theory/inbox/D4.m1.u1.md, Method 1): the same file also holds, per tensor, Gmx (Gmx[k, i] = (G~+m-)_k .
G_ki (G~+x~)_i), h_c (Theorem 4.13(1)'s h at SOAP's scale c; the run's own h is at c*), n_raw, n_corr, trP_raw, trP,
trSigma_full, trSigma_loo (NB, nT; the leave-one-batch-out traces behind g*_I, for the jackknife of the one-block gain), xAxt =
x_i . (G~+x~)_i, e_b = |x^_b,i - m-_i|^2 and u_b = (x^_b,i - m-_i) . (G~+(x^_b - m-))_i (NB, nT), and the x~ solve's two
residuals.  Inner products of arrays already formed: no network or Gram product is added.
D4.m1 (bs_optimizer/theory/inbox/D4.m1.md): YD4M1=1 (default 0; needs YD4A3=coupled) adds, after each state's A0-A3, the arms
A4, A5, A6, A6s, A2s, A3s with their checks (i)-(iii), contrasts, gains and records (d4_m1.py, imported only then; record
states[k].m1, file OUT/perseq_m1_k<k>.pt), and after the rule the outcome A/B/C and the PREDICT keys.  A0-A3 and the rule are
unchanged.  Check (i) reads run d4_onestep_ce_r26's results.json (pinned md5); smoke only: YD4M1REF=<results.json>.
"""
import hashlib
import json
import math
import os
import sys
import time

HERE = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, HERE)
if "YDEV" not in os.environ:
    sys.exit("d4_onestep.py: YDEV must be set (SWARM_SETUP §2c)")
import torch  # noqa: E402
from torch.func import jvp, vmap  # noqa: E402
import yardstick_seq as ys  # noqa: E402
import series  # noqa: E402
import rootR  # noqa: E402
import stepgap as sg  # noqa: E402  (Gv, big_grad, grad_on, soap_back, rate; imports bso, which also pins YDEV)
from diag import soap_rot  # noqa: E402

SOAP_DIR = os.path.realpath(os.path.join(os.environ["SCRATCH"], "swin_long24/code/optimizer/bench/third_party/soap"))
sys.path.insert(0, SOAP_DIR)
from soap import SOAP  # noqa: E402

DEV, F64, E = ys.DEV, torch.float64, ys.E
if os.environ["YDEV"] != DEV:
    sys.exit("d4_onestep.py: YDEV=%s but the device picked is %s" % (os.environ["YDEV"], DEV))
if ys.LOSS not in ("ce", "mse"):
    sys.exit("d4_onestep.py: YLOSS must be ce (D4) or mse (D4MSE)")
MSE = ys.LOSS == "mse"                 # D4MSE Method 1
SMOKE = E("YD4SMOKE", "0") == "1"
ints = lambda s: [int(v) for v in s.replace(",", " ").split()]  # noqa: E731

# ---------------------------------------------------------------- contract constants (rev 2.2); a full run refuses any change
CON = {"states": [150, 300, 500, 550], "nb": 64, "bsz": 32, "nd": 1024, "na": 1024, "lsit": 1000 if MSE else 250, "nrho": 256}
# D4MSE Method 5: 1000 MINRES iterations on squared error [choice, not derived]
RULE_STATES = (300, 500, 550)          # k = 150 is reported, not in the rule (contract Decision)
LR, KSCH = 0.015 if MSE else 0.025, 600   # F1c's tuned rate (MSE / CE); linear decay over 600 calls (a1late_state.py)
SEED_D, SEED_A, SEED_B0 = 31001, 31021, 41000
G_SOAP = 0.1                           # A0: SOAP's own gain 1 - beta1 (soap.py betas (0.9, 0.95))
RULE_FRAC = 0.2                        # contract rev 2.2 Decision: z' = (loss_A2 - loss_A3) - 0.2 (L0 - loss_A2), per unit
RULE_K = 2.0                           # "2 SE": E12 (e)'s per-state convention, no family-wise claim
FLOOR = 1e-4                           # E12 (d) floor, nat [placeholder, no measured basis (KG1)]; resolved-POSITIVE side only (rev 2.7)
CAPLAB = "cap-set (at 0.999·rho^_32)"  # owner ruling on the 0.999 guard (CHARTER L391/L395); E12 (c) 4
TH = {"G_half": 0.2, "normal_eq": 0.1, "x_range": 0.05}    # INVESTIGATE thresholds (rev 2.2 RUN PLAN 3, kept by rev 2.5 L35)
NGRP = 8                               # rev 2.5 Method 1: 8 disjoint groups of D (index order)
T7 = 2.36                              # tm5 W-D7: two-sided 95% t quantile at 7 dof; printed beside the rule, never used by it
NOISE_OFF = 0.3                        # rev 2.5 TEST: 'NOISE SCALING OFF' when a size's ratio to the 1/sqrt(m) line is > 30% off
CONMD5_25 = "7f2425ab1416f160ac78f567f01c947a"   # contract rev 2.5 (logged in results.json)
CONMD5_26 = "e906bb8476c06c30b24962d4f4d704af"   # contract rev 2.6 (code_r26: theory M1 coupled D_X, M2 non-PD M; logged)
CONMD5_28 = "c1c77993d0fbb6e14c9ea96851dbfaef"   # contract rev 2.8 (code_r26b: D_X linear term n + h; floor positive side only)
GUARD = 0.999                          # c*'s cap at 0.999 rho^_32 (CHARTER L391/L395; tm3 W5)
C_CONTRACT = {150: 0.0188, 300: 0.0125, 500: 0.0042, 550: 0.0021}
F5_RANGE = (0.046, 0.224)              # F5: pooled weight-basis gain along SOAP, CE, rate 0.02 (stand-in; 1 seed; preliminary)
HELD500 = 2.5505597591400146           # F20: held-out at theta_500 (= F1c's)
SC = os.environ["SCRATCH"]
HELD_REL = 1e-4                        # D4MSE Method 3: held-out vs F1c, relative; above it the replay is not read
PINS = {150: (os.path.join(SC, "hn_logs/bso_A1s1a_pilot/tensors"), "theta_150.pt", "9fd7c9601cce8b81fea396943c7a8da1",
              "6c6fbf1ac84672432e815d5111702b1c"),
        500: (os.path.join(SC, "hn_logs/bso_A1s3_r1/state500/tensors"), "theta_500.pt", "abecb63c0f48c130eec4fb0405605ad8",
              "76869d38a2a48430850006cc36e6c4e8")}
F1C = (os.path.join(SC, "hn_logs/bso_A1_sweep0b/ce_s5.json"), "a9cde7cfa7983fead9a44a5b06d18384")
OH1V4 = {os.path.join(SC, "hn_logs/bso_OH1_v4_ce/ce_s5_a1.json"): "9827064c9ab612698a0f51db3d497da9",
         os.path.join(SC, "hn_logs/bso_OH1_v4_ce/ce_s6_a1.json"): "63248db7891f5c748cdc7e492d1c0af6",
         os.path.join(SC, "hn_logs/bso_OH1_v4_ce/ce_s7_a1.json"): "b9d3ca82f34649a7934c9342bc95c226"}
if MSE:        # D4MSE Methods 3, 6, 8: no CE pins, contract step sizes or OH1 v4 logs; the F1c reference is the MSE file
    PINS, OH1V4, C_CONTRACT = {}, {}, {}
    F1C = (os.path.join(SC, "hn_logs/bso_A1_sweep0b/mse_s5.json"), "a9c0fb6cf1e25e3021ed3687fa3335ba")

OVR = {"states": ("YD4STATES", ints), "nb": ("YD4NB", int), "bsz": ("YD4BSZ", int), "nd": ("YD4ND", int), "na": ("YD4NA", int),
       "lsit": ("YD4LSIT", int), "nrho": ("YD4NRHO", int)}
CFG = dict(CON)
for _k, (_v, _f) in OVR.items():
    if _v in os.environ:
        CFG[_k] = _f(os.environ[_v])
if not SMOKE:
    _bad = [k for k in CON if CFG[k] != CON[k]]
    for _v in ("YD4DENSE", "YD4FORCE", "YD4HOOKCHECK", "YD4FORCENANRHO", "YD4FORCEXNOISE"):
        if E(_v, "0") != "0":
            _bad.append(_v)
    _model = {"YT": ys.T, "YV": ys.V, "YD": ys.D, "YNB": ys.NB, "YB": ys.B, "YSEED": ys.SEED, "YHO": ys.HO}
    if _model != {"YT": 32, "YV": 256, "YD": 48, "YNB": 2, "YB": 32, "YSEED": 5, "YHO": 512}:
        _bad.append("model/seed %s" % _model)
    if MSE and (ys.O, ys.NOISE) != (256, 0.1):
        _bad.append("YO/YNOISE %s" % ((ys.O, ys.NOISE),))
    if _bad:
        sys.exit("d4_onestep.py: a full run needs the contract's constants and model; changed: %s" % _bad)
STATES = sorted(CFG["states"])
# D4MSE Method 5: on squared error a threshold hit at k = 150 (outside the rule, first in order) is flagged and does not stop; the
# smoke applies this to its first state so both paths run
NOSTOP = () if not MSE else ((STATES[0],) if SMOKE else (150,))
NB, BSZ, ND, NA, LSIT, NRHO = CFG["nb"], CFG["bsz"], CFG["nd"], CFG["na"], CFG["lsit"], CFG["nrho"]
ROWS = int(E("YD4ROWS", "8"))
A3V = E("YD4A3", "coupled")            # A3's per-tensor target: coupled (default; exact minimiser over D(g)) | decoupled | oneblock
if A3V not in ("coupled", "decoupled", "oneblock"):
    sys.exit("d4_onestep.py: YD4A3 must be coupled, decoupled or oneblock")
if E("YD4DUMP", "0") not in ("0", "1"):
    sys.exit("d4_onestep.py: YD4DUMP must be 0 or 1")
DUMP = E("YD4DUMP", "0") == "1"        # D4.u2: save the Phi_1 arrays of each state
if E("YD4M1", "0") not in ("0", "1"):
    sys.exit("d4_onestep.py: YD4M1 must be 0 or 1")
M1 = E("YD4M1", "0") == "1"            # D4.m1: two gains per tensor (d4_m1.py)
if M1 and A3V != "coupled":
    sys.exit("d4_onestep.py: YD4M1=1 needs YD4A3=coupled")
if not SMOKE and "YD4M1REF" in os.environ:
    sys.exit("d4_onestep.py: YD4M1REF is a smoke variable; a full run reads the pinned reference")
DENSE = SMOKE and E("YD4DENSE", "0") == "1"
FORCE = SMOKE and E("YD4FORCE", "0") == "1"
HOOKCHECK = SMOKE and E("YD4HOOKCHECK", "1") == "1"
FORCENAN = SMOKE and E("YD4FORCENANRHO", "0") == "1"
FORCEXN = SMOKE and E("YD4FORCEXNOISE", "0") == "1"   # smoke only: inflates Var_jk so the XNOISE-DOMINATED path runs (contract RUN PLAN 1)
if NB < 3 or ND % 2 or BSZ < 2 or ND % NGRP or ND // NGRP < 2:
    sys.exit("d4_onestep.py: needs NB >= 3 (leave-one-out Sigma^), ND even (half-split) and a multiple of %d with >= 2 rows per "
             "group (rev 2.5 Method 1), BSZ >= 2" % NGRP)

T0 = time.time()
OUTDIR = [None]                        # cmd_onestep sets it; one_state saves x_groups_k<k>.pt there
FT = sg.bso.F_TOK * ys.T               # forward matrix-product flops per sequence (FL1; F = FT * ys.B = bso.F_FWD)
FL = {"replay": 0.0, "grad": 0.0, "gprod": 0.0, "fwdmode": 0.0, "gram": 0.0, "series": 0.0, "score": 0.0}
LABEL = ("1 seed (5), CE only, single-problem (synthetic bench), 4 states (3 in the rule), preliminary; an oracle-quantity "
         "comparison (same oracle quantities in every arm), expected but not proved to bound what an estimator of either target "
         "can buy on the real loss; 5W weighting a design choice, not the theory's step (CHARTER L409)")
if MSE:
    LABEL = ("1 seed (5), squared error, single problem (synthetic bench), 4 states of one trajectory (3 late), oracle-quantity "
             "one-step readings, preliminary; nothing about training, the best step or R, and no ranking of optimizers is read; 5W weighting a design choice, not the "
             "theory's step")


def log(*a):
    print("[%7.1fs]" % (time.time() - T0), *a, flush=True)


def fmt(v):
    """numbers for the log: '+inf' is legitimate only for a root-test radius with vanishing terms; printed as 'unbounded' so the
    gate's stop-marker scan sees only real non-finite values"""
    if v is None:
        return "absent"
    if isinstance(v, float) and math.isinf(v) and v > 0:
        return "unbounded"
    return "%.6g" % v


def num(v):
    """a record value that may be undefined: never prints a non-finite word into a gated log"""
    v = float(v)
    return "%.4g" % v if math.isfinite(v) else "undefined"


def md5f(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def md5t(t):
    return hashlib.md5(t.detach().cpu().contiguous().numpy().tobytes()).hexdigest()


def seq_hashes(x):
    """oh1.py seq_hashes: md5 of each row of input tokens (int64 bytes)"""
    xn = x.detach().to("cpu", torch.int64).numpy()
    return [hashlib.md5(r.tobytes()).hexdigest() for r in xn]


def tf32_flags():
    return {"cuda.matmul.allow_tf32": bool(torch.backends.cuda.matmul.allow_tf32),
            "cudnn.allow_tf32": bool(torch.backends.cudnn.allow_tf32),
            "float32_matmul_precision": torch.get_float32_matmul_precision(),
            "NVIDIA_TF32_OVERRIDE": os.environ.get("NVIDIA_TF32_OVERRIDE", "unset"),
            "TORCH_ALLOW_TF32_CUBLAS_OVERRIDE": os.environ.get("TORCH_ALLOW_TF32_CUBLAS_OVERRIDE", "unset")}


class tf32_off:
    def __enter__(self):
        self.old = torch.backends.cuda.matmul.allow_tf32
        torch.backends.cuda.matmul.allow_tf32 = False

    def __exit__(self, *a):
        torch.backends.cuda.matmul.allow_tf32 = self.old


def to64(d):
    return {k: v.detach().to(F64) for k, v in d.items()}


def dotd(a, b):
    return float(sum((a[k] * b[k]).sum() for k in a))


def normd(a):
    return math.sqrt(max(dotd(a, a), 0.0))


def lin(al, a, be, b):
    return {k: al * a[k] + be * b[k] for k in a}


def flat(d, names):
    return torch.cat([d[n].reshape(-1) for n in names])


def unflat(v, like, names):
    out, i = {}, 0
    for n in names:
        k = like[n].numel()
        out[n] = v[i:i + k].reshape(like[n].shape)
        i += k
    return out


def finite(v):
    return isinstance(v, (int, float)) and math.isfinite(v)


def write_json(path, obj):
    with open(path + ".tmp", "w") as f:
        json.dump(obj, f, indent=1, default=str)
    os.replace(path + ".tmp", path)


def flops_out():
    tot = sum(FL.values())
    return {"parts_F": {k: v / sg.bso.F_FWD for k, v in FL.items()}, "total_flops": tot, "total_F": tot / sg.bso.F_FWD,
            "F_FWD": sg.bso.F_FWD, "convention": "FL1: matrix products only; gradient 3F and G-product 3F per 32 rows; a "
            "forward-mode (single-tensor) product counted as one forward per tangent plus one primal per tensor (upper bound); "
            "series_flops(k) per row as oh1.py L165; replay 4.14F per call; scoring 1F per 32 rows; the per-tensor Gram "
            "contractions are counted under 'gram' (matrix products of the measurement, not of the network)"}


def series_flops_rows(k, rows):
    att = sg.bso.NB * 4 * ys.T * ys.D / sg.bso.F_TOK
    return ((1 + 2 * k) * (1 - att) + (k + 1) * (k + 2) / 2 * att) * FT * rows


# ================================================================ D4MSE: replay reference and h reading
def f1c_held(path, want_md5, lr):
    """{k: held-out} of F1c's arm at rate lr (field hl = [k, flops, held-out]); md5 pinned"""
    if md5f(path) != want_md5:
        sys.exit("d4_onestep.py: %s md5 is not %s" % (path, want_md5))
    for arm in json.load(open(path))["res"]:
        if abs(float(arm["arm"]["lr0"]) - lr) < 1e-12:
            return {k_: h_ for k_, _, h_ in arm["hl"]}
    return None


def held_mse(ref, got):
    """D4MSE Method 3: (relative difference, readable, text): same, or <= HELD_REL ('not bitwise'), else DIFFERS"""
    rel = abs(got / ref - 1) if ref else None
    if ref == got:
        return rel, True, "same"
    if rel is not None and rel <= HELD_REL:
        return rel, True, "not bitwise, rel %.3g <= %g" % (rel, HELD_REL)
    return rel, False, "DIFFERS"


def h_reading(nahead, nnot, late):
    """D4MSE 'What each outcome changes': late = the h_terms of the late states; 'h does not decide' only if h was read as not
    deciding at all but at most one of them.  A state with M not positive definite is not read (h_decides None) and counts
    toward 'h decides' (the contract defines no exclusion, and h there was never read); the reading says how many"""
    ndec = sum(t_["h_decides"] is True for t_ in late)
    nna = sum(t_["h_decides"] is None for t_ in late)
    decides = ndec + nna >= 2
    if nahead >= 2:
        reading = ("stage-2 case, whether h decides or not: a squared-error design question is opened for the weighted target, "
                   "with a predictable estimator of it; no training run follows from this task")
    elif decides:
        reading = ("h decides and the outcome is not 'ahead': it sets no memory target and is not read against the weighted "
                   "one; the target decision waits on D4.m1's arms on squared error")
    elif nnot >= 2:
        reading = ("h does not decide, 5W ~ pooled: the pooled target stays the next derived design's default on squared error "
                   "(M-c not closed: one step, one seed, preliminary)")
    else:
        reading = "h does not decide, undecided: recorded with the SE and the state-by-state numbers"
    if nna:
        reading += (" [%d late state(s) not read (M not positive definite), counted as deciding; h read as deciding at %d]"
                    % (nna, ndec))
    return {"n_h_decides": ndec, "n_not_applicable": nna, "h_decides": decides, "reading": reading}


# ================================================================ replay (state save)
def _copy_state(st):
    return {"exp_avg": st["exp_avg"].detach().clone(), "exp_avg_sq": st["exp_avg_sq"].detach().clone(),
            "Q": [q.detach().clone() if len(q) else [] for q in st["Q"]], "step": int(st["step"])}


def run_loop(states, hooks, check_pool=None):
    """a1late_state.py's loop (= a1s1a.py L199-219): calls 1 .. max(states)+1, torch defaults (no TF32 override).  hooks=True
    clones (read-only) theta_k, SOAP's state after call k, call k+1's batch gradient and theta_{k+1} for k in states; the held-out
    loss at theta_k is read in both modes (the comparison of the hook check)"""
    need = max(states) + 1
    pool = sg.bso.make_pool(KSCH)
    if check_pool is not None:        # D4MSE Method 7: before the pool is used
        check_pool(pool)
    p = {k: v.clone().requires_grad_(True) for k, v in ys.init(ys.SEED).items()}
    names = list(p.keys())
    opt = SOAP(list(p.values()), lr=LR, betas=(0.9, 0.95), weight_decay=0.0, precondition_frequency=10)
    saves, held = {}, {}
    for k in range(1, need + 1):
        x, y = pool[0][(k - 1) * ys.B:k * ys.B], pool[1][(k - 1) * ys.B:k * ys.B]
        for g in opt.param_groups:
            g["lr"] = LR * (1 - (k - 1) / KSCH)
        j, rec = k - 1, None
        if hooks and j in states:
            rec = {"k": j, "names": names, "theta": {n: p[n].detach().clone() for n in names},
                   "state": {n: _copy_state(opt.state[p[n]]) for n in names}, "lr_call": opt.param_groups[0]["lr"],
                   "batch_rows": [(k - 1) * ys.B, k * ys.B], "batch_x_md5": md5t(x), "batch_y_md5": md5t(y)}
        opt.zero_grad()
        ys.loss_fn(ys.fwd(p, x), y).backward()
        if rec is not None:
            rec["gB"] = {n: p[n].grad.detach().clone() for n in names}
        opt.step()
        FL["replay"] += 4.14 * sg.bso.F_FWD
        if rec is not None:
            rec["theta_next"] = {n: p[n].detach().clone() for n in names}
            saves[j] = rec
        if k in states:
            held[k] = ys.held({n: v.detach() for n, v in p.items()})
    final = {n: p[n].detach().clone() for n in names}
    return saves, held, final, pool, need, names


def rebuild_call(rec):
    """SOAP's call k+1 rebuilt from the saved state in soap.py's arithmetic (a1s3_split.py soap_parts, verbatim in substance):
    exp_avg 0.9 m- + 0.1 rot(g_B), denominator sqrt(0.95 v^ + 0.05 rot(g_B)^2) + 1e-8, bias-corrected step size"""
    names = rec["names"]
    step, t = {}, None
    for n in names:
        st = rec["state"][n]
        gp = soap_rot(rec["gB"][n], st["Q"])
        ea = st["exp_avg"].clone().mul_(0.9).add_(gp, alpha=0.1)
        den = st["exp_avg_sq"].clone().mul_(0.95).add_(gp.square(), alpha=0.05).sqrt().add_(1e-8)
        step[n] = sg.soap_back(ea / den, st["Q"])
        t = st["step"] + 1
    ss = rec["lr_call"] * (1 - 0.95 ** t) ** 0.5 / (1 - 0.9 ** t)
    dS = {n: (rec["theta_next"][n] - rec["theta"][n]) for n in names}
    num = math.sqrt(sum(float(((-ss * step[n]).double() - dS[n].double()).pow(2).sum()) for n in names))
    den_ = math.sqrt(sum(float(dS[n].double().pow(2).sum()) for n in names))
    return num / den_, ss, t


def cmd_replay(out):
    if os.path.exists(os.path.join(out, "results.json")):
        sys.exit("d4_onestep.py: %s already holds a results.json; use a new OUT" % out)
    os.makedirs(os.path.join(out, "states"), exist_ok=True)
    R = {"script": "d4_onestep.py replay", "labels": LABEL, "mode": "smoke" if SMOKE else "full", "cfg": CFG,
         "model": {"T": ys.T, "V": ys.V, "D": ys.D, "NB": ys.NB, "B": ys.B, "seed": ys.SEED, "loss": ys.LOSS},
         "torch": torch.__version__, "device": DEV, "tf32_in_replay": tf32_flags(), "flags": [], "checks": {}}
    log("D4 replay: published SOAP (%s), %s, rate %g, K %d, seed %d; states %s; mode %s; TF32 (torch defaults, F20's path) %s"
        % (os.path.join(SOAP_DIR, "soap.py"), ys.LOSS.upper(), LR, KSCH, ys.SEED, STATES, R["mode"], R["tf32_in_replay"]))
    log("soap.py md5 %s" % md5f(os.path.join(SOAP_DIR, "soap.py")))
    check_pool = None
    if MSE:
        ref_p = E("YD4POOLREF", "")
        want = None
        if ref_p:
            want = json.load(open(ref_p)).get("pool_md5")
            if not want:
                sys.exit("d4_onestep.py: YD4POOLREF %s holds no pool_md5" % ref_p)

        def check_pool(pool_):
            got = {"x": md5t(pool_[0]), "y": md5t(pool_[1])}
            R["pool_md5"] = got
            R["pool_md5_ref"] = ref_p or None
            if want is None:
                log("POOL MD5 recorded (no earlier value on record): tokens %s targets %s" % (got["x"], got["y"]))
            elif got != want:
                print("POOL MD5 MISMATCH: got tokens %s targets %s want tokens %s targets %s INVESTIGATE"
                      % (got["x"], got["y"], want["x"], want["y"]), flush=True)
                sys.exit(1)
            else:
                log("POOL MD5 OK tokens %s targets %s (as %s)" % (got["x"], got["y"], ref_p))
        R["not_bitwise"] = []
    saves, held, final, pool, need, names = run_loop(set(STATES), hooks=True, check_pool=check_pool)
    ok = True
    if HOOKCHECK:
        _, held2, final2, _, _, _ = run_loop(set(STATES), hooks=False)
        same_h = all(held[k] == held2[k] for k in held)
        same_t = all(torch.equal(final[n], final2[n]) for n in names)
        R["checks"]["hook_identity"] = {"held_with": held, "held_without": held2, "held_identical": same_h,
                                        "final_theta_bitwise": same_t, "calls": need}
        log("REPLAY HOOK CHECK: held-out at k = %s with hooks %s, without %s; identical %s; theta after call %d bitwise %s"
            % (sorted(held), [fmt(held[k]) for k in sorted(held)], [fmt(held2[k]) for k in sorted(held)],
               "yes" if same_h else "NO", need, "yes" if same_t else "NO"))
        ok &= same_h and same_t
    ph = seq_hashes(pool[0][:need * ys.B])
    with open(os.path.join(out, "pool_hashes.json"), "w") as f:
        json.dump({"rows": need * ys.B, "hashes": ph}, f)
    R["pool_hashes"] = {"file": "pool_hashes.json", "rows": need * ys.B, "md5": md5f(os.path.join(out, "pool_hashes.json"))}
    f1c = None
    if not SMOKE:
        f1c = f1c_held(F1C[0], F1C[1], LR)
        if MSE and f1c is None:
            sys.exit("d4_onestep.py: %s holds no arm at rate %g" % (F1C[0], LR))
    R["states"] = {}
    for k in STATES:
        rec = saves[k]
        rel, ss, t = rebuild_call(rec)
        s = {"held": held[k], "soap_t_of_call": t, "step_size_c": ss, "lr_call": rec["lr_call"], "rebuild_rel": rel,
             "batch_rows": rec["batch_rows"], "batch_x_md5": rec["batch_x_md5"], "batch_y_md5": rec["batch_y_md5"]}
        line = "STATE k=%d: theta_k = weights after %d calls; SOAP state after call %d (step count %d); call %d: lr %.6g, c %.6g; " \
               "held %.10g; SOAP's call rebuilt from the saved state, rel %.3g" % (k, k, k, t - 1, k + 1, rec["lr_call"], ss,
                                                                                     held[k], rel)
        if rel > 1e-4:
            if DEV == "cuda":
                ok = False
                R["flags"].append("k=%d: SOAP's call %d not rebuilt (rel %.3g > 1e-4)" % (k, k + 1, rel))
            else:
                R["flags"].append("CPU: k=%d rebuild rel %.3g > 1e-4 (GPU stops here)" % (k, rel))
        if f1c is not None and MSE:                    # D4MSE Method 3
            ref = f1c.get(k)
            s["F1c_held"] = ref
            s["F1c_same"] = (ref == held[k])
            s["F1c_rel"], within, tag_ = held_mse(ref, held[k])
            line += "; F1c's logged held-out at k=%d %s (%s)" % (k, fmt(ref), tag_)
            if not within:
                ok = False
                R["flags"].append("k=%d: held %.10g differs from F1c's %s by more than %g relative" % (k, held[k], ref, HELD_REL))
            elif ref != held[k]:
                R["not_bitwise"].append("k=%d rel %.3g" % (k, s["F1c_rel"]))
        elif f1c is not None:
            ref = f1c.get(k)
            s["F1c_held"] = ref
            s["F1c_same"] = (ref == held[k])
            line += "; F1c's logged held-out at k=%d %s (%s)" % (k, fmt(ref), "same" if ref == held[k] else "DIFFERS")
            if ref != held[k]:
                ok = False
                R["flags"].append("k=%d: held %.10g differs from F1c's %s" % (k, held[k], ref))
        if not SMOKE and k in PINS:
            d_, ft, mt, md = PINS[k]
            pin = {}
            for nm_, fn_, want, mine in (("theta", ft, mt, rec["theta"]),
                                         ("d_soap", "d_soap.pt", md, {n: rec["theta_next"][n] - rec["theta"][n] for n in names})):
                pf = os.path.join(d_, fn_)
                got = md5f(pf)
                ref_ = torch.load(pf, map_location=DEV)
                diff = max(float((mine[n].to(F64) - ref_[n].to(DEV)).abs().max()) for n in ref_)
                pin[nm_] = {"file": pf, "md5": got, "md5_ok": got == want, "max_abs_diff": diff}
                if got != want or (DEV == "cuda" and diff != 0.0):
                    ok = False
                    R["flags"].append("k=%d pin %s: md5 %s (want %s), max |diff| %.3g" % (k, nm_, got, want, diff))
            s["pins"] = pin
            line += "; pins theta %s d_SOAP %s (max |diff| %.3g, %.3g)" % (
                "same" if pin["theta"]["max_abs_diff"] == 0 else "DIFFER", "same" if pin["d_soap"]["max_abs_diff"] == 0
                else "DIFFER", pin["theta"]["max_abs_diff"], pin["d_soap"]["max_abs_diff"])
        if not SMOKE and not MSE and k == 500:
            s["held500_pinned"] = HELD500
            line += "; held-out at k=500 vs the pinned %.17g: %s" % (HELD500, "same" if held[k] == HELD500 else "DIFFERS")
            if held[k] != HELD500:
                ok = False
                R["flags"].append("k=500 held %.17g != %.17g" % (held[k], HELD500))
        if not SMOKE and k not in PINS:
            line += "; no contract pin at this k (replay identity; F1c's logged value is the reference)"
        log(line)
        fn = os.path.join(out, "states", "state_k%d.pt" % k)
        torch.save({kk: (vv if kk not in ("theta", "theta_next", "gB") else {n: t_.cpu() for n, t_ in vv.items()})
                    for kk, vv in rec.items() if kk != "state"} | {
                       "state": {n: {"exp_avg": st["exp_avg"].cpu(), "exp_avg_sq": st["exp_avg_sq"].cpu(),
                                     "Q": [q.cpu() if len(q) else [] for q in st["Q"]], "step": st["step"]}
                                 for n, st in rec["state"].items()}, "held": held[k]}, fn)
        s["file"] = "states/state_k%d.pt" % k
        s["md5"] = md5f(fn)
        R["states"][str(k)] = s
    R["manifest"] = {s["file"]: s["md5"] for s in R["states"].values()}
    R["repro_ok"] = bool(ok) and not SMOKE
    R["flops"] = flops_out()
    R["timing_s"] = time.time() - T0
    write_json(os.path.join(out, "results.json"), R)
    log("manifest %s ; flags %s ; replay %.0f F" % (R["manifest"], R["flags"] or "none", FL["replay"] / sg.bso.F_FWD))
    if SMOKE:
        log("D4 REPLAY SMOKE %s (pins and F1c not applicable to the tiny model)" % ("DONE" if ok else "NOT MET"))
        return 0 if ok else 1
    if ok:
        print("D4 REPRO OK", flush=True)
        return 0
    print("INVESTIGATE: D4 replay does not reproduce the pinned values: %s" % R["flags"], flush=True)
    return 1


# ================================================================ least squares on the symmetric singular G (MINRES)
def minres(Aop, b, itmax, keep=(64, 128, 250)):
    """MINRES (Paige & Saunders 1975; scipy.sparse.linalg.minres without preconditioner or shift), float64 flat vectors.
    For a symmetric singular A it minimises ||b - A x|| over the Krylov space, so A x -> Pi b (Pi = A A+) for any b, and
    x -> A+ b for b in range(A).  Returns x, the recursion's residual estimates at the kept iterations, and the count."""
    x = torch.zeros_like(b)
    r1 = b.clone()
    y = r1.clone()
    beta1 = float(r1 @ y) ** 0.5
    if beta1 == 0:
        return x, {}, 0
    oldb, beta, dbar, epsln, phibar = 0.0, beta1, 0.0, 0.0, beta1
    cs, sn = -1.0, 0.0
    w = torch.zeros_like(b)
    w2 = torch.zeros_like(b)
    r2 = r1.clone()
    hist, it = {}, 0
    eps = torch.finfo(F64).eps
    for it in range(1, itmax + 1):
        s = 1.0 / beta
        v = s * y
        y = Aop(v)
        if it >= 2:
            y = y - (beta / oldb) * r1
        alfa = float(v @ y)
        y = y - (alfa / beta) * r2
        r1, r2 = r2, y
        oldb, beta = beta, float(r2 @ y) ** 0.5
        oldeps = epsln
        delta = cs * dbar + sn * alfa
        gbar = sn * dbar - cs * alfa
        epsln = sn * beta
        dbar = -cs * beta
        gamma = max(math.hypot(gbar, beta), eps)
        cs, sn = gbar / gamma, beta / gamma
        phi = cs * phibar
        phibar = sn * phibar
        w1, w2 = w2, w
        w = (v - oldeps * w1 - delta * w2) / gamma
        x = x + phi * w
        if it in keep or it == itmax:
            hist[it] = phibar / beta1
        if beta <= 1e-300 * beta1:
            break
    hist[it] = phibar / beta1
    return x, hist, it


# ================================================================ onestep
def seq_ce(p64, X, Y):
    """per-sequence CE (mean over the T positions), float64, chunks of 128 (a1late.py seq_losses)"""
    out = []
    with torch.no_grad():
        for i in range(0, X.shape[0], 128):
            z = ys.fwd(p64, X[i:i + 128])
            if MSE:        # yardstick_seq.loss_fn per sequence: 0.5 sum_O (z - y)^2, mean over the T positions
                out.append(0.5 * ((z - Y[i:i + 128].to(z.dtype)) ** 2).sum(-1).mean(-1))
                continue
            out.append(torch.nn.functional.cross_entropy(z.reshape(-1, ys.O), Y[i:i + 128].reshape(-1), reduction="none")
                       .reshape(-1, ys.T).mean(1))
    FL["score"] += FT * X.shape[0]
    return torch.cat(out)


def uGu_on(th64, X, u):
    """u^T G u on X for CE: (1/N) sum over positions of dz^T (diag p - p p^T) dz, dz = Psi u (bso.uGu, chunked, float64)"""
    tot, N = 0.0, X.shape[0] * ys.T
    for i in range(0, X.shape[0], 128):
        xc = X[i:i + 128]
        z, dz = jvp(lambda q: ys.fwd(q, xc), (th64,), (u,))
        if MSE:                                                  # H = I
            tot += float((dz ** 2).sum())
            continue
        pr = torch.softmax(z, -1)
        tot += float(((pr * dz ** 2).sum(-1) - (pr * dz).sum(-1) ** 2).sum())
    FL["fwdmode"] += 2 * FT * X.shape[0]
    return tot / N


def rho32_on(th64, u, X):
    """root-test estimate along u at order 32 on X, on the UNIT direction u/|u|, rescaled rho^(u) = rho^(u/|u|)/|u| (BEST_STEP
    Thm 3.1; contract L24; cam fix 2's overflow guard).  Per-order norms per chunk of 256 by rootR.norms (the installed module,
    so the RHOFIX change to it is inherited); chunks combined by a max-scaled 2-norm (no squaring of unscaled norms); the
    radius by rootR.radius_from_norms.  LOCAL CODE that still differs from bench/: this chunk combination and the call of
    series.taylor here (a1late_state.py rho32 and oh1.root_R carry their own).  Label: rootR's trailing-window envelope is not
    scale-equivariant, so the unit-direction estimate may differ from the unnormalised one by a few percent (RHOFIX note).
    Returns (rho^(u), |u|, largest per-order norm on the unit direction)."""
    un = normd(u)
    uu = {n: v / un for n, v in u.items()}
    per = []
    with torch.no_grad():
        for i in range(0, X.shape[0], 256):
            zs, _ = series.taylor(th64, uu, X[i:i + 256], 32)
            per.append(torch.cat([rootR.norms(z.to(F64).unsqueeze(0)) for z in zs]))
    Pn = torch.stack(per)                                            # (chunks, 33)
    sc = Pn.max(0).values.clamp_min(1e-300)
    nk = sc * ((Pn / sc) ** 2).sum(0).sqrt()
    FL["series"] += series_flops_rows(32, X.shape[0])
    rho_unit = rootR.radius_from_norms(nk)
    return rho_unit / un, un, float(nk.max())


def rlin_on(th64, u, X):
    """F21's r_lin: series.taylor order 1's max linearised source rate on X (stepgap.rate); an estimate, never R"""
    FL["series"] += series_flops_rows(1, X.shape[0])
    return sg.rate(th64, u, X)


def per_tensor_grams(th64, names, xD, Am, Axt, ARs, AEs=None):
    """Forward-mode products of the per-tensor vectors on D, and their CE Gauss-Newton Grams (1/N) J_a^T H J_b,
    H = diag p - p p^T per position.  Groups: 0 = G~+ m-, 1 = G~+ x~, 2.. = G~+ x^_b.  J for tensor i uses a tangent on
    tensor i only (Psi_i v_i), so G_ij blocks between tensors are kept.  Returns G0 (2nT x 2nT: m, x~), C (NB, nT, nT)
    = Gram(J_b, J_b), Y (NB, nT, nT) = Gram(J_b, J_m), X (NB, nT, nT) = Gram(Jbar, J_b), Cbar = Gram(Jbar, Jbar), with
    Jbar = mean_b J_b = Psi G~+ xbar (linearity).
    rev 2.5 (code_r25): with AEs (the NGRP tangents G~+ e_j, e_j = x_j - x) also GE (NGRP, NGRP, nT, nT) = Gram(E_j, E_l) and
    XE (NGRP, nT, nT) = Gram(J_x~, E_j) are returned, and (rev 2.8) ME (NGRP, nT, nT) = Gram(J_m-, E_j), J_m- the m- group
    (8 values); without AEs the call and its 5 returns are rev 2.2's exactly
    (the S5COMMON readout calls it that way; cam S-U: no file name here, so its install cannot move D4's USES)."""
    AEs = AEs or []
    nE = len(AEs)
    nT, K = len(names), 2 + len(ARs) + nE
    tang = {n: torch.stack([Am[n], Axt[n]] + [a[n] for a in ARs] + [a[n] for a in AEs]) for n in names}
    GE = torch.zeros(nE, nE, nT, nT, dtype=F64, device=DEV)
    XE = torch.zeros(nE, nT, nT, dtype=F64, device=DEV)
    ME = torch.zeros(nE, nT, nT, dtype=F64, device=DEV)
    G0 = torch.zeros(2 * nT, 2 * nT, dtype=F64, device=DEV)
    C = torch.zeros(NB, nT, nT, dtype=F64, device=DEV)
    Y = torch.zeros(NB, nT, nT, dtype=F64, device=DEV)
    X = torch.zeros(NB, nT, nT, dtype=F64, device=DEV)
    Cb = torch.zeros(nT, nT, dtype=F64, device=DEV)
    for i in range(0, xD.shape[0], ROWS):
        xc = xD[i:i + ROWS]
        if not MSE:
            with torch.no_grad():
                pr = torch.softmax(ys.fwd(th64, xc), -1)
        Js = []
        for n in names:
            f = (lambda nn: (lambda w: ys.fwd({**th64, nn: w}, xc)))(n)
            Js.append(vmap(lambda tt: jvp(f, (th64[n],), (tt,))[1])(tang[n]))       # (K, R, T, O)
        J = torch.stack(Js, 1)                                                          # (K, nT, R, T, O)
        del Js
        if MSE:                                                  # H = I (D4MSE Method 4)
            HJ = J
        else:
            HJ = pr * J
            HJ = HJ - pr * HJ.sum(-1, keepdim=True)
        L = J[0, 0].numel()
        J = J.reshape(K, nT, L)
        HJ = HJ.reshape(K, nT, L)
        base, Hb = J[:2].reshape(2 * nT, L), HJ[:2].reshape(2 * nT, L)
        G0 += base @ Hb.T
        if nE:
            Je, HJe = J[2 + NB:], HJ[2 + NB:]                                          # (nE, nT, L)
            GE += torch.einsum("jil,kml->jkim", Je, HJe)
            XE += torch.einsum("il,jml->jim", J[1], HJe)
            ME += torch.einsum("il,jml->jim", J[0], HJe)                               # rev 2.8: (G~+m-)_k . G_ki (G~+e_j)_i
            FL["gram"] += 2 * L * (nE * nE * nT * nT + 2 * nE * nT * nT)
            del Je, HJe
        Jb, HJb = J[2:2 + NB], HJ[2:2 + NB]
        C += torch.bmm(Jb, HJb.transpose(1, 2))
        Y += (Jb.reshape(NB * nT, L) @ Hb[:nT].T).reshape(NB, nT, nT)
        Jbar, HJbar = Jb.mean(0), HJb.mean(0)
        X += (Jbar @ HJb.reshape(NB * nT, L).T).reshape(nT, NB, nT).permute(1, 0, 2)
        Cb += Jbar @ HJbar.T
        FL["fwdmode"] += (nT + K * nT) * FT * xc.shape[0]
        FL["gram"] += 2 * L * ((2 * nT) ** 2 + 3 * NB * nT * nT + nT * nT)
        del J, HJ, base, Hb, Jb, HJb
    N = xD.shape[0] * ys.T
    if nE:
        return G0 / N, C / N, Y / N, X / N, Cb / N, GE / N, XE / N, ME / N
    return G0 / N, C / N, Y / N, X / N, Cb / N


def solve_gain(M, n):
    """g with M g = n (M PSD, nT x nT, solved on the CPU in float64); lstsq (gelsd, min-norm) if M is numerically singular;
    returns g (on DEV), cond, method"""
    Mc, nc = M.detach().cpu(), n.detach().cpu()
    ev = torch.linalg.eigvalsh(Mc)
    cond = float(ev.max() / ev.min()) if float(ev.min()) > 0 else float("inf")
    if cond < 1e13:
        return torch.linalg.solve(Mc, nc).to(DEV), cond, "solve"
    return torch.linalg.lstsq(Mc, nc.unsqueeze(1), driver="gelsd").solution.squeeze(1).to(DEV), cond, "lstsq"


def oh1v4_refs(paths):
    refs = {}
    for p_, want in paths.items():
        if not os.path.exists(p_):
            continue
        got = md5f(p_)
        if got != want:
            sys.exit("d4_onestep.py: %s md5 %s is not %s" % (p_, got, want))
        r = json.load(open(p_))["res"][0]
        gi = r["info"]["schema"]["gain"].index("g")
        refs[os.path.basename(p_)] = {s["k"]: {t: v[gi] for t, v in s.get("gain", {}).items()} for s in r["info"]["steps_log"]}
    return refs


class Stop(Exception):
    def __init__(self, code, msg):
        super().__init__(msg)
        self.code, self.msg = code, msg


# ---- theory/ESTIMATORS.md E12 (a) item 3, (b), (d), (e).  INLINE until the shared module (D3 code_r33 bench_measerr.py, the
#      future bench/measerr.py, audited once by the code auditor) exists; then replaced by an import of it.  Marked: E12-INLINE.
def e12_crossed(z):
    """E12-INLINE (b): z (B, F) per-unit values, unit = (batch b, scoring sequence s).  Mean; the two-term
    SE^2 = Var_b(batch means)/B + Var_s(sequence means)/F (sample variances, divisors B-1, F-1), conservative by exactly
    sigma_e^2/(B F) (exact identity, no model, C1); the MS_e-corrected SE^2 - MS_e/(B F) (unbiased) is a printed record."""
    z = z.to(F64).cpu()
    B, Fn = z.shape
    bm, sm = z.mean(1), z.mean(0)
    mu = float(z.mean())
    vb, vs = float(bm.var(unbiased=True)), float(sm.var(unbiased=True))
    se2 = vb / B + vs / Fn
    res = z - bm[:, None] - sm[None, :] + mu
    mse = float((res ** 2).sum()) / ((B - 1) * (Fn - 1))
    se2c = se2 - mse / (B * Fn)
    return {"mean": mu, "se": math.sqrt(se2), "se_batch_part": math.sqrt(vb / B), "se_seq_part": math.sqrt(vs / Fn),
            "ms_e": mse, "se_mse_corrected": math.sqrt(se2c) if se2c > 0 else None, "B": B, "F": Fn,
            "se_batch_only_record": float(bm.std(unbiased=True)) / math.sqrt(B)}


def e12_resolve(dn, floor=FLOOR):
    """E12-INLINE (d), as measerr.resolve (contract rev 2.7): resolved positive iff mean > 0, mean >= 2 SE and mean >= the floor;
    resolved negative iff mean < 0 and -mean >= 2 SE (no floor); else not resolved.  floor=0.0 gives the verdict without floor."""
    if dn["mean"] > 0 and dn["mean"] >= RULE_K * dn["se"] and dn["mean"] >= floor:
        return "resolved"
    if dn["mean"] < 0 and -dn["mean"] >= RULE_K * dn["se"]:
        return "resolved negative"
    return "not resolved"


NPD_SIDE = "indeterminate (M with P^_c not positive definite)"     # code_r26 M2: counts for no side; a per-tensor tr P^_c < 0 never sets it


FLOOR_SIDE = ("indeterminate (A2's decrease floor-sensitive: the verdicts with and without the 1e-4 [placeholder] floor "
              "differ)")                                                          # rev 2.7: counts for no side


def state_reading(res, side, res_nofloor=None):
    """the per-state outcome the rule reports: a non-PD M state reads NPD_SIDE whatever A2's resolvability (code_r26 M2); a
    state whose verdicts with and without the floor differ reads FLOOR_SIDE (rev 2.7)"""
    if side == NPD_SIDE:
        return NPD_SIDE
    if res_nofloor is not None and res_nofloor != res:
        return FLOOR_SIDE
    return side if res == "resolved" else ("A2's decrease resolved negative (own outcome; not counted)"
                                           if res == "resolved negative" else "indeterminate (A2's decrease not resolved)")


def satterthwaite(zp, vjk):
    """tm5 G7 (record only): Satterthwaite dof of SE_c^2 = Var_b/B (B-1 dof) + Var_s/F (F-1 dof) + Var_jk (NGRP-1 dof)"""
    parts = ((zp["se_batch_part"] ** 2, zp["B"] - 1), (zp["se_seq_part"] ** 2, zp["F"] - 1), (vjk, NGRP - 1))
    den = sum(v * v / d for v, d in parts if d > 0)
    tot = sum(v for v, _ in parts)
    return tot * tot / den if den > 0 else None


def e12_side(z):
    """E12-INLINE (a) 1, (e): '5W ahead' if mean >= 2 SE, 'not ahead' if mean <= -2 SE, else 'indeterminate'"""
    if z["mean"] >= RULE_K * z["se"]:
        return "5W ahead"
    if z["mean"] <= -RULE_K * z["se"]:
        return "not ahead"
    return "indeterminate"


def sefmt(v):
    return "n/a" if v is None else "%.3g" % v


def thresholds(st, hits):
    """contract RUN PLAN 3: INVESTIGATE markers; in a smoke they are printed and do not stop (unless YD4FORCE=1)"""
    if not hits:
        return
    msg = "; ".join(hits)
    if SMOKE and not FORCE:
        log("THRESHOLD (smoke, would stop a full run): k=%d %s" % (st, msg))
        return
    raise Stop(2, "INVESTIGATE: k=%d %s" % (st, msg))


def a3_gain(M, n):
    """A3's per-tensor target in the units of c M g = n (divide by the scale afterwards): the YD4A3 variant"""
    M, n = M.to(DEV), n.to(DEV)
    if A3V == "coupled":
        return solve_gain(M, n)[0]
    if A3V == "decoupled":
        return n / torch.diagonal(M)
    return torch.full_like(n, float(n.sum() / M.sum()))


def noise_test(k, ee, trP_raw, trC, n_raw, ncorr):
    """rev 2.5 TEST (tm5 D4_theory.md L305; knowledge K-D1, W11): the noise norm n^(m) = sqrt(tr Cov) of ONE size-m mean,
    separately per size from the spread of the means of that size: m = 1 group (8 means, 7 dof), 2 groups (4 pair-means, 3 dof),
    4 groups (2 half-means, 1 dof); C^_m = (1/(r-1)) sum_r d_r d_r^T with d_r the replicate mean minus x (their mean); effective
    dof (r-1) (tr C^_m)^2 / tr(C^_m^2) (km3 W11; from the 8 group means' Gram, all tensors).  Ratio to the 1/sqrt(m) line through
    the 1-group value; > 30% off prints 'NOISE SCALING OFF (dof n)', a record only (at 3 or 1 dof it can fire on noise).  The
    full |D| has no replicate inside D (not estimated).  Also the unweighted share tr C^/tr(x~x~^T) and A3's numerator share
    tr(Pi G~+ C^)/tr(Pi G~+ x~x~^T)."""
    E_ = ee.sum(-1)                                                   # (8, 8): e_j . e_l over all tensors
    gs = ND // NGRP
    out, base = {"sizes": []}, None
    for q in (1, 2, 4):
        r = NGRP // q
        A = torch.zeros(r, NGRP, dtype=F64)
        for i in range(r):
            A[i, i * q:(i + 1) * q] = 1.0 / q
        Dm = A @ E_ @ A.T
        trm = float(torch.trace(Dm)) / (r - 1)
        trm2 = float((Dm ** 2).sum()) / (r - 1) ** 2
        nh = math.sqrt(max(trm, 0.0))
        eff = (r - 1) * trm * trm / trm2 if trm2 > 0 else None
        if base is None:
            base = nh
        ratio = nh / (base * math.sqrt(1.0 / q)) if base > 0 else None
        off = ratio is not None and q > 1 and abs(ratio - 1.0) > NOISE_OFF
        out["sizes"].append({"rows": gs * q, "replicates": r, "dof": r - 1, "eff_dof": eff, "n_hat": nh,
                             "n_hat_over_xt": nh / math.sqrt(float(trP_raw.sum())), "ratio_to_line": ratio, "off": bool(off)})
    out["full"] = "|D| = %d: not estimated (no replicate inside D)" % ND
    out["share_unweighted"] = float(trC.sum() / trP_raw.sum())
    out["share_A3_numerator"] = float(ncorr.sum() / n_raw.sum()) if float(n_raw.sum()) != 0 else None
    for s_ in out["sizes"]:
        log("k=%d: TEST noise of a %d-row mean: n^ %.4g (%.4g |x~|) from %d means, %d dof (effective %s); ratio to the 1/sqrt(m) "
            "line through %d rows %s%s" % (k, s_["rows"], s_["n_hat"], s_["n_hat_over_xt"], s_["replicates"], s_["dof"],
                                          fmt(s_["eff_dof"]), gs, fmt(s_["ratio_to_line"]),
                                          ("; NOISE SCALING OFF (dof %d)" % s_["dof"]) if s_["off"] else ""))
    log("k=%d: TEST %s; shares: unweighted tr C^/tr(x~x~^T) %.4g, A3 numerator tr(Pi G~+ C^)/tr(Pi G~+ x~x~^T) %s (records)"
        % (k, out["full"], out["share_unweighted"], fmt(out["share_A3_numerator"])))
    return out


def h_term(Av, Pim, GmA, cst):
    """rev 2.8 (theory/THEORY.md Theorem 4.13(1)): h[v]_i = (G~+v)_i . (Pi m-)_i - c* sum_k (G~+v)_i^T G_ik (G~+m-)_k, per tensor
    i.  Av = G~+v (dict), Pim = Pi m- (dict), GmA (nT, nT) with GmA[k, i] = (G~+m-)_k^T G_ki (G~+v)_i (a Gram block on D)."""
    return torch.tensor([float((Av[n] * Pim[n]).sum()) for n in Pim], dtype=F64) - cst * GmA.detach().cpu().sum(0)


def jackknife(k, names, cst, M, nv, h_full, h_e, QP_raw, QS, n_raw, trP_raw, trS, ee, eAe, xte, pAe, eAx, GE, XE, gI, g1):
    """rev 2.8 (theory S-D4; THEORY.md Theorem 4.13(1)): D(g) = c* g^T (n + h) - 1/2 c*^2 g^T M g and b = c* (n + h) wherever
    the text below says c* g^T n / c* n; h_full = h[x~] (nT,) is held at its full-data value in D(-j); h_e (8, nT) = h[e_j] is
    used only by the record with h(-j) = h - h_e[j]/7.  The gains are unchanged.  Earlier text:
    rev 2.5 Method 3 (theory S-D3; code_r26 M1, D4_theory.md 5845f70 decision 1): the delete-one 8-group jackknife of
    Delta = D_A3 - D_A2, the COUPLED Phi_1 decrease difference at fixed c*, D(g) = c* g^T n - 1/2 c*^2 g^T M g, M's cross-tensor
    blocks kept (MEMORY_GAIN §10.2(c), §10.3(b); A3's coupled target is its stationary point) with n, M with P^_c, full data
    (the same M for both arms, W-D4).  The per-tensor sum sum_i [b_i g_i - 1/2 a_i g_i^2], b = c* n, a = c*^2 diag M (§10.2(c)'s
    block-diagonal truncation) is jackknifed and printed as a record only.  For each j the arm's own target is recomputed from the other 7 groups: x(-j) = x - e_j/7,
    deviations e_l + e_j/7 (l != j), C^(-j) with 1/(7*6); A2 g*_I(-j) = trP^_c(-j)/(trP^_c(-j) + tr Sigma^); A3 from
    n(-j) = (Pi x~ - e_j/7).(G~+ x~ - G~+ e_j/7) - tr(Pi G~+ C^(-j)) and M(-j) = Q_P(-j) - Q_C(-j) + Q_Sigma (Pi e = e; Grams by
    linearity of J in the tangent).  Sigma^ (batch, full) and c* fixed.  bias_jk = 7 (mean_j Delta(-j) - Delta),
    Var_jk = (7/8) sum_j (Delta(-j) - mean)^2 [first order in SD; Phi_1 truncation; law-free].  Records: the per-tensor-summed
    Delta (cross-tensor blocks dropped), SD_jk and SD_prop of each arm's gains, kappa_g and the moment form 2/7 + kappa_g/8."""
    nT, J = len(names), NGRP
    w, NN1, NN = 1.0 / (J - 1), (J - 1) * (J - 2), J * (J - 1)
    Mc, nc = M.detach().cpu(), nv.detach().cpu()
    hh, he = h_full.detach().cpu().to(F64), h_e.detach().cpu().to(F64)
    lin_ = nc + hh                                                                   # rev 2.8: the linear term of D_X
    a, b = cst * cst * torch.diagonal(Mc), cst * lin_
    Dsum = lambda g: float((b * g - 0.5 * a * g * g).sum())                         # noqa: E731
    Dlin = lambda g, l_: float(cst * (g @ l_) - 0.5 * cst * cst * (g @ Mc @ g))      # noqa: E731
    Dcoup = lambda g: Dlin(g, lin_)                                                  # noqa: E731
    g2, g3 = gI.detach().cpu().to(F64), g1.detach().cpu() / cst
    g2j, g3j = [], []
    for j in range(J):
        oth = [l_ for l_ in range(J) if l_ != j]
        trPj = trP_raw - 2 * w * xte[j] + w * w * ee[j, j]
        trCj = sum(ee[l_, l_] + 2 * w * ee[l_, j] + w * w * ee[j, j] for l_ in oth) / NN1
        Pc = trPj - trCj
        g2j.append(Pc / (Pc + trS))
        nj = n_raw - w * (pAe[j] + eAx[j]) + w * w * eAe[j, j] \
            - sum(eAe[l_, l_] + w * (eAe[l_, j] + eAe[j, l_]) + w * w * eAe[j, j] for l_ in oth) / NN1
        QPj = QP_raw - w * (XE[j] + XE[j].T) + w * w * GE[j, j]
        QCj = sum(GE[l_, l_] + w * (GE[l_, j] + GE[j, l_]) + w * w * GE[j, j] for l_ in oth) / NN1
        g3j.append(a3_gain(QPj - QCj + QS, nj).detach().cpu() / cst)
    G2, G3 = torch.stack(g2j), torch.stack(g3j)                                      # (8, nT)

    def jk(vals, full):
        v = torch.tensor(vals, dtype=F64)
        mj = float(v.mean())
        return {"full": full, "loo": vals, "bias": (J - 1) * (mj - full), "var": (J - 1) / J * float(((v - mj) ** 2).sum())}
    Ds = jk([Dsum(G3[j]) - Dsum(G2[j]) for j in range(J)], Dsum(g3) - Dsum(g2))
    Dc = jk([Dcoup(G3[j]) - Dcoup(G2[j]) for j in range(J)], Dcoup(g3) - Dcoup(g2))
    # rev 2.8 records, not read by the rule: h recomputed leave-one-out (theory S-D4's text), and no h (code_r26's form)
    Dh = jk([Dlin(G3[j], lin_ - w * he[j]) - Dlin(G2[j], lin_ - w * he[j]) for j in range(J)], Dcoup(g3) - Dcoup(g2))
    Dn0 = jk([Dlin(G3[j], nc) - Dlin(G2[j], nc) for j in range(J)], Dlin(g3, nc) - Dlin(g2, nc))
    sdjk = {X_: ((J - 1) / J * ((GG - GG.mean(0)) ** 2).sum(0)).sqrt() for X_, GG in (("A2", G2), ("A3", G3))}
    # first-order propagation through C^ along the 8 group deviations (records)
    trPc = trP_raw - (torch.diagonal(ee, dim1=0, dim2=1).sum(-1) / NN)
    inf2 = torch.stack([2 * xte[l_] * trS / (trPc + trS) ** 2 for l_ in range(J)])  # (8, nT) dg*_I along e_l
    h = 1e-4
    inf3 = []
    for l_ in range(J):
        dn = (eAx[l_] + pAe[l_]).to(DEV)
        dM = (XE[l_] + XE[l_].T).to(DEV)
        gp, gm = a3_gain(M + h * dM, nv + h * dn), a3_gain(M - h * dM, nv - h * dn)
        inf3.append(((gp - gm) / (2 * h)).detach().cpu() / cst)
    inf3 = torch.stack(inf3)

    def prop(I_):
        m2, m4 = (I_ ** 2).mean(0), (I_ ** 4).mean(0)
        kap = torch.where(m2 > 0, m4 / m2.clamp_min(1e-300) ** 2 - 3.0, torch.zeros_like(m2))
        return ((I_ ** 2).sum(0) / NN).sqrt(), kap
    sp2, k2 = prop(inf2)
    sp3, k3 = prop(inf3)
    gdag = torch.where(a > 0, b / a.clamp_min(1e-300), torch.full_like(a, float("nan")))   # undefined where a <= 0 (record)
    bad = [nm_ for nm_, v_ in (("Delta", Dc["full"]), ("bias_jk", Dc["bias"]), ("Var_jk", Dc["var"])) if not finite(v_)]   # M1
    if not torch.isfinite(hh).all():
        bad.append("h")
    if bad or not (torch.isfinite(G2).all() and torch.isfinite(G3).all()):
        raise Stop(3, "NONFINITE 1: k=%d jackknife %s (a leave-one-out target is not finite; code or arithmetic, CHARTER L390)"
                   % (k, bad or "gains"))
    out = {"a": a.tolist(), "b": b.tolist(), "g_dagger": gdag.tolist(), "n": nc.tolist(), "h": hh.tolist(), "h_e": he.tolist(),
           "sum_n": float(nc.sum()), "sum_h": float(hh.sum()),
           "Delta_hloo_record": Dh, "Delta_noh_record": Dn0,
           "D_noh_record": {"A2": Dlin(g2, nc), "A3": Dlin(g3, nc)},
           "A2": {"g": g2.tolist(), "g_loo": G2.tolist(), "sd_jk": sdjk["A2"].tolist(), "sd_prop": sp2.tolist(),
                  "kappa_g": k2.tolist(), "D": Dcoup(g2), "D_pertensor_record": Dsum(g2)},
           "A3": {"g": g3.tolist(), "g_loo": G3.tolist(), "sd_jk": sdjk["A3"].tolist(), "sd_prop": sp3.tolist(),
                  "kappa_g": k3.tolist(), "D": Dcoup(g3), "D_pertensor_record": Dsum(g3)},
           "Delta": Dc, "Delta_form": "coupled: c* g^T (n + h) - 1/2 c*^2 g^T M g, cross-tensor blocks kept (code_r26 M1; "
                                      "h: rev 2.8, held at full data in D_X(-j))",
           "Delta_pertensor_record": Ds, "sd_jk_Delta": math.sqrt(max(Dc["var"], 0.0)),
           "label": "[first order in SD; Phi_1 truncation; law-free delete-one jackknife over 8 groups of D]"}
    log("k=%d: Phi_1 per tensor at c* %s (a the same for both arms, W-D4; b = c* (n + h), a = c*^2 M_ii, with P^_c) "
        "[block-diagonal record; the rule reads the coupled form]:" % (k, fmt(cst)))
    for i, n in enumerate(names):
        print("  %-6s a %s b %s g+ %s | A2 g^ %s LOO [%s] SD_jk %s SD_prop %s kappa_g %s (2/7+k/8 %s) | A3 g^ %s "
              "LOO [%s] SD_jk %s SD_prop %s kappa_g %s (2/7+k/8 %s)"           # cam S-R: records through num()
              % (n, num(a[i]), num(b[i]), num(gdag[i]), num(g2[i]), " ".join(num(v) for v in G2[:, i]),
                 num(sdjk["A2"][i]), num(sp2[i]), num(k2[i]), num(2 / 7 + float(k2[i]) / 8), num(g3[i]),
                 " ".join(num(v) for v in G3[:, i]), num(sdjk["A3"][i]), num(sp3[i]), num(k3[i]),
                 num(2 / 7 + float(k3[i]) / 8)), flush=True)
    log("k=%d: JACKKNIFE (coupled form, the rule's; M1) D_A2 %.6g D_A3 %.6g Delta = D_A3 - D_A2 %.6g; Delta(-j) [%s]; bias_jk %.4g; "
        "SD_jk(Delta) %.4g %s; per-tensor-summed record (cross-tensor blocks dropped, not read by the rule): Delta %s "
        "bias_jk %s SD_jk %s"
        % (k, out["A2"]["D"], out["A3"]["D"], Dc["full"], " ".join("%.4g" % v for v in Dc["loo"]), Dc["bias"],
           out["sd_jk_Delta"], out["label"], num(Ds["full"]), num(Ds["bias"]),
           num(math.sqrt(Ds["var"]) if Ds["var"] >= 0 else float("nan"))))
    log("k=%d: h (THEORY.md Theorem 4.13(1); linear term of D_X is n + h) per tensor n_i | h_i: %s ; sum n_i %.6g sum h_i %.6g"
        % (k, ", ".join("%s %s | %s" % (n_, num(nc[i]), num(hh[i])) for i, n_ in enumerate(names)), out["sum_n"], out["sum_h"]))
    for tag_, rec_, d2_, d3_ in (("the rule's (n + h, h held)", Dc, Dcoup(g2), Dcoup(g3)),
                                 ("record: h(-j) = h - h[e_j]/7", Dh, Dcoup(g2), Dcoup(g3)),
                                 ("record: without h", Dn0, Dlin(g2, nc), Dlin(g3, nc))):
        log("k=%d: D_X with and without h, %s: D_A2 %.6g D_A3 %.6g Delta %.6g bias_jk %.4g SD_jk(Delta) %s"
            % (k, tag_, d2_, d3_, rec_["full"], rec_["bias"], num(math.sqrt(rec_["var"]) if rec_["var"] >= 0 else float("nan"))))
    return out


def h_split(k, cst, M, jk, mev):
    """D4MSE Method 9 (THEORY.md Theorem 4.13(1),(3), Proposition 4.14): at the full-data gains, Delta = g3 - g_I, the two terms of
    D_A3 - D_A2: the weighting term 1/2 c*^2 Delta^T M Delta (= D_A3 - D_A2 without h for the coupled A3 gain) and the h term
    c* Delta^T h (= with h minus without).  'h decides' iff |h term| >= weighting term, read only with M positive definite."""
    T_ = lambda v: torch.tensor(v, dtype=F64)  # noqa: E731
    d = T_(jk["A3"]["g"]) - T_(jk["A2"]["g"])
    wt = float(0.5 * cst * cst * (d @ M.detach().cpu() @ d))
    ht = float(cst * (d @ T_(jk["h"])))
    with_h, without = jk["Delta"]["full"], jk["Delta_noh_record"]["full"]
    scale = max(abs(with_h), abs(without), abs(wt), abs(ht), 1e-300)
    out = {"weighting_term": wt, "h_term": ht, "D_diff_with_h": with_h, "D_diff_without_h": without,
           "identity_rel_weighting": abs(without - wt) / scale, "identity_rel_h": abs((with_h - without) - ht) / scale,
           "abs_h_over_weighting": abs(ht) / wt if wt > 0 else None,
           "h_decides": bool(abs(ht) >= wt) if mev > 0 else None,
           "sum_h_over_sum_n": jk["sum_h"] / jk["sum_n"] if jk["sum_n"] != 0 else None}
    log("k=%d: TERMS of D_A3 - D_A2 at the full-data gains (Delta = g3 - g_I): weighting 1/2 c*^2 Delta^T M Delta %.6g (D_A3 - D_A2 "
        "without h %.6g); h term c* Delta^T h %.6g (with minus without %.6g); with h %.6g; |h term| / weighting %s; h decides: %s; "
        "Sigma h / Sigma n %s (record)"
        % (k, wt, without, ht, with_h - without, with_h,
           "undefined" if out["abs_h_over_weighting"] is None else num(out["abs_h_over_weighting"]),
           "n/a (M not positive definite)" if out["h_decides"] is None else ("yes" if out["h_decides"] else "no"),
           "undefined" if out["sum_h_over_sum_n"] is None else "%.2f" % out["sum_h_over_sum_n"]))
    return out


def one_state(k, S, sets, refs, R):
    names = S["names"]
    xD, yD = sets["D"]
    xA, yA = sets["A"]
    th = {n: S["theta"][n].to(DEV) for n in names}
    th64 = to64(th)
    st = {n: S["state"][n] for n in names}
    ts = {st[n]["step"] for n in names}
    if len(ts) != 1:
        raise Stop(1, "k=%d: SOAP step counts differ across tensors %s" % (k, ts))
    t = ts.pop() + 1
    c = S["lr_call"] * math.sqrt(1 - 0.95 ** t) / (1 - 0.9 ** t)
    Q64 = {n: [q.to(DEV).to(F64) if len(q) else [] for q in st[n]["Q"]] for n in names}
    den = {n: st[n]["exp_avg_sq"].to(DEV).to(F64).sqrt() + 1e-8 for n in names}

    def Aop(v):
        return {n: sg.soap_back(soap_rot(v[n], Q64[n]) / den[n], Q64[n]) for n in names}
    m = {n: sg.soap_back(st[n]["exp_avg"].to(DEV).to(F64), Q64[n]) for n in names}
    rec = {"k": k, "c": c, "c_contract": C_CONTRACT.get(k), "soap_t": t, "lr_call": S["lr_call"]}
    # predictable G~ against SOAP's own call (v with the current reading): A0 on the training batch's gradient
    gB = to64({n: S["gB"][n].to(DEV) for n in names})
    dS = {n: (S["theta_next"][n].to(DEV) - th[n]).to(F64) for n in names}
    dpred = {n: -c * v for n, v in Aop(lin(1 - G_SOAP, m, G_SOAP, gB)).items()}
    rec["A0_trainbatch_vs_dSOAP_rel"] = normd(lin(1.0, dpred, -1.0, dS)) / normd(dS)
    # ---- x on D: rev 2.5 Method 1, 8 disjoint groups (index order); x = mean_j x_j (= rev 2.2's x); x~, G~+ x~, G~+ m-
    h = xD.shape[0] // 2
    gs = xD.shape[0] // NGRP
    xg = [sg.big_grad(th64, xD[j * gs:(j + 1) * gs], yD[j * gs:(j + 1) * gs]) for j in range(NGRP)]
    FL["grad"] += 3 * FT * xD.shape[0]
    x = {n: sum(xj[n] for xj in xg) / NGRP for n in names}
    x1 = {n: sum(xj[n] for xj in xg[:NGRP // 2]) / (NGRP // 2) for n in names}         # rows [0, h): the rev 2.2 half
    x2 = {n: sum(xj[n] for xj in xg[NGRP // 2:]) / (NGRP // 2) for n in names}
    eg = [lin(1.0, xj, -1.0, x) for xj in xg]                                          # e_j = x_j - x
    xt = lin(1.0, x, -1.0, m)
    nxt = normd(xt)
    rec["x_half_err_rel_xt"] = normd(lin(1.0, x1, -1.0, x2)) / 2 / nxt                 # a record since rev 2.4/2.5 (no stop)
    xgf = os.path.join(OUTDIR[0], "x_groups_k%d.pt" % k)                             # saved before any stop of this state
    torch.save({"k": k, "names": names, "rows_each": gs, "set": "D (seed %d), index order" % SEED_D,
                "x_groups": {n: torch.stack([xj[n].detach().cpu() for xj in xg]) for n in names}}, xgf)
    rec["x_groups_file"] = {"path": xgf, "md5": md5f(xgf), "groups": NGRP, "rows_each": gs,
                            "note": "only the x group means are saved; a, b, G~, Pi are not, so z'_c is recomputed only by a GPU "
                                    "rerun (km3 W13)"}
    rec["norms"] = {"x": normd(x), "m": normd(m), "xt": nxt, "cos_m_x": dotd(m, x) / (normd(m) * normd(x))}
    Axt, Am = Aop(xt), Aop(m)
    g1v, g2v = sg.Gv(th64, xD[:h], Axt), sg.Gv(th64, xD[h:], Axt)
    FL["gprod"] += 3 * FT * xD.shape[0]
    rec["G_half_err_rel"] = normd(lin(1.0, g1v, -1.0, g2v)) / 2 / normd(lin(0.5, g1v, 0.5, g2v))
    # ---- least squares on G_D: Pi x~ and G+ x
    like = th64
    Gop = lambda v: flat(sg.Gv(th64, xD, unflat(v, like, names)), names)  # noqa: E731
    fxt, fx = flat(xt, names), flat(x, names)
    ut, hist_t, it_t = minres(Gop, fxt, LSIT)
    Gut = Gop(ut)
    rt = fxt - Gut
    ux, hist_x, it_x = minres(Gop, fx, LSIT)
    rx = fx - Gop(ux)
    ne_t = float(Gop(rt).norm() / Gop(fxt).norm())
    FL["gprod"] += 3 * FT * xD.shape[0] * (it_t + it_x + 4)
    Pxt = fxt - rt
    rec["solve"] = {"iters": [it_t, it_x], "minres_resid_est_xt": hist_t, "minres_resid_est_x": hist_x,
                    "range_resid_xt": float(rt.norm() / fxt.norm()), "normal_eq_resid_xt": ne_t,
                    "resid_x": float(rx.norm() / fx.norm()), "x_dot_Gplus_x": float(fx @ ux)}
    phi_gn = -0.5 * float(fx @ ux)
    log("k=%d: c %.6g (%sSOAP t %d, lr of call %d %.6g); |x| %.4g |m-| %.4g |x~| %.4g cos(m-, x) %.4f; x half-split "
        "%.4f |x~| (record; no stop since rev 2.4); x from %d groups of %d (saved %s, md5 %s); G half-split %.4f (stop > %g); "
        "A0 on the training batch vs SOAP's own step rel %.3g (predictable v^ vs v with the reading)"
        % (k, c, "" if MSE else "contract %s; " % fmt(C_CONTRACT.get(k)), t, k + 1, S["lr_call"], rec["norms"]["x"], rec["norms"]["m"], nxt,
           rec["norms"]["cos_m_x"], rec["x_half_err_rel_xt"], NGRP, gs, os.path.basename(xgf), rec["x_groups_file"]["md5"],
           rec["G_half_err_rel"], TH["G_half"], rec["A0_trainbatch_vs_dSOAP_rel"]))
    log("k=%d: MINRES on G_D (%d rows): x~ solve %d its, recursion residual %s; range residual |(I-Pi)x~|/|x~| %.4g; normal-eq "
        "residual |G r|/|G x~| %.4g (stop > %g); x solve %d its, |r_x|/|x| %.4g (stop > %g; bounds |(I-Pi)x|/|x|); "
        "Phi_1(d_GN) = -x.G+x/2 = %.6g" % (k, xD.shape[0], it_t, {i_: "%.3g" % v for i_, v in hist_t.items()},
                                           rec["solve"]["range_resid_xt"], ne_t, TH["normal_eq"], it_x,
                                           rec["solve"]["resid_x"], TH["x_range"], phi_gn))
    hits = []
    if rec["G_half_err_rel"] > (0 if FORCE else TH["G_half"]):          # smoke YD4FORCE=1: forces this stop (negative test)
        hits.append("G half-split error %.4g > %g" % (rec["G_half_err_rel"], TH["G_half"]))
    if ne_t > TH["normal_eq"]:
        hits.append("normal-equation residual %.4g > %g" % (ne_t, TH["normal_eq"]))
    if rec["solve"]["resid_x"] > TH["x_range"]:
        hits.append("|(I-Pi)x|/|x| (solve residual) %.4g > %g" % (rec["solve"]["resid_x"], TH["x_range"]))
    rec["threshold_hits"] = hits
    R["partial"][str(k)] = rec
    if hits and k in NOSTOP:
        rec["threshold_flag_no_stop"] = "; ".join(hits)
        R["flags"].append("k=%d threshold flagged, no stop: %s" % (k, "; ".join(hits)))
        log("THRESHOLD FLAG (outside the rule; not a stop, D4MSE Method 5): k=%d %s" % (k, "; ".join(hits)))
    else:
        thresholds(k, hits)
    # ---- readings on 64 batches of 32 at fixed theta_k
    Rs = [sg.grad_on(th64, *sets["B"][b]) for b in range(NB)]
    FL["grad"] += 3 * FT * BSZ * NB
    ARs = [Aop(r_) for r_ in Rs]
    xbar = {n: sum(r_[n] for r_ in Rs) / NB for n in names}
    # ---- rev 2.5 Method 2: C^ = (1/(8*7)) sum_j e_j e_j^T; per-tensor traces of the group deviations (only weighted traces enter)
    AEs = [Aop(e_) for e_ in eg]                                                       # G~+ e_j
    Pxt_d = unflat(Pxt, like, names)                                                   # Pi x~ (MINRES)
    tp = lambda a, b: torch.tensor([float((a[n] * b[n]).sum()) for n in names], dtype=F64)  # noqa: E731  per-tensor dot
    ee = torch.stack([torch.stack([tp(eg[j], eg[l]) for l in range(NGRP)]) for j in range(NGRP)])     # (8, 8, nT) e_j.e_l
    eAe = torch.stack([torch.stack([tp(eg[j], AEs[l]) for l in range(NGRP)]) for j in range(NGRP)])   # e_j . G~+ e_l
    xte = torch.stack([tp(xt, eg[j]) for j in range(NGRP)])                            # (8, nT) x~ . e_j
    pAe = torch.stack([tp(Pxt_d, AEs[j]) for j in range(NGRP)])                        # (Pi x~) . G~+ e_j
    eAx = torch.stack([tp(eg[j], Axt) for j in range(NGRP)])                           # e_j . G~+ x~  (= (Pi e_j) . G~+ x~)
    NN = NGRP * (NGRP - 1)
    trC = torch.diagonal(ee, dim1=0, dim2=1).sum(-1) / NN                              # (nT,) tr C^ per tensor
    ncorr = torch.diagonal(eAe, dim1=0, dim2=1).sum(-1) / NN                          # tr(Pi G~+ C^) per tensor (Pi e_j = e_j)
    trP_raw = torch.tensor([float((xt[n] ** 2).sum()) for n in names], dtype=F64)
    trP = trP_raw - trC                                                                # tr P^_c (rev 2.5: every target)
    sq = torch.tensor([[float((r_[n] ** 2).sum()) for n in names] for r_ in Rs], dtype=F64)      # (NB, nT)
    xb2 = torch.tensor([float((xbar[n] ** 2).sum()) for n in names], dtype=F64)
    trS_full = (sq.sum(0) - NB * xb2) / (NB - 1)
    xbr = torch.tensor([[float(((NB * xbar[n] - r_[n]) ** 2).sum()) / (NB - 1) ** 2 for n in names] for r_ in Rs], dtype=F64)
    trS_loo = (sq.sum(0)[None, :] - sq - (NB - 1) * xbr) / (NB - 2)                                 # (NB, nT)
    gI_full = trP / (trP + trS_full)
    gI_loo = trP[None, :] / (trP[None, :] + trS_loo)
    gI_unc = trP_raw / (trP_raw + trS_full)                                            # rev 2.2's (uncorrected) target: a record
    gIh = []                                                                           # half-split spread of g*_I (uncorrected; record)
    for xh in (x1, x2):
        tP = torch.tensor([float(((xh[n] - m[n]) ** 2).sum()) for n in names], dtype=F64)
        gIh.append(tP / (tP + trS_full))
    gI_err = (gIh[0] - gIh[1]).abs() / 2
    # ---- per-tensor Grams on D
    G0, C, Y, X, Cb, GE, XE, ME = per_tensor_grams(th64, names, xD, Am, Axt, ARs, AEs=AEs)
    nT = len(names)
    Gmm, Gmx, QP_raw = G0[:nT, :nT], G0[:nT, nT:], G0[nT:, nT:]
    QC = sum(GE[j, j] for j in range(NGRP)) / NN                                       # tr(G~+ G G~+ C^) blocks
    QP = QP_raw - QC                                                                   # P^_c in M (rev 2.5 Method 2)
    Csum = C.sum(0)
    QS_full = (Csum - NB * Cb) / (NB - 1)
    QS_loo = []
    for b in range(NB):
        cbm = (NB ** 2 * Cb - NB * (X[b] + X[b].T) + C[b]) / (NB - 1) ** 2
        QS_loo.append((Csum - C[b] - (NB - 1) * cbm) / (NB - 2))
    n_raw = tp(Pxt_d, Axt)                                                             # (Pi x~)_i . (G~+ x~)_i, rev 2.2's n
    nvec = (n_raw - ncorr).to(DEV)                                                     # n with P^_c (rev 2.5 Method 2)
    M_full = QP + QS_full
    g1_unc, _, _ = solve_gain(QP_raw + QS_full, n_raw.to(DEV))                         # rev 2.2's coupled target: a record
    g1_full, cond_full, how_full = solve_gain(M_full, nvec)
    g1_dec = nvec / torch.diagonal(M_full)
    g1_one = float(nvec.sum() / M_full.sum())
    # ---- rev 2.8 (theory S-D4): h_i and h[e_j]_i, with Pi m- = x - Pi x~ (Lemma 4.11; Pi x~ by MINRES); cst is c*
    xd_m = torch.tensor([float((x[n] * Am[n]).sum()) for n in names], dtype=F64, device=DEV)
    xd_b = torch.tensor([[float((x[n] * a_[n]).sum()) for n in names] for a_ in ARs], dtype=F64, device=DEV)
    # expected Phi_1 excess (§10.3(b), per-tensor gains, cross-tensor blocks kept; oracle P^, full Sigma^)
    Pm = (fx - rx) - Pxt                                            # Pi m- = Pi x - Pi x~
    Am_f = flat(Am, names)
    trBP = float(Pxt @ ut)                                          # x~^T G+ x~ = (Pi x~).u_t
    mGm = float(Pm @ (ux - ut))                                     # m-^T G+ m- = (Pi m-).(G+ x - u_t)
    AmPm = float(Am_f @ Pm)
    sGmm = float(Gmm.sum())

    def exp_excess(gv, s):
        """§10.3(b)'s expected Phi_1 excess over d_GN, ARM-DEPENDENT PART (exact differences between arms): the constant
        1/2 (m-^T G+ m- + x~^T G+ x~) is dropped; it depends on G's near-null eigenvalues (a Krylov estimate, printed once)"""
        gv = gv.to(DEV)
        return 0.5 * (s * s * sGmm - 2 * s * AmPm) + 0.5 * (s * s * float(gv @ M_full @ gv) - 2 * s * float(gv @ nvec))
    # ---- c*: O4's eta* for the batch-mean A2 direction, read on set D (x and G_D are D's; independent of the scoring set A, as
    #      E12's setting requires; contract rev 2.2 CHANGES 1c); capped at 0.999 rho^_32 (guard); cam fix 2 (NaN / <= 0 stop)
    u = {n: -sum(Am[n] + float(gI_loo[b, i]) * (ARs[b][n] - Am[n]) for b in range(NB)) / NB for i, n in enumerate(names)}
    uGu = uGu_on(th64, xD, u)
    eta = -dotd(x, u) / uGu if uGu > 0 else float("nan")
    rho, un, nkmax = rho32_on(th64, u, xD[:NRHO])
    if FORCENAN:
        rho = float("nan")
    if math.isnan(rho) or rho <= 0:
        R["partial"][str(k)]["cstar_stop"] = {"rho32": rho, "u_norm": un, "max_order_norm_unit": nkmax, "eta_star": eta}
        raise Stop(2, "INVESTIGATE: k=%d rho^_32 = %r (c*'s cap undefined); |u| %.4g, largest per-order norm on the unit "
                      "direction %.4g%s" % (k, rho, un, nkmax, " (forced by YD4FORCENANRHO, smoke)" if FORCENAN else ""))
    top = GUARD * rho
    capset = finite(eta) and eta > top
    cst = min(eta, top) if finite(eta) else eta
    rl_c = rlin_on(th64, {n: cst * v for n, v in u.items()}, xD[:NRHO]) if finite(cst) else float("nan")
    rec["cstar"] = {"set": "D", "eta_star": eta, "uGu_D": uGu, "rho32_D256": rho, "u_norm": un, "max_order_norm_unit": nkmax,
                    "cap": top, "cap_set": bool(capset), "cap_label": CAPLAB if capset else (
                        "no cap (rho^ unbounded; edge not estimated: left R or unclassified)"      # cam r22 S3
                        if math.isinf(rho) else "not cap-set"), "cstar": cst,
                    "cstar_over_c": cst / c if finite(cst) else None, "r_lin_cstar_u": rl_c,
                    "inside_r_lin_estimate": bool(finite(rl_c) and rl_c < 1)}
    log("k=%d: c* = %s (O4 eta* %s on D, u^T G_D u %.4g; rho^_32 on 256 rows of D, unit direction rescaled, %s (|u| %.4g, "
        "largest per-order norm %.4g), cap 0.999 rho^ %s; %s); c*/c %s; r_lin(c* u) %s (%s the r_lin estimate) [oracle; "
        "truncation: first order, §10.3(c); R dropped]"
        % (k, fmt(cst), fmt(eta), uGu, fmt(rho), un, nkmax, fmt(top), rec["cstar"]["cap_label"],
           fmt(rec["cstar"]["cstar_over_c"]), fmt(rl_c), "inside" if rec["cstar"]["inside_r_lin_estimate"] else "not shown inside"))
    if not (uGu > 0):
        raise Stop(2, "INVESTIGATE: k=%d u^T G_D u = %.4g <= 0 (H3 fails; O4's eta* undefined)" % (k, uGu))
    if not (finite(eta) and eta > 0):
        raise Stop(2, "INVESTIGATE: k=%d eta* = %s is not a positive finite scale" % (k, eta))
    # ---- targets per tensor
    g_c, g_cs = g1_full / c, g1_full / cst
    rec["targets"] = {"names": names, "gI_full": gI_full.tolist(), "gI_halfsplit_err": gI_err.tolist(),
                      "gI_loo_mean": gI_loo.mean(0).tolist(), "trP": trP.tolist(), "trSigma_full": trS_full.tolist(),
                      "g5W_c_coupled": g_c.tolist(), "g5W_cstar_coupled": g_cs.tolist(), "g5W_c_decoupled": (g1_dec / c).tolist(),
                      "g5W_cstar_decoupled": (g1_dec / cst).tolist(), "g5W_c_oneblock": g1_one / c,
                      "g5W_cstar_oneblock": g1_one / cst, "gI_oneblock": float(trP.sum() / (trP.sum() + trS_full.sum())),
                      "M_cond": cond_full, "M_solve": how_full, "n": nvec.tolist()}
    ratio = (g_cs.cpu() / gI_full)
    w_ = trP + trS_full
    rec["targets"]["ratio_cstar_coupled_over_gI"] = ratio.tolist()
    rec["targets"]["ratio_trS_weighted_mean"] = float((w_ * ratio).sum() / w_.sum())
    rec["targets"]["ratio_oneblock"] = (g1_one / cst) / rec["targets"]["gI_oneblock"]
    rec["targets"]["ratio_in_0.5_1.5"] = {"oneblock": bool(0.5 <= rec["targets"]["ratio_oneblock"] <= 1.5),
                                          "trS_weighted": bool(0.5 <= rec["targets"]["ratio_trS_weighted_mean"] <= 1.5),
                                          "per_tensor_count": int(((ratio >= 0.5) & (ratio <= 1.5)).sum()), "tensors": nT}
    mism, ohl = [], []
    lines = []
    for i, n in enumerate(names):
        e_ = float(gI_err[i])
        tag = []
        if not MSE and not (F5_RANGE[0] - e_ <= float(gI_full[i]) <= F5_RANGE[1] + e_):
            tag.append("MISMATCH F5")
        ov = [v.get(k + 1, {}).get(n) for v in refs.values()]
        ov = [v for v in ov if v is not None]
        if ov:
            ohl.append((n, min(ov), max(ov)))
            if not (min(ov) - e_ <= float(gI_full[i]) <= max(ov) + e_):
                tag.append("MISMATCH OH1v4")
        mism += [(n, t_) for t_ in tag]
        ohs = "" if MSE else "OH1v4 ppool g at call %d %s | " % (k + 1, ("%.4f-%.4f" % (min(ov), max(ov))) if ov else "absent")
        lines.append("  %-6s g*_I %.4f (half-split err %.4f; LOO mean %.4f) | %s5W at c: coupled %.4g "
                     "decoupled %.4g | at c*: coupled %.4g decoupled %.4g | ratio c*/I %.4g | uncorrected (x~x~^T, rev 2.2; "
                     "record): g*_I %.4f, 5W coupled at c* %.4g | tr C^/|x~_i|^2 %.4g %s"
                     % (n, float(gI_full[i]), e_, float(gI_loo[:, i].mean()), ohs, float(g_c[i]), float(g1_dec[i] / c),
                        float(g_cs[i]), float(g1_dec[i] / cst), float(ratio[i]), float(gI_unc[i]), float(g1_unc[i]) / cst,
                        float(trC[i] / trP_raw[i]) if float(trP_raw[i]) > 0 else 0.0, " ".join(tag)))
    rec["targets"]["mismatch"] = mism
    mev = float(torch.linalg.eigvalsh(M_full.detach().cpu()).min())
    f5s = "" if MSE else ", F5 range %.3f-%.3f (CE, rate 0.02, stand-in)" % F5_RANGE
    log("k=%d: per tensor g*_I (Theorem 5) and g*_{G~,s} (§10.3(b)-(c)), both with P^_c (rev 2.5)%s: M %s (%s; smallest eigenvalue "
        "%.4g, tr Q_C %.4g, tr Q_Sigma %.4g; M with P^_c need not be PSD)"
        % (k, f5s, ("cond %s" % fmt(cond_full)) if mev > 0 else "not positive definite", how_full, mev,
           float(torch.trace(QC)), float(torch.trace(QS_full))))
    for ln_ in lines:
        print(ln_, flush=True)
    log("k=%d: one-block g*_I %.4f, 5W at c %.4g, at c* %.4g; ratio c*/I one-block %.4g, trS-weighted mean of per-tensor %.4g; "
        "in [0.5, 1.5] (%s): one-block %s, trS-weighted %s, per tensor %d/%d%s" % (k, rec["targets"]["gI_oneblock"], g1_one / c, g1_one / cst,
                                                         rec["targets"]["ratio_oneblock"], rec["targets"]["ratio_trS_weighted_mean"],
                                                         "record" if MSE else "proposer's and theory admin's prediction",
                                                         *(("yes" if rec["targets"]["ratio_in_0.5_1.5"][kk] else "no")
                                                           for kk in ("oneblock", "trS_weighted")),
                                                         rec["targets"]["ratio_in_0.5_1.5"]["per_tensor_count"], nT,
                                                         "" if MSE else "; mismatches beyond the half-split error: %d" % len(mism)))
    rec["targets"].update({"trP_raw": trP_raw.tolist(), "trC": trC.tolist(), "n_raw": n_raw.tolist(), "n_corr": ncorr.tolist(),
                           "gI_uncorrected": gI_unc.tolist(), "g5W_cstar_coupled_uncorrected": (g1_unc.cpu() / cst).tolist(),
                           "M_min_eigenvalue": mev, "tr_QC": float(torch.trace(QC)), "tr_QSigma": float(torch.trace(QS_full)),
                           "M": M_full.detach().cpu().tolist()})
    Pim = unflat(fx - Pxt, like, names)                                                # Pi m- (rev 2.8, contract L20)
    h_full = h_term(Axt, Pim, Gmx, cst)                                                # h = h[x~]  (Gmx[k, i]: m- row, x~ col)
    h_e = torch.stack([h_term(AEs[j], Pim, ME[j], cst) for j in range(NGRP)])          # (8, nT) h[e_j]
    # ---- rev 2.5 TEST (per-size noise) and Method 3 (jackknife of D_A3 - D_A2); records and the rule's correction
    rec["noise"] = noise_test(k, ee, trP_raw, trC, n_raw, ncorr)
    rec["jk"] = jackknife(k, names, cst, M_full, nvec, h_full, h_e, QP_raw, QS_full, n_raw, trP_raw, trS_full, ee, eAe, xte, pAe,
                          eAx, GE, XE,
                          gI_full, {"coupled": g1_full, "decoupled": g1_dec, "oneblock": torch.full((nT,), g1_one, dtype=F64,
                                                                                                    device=DEV)}[A3V])
    if MSE:
        rec["h_terms"] = h_split(k, cst, M_full, rec["jk"], rec["targets"]["M_min_eigenvalue"])
    # ---- arms per batch
    L0s = seq_ce(th64, xA, yA)
    L0 = float(L0s.mean())
    arms = {"A0": [], "A1": [], "A2": [], "A3": []}
    perseq = torch.empty(4, NB, xA.shape[0], dtype=F64)              # per-sequence losses on A, arm x batch x sequence
    nonfin = []
    g3s = []
    for b in range(NB):
        Mb = QP + QS_loo[b]
        if A3V == "coupled":
            g3, _, _ = solve_gain(Mb, nvec)
        elif A3V == "decoupled":
            g3 = nvec / torch.diagonal(Mb)
        else:
            g3 = torch.full((nT,), float(nvec.sum() / Mb.sum()), dtype=F64, device=DEV)
        g3 = g3 / cst
        g3s.append(g3)
        gl = gI_loo[b].to(DEV)
        for a_, (gv, s) in (("A0", (torch.full((nT,), G_SOAP, dtype=F64, device=DEV), c)), ("A1", (gl, c)), ("A2", (gl, cst)),
                            ("A3", (g3, cst))):
            one_g = 1 - gv
            xd = -s * (float(one_g @ xd_m) + float(gv @ xd_b[b]))
            dGd = s * s * (float(one_g @ Gmm @ one_g) + 2 * float(gv @ Y[b] @ one_g) + float(gv @ C[b] @ gv))
            phi = xd + 0.5 * dGd
            d = {n: -s * ((1 - float(gv[i])) * Am[n] + float(gv[i]) * ARs[b][n]) for i, n in enumerate(names)}
            rl = rlin_on(th64, d, sets["B"][b][0])
            Ls = seq_ce({n: th64[n] + d[n] for n in names}, xA, yA)
            perseq[int(a_[1]), b] = Ls.to(F64).cpu()
            dec = L0 - float(Ls.mean())
            r_ = {"b": b, "dec": dec, "phi1": phi, "phi1_excess_krylov": phi - phi_gn, "dGd": dGd, "r_lin": rl, "g": gv.tolist()}
            if DENSE and b == 0:      # smoke: Phi_1 of the explicit step by a direct G-product, against the Gram formula
                pd_ = dotd(x, d) + 0.5 * dotd(d, sg.Gv(th64, xD, d))
                r_["phi1_direct_rel"] = abs(pd_ - phi) / max(abs(pd_), 1e-300)
            for kk_, vv_ in r_.items():
                if kk_ != "g" and not finite(vv_):
                    nonfin.append("%s b=%d %s=%r (r_lin %s)" % (a_, b, kk_, vv_, rl))
            arms[a_].append(r_)
        if nonfin:
            R["partial"][str(k)]["arms_so_far"] = arms
            raise Stop(3, "NONFINITE %d: k=%d %s ; class (E10 item 5, CHARTER L387/L390): left R or unclassified (R known only "
                          "by estimate) unless shown inside, then a software or arithmetic fault" % (len(nonfin), k, nonfin[:4]))
    # ---- summaries
    sm = {}
    for a_, rs in arms.items():
        dv = torch.tensor([r_["dec"] for r_ in rs], dtype=F64)
        pv = torch.tensor([r_["phi1"] for r_ in rs], dtype=F64)
        sm[a_] = {"dec_mean": float(dv.mean()), "dec_se": float(dv.std(unbiased=True)) / math.sqrt(NB),
                  "phi1_mean": float(pv.mean()), "phi1_excess_mean_krylov": float(pv.mean()) - phi_gn,
                  "H3_violations": sum(1 for r_ in rs if not r_["dGd"] > 0),
                  "inside_r_lin_estimate": sum(1 for r_ in rs if r_["r_lin"] < 1), "r_lin_max": max(r_["r_lin"] for r_ in rs)}
    g3full = {"coupled": g1_full.cpu(), "decoupled": g1_dec.cpu(), "oneblock": torch.full((nT,), g1_one, dtype=F64)}[A3V] / cst
    gfull = {"A0": (torch.full((nT,), G_SOAP, dtype=F64), c), "A1": (gI_full, c), "A2": (gI_full, cst), "A3": (g3full, cst)}
    for a_, (gv, s) in gfull.items():
        sm[a_]["exp_excess"] = exp_excess(gv.to(F64), s)
    d32 = (gI_full.to(DEV) - g1_full / cst)
    sm["pred_A2_minus_A3coupled_excess"] = 0.5 * cst * cst * float(d32 @ M_full @ d32)
    sm["pred_A2_minus_A3_excess"] = sm["A2"]["exp_excess"] - sm["A3"]["exp_excess"]
    sm["phi1_check_A3_le_A2"] = (sm["A3"]["exp_excess"] <= sm["A2"]["exp_excess"] + 1e-9 * max(1.0, abs(sm["A2"]["exp_excess"]))
                                 if A3V == "coupled" else None)
    pair = {}
    for nm_, (a_, b_) in (("weighting_A3_minus_A2", ("A3", "A2")), ("scale_A2_minus_A1", ("A2", "A1")),
                          ("memory_A1_minus_A0", ("A1", "A0"))):
        dd = torch.tensor([ra["dec"] - rb["dec"] for ra, rb in zip(arms[a_], arms[b_])], dtype=F64)
        ref = sm[b_]["dec_mean"]
        pair[nm_] = {"mean": float(dd.mean()), "se": float(dd.std(unbiased=True)) / math.sqrt(NB),
                     "rel_to_" + b_: float(dd.mean()) / ref if ref != 0 else None}
    if DUMP:        # D4.u2 Method 1: the arrays of Phi_b(g) as the arm loop above used them; nothing above is recomputed
        cpu = lambda t_: t_.detach().to("cpu", F64).clone()  # noqa: E731
        gpath = os.path.join(OUTDIR[0], "gain_k%d.pt" % k)
        # D4.m1.u1 Method 1: per-tensor inner products of arrays formed above (no new product with J or G)
        h_c = h_term(Axt, Pim, Gmx, c)                                              # h at SOAP's scale c (h_full is at c*)
        xAxt = torch.tensor([float((x[n] * Axt[n]).sum()) for n in names], dtype=F64)
        e_b = torch.tensor([[float(((r_[n] - m[n]) ** 2).sum()) for n in names] for r_ in Rs], dtype=F64)
        u_b = torch.tensor([[float(((r_[n] - m[n]) * (a_[n] - Am[n])).sum()) for n in names] for r_, a_ in zip(Rs, ARs)],
                           dtype=F64)
        torch.save({"k": k, "names": names, "c": float(c), "cstar": float(cst), "g_A0": G_SOAP,
                    "Gmx": cpu(Gmx), "h_c": cpu(h_c), "n_raw": cpu(n_raw), "n_corr": cpu(ncorr), "trP_raw": cpu(trP_raw),
                    "trP": cpu(trP), "trSigma_full": cpu(trS_full), "trSigma_loo": cpu(trS_loo), "xAxt": cpu(xAxt),
                    "e_b": cpu(e_b), "u_b": cpu(u_b), "range_resid_xt": float(rec["solve"]["range_resid_xt"]),
                    "resid_x": float(rec["solve"]["resid_x"]),
                    "xd_m": cpu(xd_m), "xd_b": cpu(xd_b), "Gmm": cpu(Gmm), "Y": cpu(Y), "C": cpu(C),
                    "gI_loo": cpu(gI_loo), "gI_oneblock": float(rec["targets"]["gI_oneblock"]),
                    "phi1_b": {a_: torch.tensor([r_["phi1"] for r_ in arms[a_]], dtype=F64) for a_ in ("A0", "A1")},
                    "phi1_mean": {a_: sm[a_]["phi1_mean"] for a_ in ("A0", "A1")}}, gpath)
        rec["gain_dump"] = {"path": gpath, "md5": md5f(gpath)}
        log("k=%d: gain arrays saved to %s md5 %s (D4.u2)" % (k, gpath, rec["gain_dump"]["md5"]))
    # ---- E12 tests on the per-unit contrasts (b, s): every test the decision reads (contract rev 2.2 Decision)
    L0c = L0s.to(F64).cpu()[None, :]
    LA0, LA1, LA2, LA3 = perseq[0], perseq[1], perseq[2], perseq[3]
    e12 = {"Dn": e12_crossed(L0c - LA2),                                       # A2's decrease, per unit
           "zprime": e12_crossed((LA2 - LA3) - RULE_FRAC * (L0c - LA2)),       # z' (contract L7)
           "weighting_A3_minus_A2": e12_crossed(LA2 - LA3),                    # reported effects, same SE (contract L8)
           "scale_A2_minus_A1": e12_crossed(LA1 - LA2),
           "memory_A1_minus_A0": e12_crossed(LA0 - LA1)}
    e12["resolvability"] = e12_resolve(e12["Dn"])
    e12["resolvability_without_floor"] = e12_resolve(e12["Dn"], 0.0)                  # rev 2.7
    e12["floor_sensitive"] = e12["resolvability"] != e12["resolvability_without_floor"]
    # rev 2.5 Decision: z'_c = z' - bias_jk(Delta), SE_c^2 = SE(z')^2 + Var_jk(Delta) (z' on A, the groups on D: no covariance)
    jkD = rec["jk"]["Delta"]
    vjk = jkD["var"] + (1e6 * e12["zprime"]["se"] ** 2 if FORCEXN else 0.0)      # smoke YD4FORCEXNOISE only
    zc = {"mean": e12["zprime"]["mean"] - jkD["bias"], "se": math.sqrt(e12["zprime"]["se"] ** 2 + vjk),
          "se_zprime": e12["zprime"]["se"], "bias_jk": jkD["bias"], "sd_jk_Delta": math.sqrt(vjk),
          "forced_xnoise_smoke": FORCEXN}
    zc["xnoise_dominated"] = bool(zc["sd_jk_Delta"] > zc["se_zprime"])
    zc["satterthwaite_dof_record"] = satterthwaite(e12["zprime"], vjk)        # tm5 G7: printed beside the t_7 record, never used
    zc["side_at_2"] = e12_side(zc)
    zc["side_at_t7_record"] = e12_side({"mean": zc["mean"], "se": zc["se"] * T7 / RULE_K})     # tm5 W-D7: printed, never used
    e12["zprime_c"] = zc
    e12["side"] = zc["side_at_2"] if e12["resolvability"] == "resolved" else None
    mev_ = rec["targets"]["M_min_eigenvalue"]
    e12["M_not_pd"] = not (mev_ > 0)                                             # code_r26 M2 (D4_theory.md 5845f70 decision 2)
    if e12["M_not_pd"]:
        e12["side_before_npd_record"] = e12["side"]
        e12["side"] = NPD_SIDE
        inv_ = ("INVESTIGATE k=%d: M with P^_c not positive definite (min eig %.4g, tr Q_C %.4g, tr Q_Sigma %.4g); state "
                "indeterminate" % (k, mev_, float(torch.trace(QC)), float(torch.trace(QS_full))))
        print(inv_, flush=True)                                                  # column 0; no exit: the other states still run
        rec["investigate"] = inv_
    log("k=%d: z' mean %.6g SE(z') %.3g (E12 crossed; its across-batch part conditional on the LOO Sigma^ and c* estimates, tm5 "
        "W7); bias_jk(D_A3 - D_A2, coupled) %.4g, SD_jk %.4g -> z'_c %.6g, SE_c %.3g (Satterthwaite dof %s, record) -> %s at "
        "2 SE_c%s"
        % (k, e12["zprime"]["mean"], zc["se_zprime"], zc["bias_jk"], zc["sd_jk_Delta"], zc["mean"], zc["se"],
           num(zc["satterthwaite_dof_record"]) if zc["satterthwaite_dof_record"] is not None else "undefined", zc["side_at_2"],
           ("; XNOISE-DOMINATED (SD_jk(Delta) > SE(z')): at t_7 = %.2f SE_c it reads %s (record, tm5 W-D7; toy rate about "
            "0.07 at 2 SE_c)" % (T7, zc["side_at_t7_record"])) if zc["xnoise_dominated"] else ""))
    capl = " [" + CAPLAB + "]" if capset else ""
    for nm_ in ("weighting_A3_minus_A2", "scale_A2_minus_A1", "memory_A1_minus_A0"):
        pair[nm_]["e12"] = e12[nm_]
        pair[nm_]["cap_set_steps"] = bool(capset and nm_ != "memory_A1_minus_A0")
    if MSE:        # D4MSE prediction P6: sign of Phi_1's difference with h against the real-loss contrast (a record)
        same = (rec["jk"]["Delta"]["full"] > 0) == (pair["weighting_A3_minus_A2"]["mean"] > 0)
        rec["h_terms"]["sign_with_h_matches_real"] = bool(same)
        log("k=%d: sign of D_A3 - D_A2 with h (%.6g) and of the real-loss contrast A3 - A2 (%.6g): %s (record)"
            % (k, rec["jk"]["Delta"]["full"], pair["weighting_A3_minus_A2"]["mean"], "same" if same else "opposite"))
    rec["_perseq"] = {"perseq": perseq, "L0s": L0s.to(F64).cpu()}
    phi_rank = sm["A3"]["exp_excess"] < sm["A2"]["exp_excess"]
    real_rank = pair["weighting_A3_minus_A2"]["mean"] > 0
    sm["phi1_rank_matches_real_A3_vs_A2"] = (phi_rank == real_rank)
    rec.update({"L0_A": L0, "phi1_dGN": phi_gn, "arms": arms, "summary": sm, "paired": pair, "e12": e12,
                "A3_variant": A3V, "g3_loo_mean": torch.stack(g3s).mean(0).tolist(),
                "exp_excess_terms": {"trBP_krylov": trBP, "mGm_krylov": mGm, "AmPm": AmPm, "sGmm": sGmm,
                                     "dropped_constant_krylov": 0.5 * (trBP + mGm)}})
    log("k=%d: real-loss one-step decrease on A (1024 seqs; L_A(theta) %.6g), paired over %d batches; Phi_1 on D:" % (k, L0, NB))
    for a_ in ("A0", "A1", "A2", "A3"):
        s_ = sm[a_]
        print("  %s %-24s dec %.6g (SE %.2g) | Phi_1 change, batch mean %.6g | §10.3(b) expected excess, arm-dependent part "
              "%.6g | (H3) d^T G d <= 0: %d | inside the r_lin estimate %d/%d (max r_lin %.3g)"
              % (a_, {"A0": "g=0.1 at c", "A1": "g*_I at c", "A2": "g*_I at c*", "A3": "g*_{G~,c*} at c* (%s)" % A3V}[a_],
                 s_["dec_mean"], s_["dec_se"], s_["phi1_mean"], s_["exp_excess"], s_["H3_violations"],
                 s_["inside_r_lin_estimate"], NB, s_["r_lin_max"]) + (capl if a_ in ("A2", "A3") else ""), flush=True)
    for nm_, v in pair.items():
        rk = [kk for kk in v if kk.startswith("rel_to_")][0]
        ee = v["e12"]
        print("  %-22s %.6g (E12 crossed SE %.3g = batch part %.3g (+) sequence part %.3g, MS_e-corrected %s; batch-only "
              "paired SE %.2g, record; across-batch part conditional on the LOO Sigma^ and c*; relative to %s %s)%s" % (nm_, ee["mean"], ee["se"], ee["se_batch_part"], ee["se_seq_part"],
                                                               sefmt(ee["se_mse_corrected"]), v["se"], rk[7:], fmt(v[rk]),
                                                               capl if v["cap_set_steps"] else ""), flush=True)
    log("k=%d: Phi_1 check (exact, §10.3(b) given the oracle quantities; coupled A3 only) expected excess A3 <= A2 at c*: %s "
        "(predicted A2 - A3 %.4g; 1/2 c*^2 (g*_I - g*)^T M (g*_I - g*) for the coupled target %.4g); Phi_1 ranking of A2 vs A3 "
        "matches the real loss: %s; Phi_1(d_GN) = -x.G+x/2 by MINRES(%d) %.6g and the dropped constant 1/2 (m-G+m- + x~G+x~) %.4g "
        "are Krylov estimates (near-null eigenvalues), not used in any comparison; steps not shown inside the r_lin estimate "
        "are 'left R or unclassified'"
        % (k, ({True: "yes (the form without h, of which the coupled gain is the minimiser)", False: "NO", None: "not applicable (%s)" % A3V}[sm["phi1_check_A3_le_A2"]]
               if rec["targets"]["M_min_eigenvalue"] > 0 else "not applicable (M with P^_c not positive definite: the coupled "
               "target is not a minimiser; record only)"), sm["pred_A2_minus_A3_excess"],
           sm["pred_A2_minus_A3coupled_excess"], "yes" if sm["phi1_rank_matches_real_A3_vs_A2"] else "no", LSIT, phi_gn,
           0.5 * (trBP + mGm)))
    if sm["phi1_check_A3_le_A2"] is False and rec["targets"]["M_min_eigenvalue"] > 0:
        raise Stop(2, "INVESTIGATE: k=%d the exact Phi_1 check A3 <= A2 is not met (a code fault)" % k)
    if DENSE:
        pdr = max(arms[a_][0]["phi1_direct_rel"] for a_ in arms)
        log("PHI1 DIRECT CHECK (smoke): Phi_1 of the explicit steps (b = 0, four arms) by a direct G-product vs the Gram formula: "
            "max rel diff %.3g" % pdr)
        rec["phi1_direct_rel_max"] = pdr
        rec["dense_check"] = dense_check(th64, names, xD, xt, x, m, Pxt, ut, ux, Am, Axt, ARs, QP_raw, QS_full, QS_loo[0], Gmm,
                                         Y[0], C[0], n_raw.to(DEV), eg=eg, AEs=AEs, QC=QC, ncorr=ncorr, GE=GE, XE=XE,
                                         hv=(h_full, h_e, cst),
                                         jk=(ee, eAe, xte, pAe, eAx, trP_raw, trS_full, QS_full, cst, rec["jk"]))
    if M1:          # D4.m1 (contract Method 1-7): new arms from the arrays above; nothing above is recomputed or changed
        import d4_m1
        rec["m1"] = d4_m1.one_state({
            "k": k, "names": names, "NB": NB, "c": float(c), "cst": float(cst), "G_SOAP": G_SOAP, "smoke": SMOKE, "dense": DENSE,
            "Gmm": Gmm, "Gmx": Gmx, "Y": Y, "C": C, "QP": QP, "QS_full": QS_full, "QS_loo": QS_loo, "xd_m": xd_m, "xd_b": xd_b,
            "nvec": nvec, "ncorr": ncorr, "h_full": h_full, "gI_full": gI_full, "gI_loo": gI_loo, "g3s": g3s, "g1_full": g1_full,
            "x_dot_Axt": torch.tensor([float((x[n] * Axt[n]).sum()) for n in names], dtype=F64),
            "rx_dot_Axt": tp(unflat(rx, like, names), Axt),     # r_x = fx - G u_x, the x solve's residual (a record)
            "x": x, "Am": Am, "Axt": Axt, "ARs": ARs, "AEs": AEs, "th64": th64, "sets": sets, "arms": arms, "perseq": perseq,
            "L0s": L0s, "solve": solve_gain, "rlin": rlin_on, "seq_ce": seq_ce, "e12": e12_crossed, "dotd": dotd,
            "Gv": lambda v: sg.Gv(th64, xD, v), "md5f": md5f, "log": log, "Stop": Stop, "outdir": OUTDIR[0]})
    return rec


def dense_check(th64, names, xD, xt, x, m, Pxt, ut, ux, Am, Axt, ARs, QP, QS_full, QS0, Gmm, Y0, C0, nvec, eg=None, AEs=None,
                QC=None, ncorr=None, GE=None, XE=None, hv=None, jk=None):
    """SMOKE ONLY (tiny model): the dense G_D, its pseudo-inverse (eigh, tolerance eps * P * max |lambda|) and every quantity
    the run computes from MINRES and the per-tensor Grams, recomputed densely.  Returns the max relative differences."""
    like = th64
    fx, fxt, fm = flat(x, names), flat(xt, names), flat(m, names)
    P = fx.numel()
    Gd = torch.stack([flat(sg.Gv(th64, xD, unflat(e, like, names)), names) for e in torch.eye(P, dtype=F64, device=DEV)], 1)
    Gd = 0.5 * (Gd + Gd.T)
    lam, V = torch.linalg.eigh(Gd)
    tol = torch.finfo(F64).eps * P * float(lam.abs().max())
    inv = torch.where(lam > tol, 1.0 / lam, torch.zeros_like(lam))
    Gp = V @ torch.diag(inv) @ V.T
    Pi = V @ torch.diag((lam > tol).to(F64)) @ V.T
    rel = lambda a, b: float((a - b).norm() / max(float(b.norm()), 1e-300))  # noqa: E731
    sizes = [like[n].numel() for n in names]
    off = [0]
    for s_ in sizes:
        off.append(off[-1] + s_)

    def blk(vd):           # (nT, P): row i = vd restricted to tensor i
        v = flat(vd, names)
        B_ = torch.zeros(len(names), P, dtype=F64, device=DEV)
        for i in range(len(names)):
            B_[i, off[i]:off[i + 1]] = v[off[i]:off[i + 1]]
        return B_
    Bx = blk(Axt)
    QPd = Bx @ Gd @ Bx.T
    xbar_loo = {n: sum(r_[n] for r_ in ARs[1:]) / (NB - 1) for n in names}
    Q0 = sum((lambda Bv: Bv @ Gd @ Bv.T)(blk({n: a_[n] - xbar_loo[n] for n in names})) for a_ in ARs[1:]) / (NB - 2)
    xbar = {n: sum(r_[n] for r_ in ARs) / NB for n in names}
    Qf = sum((lambda Bv: Bv @ Gd @ Bv.T)(blk({n: a_[n] - xbar[n] for n in names})) for a_ in ARs) / (NB - 1)
    Bm, Bb = blk(Am), blk(ARs[0])
    nd = torch.tensor([float((Pi @ fxt)[off[i]:off[i + 1]] @ flat(Axt, names)[off[i]:off[i + 1]]) for i in range(len(names))],
                      dtype=F64, device=DEV)
    out = {"Pi_xt": rel(Pxt, Pi @ fxt), "x_in_range": float(((torch.eye(P, dtype=F64, device=DEV) - Pi) @ fx).norm() / fx.norm()),
           "Gplus_x": rel(ux, Gp @ fx), "xt_Gplus_xt": abs(float(Pxt @ ut) - float(fxt @ Gp @ fxt)) / abs(float(fxt @ Gp @ fxt)),
           "m_Gplus_m": abs(float((Gd @ ux - Pxt) @ (ux - ut)) - float(fm @ Gp @ fm)) / abs(float(fm @ Gp @ fm)),
           "QP": rel(QP, QPd), "QSigma_full": rel(QS_full, Qf), "QSigma_loo_b0": rel(QS0, Q0), "Gmm": rel(Gmm, Bm @ Gd @ Bm.T),
           "Y_b0": rel(Y0, Bb @ Gd @ Bm.T), "C_b0": rel(C0, Bb @ Gd @ Bb.T), "n": rel(nvec, nd), "P": P,
           "rank": int((lam > tol).sum())}
    exact = ("QP", "QSigma_full", "QSigma_loo_b0", "Gmm", "Y_b0", "C_b0")
    if eg is not None:                                       # rev 2.5 (code_r25): the noise correction and the jackknife, densely
        fe = [flat(e_, names) for e_ in eg]
        out["Pi_e_max"] = max(float(((torch.eye(P, dtype=F64, device=DEV) - Pi) @ f_).norm() / max(float(f_.norm()), 1e-300))
                              for f_ in fe)
        NN, w = NGRP * (NGRP - 1), 1.0 / (NGRP - 1)
        QCd = sum((lambda Bv: Bv @ Gd @ Bv.T)(blk(a_)) for a_ in AEs) / NN
        out["QC"] = rel(QC, QCd)
        ncd = torch.tensor([sum(float((Pi @ f_)[off[i]:off[i + 1]] @ flat(a_, names)[off[i]:off[i + 1]]) for f_, a_ in zip(fe, AEs))
                            / NN for i in range(len(names))], dtype=F64)
        out["n_corr"] = rel(ncorr, ncd)
        ee, eAe, xte, pAe, eAx, trP_raw, trS, QSf, cst, rj = jk
        # leave group 0 out, directly: x~(-0) = x~ - e_0/7, deviations d_l = e_l + e_0/7 (l != 0), C^(-0) with 1/(7*6)
        xt0 = {n: xt[n] - w * eg[0][n] for n in names}
        Axt0 = {n: Axt[n] - w * AEs[0][n] for n in names}
        ds = [{n: eg[l_][n] + w * eg[0][n] for n in names} for l_ in range(1, NGRP)]
        Ads = [{n: AEs[l_][n] + w * AEs[0][n] for n in names} for l_ in range(1, NGRP)]
        N1 = (NGRP - 1) * (NGRP - 2)
        Pxt0 = Pxt - w * (Pi @ fe[0])       # the run's MINRES Pi x~ (so this checks the leave-one-out algebra) and the dense Pi e_0
        fA0 = flat(Axt0, names)
        n0 = torch.tensor([float(Pxt0[off[i]:off[i + 1]] @ fA0[off[i]:off[i + 1]])
                           - sum(float((Pi @ flat(d_, names))[off[i]:off[i + 1]] @ flat(a_, names)[off[i]:off[i + 1]])
                                 for d_, a_ in zip(ds, Ads)) / N1 for i in range(len(names))], dtype=F64)
        QP0 = (lambda Bv: Bv @ Gd @ Bv.T)(blk(Axt0))
        QC0 = sum((lambda Bv: Bv @ Gd @ Bv.T)(blk(a_)) for a_ in Ads) / N1
        g30 = a3_gain(QP0 - QC0 + QSf, n0).cpu() / cst
        trP0 = torch.tensor([float((xt0[n] ** 2).sum()) for n in names], dtype=F64)
        trC0 = torch.tensor([sum(float((d_[n] ** 2).sum()) for d_ in ds) / N1 for n in names], dtype=F64)
        g20 = (trP0 - trC0) / (trP0 - trC0 + trS)
        out["jk_A2_g_loo0"] = rel(torch.tensor(rj["A2"]["g_loo"][0], dtype=F64), g20)
        out["jk_A3_g_loo0"] = rel(torch.tensor(rj["A3"]["g_loo"][0], dtype=F64), g30)
        # code_r26 M1 (smoke): the COUPLED D_X and its jackknife over all 8 groups, recomputed independently with the dense
        # G, Pi and the group tangents (the run's MINRES Pi x~ only): n, M, both arms' gains, D(-j), bias_jk, Var_jk
        def dense_targets(xt_, Axt_, Pxt_, dev_, Adev_, nrm):
            fA_ = flat(Axt_, names)
            n_ = torch.tensor([float(Pxt_[off[i]:off[i + 1]] @ fA_[off[i]:off[i + 1]])
                               - sum(float((Pi @ flat(d_, names))[off[i]:off[i + 1]] @ flat(a_, names)[off[i]:off[i + 1]])
                                     for d_, a_ in zip(dev_, Adev_)) / nrm for i in range(len(names))], dtype=F64)
            M_ = (lambda Bv: Bv @ Gd @ Bv.T)(blk(Axt_)) - sum((lambda Bv: Bv @ Gd @ Bv.T)(blk(a_)) for a_ in Adev_) / nrm + QSf
            tP_ = torch.tensor([float((xt_[n] ** 2).sum()) for n in names], dtype=F64)
            tC_ = torch.tensor([sum(float((d_[n] ** 2).sum()) for d_ in dev_) / nrm for n in names], dtype=F64)
            return n_, M_.cpu(), (tP_ - tC_) / (tP_ - tC_ + trS), a3_gain(M_, n_).cpu() / cst
        nF, MF, g2F, g3F = dense_targets(xt, Axt, Pxt, eg, AEs, NN)
        # rev 2.8: h with the dense G (same Pi m- = x - Pi x~ as the run: algebra of the Gram blocks), with the dense Pi m-
        # (independent of MINRES), and r = n_raw + h against the direct derivative (G~+x~)_i . (x + G d0)_i, d0 = -c* G~+ m-
        h_run, he_run, _ = hv
        fAm = flat(Am, names)
        seg = lambda u, v: torch.tensor([float(u[off[i]:off[i + 1]] @ v[off[i]:off[i + 1]]) for i in range(len(names))],  # noqa: E731
                                        dtype=F64)
        hd = lambda Av, Pm_: seg(flat(Av, names), Pm_ - cst * (Gd @ fAm))              # noqa: E731
        hD = hd(Axt, fx - Pxt)
        heD = torch.stack([hd(a_, fx - Pxt) for a_ in AEs])
        rdir = seg(flat(Axt, names), fx - cst * (Gd @ fAm))
        n_raw_i = seg(Pxt, flat(Axt, names))
        sc_h = max(float(n_raw_i.abs().max()), float(hD.abs().max()), 1e-300)
        out["h_dense_G"] = float((h_run - hD).abs().max()) / sc_h
        out["h_e_dense_G"] = float((he_run - heD).abs().max()) / max(float(heD.abs().max()), 1e-300)
        out["h_dense_Pi"] = float((h_run - hd(Axt, Pi @ fm)).abs().max()) / sc_h
        out["r_direct"] = float((n_raw_i + h_run - rdir).abs().max()) / sc_h
        log("DENSE CHECK code_r26b h (smoke): h vs dense G rel %.3g, h[e_j] rel %.3g, h vs dense Pi m- rel %.3g; n_raw + h vs "
            "the direct (G~+x~).(x + G d0) rel %.3g" % (out["h_dense_G"], out["h_e_dense_G"], out["h_dense_Pi"], out["r_direct"]))
        lin_d = nF + hD
        Dd = lambda g: float(cst * (g @ lin_d) - 0.5 * cst * cst * (g @ MF @ g))       # noqa: E731
        loo = []
        for j in range(NGRP):
            xtj = {n: xt[n] - w * eg[j][n] for n in names}
            Axtj = {n: Axt[n] - w * AEs[j][n] for n in names}
            dsj = [{n: eg[l_][n] + w * eg[j][n] for n in names} for l_ in range(NGRP) if l_ != j]
            Adsj = [{n: AEs[l_][n] + w * AEs[j][n] for n in names} for l_ in range(NGRP) if l_ != j]
            _, _, g2j, g3j = dense_targets(xtj, Axtj, Pxt - w * (Pi @ fe[j]), dsj, Adsj, N1)
            loo.append(Dd(g3j) - Dd(g2j))
        full = Dd(g3F) - Dd(g2F)
        lv = torch.tensor(loo, dtype=F64)
        bias_d, var_d = (NGRP - 1) * (float(lv.mean()) - full), (NGRP - 1) / NGRP * float(((lv - lv.mean()) ** 2).sum())
        rD = rj["Delta"]
        sc = max(abs(full), float(lv.abs().max()), 1e-300)
        out["jk_coupled_full"] = abs(rD["full"] - full) / sc
        out["jk_coupled_loo"] = float((torch.tensor(rD["loo"], dtype=F64) - lv).abs().max()) / sc
        out["jk_coupled_bias"] = abs(rD["bias"] - bias_d) / max(abs(bias_d), sc * 1e-3)
        out["jk_coupled_var"] = abs(rD["var"] - var_d) / max(var_d, (sc * 1e-3) ** 2)
        log("DENSE CHECK code_r26 M1 (smoke): coupled D_X jackknife over 8 groups recomputed with the dense G and Pi: Delta rel "
            "%.3g, Delta(-j) max rel %.3g, bias_jk rel %.3g, Var_jk rel %.3g (linear term n + h, rev 2.8)"
            % (out["jk_coupled_full"], out["jk_coupled_loo"], out["jk_coupled_bias"], out["jk_coupled_var"]))
        log("DENSE CHECK rev 2.5 (smoke): max |(I-Pi) e_j|/|e_j| %.3g (Pi e_j = e_j used); Q_C (tr(G~+ G G~+ C^)) rel %.3g; "
            "n's correction tr(Pi G~+ C^) with the dense Pi rel %.3g; leave-group-0-out targets recomputed directly (dense Pi on the "
            "deviations, the run's MINRES Pi x~): A2 rel %.3g, A3 rel %.3g" % (out["Pi_e_max"], out["QC"], out["n_corr"], out["jk_A2_g_loo0"], out["jk_A3_g_loo0"]))
    out["worst_rel"] = max(out[kk] for kk in exact)          # closed-form pieces: must agree to rounding
    out["n_rel"] = out["n"]                                  # through MINRES's Pi x~ (iterations; the dense pinv's cutoff)
    log("DENSE CHECK (smoke): P %d rank %d (cutoff eps P max|lambda|); |(I-Pi)x|/|x| %.3g (0 in exact arithmetic); closed-form "
        "Grams (Q_P, Q_Sigma full and LOO b=0, G~+m-/x^_b blocks) max rel diff %.3g; n (via MINRES Pi x~) rel %.3g, Pi x~ rel "
        "%.3g; G+-dependent constants (G+x, x~G+x~, m-G+m-) rel %.2g / %.2g / %.2g (near-null eigenvalues: ill-conditioned, "
        "used in no comparison)" % (P, out["rank"], out["x_in_range"], out["worst_rel"], out["n"], out["Pi_xt"],
                                     out["Gplus_x"], out["xt_Gplus_xt"], out["m_Gplus_m"]))
    return out


def cmd_onestep(sdir, out):
    if os.path.exists(os.path.join(out, "results.json")):
        sys.exit("d4_onestep.py: %s already holds a results.json; use a new OUT" % out)
    os.makedirs(out, exist_ok=True)
    OUTDIR[0] = out
    RJ = json.load(open(os.path.join(sdir, "results.json")))
    if RJ.get("model", {}).get("loss", "ce") != ys.LOSS:
        sys.exit("d4_onestep.py: the states at %s are %s, this run is %s" % (sdir, RJ.get("model", {}).get("loss"), ys.LOSS))
    if RJ["mode"] != ("smoke" if SMOKE else "full"):
        sys.exit("d4_onestep.py: states were saved in mode %s, this run is %s" % (RJ["mode"], "smoke" if SMOKE else "full"))
    if not SMOKE and not RJ.get("repro_ok"):
        sys.exit("d4_onestep.py: the replay at %s did not end with D4 REPRO OK (repro_ok false)" % sdir)
    if sorted(int(k) for k in RJ["states"]) != STATES:
        sys.exit("d4_onestep.py: saved states %s, need %s" % (sorted(RJ["states"]), STATES))
    for f_, want in RJ["manifest"].items():
        if md5f(os.path.join(sdir, f_)) != want:
            sys.exit("d4_onestep.py: %s md5 is not the manifest's %s" % (f_, want))
    R = {"script": "d4_onestep.py onestep", "labels": LABEL, "mode": RJ["mode"], "cfg": CFG, "states_dir": sdir,
         "states_results_md5": md5f(os.path.join(sdir, "results.json")), "manifest": RJ["manifest"], "torch": torch.__version__,
         "device": DEV, "thresholds": TH, "rule": {"states": RULE_STATES, "frac": RULE_FRAC, "k_se": RULE_K, "floor": FLOOR, "tests": "theory/ESTIMATORS.md E12 (a) 1, 3, (b), (d), (e)",
                                                   "contract": "rev 2.8 %s (rev 2.6 %s, rev 2.5 %s; D_X linear term n + h; floor on the resolved-positive side only, placeholder): z'_c = z' - bias_jk(D_A3 - D_A2), SE_c^2 = SE(z')^2 + Var_jk" % (CONMD5_28, CONMD5_26, CONMD5_25),
                                                   "t7_record": T7}, "flags": [],
         "partial": {}, "complete": False}
    if MSE:
        R["d4mse"] = {"contract_md5": E("YCONMD5", ""), "pool_md5": RJ.get("pool_md5"), "replay_not_bitwise": RJ.get("not_bitwise")}
        R["rule"]["contract"] = "D4MSE (contract md5 %s): D4 rev 2.8's rule and tests unchanged, loss MSE" % E("YCONMD5", "not given")
        if RJ.get("not_bitwise"):
            R["flags"].append("replay not bitwise: %s" % RJ["not_bitwise"])
        log("D4MSE: replay held-out against F1c: %s" % (("not bitwise (%s)" % ", ".join(RJ["not_bitwise"])) if RJ.get("not_bitwise")
                                                        else "bitwise at every state" if not SMOKE else "not applicable (smoke)"))
    torch.backends.cuda.matmul.allow_tf32 = False         # every product below is float64; the draws are TF32 OFF as well
    sets, info = {}, {}
    for nm_, sd_, n_ in (("D", SEED_D, ND), ("A", SEED_A, NA)):
        with tf32_off():
            fl_ = tf32_flags()
            sets[nm_] = ys.draw(n_, torch.Generator(device=DEV).manual_seed(sd_))
        info[nm_] = {"seed": sd_, "rows": n_, "tf32_at_draw": fl_, "x_md5": md5t(sets[nm_][0]), "y_md5": md5t(sets[nm_][1])}
    sets["B"] = []
    bm = hashlib.md5()
    with tf32_off():
        fl_ = tf32_flags()
        for b in range(NB):
            xb_, yb_ = ys.draw(BSZ, torch.Generator(device=DEV).manual_seed(SEED_B0 + b))
            sets["B"].append((xb_, yb_))
            bm.update(md5t(xb_).encode())
            bm.update(md5t(yb_).encode())
    info["batches"] = {"seeds": [SEED_B0, SEED_B0 + NB - 1], "rows_each": BSZ, "tf32_at_draw": fl_, "md5_of_md5s": bm.hexdigest()}
    hD, hA = seq_hashes(sets["D"][0]), seq_hashes(sets["A"][0])
    hB = [h_ for xb_, _ in sets["B"] for h_ in seq_hashes(xb_)]
    hP = json.load(open(os.path.join(sdir, "pool_hashes.json")))["hashes"]
    sD, sA, sB, sP = set(hD), set(hA), set(hB), set(hP)
    ov = {"D_A": len(sD & sA), "D_batches": len(sD & sB), "A_batches": len(sA & sB), "batches_internal_dup": len(hB) - len(sB),
          "D_internal_dup": len(hD) - len(sD), "A_internal_dup": len(hA) - len(sA), "D_train": len(sD & sP),
          "A_train": len(sA & sP), "batches_train": len(sB & sP)}
    info["overlap_by_input_hash"] = ov
    R["sets"] = info
    log("SETS (TF32 off at every draw, flags %s): D %d seed %d x %s y %s ; A %d seed %d x %s y %s ; %d batches of %d seeds %d-%d "
        "md5-of-md5s %s ; overlaps (input-token hashes) %s" % (fl_, ND, SEED_D, info["D"]["x_md5"], info["D"]["y_md5"], NA, SEED_A,
                                                               info["A"]["x_md5"], info["A"]["y_md5"], NB, BSZ, SEED_B0,
                                                               SEED_B0 + NB - 1, bm.hexdigest(), ov))
    if any(ov.values()):
        R["flags"].append("overlap between sets: %s" % ov)
    refs = oh1v4_refs(OH1V4)
    R["oh1v4_refs"] = {k_: OH1V4[os.path.join(SC, "hn_logs/bso_OH1_v4_ce", k_)] for k_ in refs}
    if not MSE:
        log("OH1 v4 CE arm-1 (gain=ppool, its own trajectory; side by side only) logs read: %s" % (sorted(refs) or "none"))
    code = 0
    try:
        for k in STATES:
            S = torch.load(os.path.join(sdir, "states", "state_k%d.pt" % k), map_location=DEV)
            R["states"] = R.get("states", {})
            rec_ = one_state(k, S, sets, refs, R)
            ps_ = rec_.pop("_perseq")
            pf_ = os.path.join(out, "perseq_k%d.pt" % k)
            torch.save(ps_, pf_)
            rec_["perseq_file"] = {"path": pf_, "md5": md5f(pf_), "shape": list(ps_["perseq"].shape),
                                   "order": "arm (A0, A1, A2, A3) x batch x sequence of A; L0s per sequence"}
            R["states"][str(k)] = rec_
            R["partial"].pop(str(k), None)
    except Stop as e_:
        print(e_.msg, flush=True)
        R["stop"] = e_.msg
        code = e_.code
    R["flops"] = flops_out()
    R["timing_s"] = time.time() - T0
    R["peak_gpu_mem_MiB"] = (torch.cuda.max_memory_allocated() / 2 ** 20) if DEV == "cuda" else None    # cam r22 S4
    if code:
        write_json(os.path.join(out, "results.json"), R)
        log("stopped (exit %d); partial results in %s" % (code, os.path.join(out, "results.json")))
        return code
    # ---- the rule (contract rev 2.2 Decision; tests by theory/ESTIMATORS.md E12), k = 150 reported only
    rows, nahead, nnot = [], 0, 0
    for k in STATES:
        rs = R["states"][str(k)]
        e = rs["e12"]
        res, side = e["resolvability"], e["side"]
        res_nf = e["resolvability_without_floor"]                                # rev 2.7
        state_out = state_reading(res, side, res_nf)                             # code_r26 M2 + rev 2.7
        inrule = k in RULE_STATES
        capset_k = rs["cstar"]["cap_set"]
        if inrule:
            nahead += int(side == "5W ahead")
            nnot += int(side == "not ahead")
        zc = e["zprime_c"]
        rows.append({"k": k, "in_rule": inrule, "Dn": e["Dn"], "zprime": e["zprime"], "zprime_c": zc, "resolvability": res,
                     "resolvability_without_floor": res_nf, "floor_sensitive": e["floor_sensitive"], "floor_placeholder": FLOOR,
                     "side": side, "state_outcome": state_out, "xnoise_dominated": zc["xnoise_dominated"],
                     "side_at_t7_record": zc["side_at_t7_record"], "satterthwaite_dof_record": zc["satterthwaite_dof_record"],
                     "M_not_pd": bool(e.get("M_not_pd")), "cap_set": capset_k, "cap_label": rs["cstar"]["cap_label"]})
        log("RULE k=%d%s: A2's decrease Dn %.6g (E12 crossed SE %.3g, MS_e-corrected %s) -> %s; z' = (loss_A2 - loss_A3) - 0.2 "
            "(L0 - loss_A2) mean %.6g (E12 crossed SE %.3g = batch %.3g (+) sequence %.3g, MS_e-corrected %s); bias_jk %.4g, "
            "SD_jk(D_A3 - D_A2) %.4g; z'_c %.6g, SE_c %.3g -> %s%s%s"
            % (k, "" if inrule else " (reported, not in the rule)", e["Dn"]["mean"], e["Dn"]["se"], sefmt(e["Dn"]["se_mse_corrected"]),
               res, e["zprime"]["mean"], e["zprime"]["se"], e["zprime"]["se_batch_part"], e["zprime"]["se_seq_part"],
               sefmt(e["zprime"]["se_mse_corrected"]), zc["bias_jk"], zc["sd_jk_Delta"], zc["mean"], zc["se"], state_out,
               ("; XNOISE-DOMINATED (record; at t_7 = %.2f SE_c: %s)" % (T7, zc["side_at_t7_record"])) if zc["xnoise_dominated"] else "",
               " [" + CAPLAB + "]" if capset_k else ""))
        log("RESOLVABILITY k=%d: D-bar_n %.6g, 2 SE(Dn) %.3g, floor 1e-4 [placeholder] (resolved-positive side only); verdict "
            "with floor: %s; verdict without floor: %s%s"
            % (k, e["Dn"]["mean"], RULE_K * e["Dn"]["se"], res, res_nf,
               "; floor-sensitive (reads indeterminate, counts for no side)" if e["floor_sensitive"] else ""))
    if MSE:
        outcome = ("stage-2 case (a squared-error design question for the weighted target; no training run from this task)"
                   if nahead >= 2 else "5W ~ pooled at a common scale, MSE, here" if nnot >= 2
                   else "undecided (the per-state table is reported)")
    elif nahead >= 2:
        outcome = "stage-2 case (held until BESTGAIN's T0/M1 report)"
    elif nnot >= 2:
        outcome = "5W ~ pooled at a common scale, CE, here (stage 2 not opened now; MSE re-asked after MSEgap)"
    else:
        outcome = "undecided (stage 2 not opened now; the per-state table is reported)"
    R["rule"].update({"rows": rows, "n_5W_ahead_in_rule": nahead, "n_not_ahead_in_rule": nnot, "outcome": outcome})
    if MSE:
        late = [k for k in STATES if k in RULE_STATES]
        hr = h_reading(nahead, nnot, [R["states"][str(k)]["h_terms"] for k in late])
        R["rule"]["h"] = dict(hr, late_states=late)
        log("H TERM (late states): h decides at %d of %d (M not positive definite, not read: %d, counted as deciding); D4.m1's question is %s; %s"
            % (hr["n_h_decides"], len(late), hr["n_not_applicable"],
               "asked on squared error too" if hr["h_decides"] else "a CE question only", hr["reading"]))
        log("RULE OUTCOME (late states: %d '5W ahead', %d 'not ahead', of 3): %s [tests: E12 (a) 1, 3, (b), (d), (e); 2 SE is a "
            "per-state convention, no family-wise claim; z'_c and SE_c by the delete-one 8-group jackknife of D_A3 - D_A2 [first "
            "order in SD; Phi_1 truncation]; %s; the decision is the active admin's]" % (nahead, nnot, outcome, LABEL))
    else:
        log("RULE OUTCOME (late states: %d '5W ahead', %d 'not ahead', of 3): %s [tests: E12 (a) 1, 3, (b), (d), (e); 2 SE is a "
            "per-state convention, no family-wise claim; E12 (c)'s band rule does not apply: the question is read at the realised "
            "c*, not at an estimated optimum; z'_c and SE_c by the delete-one 8-group jackknife of D_A3 - D_A2 [first order in SD; "
            "Phi_1 truncation]; stage 2 is held until BESTGAIN's T0/M1 report (contract rev 2.5 L6), so 'open stage 2' reads "
            "'stage-2 case (held)'; %s; the decision is the active admin's]" % (nahead, nnot, outcome, LABEL))
    if M1:
        import d4_m1
        R["m1"] = d4_m1.outcome(R["states"], [k for k in RULE_STATES if k in STATES] or STATES, log)
    R["complete"] = True
    R.pop("partial", None)
    write_json(os.path.join(out, "results.json"), R)
    log("FLOPS %.4g (%.0f F) ; parts %s ; wall %.0f s ; peak GPU memory allocated by torch %s MiB" % (
        R["flops"]["total_flops"], R["flops"]["total_F"], {k_: round(v) for k_, v in R["flops"]["parts_F"].items()}, R["timing_s"],
        fmt(R["peak_gpu_mem_MiB"]) if R["peak_gpu_mem_MiB"] is not None else "(cpu: not measured)"))
    if DENSE:
        worst = max(R["states"][str(k)]["dense_check"]["worst_rel"] for k in STATES)
        nrel = max(R["states"][str(k)]["dense_check"]["n_rel"] for k in STATES)
        log("DENSE CHECK over states: closed-form Grams worst rel %.3g (smoke needs < 1e-10); n via MINRES worst rel %.3g (smoke "
            "needs < 0.02)" % (worst, nrel))
    log("results %s md5 %s ; flags %s" % (os.path.join(out, "results.json"), md5f(os.path.join(out, "results.json")),
                                          R["flags"] or "none"))
    print("D4 ONESTEP DONE", flush=True)
    return 0


def main():
    a = sys.argv[1:]
    log("d4_onestep.py md5 %s ; mode %s ; device %s ; cfg %s ; rows per forward-mode chunk %d" % (
        md5f(os.path.realpath(__file__)), "smoke" if SMOKE else "full", DEV, CFG, ROWS))
    mods = [ys, series, rootR, sg, sg.bso, sys.modules["diag"], sys.modules["soap"]]
    if M1:
        import d4_m1
        mods.append(d4_m1)
    for mod in mods:
        log("import md5 %s  %s" % (md5f(mod.__file__), os.path.realpath(mod.__file__)))
    if len(a) == 2 and a[0] == "replay":
        return cmd_replay(a[1])
    if len(a) == 3 and a[0] == "onestep":
        return cmd_onestep(a[1], a[2])
    sys.exit(__doc__)


if __name__ == "__main__":
    sys.exit(main())
