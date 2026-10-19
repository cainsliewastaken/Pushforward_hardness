"""TEST (fork, 2026-10-18; STABLE_PER_MODE_OPTIMIZER.md 18): which cheap per-layer basis is best for the bulk once the top modes of the
true kernel are taken exactly? From a stored checkpoint, STEPS training steps; nothing in the shared harness is changed.

Every arm takes the top modes exactly: U = the stored Ritz vectors of G (basis_repro.py, 1,024-pair set A) with theta >= THMIN and
residual <= 0.1 theta, fixed for the run; each top mode is moved at a = C from the raw gradient, Delta_top = -U diag(C / theta) U^T g.
The bulk sees only the deflated gradient g_b = (I - U U^T) g (17.10: SOAP must be fed the deflated gradient).

BULK=soap (reference, = 17.10's arm d1): SOAP with the checkpoint's state, lr 4.24e-3, b1 0.98, gradient clipping at 1.0, fed g_b.
BULK=kfac | shampoo: per weight matrix (Linear and Conv2d, bias folded in as a column), a basis Q_L (x) Q_R refreshed every R steps from
  NPR random output cotangents on a probe batch (NPB pairs), with their component along the outputs' response to the top modes, span(J U),
  removed: the probes then measure the deflated kernel exactly (U^T J^T (I - P_JU) u = 0).
    kfac:    Q_R = eig of the layer inputs' second moment A = sum a a^T (forward activations), Q_L = eig of S = E sum delta delta^T
             (backward cotangents of the probes);
    shampoo: Q_L, Q_R = eig of E[G_u G_u^T], E[G_u^T G_u] (G_u the probe's gradient matrix): SOAP's structure, built from probes of the
             deflated kernel instead of the training gradient's running moments.
  Per coordinate of that basis, its curvature d = (2/N) E[(Q_L^T G_u Q_R)^2] from the same probes (power -1, eigenvalue-corrected);
  every other tensor elementwise, d_i = (2/N) E[G_u,i^2]. Step size eta = C / d (rule 0: every mode at a = C), each coordinate's step
  clipped to +-delta (one Taylor-radius scalar for all coordinates), delta adapted from the stage error rho on NS pairs of the batch
  (halved and the step rebuilt while rho > RHO, raised x1.5 when rho < RHO / 4).
  **Step-aware Kalman filter** (section 6; the per-tensor adaptive gain of the Kalman runs with the extra (1 - a_k) factor): state x_hat
  per tensor in parameter space; after each step the prediction x_hat^- = Q [(1 - a) * (Q^T x_hat Q)] Q^T with a the coordinate's
  planned response a = d |Delta_c| / |x_hat_c| (= C unless clipped); next step, innovation e = g_b - x_hat^-, x_hat = x_hat^- + K e; the
  gain K (one scalar per tensor, basis-free) adapts as K <- clip(K exp(ETA_K <e_t, e_t-1> / <e_t, e_t>), KMIN, 1) on smoothed sums
  (0.9 / 0.1), K0 = 1; the step uses x_hat. The state is a parameter-space vector, so a basis refresh needs no transport.
Measured: validation (512 held-out pairs) every VAL_EVERY steps and wall time; per-coordinate response in the arm's own basis for NM
sampled coordinates of block 1 (fixed at the start): a_k = 1 - g_k(after) / g_k(before) on the same batch (deflated gradient), the step's
coordinate D_k; reported as median a, share > 1 and > 2, self R^2 (share of the gradient change explained by the coordinate's own move),
lag-1 autocorrelation of g_k; for kfac / shampoo also delta, rho, K, refresh cost.
  python bulkstep.py  (env SEED, CK, BULK, STEPS, C, R, NPR, NPB, NS, RHO, THMIN, NM, VAL_EVERY, OUT)"""
import os, sys, math, json, time
os.environ.setdefault('NCACHE', '2')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, '/global/u2/c/cainslie/Pushforward_hardness/optimizer/bench/third_party/soap')
import numpy as np, torch, torch.nn as nn, torch.nn.functional as F
import repr_routes as RR
K = RR.K; E = os.environ.get; DEV = K.DEV; log = K.log; net = K.net; params = K.params; NAMES = [n for n, _ in net.named_parameters()]
CK = E('CK', 'soap:24000'); BULK = E('BULK', 'kfac'); STEPS = int(E('STEPS', 400)); C = float(E('C', 0.5)); R = int(E('R', 50))
NPR = int(E('NPR', 32)); NPB = int(E('NPB', 32)); NS = int(E('NS', 32)); RHO = float(E('RHO', 0.1)); THMIN = float(E('THMIN', 1.0))
FILTER = int(E('FILTER', 1)); POWER = float(E('POWER', 1.0))   # ablation: FILTER=0 steps on the raw deflated gradient; POWER=0.5 scales by (d d_med)^-1/2
NM = int(E('NM', 4096)); VAL_EVERY = int(E('VAL_EVERY', 50)); BS = int(E('BS', 128)); ETA_K = float(E('ETA_K', 0.05)); KMIN = float(E('KMIN', 0.02))
BASIS = os.path.expandvars(E('BASIS', f'$SCRATCH/basis_repro/basis_s{K.SEED}_nc1024_A_grad.pt'))
OUT = os.path.expandvars(E('OUT', f'$SCRATCH/bulkstep/{BULK}_s{K.SEED}.json'))
torch.backends.cuda.matmul.allow_tf32 = False; torch.backends.cudnn.allow_tf32 = False; torch.manual_seed(K.SEED)
flat = RR.flat; unflat = RR.unflat; PIDX = {id(p): i for i, p in enumerate(params)}

# ---- data: a rotating buffer of chunks (as the harness: one chunk replaced every 8 draws; the chunk order cycles), validation, probes
_r = np.random.default_rng(8181 + K.SEED); _perm = list(_r.permutation(K.starts)); _pos = [0]
def next_chunk():
    c0 = _perm[_pos[0] % len(_perm)]; _pos[0] += 1
    fr = (torch.from_numpy(np.asarray(K.om[int(c0):int(c0) + K.CH + K.LEAD], dtype=np.float32)) - K.TM) / K.TS
    return fr[:-K.LEAD], (fr[K.LEAD:] - fr[:-K.LEAD]) / K.YSC
xv0, yv0 = next_chunk(); xv1, yv1 = next_chunk()                    # two chunks held out for validation and probes
iv = _r.choice(K.CH, 256 + NPB // 2 + 1, replace=False)
XV = torch.cat([xv0[iv[:256]], xv1[iv[:256]]])[:, None].to(DEV); YV = torch.cat([yv0[iv[:256]], yv1[iv[:256]]])[:, None].to(DEV)
XP = torch.cat([xv0[iv[256:256 + NPB // 2]], xv1[iv[256:256 + NPB - NPB // 2]]])[:, None].to(DEV); del xv0, yv0, xv1, yv1
NBUF = 8; BX = torch.empty(NBUF, K.CH, 256, 256); BY = torch.empty(NBUF, K.CH, 256, 256)
for k_ in range(NBUF): BX[k_], BY[k_] = next_chunk()
_slot = [0]; _nd = [0]; _gs = torch.Generator(); _gs.manual_seed(9191 + K.SEED)
def draw(m):
    _nd[0] += 1
    if _nd[0] % 8 == 0: BX[_slot[0]], BY[_slot[0]] = next_chunk(); _slot[0] = (_slot[0] + 1) % NBUF
    j = torch.randint(0, NBUF, (m,), generator=_gs); i = torch.randint(0, K.CH, (m,), generator=_gs)
    return BX[j, i][:, None].to(DEV), BY[j, i][:, None].to(DEV)
@torch.no_grad()
def val_loss(): return float(sum(F.mse_loss(net(XV[i:i + 64]), YV[i:i + 64]) for i in range(0, len(XV), 64)) / math.ceil(len(XV) / 64))
def grad_of(X, Y):
    l = F.mse_loss(net(X), Y); g = torch.autograd.grad(l, params, allow_unused=True)
    return [torch.zeros_like(q) if gi is None else gi.detach() for gi, q in zip(g, params)], float(l)

# ---- checkpoint, top modes
kind_, step = CK.split(':')
S0 = torch.load(os.path.expandvars(f'$SCRATCH/swin_long24/state/L_{kind_}_s{K.SEED}/state_{step}.pt'), weights_only=False, map_location='cpu')
net.load_state_dict(S0['net'])
dU = torch.load(BASIS, weights_only=False); th = torch.as_tensor(dU['th']); res = torch.as_tensor(dU['res']); keep = (th >= THMIN) & (res <= 0.1 * th)
U = dU['V'][torch.nonzero(keep).flatten()].to(DEV).float(); U /= U.norm(dim=1, keepdim=True); TH = th[keep].float().to(DEV); del dU
log(f'== bulkstep {BULK} {CK} seed {K.SEED}: {U.shape[0]} exact top modes' + (f' (theta {float(TH.min()):.3g} .. {float(TH.max()):.4g})' if len(TH) else '') + f', c {C}, {STEPS} steps, filter {FILTER}, power {POWER}')

# ---- the per-layer bulk optimizer
MODS = [(n, m) for n, m in net.named_modules() if isinstance(m, (nn.Linear, nn.Conv2d))]
OWN = set()
for n, m in MODS:
    OWN.add(PIDX[id(m.weight)])
    if m.bias is not None: OWN.add(PIDX[id(m.bias)])
EW = [i for i in range(len(params)) if i not in OWN]                 # elementwise tensors (norm gains)
def layer_input(m, x):
    if isinstance(m, nn.Conv2d): x = F.unfold(x, m.kernel_size, stride=m.stride, padding=m.padding).transpose(1, 2).reshape(-1, m.in_channels * m.kernel_size[0] * m.kernel_size[1])
    else: x = x.reshape(-1, m.in_features)
    return torch.cat([x, torch.ones(x.shape[0], 1, device=x.device)], 1) if m.bias is not None else x
def out_grad(m, d): return d.permute(0, 2, 3, 1).reshape(-1, m.out_channels) if isinstance(m, nn.Conv2d) else d.reshape(-1, m.out_features)
def to_mat(m, V):                                                     # a layer's (weight, bias) as one (out, in [+1]) matrix
    w = V[PIDX[id(m.weight)]]; w = w.reshape(w.shape[0], -1)
    return torch.cat([w, V[PIDX[id(m.bias)]][:, None]], 1) if m.bias is not None else w
def from_mat(m, M_, out):
    w = m.weight
    if m.bias is not None: out[PIDX[id(w)]] = M_[:, :-1].reshape(w.shape); out[PIDX[id(m.bias)]] = M_[:, -1].contiguous()
    else: out[PIDX[id(w)]] = M_.reshape(w.shape)

class Bulk:
    def __init__(self, mode):
        self.mode = mode; self.t = 0; self.delta = float(E('DELTA0', 1e-5)); self.xh = None; self.pred = None
        self.K = {i: 1.0 for i in range(len(params))}; self.ac = {i: 0.0 for i in range(len(params))}; self.bc = {i: 1e-30 for i in range(len(params))}
        self.eprev = None; self.refresh_secs = []
    def refresh(self):                                               # basis and per-coordinate curvature of the deflated kernel
        t0 = time.time(); X = XP; f0 = net(X).detach(); N = f0.numel()
        if U.shape[0]:
            JU = torch.stack([RR.Jv_exact(X, unflat(U[k])).flatten() for k in range(U.shape[0])], 1)   # (N, k)
            Vo, _ = torch.linalg.qr(JU); del JU
        else: Vo = torch.zeros(N, 0, device=DEV)
        ins, outs = {}, {}; hs = []
        for li, (n, m) in enumerate(MODS):
            def fh(mod, inp, out, li=li): ins[li] = layer_input(mod, inp[0].detach()); outs[li] = out
            hs.append(m.register_forward_hook(fh))
        f = net(X)
        for h in hs: h.remove()
        A = {li: ins[li].T @ ins[li] for li in ins}; Smat = {li: 0.0 for li in ins}; Gs = []
        gen = torch.Generator(device=DEV); gen.manual_seed(1234 + self.t)
        for r in range(NPR):
            u = torch.randn(N, device=DEV, generator=gen); u = u - Vo @ (Vo.T @ u)
            gr = torch.autograd.grad(f, [outs[li] for li in range(len(MODS))] + params, grad_outputs=u.view_as(f), retain_graph=r < NPR - 1, allow_unused=True)
            dl, gp = gr[:len(MODS)], gr[len(MODS):]
            if self.mode == 'kfac':
                for li, (n, m) in enumerate(MODS): dd = out_grad(m, dl[li].detach()); Smat[li] = Smat[li] + dd.T @ dd
            Gs.append([torch.zeros_like(q) if gi is None else gi.detach() for gi, q in zip(gp, params)])
        del f, outs, ins, Vo
        self.Q = {}; self.d = {}
        for li, (n, m) in enumerate(MODS):
            Gm = [to_mat(m, G_) for G_ in Gs]
            if self.mode == 'kfac': Lm, Rm = Smat[li], A[li]
            else: Lm = sum(g_ @ g_.T for g_ in Gm); Rm = sum(g_.T @ g_ for g_ in Gm)
            QL = torch.linalg.eigh(Lm.double())[1].float(); QR = torch.linalg.eigh(Rm.double())[1].float()
            dd = sum((QL.T @ g_ @ QR) ** 2 for g_ in Gm) * (2 / N) / NPR
            self.Q[li] = (QL, QR); self.d[li] = dd
        for i in EW: self.d[('e', i)] = sum(G_[i] ** 2 for G_ in Gs) * (2 / N) / NPR
        del Gs; self.refresh_secs.append(time.time() - t0)
    def scale(self, d):                                              # the per-coordinate divisor: d (power -1) or sqrt(d d_median) (power -1/2)
        d = d.clamp_min(1e-30)
        return d if POWER == 1.0 else d ** POWER * d.median() ** (1 - POWER)
    def coords(self, li, M_): QL, QR = self.Q[li]; return QL.T @ M_ @ QR
    def back(self, li, Mc): QL, QR = self.Q[li]; return QL @ Mc @ QR.T
    def filt(self, gb):                                              # step-aware Kalman update in parameter space
        if self.xh is None or not FILTER: self.xh = [g_.clone() for g_ in gb]; return
        e = [g_ - p_ for g_, p_ in zip(gb, self.pred)]
        for i in range(len(params)):
            if self.eprev is not None and not self.just_refreshed:
                self.ac[i] = 0.9 * self.ac[i] + 0.1 * float((e[i] * self.eprev[i]).sum()); self.bc[i] = 0.9 * self.bc[i] + 0.1 * float((e[i] * e[i]).sum())
                self.K[i] = min(1.0, max(KMIN, self.K[i] * math.exp(ETA_K * self.ac[i] / self.bc[i])))
            self.xh[i] = self.pred[i] + self.K[i] * e[i]
        self.eprev = e
    def build(self, delta):                                          # step and planned per-coordinate response from x_hat
        dl = [torch.zeros_like(q) for q in params]; acoef = {}; self.nclip = 0; self.ntot = 0
        for li, (n, m) in enumerate(MODS):
            xc = self.coords(li, to_mat(m, self.xh)); raw = -C * xc / self.scale(self.d[li]); dc = raw.clamp(-delta, delta)
            self.nclip += int((raw.abs() > delta).sum()); self.ntot += raw.numel()
            acoef[li] = (self.d[li] * dc.abs() / xc.abs().clamp_min(1e-30)).clamp(0, 1); from_mat(m, self.back(li, dc), dl)
        for i in EW:
            raw = -C * self.xh[i] / self.scale(self.d[('e', i)]); dc = raw.clamp(-delta, delta)
            self.nclip += int((raw.abs() > delta).sum()); self.ntot += raw.numel()
            acoef[('e', i)] = (self.d[('e', i)] * dc.abs() / self.xh[i].abs().clamp_min(1e-30)).clamp(0, 1); dl[i] = dc
        return dl, acoef
    def predict(self, acoef):                                        # x_hat^- = Q (1 - a) Q^T x_hat, in the basis the step was taken in
        pr = [torch.zeros_like(q) for q in params]
        for li, (n, m) in enumerate(MODS): from_mat(m, self.back(li, (1 - acoef[li]) * self.coords(li, to_mat(m, self.xh))), pr)
        for i in EW: pr[i] = (1 - acoef[('e', i)]) * self.xh[i]
        self.pred = pr

def stage_error(Dl, XS):
    w0 = [q.detach().clone() for q in params]; jd = RR.Jv_exact(XS, Dl)
    with torch.no_grad():
        f0 = net(XS)
        for q, d in zip(params, Dl): q.add_(d)
        f1 = net(XS)
        for q, q0 in zip(params, w0): q.copy_(q0)
    return float((f1 - f0 - jd).norm() / jd.norm().clamp_min(1e-30))

# ---- response probe in the arm's own basis (block 1 matrices, coordinates fixed at the start)
class Resp:
    def __init__(self, basis_of):
        gsel = torch.Generator(device='cpu'); gsel.manual_seed(77 + K.SEED); self.items = []
        blk = [(li, n, m) for li, (n, m) in enumerate(MODS) if n.startswith('blocks.1.')]
        per = NM // len(blk)
        for li, n, m in blk:
            QL, QR = basis_of(li, m); sz = QL.shape[1] * QR.shape[1]; ix = torch.randperm(sz, generator=gsel)[:per].to(DEV)
            self.items.append((li, m, QL.clone(), QR.clone(), ix))
        self.G0, self.G1, self.D = [], [], []
    def c(self, V): return torch.cat([(QL.T @ to_mat(m, V) @ QR).flatten()[ix] for li, m, QL, QR, ix in self.items])
    def rec(self, g0, g1, dl): self.G0.append(self.c(g0)); self.G1.append(self.c(g1)); self.D.append(self.c(dl))
    def report(self):
        dr = min(5, len(self.G0) // 4); G0 = torch.stack(self.G0)[dr:].double(); G1 = torch.stack(self.G1)[dr:].double(); D = torch.stack(self.D)[dr:].double()
        a = 1 - G1 / G0; ok = G0.abs() > 1e-30; am = a[ok]
        dg = G1 - G0; num = ((dg - dg.mean(0)) * (D - D.mean(0))).sum(0) ** 2; den = ((dg - dg.mean(0)) ** 2).sum(0) * ((D - D.mean(0)) ** 2).sum(0)
        r2 = (num / den.clamp_min(1e-300)); x = G0 - G0.mean(0); lag1 = (x[1:] * x[:-1]).sum(0) / (x * x).sum(0).clamp_min(1e-300)
        return dict(a_median=float(am.median()), a_q25=float(am.quantile(0.25)), a_q75=float(am.quantile(0.75)), share_gt1=float((am > 1).double().mean()),
                    share_gt2=float((am > 2).double().mean()), self_r2_median=float(r2.median()), lag1_median=float(lag1.median()), n=int(G0.shape[1]))

# ---- run
REC = dict(val=[], wall=[], loss=[], delta=[], rho=[], K=[], clipped=[], bulk_norm=[], refresh=[], arm=BULK)
if BULK == 'soap':
    from soap import SOAP
    dec = [q for q in net.parameters() if q.dim() >= 2 and q is not net.pos_embed.weight]; nod = [q for q in net.parameters() if q.dim() < 2]
    opt = SOAP([dict(params=dec, weight_decay=0.01), dict(params=[net.pos_embed.weight], weight_decay=0.01, max_precond_dim=1, merge_dims=False),
                dict(params=nod, weight_decay=0.0)], lr=4.24e-3, betas=(0.98, 0.95), precondition_frequency=10, merge_dims=True)
    opt.load_state_dict(S0['opt'])
    for g_ in opt.param_groups: g_['lr'] = 4.24e-3; g_['betas'] = (0.98, 0.95)
    def soap_basis(li, m):
        s = opt.state[m.weight]; Q = s.get('Q', [])
        QL, QR = Q[0].float().to(DEV), Q[1].float().to(DEV)
        if m.bias is not None: QR = torch.block_diag(QR, torch.ones(1, 1, device=DEV))   # bias column kept as its own coordinate
        return QL, QR
    resp = Resp(soap_basis)
else:
    B = Bulk(BULK); B.refresh(); resp = Resp(lambda li, m: B.Q[li]); B.just_refreshed = True
    if E('SAVE_BASIS'):                                              # the bulk's step rule at the start, for atop_bulk.py
        torch.save(dict(Q={li: (q[0].cpu(), q[1].cpu()) for li, q in B.Q.items()}, d={str(k_): v.cpu() for k_, v in B.d.items()}, c=C, mode=BULK,
                        thmin=THMIN, basis=BASIS), os.path.expandvars(E('SAVE_BASIS'))); log('saved bulk basis', E('SAVE_BASIS'))
        if STEPS == 0: sys.exit(0)
del S0
t00 = time.time(); REC['val'].append((0, val_loss())); log(f'   step 0: val {REC["val"][-1][1]:.5e}')
for t in range(STEPS):
    X, Y = draw(BS); g, loss = grad_of(X, Y); gf = flat(g); cg = U @ gf; gbf = gf - U.T @ cg; gb = unflat(gbf)
    top = unflat(-(U.T @ (C * cg / TH))); w0 = [q.detach().clone() for q in params]
    if BULK == 'soap':
        nrm = float(gbf.norm()); cf = min(1.0, 1.0 / max(nrm, 1e-12))
        for q, gi in zip(params, gb): q.grad = (gi * cf).clone()
        opt.step(); net.zero_grad(set_to_none=True)
        bulk = [q.detach() - q0 for q, q0 in zip(params, w0)]
        with torch.no_grad():
            for q, q0 in zip(params, w0): q.copy_(q0)
        Dl = [b_ + t_ for b_, t_ in zip(bulk, top)]; rho = float('nan')
    else:
        if t > 0 and t % R == 0: B.refresh(); B.just_refreshed = True
        B.filt(gb); B.just_refreshed = False
        for tr in range(5):
            bl, acoef = B.build(B.delta); Dl = [b_ + t_ for b_, t_ in zip(bl, top)]; rho = stage_error(Dl, X[:NS])
            if rho <= RHO: break
            B.delta *= 0.5
        if rho < RHO / 4: B.delta *= 1.5
        B.predict(acoef)
        REC['delta'].append(B.delta); REC['rho'].append(rho); REC['K'].append(float(np.median([B.K[i] for i in range(len(params))])))
        REC['clipped'].append(B.nclip / max(B.ntot, 1)); REC['bulk_norm'].append(float(flat(bl).norm()))
    with torch.no_grad():
        for q, q0, d in zip(params, w0, Dl): q.copy_(q0 + d)
    g1, _ = grad_of(X, Y); g1b = unflat(flat(g1) - U.T @ (U @ flat(g1))); resp.rec(gb, g1b, Dl)
    REC['loss'].append(loss); REC['wall'].append(time.time() - t00)
    if (t + 1) % VAL_EVERY == 0 or t == STEPS - 1:
        REC['val'].append((t + 1, val_loss()))
        log(f'   step {t + 1}: val {REC["val"][-1][1]:.5e} train {np.mean(REC["loss"][-VAL_EVERY:]):.5e} | {time.time() - t00:.0f}s'
            + (f' | delta {B.delta:.2e} rho {rho:.3f} K median {REC["K"][-1]:.3f} clipped {np.mean(REC["clipped"][-VAL_EVERY:]):.4f} | refreshes {len(B.refresh_secs)} ({np.mean(B.refresh_secs):.0f}s each)' if BULK != 'soap' else ''))
REC['resp'] = resp.report(); REC.update(filter=FILTER, power=POWER, steps=STEPS, c=C, R=R, npr=NPR, npb=NPB, ntop=int(U.shape[0]), secs=time.time() - t00)
if BULK != 'soap': REC['refresh'] = B.refresh_secs
r_ = REC['resp']; log(f'   response in own basis (block 1, {r_["n"]} coordinates): a median {r_["a_median"]:.3f} [{r_["a_q25"]:.2f}, {r_["a_q75"]:.2f}], share > 1 {r_["share_gt1"]:.3f}, '
                     f'> 2 {r_["share_gt2"]:.3f}, self R^2 median {r_["self_r2_median"]:.3f}, lag-1 of g median {r_["lag1_median"]:+.3f}')
os.makedirs(os.path.dirname(OUT), exist_ok=True); json.dump(REC, open(OUT, 'w'), default=float); log(f'wrote {OUT} ({time.time() - t00:.0f}s)')
