#!/usr/bin/env python
"""oh1.py -- OH1 revived (2026-11-29): the derived design of ../theory/DESIGN.md built ON PUBLISHED SOAP, with the owner's four fixes.

The optimizer class OH1 subclasses the published SOAP class ($SCRATCH/swin_long24/.../soap.py, md5 d90c23e2..., not modified) and
reuses its projection, preconditioner (GG) accumulation, eigenbasis refresh (eigh at the start, one power-iteration + QR every
precondition_frequency steps), its skipped first step and its bias correction.  With every add-on off (the ARM0 defaults below)
it takes exactly the published step (checked: identical held-out curve to bso.run_soap, see the contract).
Settings as the project's baseline: betas (0.9, 0.95), weight decay 0, precondition frequency 10, linear decay of lr.

Add-ons (DESIGN.md), each a switch:
  basis  'true' SOAP's GG from the true-label gradient | 'samp' GG from the sampled-output gradient (unbiased for G, O1)
  prec   'sqrtv' SOAP's exp_avg/(sqrt(exp_avg_sq)+eps) | 'gn' pseudo-inverse of lambda, lambda = diag of G in SOAP's basis from
         sampled outputs (two halves: reading and its noise), averaged by lamavg ('pi1' gain rule | 'ema' weight vema)
  gain   'const' SOAP's beta1 EMA | 'pool' chi per tensor (M3) | 'pi1' chi per direction, pi1 averages | 'ema' weight vema
  trans  'none' | 'gnd' lambda * (d_prev in the basis) (M2 order 1, Gauss-Newton, diagonal) | 'exact' batch gradient at the old
         weights on the new batch
  eta    'sched' lr0 * linear decay | 'jvp' c * eta*, eta* = -m.u/u^T G u (O4), CAPPED at rcap * R | 'line' order-k line step (O5)
         on [0, rcap * R)
  R      plain real root test (rootR.py) on the output series along u, order kR (24), on the first rsub sequences of the batch
FIX 2 (transport, gain='const'): SOAP's exp_avg is the UNCORRECTED average, mhat = exp_avg / (1 - b1^t).  The transport T is in
  gradient units and belongs to the corrected prior mean, mhat_{t-1} + T; so exp_avg_{t-1} += (1 - b1^(t-1)) T.  bso.py added T
  itself (factor 1), i.e. 1/(1-b1^(t-1)) times too much (10x at t=2).  bugT=1 restores the old behaviour (debug only).
FIX 3 (line step): along u the loss is A(z(eta)) - s.z(eta) (A target-free: lse or |z|^2/2), affine in the targets (BS Theorem 9),
  so the batch enters the order-j term only through a_j = r0.z_j / N (r0 = dLoss/dz at eta=0).  DESIGN O5: a_j = Ebar.P_j/n.
  a_1 = m.u (filtered gradient).  a_j, j >= 2: the M3 reading of a_j: reading a^_j (batch), noise sig_j^2 from the two halves
  (M3a, n infinite), prior mean 0 [truncation: no transported prior for these terms], E nu^2 from the one reading:
  chi_j = clip(1 - sig_j^2 / a^_j^2, 0, 1), a_j = chi_j a^_j.  aj='batch' restores the old objective (a_j = a^_j).
FIX 4 (cap): jvp arms take min(c eta*, rcap R).  The line step uses the same R (the linearised source rate is no longer used).
Control settings (kept from the old code, not derived): b1, b2, eps (SOAP); vema; c; rcap 0.999; line grid (61 log points on
(1e-6, 1) x top, 25 golden steps); pinv tolerance max(dims) eps_float lambda_max; k=4; rsub.
Flops: run_soap's convention (bso.py) for SOAP's own work, plus bso.py's counts for every extra pass, rotation and series.
Usage: oh1.py K   env as bso.py (YLOSS YSEED YARMS YOUT); arms with "opt":"soap" run bso.run_soap unchanged.  YCHK=n: every n
steps on design arms, measure the held-out change of the chosen step against the old and the fixed line objectives (debug).
"""
import json
import math
import os
import sys
import time

import torch
from torch.func import jvp

import yardstick_seq as ys
import series
import rootR
import bso

sys.path.insert(0, os.path.join(os.environ["SCRATCH"], "swin_long24/code/optimizer/bench/third_party/soap"))
from soap import SOAP  # noqa: E402

T0 = time.time()
E, DEV, LOSS = ys.E, ys.DEV, ys.LOSS
T, D, NB, B, O, EVAL = ys.T, ys.D, ys.NB, ys.B, ys.O, ys.EVAL
F_FWD, rot_flops = bso.F_FWD, bso.rot_flops
Bh = B // 2
ATT = NB * 4 * T * D / bso.F_TOK          # attention share of a forward pass (as bso.py)
ARM0 = dict(opt="oh1", basis="true", prec="sqrtv", gain="const", lamavg="pi1", trans="none", eta="sched", lr0=0.025, c=1.0,
            b1=0.9, b2=0.95, eps=1e-8, vema=0.95, pf=10, k=4, kR=24, rsub=B, rcap=0.999, decay=0, aj="filt", bugT=0,
            rint=1, xfit=0, a1="filt", gne=1, ngrid=61, beyond="cap", lean=0, jsub=B, ashr=0,
            edge="R", etol=0.25, nback=4, xsep=0,
            ktr=1, gdeg=1, kedge=1)
# v2 options (defaults = v1 behaviour):
#   rint n   root test every n steps; in between the cap is carried as an output-space radius, eta <= R_last |z_1(u_last)| / |z_1(u)|
#            [truncation: radius moved to a new direction]
#   xfit 1   scale (line objective or jvp's a_1 and u^T G u) read on the NEXT pool batch, independent of u; its raw residual is
#            used (unbiased for those points; no filter).  The last step uses one extra batch from its own generator.
#   a1 'shrink'  control: a_1 = m.u + sum_k chi_k^2 sig_k^2 / lambda_k (removes this reading's noise from m.u; gn prec only)
#   gne n    sampled-output gradients (lambda reading; 'samp' GG) every n steps; on other steps lambda is kept and GG is decayed
#            by its own weight with no reading
#   ngrid    log-grid points of the line search (61 = v1)
#   beyond 'real'  jvp arms: when c eta* > R, take the best REAL batch loss among 5 points from R to c eta* (no cap; 5 forwards)
#   decay 1  linear decay multiplies the line step too (v1: jvp only)
# v3 options (defaults = v2 behaviour; plan held/oh1/2026-11-29_worker_OH1-v3-plan.md):
#   lean 1   exact cost cuts, the step is unchanged up to rounding: (E1) with xfit, m.u is never used, so the filtered mean is not
#            rotated back (mf); (E2) gn prec: the transport reads P(d_prev) from the stored basis-space step when SOAP's basis has
#            not been refreshed since (P(project_back(X)) = X, Q orthogonal); one rotation only on refresh steps
#   jsub n   jvp (a_1 and u^T G u, xfit) on the first n sequences of the fresh batch [truncation: n of B sequences]
#   ashr 1   jvp + xfit: a_1 shrunk by the M3a rule already used for a_j, j >= 2 (FIX 3; BS Theorem 12 per scalar, prior mean 0,
#            noise from the two halves of the jvp batch): a_1 = chi a^_1, chi = clip(1 - sig^2 / a^_1^2, 0, 1).  u^T G u is
#            target-free (Theorem 9: the targets enter only through a_j) and is not shrunk
#            ashr 2   the same, with the noise of a^_1 from the spread of the nj per-sequence contributions (nj-1 degrees of
#            freedom; v3 worker 2: the two-halves reading has 1 degree of freedom)
# v3 worker 2 (plan v3/PLAN.md; stage-2 finding: the order-1 model is accurate inside R, the edge of R is the binding limit):
#   edge 'R'      v2 behaviour: root test (kR, rsub, rint) and the cap min(c eta*, rcap R)
#        'none'   no root test and no cap (control: what edge handling buys)
#        'ratio'  no root test.  The edge is detected where the order-1 model fails: after eta is chosen, one forward on the
#                 jvp sequences gives the real loss L(eta); the order-1 model is Lmod(eta) = loss(z0 + eta z1) (exact loss of the
#                 linearised outputs, the stage-2 object).  If |L(eta) - Lmod(eta)| > etol |Lmod(eta) - L(0)|, eta is halved and
#                 checked again, at most nback times (then eta = 0).  [truncation: edge located to a factor 2 by the model error
#                 at one point on one batch subset; etol, nback are control settings]
#   xsep 1   (rev 4, theory admin 3) the scale (jvp a_1, u^T G u, edge check) is read on min(jsub, B) SEPARATE sequences drawn each
#            step from their own generator, never used for training, so theta_{t+1} does not depend on B_{t+1} (DESIGN §2's
#            setting for M3; with xfit's next-batch read, M3 "does not hold as derived", DESIGN §4).  Flops unchanged (the jvp is
#            counted as before); data: + min(jsub, B) sequences per step
#   ktr, gdeg, kedge  (rev 6, code audit F5; USER_RULES B2, R-H3) the orders of three truncations, as parameters: gnd transport order
#            (DESIGN M2, T^(k)), gain degree m (DESIGN M3, affine = 1), order of the edge=ratio model (the linearised outputs).  Only 1 is
#            implemented; any other value raises, so every result records its orders and no other order is run silently
#   fix: the carried cap (rint > 1) divides by |z_1(u)| scaled to the full batch, sqrt(B/nj) (was unscaled: with jsub < B the
#        carried R was overstated by sqrt(B/jsub); no effect when jsub = B, i.e. v2)


def series_flops(k, frac=1.0):
    """bso.py's count for one Taylor-mode pass at order k on a fraction frac of the batch"""
    return ((1 + 2 * k) * F_FWD * (1 - ATT) + (k + 1) * (k + 2) / 2 * F_FWD * ATT) * frac


class OH1(SOAP):
    def __init__(self, params, a):
        super().__init__(params, lr=a["lr0"], betas=(a["b1"], a["b2"]), weight_decay=0.0, precondition_frequency=a["pf"])
        self.a = a
        self.params = [p for g in self.param_groups for p in g["params"]]

    def get_orthogonal_matrix_QR(self, state, max_precond_dim=10000, merge_dims=False):
        """Published refresh, unchanged; before it, OH1's diagonal states get the same re-ordering SOAP applies to exp_avg_sq."""
        for ind, (m, o) in enumerate(zip(state["GG"], state["Q"])):
            if len(m) == 0:
                continue
            o_ = o.data.float()
            idx = torch.argsort(torch.diag(o_.T @ m.data.float() @ o_), descending=True)
            for key in ("lam", "s2", "n2"):
                if state.get(key) is not None:
                    state[key] = state[key].index_select(ind, idx)
        return super().get_orthogonal_matrix_QR(state, max_precond_dim, merge_dims)

    @torch.no_grad()
    def direction(self, g, ga=None, gb=None, s=None, sa=None, sb=None, gold=None):
        """One step's direction per parameter.  Returns (flops of extra rotations, mean chi).  Sets per state: 'u' (direction in
        weight space; None on SOAP's skipped first step), 'mf' (filtered gradient, original space), 'fac' (SOAP's bias factor)."""
        a, (b1, b2) = self.a, self.param_groups[0]["betas"]
        fl, chis = 0.0, []
        for i, p in enumerate(self.params):
            st = self.state[p]
            gbas = g[i] if a["basis"] == "true" else (s[i] if s is not None else torch.zeros_like(g[i]))
            if "Q" not in st:                                 # published first step: initialise, no move
                st["step"] = 0
                st["exp_avg"], st["exp_avg_sq"] = torch.zeros_like(g[i]), torch.zeros_like(g[i])
                self.init_preconditioner(gbas, st, precondition_frequency=a["pf"], shampoo_beta=b2)
                self.update_preconditioner(gbas, st)
                st["u"] = None
                continue
            P = lambda X: self.project(X, st)
            two = p.dim() == 2
            nrot = 0
            gp = P(g[i])
            st["step"] += 1
            t = st["step"]
            # transport (DESIGN M2), in the current basis, from the prior lambda (before this batch)
            Tr = None
            if a["trans"] == "gnd" and st.get("dprev") is not None and st.get("lam") is not None:
                if a["lean"] and st.get("dprev_b") is not None and st.get("qref") is st["Q"]:   # v3 E2: basis unchanged
                    Tr = st["lam"] * st["dprev_b"]
                else:
                    Tr = st["lam"] * P(st["dprev"])
                    nrot += 1
            elif a["trans"] == "exact" and gold is not None:
                Tr = P(g[i] - gold[i])
                nrot += 1
            # lambda reading: sampled-output gradients of the two halves (unbiased for diag G in the basis)
            if s is not None and (a["prec"] == "gn" or a["trans"] == "gnd"):
                l1, l2 = (B * T // 2) * P(sa[i]) ** 2, (B * T // 2) * P(sb[i]) ** 2
                nrot += 2
                lr_, ln_ = 0.5 * (l1 + l2), (l1 - l2) ** 2 / 4
                if st.get("lam") is None:
                    st["lam"] = lr_.clone()
                elif a["lamavg"] == "ema":
                    st["lam"].mul_(a["vema"]).add_(lr_, alpha=1 - a["vema"])
                else:
                    st["lam"], _ = bso.pi1_update(st["lam"], lr_, ln_ / st["lam"].clamp_min(1e-30) ** 2)
            ea, eas = st["exp_avg"], st["exp_avg_sq"]
            if a["gain"] == "const":                        # SOAP's average; FIX 2: T enters the corrected mean
                if Tr is not None:
                    ea.add_(Tr, alpha=(1.0 if a["bugT"] else 1.0 - b1 ** (t - 1)))
                ea.mul_(b1).add_(gp, alpha=(1.0 - b1))
                chis.append((1 - b1) / (1 - b1 ** t))
                mh = ea / (1.0 - b1 ** t)
            else:                                           # Kalman gain (M3); exp_avg holds the corrected filtered mean
                prior = ea + Tr if Tr is not None else ea.clone()
                nu = gp - prior
                ra, rb = P(ga[i]), P(gb[i])
                nrot += 2
                sig2 = (ra - rb) ** 2 / 4
                if a["gain"] == "pool":
                    chi = float((1 - sig2.sum() / (nu ** 2).sum().clamp_min(1e-30)).clamp(0, 1))
                elif a["gain"] == "ema":
                    if st.get("s2") is None:
                        st["s2"], st["n2"] = sig2.clone(), (nu ** 2).clone()
                    else:
                        st["s2"].mul_(a["vema"]).add_(sig2, alpha=1 - a["vema"])
                        st["n2"].mul_(a["vema"]).add_(nu ** 2, alpha=1 - a["vema"])
                    chi = (1 - st["s2"] / st["n2"].clamp_min(1e-30)).clamp(0, 1)
                else:
                    st["s2"], _ = bso.pi1_update(st.get("s2"), sig2, max(bso.kurt(ra - rb) - 1, 0.0))
                    st["n2"], _ = bso.pi1_update(st.get("n2"), nu ** 2, max(bso.kurt(nu) - 1, 0.0))
                    chi = (1 - st["s2"] / st["n2"].clamp_min(1e-30)).clamp(0, 1)
                ea.copy_(prior + chi * nu)
                chis.append(float(chi.mean()) if torch.is_tensor(chi) else chi)
                mh = ea
            if a["a1"] == "shrink" and a["prec"] == "gn" and ga is not None:   # v2: sum_k chi_k^2 sig_k^2 / lambda_k
                sg2 = (P(ga[i]) - P(gb[i])) ** 2 / 4
                lam_ = st["lam"]
                tol_ = max(p.shape) * torch.finfo(lam_.dtype).eps * float(lam_.max())
                pre_ = torch.where(lam_ > tol_, 1 / lam_.clamp_min(1e-300), torch.zeros_like(lam_))
                chi_ = chis[-1]
                st["shr"] = float((torch.as_tensor(chi_) ** 2 * sg2 * pre_).sum())
                nrot += 2
            eas.mul_(b2).add_(gp.square(), alpha=(1.0 - b2))  # SOAP's second moment (also orders the basis at refresh)
            if a["prec"] == "sqrtv":
                denom = eas.sqrt().add_(a["eps"])
                st["u"] = self.project_back(ea / denom if a["gain"] == "const" else mh / denom, st)
                st["fac"] = (1.0 - b2 ** t, 1.0 - b1 ** t if a["gain"] == "const" else 1.0)
            else:
                lam = st["lam"]
                tol = max(p.shape) * torch.finfo(lam.dtype).eps * float(lam.max())
                pre = torch.where(lam > tol, 1 / lam.clamp_min(1e-300), torch.zeros_like(lam))
                st["ub"] = -(pre * mh)                       # v3 E2: the direction in the current basis
                st["u"] = self.project_back(st["ub"], st)
                st["fac"] = None
            need_mf = a["eta"] != "sched" and not (a["lean"] and a["xfit"])          # v3 E1: unused under xfit
            st["mf"] = self.project_back(mh, st) if need_mf else None
            nrot += 1 if need_mf else 0
            st["qref"] = st["Q"]                            # the basis u was built in (update_preconditioner may refresh it)
            if two:
                fl += nrot * rot_flops(p.shape)
            self.update_preconditioner(gbas, st)            # published: after the step's direction
        return fl, (sum(chis) / len(chis) if chis else float("nan"))

    @torch.no_grad()
    def apply(self, eta):
        for p in self.params:
            st = self.state[p]
            if st["u"] is None:
                st["dprev"] = None
                continue
            if st["fac"] is not None:                       # SOAP's own update, same arithmetic order
                bc2, bc1 = st["fac"]
                step_size = eta * (bc2 ** .5) / bc1
                p.add_(st["u"], alpha=-step_size)
                st["dprev"] = -step_size * st["u"]
            else:
                p.add_(st["u"], alpha=eta)
                st["dprev"] = eta * st["u"]
                st["dprev_b"] = eta * st["ub"] if st.get("ub") is not None else None

    def us(self):
        """the step direction per parameter in the units the rate multiplies (sqrtv: SOAP's bias factor folded in)"""
        out = []
        for p in self.params:
            st = self.state[p]
            if st["u"] is None:
                out.append(torch.zeros_like(p))
            elif st["fac"] is not None:
                out.append(-st["u"] * ((st["fac"][0] ** .5) / st["fac"][1]))
            else:
                out.append(st["u"])
        return out


def root_R(p64, u64, x, kR):
    zs, _ = series.taylor(p64, u64, x, kR)
    return rootR.radius(torch.stack(zs)), zs


def resid0(z0, y):
    if LOSS == "mse":
        return z0 - y
    return torch.softmax(z0, -1) - torch.nn.functional.one_hot(y, O).to(z0.dtype)


def batch_loss_grid(zs, y, es):
    zz = zs[0].unsqueeze(0) + sum(es ** j * zs[j].unsqueeze(0) for j in range(1, len(zs)))
    yy = y.unsqueeze(0).expand(es.shape[0], *y.shape)
    if LOSS == "mse":
        return 0.5 * ((zz - yy) ** 2).sum(-1).mean((1, 2))
    return torch.nn.functional.cross_entropy(zz.reshape(-1, O), yy.reshape(-1), reduction="none").view(es.shape[0], -1).mean(1)


def line_terms(zs, y, mu_dot):
    """a^_j (batch), chi_j and the corrections delta_j = a_j - a^_j added to the batch objective (FIX 3)"""
    r0 = resid0(zs[0], y)
    N, Nh = B * T, Bh * T
    ah, chi, dl = [], [], []
    for j in range(1, len(zs)):
        pr = (r0 * zs[j]).sum(-1)
        a_ = float(pr.sum()) / N
        s2 = (float(pr[:Bh].sum()) / Nh - float(pr[Bh:].sum()) / Nh) ** 2 / 4
        ah.append(a_)
        c_ = 1.0 if j == 1 else min(max(1 - s2 / max(a_ * a_, 1e-300), 0.0), 1.0)
        chi.append(c_)
        dl.append(mu_dot - a_ if j == 1 else (c_ - 1) * a_)
    return ah, chi, dl


def line_min(zs, y, dl, top, ngrid=61):
    """minimise batch_loss(z(eta)) - L0 + sum_j eta^j dl_j on (0, top): 61 log points, then 25 golden-section steps"""
    L0 = float(batch_loss_grid(zs, y, torch.zeros(1, 1, 1, 1, dtype=zs[0].dtype, device=DEV))[0])
    nphi = [0]

    def vals(es_list):
        es = torch.tensor(es_list, dtype=zs[0].dtype, device=DEV).view(-1, 1, 1, 1)
        lv = batch_loss_grid(zs, y, es)
        nphi[0] += len(es_list)
        return [float(lv[i]) - L0 + sum(e ** (j + 1) * dl[j] for j in range(len(dl))) for i, e in enumerate(es_list)]

    grid = [top * 10 ** (-6 + 6 * i / (ngrid - 1)) for i in range(ngrid)]
    v = []
    for g0 in range(0, len(grid), 8):
        v += vals(grid[g0:g0 + 8])
    i0 = min(range(len(grid)), key=lambda i: v[i])
    lo, hi = grid[max(i0 - 1, 0)], grid[min(i0 + 1, len(grid) - 1)]
    for _ in range(25):
        m1, m2 = lo + 0.382 * (hi - lo), lo + 0.618 * (hi - lo)
        f1, f2 = vals([m1, m2])
        if f1 < f2:
            hi = m2
        else:
            lo = m1
    eta = 0.5 * (lo + hi) if min(v) < 0 else 0.0
    return eta, (vals([eta])[0] if eta > 0 else 0.0), nphi[0]


def run_oh1(arm, K, pool, label):
    a = dict(ARM0, **arm)
    if a["trans"] == "gnd" and a["ktr"] != 1:              # rev 6 F5: orders are parameters; only order 1 is implemented
        raise NotImplementedError("trans=gnd: transport order ktr=%r; only 1 is implemented" % a["ktr"])
    if a["gain"] in ("pool", "pi1", "ema") and a["gdeg"] != 1:
        raise NotImplementedError("gain=%s: gain degree gdeg=%r; only 1 (affine, M3) is implemented" % (a["gain"], a["gdeg"]))
    if a["edge"] == "ratio" and a["kedge"] != 1:
        raise NotImplementedError("edge=ratio: model order kedge=%r; only 1 (linearised outputs) is implemented" % a["kedge"])
    p = {k: v.clone() for k, v in ys.init(ys.SEED).items()}
    names = list(p.keys())
    plist = [p[k] for k in names]
    opt = OH1(plist, a)
    gen = torch.Generator(device=DEV).manual_seed(4242 + ys.SEED)
    need_s = a["basis"] == "samp" or a["prec"] == "gn" or a["trans"] == "gnd"
    need_h = need_s or a["gain"] != "const"
    mem = 2 + (1 if need_s and (a["prec"] == "gn" or a["trans"] == "gnd") else 0) + (2 if a["gain"] in ("pi1", "ema") else 0) \
        + (1 if a["trans"] != "none" else 0) + (1 if a["trans"] == "exact" else 0)
    chk = int(E("YCHK", "0"))
    Rst = dict(k=None, n1=None, Rout=None)
    gx = torch.Generator(device=DEV).manual_seed(9090 + ys.SEED)
    gsep = torch.Generator(device=DEV).manual_seed(7070 + ys.SEED)     # rev 4 xsep: the scale's own sequences

    def xnext(k):
        if k * B + B <= pool[0].shape[0]:
            return pool[0][k * B:(k + 1) * B], pool[1][k * B:(k + 1) * B]
        return ys.draw(B, gx)
    flops, hl, diag, pold, ncap, nstep, tsec = 0.0, [], [], None, 0, 0, time.time()
    for k in range(1, K + 1):
        x, y = pool[0][(k - 1) * B:k * B], pool[1][(k - 1) * B:k * B]
        q = [v.detach().requires_grad_(True) for v in plist]
        qd = dict(zip(names, q))
        ga = gb = s = sa = sb = gold = None
        do_s = need_s and ((k - 1) % a["gne"] == 0 or k <= 2)      # steps 1-2: SOAP init, then the first lambda
        if not need_h:                                       # exactly run_soap's gradient
            L = ys.loss_fn(ys.fwd(qd, x), y)
            if not math.isfinite(float(L)):
                hl.append((k, flops, float("nan"))); break
            g = list(torch.autograd.grad(L, q))
        else:
            gh, shh = [], []
            for xh, yh in ((x[:Bh], y[:Bh]), (x[Bh:], y[Bh:])):
                z = ys.fwd(qd, xh)
                L = ys.loss_fn(z, yh)
                if not math.isfinite(float(L)):
                    break
                gh.append(torch.autograd.grad(L, q, retain_graph=do_s))
                if do_s:
                    sv = bso.sampled_vector(z.detach(), gen)
                    shh.append(torch.autograd.grad((z * sv).sum() / (Bh * T), q))
            if len(gh) < 2:
                hl.append((k, flops, float("nan"))); break
            ga, gb = gh
            g = [0.5 * (u_ + v_) for u_, v_ in zip(ga, gb)]
            if do_s:
                sa, sb = shh
                s = [0.5 * (u_ + v_) for u_, v_ in zip(sa, sb)]
                flops += 2 * F_FWD
        if a["trans"] == "exact" and pold is not None:
            qo = [v.detach().requires_grad_(True) for v in pold]
            gold = list(torch.autograd.grad(ys.loss_fn(ys.fwd(dict(zip(names, qo)), x), y), qo))
            flops += 3 * F_FWD
        flops += 3 * F_FWD + sum(4 * rot_flops(v.shape) for v in plist)          # run_soap's count
        if k == 1 or k % a["pf"] == 0:
            flops += sum((10 if k == 1 else 4) * (v.shape[0] ** 3 + v.shape[1] ** 3) for v in plist if v.dim() == 2)
        fl_rot, chi_m = opt.direction(g, ga, gb, s, sa, sb, gold)
        flops += fl_rot
        if a["trans"] == "exact":
            pold = [v.detach().clone() for v in plist]
        Rv, capped, extra = float("nan"), 0, {}
        if a["eta"] == "sched":
            eta = a["lr0"] * (1 - (k - 1) / K)
        elif opt.state[plist[0]]["u"] is None:
            eta = 0.0
        else:
            u = opt.us()
            mdot = 0.0 if (a["lean"] and a["xfit"]) else sum(float((opt.state[v]["mf"] * uu).sum()) for v, uu in zip(plist, u))
            if a["a1"] == "shrink":                       # v2 control: remove this reading's noise from m.u (M3 posterior)
                mdot += sum(opt.state[v].get("shr", 0.0) for v in plist)
            if a["xsep"]:                                 # rev 4: separate sequences, independent of every training batch
                xe, ye = ys.draw(min(a["jsub"], B), gsep)
            else:
                xe, ye = (xnext(k) if a["xfit"] else (x, y))  # v2 xfit: the step's scale read on a batch independent of u
            p64 = {kk: v.detach().double() for kk, v in zip(names, plist)}
            u64 = {kk: uu.double() for kk, uu in zip(names, u)}
            line = a["eta"] == "line"
            zs, z1n = None, None
            fresh = a["edge"] == "R" and (Rst["k"] is None or (k - Rst["k"]) >= a["rint"])
            with torch.no_grad():
                if fresh:
                    if a["rsub"] >= B:
                        Rv, zR = root_R(p64, u64, xe, max(a["kR"], a["k"]) if line else a["kR"])
                        flops += series_flops(max(a["kR"], a["k"]) if line else a["kR"])
                        if line:
                            zs = zR[:a["k"] + 1]
                    else:
                        Rv, zR = root_R(p64, u64, xe[:a["rsub"]], a["kR"])
                        flops += series_flops(a["kR"], a["rsub"] / B)
                    Rst["k"], Rst["n1"] = k, float(zR[1].double().norm()) * (B / zR[1].shape[0]) ** 0.5
                    Rst["Rout"] = Rv * Rst["n1"] if math.isfinite(Rv) else float("inf")
                if line and zs is None:
                    zs, _ = series.taylor(p64, u64, xe, a["k"])
                    flops += series_flops(a["k"])
            if a["eta"] == "jvp":
                nj = min(a["jsub"], xe.shape[0])              # v3 jsub: jvp on the first nj sequences of the fresh batch
                xj, yj = xe[:nj], ye[:nj]
                z_, dz_ = jvp(lambda q_: ys.fwd(q_, xj), ({kk: v.detach() for kk, v in zip(names, plist)},),
                              (dict(zip(names, u)),))
                flops += 3 * F_FWD * nj / B
                N_ = z_.shape[0] * z_.shape[1]
                if LOSS == "mse":
                    den = float((dz_ ** 2).sum()) / N_
                else:
                    pr_ = torch.softmax(z_, -1)
                    den = float(((pr_ * dz_ ** 2).sum(-1) - (pr_ * dz_).sum(-1) ** 2).sum()) / N_
                z1n = float(dz_.double().norm()) * (B / nj) ** 0.5   # scaled to the full batch, as Rst["n1"]
                if a["xfit"]:                             # xfit: fresh-batch a_1
                    a1h = float((resid0(z_, yj) * dz_).sum()) / N_   # same arithmetic as v2
                    if a["ashr"] and nj >= 2:             # v3 ashr: M3a / Theorem 12 shrink of the scalar a_1, prior mean 0
                        pr1 = (resid0(z_, yj) * dz_).sum(-1)   # (nj, T)
                        h_ = nj // 2
                        if a["ashr"] == 2:                # per-sequence spread: var of the mean of nj sequence contributions
                            cs_ = pr1.double().sum(-1) / pr1.shape[1]
                            s2_ = float(cs_.var(unbiased=True)) / nj
                        else:
                            s2_ = (float(pr1[:h_].mean()) - float(pr1[h_:2 * h_].mean())) ** 2 / 4
                        chi1 = min(max(1 - s2_ / max(a1h * a1h, 1e-300), 0.0), 1.0)
                        extra["chi1"] = chi1
                        a1h *= chi1
                    num = -a1h
                else:
                    num = -mdot
            else:
                z1n = float(zs[1].norm())
            if a["edge"] != "R":
                Rv = float("inf")
            elif not fresh:                               # v2 rint: carried cap, output-space radius / |z_1(u)|
                Rv = Rst["Rout"] / max(z1n, 1e-300)
            top = a["rcap"] * Rv if math.isfinite(Rv) else float("inf")
            dec = (1 - (k - 1) / K) if a["decay"] else 1.0
            if a["eta"] == "jvp":
                es = num / den if den > 0 else 0.0
                eta = a["c"] * es * dec
                if eta > top:
                    capped = 1
                    if a["beyond"] == "real":             # v2 (theory admin c): real loss beyond R, no cap
                        cands = [top * (eta / top) ** (i / 4) for i in range(5)]
                        with torch.no_grad():
                            lv = [float(ys.loss_fn(ys.fwd({kk: (v + e_ * uu).detach() for kk, v, uu in zip(names, plist, u)}, xe), ye))
                                  for e_ in cands]
                        flops += 5 * F_FWD
                        eta = cands[min(range(5), key=lambda i: lv[i])]
                    else:
                        eta = top
                if a["edge"] == "ratio" and eta != 0:      # worker 2: edge where the order-1 model fails (one forward per check)
                    with torch.no_grad():
                        L0_ = float(ys.loss_fn(z_, yj))
                        nb_ = 0
                        while True:
                            Lm_ = float(ys.loss_fn(z_ + eta * dz_, yj))
                            Lr_ = float(ys.loss_fn(ys.fwd({kk: (v + eta * uu).detach() for kk, v, uu in zip(names, plist, u)}, xj), yj))
                            flops += F_FWD * nj / B
                            err_ = abs(Lr_ - Lm_) / max(abs(Lm_ - L0_), 1e-30) if math.isfinite(Lr_) else float("inf")
                            if err_ <= a["etol"]:
                                break
                            if nb_ >= a["nback"]:
                                eta = 0.0
                                break
                            eta *= 0.5
                            nb_ += 1
                            capped = 1
                        extra["nback"] = nb_
                        extra["merr"] = err_
            else:
                with torch.no_grad():
                    ah, chij, dl = line_terms(zs, ye, mdot)
                    if a["xfit"]:                         # fresh batch: its raw residual is unbiased for these points
                        dl = [0.0] * len(dl)
                    elif a["aj"] == "batch":
                        dl = [dl[0]] + [0.0] * (len(dl) - 1)
                    if not math.isfinite(top):
                        top = 1e3
                    eta, phi_e, nphi = line_min(zs, ye, dl, top, a["ngrid"])
                    flops += nphi * (a["k"] + 5) * B * T * O
                    capped = int(eta > 0.98 * top)
                    eta *= dec
                    extra = dict(chij=chij, ah=ah, phi=phi_e)
            if chk and k % chk == 0:                      # debug readouts
                with torch.no_grad():
                    R24, zc = root_R(p64, u64, x, 24)
                    R12 = rootR.radius(torch.stack(zc[:13]))
                h0 = ys.held({kk: v.detach() for kk, v in zip(names, plist)})
                meas = ys.held({kk: (v + eta * uu).detach() for kk, v, uu in zip(names, plist, u)}) - h0
                print("  CHK k=%d R used %.4g (%s) | fresh R24 %.4g R12 %.4g (R12/R24 %.3f) | eta %.4g capped %d | held change %.4g"
                      % (k, Rv, "fresh" if fresh else "carried %d steps" % (k - Rst["k"]), R24, R12, R12 / R24, eta, capped, meas),
                      flush=True)
                if line and not a["xfit"]:
                    dl_old = [dl[0]] + [0.0] * (len(dl) - 1)
                    eo, po, _ = line_min(zs, ye, dl_old, top, a["ngrid"])
                    _, _, dl_new = line_terms(zs, ye, mdot)
                    en, pn, _ = line_min(zs, ye, dl_new, top, a["ngrid"])
                    mm = lambda e_: ys.held({kk: (v + e_ * uu).detach() for kk, v, uu in zip(names, plist, u)}) - h0
                    print("  CHK k=%d old: eta %.4g pred %.4g meas %.4g | fixed: eta %.4g pred %.4g meas %.4g" % (
                        k, eo, po, mm(eo), en, pn, mm(en)), flush=True)
        nstep += 1
        ncap += capped
        opt.apply(eta)
        if k % EVAL == 0:
            h = ys.held({kk: v.detach() for kk, v in zip(names, plist)})
            hl.append((k, flops, h))
            diag.append(dict(k=k, eta=eta, chi=chi_m, R=Rv, capped=ncap, **extra))
            if E("YDBG", ""):
                print("  dbg k=%d held/floor %.4f eta %.4g R %.4g capped %d/%d chi %.3g %s" % (
                    k, h / ys.FLOOR, eta, Rv, ncap, nstep, chi_m,
                    ("chi_j " + " ".join("%.3f" % c_ for c_ in extra["chij"])) if "chij" in extra else
                    ("chi1 %.3f" % extra["chi1"] if "chi1" in extra else "") +
                    (" nback %d merr %.3g" % (extra["nback"], extra["merr"]) if "nback" in extra else "")), flush=True)
            if not math.isfinite(h):
                break
    if DEV == "cuda":
        torch.cuda.synchronize()
    return hl, diag, mem, dict(seconds=time.time() - tsec, steps=nstep, capped=ncap)


def main():
    K = int(sys.argv[1])
    pool = bso.make_pool(K)
    P = sum(v.numel() for v in ys.init(ys.SEED).values())
    print("SETTINGS oh1 ; loss=%s seed=%d T=%d O=%d D=%d blocks=%d B=%d K=%d ; weights %d ; floor %.4f ; F %.3g ; dev %s"
          % (LOSS, ys.SEED, T, O, D, NB, B, K, P, ys.FLOOR, F_FWD, DEV), flush=True)
    arms = json.loads(E("YARMS", "[{}]"))
    out = E("YOUT", "")
    res = []
    for arm in arms:
        label = " ".join("%s=%s" % (kk, vv) for kk, vv in arm.items())
        t0 = time.time()
        if arm.get("opt") == "soap":
            hl, diag, mem = bso.run_soap(arm, K, pool, label)
            if DEV == "cuda":
                torch.cuda.synchronize()
            info = dict(seconds=time.time() - t0, steps=K, capped=0)
        else:
            hl, diag, mem, info = run_oh1(arm, K, pool, label)
        end = sum(h for _, _, h in hl[-3:]) / max(len(hl[-3:]), 1) / ys.FLOOR if hl else float("nan")
        print("ARM %-80s : end/floor %.4f ; flops %.3g ; state %dP ; %.1fs per 100 steps ; capped %d/%d  [%.0fs]" % (
            label, end, hl[-1][1] if hl else 0, mem, 100 * info["seconds"] / max(info["steps"], 1), info["capped"],
            info["steps"], time.time() - T0), flush=True)
        res.append(dict(arm=arm, hl=hl, diag=diag, mem=mem, end=end, info=info))
        if out:
            with open(out + ".tmp", "w") as fh:            # rev 6 F8: atomic write (a reader never sees a partial file)
                json.dump(dict(floor=ys.FLOOR, P=P, F=F_FWD, B=B, res=res), fh)
            os.replace(out + ".tmp", out)
    print("DONE %.0fs" % (time.time() - T0), flush=True)


if __name__ == "__main__":
    main()
