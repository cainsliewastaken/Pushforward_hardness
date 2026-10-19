"""ANALYSIS (fork, 2026-10-18; STABLE_PER_MODE_OPTIMIZER.md 15.5 R1, on >= 256 curvature pairs as 15.6 item 5 requires): how much deeper
does the same number of Lanczos products resolve once the top modes are projected out (the frontier search of 15.3 item 2)?

U_k = the k largest converged Ritz vectors (residual <= 0.1 theta) of basis A, built on NCA pairs by basis_repro.py and saved in DIR.
The search runs on an independent set B (NCB pairs, the same data basis_repro.py used for its B set): Lanczos, M steps with full
reorthogonalisation, on the projected operator (I - U_k U_k^T) G_B (I - U_k U_k^T), started from (I - U_k U_k^T) g_B. Per k:
  - Ritz pairs (theta, residual) of the search, reported against theta as in the 15.1 table: pairs, median res / theta, share converged;
  - the leak: the search's top Ritz value against theta_{k+1} of A (1 = the projection removed the top cleanly; above 1 = curvature of
    the kept vectors leaking into the search operator);
  - the deepest converged theta.
k = 0 is the undeflated search with the same M (the baseline). Exact products, chunked over CS pairs.
  python r1_search.py  (env SEED, CK, NCA, NCB, M, KS, CS, DIR, OUT)"""
import os, sys, math, json, time
os.environ.setdefault('NCACHE', '2')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, torch, torch.nn.functional as F
import repr_routes as RR
K = RR.K; E = os.environ.get; DEV = K.DEV; log = K.log; net = K.net; params = K.params
CK = E('CK', 'soap:24000'); NCA = int(E('NCA', 1024)); NCB = int(E('NCB', 256)); M = int(E('M', 200)); CS = int(E('CS', 64))
KS = [int(x) for x in E('KS', '0,100,200,-1').split(',')]; TAU = 0.1
DIR = os.path.expandvars(E('DIR', '$SCRATCH/basis_repro'))
OUT = os.path.expandvars(E('OUT', f'$SCRATCH/basis_repro/r1_s{K.SEED}_ks{"_".join(map(str, KS))}.json'))

def pairs(m, tag):                                                   # identical to basis_repro.py: the same B set
    _r = np.random.default_rng([9191, K.SEED, {'A': 0, 'B': 1}[tag], m]); xs, ys = [], []
    for c_, o_ in zip(_r.choice(K.starts, m), _r.integers(0, K.CH, m)):
        fr = (torch.from_numpy(np.asarray(K.om[int(c_) + int(o_):int(c_) + int(o_) + K.LEAD + 1:K.LEAD], dtype=np.float32)) - K.TM) / K.TS
        xs.append(fr[0]); ys.append((fr[1] - fr[0]) / K.YSC)
    return torch.stack(xs)[:, None], torch.stack(ys)[:, None]
def gn_chunked(X):
    N = X[0].numel() * len(X)
    def Gv(V):
        out = [torch.zeros_like(q) for q in params]
        for c0 in range(0, len(X), CS):
            Xc = X[c0:c0 + CS].to(DEV); f = net(Xc); u = RR.Jv_exact(Xc, V)
            for o, gi in zip(out, torch.autograd.grad(f, params, grad_outputs=u, allow_unused=True)):
                if gi is not None: o.add_(gi, alpha=2 / N)
            del f, u
        return out
    return Gv
def grad_chunked(X, Y):
    out = [torch.zeros_like(q) for q in params]
    for c0 in range(0, len(X), CS):
        Xc, Yc = X[c0:c0 + CS].to(DEV), Y[c0:c0 + CS].to(DEV); l = F.mse_loss(net(Xc), Yc, reduction='sum') / (Yc[0].numel() * len(X))
        for o, gi in zip(out, torch.autograd.grad(l, params, allow_unused=True)):
            if gi is not None: o.add_(gi)
    return out

kind_, step = CK.split(':')
net.load_state_dict(torch.load(os.path.expandvars(f'$SCRATCH/swin_long24/state/L_{kind_}_s{K.SEED}/state_{step}.pt'), weights_only=False, map_location='cpu')['net'])
dA = torch.load(f'{DIR}/basis_s{K.SEED}_nc{NCA}_A_grad.pt', weights_only=False); thA, resA = dA['th'], dA['res']
conv = np.where(resA <= TAU * thA)[0]; conv = conv[np.argsort(-thA[conv])]                  # converged pairs, largest first
log(f'== R1 {CK} seed {K.SEED}: basis A on {NCA} pairs, {len(conv)} converged Ritz pairs (theta {thA[conv].min():.3g} .. {thA[conv].max():.3g}); '
    f'search on B ({NCB} pairs), {M} Lanczos steps per k')
XB, YB = pairs(NCB, 'B'); Gv = gn_chunked(XB); g = RR.flat(grad_chunked(XB, YB)); n = g.numel()
edges = [0, 1e-4, 1e-3, 1e-2, 0.1, 1, 10, 100, 1e9]; R = dict(nca=NCA, ncb=NCB, M=M, runs=[])
for k in KS:
    k = len(conv) if k < 0 else min(k, len(conv)); t0 = time.time()
    U = dA['V'][torch.from_numpy(conv[:k])].to(DEV).float() if k else None
    if U is not None: U = U / U.norm(dim=1, keepdim=True)
    Pj = (lambda x: x - U.T @ (U @ x)) if k else (lambda x: x)
    Ap = lambda x: Pj(RR.flat(Gv(RR.unflat(Pj(x)))))
    V = torch.zeros(M, n, device=DEV); v0 = Pj(g); V[0] = v0 / v0.norm(); T = np.zeros((M, M)); m = M; blast = 0.0
    for j in range(M):
        w = Ap(V[j]); T[j, j] = float(w @ V[j])
        for _ in range(2): w = w - V[:j + 1].T @ (V[:j + 1] @ w)
        b_ = float(w.norm())
        if j + 1 < M:
            if b_ < 1e-12: m = j + 1; break
            T[j, j + 1] = T[j + 1, j] = b_; V[j + 1] = w / b_
        else: blast = b_
    del V, U
    th, S = np.linalg.eigh(T[:m, :m]); res = np.abs(blast * S[-1]) if m == M else np.zeros(m)
    nxt = float(thA[conv[k]]) if k < len(conv) else float('nan'); cv = res <= TAU * th
    row = dict(k=k, theta_kth=float(thA[conv[k - 1]]) if k else None, theta_next=nxt, top=float(th.max()), leak=float(th.max()) / nxt if k else None,
               deepest_converged=float(th[cv].min()) if cv.any() else None, theta=th.tolist(), res=res.tolist(), secs=time.time() - t0)
    R['runs'].append(row)
    log(f'   k = {k}' + (f' (kept down to theta {row["theta_kth"]:.3g}; next A theta {nxt:.3g})' if k else ' (no projection)')
        + f': search top {row["top"]:.4g}' + (f' = {row["leak"]:.3f} x next A theta' if k else '') + f'; {int(cv.sum())} of {m} converged, deepest converged theta '
        + (f'{row["deepest_converged"]:.3g}' if cv.any() else '-') + f' ({row["secs"]:.0f}s)')
    for lo, hi in zip(edges[:-1], edges[1:]):
        sel = (th >= lo) & (th < hi)
        if sel.any(): log(f'      theta [{lo:7.0e}, {hi:7.0e}): {int(sel.sum()):4d} pairs, median res/theta {np.median(res[sel] / th[sel]):.3g}, converged {cv[sel].mean():.2f}')
    json.dump(R, open(OUT, 'w'), default=float)
log('wrote', OUT)
