#!/usr/bin/env python
"""Cross-entropy check of T49 (full data and batch, B1/B4) on one-hidden-unit nets.
Binary cross-entropy: logit f = a act(w x + b), loss softplus(f) - y f (2-class softmax
with logits (f, 0)); y may be a soft label (B1).  All three weights are integrated
on nested grids over D (no closed form for the output weight here)."""
import numpy as np, itertools, sys
from scipy import optimize as so, special as sp, ndimage
sys.argv = sys.argv[:1]
from t49_check import act, Net, grid_pts, merge_boxes, say


class CE:
    def __init__(s, net, y, lam=0., iota=0., rows=None):
        s.net = net; s.y = np.asarray(y, float); s.lam = lam; s.iota = iota
        s.rows = rows

    def J(s, D):
        D = np.atleast_2d(D); net = s.net
        T = net.T(D[:, 1:])[:, :, 0]
        f = (net.a[0] + D[:, :1]) * T
        l = np.logaddexp(0, f) - s.y[None] * f
        if s.rows is not None:
            l = l[:, s.rows]
        J = l.mean(1)
        if s.lam:
            J = J + s.lam / 2 * ((net.a[0] + D[:, 0]) ** 2 + ((net.omega + D[:, 1:]) ** 2).sum(1))
        if s.iota:
            J = J + s.iota * (D ** 2).sum(1)
        return J

    def inD(s, D):
        return s.net.inD(np.atleast_2d(D)[:, 1:])

    def inDbar(s, D):
        if s.net.kind == 'gelu':
            return np.ones(len(np.atleast_2d(D)), bool)
        return s.net.r(np.atleast_2d(D)[:, 1:]) <= 1


def lap_box(obj, beta, lo, hi, N, thr=50., depth=0):
    P, h = grid_pts(lo, hi, N); q = len(lo)
    mask = obj.inD(P)
    if not mask.any():
        return []
    lw = np.full(len(P), -np.inf)
    lw[mask] = -beta * obj.J(P[mask]) - (P[mask] ** 2).sum(1) / 2 - q / 2 * np.log(2 * np.pi)
    m = lw.max(); keep = lw >= m - thr
    lab, nc = ndimage.label(ndimage.binary_dilation(keep.reshape((N,) * q), iterations=2))
    lab = lab.ravel(); leaves = []
    for c in range(1, nc + 1):
        sel = lab == c; kp = P[sel & keep]
        if len(kp) == 0:
            continue
        clo = np.maximum(lo, kp.min(0) - 3 * h); chi = np.minimum(hi, kp.max(0) + 3 * h)
        if np.all(chi - clo > 0.25 * (hi - lo)) or depth >= 40:
            w = np.exp(lw[sel] - m); Zc = w.sum()
            leaves.append(dict(logZ=m + np.log(Zc) + np.log(h).sum(),
                               d=(w[:, None] * P[sel]).sum(0) / Zc, lo=clo, hi=chi))
        else:
            leaves += lap_box(obj, beta, clo, chi, N, thr, depth + 1)
    return leaves


def laplace(obj, betas, box, N=61, thr=50.):
    lo0, hi0 = np.array(box[0], float), np.array(box[1], float)
    seeds = [(lo0, hi0)]; out = []
    for beta in betas:
        leaves = []
        for lo, hi in seeds:
            leaves += lap_box(obj, beta, lo, hi, N, thr)
        L = np.array([l['logZ'] for l in leaves]); Lm = L.max()
        w = np.exp(L - Lm); Zs = w.sum(); w = w / Zs
        d = sum(a * l['d'] for a, l in zip(w, leaves))
        out.append(dict(beta=beta, d=d, Jbeta=-(Lm + np.log(Zs)) / beta, nleaves=len(leaves)))
        nb = []
        for a, l in zip(w, leaves):
            if a < np.exp(-thr):
                continue
            mg = 0.2 * (l['hi'] - l['lo'])
            nb.append((np.maximum(lo0, l['lo'] - mg), np.minimum(hi0, l['hi'] + mg)))
        seeds = merge_boxes(nb)
    return out


def gmin(obj, box, N=41, K=8):
    lo, hi = np.array(box[0], float), np.array(box[1], float)
    P, h = grid_pts(lo, hi, N); P = P[obj.inDbar(P)]
    v = obj.J(P); order = np.argsort(v); starts = []
    for i in order:
        if all(np.linalg.norm(P[i] - s_) > 5 * h.max() for s_ in starts):
            starts.append(P[i])
        if len(starts) >= K:
            break
    f0 = max(v[order[0]], 1e-300); fun = lambda x: obj.J(x)[0] / f0
    res = []
    for s_ in starts:
        if obj.net.kind == 'tanh':
            C = np.hstack([np.zeros((len(obj.net.C), 1)), obj.net.C])
            cons = [dict(type='ineq', fun=lambda x, C=C: 1 - C @ x, jac=lambda x, C=C: -C),
                    dict(type='ineq', fun=lambda x, C=C: 1 + C @ x, jac=lambda x, C=C: C)]
            x = so.minimize(fun, s_, method='SLSQP', constraints=cons, options=dict(ftol=1e-15, maxiter=3000)).x
            rx = obj.net.r(x[1:])[0]
            if rx > 1:
                x[1:] /= rx
        else:
            x = so.minimize(fun, s_, method='BFGS', options=dict(gtol=1e-11, maxiter=5000)).x
        res.append((float(obj.J(x)[0]), x))
    res.sort(key=lambda t: t[0]); uq = []
    for t in res:
        if all(np.linalg.norm(t[1] - u[1]) > 1e-4 for u in uq):
            uq.append(t)
    return uq


BETAS = [10.0 ** k for k in range(0, 9)]
x6 = np.array([-1.0, -0.6, -0.2, 0.2, 0.6, 1.0])


def run(name, obj, abox=(-12, 12), betas=BETAS, N=61):
    net = obj.net
    if net.kind == 'tanh':
        hl, hh = net.bbox()
    else:
        hl, hh = -6 * np.ones(net.q), 6 * np.ones(net.q)
    box = (np.r_[abox[0], hl], np.r_[abox[1], hh])
    mins = gmin(obj, box)
    Js, ds = mins[0]
    rr = lambda d: net.r(d[1:])[0] if net.kind == 'tanh' else float('nan')
    say(f"=== {name} ===  minimiser J* = {Js:.8e}, d* = {np.array2string(ds, precision=6)}, r(p*) = {rr(ds):.6f}"
        f"; next: " + ", ".join(f"{J:.4e}" for J, _ in mins[1:3]))
    lap = laplace(obj, betas, box, N=N)
    say("   beta    |dbar-d*|   -logZ/beta - J*   J(dbar)-J*   r(dbar)   |dbar|")
    for o in lap:
        say(f"   {o['beta']:6.0e}  {np.linalg.norm(o['d']-ds):.3e}   {o['Jbeta']-Js:+.3e}      "
            f"{obj.J(o['d'])[0]-Js:+.3e}   {rr(o['d']):.6f}  {np.linalg.norm(o['d']):.4f}")
    return mins, lap


def full():
    say("=== Cross-entropy, full data ===")
    y_mixed = np.array([0, 0, 1, 0, 1, 1.]); y_sep = np.array([0, 0, 0, 1, 1, 1.])
    tn = Net('tanh', x6, [1.0], [1.0], b=[0.1]); gn = Net('gelu', x6, [1.0], [1.0], b=[0.1])
    run('CE1 tanh, mixed labels, no penalty', CE(tn, y_mixed))
    run('CE2 tanh, mixed labels, L2 1e-2', CE(tn, y_mixed, lam=1e-2))
    run('CE3 tanh, separable labels, L2 1e-2', CE(tn, y_sep, lam=1e-2))
    run('CE4 gelu, mixed labels, no penalty', CE(gn, y_mixed))
    run('CE5 gelu, separable labels, L2 1e-2', CE(gn, y_sep, lam=1e-2))
    say("CE6: separable labels, no penalty: no best step exists (J* = 0 approached as a -> inf).")
    obj = CE(tn, y_sep)
    hl, hh = tn.bbox(); box = (np.r_[-60, hl], np.r_[60, hh])
    lap = laplace(obj, BETAS, box, N=61)
    for o in lap:
        say(f"   beta={o['beta']:6.0e}  -logZ/beta = {o['Jbeta']:.3e} (J*=0)   J(dbar) = {obj.J(o['d'])[0]:.3e}   "
            f"dbar_a = {o['d'][0]:.3f}  r(dbar) = {tn.r(o['d'][1:])[0]:.4f}")


def batch():
    say("=== Cross-entropy, batch (B1, T49.5, B4), tanh, n=5, |B|=2, L2 1e-2 ===")
    x = np.array([-1.0, -0.5, 0.0, 0.5, 1.0]); n = 5; lam = 1e-2
    net = Net('tanh', x, [1.0], [0.5], b=[0.0])
    lat = [(3.0, -0.3), (3.0, 0.4), (-2.0, 0.0)]          # latent slope/threshold
    pis = [sp.expit(s * (x - t)) for s, t in lat]
    configs, probs = [], []
    for c, pi in enumerate(pis):
        for ys in itertools.product([0, 1], repeat=n):
            ys = np.array(ys, float)
            configs.append(ys); probs.append(np.prod(np.where(ys == 1, pi, 1 - pi)) / len(lat))
    configs = np.array(configs); probs = np.array(probs)
    batches = list(itertools.combinations(range(n), 2))
    infos = []
    for B in batches:
        keys = configs[:, list(B)]
        uq, inv = np.unique(keys, axis=0, return_inverse=True)
        for u in range(len(uq)):
            idx = np.where(inv.ravel() == u)[0]; infos.append((B, idx))
    say(f"{len(configs)} label configurations, {len(batches)} batches, {len(infos)} information sets")
    hl, hh = net.bbox(); box = (np.r_[-12, hl], np.r_[12, hh])

    def condL(d, idx):
        w = probs[idx] / probs[idx].sum()
        return sum(wi * CE(net, configs[i], lam).J(d)[0] for wi, i in zip(w, idx))

    rng = np.random.default_rng(2); err = 0
    for B, idx in infos[:4]:
        w = probs[idx] / probs[idx].sum(); ybar = w @ configs[idx]
        for _ in range(5):
            p = rng.normal(size=2); p *= rng.uniform(.1, .99) / net.r(p)[0]
            d = np.r_[rng.normal(), p]
            err = max(err, abs(condL(d, idx) - CE(net, ybar, lam).J(d)[0]))
    say(f"(a) B1 (cross-entropy, soft labels): max |E[J|I] - Jbar(d)| = {err:.2e}")
    tot = dict(dB=0., batchfit=0., prior=0.); ncap = 0
    yprior = probs @ configs
    dprior = gmin(CE(net, yprior, lam), box, K=4)[0][1]
    for k, (B, idx) in enumerate(infos):
        w = probs[idx] / probs[idx].sum(); ybar = w @ configs[idx]; PI = probs[idx].sum() / len(batches)
        dB = gmin(CE(net, ybar, lam), box, K=4)[0][1]
        ncap += net.r(dB[1:])[0] > 1 - 1e-6
        dbf = gmin(CE(net, configs[idx[0]], lam, rows=list(B)), box, K=4)[0][1]
        if k % 10 == 0:
            lp = laplace(CE(net, ybar, lam), BETAS, box, N=61)[-1]['d']
            say(f"(b) I#{k:2d} B={B} y_B={configs[idx[0]][list(B)]}: |dbar_beta(1e8) - d_B| = {np.linalg.norm(lp-dB):.2e}, "
                f"r(p_B) = {net.r(dB[1:])[0]:.5f};  E[J|I]: d_B {condL(dB, idx):.5f}  Laplace {condL(lp, idx):.5f}  "
                f"batch-fit {condL(dbf, idx):.5f}  prior {condL(dprior, idx):.5f}")
        for key, dd in [('dB', dB), ('batchfit', dbf), ('prior', dprior)]:
            tot[key] += PI * condL(dd, idx)
    say("(c) B4.2 expected full-data objective over labels and batches: " + ", ".join(f"{k} {v:.6f}" for k, v in tot.items()))
    say(f"    d_B capped in {ncap} of {len(infos)} information sets")


if __name__ == '__main__':
    full(); batch(); say("done")
