#!/usr/bin/env python
"""stepgap.py -- MEASURE-ONLY: where is the per-step gain lost?  At states along a published-SOAP run (best rate), compare the
one-step decrease of the REAL loss on 2048 fresh sequences (unbiased full-data estimate, all orders) for candidate steps.

Candidates at state theta (before SOAP's step k; checkpoints never on a SOAP refresh step):
  soap_act   SOAP's actual step (momentum, its own scale)
  soapP_b    -P g_B      SOAP's per-direction step size P (its basis, 1/(sqrt v + eps), its rate) on the batch gradient (no momentum)
  soapP_L    -P g_L      the same preconditioner on the gradient of a LARGE batch (1024 sequences): the noise a perfect memory removes
  kdiag_L    -Q diag(1/lambda) Q^T g_L   Gauss-Newton diagonal in SOAP's basis (lambda from 8 sampled-output readings on the large
             batch), pseudo-inverse with the standard rank tolerance (DESIGN O1)
  gn_L       -G^+ g_L    exact Gauss-Newton on the large batch: conjugate gradients from 0 (stays in range(G): least norm), JVP/VJP
  ceil       real-loss minimiser on the large batch from theta, Adam inner solve, each iterate kept inside the linearised region of
             convergence (max linearised source rate of the total move <= 0.999; DESIGN O5/O6 rates, on the large batch)
For each direction u: 'own' = decrease at the step as given (soap_act, soapP_b only); 'best' = decrease at the best multiple s of u on
the fresh set, s in (0, 0.999/rate(u)) (inside the linearised region); 'free' = the same with s up to 10x that (outside allowed).
Printed: decreases and their ratio to soap_act's own decrease.
Usage: stepgap.py K   env: YLOSS YLR (SOAP's best rate) YCHK (comma list of checkpoints, each % 10 not 1)
"""
import math
import os
import sys
import time

import torch
from torch.func import jvp, vjp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yardstick_seq as ys  # noqa: E402
import series  # noqa: E402
import bso  # noqa: E402
from diag import soap_rot  # noqa: E402

E, DEV, B, T, O = ys.E, ys.DEV, ys.B, ys.T, ys.O
T0 = time.time()


def soap_back(X, Q):
    for mat in Q:
        if len(mat) > 0:
            X = torch.tensordot(X, mat, dims=[[0], [1]])
        else:
            X = X.permute(list(range(1, X.dim())) + [0])
    return X


def grad_on(p, x, y):
    q = {k: v.detach().requires_grad_(True) for k, v in p.items()}
    return dict(zip(q.keys(), torch.autograd.grad(ys.loss_fn(ys.fwd(q, x), y), list(q.values()))))


def chunks(x, y, n=128):
    for i in range(0, x.shape[0], n):
        yield x[i:i + n], y[i:i + n]


def loss_on(p, x, y):
    with torch.no_grad():
        tot, cnt = 0.0, 0
        for xc, yc in chunks(x, y):
            tot += float(ys.loss_fn(ys.fwd(p, xc), yc)) * xc.shape[0]
            cnt += xc.shape[0]
        return tot / cnt


def big_grad(p, x, y):
    out = None
    for xc, yc in chunks(x, y):
        g = grad_on(p, xc, yc)
        out = {k: v * xc.shape[0] for k, v in g.items()} if out is None else {k: out[k] + v * xc.shape[0] for k, v in g.items()}
    return {k: v / x.shape[0] for k, v in out.items()}


def Gv(p, x, v):
    """Gauss-Newton product (1/N) Psi^T H Psi v over the large batch (N = points)."""
    out, N = None, x.shape[0] * T
    for xc, _ in chunks(x, x):
        f = lambda q: ys.fwd(q, xc)
        z, dz = jvp(f, (p,), (v,))
        if ys.LOSS == "mse":
            hz = dz
        else:
            pr = torch.softmax(z, -1)
            hz = pr * dz - pr * (pr * dz).sum(-1, keepdim=True)
        _, pull = vjp(f, p)
        g = pull(hz)[0]
        out = g if out is None else {k: out[k] + g[k] for k in g}
    return {k: v_ / N for k, v_ in out.items()}


dot = lambda a, b: sum(float((a[k] * b[k]).sum()) for k in a)
axpy = lambda al, a, b: {k: al * a[k] + b[k] for k in a}


def cg(p, x, g, iters=250, Minv=None, snaps=(1, 2, 4, 8, 16, 32, 64, 128, 250)):
    """(Preconditioned) conjugate gradients for G d = -g from d = 0, G and g on the SAME set x (audit 1).  Without Minv the
    iterates stay in the Krylov space of G on g, inside range(G) when g is (least norm).  Returns {iteration: (d, rel. residual)}."""
    M = Minv if Minv is not None else (lambda r: {k: v.clone() for k, v in r.items()})
    d = {k: torch.zeros_like(v) for k, v in g.items()}
    r = {k: -v for k, v in g.items()}
    z = M(r)
    q = {k: v.clone() for k, v in z.items()}
    rz, r0 = dot(r, z), dot(r, r)
    out = {}
    for it in range(1, iters + 1):
        Gq = Gv(p, x, q)
        qGq = dot(q, Gq)
        if qGq <= 0:
            break
        al = rz / qGq
        d = axpy(al, q, d)
        r = axpy(-al, Gq, r)
        rn = dot(r, r)
        if it in snaps:
            out[it] = ({k: v.clone() for k, v in d.items()}, math.sqrt(rn / r0))
        z = M(r)
        rzn = dot(r, z)
        q = axpy(rzn / rz, q, z)
        rz = rzn
    if it not in out:
        out[it] = ({k: v.clone() for k, v in d.items()}, math.sqrt(rn / r0))
    return out


def rate(p, u, x, who=None):
    with torch.no_grad():
        mx, per = 0.0, None
        for xc, _ in chunks(x, x, 256):
            _, r = series.taylor({k: v.double() for k, v in p.items()}, {k: v.double() for k, v in u.items()}, xc, 1)
            rr = series.LAST["rates"]
            per = rr if per is None else [max(a_, b_) for a_, b_ in zip(per, rr)]
            mx = max(mx, r)
        if who is not None:
            who.append(per)
        return mx


def line(p, u, x, y, smax):
    grid = [smax * 10 ** (-4 * (1 - i / 24)) for i in range(25)]
    vals = [loss_on({k: p[k] + s * u[k] for k in p}, x, y) for s in grid]
    i = min(range(len(grid)), key=lambda j: vals[j])
    return grid[i], vals[i], ("lo" if i == 0 else ("hi" if i == len(grid) - 1 else ""))


def ceiling(p, xL, yL, iters=1500):
    best_v, best_d = float("inf"), None
    for lr in (1e-3, 3e-3, 1e-2):
        q = {k: v.detach().clone().requires_grad_(True) for k, v in p.items()}
        opt = torch.optim.Adam(list(q.values()), lr=lr)
        for it in range(iters):
            xc_i = torch.randint(0, xL.shape[0], (256,), device=DEV)
            opt.zero_grad()
            ys.loss_fn(ys.fwd(q, xL[xc_i]), yL[xc_i]).backward()
            opt.step()
            if it % 10 == 9:
                with torch.no_grad():
                    dlt = {k: q[k] - p[k] for k in p}
                    r = rate(p, dlt, xL[:256])
                    if r > 0.999:
                        for k in p:
                            q[k].copy_(p[k] + dlt[k] * (0.999 / r))
        with torch.no_grad():
            dlt = {k: q[k].detach() - p[k] for k in p}
            r = rate(p, dlt, xL)
            if r > 0.999:
                dlt = {k: v * (0.999 / r) for k, v in dlt.items()}
            v = loss_on({k: p[k] + dlt[k] for k in p}, xL, yL)
            if v < best_v:
                best_v, best_d = v, dlt
    return best_d


def main():
    K = int(sys.argv[1])
    lr = float(E("YLR", "0.02"))
    chk = [int(c) for c in E("YCHK", "50,150,300,500").split(",")]
    pool = bso.make_pool(K)
    gl, gf = torch.Generator(device=DEV).manual_seed(2024 + ys.SEED), torch.Generator(device=DEV).manual_seed(999 + ys.SEED)
    sys.path.insert(0, os.path.join(os.environ["SCRATCH"], "swin_long24/code/optimizer/bench/third_party/soap"))
    from soap import SOAP
    p = {k: v.clone().requires_grad_(True) for k, v in ys.init(ys.SEED).items()}
    names = list(p.keys())
    opt = SOAP(list(p.values()), lr=lr, betas=(0.9, 0.95), weight_decay=0.0, precondition_frequency=10)
    gen = torch.Generator(device=DEV).manual_seed(31337)
    print("STEPGAP loss=%s lr=%g K=%d floor %.4f" % (ys.LOSS, lr, K, ys.FLOOR), flush=True)
    for k in range(1, max(chk) + 1):
        x, y = pool[0][(k - 1) * B:k * B], pool[1][(k - 1) * B:k * B]
        for g in opt.param_groups:
            g["lr"] = lr * (1 - (k - 1) / K)
        th = {kk: v.detach().clone() for kk, v in p.items()}
        opt.zero_grad()
        ys.loss_fn(ys.fwd(p, x), y).backward()
        opt.step()
        if k not in chk:
            continue
        xL, yL = ys.draw(1024, gl)
        xF, yF = ys.draw(2048, gf)
        dir_ = {}
        dir_["soap_act"] = {kk: p[kk].detach() - th[kk] for kk in names}
        gB = grad_on(th, x, y)
        gL = big_grad(th, xL, yL)
        t_ = None
        PgB, PgL, Kd, Minv_parts = {}, {}, {}, {}
        samples = []
        for _ in range(8):
            q = {kk: v.detach().requires_grad_(True) for kk, v in th.items()}
            sv = None
            idx = torch.randperm(xL.shape[0], device=DEV)[:256]
            z = ys.fwd(q, xL[idx])
            sv = bso.sampled_vector(z.detach(), gen)
            samples.append((dict(zip(names, torch.autograd.grad((z * sv).sum() / (256 * T), list(q.values())))), 256 * T))
        for kk, v in p.items():
            stt = opt.state[v]
            Q = stt["Q"]
            t_ = stt["step"]
            ss = lr * (1 - (k - 1) / K) * math.sqrt(1 - 0.95 ** t_) / (1 - 0.9 ** t_)
            P = ss / (stt["exp_avg_sq"].sqrt() + 1e-8)
            R = lambda X: soap_rot(X, Q)
            Bk = lambda X: soap_back(X, Q)
            PgB[kk] = -Bk(P * R(gB[kk]))
            PgL[kk] = -Bk(P * R(gL[kk]))
            lam = sum(N_ * R(s_[kk]) ** 2 for s_, N_ in samples) / len(samples)
            tol = max(v.shape) * torch.finfo(lam.dtype).eps * float(lam.max())
            Kd[kk] = -Bk(torch.where(lam > tol, R(gL[kk]) / lam.clamp_min(1e-30), torch.zeros_like(lam)))
            Minv_parts[kk] = (Q, torch.where(lam > tol, 1 / lam.clamp_min(1e-30), torch.zeros_like(lam)))
        dir_["soapP_b"], dir_["soapP_L"], dir_["kdiag_L"] = PgB, PgL, Kd
        Minv = lambda r_: {kk: soap_back(Minv_parts[kk][1] * soap_rot(r_[kk], Minv_parts[kk][0]), Minv_parts[kk][0]) for kk in r_}
        res_note = []
        for it_, (d_, rs_) in cg(th, xL, gL).items():
            dir_["gn_it%d" % it_] = d_
            res_note.append("cg%d:%.2g" % (it_, rs_))
        for it_, (d_, rs_) in cg(th, xL, gL, iters=64, Minv=Minv, snaps=(1, 2, 4, 8, 16, 32, 64)).items():
            dir_["pcg_it%d" % it_] = d_
            res_note.append("pcg%d:%.2g" % (it_, rs_))
        for it_, (d_, rs_) in cg(th, x, gB, iters=8, Minv=Minv, snaps=(1, 2, 4, 8)).items():   # practical: training batch only
            dir_["pcgB_it%d" % it_] = d_
            res_note.append("pcgB%d:%.2g" % (it_, rs_))
        dir_["lbmin"] = ceiling(th, xL, yL)     # large-batch minimiser in R, chosen on xL, scored on fresh data (audit 3)
        L0 = loss_on(th, xF, yF)
        base = L0 - loss_on({kk: th[kk] + dir_["soap_act"][kk] for kk in names}, xF, yF)
        print("k=%d  fresh loss %.4f (over floor %.3f)  SOAP actual decrease %.3e%s  residuals %s  [%.0fs]"
              % (k, L0, L0 / ys.FLOOR, base, "  (SOAP DECREASE <= 0: RATIOS MEANINGLESS)" if base <= 0 else "", " ".join(res_note), time.time() - T0), flush=True)
        for name, u in dir_.items():
            who = []
            r = rate(th, u, xF, who)             # R on the set the decrease is scored on (audit 2)
            tags = ["%s%d" % (n_, b_) for b_ in range(ys.NB) for n_ in ("LNa", "smx", "LNm", "tanh")] + ["LNf"]
            top3 = sorted(zip(who[0], tags), reverse=True)[:3]
            smax = 0.999 / r if r > 0 else 1e3
            own = (L0 - loss_on({kk: th[kk] + u[kk] for kk in names}, xF, yF)) if name in ("soap_act", "soapP_b", "lbmin") else float("nan")
            s_in, v_in, h_in = line(th, u, xF, yF, smax)
            s_fr, v_fr, h_fr = line(th, u, xF, yF, 10 * smax)
            print("   %-9s rate(u) %8.3g | own %10.3e (x%5.2f) | best in R %10.3e (x%5.2f) at s=%.2g%s | free %10.3e (x%5.2f) at s=%.2g%s | top sources %s"
                  % (name, r, own, own / base, L0 - v_in, (L0 - v_in) / base, s_in, h_in, L0 - v_fr, (L0 - v_fr) / base, s_fr, h_fr, " ".join("%s:%.3g" % (t_, v_) for v_, t_ in top3)),
                  flush=True)
    print("DONE %.0fs" % (time.time() - T0), flush=True)


if __name__ == "__main__":
    main()
