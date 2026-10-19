"""ANALYSIS (STABLE_PER_MODE_OPTIMIZER.md 17.11): which per-layer basis can be fixed by Lanczos removal? Stored checkpoint, nothing trained.

For each basis B (per Linear / Conv2d layer, bias folded in as a column; norm gains elementwise) and the exact top U (stored Ritz
vectors of G, theta >= THMIN, converged; basis_repro.py), the step each coordinate would take at its own rate, eta = 1 / d with d the
coordinate's curvature in B on the deflated kernel (eigenvalue-corrected, from NPR projected output probes; bulkstep.py's construction):
    S = P^1/2 (I - U U^T) G (I - U U^T) P^1/2 ,   P = Q diag(1 / max(d, FLOOR x median_layer(d))) Q^T ,
a(direction) = c x eigenvalue of S. Fixability: the number of eigenvalues of S above THR (stochastic Lanczos quadrature, NV vectors x MS
steps, G on NC pairs independent of the probes) and the largest Ritz value: directions above 1 / c would overshoot and must be removed
by Lanczos. Bases:
  soap:    the checkpoint's SOAP eigenbasis (Q from the saved state, built from the training gradient's running moments);
  kfac:    eig of the layer inputs' second moment (forward activations) x eig of the deflated probes' output-cotangent second moment;
  shampoo: eig E[G_u G_u^T] x eig E[G_u^T G_u] from the same deflated probes (SOAP's structure, built from the kernel).
Basis stability under the probes (estimation, not time): the basis built from a second, independent probe set; per layer and side, the
share of each eigenvector inside the span of the other set's eigenvectors whose eigenvalues lie within a relative band BAND of its own
(what a gauge fix within near-degenerate clusters can hold still) and the plain best single-vector overlap (what is held still without it).
GMEAS=1 (default): also Lanczos from the preconditioned deflated gradient P^1/2 (I - U U^T) g: how its energy is spread over S (the
spread a polynomial in S has to resolve: top / 10 % energy quantile).
FLOORTOP > 0 replaces the per-layer floor by d >= FLOORTOP x the top eigenvalue: per-mode rates down to that depth, one rate below it
(the depth-against-removal-cost curve).
  python basis_compare.py  (env SEED, CK, BASES, NPR, NPB, NC, NV, MS, THR, FLOOR, FLOORTOP, BAND, THMIN, CS, OUT)"""
import os, sys, math, json, time
os.environ.setdefault('NCACHE', '2')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, torch, torch.nn as nn, torch.nn.functional as F
import repr_routes as RR
K = RR.K; E = os.environ.get; DEV = K.DEV; log = K.log; net = K.net; params = K.params
torch.backends.cuda.matmul.allow_tf32 = False; torch.backends.cudnn.allow_tf32 = False
CK = E('CK', 'soap:24000'); BASES = E('BASES', 'soap,kfac,shampoo').split(','); NPR = int(E('NPR', 64)); NPB = int(E('NPB', 32))
NC = int(E('NC', 128)); NV = int(E('NV', 6)); MS = int(E('MS', 60)); THR = [float(x) for x in E('THR', '1,2,5,10,50').split(',')]
FLOOR = float(E('FLOOR', 1e-4)); FLOORTOP = float(E('FLOORTOP', 0)); BAND = float(E('BAND', 0.05)); THMIN = float(E('THMIN', 1.0)); CS = int(E('CS', 32))
BASIS = os.path.expandvars(E('BASIS', f'$SCRATCH/basis_repro/basis_s{K.SEED}_nc1024_A_grad.pt'))
OUT = os.path.expandvars(E('OUT', f'$SCRATCH/kx_tests/basis_compare_s{K.SEED}.json'))
n = sum(q.numel() for q in params); flat = RR.flat; unflat = RR.unflat; PIDX = {id(p): i for i, p in enumerate(params)}

kind_, step = CK.split(':')
S0 = torch.load(os.path.expandvars(f'$SCRATCH/swin_long24/state/L_{kind_}_s{K.SEED}/state_{step}.pt'), weights_only=False, map_location='cpu')
net.load_state_dict(S0['net'])
dU = torch.load(BASIS, weights_only=False); th = torch.as_tensor(dU['th']); res = torch.as_tensor(dU['res']); keep = (th >= THMIN) & (res <= 0.1 * th)
U = dU['V'][torch.nonzero(keep).flatten()].to(DEV).float(); U /= U.norm(dim=1, keepdim=True); TH = th[keep]; del dU
def pairs(m, key):
    _r = np.random.default_rng([6262, K.SEED, key, m]); xs, ys = [], []
    for c_, o_ in zip(_r.choice(K.starts, m), _r.integers(0, K.CH, m)):
        fr = (torch.from_numpy(np.asarray(K.om[int(c_) + int(o_):int(c_) + int(o_) + K.LEAD + 1:K.LEAD], dtype=np.float32)) - K.TM) / K.TS
        xs.append(fr[0]); ys.append((fr[1] - fr[0]) / K.YSC)
    return torch.stack(xs)[:, None], torch.stack(ys)[:, None]

MODS = [(nm, m) for nm, m in net.named_modules() if isinstance(m, (nn.Linear, nn.Conv2d))]
OWN = set()
for nm, m in MODS:
    OWN.add(PIDX[id(m.weight)])
    if m.bias is not None: OWN.add(PIDX[id(m.bias)])
EW = [i for i in range(len(params)) if i not in OWN]
def layer_input(m, x):
    if isinstance(m, nn.Conv2d): x = F.unfold(x, m.kernel_size, stride=m.stride, padding=m.padding).transpose(1, 2).reshape(-1, m.in_channels * m.kernel_size[0] * m.kernel_size[1])
    else: x = x.reshape(-1, m.in_features)
    return torch.cat([x, torch.ones(x.shape[0], 1, device=x.device)], 1) if m.bias is not None else x
def out_grad(m, d): return d.permute(0, 2, 3, 1).reshape(-1, m.out_channels) if isinstance(m, nn.Conv2d) else d.reshape(-1, m.out_features)
def to_mat(m, V):
    w = V[PIDX[id(m.weight)]]; w = w.reshape(w.shape[0], -1)
    return torch.cat([w, V[PIDX[id(m.bias)]][:, None]], 1) if m.bias is not None else w
def from_mat(m, M_, out):
    w = m.weight
    if m.bias is not None: out[PIDX[id(w)]] = M_[:, :-1].reshape(w.shape); out[PIDX[id(m.bias)]] = M_[:, -1].contiguous()
    else: out[PIDX[id(w)]] = M_.reshape(w.shape)

# SOAP's saved eigenbasis per module matrix (harness param order: 2-D+ except pos_embed, pos_embed, 1-D). Only matrices whose stored Q
# matches the (out, in) shape of to_mat are usable; others (merged conv dims, bias kept separate by SOAP) fall back to elementwise.
pe = net.pos_embed.weight; order = [q for q in params if q.dim() >= 2 and q is not pe] + [pe] + [q for q in params if q.dim() < 2]
gi = {id(q): i for i, q in enumerate(order)}; SST = S0['opt']['state']; del S0
def soap_Q(m):                                                       # SOAP keeps the bias separate: its Q acts on the weight matrix only
    if isinstance(m, nn.Conv2d): return None
    Q = SST[gi[id(m.weight)]].get('Q', [])
    if len(Q) == 2 and len(Q[0]) and len(Q[1]) and Q[0].shape[0] == m.weight.shape[0] and Q[1].shape[0] == m.weight.shape[1]:
        return Q[0].float().to(DEV), Q[1].float().to(DEV)
    return None

def probes(key):                                                     # deflated output probes: per-layer statistics and parameter gradients
    X = pairs(NPB, key)[0].to(DEV); f0 = net(X).detach(); N = f0.numel()
    JU = torch.stack([RR.Jv_exact(X, unflat(U[k])).flatten() for k in range(U.shape[0])], 1); Vo, _ = torch.linalg.qr(JU); del JU
    ins, outs, hs = {}, {}, []
    for li, (nm, m) in enumerate(MODS):
        def fh(mod, inp, out, li=li): ins[li] = layer_input(mod, inp[0].detach()); outs[li] = out
        hs.append(m.register_forward_hook(fh))
    f = net(X)
    for h in hs: h.remove()
    A = {li: ins[li].T @ ins[li] for li in ins}; Sm = {li: 0.0 for li in ins}; Gs = []
    gen = torch.Generator(device=DEV); gen.manual_seed(4321 + 17 * key)
    for r in range(NPR):
        u = torch.randn(N, device=DEV, generator=gen); u = u - Vo @ (Vo.T @ u)
        gr = torch.autograd.grad(f, [outs[li] for li in range(len(MODS))] + params, grad_outputs=u.view_as(f), retain_graph=r < NPR - 1, allow_unused=True)
        for li, (nm, m) in enumerate(MODS): dd = out_grad(m, gr[li].detach()); Sm[li] = Sm[li] + dd.T @ dd
        Gs.append([torch.zeros_like(q) if g_ is None else g_.detach() for g_, q in zip(gr[len(MODS):], params)])
    return A, Sm, Gs, N

def wmat(m, V): w = V[PIDX[id(m.weight)]]; return w.reshape(w.shape[0], -1)
def mat(kind, m, V): return wmat(m, V) if kind == 'soap' else to_mat(m, V)
def put(kind, m, M_, out):
    if kind == 'soap': out[PIDX[id(m.weight)]] = M_.reshape(m.weight.shape)
    else: from_mat(m, M_, out)
def build(kind, A, Sm, Gs, N):
    Q, d, ev = {}, {}, {}
    for li, (nm, m) in enumerate(MODS):
        Gm = [mat(kind, m, G_) for G_ in Gs]
        if kind == 'soap':
            q = soap_Q(m)
            if q is None: Q[li] = None; continue
            QL, QR = q; eL = eR = None
        else:
            Lm, Rm = (Sm[li], A[li]) if kind == 'kfac' else (sum(g_ @ g_.T for g_ in Gm), sum(g_.T @ g_ for g_ in Gm))
            def eig(M_):                                             # jitter guards the ill-conditioned case (bulkstep's shampoo arm failed here)
                M_ = M_.double(); M_ = 0.5 * (M_ + M_.T) + 1e-12 * float(M_.diagonal().sum()) / M_.shape[0] * torch.eye(M_.shape[0], dtype=M_.dtype, device=M_.device)
                try: return torch.linalg.eigh(M_)
                except Exception: e_, Q_ = torch.linalg.eigh(M_.cpu()); return e_.to(M_.device), Q_.to(M_.device)
            eL, QL = eig(Lm); eR, QR = eig(Rm); QL, QR = QL.float(), QR.float()
        dd = sum((QL.T @ g_ @ QR) ** 2 for g_ in Gm) * (2 / N) / NPR
        Q[li] = (QL, QR); d[li] = dd.clamp_min(FLOORTOP * float(TH.max()) if FLOORTOP > 0 else FLOOR * float(dd.median())); ev[li] = (eL, eR)
    covered = set()
    for li, (nm, m) in enumerate(MODS):
        if Q.get(li) is None: continue
        covered.add(PIDX[id(m.weight)])
        if kind != 'soap' and m.bias is not None: covered.add(PIDX[id(m.bias)])
    for i in range(len(params)):                                     # everything not in a matrix basis: elementwise
        if i in covered: continue
        de = sum(G_[i] ** 2 for G_ in Gs) * (2 / N) / NPR; d[('e', i)] = de.clamp_min(FLOORTOP * float(TH.max()) if FLOORTOP > 0 else FLOOR * float(de.median()))
    return Q, d, ev, kind

def Phalf(Qd, v):
    Q, d, _, kind = Qd; V = unflat(v); out = [torch.zeros_like(q) for q in params]
    for li, (nm, m) in enumerate(MODS):
        if Q.get(li) is None: continue
        QL, QR = Q[li]; put(kind, m, QL @ ((QL.T @ mat(kind, m, V) @ QR) / d[li].sqrt()) @ QR.T, out)
    for key in d:
        if isinstance(key, tuple): i = key[1]; out[i] = V[i] / d[key].sqrt()
    return flat(out)

XG, YG = pairs(NC, 1)                                                # curvature data, independent of the probes
NG = XG[0].numel() * len(XG)
def Gv(v):
    V = unflat(v); out = torch.zeros(n, device=DEV)
    for c0 in range(0, len(XG), CS):
        Xc = XG[c0:c0 + CS].to(DEV); f = net(Xc); u = RR.Jv_exact(Xc, V)
        g = torch.autograd.grad(f, params, grad_outputs=u, allow_unused=True)
        out += (2 / NG) * flat([torch.zeros_like(q) if g_ is None else g_ for g_, q in zip(g, params)])
    return out
Pj = lambda v: v - U.T @ (U @ v)
def lanczos(Op, v0):
    Vb = torch.zeros(MS, n, device=DEV); Vb[0] = v0 / v0.norm(); T = np.zeros((MS, MS)); m = MS
    for j in range(MS):
        w = Op(Vb[j]); T[j, j] = float(w @ Vb[j])
        for _ in range(2): w = w - Vb[:j + 1].T @ (Vb[:j + 1] @ w)
        b_ = float(w.norm())
        if j + 1 < MS:
            if b_ < 1e-12: m = j + 1; break
            T[j, j + 1] = T[j + 1, j] = b_; Vb[j + 1] = w / b_
    del Vb; return np.linalg.eigh(T[:m, :m])

def stability(ev1, Q1, ev2, Q2):                                     # per side: plain best overlap and within-band overlap, medians
    plain, band = [], []
    for li in Q1:
        if Q1[li] is None or ev1[li][0] is None: continue
        for s in (0, 1):
            Qa, Qb = Q1[li][s], Q2[li][s]; ea, eb = ev1[li][s].float().to(DEV), ev2[li][s].float().to(DEV)
            O = (Qa.T @ Qb) ** 2; plain.append(float(O.max(1).values.median()))
            rel = (ea[:, None] - eb[None, :]).abs() / ea.abs().clamp_min(1e-30)[:, None]
            band.append(float((O * (rel <= BAND)).sum(1).median()))
    return float(np.median(plain)), float(np.median(band))

if __name__ == '__main__':
    log(f'== basis_compare {CK} seed {K.SEED}: {U.shape[0]} exact top modes (theta {float(TH.min()):.3g} .. {float(TH.max()):.4g}); probes {NPR} x {NPB} pairs; '
        f'G on {NC} pairs; SLQ {NV} x {MS}; d floor {FLOOR} x layer median')
    GMEAS = int(E('GMEAS', 1))
    def grad_full():
        out = torch.zeros(n, device=DEV)
        for c0 in range(0, len(XG), CS):
            Xc, Yc = XG[c0:c0 + CS].to(DEV), YG[c0:c0 + CS].to(DEV); l = F.mse_loss(net(Xc), Yc) * (len(Xc) / len(XG))
            g = torch.autograd.grad(l, params, allow_unused=True); out += flat([torch.zeros_like(q) if g_ is None else g_ for g_, q in zip(g, params)])
        return out
    GRAD = grad_full() if GMEAS else None
    t00 = time.time(); P1 = probes(1); R = dict(ck=CK, seed=K.SEED, ntop=U.shape[0], rows=[])
    P2 = probes(2) if any(b != 'soap' for b in BASES) else None
    gen = torch.Generator(device=DEV); gen.manual_seed(55 + K.SEED)
    for b in BASES:
        t0 = time.time(); Qd = build(b, *P1); nb = sum(1 for li in Qd[0] if Qd[0][li] is not None)
        Op = lambda v: Phalf(Qd, Pj(Gv(Pj(Phalf(Qd, v)))))
        cnt = {t: [] for t in THR}; tops = []
        for i in range(NV):
            thv, Sv = lanczos(Op, torch.randn(n, device=DEV, generator=gen)); w_ = Sv[0] ** 2; tops.append(float(thv[-1]))
            for t in THR: cnt[t].append(n * float(w_[thv > t].sum()))
        row = dict(basis=b, layers_in_basis=nb, layers=len(MODS), top=max(tops), counts={str(t): [float(np.mean(cnt[t])), float(np.std(cnt[t]) / math.sqrt(NV))] for t in THR})
        if GMEAS:                                                        # where the step's own input sits in S: Lanczos from P^1/2 (I - U U^T) g
            thg, Sg = lanczos(Op, Phalf(Qd, Pj(GRAD))); wg = Sg[0] ** 2; o_ = np.argsort(thg); cw = np.cumsum(wg[o_])
            qv = {str(q): float(thg[o_][min(np.searchsorted(cw, q), len(cw) - 1)]) for q in (0.1, 0.25, 0.5, 0.75, 0.9)}
            row['grad_measure'] = dict(theta=thg.tolist(), w=wg.tolist(), quantiles=qv, top=float(thg.max()))
            log(f'      {b}: energy of the preconditioned deflated gradient by S value, quantiles 10/25/50/75/90 %: ' + ' / '.join(f'{qv[k]:.3g}' for k in qv) +
                f'; top Ritz {thg.max():.4g}; spread top / 10 % quantile {thg.max() / max(qv["0.1"], 1e-30):.3g}')
        if b != 'soap':
            Qd2 = build(b, *P2); row['stab_plain'], row['stab_band'] = stability(Qd[2], Qd[0], Qd2[2], Qd2[0]); del Qd2
        row['secs'] = time.time() - t0; R['rows'].append(row); json.dump(R, open(OUT, 'w'))
        log(f'   {b:8s} ({nb} of {len(MODS)} layers in the basis): largest a/c {row["top"]:.4g}; eigenvalues above ' +
            ', '.join(f'{t:g}: {row["counts"][str(t)][0]:.0f} +- {row["counts"][str(t)][1]:.0f}' for t in THR) +
            (f'; basis stability across probe sets: best single-vector overlap {row["stab_plain"]:.3f}, within a {BAND:.0%} band {row["stab_band"]:.3f}' if 'stab_plain' in row else '') +
            f'; {row["secs"]:.0f}s')
    log(f'wrote {OUT} ({time.time() - t00:.0f}s)')
