"""ANALYSIS (fork, 2026-10-18): can the expensive rough-end solve be cached and reused for later steps? Stored checkpoint; a short
trajectory (STEPS steps) taken with the cached step only; exact products.

Refresh (once, at the start): Lanczos on G_B0 = (2/N) J^T J on a refresh batch B0 (NC pairs), started from B0's gradient, M steps with
full reorthogonalisation; Ritz pairs (theta_j, y_j) and residuals ||G y_j - theta_j y_j||. Kept: the pairs with residual <= TAU (theta_j +
mu) (poorly converged small Ritz vectors carry pieces of the top directions and would get huge steps). Cached step for any gradient g:
  Delta = - c sum_kept y_j (y_j . g) / (theta_j + mu)      (no products: M inner products of parameter vectors)
Every step t, from the current weights, on a fresh gradient batch (BS pairs), each candidate tried and reverted:
  (a) the cached step; (b) the fresh degree-20 polynomial step of polystep.py (mu = 0.01 Lambda, curvature on 32 pairs);
  (c) at t in BIG_AT: a fresh refresh-style solve on a new NC-pair batch (what a refresh at t would give).
  Measured: held-out loss change (256 pairs, other chunks), own-batch loss change, and for (a) the guard ratio ||g + G Delta|| / ||g||
  on the step's first 32 pairs. Kernel drift: Rayleigh quotients y_j^T G_B0(w_t) y_j / theta_j for NDRIFT kept Ritz vectors spread over
  theta, on the fixed refresh batch B0. Then the cached step (a) is taken.
At t = 0: the true top a of the cached operator, (2/N) J F J^T on B0's first 32 pairs and on another 32 (Lanczos, MA steps).
  python cachestep.py  (env SEED, CK, NC, M, MU, TAU, C, STEPS, BS, BIG_AT, NDRIFT, MA)"""
import os, sys, math, json, time
os.environ.setdefault('NCACHE', '2')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, torch, torch.nn.functional as F
import repr_routes as RR
K = RR.K; E = os.environ.get; DEV = K.DEV; log = K.log; net = K.net; params = K.params
CK = E('CK', 'soap:24000'); NC = int(E('NC', 256)); M = int(E('M', 342)); MU = float(E('MU', 0.01)); TAU = float(E('TAU', 0.1)); C = float(E('C', 0.5))
STEPS = int(E('STEPS', 20)); BS = int(E('BS', 128)); BIG_AT = [int(x) for x in E('BIG_AT', '0,10,20').split(',') if x]; NDRIFT = int(E('NDRIFT', 8)); MA = int(E('MA', 20))
OUT = os.path.expandvars(E('OUT', f'$SCRATCH/kx_tests/cachestep_{CK.replace(":", "")}_s{K.SEED}.json'))
_r = np.random.default_rng(6161 + K.SEED)
def pairs(m):
    xs, ys = [], []
    for c_, o_ in zip(_r.choice(K.starts, m), _r.integers(0, K.CH, m)):
        fr = (torch.from_numpy(np.asarray(K.om[int(c_) + int(o_):int(c_) + int(o_) + K.LEAD + 1:K.LEAD], dtype=np.float32)) - K.TM) / K.TS
        xs.append(fr[0]); ys.append((fr[1] - fr[0]) / K.YSC)
    return torch.stack(xs)[:, None].to(DEV), torch.stack(ys)[:, None].to(DEV)
XH, YH = pairs(256); XO, _ = pairs(32)

@torch.no_grad()
def loss_on(X, Y): return float(sum(F.mse_loss(net(X[i:i + 32]), Y[i:i + 32]) * len(X[i:i + 32]) for i in range(0, len(X), 32)) / len(X))
def setw(W):
    with torch.no_grad():
        for p, q in zip(params, W): p.copy_(q)
def trial(Dl, X, Y):                                                 # loss changes of a step, weights restored afterwards
    w = [p.detach().clone() for p in params]; B0, H0 = loss_on(X, Y), loss_on(XH, YH)
    setw([q + d for q, d in zip(w, Dl)]); B1, H1 = loss_on(X, Y), loss_on(XH, YH); setw(w); return B1 / B0 - 1, H1 / H0 - 1

def chebyshev(Gv, b, mu, Lam, d):
    al, be = mu, Lam + mu; th = (be + al) / 2; de = (be - al) / 2; s1 = th / de; rho = 1 / s1
    x = [torch.zeros_like(t) for t in b]; r = [t.clone() for t in b]; dd = RR.scl(r, 1 / th)
    for k in range(d):
        x = RR.add(x, dd)
        if k == d - 1: break
        Ad = RR.add(Gv(dd), dd, mu); r = RR.add(r, Ad, -1.0); rn = 1 / (2 * s1 - rho)
        dd = RR.add(RR.scl(dd, rn * rho), RR.scl(r, 2 * rn / de)); rho = rn
    return RR.scl(x, 1 / (1 + 1 / math.cosh(d * math.acosh(s1))))

def refresh(X, Y):                                                   # Lanczos from the gradient; Ritz vectors overwrite the basis in place
    Gv, cnt = RR.gn(X); g = RR.flat(RR.grad(X, Y)); n = g.numel(); V = torch.zeros(M, n, device=DEV); V[0] = g / g.norm()
    T = np.zeros((M, M)); m = M; blast = 0.0
    for j in range(M):
        w = RR.flat(Gv(RR.unflat(V[j]))); T[j, j] = float(w @ V[j])
        for _ in range(2): w = w - V[:j + 1].T @ (V[:j + 1] @ w)
        b_ = float(w.norm())
        if j + 1 < M:
            if b_ < 1e-12: m = j + 1; break
            T[j, j + 1] = T[j + 1, j] = b_; V[j + 1] = w / b_
        else: blast = b_
    del Gv
    th, S = np.linalg.eigh(T[:m, :m]); res = np.abs(blast * S[-1]) if m == M else np.zeros(m)
    St = torch.from_numpy(S.T).float().to(DEV); V = V[:m]
    for c0 in range(0, n, 1 << 20): V[:, c0:c0 + (1 << 20)] = St @ V[:, c0:c0 + (1 << 20)]   # V <- S^T V: rows are Ritz vectors
    keep = res <= TAU * (th + MU)
    return V[torch.from_numpy(np.where(keep)[0]).to(DEV)].contiguous(), th[keep], th, res, cnt[0]

def cached(Y_, th_):
    f = torch.from_numpy(C / (th_ + MU)).float().to(DEV)
    return lambda g: RR.unflat(-(Y_.T @ (f * (Y_ @ RR.flat(g)))))

def top_a(Fn, X):                                                    # true top a of (2/N) J F J^T on X
    f0 = net(X); N = f0.numel()
    def Ad(u):
        gq = torch.autograd.grad(f0, params, grad_outputs=u.view_as(f0), retain_graph=True, allow_unused=True)
        W = Fn([torch.zeros_like(q) if gi is None else gi for gi, q in zip(gq, params)])
        return -(2 / N) * RR.Jv_exact(X, W).flatten()                 # Fn returns -F g
    th, _ = K.lanczos(Ad, N, MA); return float(th[0])

kind_, step = CK.split(':')
net.load_state_dict(torch.load(os.path.expandvars(f'$SCRATCH/swin_long24/state/L_{kind_}_s{K.SEED}/state_{step}.pt'), weights_only=False, map_location='cpu')['net'])
t0 = time.time(); XB0, YB0 = pairs(NC)
Yc, thc, th_all, res_all, nprod = refresh(XB0, YB0); Fc = cached(Yc, thc)
q = np.quantile(thc, [0, 0.1, 0.5, 0.9, 1]) if len(thc) else []
log(f'== {CK} seed {K.SEED}: refresh on {NC} pairs, {M} Lanczos steps ({nprod} products, {time.time() - t0:.0f}s): kept {len(thc)} of {len(th_all)} Ritz pairs '
    f'(residual <= {TAU} (theta + mu)); kept theta quantiles 0/10/50/90/100 %: ' + ', '.join(f'{x:.3g}' for x in q) + f'; all theta from {th_all.min():.3g} to {th_all.max():.3g}')
R = dict(nc=NC, M=M, mu=MU, tau=TAU, c=C, kept=len(thc), theta_kept=thc.tolist(), theta_all=th_all.tolist(), res_all=res_all.tolist(), steps=[])
ta_same, ta_other = top_a(Fc, XB0[:32]), top_a(Fc, XO); R['top_a'] = dict(refresh_batch=ta_same, other_batch=ta_other)
log(f'   cached operator: true top a {ta_same:.3f} on the refresh batch, {ta_other:.3f} on another batch (ideal <= {C})')
di = np.unique(np.linspace(0, len(thc) - 1, min(NDRIFT, len(thc))).round().astype(int)); Gv0 = None
for t in range(STEPS + 1):
    X, Y = pairs(BS); g = RR.grad(X, Y); row = dict(t=t)
    Gb, _ = RR.gn(XB0); dr = [RR.dot(RR.unflat(Yc[j]), Gb(RR.unflat(Yc[j]))) / thc[j] for j in di]; del Gb
    row['drift'] = dict(theta=[float(thc[j]) for j in di], ratio=[float(x) for x in dr])
    Da = Fc(g); row['cached'] = trial(Da, X, Y)
    Gs, _ = RR.gn(X[:32]); u = Gs(Da); row['guard'] = RR.nrm(RR.add(g, u)) / RR.nrm(g)
    thl, Ul, _ = RR.lanczos_param(Gs, 20, seed=t); del Ul; Lam = 1.5 * thl[0]
    Db = RR.scl(chebyshev(Gs, g, 0.01 * Lam, Lam, 20), -C); del Gs; row['poly20'] = trial(Db, X, Y)
    if t in BIG_AT:
        XN, YN = pairs(NC); Yn, thn, _, _, _ = refresh(XN, YN); Dc = cached(Yn, thn)(g); row['fresh_big'] = trial(Dc, X, Y); row['fresh_kept'] = len(thn); del Yn
    log(f'   step {t:2d}: held-out change cached {row["cached"][1]:+.2%} (own {row["cached"][0]:+.2%}, guard {row["guard"]:.3f}) | fresh poly d20 {row["poly20"][1]:+.2%} (own {row["poly20"][0]:+.2%})'
        + (f' | fresh big solve {row["fresh_big"][1]:+.2%} (own {row["fresh_big"][0]:+.2%})' if 'fresh_big' in row else '')
        + ' | drift theta(w_t)/theta: ' + ', '.join(f'{a:.3g}:{b:.3f}' for a, b in zip(row['drift']['theta'], row['drift']['ratio'])) + f' | {time.time() - t0:.0f}s')
    R['steps'].append(row); json.dump(R, open(OUT, 'w'), default=float)
    if t < STEPS:
        with torch.no_grad():
            for p, d in zip(params, Da): p.add_(d)
R['H_end'] = loss_on(XH, YH); json.dump(R, open(OUT, 'w'), default=float); log(f'wrote {OUT}; held-out loss at the end {R["H_end"]:.5e} ({time.time() - t0:.0f}s)')
