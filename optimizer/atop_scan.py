"""ANALYSIS (STABLE_PER_MODE_OPTIMIZER.md 17.9): the threshold k* for the hybrid. For k on KS,
    a_top(k) = lambda_max( P^1/2 (I - U_k U_k^T) G (I - U_k U_k^T) P^1/2 ) ,
the largest step size any true direction experiences under the optimizer's own per-coordinate step (P x = lr Q (Q^T x / (sqrt(v) + eps)),
SOAP's eigenbasis Q and second moment v from the saved state, momentum-free), with the top k Ritz vectors U_k of G (basis_repro.py,
converged) projected out. G on NC pairs independent of the basis's own set; Lanczos, MS steps from a random start (lower bound, converges
fast at the top). k = 0 is the optimizer as it is.
MODE=count: instead of the top, stochastic Lanczos quadrature with NV Gaussian vectors x MS steps: the number of eigenvalues of the same
operator above each of THR (n x mean over vectors of the Ritz weights above the threshold; relative error ~ sqrt(2 / (count x NV))
plus the quadrature's resolution near each threshold).
  python atop_scan.py  (env SEED, CK soap:24000 | v4:24000, BDIR, KS, NC, MS, CS, MODE top|count, NV, THR, OUT)"""
import os, sys, math, json, time
os.environ.setdefault('NCACHE', '2')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bench/third_party/soap'))
import numpy as np, torch, torch.nn.functional as F
import repr_routes as RR
from soap import SOAP
K = RR.K; E = os.environ.get; NAMES_ = [n_ for n_, _ in RR.net.named_parameters()]; DEV = K.DEV; log = K.log; net = K.net; params = K.params
torch.backends.cuda.matmul.allow_tf32 = False; torch.backends.cudnn.allow_tf32 = False
CK = E('CK', 'soap:24000'); KS = [int(x) for x in E('KS', '0,50,120,240,-1').split(',')]; NC = int(E('NC', 256)); MS = int(E('MS', 30)); CS = int(E('CS', 64))
kind_, step = CK.split(':')
BDIR = os.path.expandvars(E('BDIR', '$SCRATCH/basis_repro_v4' if kind_ == 'v4' else '$SCRATCH/basis_repro'))
MODE = E('MODE', 'top'); NV = int(E('NV', 6)); THR = [float(x) for x in E('THR', '1,2,10,50,198').split(',')]
OUT = os.path.expandvars(E('OUT', f'$SCRATCH/kx_tests/atop_{MODE}_{kind_}{step}_s{K.SEED}.json'))
n = sum(q.numel() for q in params); flat = RR.flat; unflat = RR.unflat

ckp = os.path.expandvars(f'$SCRATCH/swin_v4long/state/v4_s{K.SEED}/state_{step}.pt' if kind_ == 'v4' else f'$SCRATCH/swin_long24/state/L_{kind_}_s{K.SEED}/state_{step}.pt')
st = torch.load(ckp, weights_only=False, map_location='cpu'); net.load_state_dict(st['net'])
grp = st['opt']['param_groups'][0]; lr, eps = grp['lr'], grp['eps']
S_ = SOAP(params, lr=lr, merge_dims=True, max_precond_dim=grp['max_precond_dim'])
pe = net.pos_embed.weight                                # harness order (swin_kalman.py): 2-D+ except pos_embed, pos_embed (own group), 1-D
order = [q for q in params if q.dim() >= 2 and q is not pe] + [pe] + [q for q in params if q.dim() < 2]
gsets = [(True, grp['max_precond_dim'])] * (len(order) - 1 - sum(q.dim() < 2 for q in params)) + [(False, 1)] + [(True, grp['max_precond_dim'])] * sum(q.dim() < 2 for q in params)
gi = {id(q): i for i, q in enumerate(order)}
def to_dev(x):
    if torch.is_tensor(x): return x.to(DEV)
    if isinstance(x, list): return [to_dev(y) for y in x]
    return x
STATE = [dict(**{k_: to_dev(v_) for k_, v_ in st['opt']['state'][gi[id(q)]].items() if k_ in ('Q', 'exp_avg_sq', 'K', 'Kv')},
              md=gsets[gi[id(q)]][0], mpd=gsets[gi[id(q)]][1]) for q in params]
for q, s in zip(params, STATE): assert s['exp_avg_sq'].numel() == q.numel(), 'state order mismatch'
del st
def Phalf(V):                                            # P^1/2 applied per tensor: sqrt(lr) Q (Q^T x / sqrt(sqrt(v) + eps))
    out = []
    for x, s in zip(V, STATE):
        y = S_.project(x, s, merge_dims=s['md'], max_precond_dim=s['mpd'])
        y = y / (s['exp_avg_sq'].reshape(y.shape).sqrt() + eps).sqrt()
        out.append(math.sqrt(lr) * S_.project_back(y, s, merge_dims=s['md'], max_precond_dim=s['mpd']).reshape(x.shape))
    return out

def pairs(m, key):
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

if all(k_ == 0 for k_ in KS) and not os.path.exists(f'{BDIR}/basis_s{K.SEED}_nc256_A_grad.pt'):   # no deflation needed: no basis file
    d = dict(V=torch.zeros(0, n), th=np.zeros(0), res=np.zeros(0))
else: d = torch.load(f'{BDIR}/basis_s{K.SEED}_nc256_A_grad.pt', weights_only=False)
th, res = np.asarray(d['th']), np.asarray(d['res'])
conv = np.where(res <= 0.1 * th)[0] if len(th) else np.zeros(0, dtype=int); conv = conv[np.argsort(-th[conv])]
U = d['V'][torch.from_numpy(conv.copy())].to(DEV).float() if len(conv) else torch.zeros(0, n, device=DEV); U = U / U.norm(dim=1, keepdim=True).clamp_min(1e-30); thc = th[conv] if len(conv) else np.array([float('nan')]); del d
log(f'== atop_scan {CK} seed {K.SEED}: lr {lr:g}; {len(conv)} converged top Ritz vectors from {BDIR}; '
    f'G on {NC} independent pairs; {MS} Lanczos steps per k')
R = dict(ck=CK, seed=K.SEED, lr=lr, nconv=len(conv), theta=thc.tolist(), rows=[]); t00 = time.time()
gen = torch.Generator(device=DEV); gen.manual_seed(99 + K.SEED)
for k in KS:
    k = len(conv) if k < 0 else min(k, len(conv)); Uk = U[:k]
    Pj = (lambda v: v - Uk.T @ (Uk @ v)) if k else (lambda v: v)
    def Op(v):
        y = Pj(flat(Phalf(unflat(v)))); y = Pj(Gv(y)); return flat(Phalf(unflat(y)))
    def lanczos(v0):
        Vb = torch.zeros(MS, n, device=DEV); Vb[0] = v0 / v0.norm(); T = np.zeros((MS, MS)); m = MS
        for j in range(MS):
            w = Op(Vb[j]); T[j, j] = float(w @ Vb[j])
            for _ in range(2): w = w - Vb[:j + 1].T @ (Vb[:j + 1] @ w)
            b_ = float(w.norm())
            if j + 1 < MS:
                if b_ < 1e-12: m = j + 1; break
                T[j, j + 1] = T[j + 1, j] = b_; Vb[j + 1] = w / b_
        ev_, S_ = np.linalg.eigh(T[:m, :m]); ytop = torch.from_numpy(S_[:, -1].copy()).float().to(DEV) @ Vb[:m]; del Vb
        return ev_, S_, ytop
    t0 = time.time()
    if MODE == 'count':
        nproj = n - k; cnt = {t: [] for t in THR}; tops = []
        for i in range(NV):
            th_, S_v, _ = lanczos(Pj(torch.randn(n, device=DEV, generator=gen))); w_ = S_v[0] ** 2; tops.append(float(th_[-1]))
            for t in THR: cnt[t].append(nproj * float(w_[th_ > t].sum()))
        row = dict(k=k, counts={str(t): [float(np.mean(cnt[t])), float(np.std(cnt[t]) / math.sqrt(NV))] for t in THR}, top_ritz=tops, secs=time.time() - t0)
        R['rows'].append(row); json.dump(R, open(OUT, 'w'))
        log(f'   k = {k:4d}: eigenvalues above ' + ', '.join(f'{t:g}: {row["counts"][str(t)][0]:.0f} +- {row["counts"][str(t)][1]:.0f}' for t in THR) + f'; {row["secs"]:.0f}s')
        continue
    ev_a, _, ytop = lanczos(torch.randn(n, device=DEV, generator=gen)); ev = ev_a[::-1]
    Ks_, wts_ = [], []                                               # the momentum gains the top direction sees: energy-weighted per tensor
    i0 = 0
    for q, s_ in zip(params, STATE):
        k_ = q.numel(); w_ = float((ytop[i0:i0 + k_] ** 2).sum()); i0 += k_
        if 'Kv' in s_: Kt = float(s_['Kv'].float().median())
        elif 'K' in s_: Kt = float(s_['K'])
        else: Kt = float('nan')
        Ks_.append(Kt); wts_.append(w_)
    Ks_, wts_ = np.array(Ks_), np.array(wts_)
    if np.isfinite(Ks_).any():
        mk = np.isfinite(Ks_); Kw = float((Ks_[mk] * wts_[mk]).sum() / wts_[mk].sum()); edge = 2 * (2 - Kw) / Kw
        top_t = [(NAMES_[j], float(wts_[j])) for j in np.argsort(-wts_)[:3]]
        log(f'   momentum gains: per-tensor K median {np.nanmedian(Ks_):.4g}, energy-weighted on the top direction {Kw:.4g} -> edge 2(1+b)/(1-b) = {edge:.4g}; '
            f'top direction mostly in {", ".join(f"{a} ({b:.2f})" for a, b in top_t)}')
        R['momentum'] = dict(K_median=float(np.nanmedian(Ks_)), K_weighted=Kw, edge=edge, top_tensors=top_t)
    row = dict(k=k, theta_next=float(thc[k]) if k < len(thc) else float('nan'), a_top=float(ev[0]), a_next=ev[1:5].tolist(), secs=time.time() - t0)
    R['rows'].append(row); json.dump(R, open(OUT, 'w'))
    log(f'   k = {k:4d} (next theta {row["theta_next"]:.3g}): a_top = {ev[0]:.4g}; next {", ".join(f"{x:.3g}" for x in ev[1:5])}; {row["secs"]:.0f}s')
log(f'wrote {OUT} ({time.time() - t00:.0f}s)')
