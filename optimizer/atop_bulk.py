"""ANALYSIS (fork, 2026-10-19; STABLE_PER_MODE_OPTIMIZER.md 18, the Swin chat's request): a_top for the bulk step rule of bulkstep.py.
    a_top = lambda_max( P^1/2 (I - U U^T) G (I - U U^T) P^1/2 ) ,   P = per layer Q_L (x) Q_R diag(c / d) (Q_L (x) Q_R)^T, elementwise c / d
the largest step size any true direction experiences under the bulk's per-coordinate rule (momentum-free, filter off, no clip: the clip
only shrinks steps), with U the exact top modes the hybrid takes (the same stored Ritz vectors, theta >= THMIN). Same quantity as
atop_scan.py (SOAP's P), so the two compare directly; ideal <= c for an exact basis, <= 1 no flip, < 2 stable.
Also MODE=count: stochastic Lanczos quadrature counts of eigenvalues above THR, as atop_scan.py. G on NC independent pairs
(the same rng key as atop_scan.py). Needs the saved bulk basis (bulkstep.py with SAVE_BASIS=... STEPS=0).
  python atop_bulk.py  (env SEED, CK, BB, NC, MS, CS, MODE, NV, THR, OUT)"""
import os, sys, math, json, time
os.environ.setdefault('NCACHE', '2')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, torch, torch.nn as nn, torch.nn.functional as F
import repr_routes as RR
K = RR.K; E = os.environ.get; DEV = K.DEV; log = K.log; net = K.net; params = K.params
torch.backends.cuda.matmul.allow_tf32 = False; torch.backends.cudnn.allow_tf32 = False
CK = E('CK', 'soap:24000'); NC = int(E('NC', 256)); MS = int(E('MS', 30)); CS = int(E('CS', 64)); MODE = E('MODE', 'top'); NV = int(E('NV', 6))
THR = [float(x) for x in E('THR', '0.5,1,2,10').split(',')]
BB = os.path.expandvars(E('BB', f'$SCRATCH/bulkstep/basis_kfac_s{K.SEED}.pt'))
OUT = os.path.expandvars(E('OUT', f'$SCRATCH/bulkstep/atop_{MODE}_{os.path.basename(BB)[:-3]}.json'))
n = sum(q.numel() for q in params); flat = RR.flat; unflat = RR.unflat; PIDX = {id(p): i for i, p in enumerate(params)}
kind_, step = CK.split(':')
net.load_state_dict(torch.load(os.path.expandvars(f'$SCRATCH/swin_long24/state/L_{kind_}_s{K.SEED}/state_{step}.pt'), weights_only=False, map_location='cpu')['net'])
bb = torch.load(BB, weights_only=False); C = bb['c']
MODS = [(nm, m) for nm, m in net.named_modules() if isinstance(m, (nn.Linear, nn.Conv2d))]
OWN = set()
for nm, m in MODS:
    OWN.add(PIDX[id(m.weight)])
    if m.bias is not None: OWN.add(PIDX[id(m.bias)])
EW = [i for i in range(len(params)) if i not in OWN]
Q = {li: (bb['Q'][li][0].to(DEV), bb['Q'][li][1].to(DEV)) for li in range(len(MODS))}
SQ = {li: (C / bb['d'][str(li)].to(DEV).clamp_min(1e-30)).sqrt() for li in range(len(MODS))}
SE = {i: (C / bb['d'][str(('e', i))].to(DEV).clamp_min(1e-30)).sqrt() for i in EW}
def to_mat(m, V):
    w = V[PIDX[id(m.weight)]]; w = w.reshape(w.shape[0], -1)
    return torch.cat([w, V[PIDX[id(m.bias)]][:, None]], 1) if m.bias is not None else w
def from_mat(m, M_, out):
    w = m.weight
    if m.bias is not None: out[PIDX[id(w)]] = M_[:, :-1].reshape(w.shape); out[PIDX[id(m.bias)]] = M_[:, -1].contiguous()
    else: out[PIDX[id(w)]] = M_.reshape(w.shape)
def Phalf(V):
    out = [None] * len(params)
    for li, (nm, m) in enumerate(MODS):
        QL, QR = Q[li]; from_mat(m, QL @ ((QL.T @ to_mat(m, V) @ QR) * SQ[li]) @ QR.T, out)
    for i in EW: out[i] = V[i] * SE[i]
    return out
def pairs(m, key):                                                   # = atop_scan.py: the same independent set
    _r = np.random.default_rng([5151, K.SEED, key, m]); xs, ys = [], []
    for c_, o_ in zip(_r.choice(K.starts, m), _r.integers(0, K.CH, m)):
        fr = (torch.from_numpy(np.asarray(K.om[int(c_) + int(o_):int(c_) + int(o_) + K.LEAD + 1:K.LEAD], dtype=np.float32)) - K.TM) / K.TS
        xs.append(fr[0]); ys.append((fr[1] - fr[0]) / K.YSC)
    return torch.stack(xs)[:, None], torch.stack(ys)[:, None]
X, _ = pairs(NC, 1); N = X[0].numel() * len(X)
def Gv(v):
    V = unflat(v); out = torch.zeros(n, device=DEV)
    for c0 in range(0, len(X), CS):
        Xc = X[c0:c0 + CS].to(DEV); f = net(Xc); u = RR.Jv_exact(Xc, V)
        g = torch.autograd.grad(f, params, grad_outputs=u, allow_unused=True)
        out += (2 / N) * flat([torch.zeros_like(q) if gi is None else gi for gi, q in zip(g, params)])
    return out
dU = torch.load(bb['basis'], weights_only=False); th = torch.as_tensor(dU['th']); res = torch.as_tensor(dU['res']); keep = (th >= bb['thmin']) & (res <= 0.1 * th)
U = dU['V'][torch.nonzero(keep).flatten()].to(DEV).float(); U /= U.norm(dim=1, keepdim=True); del dU
Pj = lambda v: v - U.T @ (U @ v)
def Op(v): y = Pj(flat(Phalf(unflat(v)))); y = Pj(Gv(y)); return flat(Phalf(unflat(y)))
def lanczos(v0):
    Vb = torch.zeros(MS, n, device=DEV); Vb[0] = v0 / v0.norm(); T = np.zeros((MS, MS)); m = MS
    for j in range(MS):
        w = Op(Vb[j]); T[j, j] = float(w @ Vb[j])
        for _ in range(2): w = w - Vb[:j + 1].T @ (Vb[:j + 1] @ w)
        b_ = float(w.norm())
        if j + 1 < MS:
            if b_ < 1e-12: m = j + 1; break
            T[j, j + 1] = T[j + 1, j] = b_; Vb[j + 1] = w / b_
    del Vb; return np.linalg.eigh(T[:m, :m])
log(f'== atop_bulk {CK} seed {K.SEED}: bulk rule {bb["mode"]} (c {C}) from {BB}; {U.shape[0]} exact top modes projected out; G on {NC} pairs; {MS} Lanczos steps; mode {MODE}')
gen = torch.Generator(device=DEV); gen.manual_seed(99 + K.SEED); t0 = time.time(); R = dict(mode=MODE, rule=bb['mode'], c=C, ntop=int(U.shape[0]))
if MODE == 'top':
    ev, _ = lanczos(torch.randn(n, device=DEV, generator=gen)); top = sorted(ev.tolist(), reverse=True)[:6]; R['top'] = top
    log(f'   a_top = {top[0]:.4g} (next {", ".join(f"{x:.3g}" for x in top[1:])}) ({time.time() - t0:.0f}s)')
else:
    nproj = n - U.shape[0]; cnt = {t_: [] for t_ in THR}
    for r in range(NV):
        ev, S = lanczos(torch.randn(n, device=DEV, generator=gen)); w = S[0] ** 2
        for t_ in THR: cnt[t_].append(nproj * float(w[ev > t_].sum()))
    R['count'] = {str(t_): [float(np.mean(v)), float(np.std(v) / math.sqrt(NV))] for t_, v in cnt.items()}
    log('   eigenvalues above ' + ', '.join(f'{t_:g}: {np.mean(v):.3g} +- {np.std(v) / math.sqrt(NV):.2g}' for t_, v in cnt.items()) + f' ({time.time() - t0:.0f}s)')
json.dump(R, open(OUT, 'w'), default=float); log('wrote', OUT)
