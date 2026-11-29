#!/usr/bin/env python
"""dgap.py -- MEASURE-ONLY derivative-gap measurement (the owner's 2026-11-26 plan, rebuilt on BEST_STEP.md's definition).

Objective (BEST_STEP §7, Theorems 9-10): Jbar(d) = expected full-data loss after the step d, given what the step saw.  Estimated without
bias on fresh sequences the step never saw (the theory uses full data only to judge a fixed step): set A (2048) for the solve,
an independent set B (2048) for every reported number (no selection bias).
Family: SOAP's step as an explicit function of its settings h, per tensor g: rate factor s_g, beta1_g, beta2_g, eps_g:
    m = b1 m_prev + (1-b1) G,  v = b2 v_prev + (1-b2) G^2   (G = batch gradient in SOAP's basis; m_prev, v_prev SOAP's state)
    d_g = - s_g * lr_k * sqrt(1-b2^t)/(1-b1^t) * Q[ m / (sqrt(v) + eps) ]          (t, lr_k, Q: SOAP's for this step)
Acceptance before anything is read: d(h_SOAP) reproduces SOAP's actual step (relative error printed; must be < 1e-3).
Solve: min_h Jbar_A(theta + d(h)) with d(h) in R (linearised source rates on set A; DESIGN O5/O6 rates) [truncation: linearised rates].
  Unconstrained Adam on h, then if the rate exceeds 0.999 the step is scaled back onto the edge (reported as 'edge active').
  A stationary point inside R is a root of S^T grad Jbar = 0, S = dd/dh; at the edge the KKT form of BS Theorem 8 applies.
Out-of-span residual (owner's nuance: structure the family lacks): reference d_ref = the large-batch real-loss minimiser in R
  (stepgap.ceiling on 1024 fresh sequences; a STAND-IN for the best step, named 'd_ref').  r = d_ref - d_F, d_F = d(h*).
  S at h* by forward-mode products (one per setting); project r on span(S) in the G-norm (DESIGN O3: |Psi v|^2 / N on set A):
  c = argmin |Psi (r - S c)|, r_perp = r - S c.  Reported: G-norm share of r_perp; one-step value Jbar_B(d_F) - Jbar_B(d_F + r_perp)
  (and with r_perp scaled by its best multiple in R); overlap (G-norm cosine) of r_perp with named candidates:
    T    the transport term G~ d_prev in SOAP's basis (lambda: sampled-output GN diagonal), DESIGN M2
    OFF  the off-diagonal part of Gauss-Newton: (2-iteration PCG on g_L) - (diagonal GN on g_L), DESIGN O1
    NOI  the noise in the batch gradient: P (g_L - g_B), P SOAP's per-direction step size
Usage: dgap.py K   env YLOSS YLR YCHK
"""
import math
import os
import sys
import time

import torch
from torch.func import jvp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yardstick_seq as ys  # noqa: E402
import bso  # noqa: E402
from diag import soap_rot  # noqa: E402
from stepgap import soap_back, grad_on, big_grad, loss_on, Gv, cg, rate, ceiling, dot  # noqa: E402

E, DEV, B, T = ys.E, ys.DEV, ys.B, ys.T
T0 = time.time()
logit = lambda b: math.log(b / (1 - b))
sig = torch.sigmoid


def main():
    K = int(sys.argv[1])
    lr = float(E("YLR", "0.04"))
    chk = [int(c) for c in E("YCHK", "50,150,300,500").split(",")]
    assert all(c % 10 != 1 for c in chk)
    pool = bso.make_pool(K)
    gA, gB_, gL_ = (torch.Generator(device=DEV).manual_seed(s + ys.SEED) for s in (999, 4999, 2024))
    sys.path.insert(0, os.path.join(os.environ["SCRATCH"], "swin_long24/code/optimizer/bench/third_party/soap"))
    from soap import SOAP
    p = {k: v.clone().requires_grad_(True) for k, v in ys.init(ys.SEED).items()}
    names = list(p.keys())
    opt = SOAP(list(p.values()), lr=lr, betas=(0.9, 0.95), weight_decay=0.0, precondition_frequency=10)
    gen = torch.Generator(device=DEV).manual_seed(31337)
    dprev = None
    print("DGAP loss=%s lr=%g K=%d floor %.4f" % (ys.LOSS, lr, K, ys.FLOOR), flush=True)
    for k in range(1, max(chk) + 1):
        x, y = pool[0][(k - 1) * B:k * B], pool[1][(k - 1) * B:k * B]
        for g in opt.param_groups:
            g["lr"] = lr * (1 - (k - 1) / K)
        th = {kk: v.detach().clone() for kk, v in p.items()}
        prev = {kk: (opt.state[v]["exp_avg"].clone(), opt.state[v]["exp_avg_sq"].clone()) if v in opt.state and "exp_avg" in opt.state[v] else None
                for kk, v in p.items()}
        opt.zero_grad()
        ys.loss_fn(ys.fwd(p, x), y).backward()
        gB = {kk: v.grad.detach().clone() for kk, v in p.items()}
        opt.step()
        dact = {kk: p[kk].detach() - th[kk] for kk in names}
        if k not in chk:
            dprev = dact
            continue
        lrk = lr * (1 - (k - 1) / K)
        xA, yA = ys.draw(2048, gA)
        xB, yB = ys.draw(2048, gB_)
        xL, yL = ys.draw(1024, gL_)
        info = {}
        for kk, v in p.items():
            stt = opt.state[v]
            Q = stt["Q"]
            Gr = soap_rot(gB[kk], Q)
            mp, vp = prev[kk]
            info[kk] = (Q, Gr, mp, vp, stt["step"])

        def d_of(h):
            out = {}
            for i, kk in enumerate(names):
                Q, Gr, mp, vp, t = info[kk]
                s_, b1, b2, ep = torch.exp(h[i, 0]), sig(h[i, 1]), sig(h[i, 2]), torch.exp(h[i, 3])
                m = b1 * mp + (1 - b1) * Gr
                vv = b2 * vp + (1 - b2) * Gr ** 2
                bc = torch.sqrt(1 - b2 ** t) / (1 - b1 ** t)
                out[kk] = -soap_back(s_ * lrk * bc * m / (torch.sqrt(vv) + ep), Q)
            return out

        h0 = torch.tensor([[0.0, logit(0.9), logit(0.95), math.log(1e-8)] for _ in names], device=DEV)
        with torch.no_grad():
            d0 = d_of(h0)
            err = math.sqrt(sum(float(((d0[kk] - dact[kk]) ** 2).sum()) for kk in names) / sum(float((dact[kk] ** 2).sum()) for kk in names))
        JB = lambda d: loss_on({kk: th[kk] + d[kk] for kk in names}, xB, yB)
        L0B = loss_on(th, xB, yB)
        print("k=%d  reproduction rel. error %.2e %s  Jbar_B(theta)=%.5f  SOAP decrease %.4e  [%.0fs]"
              % (k, err, "OK" if err < 1e-3 else "FAIL", L0B, L0B - JB(dact), time.time() - T0), flush=True)
        if err >= 1e-3:
            continue
        # solve min_h Jbar_A(theta + d(h)) (Adam on h; mini-batches of set A)
        h = h0.clone().requires_grad_(True)
        oh = torch.optim.Adam([h], lr=0.02)
        hist = []
        for it in range(300):
            idx = torch.randint(0, xA.shape[0], (512,), device=DEV)
            d = d_of(h)
            loss = ys.loss_fn(ys.fwd({kk: th[kk] + d[kk] for kk in names}, xA[idx]), yA[idx])
            oh.zero_grad()
            loss.backward()
            oh.step()
            with torch.no_grad():                   # keep d(h) in R every iteration: rescale all rate factors onto the edge
                rr_ = rate(th, d_of(h), xA[:256])  # (exact along the ray: the rates are 1-homogeneous in d, d linear in the rate factors)
                if not math.isfinite(rr_) or not bool(torch.isfinite(h).all()) or not math.isfinite(float(loss)):
                    print("   SOLVE FAILED at iteration %d: rate %s loss %s" % (it, rr_, float(loss)), flush=True)
                    break
                if rr_ > 0.999:
                    h[:, 0] -= math.log(rr_ / 0.999)
                hist.append((float(loss), rr_))
        print("   solve: training-set-A loss at iterations 0/100/200/last: %s" % " ".join("%.4f(r%.2f)" % hist[i_] for i_ in (0, min(100, len(hist) - 1), min(200, len(hist) - 1), len(hist) - 1)), flush=True)
        with torch.no_grad():
            dF = d_of(h)
            r_ = rate(th, dF, xA)
            edge = r_ > 0.999
            if edge:
                dF = {kk: v * (0.999 / r_) for kk, v in dF.items()}
        hs = h.detach()
        print("   family best d_F: Jbar_B decrease %.4e (x%.2f of SOAP's)  rate %.3f%s"
              % (L0B - JB(dF), (L0B - JB(dF)) / max(L0B - JB(dact), 1e-30), r_, "  EDGE ACTIVE (scaled to 0.999)" if edge else ""), flush=True)
        print("   per tensor: name  s*  beta1*  beta2*  eps*   | measured chi (pooled, bias-corrected m_prev)", flush=True)
        for i, kk in enumerate(names):
            Q, Gr, mp, vp, t = info[kk]
            chi = float("nan")
            if t > 1:
                nu = Gr - mp / (1 - 0.9 ** (t - 1))
                # reading noise from the batch halves
                Bh = B // 2
                ga = grad_on(th, x[:Bh], y[:Bh])[kk]
                gb = grad_on(th, x[Bh:], y[Bh:])[kk]
                s2 = (soap_rot(ga, Q) - soap_rot(gb, Q)) ** 2 / 4
                chi = max(0.0, 1 - float(s2.sum()) / max(float((nu ** 2).sum()), 1e-30))
            print("     %-8s %8.3g %7.3f %7.3f %8.2g | %.3f" % (kk, math.exp(hs[i, 0]), float(sig(hs[i, 1])), float(sig(hs[i, 2])),
                                                           math.exp(hs[i, 3]), chi), flush=True)
        # named candidates
        gL = big_grad(th, xL, yL)
        cand = {}
        samples = []
        for _ in range(8):
            q = {kk: v.detach().requires_grad_(True) for kk, v in th.items()}
            idx = torch.randperm(xL.shape[0], device=DEV)[:256]
            z = ys.fwd(q, xL[idx])
            sv = bso.sampled_vector(z.detach(), gen)
            samples.append(dict(zip(names, torch.autograd.grad((z * sv).sum() / (256 * T), list(q.values())))))
        Tt, NOI, KD, Mp = {}, {}, {}, {}
        for i, kk in enumerate(names):
            Q, Gr, mp, vp, t = info[kk]
            lam = sum((256 * T) * soap_rot(s_[kk], Q) ** 2 for s_ in samples) / len(samples)
            tol = max(p[kk].shape) * torch.finfo(lam.dtype).eps * float(lam.max())
            inv = torch.where(lam > tol, 1 / lam.clamp_min(1e-30), torch.zeros_like(lam))
            Tt[kk] = soap_back(lam * soap_rot(dprev[kk], Q), Q) if dprev is not None else torch.zeros_like(th[kk])
            stt = opt.state[p[kk]]
            P = lrk * math.sqrt(1 - 0.95 ** t) / (1 - 0.9 ** t) / (stt["exp_avg_sq"].sqrt() + 1e-8)
            NOI[kk] = -soap_back(P * soap_rot(gL[kk] - gB[kk], Q), Q)
            KD[kk] = -soap_back(inv * soap_rot(gL[kk], Q), Q)
            Mp[kk] = (Q, inv)
        Minv = lambda r_: {kk: soap_back(Mp[kk][1] * soap_rot(r_[kk], Mp[kk][0]), Mp[kk][0]) for kk in r_}
        pc2 = cg(th, xL, gL, iters=2, Minv=Minv, snaps=(2,))[2][0]
        OFF = {kk: pc2[kk] - KD[kk] for kk in names}
        # reference stand-in: the better on set A of (large-batch minimiser in R) and (2-iteration PCG on g_L at its best
        # multiple in R); both computed from 1024 fresh sequences the step never saw.  A STAND-IN for the best step: d_ref.
        dref_a = ceiling(th, xL, yL)
        rpc = rate(th, pc2, xA)
        gridp = [(0.999 / rpc if rpc > 0 else 10.0) * 10 ** (-3 * (1 - i_ / 24)) for i_ in range(25)]
        JA = lambda d: loss_on({kk: th[kk] + d[kk] for kk in names}, xA, yA)
        valsp = [JA({kk: s * pc2[kk] for kk in names}) for s in gridp]
        sp = gridp[min(range(25), key=lambda i_: valsp[i_])]
        dref_b = {kk: sp * pc2[kk] for kk in names}
        dref, which = (dref_a, "large-batch minimiser") if JA(dref_a) <= JA(dref_b) else (dref_b, "PCG-2 on g_L at best multiple")
        r = {kk: dref[kk] - dF[kk] for kk in names}
        cols = []
        for i in range(len(names)):
            for j in range(4):
                e = torch.zeros_like(hs)
                e[i, j] = 1.0
                _, col = jvp(d_of, (hs,), (e,))
                cols.append(col)
        xs = xA[:256]
        GS = [Gv(th, xs, c) for c in cols]
        M = torch.tensor([[dot(ci, gj) for gj in GS] for ci in cols], dtype=torch.float64)
        Gr_ = Gv(th, xs, r)
        bvec = torch.tensor([dot(ci, Gr_) for ci in cols], dtype=torch.float64)
        c = torch.linalg.lstsq(M + 1e-12 * torch.eye(M.shape[0], dtype=torch.float64) * M.diagonal().abs().max(), bvec).solution
        rp = {kk: r[kk] - sum(float(c[n]) * cols[n][kk] for n in range(len(cols))) for kk in names}
        Gnorm = lambda v: dot(v, Gv(th, xs, v))
        share = Gnorm(rp) / max(Gnorm(r), 1e-30)
        val1 = JB(dF) - JB({kk: dF[kk] + rp[kk] for kk in names})
        rr = rate(th, rp, xA)
        grid = [(0.999 / rr if rr > 0 else 10.0) * 10 ** (-3 * (1 - i_ / 24)) for i_ in range(25)]
        vals = [JB({kk: dF[kk] + s * rp[kk] for kk in names}) for s in grid]
        ib = min(range(len(grid)), key=lambda i_: vals[i_])
        print("   d_ref (%s, a stand-in): Jbar_B decrease %.4e (x%.2f of SOAP's)"
              % (which, L0B - JB(dref), (L0B - JB(dref)) / max(L0B - JB(dact), 1e-30)), flush=True)
        print("   out-of-span residual: G-norm share %.3f ; one-step value of adding it %.4e ; at best multiple %.2g in R %.4e"
              % (share, val1, grid[ib], JB(dF) - vals[ib]), flush=True)
        GR = Gv(th, xs, rp)
        nr = math.sqrt(max(dot(rp, GR), 1e-30))
        for nm, cv in (("T", Tt), ("OFF", OFF), ("NOI", NOI)):
            nc = math.sqrt(max(Gnorm(cv), 1e-30))
            print("   overlap (G-norm cosine) of residual with %-3s: %+.3f" % (nm, dot(cv, GR) / (nr * nc)), flush=True)
        dprev = dact
    print("DONE %.0fs" % (time.time() - T0), flush=True)


if __name__ == "__main__":
    main()
