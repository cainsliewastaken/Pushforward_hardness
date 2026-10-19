"""ANALYSIS (fork, 2026-10-18): open question 1 of STABLE_PER_MODE_OPTIMIZER.md. Does a per-layer Kronecker Gauss-Newton representation,
with every mode's step size eta_k = c / (lambda_k + mu) set from it, give a step operator whose true top a is at or below the intended
value (c, at most 2)? Stored checkpoints only; nothing is trained.

Per Linear / Conv2d layer (bias folded in as a homogeneous input coordinate; conv by unfolding its patches):
  A_l = sum over samples and tokens of x x^T (inputs), S_l = average over NPR Gaussian output probes u of sum_tokens d d^T (d: the layer's
  output cotangent for J^T u); the modes are the products of their eigenvectors, U_S e_i e_j^T U_A^T.
  lambda per mode, two ways: 'kron' = sigma_i alpha_j times one scale per layer (trace-matched to 'diag'); 'diag' = the measured
  Gauss-Newton diagonal in that basis, (2/N) mean_u (U_S^T G_u U_A)_ij^2 (G_u = the layer's gradient for J^T u; NPR probes).
  Every other parameter (RMSNorm gains): its own Gauss-Newton diagonal, element by element.
The step operator on a probe batch: M = (2/N) J F(G) J^T with F(G) g = U_S [c / (lambda + mu) * (U_S^T g U_A)] U_A^T per layer; its top
eigenvalue by Lanczos (the true top a of the step; ideal value c lambda / (lambda + mu) <= c if the representation were exact).
mu = delta x lambda_top, lambda_top = the true top eigenvalue of (2/N) J J^T on the probe batch. Curvature from a different batch
('other') or from the probe batch itself ('same'). For the top Ritz vector q: each layer's share of q^T M q.
  python kfac_topa.py  (env SEED, CKS e.g. soap:24000, NPR, MA, C, NPB)"""
import sys, os, math, json, time, copy, numpy as np, torch, h5py, torch.nn as nn, torch.nn.functional as F
sys.path[:0] = ['/global/u2/c/cainslie/Pushforward_hardness/optimizer']
import swin_turb as SW
E = os.environ.get; DEV = 'cuda'; SEED = int(E('SEED', 3)); NPB = int(E('NPB', 32)); NPR = int(E('NPR', 32)); MA = int(E('MA', 40))
C = float(E('C', 1.0)); CKS = E('CKS', 'soap:24000').split(',')
OUT = os.path.expandvars(E('OUT', f'$SCRATCH/kx_tests/kfac_topa_s{SEED}.json'))
torch.backends.cuda.matmul.allow_tf32 = False; torch.backends.cudnn.allow_tf32 = False                 # finite differences need fp32
LEAD, T0, T1 = 10, 20000, 420000                                      # data as ring_test.py (same normalisation and pairs)
om = h5py.File(os.path.expandvars('$SCRATCH/training_data/2d_turbulence/full_index.h5'), 'r')['omega']; CH = om.chunks[0] if om.chunks else 1024
starts = np.arange(((T0 + CH - 1) // CH) * CH, T1 - CH - LEAD + 1, CH)
rs = np.random.default_rng(1000 + SEED)
st = np.concatenate([om[c:c + 256].reshape(256, -1) for c in rs.choice(starts, 8, replace=False)]).astype(np.float64)
TM, TS = float(st.mean()), float(st.std()); del st
fr0 = (torch.from_numpy(np.asarray(om[int(starts[0]):int(starts[0]) + CH + LEAD], dtype=np.float32)) - TM) / TS
YSC = float((fr0[LEAD:] - fr0[:-LEAD]).std()); del fr0
rng = np.random.default_rng(9000 + SEED); NCACHE = int(E('NCACHE', 4)); _ci = rng.choice(starts, NCACHE, replace=False)
CX = torch.empty(NCACHE, CH, 256, 256)
for j, c0 in enumerate(_ci): CX[j] = ((torch.from_numpy(np.asarray(om[int(c0):int(c0) + CH], dtype=np.float32)) - TM) / TS)
def draw(m):
    j = torch.from_numpy(rng.integers(0, NCACHE, m)); r = torch.from_numpy(rng.integers(0, CH, m)); return CX[j, r][:, None].to(DEV)
XP = draw(NPB); XO = draw(NPB)                                         # probe batch (operator) and another batch (curvature)
log = lambda *x: print(*x, flush=True)
net = SW.build(256, 4).to(DEV); params = list(net.parameters()); NAMES = [n for n, _ in net.named_parameters()]
PIDX = {id(p): i for i, p in enumerate(params)}
MODS = [(n, m) for n, m in net.named_modules() if isinstance(m, (nn.Linear, nn.Conv2d))]
OWN = {}                                                              # id(param) -> (layer index, 'w' | 'b')
for li, (n, m) in enumerate(MODS):
    OWN[id(m.weight)] = (li, 'w')
    if m.bias is not None: OWN[id(m.bias)] = (li, 'b')

def layer_input(m, x):                                                # (tokens, in [+1]) as the layer sees it
    if isinstance(m, nn.Conv2d): x = F.unfold(x, m.kernel_size, stride=m.stride, padding=m.padding).transpose(1, 2).reshape(-1, m.in_channels * m.kernel_size[0] * m.kernel_size[1])
    else: x = x.reshape(-1, m.in_features)
    return torch.cat([x, torch.ones(x.shape[0], 1, device=x.device)], 1) if m.bias is not None else x
def layer_out_grad(m, d):
    return d.permute(0, 2, 3, 1).reshape(-1, m.out_channels) if isinstance(m, nn.Conv2d) else d.reshape(-1, m.out_features)
def stack(m, gw, gb):                                                 # layer gradient as one (out, in [+1]) matrix
    g = gw.reshape(gw.shape[0], -1); return torch.cat([g, gb[:, None]], 1) if gb is not None else g

def curvature(X):
    A = [None] * len(MODS); S = [0.0] * len(MODS); cur = {}; hs = []
    for li, (n, m) in enumerate(MODS):
        def fh(mod, inp, out, li=li):
            A[li] = (lambda z: z.T @ z)(layer_input(mod, inp[0].detach()))
            out.register_hook(lambda d, li=li: cur.__setitem__(li, d.detach()))
        hs.append(m.register_forward_hook(fh))
    f = net(X); N = f.numel(); Gs = []
    for h in hs: h.remove()
    for k in range(NPR):
        u = torch.randn_like(f); cur.clear()
        g = torch.autograd.grad(f, params, grad_outputs=u, retain_graph=k < NPR - 1, allow_unused=True)
        Gs.append([torch.zeros_like(p) if gi is None else gi for gi, p in zip(g, params)])
        for li, (n, m) in enumerate(MODS): d = layer_out_grad(m, cur[li]); S[li] = S[li] + (d.T @ d) / NPR
    L = []
    for li, (n, m) in enumerate(MODS):
        al, UA = torch.linalg.eigh(A[li].double()); sg, US = torch.linalg.eigh(S[li].double())
        UA, US = UA.float(), US.float(); kron = sg.clamp_min(0).float()[:, None] * al.clamp_min(0).float()[None, :]
        D = 0.0
        for G in Gs: P = US.T @ stack(m, G[PIDX[id(m.weight)]], G[PIDX[id(m.bias)]] if m.bias is not None else None) @ UA; D = D + P * P
        D = D * (2 / N) / NPR; scale = float(D.sum() / kron.sum().clamp_min(1e-30))
        L.append(dict(UA=UA, US=US, kron=kron * scale, diag=D, scale=scale))
    EL = {}                                                           # elementwise diagonal for the rest
    for i, p in enumerate(params):
        if id(p) not in OWN: EL[i] = sum(G[i] * G[i] for G in Gs) * (2 / N) / NPR
    del Gs; return L, EL

def make_F(L, EL, kind, mu):
    def Fn(G):
        out = [None] * len(params)
        for li, (n, m) in enumerate(MODS):
            iw = PIDX[id(m.weight)]; ib = PIDX[id(m.bias)] if m.bias is not None else None
            g = stack(m, G[iw], G[ib] if ib is not None else None); l = L[li]
            y = l['US'] @ ((l['US'].T @ g @ l['UA']) * (C / (l[kind] + mu))) @ l['UA'].T
            if ib is not None: out[iw] = y[:, :-1].reshape(G[iw].shape); out[ib] = y[:, -1].contiguous()
            else: out[iw] = y.reshape(G[iw].shape)
        for i, d in EL.items(): out[i] = G[i] * (C / (d + mu))
        return out
    return Fn

def operator(Fn):                                                     # u -> (2/N) J F(J^T u) on the probe batch
    f0 = net(XP); N = f0.numel(); w0 = [q.detach().clone() for q in params]; net2 = copy.deepcopy(net); p2 = list(net2.parameters())
    def JT(u):
        g = torch.autograd.grad(f0, params, grad_outputs=u.view_as(f0), retain_graph=True, allow_unused=True)
        return [torch.zeros_like(q) if gi is None else gi for gi, q in zip(g, params)]
    @torch.no_grad()
    def Jv(W):
        nw = math.sqrt(sum(float((w * w).sum()) for w in W)) + 1e-30; nq = math.sqrt(sum(float((q * q).sum()) for q in w0)); h = 1e-3 * nq / nw
        for q, q0, w in zip(p2, w0, W): q.copy_(q0 + h * w)
        fp = net2(XP)
        for q, q0, w in zip(p2, w0, W): q.copy_(q0 - h * w)
        fm = net2(XP)
        return ((fp - fm) / (2 * h)).flatten()
    return (lambda u: (2 / N) * Jv(Fn(JT(u)))), JT, N

def lanczos(Ad, n, m):
    torch.manual_seed(0); Q = torch.zeros(m, n, device=DEV); al = torch.zeros(m); be = torch.zeros(m)
    q = torch.randn(n, device=DEV); q = q / q.norm(); Q[0] = q; bprev = 0.0; qprev = torch.zeros_like(q)
    for j in range(m):
        w = Ad(Q[j]); a_ = float(w @ Q[j]); al[j] = a_; w = w - a_ * Q[j] - bprev * qprev; w = w - Q[:j + 1].T @ (Q[:j + 1] @ w)
        b_ = float(w.norm())
        if j + 1 < m:
            if b_ < 1e-10: m = j + 1; break
            be[j] = b_; qprev = Q[j]; Q[j + 1] = w / b_; bprev = b_
    T = torch.diag(al[:m]) + torch.diag(be[:m - 1], 1) + torch.diag(be[:m - 1], -1); th, V = torch.linalg.eigh(T.double())
    return th.numpy()[::-1].copy(), (Q[:m].T @ V[:, -1].float().to(DEV))

def shares(Fn, JT, q):                                                # each layer's share of q^T M q = <J^T q, F J^T q>
    g = JT(q); fg = Fn(g); c = {}
    for i, (gi, fi) in enumerate(zip(g, fg)):
        key = MODS[OWN[id(params[i])][0]][0] if id(params[i]) in OWN else 'elementwise: ' + NAMES[i].rsplit('.', 1)[0].split('.')[-1]
        c[key] = c.get(key, 0.0) + float((gi * fi).sum())
    tot = sum(c.values()); return sorted(((k, v / tot) for k, v in c.items()), key=lambda t: -t[1])[:4]

def main():
    R = {}
    for ck in CKS:
        kind_, step = ck.split(':'); path = os.path.expandvars(f'$SCRATCH/swin_long24/state/L_{kind_}_s{SEED}/state_{step}.pt')
        net.load_state_dict(torch.load(path, weights_only=False, map_location='cpu')['net']); t0 = time.time()
        Ad, JT, N = operator(lambda G: [g * C for g in G]); th, _ = lanczos(Ad, N, MA); ltop = float(th[0]) / C
        rows = dict(lambda_top=ltop, runs=[]); log(f'== {ck} seed {SEED}: true top lambda of (2/N) J J^T = {ltop:.4e}; c = {C}')
        cache = {}
        for src, kind, delta in [('other', 'kron', 1.0), ('other', 'kron', 1e-1), ('other', 'kron', 1e-2), ('other', 'kron', 1e-3), ('other', 'kron', 1e-4), ('other', 'diag', 1e-2),
                                 ('other', 'diag', 1e-3), ('other', 'diag', 1e-4), ('same', 'kron', 1e-3), ('same', 'diag', 1e-3)]:
            if src not in cache: cache[src] = curvature(XO if src == 'other' else XP)
            L, EL = cache[src]; mu = delta * ltop; Fn = make_F(L, EL, kind, mu); Ad, JT, N = operator(Fn); th, q = lanczos(Ad, N, MA)
            lmax = max(float(l[kind].max()) for l in L); sh = shares(Fn, JT, q)
            r = dict(src=src, kind=kind, delta=delta, mu=mu, top_a=[float(x) for x in th[:5]], max_lambda_repr=lmax, shares=sh); rows['runs'].append(r)
            log(f'   curvature {src:5s} lambda {kind:4s} mu {delta:.0e} x top: true top a {th[0]:8.3f} (next {th[1]:.2f}, {th[2]:.2f}, {th[3]:.2f}, {th[4]:.2f})'
                f'  | largest represented lambda / true top {lmax / ltop:.3f} | top direction: ' + ', '.join(f'{k} {v:.2f}' for k, v in sh))
        if int(E('PERLAYER', 1)):                                         # the same rule restricted to one layer at a time (kron, mu 1e-3, other)
            L, EL = cache['other']; F0 = make_F(L, EL, 'kron', 1e-3 * ltop); per = []
            for li, (n, m) in enumerate(MODS):
                keep = {PIDX[id(m.weight)]} | ({PIDX[id(m.bias)]} if m.bias is not None else set())
                Fl = lambda G, keep=keep: [y if i in keep else torch.zeros_like(y) for i, y in enumerate(F0(G))]
                Ad, JT, N = operator(Fl); th, _ = lanczos(Ad, N, int(E('MAL', 20))); per.append((n, float(th[0])))
            Fe = lambda G: [y if id(params[i]) not in OWN else torch.zeros_like(y) for i, y in enumerate(F0(G))]
            Ad, JT, N = operator(Fe); th, _ = lanczos(Ad, N, int(E('MAL', 20))); per.append(('elementwise (norm gains)', float(th[0])))
            rows['per_layer_kron_mu1e-3'] = per; v = np.array([x for _, x in per])
            log(f'   one layer at a time (kron, mu 1e-3 x top): top a median {np.median(v):.3f}, max {v.max():.3f} ({per[int(v.argmax())][0]}), '
                f'sum over layers {v.sum():.2f}; ' + ', '.join(f'{n} {x:.2f}' for n, x in sorted(per, key=lambda t: -t[1])[:6]))
        log(f'   ({time.time() - t0:.0f}s)'); R[ck] = rows; del cache
    json.dump(R, open(OUT, 'w')); log('wrote', OUT)


if __name__ == '__main__':
    main()
