#!/usr/bin/env python
"""Numerical check of BEST_STEP.md on small one-hidden-layer networks.

Checks
  1. The region D = {limsup |P_k(d)|^{1/k} < 1} (Cauchy-Hadamard), from the actual
     Taylor coefficients of the outputs along d: tanh (finite radius, should equal
     r(p) = max_j |c_j.p| of T1) and exact GELU (entire, should be all of weight space).
  2. T49: the Laplace mean  dbar_beta = int_D d e^{-beta J} w / int_D e^{-beta J} w
     converges to the best step found by an independent constrained minimiser, and
     -log(Z_beta)/beta -> J*.  Capped (tanh, edge of R) and interior cases, no penalty
     and L2, entire GELU.
  3. Ties: (U) fails (two best steps) -> the mean is NOT a best step (as the note says),
     mass concentrates on S* (T49.4), and d_iota -> least-norm element (T49.6).
  4. Batch: B1 identity, T50 moment series, d_B from T49.5 vs minimiser, B4.1, B4.2,
     by exact enumeration over a finite law of the targets and all batches.

The output-weight integral is done in closed form (J is quadratic in the output
weights for squared error, and w is Gaussian); the hidden-weight integral by nested,
adaptive grid quadrature over D.  w (varpi) = standard normal in all of d.
"""
import numpy as np, itertools, json, math, time, sys
from scipy import optimize as so, special as sp, ndimage

PI2 = np.pi ** 2 / 4
T0 = time.time()


def say(*a):
    print(f"[{time.time()-T0:7.1f}s]", *a, flush=True)


def act(Z, kind):
    if kind == 'tanh':
        return np.tanh(Z)
    return Z * 0.5 * (1 + sp.erf(Z / np.sqrt(2)))          # exact GELU, entire


class Net:
    """y_i = sum_h a_h act(w_h x_i + b_h); step d = (delta a, p), p = (pw, pb)."""

    def __init__(s, kind, x, w, a, b=None):
        s.kind = kind
        s.x = np.asarray(x, float); s.w = np.asarray(w, float); s.a = np.asarray(a, float)
        s.bias = b is not None
        s.b = np.asarray(b, float) if s.bias else np.zeros_like(s.w)
        s.H = len(s.w); s.q = 2 * s.H if s.bias else s.H; s.n = len(s.x)
        s.omega = np.concatenate([s.w, s.b]) if s.bias else s.w.copy()
        s.z0 = s.x[:, None] * s.w[None, :] + s.b[None, :]          # (n,H)
        s.kappa = np.sqrt(s.z0 ** 2 + PI2)
        rows = []
        for i in range(s.n):
            for h in range(s.H):
                v = np.zeros(s.q); v[h] = s.x[i] / s.kappa[i, h]
                if s.bias:
                    v[s.H + h] = 1 / s.kappa[i, h]
                rows.append(v)
        s.C = np.array(rows)                                        # c_j, j=(i,h)

    def split(s, P):
        P = np.atleast_2d(P); pw = P[:, :s.H]
        pb = P[:, s.H:] if s.bias else np.zeros_like(pw)
        return pw, pb

    def slopes(s, P):
        pw, pb = s.split(P)
        return s.x[None, :, None] * pw[:, None, :] + pb[:, None, :]

    def T(s, P):
        return act(s.z0[None] + s.slopes(P), s.kind)                # (M,n,H)

    def r(s, P):
        return np.max(np.abs(np.atleast_2d(P) @ s.C.T), axis=1)

    def inD(s, P):                       # open region (tanh: T1 under G)
        if s.kind == 'gelu':
            return np.ones(np.atleast_2d(P).shape[0], bool)
        return s.r(P) < 1

    def G_holds(s):
        ok = np.all(s.a != 0)
        for i in range(s.n):
            az = np.abs(s.z0[i])
            for h in range(s.H):
                for h2 in range(h + 1, s.H):
                    ok &= abs(az[h] - az[h2]) > 1e-12
        return bool(ok)

    def outputs(s, d):
        d = np.asarray(d, float)
        return s.T(d[s.H:][None])[0] @ (s.a + d[:s.H])

    def bbox(s):
        if s.kind == 'gelu':
            return None
        lo, hi = np.zeros(s.q), np.zeros(s.q)
        A = np.vstack([s.C, -s.C]); bub = np.ones(2 * len(s.C))
        for k in range(s.q):
            c = np.zeros(s.q); c[k] = 1
            lo[k] = so.linprog(c, A_ub=A, b_ub=bub, bounds=[(None, None)] * s.q).fun
            hi[k] = -so.linprog(-c, A_ub=A, b_ub=bub, bounds=[(None, None)] * s.q).fun
        return lo, hi


# ---------------------------------------------------------------- objective
def normal(T, Y, rows=None):
    if rows is not None:
        T = T[:, rows, :]; Y = Y[rows]
    n = T.shape[1]
    G = np.einsum('mni,mnj->mij', T, T) / n
    g = np.einsum('mni,n->mi', T, Y) / n
    return G, g, n


def a_opt(net, T, Y, lam, iota, rows=None):
    G, g, _ = normal(T, Y, rows); reg = lam + 2 * iota
    if reg > 0:
        return np.linalg.solve(G + reg * np.eye(net.H), (g + 2 * iota * net.a)[..., None])[..., 0]
    return np.einsum('mij,mj->mi', np.linalg.pinv(G, rcond=1e-13, hermitian=True), g)


def Jtot(net, T, ap, P, Y, lam, iota, rows=None):
    TT = T if rows is None else T[:, rows, :]
    YY = Y if rows is None else Y[rows]
    res = np.einsum('mni,mi->mn', TT, ap) - YY
    J = (res ** 2).sum(1) / (2 * TT.shape[1])
    if lam:
        J = J + lam / 2 * ((ap ** 2).sum(1) + ((net.omega + P) ** 2).sum(1))
    if iota:
        J = J + iota * (((ap - net.a) ** 2).sum(1) + (P ** 2).sum(1))
    return J


def J_of_d(net, d, Y, lam=0, iota=0):
    d = np.asarray(d, float); P = d[net.H:][None]
    return Jtot(net, net.T(P), (net.a + d[:net.H])[None], P, Y, lam, iota)[0]


def logw(net, P, Y, beta, lam, iota, s0=1.0):
    """log of int over output weights of e^{-beta J} w(d), and E[delta a | p]."""
    T = net.T(P); G, g, n = normal(T, Y); H = net.H; I = np.eye(H)
    A = beta * (G + (lam + 2 * iota) * I) + I / s0 ** 2
    bb = beta * (g + 2 * iota * net.a) + net.a / s0 ** 2
    ast = np.linalg.solve(A, bb[..., None])[..., 0]
    J = Jtot(net, T, ast, P, Y, lam, iota)
    f = -beta * J - ((ast - net.a) ** 2).sum(1) / (2 * s0 ** 2) - (P ** 2).sum(1) / (2 * s0 ** 2)
    ld = np.linalg.slogdet(A)[1]
    Pt = H + net.q
    return f + 0.5 * H * np.log(2 * np.pi) - 0.5 * ld - 0.5 * Pt * np.log(2 * np.pi * s0 ** 2), ast - net.a


def grid_pts(lo, hi, N):
    axes = [np.linspace(lo[k], hi[k], N) for k in range(len(lo))]
    P = np.stack(np.meshgrid(*axes, indexing='ij'), -1).reshape(-1, len(lo))
    return P, (hi - lo) / (N - 1)


def lap_box(net, Y, beta, lam, iota, lo, hi, N, thr=50., depth=0):
    P, h = grid_pts(lo, hi, N); q = len(lo)
    mask = net.inD(P)
    if not mask.any():
        return []
    lw = np.full(len(P), -np.inf); da = np.zeros((len(P), net.H))
    lw[mask], da[mask] = logw(net, P[mask], Y, beta, lam, iota)
    m = lw.max(); keep = lw >= m - thr
    lab, nc = ndimage.label(ndimage.binary_dilation(keep.reshape((N,) * q), iterations=2))
    lab = lab.ravel(); leaves = []
    for c in range(1, nc + 1):
        sel = lab == c; kp = P[sel & keep]
        if len(kp) == 0:
            continue
        clo = np.maximum(lo, kp.min(0) - 3 * h); chi = np.minimum(hi, kp.max(0) + 3 * h)
        tiny = np.all(h < 1e-14 * np.maximum(1, np.abs(lo)))
        if np.all(chi - clo > 0.25 * (hi - lo)) or depth >= 40 or tiny:
            w = np.exp(lw[sel] - m); Zc = w.sum()
            leaves.append(dict(logZ=m + np.log(Zc) + np.log(h).sum(),
                               p=(w[:, None] * P[sel]).sum(0) / Zc,
                               a=(w[:, None] * da[sel]).sum(0) / Zc, lo=clo, hi=chi))
        else:
            leaves += lap_box(net, Y, beta, lam, iota, clo, chi, N, thr, depth + 1)
    return leaves


def merge_boxes(boxes):
    boxes = [list(b) for b in boxes]; changed = True
    while changed:
        changed = False
        for i in range(len(boxes)):
            for j in range(i + 1, len(boxes)):
                a, b = boxes[i], boxes[j]
                if np.all(a[0] <= b[1]) and np.all(b[0] <= a[1]):
                    boxes[i] = [np.minimum(a[0], b[0]), np.maximum(a[1], b[1])]
                    del boxes[j]; changed = True; break
            if changed:
                break
    return boxes


def laplace(net, Y, betas, lam=0., iota=0., box=None, N=None, thr=50.):
    """T49: dbar_beta and -log(Z_beta)/beta for each beta (continuation in beta)."""
    N = N or (4001 if net.q == 1 else 301)
    lo0, hi0 = np.array(box[0], float), np.array(box[1], float)
    seeds = [(lo0, hi0)]; out = []
    for beta in betas:
        leaves = []
        for lo, hi in seeds:
            leaves += lap_box(net, Y, beta, lam, iota, lo, hi, N, thr)
        L = np.array([l['logZ'] for l in leaves]); Lm = L.max()
        wts = np.exp(L - Lm); Zs = wts.sum(); wts = wts / Zs
        p = sum(w * l['p'] for w, l in zip(wts, leaves))
        a = sum(w * l['a'] for w, l in zip(wts, leaves))
        out.append(dict(beta=beta, d=np.concatenate([a, p]), Jbeta=-(Lm + np.log(Zs)) / beta,
                        leaves=[(float(w), np.concatenate([l['a'], l['p']])) for w, l in zip(wts, leaves)]))
        nb = []
        for w, l in zip(wts, leaves):
            if w < np.exp(-thr):
                continue
            mg = 0.2 * (l['hi'] - l['lo'])
            nb.append((np.maximum(lo0, l['lo'] - mg), np.minimum(hi0, l['hi'] + mg)))
        seeds = merge_boxes(nb)
    return out


# ------------------------------------------------------- independent minimiser
def phi(net, P, Y, lam, iota, rows=None):
    T = net.T(P); ap = a_opt(net, T, Y, lam, iota, rows)
    return Jtot(net, T, ap, P, Y, lam, iota, rows), ap


def global_min(net, Y, lam=0., iota=0., box=None, rows=None, N=None, K=8):
    """Minimise J over the closure of R (tanh) or all of weight space (GELU):
    output weights in closed form, hidden weights by grid + SLSQP/BFGS."""
    q = net.q; N = N or (4001 if q == 1 else 201)
    lo, hi = np.array(box[0], float), np.array(box[1], float)
    P, h = grid_pts(lo, hi, N)
    closed = net.kind == 'tanh'
    if closed:
        P = P[net.r(P) <= 1]
    v, _ = phi(net, P, Y, lam, iota, rows)
    order = np.argsort(v); starts = []
    for i in order:
        if all(np.linalg.norm(P[i] - s_) > 10 * h.max() for s_ in starts):
            starts.append(P[i])
        if len(starts) >= K:
            break
    f0 = max(v[order[0]], 1e-300)
    fun = lambda p: phi(net, p[None], Y, lam, iota, rows)[0][0] / f0
    res = []
    for s_ in starts:
        if closed:
            C = net.C
            cons = [dict(type='ineq', fun=lambda p, C=C: 1 - C @ p, jac=lambda p, C=C: -C),
                    dict(type='ineq', fun=lambda p, C=C: 1 + C @ p, jac=lambda p, C=C: C)]
            rr = so.minimize(fun, s_, method='SLSQP', constraints=cons,
                             options=dict(ftol=1e-15, maxiter=2000))
            x = rr.x; rx = net.r(x)[0]
            if rx > 1:
                x = x / rx
        else:
            rr = so.minimize(fun, s_, method='BFGS', options=dict(gtol=1e-11, maxiter=5000))
            x = rr.x
        J, ap = phi(net, x[None], Y, lam, iota, rows)
        res.append((float(J[0]), np.concatenate([ap[0] - net.a, x])))
    res.sort(key=lambda t: t[0]); uniq = []
    for t in res:
        if all(np.linalg.norm(t[1] - u[1]) > 1e-4 for u in uniq):
            uniq.append(t)
    return uniq


# ------------------------------------------------------------ Taylor series
def taylor_norms(net, d, K):
    """|P_k(d)| (Euclidean over the n outputs), k = 0..K, from exact recursions."""
    d = np.asarray(d, float); da = d[:net.H]; p = d[net.H:]
    s = net.slopes(p[None])[0]; z0 = net.z0
    t = np.zeros((K + 1,) + z0.shape)
    if net.kind == 'tanh':          # y' = s (1 - y^2)
        t[0] = np.tanh(z0)
        for k in range(K):
            conv = sum(t[m] * t[k - m] for m in range(k + 1))
            t[k + 1] = s / (k + 1) * ((1.0 if k == 0 else 0.0) - conv)
    else:                           # gelu = z Phi(z); Phi^(k) = (-1)^(k-1) He_{k-1} phi
        hh = np.zeros((K + 1,) + z0.shape); hh[0] = 1; hh[1] = z0
        for k in range(1, K):
            hh[k + 1] = (z0 * hh[k] - np.sqrt(k) * hh[k - 1]) / np.sqrt(k + 1)
        ph = np.exp(-z0 ** 2 / 2) / np.sqrt(2 * np.pi)
        Ph = np.zeros_like(t); Ph[0] = 0.5 * (1 + sp.erf(z0 / np.sqrt(2)))
        for k in range(1, K + 1):
            Ph[k] = (-1) ** (k - 1) * hh[k - 1] * ph * np.exp(0.5 * sp.gammaln(k) - sp.gammaln(k + 1)) * s ** k
        t[0] = z0 * Ph[0]
        for k in range(1, K + 1):
            t[k] = z0 * Ph[k] + s * Ph[k - 1]
    out = np.zeros((K + 1, net.n))
    for k in range(K + 1):
        out[k] = t[k] @ net.a + (t[k - 1] @ da if k else 0)
    return out


def radius_estimate(coef):
    nk = np.linalg.norm(coef, axis=1); K = len(nk) - 1
    ks = np.arange(K // 2, K + 1)
    env = np.array([nk[max(0, k - 7):k + 1].max() for k in ks])
    slope = np.polyfit(ks, np.log(env + 1e-300), 1)[0]
    return float(np.exp(slope)), nk


# ================================================================ tests
RESULTS = {}


def test_region():
    say("=== 1. Region D from the Taylor coefficients (Cauchy-Hadamard) ===")
    rng = np.random.default_rng(0)
    out = []
    nets = {
        'tanh worked example (x=(1,2), w=1, a=1)': Net('tanh', [1, 2], [1.0], [1.0]),
        'tanh H=1 with bias (5 points)': Net('tanh', [-1, -.4, .1, .6, 1.2], [1.0], [1.0], b=[0.2]),
        'tanh H=2 with bias (5 points)': Net('tanh', [-1, -.4, .1, .6, 1.2], [1.0, -0.6], [0.7, 0.5], b=[0.2, 0.5]),
    }
    for name, net in nets.items():
        say(f"{name}: condition G holds: {net.G_holds()}")
        if 'worked' in name:
            say(f"  kappa = {net.kappa.ravel()}, c = {net.C.ravel()}, R = |dw| < {1/net.C.max():.5f}"
                f"  (note: 1.86210 2.54311, 0.53703 0.78644, 1.27155)")
        for target_r in [0.5, 0.8, 0.95, 1.05, 1.3, 2.0]:
            p = rng.normal(size=net.q); p *= target_r / net.r(p)[0]
            d = np.concatenate([rng.normal(size=net.H), p])
            co = taylor_norms(net, d, 160)
            est, nk = radius_estimate(co)
            # partial sums vs the network at tau = 0.5 * radius
            tau = 0.5 / target_r
            ps = (co * tau ** np.arange(161)[:, None]).sum(0)
            direct = net.outputs(tau * d)
            ok = (est < 1) == (target_r < 1)
            out.append(dict(net=name, r=target_r, limsup=est, inD=bool(est < 1), agrees=bool(ok),
                            sum_err=float(np.abs(ps - direct).max())))
            say(f"  r(p)={target_r:4.2f}  limsup|P_k|^(1/k) est={est:7.4f}  in D: {est<1}  "
                f"agrees with r<1: {ok}   |sum P_k tau^k - net|={np.abs(ps-direct).max():.1e}")
    net = Net('gelu', [-1, -.4, .1, .6, 1.2], [1.0, -0.6], [0.7, 0.5], b=[0.2, 0.5])
    say("exact GELU H=2 with bias: |P_k(d)|^(1/k) at k=20,40,80,160 (entire: should fall toward 0)")
    for scale in [1, 5, 20]:
        d = rng.normal(size=net.H + net.q); d *= scale / np.linalg.norm(d)
        co = taylor_norms(net, d, 160); nk = np.linalg.norm(co, axis=1)
        vals = [nk[k] ** (1 / k) for k in (20, 40, 80, 160)]
        tau = 1.0
        ps = (co * tau ** np.arange(161)[:, None]).sum(0); direct = net.outputs(d)
        out.append(dict(net='gelu', norm_d=scale, root=vals, sum_err=float(np.abs(ps - direct).max())))
        say(f"  |d|={scale:3d}: " + "  ".join(f"{v:.4f}" for v in vals) +
            f"   |sum_k P_k(d) - net(theta+d)| = {np.abs(ps-direct).max():.1e}")
    RESULTS['region'] = out


BETAS = [10.0 ** k for k in range(0, 11)]


def run_case(name, net, Y, lam=0., iota=0., box=None, gbox=None, betas=BETAS, expect=None):
    say(f"=== {name} ===  (lambda={lam}, G holds: {net.G_holds() if net.kind=='tanh' else 'n/a'})")
    if box is None:
        box = net.bbox() if net.kind == 'tanh' else (-6 * np.ones(net.q), 6 * np.ones(net.q))
    gbox = gbox or box
    mins = global_min(net, Y, lam, iota, box=gbox)
    Jstar = mins[0][0]
    tied = [m for m in mins if m[0] <= Jstar + 1e-9 * max(1, Jstar) + 1e-12]
    say(f"independent minimiser: J* = {Jstar:.8e}; {len(tied)} step(s) at J* (tol 1e-9 rel)")
    for J, d in mins[:4]:
        rr = net.r(d[net.H:])[0] if net.kind == 'tanh' else float('nan')
        say(f"   J={J:.8e}  d={np.array2string(d, precision=6)}  |d|={np.linalg.norm(d):.5f}  r(p)={rr:.6f}")
    lap = laplace(net, Y, betas, lam, iota, box=box)
    dstar = mins[0][1]
    say("  beta      |dbar-d*|     -logZ/beta - J*   J(dbar)-J*    r(dbar)   leaves(weight)")
    rows = []
    for o in lap:
        Jd = J_of_d(net, o['d'], Y, lam, iota)
        rr = net.r(o['d'][net.H:])[0] if net.kind == 'tanh' else float('nan')
        lv = " ".join(f"{w:.3f}" for w, _ in o['leaves'] if w > 1e-3)
        say(f"  {o['beta']:8.0e}  {np.linalg.norm(o['d']-dstar):.3e}   {o['Jbeta']-Jstar:+.3e}     "
            f"{Jd-Jstar:+.3e}   {rr:.6f}   {lv}")
        rows.append(dict(beta=o['beta'], dist=float(np.linalg.norm(o['d'] - dstar)),
                         Jbeta_gap=float(o['Jbeta'] - Jstar), Jdbar_gap=float(Jd - Jstar),
                         d=o['d'].tolist(), leaves=[(w, v.tolist()) for w, v in o['leaves']]))
    RESULTS[name] = dict(Jstar=Jstar, minima=[(J, d.tolist()) for J, d in mins[:6]], laplace=rows)
    return mins, lap


def test_full():
    say("=== 2. T49 full data ===")
    # A. worked example of 6.2 (capped, exact numbers in the note)
    net = Net('tanh', [1, 2], [1.0], [1.0]); Y = np.array([1.0, 1.01])
    mins, lap = run_case('A tanh worked example (capped)', net, Y)
    d = mins[0][1]
    say(f"  note: L*=1.5565e-05, omega'->2.27155 (dw=1.27155), a'=1.015750;  "
        f"found: J*={mins[0][0]:.5e}, dw={d[1]:.5f}, a'={1+d[0]:.6f}")
    x5 = np.array([-1, -.4, .1, .6, 1.2]); noise = np.array([.02, -.01, .015, -.02, .01])
    # B. tanh with bias, steep targets -> capped
    net = Net('tanh', x5, [1.0], [1.0], b=[0.2]); Y = 1.3 * np.tanh(3 * x5 - .4) + noise
    run_case('B tanh capped, no penalty', net, Y)
    run_case('B tanh capped, L2 1e-3', net, Y, lam=1e-3)
    # C. tanh interior
    Y = 1.1 * np.tanh(1.4 * x5 + .3) + noise
    run_case('C tanh interior, no penalty', net, Y)
    # D. exact GELU (entire), H=1 with bias, same steep targets shape
    net = Net('gelu', x5, [1.0], [1.0], b=[0.2]); Y = 1.3 * act(3 * x5 - .4, 'gelu') + noise
    run_case('D gelu H=1, no penalty', net, Y, gbox=(-10 * np.ones(2), 10 * np.ones(2)))
    run_case('D gelu H=1, L2 1e-3', net, Y, lam=1e-3, gbox=(-10 * np.ones(2), 10 * np.ones(2)))
    # D'. same tanh-shaped targets fitted by tanh would cap; GELU fitting tanh targets is uncapped
    Y = 1.3 * np.tanh(3 * x5 - .4) + noise
    run_case("D' gelu H=1 on the steep tanh targets of B", net, Y, gbox=(-10 * np.ones(2), 10 * np.ones(2)))


def test_ties():
    say("=== 3. Ties: entire GELU, H=2, no bias (permutation of the two units) ===")
    x6 = np.linspace(-1.2, 1.3, 6)
    net = Net('gelu', x6, [0.5, 0.3], [0.4, -0.2])
    Y = 1.0 * act(2.5 * x6, 'gelu') - 0.7 * act(-1.5 * x6, 'gelu')
    gb = (-8 * np.ones(2), 8 * np.ones(2))
    mins, lap = run_case('E gelu H=2 tie, no penalty', net, Y, gbox=gb)
    run_case('E gelu H=2 tie, L2 1e-3', net, Y, lam=1e-3, gbox=gb)
    # T49.6: d_iota -> least-norm element of S*
    S = [m for m in mins if m[0] < 1e-12]
    say(f"  S* (zero loss): " + "; ".join(f"|d|={np.linalg.norm(d):.5f}" for _, d in S))
    ln = min(S, key=lambda t: np.linalg.norm(t[1]))[1] if S else mins[0][1]
    rows = []
    for iota in [1e-1, 1e-2, 1e-3, 1e-4, 1e-5, 1e-6]:
        m_i = global_min(net, Y, 0., iota, box=gb)
        di = m_i[0][1]
        rows.append(dict(iota=iota, dist_to_least_norm=float(np.linalg.norm(di - ln)), J=float(J_of_d(net, di, Y))))
        say(f"  T49.6 iota={iota:.0e}: |d_iota - least-norm d| = {np.linalg.norm(di-ln):.3e}, J(d_iota)={J_of_d(net, di, Y):.3e}")
    for iota in [1e-2, 1e-3]:
        lp = laplace(net, Y, BETAS, 0., iota, box=(-6 * np.ones(2), 6 * np.ones(2)))
        m_i = global_min(net, Y, 0., iota, box=gb)
        say(f"  T49.3 for J+iota|d|^2, iota={iota:.0e}: |dbar_beta(1e10) - d_iota| = "
            f"{np.linalg.norm(lp[-1]['d']-m_i[0][1]):.3e}")
        rows.append(dict(iota=iota, laplace_vs_min=float(np.linalg.norm(lp[-1]['d'] - m_i[0][1]))))
    RESULTS['T49.6'] = rows


def test_batch():
    say("=== 4. Batch: B1, T50, T49.5/B4 (tanh H=1 with bias, n=6, |B|=3) ===")
    x = np.array([-1.0, -0.55, -0.1, 0.35, 0.8, 1.25]); n = 6
    net = Net('tanh', x, [1.0], [0.8], b=[0.0]); q = net.q
    g = np.tanh(2.5 * x - 0.3); cs = [0.6, 1.0, 1.4]
    eps = list(itertools.product([-0.1, 0.1], repeat=n))
    Ys = np.array([c * g + np.array(e) for c in cs for e in eps]); NC = len(Ys)
    Yhat0 = net.outputs(np.zeros(net.H + q))
    batches = list(itertools.combinations(range(n), 3))
    infos = []
    for B in batches:
        keys = np.round(Ys[:, list(B)], 10)
        uq, inv = np.unique(keys, axis=0, return_inverse=True)
        for u in range(len(uq)):
            infos.append((B, np.where(inv.ravel() == u)[0]))
    say(f"{NC} target configurations (prob 1/{NC} each), {len(batches)} batches, {len(infos)} information sets")
    box = net.bbox()

    def Lfull(d, Y):
        return np.sum((net.outputs(d) - Y) ** 2) / (2 * n)

    def condL(d, idx):
        yo = net.outputs(d)
        return np.mean(np.sum((yo[None] - Ys[idx]) ** 2, 1)) / (2 * n)

    # (a) B1 identity
    rng = np.random.default_rng(1); err = 0
    for B, idx in [infos[0], infos[len(infos) // 2], infos[-1]]:
        Yb = Ys[idx].mean(0)
        for _ in range(5):
            p = rng.normal(size=q); p *= rng.uniform(.1, .99) / net.r(p)[0]
            d = np.concatenate([rng.normal(size=1), p]); yo = net.outputs(d)
            Lbar = np.sum(0.5 * yo ** 2 - yo * Yb) / n + np.mean(np.sum(0.5 * Ys[idx] ** 2, 1)) / n
            err = max(err, abs(condL(d, idx) - Lbar))
    say(f"(a) B1: max |E[L(theta+d)|I] - (Lbar(d) + const)| over 15 steps = {err:.2e}")
    RESULTS['B1_err'] = float(err)

    # (b) T50 moment series for the first batch
    B = list(batches[0]); X = Ys[:, B]; E = Yhat0[None] - Ys
    Ebar = np.zeros_like(E)
    for Bi, idx in infos:
        if list(Bi) == B:
            Ebar[idx] = E[idx].mean(0)
    Xs = (X - X.mean(0)) / X.std(0)
    t50 = []
    for m in range(0, 8):
        exps = [e for e in itertools.product(range(m + 1), repeat=3) if sum(e) <= m]
        F = np.stack([np.prod(Xs ** np.array(e), 1) for e in exps], 1)
        Gm = F.T @ F / NC; rhs = F.T @ E / NC              # E[X^a X^a'], E[E X^a]
        c = np.linalg.lstsq(Gm, rhs, rcond=1e-14)[0]
        PiE = F @ c
        l2 = np.sqrt(np.mean(np.sum((PiE - Ebar) ** 2, 1))); mx = np.abs(PiE - Ebar).max()
        t50.append(dict(m=m, n_monomials=len(exps), L2=float(l2), max=float(mx)))
        say(f"(b) T50 degree m={m} ({len(exps):3d} moments-equations): L2 |Pi_m E - Ebar| = {l2:.3e}, max = {mx:.3e}")
    RESULTS['T50'] = t50

    # (c) d_B from the Laplace formula vs the minimiser, (d) B4.1
    Yprior = Ys.mean(0)
    dprior = global_min(net, Yprior, box=box, K=4)[0][1]
    pick = list(range(0, len(infos), max(1, len(infos) // 8)))[:8]
    cres = []
    for k in pick:
        B, idx = infos[k]; Yb = Ys[idx].mean(0)
        mB = global_min(net, Yb, box=box, K=4); dB = mB[0][1]
        lp = laplace(net, Yb, [10.0 ** j for j in range(0, 10)], box=box)
        dl = lp[-1]['d']
        dbatch = global_min(net, Ys[idx[0]], box=box, rows=list(B), K=4)[0][1]
        rnd = []
        for _ in range(300):
            p = rng.normal(size=q); p *= rng.uniform(0, 1) / net.r(p)[0]
            rnd.append(condL(np.concatenate([rng.normal(scale=.5, size=1), p]), idx))
        vals = dict(dB=condL(dB, idx), laplace=condL(dl, idx), batchfit=condL(dbatch, idx),
                    prior=condL(dprior, idx), best_random=min(rnd))
        ok = vals['dB'] <= min(vals['batchfit'], vals['prior'], vals['best_random']) + 1e-12
        cres.append(dict(info=k, dist=float(np.linalg.norm(dl - dB)), r=float(net.r(dB[1:])[0]),
                         ties=len([m for m in mB if m[0] < mB[0][0] + 1e-9]), B41=bool(ok), **{kk: float(v) for kk, v in vals.items()}))
        say(f"(c,d) I#{k:3d} B={B}: |dbar_beta(1e9)-d_B|={np.linalg.norm(dl-dB):.2e}  r(p_B)={net.r(dB[1:])[0]:.5f}  "
            f"E[L|I]: d_B {vals['dB']:.5f}  Laplace {vals['laplace']:.5f}  batch-fit {vals['batchfit']:.5f}  "
            f"prior {vals['prior']:.5f}  best of 300 random {vals['best_random']:.5f}  B4.1 ok: {ok}")
    RESULTS['batch_c'] = cres

    # (e) B4.2: average over the joint law, all information sets
    tot = dict(dB=0., batchfit=0., prior=0.); ncap = 0
    for B, idx in infos:
        PI = (1 / len(batches)) * (len(idx) / NC)
        Yb = Ys[idx].mean(0)
        dB = global_min(net, Yb, box=box, K=4, N=151)[0][1]
        ncap += net.r(dB[1:])[0] > 1 - 1e-6
        dbatch = global_min(net, Ys[idx[0]], box=box, rows=list(B), K=4, N=151)[0][1]
        for key, dd in [('dB', dB), ('batchfit', dbatch), ('prior', dprior)]:
            tot[key] += PI * condL(dd, idx)
    orc = 0.
    for c in range(NC):
        orc += Lfull(global_min(net, Ys[c], box=box, K=4, N=151)[0][1], Ys[c]) / NC
    tot['oracle (knows all targets)'] = orc
    say(f"(e) B4.2 expected full-data loss over targets and batches: " +
        ", ".join(f"{k} {v:.6f}" for k, v in tot.items()))
    say(f"    d_B capped (at the edge of R) in {ncap} of {len(infos)} information sets")
    RESULTS['B4.2'] = dict(tot, n_capped=int(ncap), n_info=len(infos))


if __name__ == '__main__':
    which = sys.argv[1:] or ['region', 'full', 'ties', 'batch']
    if 'region' in which: test_region()
    if 'full' in which: test_full()
    if 'ties' in which: test_ties()
    if 'batch' in which: test_batch()
    with open('results.json', 'w') as f:
        json.dump(RESULTS, f, indent=1, default=lambda o: o.tolist() if hasattr(o, 'tolist') else str(o))
    say("done")
