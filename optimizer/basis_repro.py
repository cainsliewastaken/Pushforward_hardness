"""ANALYSIS (fork, 2026-10-18; STABLE_PER_MODE_OPTIMIZER.md 13.3): is the rough end of a Lanczos basis of G a property of the data or of
the curvature batch? Stored checkpoint, nothing trained, exact products (chunked over CS pairs so large sets fit).

Two independent curvature sets A and B of NC training pairs. For each, Lanczos on G_X = (2/N) J_X^T J_X, M steps with full
reorthogonalisation, started from X's gradient (START=grad) or a random vector (START=rand); Ritz pairs (theta_j, y_j), residuals
||G y_j - theta_j y_j|| = |beta_M s_Mj|. Reported against theta (bins are display only):
  conv     : fraction of Ritz pairs with residual <= 0.1 theta (resolved well enough to take a full-size step on);
  overlap  : ||Y_B^T y_j^A||^2, A's Ritz vector inside B's whole Ritz subspace (1 = shared direction; a random direction gives ~M / n);
  overlapc : the same against B's converged Ritz vectors only;
  transfer : y_j^T G_B y_j / theta_j^A for NT of A's vectors spread over theta (1 = the curvature is the same on independent data).
CTRL=1 also builds A again from the other start (same data), to separate the start from the data.
  python basis_repro.py  (env SEED, CK, NC, M, CS, START, NT, CTRL, OUT)"""
import os, sys, math, json, time
os.environ.setdefault('NCACHE', '2')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, torch, torch.nn.functional as F
import repr_routes as RR
K = RR.K; E = os.environ.get; DEV = K.DEV; log = K.log; net = K.net; params = K.params
CK = E('CK', 'soap:24000'); NC = int(E('NC', 256)); M = int(E('M', 342)); CS = int(E('CS', 64)); START = E('START', 'grad'); NT = int(E('NT', 48))
CTRL = int(E('CTRL', 0)); TAU = 0.1
OUT = os.path.expandvars(E('OUT', f'$SCRATCH/kx_tests/basis_repro_{CK.replace(":", "")}_s{K.SEED}_nc{NC}.json'))
_r = np.random.default_rng(9191 + K.SEED)
def pairs(m):
    xs, ys = [], []
    for c_, o_ in zip(_r.choice(K.starts, m), _r.integers(0, K.CH, m)):
        fr = (torch.from_numpy(np.asarray(K.om[int(c_) + int(o_):int(c_) + int(o_) + K.LEAD + 1:K.LEAD], dtype=np.float32)) - K.TM) / K.TS
        xs.append(fr[0]); ys.append((fr[1] - fr[0]) / K.YSC)
    return torch.stack(xs)[:, None], torch.stack(ys)[:, None]        # kept on the CPU; chunks moved per product

def gn_chunked(X):                                                   # G v = (2/N) sum over chunks J_c^T J_c v, N = all outputs of X
    N = X[0].numel() * len(X); cnt = [0]
    def Gv(V):
        cnt[0] += 1; out = [torch.zeros_like(q) for q in params]
        for c0 in range(0, len(X), CS):
            Xc = X[c0:c0 + CS].to(DEV); f = net(Xc); u = RR.Jv_exact(Xc, V)
            g = torch.autograd.grad(f, params, grad_outputs=u, allow_unused=True)
            for o, gi in zip(out, g):
                if gi is not None: o.add_(gi, alpha=2 / N)
            del f, u, g
        return out
    return Gv, cnt
def grad_chunked(X, Y):
    out = [torch.zeros_like(q) for q in params]
    for c0 in range(0, len(X), CS):
        Xc, Yc = X[c0:c0 + CS].to(DEV), Y[c0:c0 + CS].to(DEV); l = F.mse_loss(net(Xc), Yc, reduction='sum') / Yc.numel() / (len(X) / len(Xc))
        for o, gi in zip(out, torch.autograd.grad(l, params, allow_unused=True)):
            if gi is not None: o.add_(gi)
    return out

def basis(X, Y, start):
    Gv, cnt = gn_chunked(X); n = sum(q.numel() for q in params)
    if start == 'grad': v0 = RR.flat(grad_chunked(X, Y))
    else: g_ = torch.Generator(device=DEV); g_.manual_seed(5 + K.SEED); v0 = torch.randn(n, device=DEV, generator=g_)
    V = torch.zeros(M, n, device=DEV); V[0] = v0 / v0.norm(); T = np.zeros((M, M)); m = M; blast = 0.0; t0 = time.time()
    for j in range(M):
        w = RR.flat(Gv(RR.unflat(V[j]))); T[j, j] = float(w @ V[j])
        for _ in range(2): w = w - V[:j + 1].T @ (V[:j + 1] @ w)
        b_ = float(w.norm())
        if j + 1 < M:
            if b_ < 1e-12: m = j + 1; break
            T[j, j + 1] = T[j + 1, j] = b_; V[j + 1] = w / b_
        else: blast = b_
    th, S = np.linalg.eigh(T[:m, :m]); res = np.abs(blast * S[-1]) if m == M else np.zeros(m)
    St = torch.from_numpy(S.T).float().to(DEV); V = V[:m]
    for c0 in range(0, n, 1 << 20): V[:, c0:c0 + (1 << 20)] = St @ V[:, c0:c0 + (1 << 20)]
    log(f'   basis on {len(X)} pairs ({start} start): {m} Ritz pairs, theta {th.min():.3g} .. {th.max():.3g}, {int((res <= TAU * th).sum())} with residual <= {TAU} theta; '
        f'{cnt[0]} products, {time.time() - t0:.0f}s')
    return V.cpu(), th, res, Gv

kind_, step = CK.split(':')
net.load_state_dict(torch.load(os.path.expandvars(f'$SCRATCH/swin_long24/state/L_{kind_}_s{K.SEED}/state_{step}.pt'), weights_only=False, map_location='cpu')['net'])
XA, YA = pairs(NC); XB, YB = pairs(NC)
log(f'== {CK} seed {K.SEED}: two independent curvature sets of {NC} pairs, {M} Lanczos steps each, {START} start')
YAv, thA, resA, _ = basis(XA, YA, START)
YBv, thB, resB, GvB = basis(XB, YB, START)
R = dict(nc=NC, M=M, start=START, thA=thA.tolist(), resA=resA.tolist(), thB=thB.tolist(), resB=resB.tolist())
YBg = YBv.to(DEV); convB = torch.from_numpy(resB <= TAU * thB).to(DEV)
ov, ovc = [], []
for j0 in range(0, len(thA), 64):
    P = YAv[j0:j0 + 64].to(DEV) @ YBg.T; ov += (P ** 2).sum(1).tolist(); ovc += (P[:, convB] ** 2).sum(1).tolist()
del YBg
idx = np.unique(np.round(np.geomspace(1, len(thA), NT)).astype(int) - 1)  # spread over theta, denser toward the top
tr = {}
for j in idx:
    y = RR.unflat(YAv[j].to(DEV)); tr[int(j)] = RR.dot(y, GvB(y)) / thA[j]
R.update(overlap=ov, overlap_conv=ovc, transfer=tr)
n = sum(q.numel() for q in params); log(f'   random-direction overlap would be ~{len(thB) / n:.1e}')
edges = [0, 1e-4, 1e-3, 1e-2, 0.1, 1, 10, 100, 1e9]
log('   theta range        | pairs | converged (res <= 0.1 theta) | overlap with B (all / converged), median | curvature on B / on A, median (n)')
for lo, hi in zip(edges[:-1], edges[1:]):
    sel = [j for j in range(len(thA)) if lo <= thA[j] < hi]
    if not sel: continue
    conv = np.mean([resA[j] <= TAU * thA[j] for j in sel]); o = np.median([ov[j] for j in sel]); oc = np.median([ovc[j] for j in sel])
    t_ = [tr[j] for j in sel if j in tr]
    log(f'   [{lo:7.0e}, {hi:7.0e}) | {len(sel):5d} | {conv:6.2f} | {o:.3f} / {oc:.3f} | ' + (f'{np.median(t_):.3f} ({len(t_)})' if t_ else '-'))
if CTRL:
    other = 'rand' if START == 'grad' else 'grad'; YA2, thA2, resA2, _ = basis(XA, YA, other); Yg = YA2.to(DEV)
    oc2 = []
    for j0 in range(0, len(thA), 64): oc2 += ((YAv[j0:j0 + 64].to(DEV) @ Yg.T) ** 2).sum(1).tolist()
    R.update(ctrl_start=other, ctrl_overlap=oc2, thA2=thA2.tolist(), resA2=resA2.tolist())
    log(f'   control: A from the {other} start, overlap with A from the {START} start, by theta:')
    for lo, hi in zip(edges[:-1], edges[1:]):
        sel = [j for j in range(len(thA)) if lo <= thA[j] < hi]
        if sel: log(f'   [{lo:7.0e}, {hi:7.0e}) | {len(sel):5d} | {np.median([oc2[j] for j in sel]):.3f}')
json.dump(R, open(OUT, 'w'), default=float); log('wrote', OUT)
