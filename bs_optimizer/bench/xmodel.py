#!/usr/bin/env python
"""xmodel.py -- MEASURE-ONLY: why does SOAP work?  A per-direction account of SOAP's step against the best step (BEST_STEP §7).

Model [truncations, stated]: order 1 in the outputs (Gauss-Newton), diagonal in SOAP's basis (one scalar per weight-basis
direction k, not a kernel mode), the batch reading of direction k is g_k + xi_k with E xi = 0, Var xi = s2_k.  Then for a step
d_k = -a_k * ghat_k the expected change of the full-data loss (Theorem 9: expected loss = loss at the conditional mean) is
    E dL_k = -a_k gbar_k^2 + 0.5 lam_k a_k^2 v_k ,   v_k = gbar_k^2 + s2_k
best a_k* = chi_k / lam_k with chi_k = gbar_k^2 / v_k (Theorem 12's shrinkage with the order-1 operator), attaining
    E dL_k* = -0.5 chi_k gbar_k^2 / lam_k  =: -w_k   (the attainable decrease of direction k)
and a step of size a_k = x_k a_k* attains the fraction e_k = 2 x_k - x_k^2 of it.  SOAP's a_k = step_size / (sqrt(v_soap_k)+eps).

Estimates at each checkpoint (state theta before SOAP's step k; k % 20 == 5, never a refresh step), published SOAP:
  32 independent batches of the training batch size from fresh data: gbar = their mean gradient (1024 sequences);
  s2 = per-direction variance of one batch's gradient (31 dof); gbar^2 corrected: gbar_L^2 - s2/32 (clipped at 0);
  lam = Gauss-Newton diagonal in SOAP's basis: mean over the 32 batches of N * (Q^T g_sampled Q)^2 (sampled outputs).
Reported:
  A. distribution of x over directions, weighted by w: quantiles; share of w with x > 2 (the step raises the loss there) and
     x < 0.5; efficiency E = sum w e(x) / sum w; slopes of log s2 vs log lam, log gbar^2 vs log lam, log x vs log lam
     (w-weighted least squares): how the quantities scale together, i.e. why one global rate and 1/sqrt(v) work or not.
  B. validation on 2048 fresh sequences (measured real-loss decrease) against the model, for three steps:
     raw   d = -a * ghat (SOAP's sizes on this step's batch gradient, no momentum)
     act   SOAP's actual step (momentum)
     diagopt  d = -a* * ghat (the DIAGONAL MODEL's optimum; a stand-in, NOT the best step)
     model columns: 'diag' = sum_k [gbar_k d_k + 0.5 lam_k d_k^2]; 'GN' = gbar.d + 0.5 d^T G d (full Gauss-Newton on 512 fresh
     sequences, Jacobian-vector products) -- separates the diagonal truncation from the order-1 truncation.
  C. memory: per tensor and in total, |m - gbar|^2 against |ghat - gbar|^2 (error of SOAP's average against the raw reading)
     and the component of (m - gbar) along gbar (bias, i.e. staleness).
Usage: xmodel.py K   env YLOSS YLR YCHK
"""
import math
import os
import sys
import time

import torch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yardstick_seq as ys  # noqa: E402
import bso  # noqa: E402
from diag import soap_rot  # noqa: E402
from stepgap import soap_back, loss_on, Gv, dot  # noqa: E402

E, DEV, B, T = ys.E, ys.DEV, ys.B, ys.T
T0 = time.time()


def wquant(x, w, qs):
    o = torch.argsort(x)
    xs, ws = x[o], w[o]
    c = torch.cumsum(ws, 0) / ws.sum()
    return [float(xs[min(int(torch.searchsorted(c, torch.tensor(q, device=c.device, dtype=c.dtype))), len(xs) - 1)]) for q in qs]


def wslope(lx, ly, w):
    w = w / w.sum()
    mx, my = (w * lx).sum(), (w * ly).sum()
    return float((w * (lx - mx) * (ly - my)).sum() / (w * (lx - mx) ** 2).sum().clamp_min(1e-30))


def main():
    K = int(sys.argv[1])
    lr = float(E("YLR", "0.02"))
    chk = [int(c) for c in E("YCHK", "25,65,105,205,305,405,505").split(",")]
    assert all(c % 10 != 1 for c in chk)
    pool = bso.make_pool(K)
    gS, gF = torch.Generator(device=DEV).manual_seed(2024 + ys.SEED), torch.Generator(device=DEV).manual_seed(999 + ys.SEED)
    sys.path.insert(0, os.path.join(os.environ["SCRATCH"], "swin_long24/code/optimizer/bench/third_party/soap"))
    from soap import SOAP
    p = {k: v.clone().requires_grad_(True) for k, v in ys.init(ys.SEED).items()}
    names = list(p.keys())
    opt = SOAP(list(p.values()), lr=lr, betas=(0.9, 0.95), weight_decay=0.0, precondition_frequency=10)
    gen = torch.Generator(device=DEV).manual_seed(31337)
    print("XMODEL published SOAP loss=%s lr=%g K=%d floor %.4f" % (ys.LOSS, lr, K, ys.FLOOR), flush=True)
    for k in range(1, max(chk) + 1):
        x, y = pool[0][(k - 1) * B:k * B], pool[1][(k - 1) * B:k * B]
        for g in opt.param_groups:
            g["lr"] = lr * (1 - (k - 1) / K)
        th = {kk: v.detach().clone() for kk, v in p.items()}
        opt.zero_grad()
        ys.loss_fn(ys.fwd(p, x), y).backward()
        gB = {kk: v.grad.detach().clone() for kk, v in p.items()}
        opt.step()
        if k not in chk:
            continue
        dact = {kk: p[kk].detach() - th[kk] for kk in names}
        lrk = lr * (1 - (k - 1) / K)
        # 32 fresh batches of the training size: gradients and sampled-output gradients
        gs, ss_ = [], []
        for _ in range(32):
            xb, yb = ys.draw(B, gS)
            q = {kk: v.detach().requires_grad_(True) for kk, v in th.items()}
            z = ys.fwd(q, xb)
            gs.append(dict(zip(names, torch.autograd.grad(ys.loss_fn(z, yb), list(q.values()), retain_graph=True))))
            sv = bso.sampled_vector(z.detach(), gen)
            ss_.append(dict(zip(names, torch.autograd.grad((z * sv).sum() / (B * T), list(q.values())))))
        xF, yF = ys.draw(2048, gF)
        cols = {n: [] for n in ("gb2", "s2", "lam", "a", "ghat", "m")}
        raw, best = {}, {}
        mem = []
        for kk, v in p.items():
            stt = opt.state[v]
            Q, t = stt["Q"], stt["step"]
            R = lambda X: soap_rot(X, Q)
            G = torch.stack([R(g[kk]) for g in gs])                 # 32 x shape, in SOAP's basis
            gL = G.mean(0)
            s2 = G.var(0, unbiased=True)                            # variance of ONE batch's gradient
            gb2 = (gL ** 2 - s2 / 32).clamp_min(0)
            lam = torch.stack([(B * T) * R(s_[kk]) ** 2 for s_ in ss_]).mean(0)
            a = lrk * math.sqrt(1 - 0.95 ** t) / (1 - 0.9 ** t) / (stt["exp_avg_sq"].sqrt() + 1e-8)
            gh = R(gB[kk])
            m = stt["exp_avg"] / (1 - 0.9 ** t)                     # bias-corrected first moment SOAP used (projected basis)
            chi = gb2 / (gb2 + s2).clamp_min(1e-30)
            tol = max(v.shape) * torch.finfo(lam.dtype).eps * float(lam.max())
            astar = torch.where(lam > tol, chi / lam.clamp_min(1e-30), torch.zeros_like(lam))
            raw[kk] = -soap_back(a * gh, Q)
            best[kk] = -soap_back(astar * gh, Q)
            for n, val in (("gb2", gb2), ("s2", s2), ("lam", lam), ("a", a), ("ghat", gh), ("m", m)):
                cols[n].append(val.reshape(-1))
            e_raw = float(((gh - gL) ** 2).sum())
            e_m = float(((m - gL) ** 2).sum())
            bias = float(((m - gL) * gL).sum() / max(float((gL ** 2).sum()) ** 0.5, 1e-30))
            mem.append((kk, e_raw, e_m, bias))
        C = {n: torch.cat(c).double() for n, c in cols.items()}
        v_ = C["gb2"] + C["s2"]
        ok = (C["lam"] > 0) & (C["gb2"] > 0)
        chi = C["gb2"] / v_.clamp_min(1e-300)
        w = torch.where(ok, 0.5 * chi * C["gb2"] / C["lam"].clamp_min(1e-300), torch.zeros_like(chi))
        xx = torch.where(ok, C["a"] * C["lam"] / chi.clamp_min(1e-300), torch.zeros_like(chi))
        e = 2 * xx - xx ** 2
        Wt = float(w.sum())
        qs = wquant(xx[ok], w[ok], (0.1, 0.25, 0.5, 0.75, 0.9))
        print("k=%d  attainable expected decrease (model) %.4e ; SOAP-size efficiency E %.3f ; x quantiles(w) 10/25/50/75/90%%: %s ; share of w with x>2 %.3f, x<0.5 %.3f  [%.0fs]"
              % (k, Wt, float((w * e).sum()) / Wt, " ".join("%.3g" % q_ for q_ in qs), float(w[xx > 2].sum()) / Wt, float(w[(xx < 0.5) & ok].sum()) / Wt, time.time() - T0), flush=True)
        lx = torch.log(C["lam"][ok])
        print("   w-weighted slopes vs log lam: log s2 %.2f ; log gbar^2 %.2f ; log x %.2f ; log chi %.2f"
              % (wslope(lx, torch.log(C["s2"][ok].clamp_min(1e-300)), w[ok]), wslope(lx, torch.log(C["gb2"][ok]), w[ok]),
                 wslope(lx, torch.log(xx[ok].clamp_min(1e-300)), w[ok]), wslope(lx, torch.log(chi[ok].clamp_min(1e-300)), w[ok])), flush=True)
        # B. validation
        L0 = loss_on(th, xF, yF)
        gLw = {}
        for kk in names:
            gLw[kk] = sum(g[kk] for g in gs) / 32
        for nm, d in (("raw", raw), ("act", dact), ("diagopt", best)):
            meas = L0 - loss_on({kk: th[kk] + d[kk] for kk in names}, xF, yF)
            pd = []
            for kk, v in p.items():
                Q = opt.state[v]["Q"]
                dr = soap_rot(d[kk], Q)
                Gq = torch.stack([soap_rot(g[kk], Q) for g in gs]).mean(0)
                lam = torch.stack([(B * T) * soap_rot(s_[kk], Q) ** 2 for s_ in ss_]).mean(0)
                pd.append(float((Gq * dr + 0.5 * lam * dr ** 2).sum()))
            diagm = -sum(pd)
            gnm = -(dot(gLw, d) + 0.5 * dot(d, Gv(th, xF[:512], d)))
            print("   validation %-4s measured decrease %+.4e | model diag %+.4e | model GN %+.4e" % (nm, meas, diagm, gnm), flush=True)
        tr, tm = sum(r[1] for r in mem), sum(r[2] for r in mem)
        print("   memory: |m-gbar|^2 / |ghat-gbar|^2 = %.3f (total) ; per tensor: %s" % (tm / max(tr, 1e-30), " ".join("%s:%.2f/%+.2g" % (r[0], r[2] / max(r[1], 1e-30), r[3]) for r in mem)), flush=True)
    print("DONE %.0fs" % (time.time() - T0), flush=True)


if __name__ == "__main__":
    main()
