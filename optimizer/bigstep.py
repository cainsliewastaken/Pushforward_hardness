"""ANALYSIS (fork, 2026-10-18): one high-degree polynomial step that reaches the rough end (the amortised-cost idea: an occasional fresh,
nonnegative-residual step of degree D down to lambda ~ LMIN, cheap steps in between). Stored checkpoint, nothing trained, exact products.
Question: does such a step drain the residual at the rough end on held-out data, or only on its own batch? And how does that depend on
the curvature batch size?

Per arm: the step's batch B (NC pairs; gradient and curvature on B). Lambda = 1.5 x the top eigenvalue of G_B (Lanczos); the polynomial on
[mu, Lambda + mu] of degree d, step Delta = -c q(G_B) g_B; stage error on B's first 32 pairs. Measured before and after the step, from
the same weights: the loss on B; the loss on a held-out set H (256 pairs from other chunks); the residual's spectral distribution on a
held-out probe batch P (32 pairs; Lanczos on its kernel started from its residual, MS steps), as energy at lambda >= a grid of values.
Arms: (NC, mu, d) in ARMS, e.g. 32:2.9:20 (the current step), 32:0.01:342, 256:0.01:342.
  python bigstep.py  (env SEED, CK, ARMS, C, MS)"""
import os, sys, math, json, time
os.environ.setdefault('NCACHE', '2')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, torch, torch.nn.functional as F
import repr_routes as RR
K = RR.K; E = os.environ.get; DEV = K.DEV; log = K.log; net = K.net; params = K.params
CK = E('CK', 'soap:24000'); C = float(E('C', 0.5)); MS = int(E('MS', 40))
ARMS = [tuple(float(x) for x in a.split(':')) for a in E('ARMS', '32:2.9:20,32:0.01:342,256:0.01:342').split(',')]
GRID = [100, 10, 1, 0.3, 0.1, 0.03, 0.01, 0.003, 0.001]
OUT = os.path.expandvars(E('OUT', f'$SCRATCH/kx_tests/bigstep_{CK.replace(":", "")}_s{K.SEED}.json'))
_r = np.random.default_rng(7070 + K.SEED)
def pairs(m):
    xs, ys = [], []
    for c_, o_ in zip(_r.choice(K.starts, m), _r.integers(0, K.CH, m)):
        fr = (torch.from_numpy(np.asarray(K.om[int(c_) + int(o_):int(c_) + int(o_) + K.LEAD + 1:K.LEAD], dtype=np.float32)) - K.TM) / K.TS
        xs.append(fr[0]); ys.append((fr[1] - fr[0]) / K.YSC)
    return torch.stack(xs)[:, None].to(DEV), torch.stack(ys)[:, None].to(DEV)
XH, YH = pairs(256); XP, YP = pairs(32)

def chebyshev(Gv, b, mu, Lam, d):
    al, be = mu, Lam + mu; th = (be + al) / 2; de = (be - al) / 2; s1 = th / de; rho = 1 / s1
    x = [torch.zeros_like(t) for t in b]; r = [t.clone() for t in b]; dd = RR.scl(r, 1 / th)
    for k in range(d):
        x = RR.add(x, dd)
        if k == d - 1: break
        Ad = RR.add(Gv(dd), dd, mu); r = RR.add(r, Ad, -1.0); rn = 1 / (2 * s1 - rho)
        dd = RR.add(RR.scl(dd, rn * rho), RR.scl(r, 2 * rn / de)); rho = rn
    eps = 1 / math.cosh(d * math.acosh(s1)); return RR.scl(x, 1 / (1 + eps)), eps

@torch.no_grad()
def loss_on(X, Y): return float(sum(F.mse_loss(net(X[i:i + 32]), Y[i:i + 32]) * len(X[i:i + 32]) for i in range(0, len(X), 32)) / len(X))

def spectrum(X, Y):
    f0 = net(X); N = f0.numel(); r = (f0 - Y).detach().flatten(); e2 = float(r @ r)
    def Kv(v):
        gq = torch.autograd.grad(f0, params, grad_outputs=v.view_as(f0), retain_graph=True, allow_unused=True)
        return (2 / N) * RR.Jv_exact(X, [torch.zeros_like(q) if gi is None else gi for gi, q in zip(gq, params)]).flatten()
    Q = torch.zeros(MS, N, device=DEV); Q[0] = r / r.norm(); T = np.zeros((MS, MS)); mm = MS
    for j in range(MS):
        w = Kv(Q[j]); T[j, j] = float(w @ Q[j]); w = w - Q[:j + 1].T @ (Q[:j + 1] @ w); w = w - Q[:j + 1].T @ (Q[:j + 1] @ w)
        if j + 1 < MS:
            b_ = float(w.norm())
            if b_ < 1e-12: mm = j + 1; break
            T[j, j + 1] = T[j + 1, j] = b_; Q[j + 1] = w / b_
    th, V = np.linalg.eigh(T[:mm, :mm]); wts = e2 * V[0] ** 2; del Q, f0
    return dict(energy=e2, above=[float(wts[th >= x].sum()) for x in GRID], theta=th.tolist(), weight=wts.tolist())

kind_, step = CK.split(':')
net.load_state_dict(torch.load(os.path.expandvars(f'$SCRATCH/swin_long24/state/L_{kind_}_s{K.SEED}/state_{step}.pt'), weights_only=False, map_location='cpu')['net'])
w0 = [p.detach().clone() for p in params]
H0 = loss_on(XH, YH); S0 = spectrum(XP, YP)
log(f'== {CK} seed {K.SEED}: held-out loss {H0:.5e}; held-out probe residual energy {S0["energy"]:.4e}, at lambda >= ' + ', '.join(f'{x:g}: {a:.1f}' for x, a in zip(GRID, S0['above'])))
R = dict(H0=H0, S0=S0, grid=GRID, arms=[])
for nc, mu, d in ARMS:
    nc, d = int(nc), int(d); t0 = time.time()
    with torch.no_grad():
        for p, q0 in zip(params, w0): p.copy_(q0)
    X, Y = pairs(nc); B0 = loss_on(X, Y); g = RR.grad(X, Y); Gv, cnt = RR.gn(X)
    th, U, _ = RR.lanczos_param(Gv, 20, seed=1); del U; Lam = 1.5 * th[0]
    y, eps = chebyshev(Gv, g, mu, Lam, d); Dl = RR.scl(y, -C); jd = RR.Jv_exact(X[:32], Dl); del Gv
    with torch.no_grad():
        f0 = net(X[:32])
        for p, q0, dd in zip(params, w0, Dl): p.copy_(q0 + dd)
        f1 = net(X[:32])
    rho = float((f1 - f0 - jd).norm() / jd.norm()); B1 = loss_on(X, Y); H1 = loss_on(XH, YH); S1 = spectrum(XP, YP)
    row = dict(nc=nc, mu=mu, d=d, Lam=Lam, top=th[0], eps=eps, step_norm=RR.nrm(Dl), rho=rho, B0=B0, B1=B1, H1=H1, S1=S1, products=cnt[0], secs=time.time() - t0)
    R['arms'].append(row)
    log(f'   curvature on {nc} pairs, mu {mu:g}, degree {d}: |step| {row["step_norm"]:.3e}, stage error {rho:.4f} | own-batch loss {B0:.4e} -> {B1:.4e} ({B1 / B0 - 1:+.1%}) | '
        f'held-out loss {H0:.4e} -> {H1:.4e} ({H1 / H0 - 1:+.1%}) | {cnt[0]} products, {row["secs"]:.0f}s')
    log('      held-out probe residual energy at lambda >= ' + ', '.join(f'{x:g}: {a:.1f} -> {b:.1f}' for x, a, b in zip(GRID, S0['above'], S1['above'])) + f' | total {S0["energy"]:.1f} -> {S1["energy"]:.1f}')
    json.dump(R, open(OUT, 'w'), default=float)
log('wrote', OUT)
