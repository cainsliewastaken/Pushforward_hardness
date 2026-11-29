#!/usr/bin/env python
"""diag.py -- MEASURE-ONLY readouts along published SOAP / Adam runs on the bso bench (DESIGN.md; nothing in the run changes).

At checkpoints k = 5, 25, 45, ... (k % 20 == 5: never a SOAP basis-refresh step), with p the weights before step k and d the step the
optimizer actually took:
  edge_lin  max_s r_s(d), linearised source rate of the actual step (series.taylor, k=1): 1 = the step reaches the edge of R
            (batch estimate; DESIGN O5/O6)
  edge_rt   1/radius from the order-8 root test on the batch read-out coefficients along d (finite-k estimate)
  s_best    the multiple s of the actual step minimising the REAL loss on 1024 fresh sequences (all orders, unbiased full-data
            estimate), s restricted to (0, min(8, 0.999/edge_lin))
  frac      (L(p) - L(p+d)) / (L(p) - L(p + s_best d)) on those fresh sequences: share of the best line improvement obtained
  stab      per basis direction the Gauss-Newton transport factor f_k = 1 - eta p_k lambda_k (eta p_k the optimizer's own
            per-direction step size, lambda_k from 4 sampled-output readings): gradient-energy shares with f<-1 (bouncing, grows),
            -1<=f<0 (overshoots), f>=0 (does not overshoot); and max eta p lambda  [diagonal in the optimizer's basis: truncation]
  chi       pooled per tensor 1 - sum sigma2 / sum nu2 (DESIGN M3, prior = the optimizer's first moment before the step, no transport),
            gradient-energy-weighted mean over tensors; to compare with the optimizer's fixed 1 - beta1
Usage: diag.py K   env: YLOSS, YDOPT (soap|adam), YLR, YOUT
"""
import json
import math
import os
import sys
import time

import torch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yardstick_seq as ys  # noqa: E402
import series  # noqa: E402
import bso  # noqa: E402

E, DEV, B, T, O = ys.E, ys.DEV, ys.B, ys.T, ys.O
T0 = time.time()


def soap_rot(X, Q):
    for mat in Q:
        if len(mat) > 0:
            X = torch.tensordot(X, mat, dims=[[0], [0]])
        else:
            X = X.permute(list(range(1, X.dim())) + [0])
    return X


def main():
    K = int(sys.argv[1])
    opt_name, lr = E("YDOPT", "soap"), float(E("YLR", "0.02"))
    pool = bso.make_pool(K)
    gf = torch.Generator(device=DEV).manual_seed(999 + ys.SEED)
    XF, YF = ys.draw(1024, gf)                      # fresh sequences, used for nothing else
    p = {k: v.clone().requires_grad_(True) for k, v in ys.init(ys.SEED).items()}
    names = list(p.keys())
    if opt_name == "soap":
        sys.path.insert(0, os.path.join(os.environ["SCRATCH"], "swin_long24/code/optimizer/bench/third_party/soap"))
        from soap import SOAP
        opt = SOAP(list(p.values()), lr=lr, betas=(0.9, 0.95), weight_decay=0.0, precondition_frequency=10)
        b1, b2, eps = 0.9, 0.95, 1e-8
    else:
        opt = torch.optim.Adam(list(p.values()), lr=lr, betas=(0.9, 0.999), eps=1e-8)
        b1, b2, eps = 0.9, 0.999, 1e-8
    gen = torch.Generator(device=DEV).manual_seed(31337)
    out = []
    print("DIAG opt=%s lr=%g loss=%s K=%d floor %.4f" % (opt_name, lr, ys.LOSS, K, ys.FLOOR), flush=True)
    for k in range(1, K + 1):
        x, y = pool[0][(k - 1) * B:k * B], pool[1][(k - 1) * B:k * B]
        for g in opt.param_groups:
            g["lr"] = lr * (1 - (k - 1) / K)
        chk = (k % 20 == 5)
        if chk:
            pold = {kk: v.detach().clone() for kk, v in p.items()}
            def _mp(v):
                s0 = opt.state.get(v, {})
                if "exp_avg" not in s0:
                    return None
                tp = int(s0["step"]) - (0 if opt_name == "adam" else 1)   # updates already folded into exp_avg
                return s0["exp_avg"].clone() / (1 - b1 ** tp) if tp > 0 else None   # bias-corrected (audit S1)
            m_prev = {kk: _mp(v) for kk, v in p.items()}
            Bh = B // 2
            gh = []
            for xh, yh in ((x[:Bh], y[:Bh]), (x[Bh:], y[Bh:])):
                q = {kk: v.detach().requires_grad_(True) for kk, v in pold.items()}
                gh.append(dict(zip(names, torch.autograd.grad(ys.loss_fn(ys.fwd(q, xh), yh), list(q.values())))))
            for _ in range(16):          # audit S2: 16 sampled-output readings
                q = {kk: v.detach().requires_grad_(True) for kk, v in pold.items()}
                z = ys.fwd(q, x)
                sv = bso.sampled_vector(z.detach(), gen)
                gs_ = torch.autograd.grad((z * sv).sum() / (B * T), list(q.values()))
                if _ == 0:
                    samples = [dict(zip(names, gs_))]
                else:
                    samples.append(dict(zip(names, gs_)))
        opt.zero_grad()
        ys.loss_fn(ys.fwd(p, x), y).backward()
        opt.step()
        if not chk:
            continue
        with torch.no_grad():
            d = {kk: (p[kk].detach() - pold[kk]) for kk in names}
            dn = math.sqrt(sum(float((v ** 2).sum()) for v in d.values()))
            if dn == 0:
                continue
            pd = {kk: v.double() for kk, v in pold.items()}
            dd = {kk: v.double() for kk, v in d.items()}
            _, e_lin = series.taylor(pd, dd, x, 1)
            zs, _ = series.taylor(pd, dd, x, 8)
            nk = [float(z_.norm()) for z_ in zs]
            js = list(range(3, 9))
            lx = [math.log(max(nk[j], 1e-300)) for j in js]
            mx, my = sum(js) / len(js), sum(lx) / len(lx)
            slope = sum((j - mx) * (l - my) for j, l in zip(js, lx)) / sum((j - mx) ** 2 for j in js)
            e_rt = math.exp(slope)
            Lf = lambda s: float(ys.loss_fn(ys.fwd({kk: pold[kk] + s * d[kk] for kk in names}, XF), YF))
            top = min(8.0, 0.999 / e_lin) if e_lin > 0 else 8.0
            grid = [top * 10 ** (-3.0 * (1 - i / 44)) for i in range(45)]   # audit S3: down to 1e-3 * top
            if 1.0 < top:
                grid.append(1.0)
            vals = [Lf(s) for s in grid]
            L0, L1 = Lf(0.0), Lf(1.0)
            ib = min(range(len(grid)), key=lambda i: vals[i])
            edge_hit = "lo" if ib == 0 else ("hi" if grid[ib] == max(grid) else "")
            frac = (L0 - L1) / (L0 - vals[ib]) if L0 > vals[ib] else float("nan")
            # per-direction stability and gain in the optimizer's own basis
            Ew = {"bounce": 0.0, "over": 0.0, "ok": 0.0}
            mx_ = 0.0
            chis, chw = [], []
            for kk, v in p.items():
                stt = opt.state[v]
                if opt_name == "soap":
                    Q = stt.get("Q")
                    if Q is None:
                        continue
                    R = lambda X: soap_rot(X, Q)
                    t = stt["step"]
                    ss = lr * (1 - (k - 1) / K) * math.sqrt(1 - b2 ** t) / (1 - b1 ** t)
                    etap = ss / (stt["exp_avg_sq"].sqrt() + eps)
                else:
                    R = lambda X: X
                    t = int(stt["step"])
                    ss = lr * (1 - (k - 1) / K) / (1 - b1 ** t)
                    etap = ss / ((stt["exp_avg_sq"] / (1 - b2 ** t)).sqrt() + eps)
                ra, rb = R(gh[0][kk]), R(gh[1][kk])
                gr = 0.5 * (ra + rb)
                lam = sum((B * T) * R(s_[kk]) ** 2 for s_ in samples) / len(samples)
                f = 1 - etap * lam
                w = gr ** 2
                Ew["bounce"] += float(w[f < -1].sum())
                Ew["over"] += float(w[(f >= -1) & (f < 0)].sum())
                Ew["ok"] += float(w[f >= 0].sum())
                mx_ = max(mx_, float((etap * lam).max()))
                if m_prev[kk] is not None:
                    nu = gr - m_prev[kk]
                    s2 = (ra - rb) ** 2 / 4
                    if float((nu ** 2).sum()) > 0:
                        chis.append(max(0.0, 1 - float(s2.sum()) / float((nu ** 2).sum())))
                        chw.append(float(w.sum()))
            tot = sum(Ew.values()) or 1.0
            chi = sum(c * w_ for c, w_ in zip(chis, chw)) / sum(chw) if chw else float("nan")
            row = dict(k=k, hit=edge_hit, edge_lin=e_lin, edge_rt=e_rt, s_best=grid[ib], frac=frac, L0=L0, L1=L1, Lbest=vals[ib],
                       bounce=Ew["bounce"] / tot, over=Ew["over"] / tot, ok=Ew["ok"] / tot, max_etaplam=mx_, chi=chi, dnorm=dn)
            out.append(row)
            print("k=%4d edge_lin %.3f edge_rt %.3f | s_best %.2g%s frac %.2f | energy bounce/over/ok %.2f/%.2f/%.2f max eta p lam %.3g | chi %.3f (opt %.2f) | |d| %.3g  [%.0fs]"
                  % (k, e_lin, e_rt, grid[ib], edge_hit, frac, row["bounce"], row["over"], row["ok"], mx_, chi, 1 - b1, dn, time.time() - T0), flush=True)
    if E("YOUT", ""):
        json.dump(dict(opt=opt_name, lr=lr, loss=ys.LOSS, floor=ys.FLOOR, rows=out), open(E("YOUT", ""), "w"))
    print("DONE %.0fs" % (time.time() - T0), flush=True)


if __name__ == "__main__":
    main()
