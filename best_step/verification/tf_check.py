#!/usr/bin/env python
"""T49 on a 2-block transformer (pre-LN, 1 head, d=4, GELU MLP width 4, T=3 tokens,
n=4 sequences, scalar output; 196 weights).

1. Region D: exact Taylor coefficients of the outputs along a step (power-series
   arithmetic through LayerNorm, softmax, GELU), root test -> radius, check the
   summed series equals the network inside and diverges outside, and find which
   source (LayerNorm variance or softmax denominator) sets the radius.
2. Best step, squared error: minimiser and whether it lies in D; ties: no penalty
   (zero-loss set: dimension), L2 (Hessian null space = attention rotations),
   exact tie under rotations, least-norm element (T49.6) vs d_iota.
3. Laplace measure in 196 dims by annealed MALA restricted to D: E[J] -> J* (T49.1-2),
   outputs concentrate while the step stays spread along the tied set.
4. Cross-entropy (binary): no penalty (run-off) and L2.
5. Far targets: does the edge of D bind?  Feasible descent vs MALA.
"""
import numpy as np, torch, math, time, sys, json
torch.set_default_dtype(torch.float64)
from scipy import special as sp
T0 = time.time()


def say(*a):
    print(f"[{time.time()-T0:7.1f}s]", *a, flush=True)


n, TT, dm, EPS = 4, 3, 4, 1e-5
rng = np.random.default_rng(3)
X = rng.normal(size=(n, TT, dm))
NAMES = [f'W{nm}{l}' for l in range(2) for nm in 'qkvo12'] + ['wout']
SHAPES = {k: (dm, dm) for k in NAMES[:-1]}; SHAPES['wout'] = (dm,)
SIZES = [int(np.prod(SHAPES[k])) for k in NAMES]; P = sum(SIZES)
theta = np.concatenate([rng.normal(scale=0.6, size=s) for s in SIZES])


def unpack(v):
    out, i = {}, 0
    for k, s in zip(NAMES, SIZES):
        out[k] = v[..., i:i + s].reshape(v.shape[:-1] + SHAPES[k]); i += s
    return out


# ---------------------------------------------------------------- torch model
Xt = torch.tensor(X)
th_t = torch.tensor(theta)


def LN_t(x):
    mu = x.mean(-1, keepdim=True); c = x - mu
    return c / torch.sqrt((c * c).mean(-1, keepdim=True) + EPS)


def fwd_t(w):  # w: full weights (P,)
    W = unpack(w); h = Xt
    for l in range(2):
        u = LN_t(h); q = u @ W[f'Wq{l}']; k = u @ W[f'Wk{l}']; v = u @ W[f'Wv{l}']
        A = torch.softmax(q @ k.transpose(-1, -2) / 2.0, -1)
        h = h + (A @ v) @ W[f'Wo{l}']
        u = LN_t(h); z = u @ W[f'W1{l}']
        h = h + (z * 0.5 * (1 + torch.erf(z / math.sqrt(2)))) @ W[f'W2{l}']
    return h.mean(1) @ W['wout']


def make_J(Y, kind='mse', lam=0., iota=0.):
    Yt = torch.tensor(Y, dtype=torch.float64)

    def J(d):
        f = fwd_t(th_t + d)
        if kind == 'mse':
            L = 0.5 * ((f - Yt) ** 2).mean()
        else:
            L = (torch.nn.functional.softplus(f) - Yt * f).mean()
        if lam:
            L = L + lam / 2 * ((th_t + d) ** 2).sum()
        if iota:
            L = L + iota * (d ** 2).sum()
        return L
    return J


def minimise(J, d0, iters=4000, tol=1e-16, inD=None):
    d = torch.tensor(d0, requires_grad=True)
    opt = torch.optim.LBFGS([d], lr=1, max_iter=iters, tolerance_grad=tol, tolerance_change=1e-300,
                            history_size=50, line_search_fn='strong_wolfe')

    def cl():
        opt.zero_grad(); L = J(d); L.backward(); return L
    opt.step(cl)
    return d.detach().numpy(), float(J(d.detach()))


# ---------------------------------------------------------- power series (numpy)
K = 80


def tsc(x, K):
    z = np.zeros((K,) + np.shape(x)); z[0] = x; return z


def tsmul(a, b):
    Kk = a.shape[0]; out = np.zeros((Kk,) + np.broadcast_shapes(a.shape[1:], b.shape[1:]))
    for k in range(Kk):
        out[k] = (a[:k + 1] * b[k::-1]).sum(0)
    return out


def tsein(spec, a, b):
    Kk = a.shape[0]; ins, o = spec.split('->'); i1, i2 = ins.split(',')
    s = f'm{i1},m{i2}->{o}'
    first = np.einsum(s, a[:1], b[:1]); out = np.zeros((Kk,) + first.shape)
    for k in range(Kk):
        out[k] = np.einsum(s, a[:k + 1], b[k::-1])
    return out


def mw(k, nd):
    return np.arange(1, k + 1).reshape((-1,) + (1,) * nd)


def tsexp(x):
    y = np.zeros_like(x); y[0] = np.exp(x[0])
    for k in range(1, x.shape[0]):
        y[k] = (mw(k, x.ndim - 1) * x[1:k + 1] * y[k - 1::-1]).sum(0) / k
    return y


def tspow(x, al):
    y = np.zeros_like(x); y[0] = x[0] ** al
    for k in range(1, x.shape[0]):
        m = mw(k, x.ndim - 1)
        y[k] = ((al * m - (k - m)) * x[1:k + 1] * y[k - 1::-1]).sum(0) / (k * x[0])
    return y


def tsgelu(x):
    ph = tsexp(-0.5 * tsmul(x, x)) / np.sqrt(2 * np.pi)
    Ph = np.zeros_like(x); Ph[0] = 0.5 * (1 + sp.erf(x[0] / np.sqrt(2)))
    for k in range(1, x.shape[0]):
        Ph[k] = (mw(k, x.ndim - 1) * x[1:k + 1] * ph[k - 1::-1]).sum(0) / k
    return tsmul(x, Ph)


def tsLN(x, src, tag):
    mu = x.mean(-1, keepdims=True); c = x - mu
    var = tsmul(c, c).mean(-1, keepdims=True); var[0] += EPS
    r = tspow(var, -0.5); src.append((tag, r)); return tsmul(c, r)


def tssoftmax(x, src, tag):
    x = x.copy(); x[0] -= x[0].max(-1, keepdims=True)
    e = tsexp(x); s = e.sum(-1, keepdims=True); rs = tspow(s, -1.0); src.append((tag, rs))
    return tsmul(e, rs)


def taylor(d, Kk=K, w0=theta):
    """Coefficients (Kk, n) of tau -> outputs(w0 + tau d), plus source series."""
    Wv = np.zeros((Kk, P)); Wv[0] = w0; Wv[1] = d
    W = unpack(Wv); h = tsc(X, Kk); src = []
    for l in range(2):
        u = tsLN(h, src, f'LN-attn{l}')
        q = tsein('ntd,de->nte', u, W[f'Wq{l}']); k = tsein('ntd,de->nte', u, W[f'Wk{l}'])
        v = tsein('ntd,de->nte', u, W[f'Wv{l}'])
        S = tsein('ntd,nsd->nts', q, k) / 2.0
        A = tssoftmax(S, src, f'softmax{l}')
        h = h + tsein('ntd,de->nte', tsein('nts,nsd->ntd', A, v), W[f'Wo{l}'])
        u = tsLN(h, src, f'LN-mlp{l}')
        z = tsein('ntd,de->nte', u, W[f'W1{l}'])
        h = h + tsein('ntd,de->nte', tsgelu(z), W[f'W2{l}'])
    return tsein('nd,d->n', h.mean(2), W['wout']), src


def radius(c):
    """Root-test radius from coefficients c (K, ...): envelope fit on the upper half."""
    nk = np.sqrt((c.reshape(c.shape[0], -1) ** 2).sum(1)); Kk = len(nk)
    ks = np.arange(Kk // 2, Kk)
    env = np.array([nk[max(0, k - 7):k + 1].max() for k in ks])
    if np.all(env < 1e-280):
        return np.inf
    slope = np.polyfit(ks, np.log(env + 1e-300), 1)[0]
    return float(np.exp(-slope))


def rho(d, Kk=50):
    co, _ = taylor(d, Kk); return radius(co)


def inD(d, Kk=50):
    return rho(d, Kk) > 1


def fnet(w):
    return fwd_t(torch.tensor(w)).numpy()


# ================================================================== tests
R = {}


def test_region():
    say("=== 1. Region D for the transformer (exact Taylor coefficients, K=80) ===")
    co0, _ = taylor(np.zeros(P), 4)
    say(f"series at tau=0 equals the network: |c_0 - f(theta)| = {np.abs(co0[0]-fnet(theta)).max():.1e}")
    rows = []
    for t in range(8):
        e = rng.normal(size=P); e /= np.linalg.norm(e)
        co, src = taylor(e)
        rh = radius(co); rh60 = radius(taylor(e, 60)[0])
        srad = sorted([(radius(s), tag) for tag, s in src])[:2]
        ok_in = ok_out = None
        tau_in, tau_out = 0.6 * rh, 1.4 * rh
        s_in = (co * tau_in ** np.arange(K)[:, None]).sum(0)
        err_in = np.abs(s_in - fnet(theta + tau_in * e)).max()
        tail_out = np.abs(co[-1] * tau_out ** (K - 1)).max()
        rows.append(dict(rho=rh, rho60=rh60, src=srad, err_in=float(err_in), tail_out=float(tail_out)))
        say(f"  unit dir {t}: radius {rh:.4f} (K=60: {rh60:.4f}); set by {srad[0][1]} (its radius {srad[0][0]:.4f}; "
            f"next {srad[1][1]} {srad[1][0]:.4f});  |sum - net| at 0.6 rho = {err_in:.1e};  last term at 1.4 rho = {tail_out:.1e}")
    R['region'] = rows


def hess_null(J, d, tol=1e-7):
    H = torch.autograd.functional.hessian(J, torch.tensor(d)).numpy()
    ev = np.linalg.eigvalsh(H)
    return ev, int((np.abs(ev) < tol * np.abs(ev).max()).sum())


def rot_copy(w, Os):
    """Apply orthogonal maps: per block, Wq,Wk -> W O ; Wv -> Wv M, Wo -> M^T Wo."""
    W = {k: v.copy() for k, v in unpack(w.copy()).items()}
    for l in range(2):
        O, M = Os[2 * l], Os[2 * l + 1]
        W[f'Wq{l}'] = W[f'Wq{l}'] @ O; W[f'Wk{l}'] = W[f'Wk{l}'] @ O
        W[f'Wv{l}'] = W[f'Wv{l}'] @ M; W[f'Wo{l}'] = M.T @ W[f'Wo{l}']
    return np.concatenate([W[k].ravel() for k in NAMES])


def procrustes_least_norm(w_star):
    """Least |w(O) - theta| over the 4 orthogonal maps (rotation orbit of w_star)."""
    A = torch.zeros(4, dm, dm, requires_grad=True); wt = torch.tensor(w_star)
    def obj():
        Os = [torch.matrix_exp(a - a.T) for a in A]
        W = unpack(wt); W = dict(W)
        parts = []
        for k in NAMES:
            v = W[k]
            l = int(k[-1]) if k != 'wout' else None
            if k.startswith('Wq') or k.startswith('Wk'):
                v = v @ Os[2 * l]
            elif k.startswith('Wv'):
                v = v @ Os[2 * l + 1]
            elif k.startswith('Wo'):
                v = Os[2 * l + 1].T @ v
            parts.append(v.reshape(-1))
        return ((torch.cat(parts) - th_t) ** 2).sum()
    opt = torch.optim.LBFGS([A], lr=1, max_iter=2000, tolerance_grad=1e-14, tolerance_change=1e-300,
                            line_search_fn='strong_wolfe')
    def cl():
        opt.zero_grad(); L = obj(); L.backward(); return L
    opt.step(cl)
    Os = [torch.matrix_exp(a - a.T).detach().numpy() for a in A]
    return rot_copy(w_star, Os) - theta


def rand_orth(k):
    Q, Rm = np.linalg.qr(rng.normal(size=(k, k))); Q = Q * np.sign(np.diag(Rm))
    if np.linalg.det(Q) < 0:
        Q[:, 0] *= -1
    return Q


def mala(J, betas, steps, d0=None, every=None):
    """Annealed MALA for exp(-beta J(theta+d)) varpi(d) on D (proposals outside D rejected)."""
    d = np.zeros(P) if d0 is None else d0.copy(); eps = 1e-2; out = []
    def U_and_g(x, beta):
        xt = torch.tensor(x, requires_grad=True); L = J(xt)
        u = beta * L + 0.5 * (xt ** 2).sum(); u.backward()
        return float(u), xt.grad.numpy(), float(L)
    for beta in betas:
        u, g, L = U_and_g(d, beta); acc = 0; Js, Fs, ds = [], [], []; nout = 0
        for s in range(steps):
            prop = d - eps ** 2 / 2 * g + eps * rng.normal(size=P)
            if not inD(prop):
                nout += 1; acc_s = False
            else:
                up, gp, Lp = U_and_g(prop, beta)
                lq_f = -np.sum((prop - d + eps ** 2 / 2 * g) ** 2) / (2 * eps ** 2)
                lq_b = -np.sum((d - prop + eps ** 2 / 2 * gp) ** 2) / (2 * eps ** 2)
                acc_s = np.log(rng.uniform()) < (u - up + lq_b - lq_f)
                if acc_s:
                    d, u, g, L = prop, up, gp, Lp
            acc += acc_s
            if s % 10 == 9:
                eps *= 1.15 if acc / (s + 1) > 0.57 else 0.87
            if s >= steps // 2:
                Js.append(L); Fs.append(fnet(theta + d)); ds.append(d.copy())
        Fs = np.array(Fs); ds = np.array(ds)
        out.append(dict(beta=beta, EJ=float(np.mean(Js)), out_std=float(Fs.std(0).max()),
                        d_spread=float(np.sqrt(((ds - ds.mean(0)) ** 2).sum(1)).mean()),
                        dmean=ds.mean(0), last=d.copy(), acc=acc / steps, rejD=nout / steps, rho=rho(d)))
        say(f"   beta={beta:8.1e}  E[J]={np.mean(Js):.3e}  max std of outputs={Fs.std(0).max():.2e}  "
            f"spread of d={out[-1]['d_spread']:.3e}  |d|={np.linalg.norm(d):.3f}  rho(d)={out[-1]['rho']:.3f}  "
            f"accept={acc/steps:.2f}  rejected (outside D)={nout/steps:.2f}")
    return out


def test_mse(Y, label, far=False):
    say(f"=== 2. Squared error, {label} ===")
    J0 = make_J(Y)
    d0, L0 = minimise(J0, np.zeros(P))
    say(f"  no penalty: minimiser from d=0: J = {L0:.3e}, |d| = {np.linalg.norm(d0):.4f}, rho(d) = {rho(d0, 80):.4f} "
        f"(in D if > 1)")
    Jac = torch.autograd.functional.jacobian(lambda w: fwd_t(w), torch.tensor(theta + d0)).numpy()
    say(f"  rank of the output Jacobian at it = {np.linalg.matrix_rank(Jac)}  -> the zero-loss set is locally a "
        f"smooth set of dimension {P - np.linalg.matrix_rank(Jac)} (P={P})")
    ev, nn = hess_null(J0, d0)
    say(f"  Hessian at it: {nn} of {P} eigenvalues ~ 0 (tol 1e-7 rel)")
    for iota in [1e-3, 1e-5, 1e-7]:
        di, Li = minimise(make_J(Y, iota=iota), d0)
        say(f"  T49.6, iota={iota:.0e}: d_iota: J={float(J0(torch.tensor(di))):.3e}, |d_iota|={np.linalg.norm(di):.5f}, "
            f"rho={rho(di, 80):.4f}")
    lam = 1e-3
    JL = make_J(Y, lam=lam)
    dL, LL = minimise(JL, d0)
    ev, nn = hess_null(JL, dL)
    pos = np.sort(np.abs(ev))
    say(f"  L2 1e-3: minimiser J = {LL:.8e}, |d| = {np.linalg.norm(dL):.4f}, rho = {rho(dL, 80):.4f}; Hessian: {nn} eigenvalues ~ 0 "
        f"(expected 24 = 2 blocks x (6 for Wq,Wk + 6 for Wv,Wo rotations)); smallest |ev|: "
        + " ".join(f"{v:.1e}" for v in pos[22:27]))
    Os = [rand_orth(dm) for _ in range(4)]
    wr = rot_copy(theta + dL, Os); dr = wr - theta
    say(f"  rotated copy: J = {float(JL(torch.tensor(dr))):.8e} (diff {float(JL(torch.tensor(dr)))-LL:+.1e}), "
        f"|d| = {np.linalg.norm(dr):.4f}, rho = {rho(dr, 80):.4f}  -> tied, a smooth orbit of best steps")
    dpro = procrustes_least_norm(theta + dL)
    say(f"  least-norm point of that orbit (Procrustes): |d| = {np.linalg.norm(dpro):.5f}, J diff = "
        f"{float(JL(torch.tensor(dpro)))-LL:+.1e}")
    for iota in [1e-4, 1e-6, 1e-8]:
        di, _ = minimise(make_J(Y, lam=lam, iota=iota), dr)
        say(f"  T49.6 with L2, iota={iota:.0e}, started on the rotated copy: |d_iota - least-norm orbit point| = "
            f"{np.linalg.norm(di-dpro):.3e}, |d_iota| = {np.linalg.norm(di):.5f}")
    R[label] = dict(J0=L0, rho0=rho(d0, 80), nullL2=nn)
    return J0, d0


def test_ce(Y):
    say("=== 4. Cross-entropy (binary labels) ===")
    J0 = make_J(Y, 'ce')
    for it in [50, 200, 1000, 4000]:
        d, L = minimise(J0, np.zeros(P), iters=it, tol=1e-30)
        W = unpack(theta + d)
        say(f"  no penalty, {it:5d} L-BFGS iterations: J = {L:.3e}, |d| = {np.linalg.norm(d):.2f}, "
            f"|wout| = {np.linalg.norm(W['wout']):.2f}, rho = {rho(d, 80):.4f}")
    JL = make_J(Y, 'ce', lam=1e-2)
    dL, LL = minimise(JL, np.zeros(P))
    ev, nn = hess_null(JL, dL)
    say(f"  L2 1e-2: J* = {LL:.8e}, |d| = {np.linalg.norm(dL):.4f}, rho = {rho(dL, 80):.4f}, Hessian ~0 eigenvalues: {nn}")
    say("  annealed MALA, L2 1e-2:")
    out = mala(JL, [1, 10, 100, 1e3, 1e4], 300)
    say(f"  E[J] - J* at beta=1e4: {out[-1]['EJ']-LL:+.3e} (expected about (P - null)/(2 beta) = {(P-nn)/2e4:.2e})")
    say("  annealed MALA, no penalty:")
    out = mala(J0, [1, 10, 100, 1e3, 1e4], 300)


if __name__ == '__main__':
    test_region()
    f0 = fnet(theta)
    Y = f0 + rng.normal(scale=0.5, size=n)
    J0, d0 = test_mse(Y, 'targets = f(theta) + N(0, 0.5^2)')
    say("=== 3. Annealed MALA on D, squared error, no penalty (J* = 0) ===")
    out = mala(J0, [1, 10, 100, 1e3, 1e4, 1e5], 300)
    say(f"  E[J] at beta=1e5: {out[-1]['EJ']:.3e} (expected about n_eff/(2 beta n)... <= {n/(2e5):.1e})")
    Yc = (f0 + rng.normal(scale=0.5, size=n) > np.median(f0)).astype(float)
    if Yc.min() == Yc.max():
        Yc[0] = 1 - Yc[0]
    test_ce(Yc)
    say("=== 5. Far targets: does the edge of D bind? ===")
    Yf = f0 + rng.normal(scale=4.0, size=n)
    Jf, df = test_mse(Yf, 'far targets = f(theta) + N(0, 4^2)', far=True)
    if rho(df, 80) <= 1:
        say("  unconstrained minimiser is outside D: feasible descent inside D (backtrack when leaving D)")
        d = np.zeros(P); s = 1e-2
        for it in range(3000):
            dt = torch.tensor(d, requires_grad=True); L = Jf(dt); L.backward(); g = dt.grad.numpy()
            while True:
                prop = d - s * g
                if inD(prop) and float(Jf(torch.tensor(prop))) <= float(L):
                    d = prop; s *= 1.2; break
                s *= 0.5
                if s < 1e-14:
                    break
            if s < 1e-14:
                break
        say(f"  feasible descent: J = {float(Jf(torch.tensor(d))):.4e}, rho = {rho(d, 80):.4f}, |d| = {np.linalg.norm(d):.3f}")
        out = mala(Jf, [1, 10, 100, 1e3, 1e4], 300)
    say("done")
