"""TEST (fork, 2026-10-19; STABLE_PER_MODE_OPTIMIZER.md 19): the exact top modes of G held at a = C with a per-mode Kalman gain, and a
Muon bulk fed the top-deflated gradient. Built so that every part has an LLM-scale form (19.2); nothing stores an n x k basis.

TOP, in function space. A fixed probe batch X_p (NP held-out pairs) and a fixed CountSketch S of its outputs (each output pixel to one of
SK buckets with a random sign, E[S S^T] = I) give A = S^T J_p (NP SK rows) and the sketched Gauss-Newton operator
    G_s = (2 / N) A^T A ,  N = all outputs of X_p (unbiased for G on X_p) ,   kernel K_s = (2 / N) A A^T  (NP SK x NP SK).
Its top eigenvectors u_k (K_s u_k = lam_k u_k) are stored in output space (NP SK x KB, ~4k numbers per mode); the parameter-space modes
are implicit, v_k = A^T u_k / sqrt(N lam_k / 2) (unit, G_s v_k = lam_k v_k), and move with the network because A is re-evaluated at
the current weights every step. Per step, on the probe batch: one JVP of g (coordinates gamma_k = v_k^T g), one forward with graph and
two backward passes (P g and the top step), one JVP of the bulk step and one backward (its top part removed), two JVPs and one forward per
stage-error try. Refresh every RT seconds of training time: one power step and Rayleigh-Ritz on the current K_s (2 KB products); the old basis's residual on the new
kernel is logged (staleness) and the Kalman state is transported to the new modes with V_new^T V_old = U_new^T K_s U_old / sqrt(lam lam').
Modes used: lam >= THMIN and residual <= 0.1 lam. INIT=stored starts the block from the stored Ritz vectors (basis_repro.py, 1,024
pairs; a one-time shortcut), INIT=rand from a random block with NIT refreshes (the LLM-scale start).
  Step: Delta_top = - sum_k (C / lam_k) gamma_hat_k v_k ; per-mode step-aware Kalman filter: prediction gamma^- = (1 - C) gamma_hat,
  innovation e = gamma - gamma^-, gamma_hat = gamma^- + K_k e. Per-mode gain:
    GAIN=noise (default, 19.5): K_k = 1 - R_k / S_k (the scalar Kalman gain P^- / (P^- + R)), R_k = the measurement-noise variance of
      gamma_k from the two half batches, (gamma_k^(1) - gamma_k^(2))^2 / 4, S_k = the innovation variance, both smoothed (0.9 / 0.1);
    GAIN=adapt (19.4, collapses): K_k <- clip(K_k exp(ETA_K <e_t e_t-1> / <e_t^2>), KMIN, 1);  KFIX > 0 holds K_k at KFIX.
  Admission and step size of a mode (19.7): a candidate is stepped only after its curvature on a second probe set (NQ pairs, own sketch)
  has been checked (Rayleigh quotient; KB / SWEEP modes per step, all of them once at the start): stepped iff that curvature / the
  probe's <= TRANS (2: a <= C x TRANS = 1). Step size C / lam_step with lam_step = max(lam, lam_2) x m_k, where m_k is corrected from the
  mode's measured response (RESP=1): q_k = E[(gamma_t - gamma_t+1) gamma_hat_t - K R] / (C s_top gamma_hat_t^2) (realized over designed a,
  the batch-noise term removed), smoothed 0.8 / 0.2, m_k <- clip(m_k q_k^0.2, 0.25, 16). RHOTOP=1: the top step alone is kept inside the
  Taylor radius first (multiplier s_top halved while its stage error > RHO, a safeguard), then the bulk multiplier as before.
  SWEEP > 0 (default 100): streaming subspace iteration instead of refreshes: each step computes ceil(KB / SWEEP) columns of K_s U_next
  on the step's probe graph; at the end of a sweep, Rayleigh-Ritz on the swept span (the modes used next, with their staleness = median
  residual / lam) and one power step for the next span (KB products per sweep, spread over the steps, timed).
BULK, fed g_b = g - P g (P = sum_k v_k v_k^T) and its step projected again, (I - P) step (two-sided, 17.10):
  muon: Nesterov momentum BETA on g_b, Newton-Schulz orthogonalisation of each tensor as a matrix (shape[0], -1) (a vector: g / |g|), no
    second moment, no division by a measured scale; per-tensor rate fixed at the start so that the update RMS equals SOAP's at the
    checkpoint (no hand-set lr); one multiplier s for the whole bulk, halved while the stage error on the probe > RHO, raised x1.5 up to
    SMAX when < RHO / 4.
  soap: SOAP with the checkpoint's state (lr 4.24e-3, b1 0.98, clipping 1.0), the reference in the same runner (with the top: the same
    stage-error multiplier on its bulk step; without: SOAP as it is). Muon alone keeps the stage-error control (it diverges without).
USE_TOP=0 runs the bulk alone; the top is still built (untimed) for the held-out diagnostics unless DIAG=0. Validation on the bulkstep.py harness's 512 held-out pairs (same draw), wall time
excluding validation and diagnostics (refreshes included); the top's realized response a_k = 1 - gamma_k(after) / gamma_k(before) every DIAGT seconds of training time,
on the step's batch (includes the bulk's coupling through that batch's own curvature, zero on average) and on 128 fixed held-out pairs.
  Diagnostics also log the lag-1 correlation of consecutive changes of the held-out top coordinates (energy-weighted; for a mode with
  step size a in the linear model it is -a / 2: 0 for a small step, -0.25 at a = 0.5, -1 for the period-2 bounce at a = 2), and the top error energy on the held-out pairs, sum_k gamma_k^2 / (2 lam_k), and the share of top modes whose
  held-out coordinate changes sign over the step: the comparison between arms for the goal (quiet large modes).
  python topmuon.py  (env SEED, CK, BULK, STEPS, TMAX, C, THMIN, USE_TOP, GAIN, KFIX, SWEEP, TRANS, NQ, RESP, RHOTOP, NP, SK, KB, RT, INIT, NIT, BETA, RHO, SMAX, S0, ETA_K, KMIN, DIAGT, VAL_EVERY, OUT)"""
import os, sys, math, json, time
os.environ.setdefault('NCACHE', '2')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, '/global/u2/c/cainslie/Pushforward_hardness/optimizer/bench/third_party/soap')
import numpy as np, torch, torch.nn.functional as F
import repr_routes as RR
K = RR.K; E = os.environ.get; DEV = K.DEV; log = K.log; net = K.net; params = K.params
CK = E('CK', 'soap:24000'); BULK = E('BULK', 'muon'); STEPS = int(E('STEPS', 100000)); TMAX = float(E('TMAX', 1100)); C = float(E('C', 0.5))
THMIN = float(E('THMIN', 1.0)); USE_TOP = int(E('USE_TOP', 1)); NP = int(E('NP', 64)); SK = int(E('SK', 64)); RT = float(E('RT', 400)); INIT = E('INIT', 'stored'); NIT = int(E('NIT', 6))
KBR = int(E('KB', 320)); BETA = float(E('BETA', 0.95)); RHO = float(E('RHO', 0.1)); SMAX = float(E('SMAX', 1.0)); ETA_K = float(E('ETA_K', 0.05))
KMIN = float(E('KMIN', 0.02)); KFIX = float(E('KFIX', 0)); GAIN = E('GAIN', 'noise'); SWEEP = int(E('SWEEP', 100))   # KFIX > 0: gain held at KFIX
TRANS = float(E('TRANS', 2.0)); NQ = int(E('NQ', 32)); RESP = int(E('RESP', 1)); RHOTOP = int(E('RHOTOP', 1))
DIAGT = float(E('DIAGT', 15)); VAL_EVERY = int(E('VAL_EVERY', 50)); BS = int(E('BS', 128))
BASIS = os.path.expandvars(E('BASIS', f'$SCRATCH/basis_repro/basis_s{K.SEED}_nc1024_A_grad.pt'))
OUT = os.path.expandvars(E('OUT', f'$SCRATCH/topmuon/{BULK}_top{USE_TOP}_s{K.SEED}.json'))
torch.backends.cuda.matmul.allow_tf32 = False; torch.backends.cudnn.allow_tf32 = False; torch.manual_seed(K.SEED)
flat = RR.flat; unflat = RR.unflat; n = sum(q.numel() for q in params); TOP = bool(USE_TOP); MEAS = TOP or DIAGT > 0   # MEAS: the top is built for the held-out diagnostics even when not stepped

# ---- data: identical to bulkstep.py (same buffer, same validation draw); the probe batch from the held-out chunks, disjoint from validation
_r = np.random.default_rng(8181 + K.SEED); _perm = list(_r.permutation(K.starts)); _pos = [0]
def next_chunk():
    c0 = _perm[_pos[0] % len(_perm)]; _pos[0] += 1
    fr = (torch.from_numpy(np.asarray(K.om[int(c0):int(c0) + K.CH + K.LEAD], dtype=np.float32)) - K.TM) / K.TS
    return fr[:-K.LEAD], (fr[K.LEAD:] - fr[:-K.LEAD]) / K.YSC
xv0, yv0 = next_chunk(); xv1, yv1 = next_chunk()
iv = _r.choice(K.CH, 256 + 32 // 2 + 1, replace=False)
XV = torch.cat([xv0[iv[:256]], xv1[iv[:256]]])[:, None].to(DEV); YV = torch.cat([yv0[iv[:256]], yv1[iv[:256]]])[:, None].to(DEV)
_rest = np.setdiff1d(np.arange(K.CH), iv[:256]); _rp = np.random.default_rng(4242 + K.SEED).choice(_rest, NP, replace=False)
XP = torch.cat([xv0[_rp[:NP // 2]], xv1[_rp[NP // 2:]]])[:, None].to(DEV)
_rq = np.random.default_rng(4343 + K.SEED).choice(np.setdiff1d(_rest, _rp), NQ, replace=False)   # second probe set: the transfer check
XQ = torch.cat([xv0[_rq[:NQ // 2]], xv1[_rq[NQ // 2:]]])[:, None].to(DEV); del xv0, yv0, xv1, yv1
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
    return flat([torch.zeros_like(q) if gi is None else gi.detach() for gi, q in zip(g, params)]), float(l)

kind_, step = CK.split(':')
S0 = torch.load(os.path.expandvars(f'$SCRATCH/swin_long24/state/L_{kind_}_s{K.SEED}/state_{step}.pt'), weights_only=False, map_location='cpu')
net.load_state_dict(S0['net'])

# ---- the top in function space
NO = XP[0].numel(); NFULL = NP * NO                                   # outputs per pair, all outputs of the probe batch
_gk = torch.Generator(device=DEV); _gk.manual_seed(6060 + K.SEED)
HB = torch.randint(0, SK, (NO,), device=DEV, generator=_gk)            # CountSketch: bucket per output pixel (shared), sign per (pair, pixel)
SG = (torch.randint(0, 2, (NP, NO), device=DEV, generator=_gk) * 2 - 1).float()
def sk(Y): return torch.zeros(NP, SK, device=DEV).index_add_(1, HB, Y.reshape(NP, NO) * SG).flatten()
def unsk(u): return (u.view(NP, SK)[:, HB] * SG).view(NP, *XP.shape[1:])
def Av(v): return sk(RR.Jv_exact(XP, unflat(v)))                       # A v, v flat
NFULL2 = NQ * NO; HB2 = torch.randint(0, SK, (NO,), device=DEV, generator=_gk); SG2 = (torch.randint(0, 2, (NQ, NO), device=DEV, generator=_gk) * 2 - 1).float()
def Av2(v): return torch.zeros(NQ, SK, device=DEV).index_add_(1, HB2, RR.Jv_exact(XQ, unflat(v)).reshape(NQ, NO) * SG2).flatten()   # the same on the second set
class Probe:                                                          # forward graph on X_p at the current weights, for A^T u
    def __init__(self): self.f = net(XP)
    def ATu(self, u, keep=True):
        g = torch.autograd.grad(self.f, params, grad_outputs=unsk(u), retain_graph=keep, allow_unused=True)
        return flat([torch.zeros_like(q) if gi is None else gi for gi, q in zip(g, params)])
def Kop(Ub):                                                          # K_s U, one VJP and one JVP per column
    pr = Probe(); W = torch.empty_like(Ub)
    for j in range(Ub.shape[1]): W[:, j] = (2 / NFULL) * Av(pr.ATu(Ub[:, j]))
    del pr; return W

class Top:
    def __init__(self):
        t0 = time.time(); self.secs = []; self.stale = []
        if INIT == 'stored':
            d = torch.load(BASIS, weights_only=False); th = torch.as_tensor(d['th']); sel = torch.argsort(th, descending=True)[:KBR]; sel = sel[th[sel] >= THMIN / 2]   # largest first
            U0 = torch.stack([Av(d['V'][j].to(DEV).float()) for j in sel], 1); del d
        else: U0 = torch.randn(NP * SK, KBR, device=DEV, generator=_gk)
        self.U = torch.linalg.qr(U0)[0]; self.lam = None; self.gh = None; self.ver = None
        for it in range(1 if INIT == 'stored' else NIT): self.refresh(first=True)
        if TOP:
            pr_ = Probe(); self.verify(pr_, len(self.lu)); del pr_     # every candidate checked once before the first step
            ev_, dg_ = self.block(); log(f'   top block step operator on the second set: largest {", ".join(f"{x:.3g}" for x in ev_[:5].tolist())}; '
                                         f'eigenvalues > 1: {int((ev_ > 1).sum())}, > 2: {int((ev_ > 2).sum())} of {len(ev_)}; diagonal max {float(dg_.max()):.3g} (coupling = the difference)')
        log(f'   top: block {self.U.shape[1]} ({INIT} start), {int(self.use.sum())} candidates, {int(self.act().sum())} pass the transfer check '
            f'(curvature on the second set / probe: median {float(self.ratio.median()):.2f}, max {float(self.ratio.max()):.2f}, TRANS {TRANS:g}); lam {", ".join(f"{x:.3g}" for x in self.lam[:4].tolist())} .. '
            f'{float(self.lam[-1]):.3g}; res / lam at 1st, 25 %, 50 %, last: ' + ", ".join(f"{float(self.res[j] / self.lam[j]):.3f}" for j in sorted({0, len(self.lam) // 4, len(self.lam) // 2, len(self.lam) - 1}))
            + f'; sketch {NP} pairs x {SK}, {time.time() - t0:.0f}s')
    def refresh(self, first=False):
        t0 = time.time(); W = Kop(self.U)
        if not first:                                                 # staleness: residual of the basis in use on the current kernel
            r_ = (W[:, self.use] - self.U[:, self.use] * self.lam[self.use]).norm(dim=0) / self.lam[self.use]; self.stale.append(float(r_.median()))
        Q = torch.linalg.qr(W)[0]; W2 = Kop(Q); H = Q.T @ W2; H = (H + H.T) / 2
        ev, Y = torch.linalg.eigh(H.double()); ev, Y = ev.flip(0).float(), Y.flip(1).float()
        Un = Q @ Y; res = (W2 @ Y - Un * ev).norm(dim=0); use = (ev >= THMIN) & (res <= 0.1 * ev.abs())
        Tm = (Un[:, use].T @ W[:, self.use]) / torch.sqrt(ev[use][:, None] * self.lam[self.use][None, :]) if (self.lam is not None and not first) else None
        self.set_modes(Un, ev, use, res, Tm)              # transport: V_new^T V_old = U_new^T K U_old / sqrt(lam lam')
        self.Unext = torch.linalg.qr(W2 @ Y)[0]; self.Wn = torch.zeros_like(self.Unext); self.ptr = 0; self.ready = False   # next span: one power step
        self.version = getattr(self, 'version', 0) + 1; self.secs.append(time.time() - t0)
    def set_modes(self, Un, ev, use, res, Tm):                         # switch to new modes; transport filter, verification and response state
        k = int(use.sum())
        if Tm is not None and self.gh is not None:
            T2 = Tm ** 2; w_ = T2.sum(1).clamp_min(1e-30); self.gh = Tm @ self.gh
            self.mfac = (T2 @ self.mfac) / w_; wv = T2 @ self.ver.float(); r_ = (T2 @ (self.ratio * self.ver)) / wv.clamp_min(1e-30)
            self.ver = wv > 0.9; self.ratio = torch.where(self.ver, r_, torch.ones_like(r_))
        else: self.mfac = torch.ones(k, device=DEV); self.ver = torch.zeros(k, dtype=torch.bool, device=DEV); self.ratio = torch.ones(k, device=DEV)
        if self.gh is not None: self.reset_gain(k)
        self.U, self.lam, self.use = Un, ev, use; self.res = res; self.Uu = Un[:, use]; self.lu = ev[use]; self.nrm = torch.sqrt(NFULL * self.lu / 2)
        self.B2 = torch.zeros(NQ * SK, k, device=DEV); self.vptr = 0; self.rnum = torch.zeros(k, device=DEV); self.rden = torch.zeros(k, device=DEV); self.nresp = 0; self.prev = None
    def act(self): return self.ver & (self.ratio <= TRANS)             # stepped: curvature checked on the second set and within TRANS of the probe's
    def lam_step(self): return self.lu * torch.maximum(self.ratio, torch.ones_like(self.ratio)) * self.mfac   # the larger estimate, corrected by the response
    def verify(self, pr, m):                                          # Rayleigh quotient of m modes on the second set (VJP on the probe, JVP on the second set)
        k = len(self.lu)
        for _ in range(min(m, k)):
            j = self.vptr % k; self.vptr += 1; v = pr.ATu(self.Uu[:, j]) / self.nrm[j]; b_ = Av2(v)
            self.ratio[j] = (2 / NFULL2) * b_.pow(2).sum() / self.lu[j]; self.ver[j] = True; self.B2[:, j] = b_
    def block(self):                                                  # the top block's step operator on the second set, with the coupling:
        a_ = self.act(); B = self.B2[:, a_] / torch.sqrt(self.lam_step()[a_])     # M2 = C Lam_s^-1/2 (V^T G_2 V) Lam_s^-1/2 (diagonal entries = C x ratio / m)
        M2 = C * (2 / NFULL2) * (B.T @ B); ev = torch.linalg.eigvalsh(M2.double()).flip(0).float(); dg = torch.diagonal(M2)
        return ev, dg
    def response(self, gam):                                          # realized response of the stepped modes, from consecutive coordinates
        if RESP and self.prev is not None and self.prev[-1] == self.version:
            gh0, g0, K0, R0, st0, a0, _ = self.prev; d = (g0 - gam) * gh0 - K0 * R0      # E[(gamma_t - gamma_t+1) gamma_hat_t] - noise term
            self.rnum = 0.8 * self.rnum + 0.2 * d * a0; self.rden = 0.8 * self.rden + 0.2 * C * st0 * gh0 ** 2 * a0; self.nresp += 1
            if self.nresp >= 3:
                q = (self.rnum / self.rden.clamp_min(1e-30)).clamp(0.05, 20); upd = a0 & (self.rden > 0)
                self.mfac = torch.where(upd, (self.mfac * q ** 0.2).clamp(0.25, 16), self.mfac)
    def reset_gain(self, k):
        self.Kg = torch.ones(k, device=DEV); self.ac = torch.zeros_like(self.Kg); self.bc = torch.full_like(self.Kg, 1e-30); self.eprev = None
        self.Rn = torch.zeros_like(self.Kg); self.Sn = torch.zeros_like(self.Kg); self.nupd = 0
    def stream(self, pr):                                             # streaming subspace iteration: a few columns of K U_next per step
        c = math.ceil(self.Unext.shape[1] / SWEEP); j1 = min(self.ptr + c, self.Unext.shape[1])
        for j in range(self.ptr, j1): self.Wn[:, j] = (2 / NFULL) * Av(pr.ATu(self.Unext[:, j]))
        self.ptr = j1; self.ready = self.ptr >= self.Unext.shape[1]
    def finalize(self):                                               # end of a sweep: Rayleigh-Ritz on the swept span, power step for the next
        t0 = time.time(); H = self.Unext.T @ self.Wn; H = (H + H.T) / 2
        ev, Y = torch.linalg.eigh(H.double()); ev, Y = ev.flip(0).float(), Y.flip(1).float()
        Un = self.Unext @ Y; res = (self.Wn @ Y - Un * ev).norm(dim=0); use = (ev >= THMIN) & (res <= 0.1 * ev.abs())
        self.stale.append(float((res[use] / ev[use]).median()) if use.any() else float('nan'))
        Tm = (Un[:, use].T @ self.Uu) * torch.sqrt(self.lu[None, :] / ev[use][:, None])   # transport with K U_old ~ U_old Lam_old
        self.set_modes(Un, ev, use, res, Tm)
        self.Unext = torch.linalg.qr(self.Wn @ Y)[0]; self.Wn = torch.zeros_like(self.Unext); self.ptr = 0; self.ready = False
        self.version += 1; self.secs.append(time.time() - t0)
    def coords(self, v): return (self.Uu.T @ Av(v)) / self.nrm         # v_k^T v
    def filt(self, gam, g1=None, g2=None):
        if self.gh is None: self.gh = gam.clone(); self.reset_gain(len(gam)); return
        pred = (1 - C) * self.gh; e = gam - pred
        if GAIN == 'noise':                                           # scalar Kalman: S = P^- + R, K = P^- / S = 1 - R / S, R from the two half batches
            r_ = (g1 - g2) ** 2 / 4; w_ = 1.0 if self.nupd == 0 else 0.1
            self.Rn = (1 - w_) * self.Rn + w_ * r_; self.Sn = (1 - w_) * self.Sn + w_ * e * e; self.nupd += 1
            self.Kg = (1 - self.Rn / self.Sn.clamp_min(1e-30)).clamp(KMIN, 1.0)
        elif self.eprev is not None:
            self.ac = 0.9 * self.ac + 0.1 * e * self.eprev; self.bc = 0.9 * self.bc + 0.1 * e * e
            self.Kg = (self.Kg * torch.exp(ETA_K * self.ac / self.bc)).clamp(KMIN, 1.0)
        if KFIX > 0: self.Kg = torch.full_like(self.Kg, KFIX)
        self.gh = pred + self.Kg * e; self.eprev = e

def ns(M):                                                            # Muon's quintic Newton-Schulz orthogonalisation
    a, b, c = 3.4445, -4.7750, 2.0315; X = M / (M.norm() + 1e-7); tr = X.shape[0] > X.shape[1]
    if tr: X = X.T
    for _ in range(5): A_ = X @ X.T; X = a * X + (b * A_ + c * A_ @ A_) @ X
    return X.T if tr else X
def orth(G_):
    if G_.dim() < 2: return G_ / (G_.norm() + 1e-30)
    return ns(G_.reshape(G_.shape[0], -1)).reshape(G_.shape)
def rms_scale(q): return math.sqrt(max(q.shape[0], q[0].numel())) if q.dim() >= 2 else math.sqrt(q.numel())   # 1 / RMS of orth(.)

from soap import SOAP
dec = [q for q in net.parameters() if q.dim() >= 2 and q is not net.pos_embed.weight]; nod = [q for q in net.parameters() if q.dim() < 2]
opt = SOAP([dict(params=dec, weight_decay=0.01), dict(params=[net.pos_embed.weight], weight_decay=0.01, max_precond_dim=1, merge_dims=False),
            dict(params=nod, weight_decay=0.0)], lr=4.24e-3, betas=(0.98, 0.95), precondition_frequency=10, merge_dims=True)
opt.load_state_dict(S0['opt'])
for g_ in opt.param_groups: g_['lr'] = 4.24e-3; g_['betas'] = (0.98, 0.95)
def soap_step(gbf):                                                   # SOAP's update for the gradient gbf (applied, then undone)
    w0 = [q.detach().clone() for q in params]; cf = min(1.0, 1.0 / max(float(gbf.norm()), 1e-12))
    for q, gi in zip(params, unflat(gbf)): q.grad = (gi * cf).clone()
    opt.step(); net.zero_grad(set_to_none=True); d = flat([q.detach() - q0 for q, q0 in zip(params, w0)])
    with torch.no_grad():
        for q, q0 in zip(params, w0): q.copy_(q0)
    return d

REC = dict(val=[], wall=[], loss=[], s=[], rho=[], ntop=[], gain=[], resp=[], lag=[], top=[], trans=TRANS, nq=NQ, resp_fb=RESP, rhotop=RHOTOP, gain_mode=GAIN, kfix=KFIX, sweep=SWEEP, arm=BULK, thmin=THMIN, init=INIT, np=NP, sk=SK, RT=RT, diagt=DIAGT, c=C)
X0, Y0 = draw(BS)
if BULK == 'muon':                                                    # per-tensor rates: update RMS = SOAP's at the checkpoint (one SOAP step, undone)
    import copy; _st = copy.deepcopy(opt.state_dict()); d0 = unflat(soap_step(grad_of(X0, Y0)[0])); opt.load_state_dict(_st); del _st
    ETA = [float(d_.pow(2).mean().sqrt()) * rms_scale(q) for d_, q in zip(d0, params)]; MB = [torch.zeros_like(q) for q in params]
    log(f'   muon rates from SOAP update RMS: median {np.median([float(d_.pow(2).mean().sqrt()) for d_ in d0]):.3g}')
del S0
log(f'== topmuon {BULK} {CK} seed {K.SEED}: top {"on" if TOP else "off"} (THMIN {THMIN:g}, C {C}, refresh every {RT:.0f}s of training), TMAX {TMAX:.0f}s, SMAX {SMAX}')
tp = Top() if MEAS else None
s_mul = float(E('S0', 1.0)); st_mul = 1.0; lagst = None; t_train = 0.0; next_ref = RT; next_dg = 0.0; REC['val'].append((0, 0.0, val_loss())); log(f'   step 0: val {REC["val"][-1][2]:.5e}')
for t in range(STEPS):
    if TOP and SWEEP > 0 and tp.ready: tp.finalize()
    if MEAS and t_train >= next_ref and not (TOP and SWEEP > 0): next_ref += RT; _tr = time.time(); tp.refresh(); t_train += (time.time() - _tr) if TOP else 0.0   # timed only when the top is stepped
    dg = MEAS and DIAGT > 0 and t_train >= next_dg
    if dg: next_dg += DIAGT
    if dg: gH0 = tp.coords(grad_of(XV[:128], YV[:128])[0])                # held-out response (not timed): before the step
    t0 = time.time(); X, Y = draw(BS)
    if TOP and GAIN == 'noise':                                        # two half-batch gradients: the mean is the batch gradient, the difference measures R
        g1_, l1_ = grad_of(X[:BS // 2], Y[:BS // 2]); g2_, l2_ = grad_of(X[BS // 2:], Y[BS // 2:]); gf = (g1_ + g2_) / 2; loss = (l1_ + l2_) / 2
        c1_, c2_ = tp.coords(g1_), tp.coords(g2_); gam = (c1_ + c2_) / 2; tp.response(gam); tp.filt(gam, c1_, c2_); del g1_, g2_
    else:
        gf, loss = grad_of(X, Y)
        if TOP: gam = tp.coords(gf); tp.response(gam); tp.filt(gam)
    if TOP:
        pr = Probe(); f0 = sk(pr.f.detach())
        A_ = tp.act(); zP = gam / tp.nrm; zT = -(C / tp.lam_step()) * tp.gh * A_ / tp.nrm
        Pg = pr.ATu(tp.Uu @ zP); Dtop = pr.ATu(tp.Uu @ zT); gb = gf - Pg
    else: gb = gf
    if BULK == 'muon':
        U_ = unflat(gb); raw = []
        for i, (u_, q) in enumerate(zip(U_, params)): MB[i].mul_(BETA).add_(u_); raw.append(-ETA[i] * orth(u_ + BETA * MB[i]))
        raw = flat(raw)
    else: raw = soap_step(gb)
    if TOP:
        if BULK == 'soap': pr = Probe()                               # SOAP's step changed the weights in place (restored): rebuild the graph
        if SWEEP > 0: tp.stream(pr); tp.verify(pr, math.ceil(len(tp.lu) / SWEEP))
        Araw = Av(raw); zB = (tp.Uu.T @ Araw) / tp.nrm / tp.nrm; Db = raw - pr.ATu(tp.Uu @ zB, keep=False); del pr
        jT = Av(Dtop); jB = Av(Db)                                    # A D_top, A D_b exactly (K_s u = lam u is only good to the residual)
    elif BULK == 'muon':                                              # the bulk alone: the same stage-error control (Muon is not stable without it)
        with torch.no_grad(): f0 = sk(net(XP))
        Dtop = torch.zeros_like(raw); Db = raw; jT = torch.zeros_like(f0); jB = Av(raw)
    if TOP or BULK == 'muon':
        w0 = [q.detach().clone() for q in params]
        def rho_of(a_, b_):
            with torch.no_grad():
                for q, q0, d_ in zip(params, w0, unflat(a_ * Dtop + b_ * Db)): q.copy_(q0 + d_)
                jd = a_ * jT + b_ * jB; return float((sk(net(XP)) - f0 - jd).norm() / jd.norm().clamp_min(1e-30))
        if TOP and RHOTOP:                                            # the top step alone inside the Taylor radius first (a safeguard; halved per try)
            for tr_ in range(8):
                rt_ = rho_of(st_mul, 0.0)
                if rt_ <= RHO or tr_ == 7: break
                st_mul *= 0.5
            if rt_ < RHO / 4: st_mul = min(1.0, st_mul * 1.5)
        for tr_ in range(6):
            rho = rho_of(st_mul if TOP else 0.0, s_mul)
            if rho <= RHO or tr_ == 5: break
            s_mul *= 0.5
        if rho < RHO / 4: s_mul = min(SMAX, s_mul * 1.5)
        if TOP: tp.prev = (tp.gh.clone(), gam.clone(), tp.Kg.clone(), tp.Rn.clone() if GAIN == 'noise' else torch.zeros_like(gam), st_mul, A_.clone(), tp.version)
        REC['rho'].append(rho)
        if TOP:
            REC['ntop'].append(int(tp.use.sum())); REC['gain'].append(float(tp.Kg.median()))
            REC['top'].append((int(A_.sum()), int(tp.ver.sum()), float(tp.mfac.median()), float((tp.mfac > 1.5).float().mean()), float(tp.ratio.median()), st_mul))
    else:
        with torch.no_grad():
            for q, d_ in zip(params, unflat(raw)): q.add_(d_)
        rho = float('nan')
    REC['s'].append(s_mul); t_train += time.time() - t0
    if dg:                                                            # realized response of the top modes, same batch and held out (not timed)
        gam_ = gam if TOP else tp.coords(gf); a_ = 1 - tp.coords(grad_of(X, Y)[0]) / gam_; gH1 = tp.coords(grad_of(XV[:128], YV[:128])[0]); aH = 1 - gH1 / gH0
        eH = float((gH0 ** 2 / tp.lu).sum()) / 2                        # top error energy on held-out data, sum gamma^2 / (2 lam) (the top's share of the loss excess)
        REC['resp'].append((t, float(a_.median()), float((a_ > 1).float().mean()), float((a_ > 2).float().mean()),
                            float(aH.median()), float((aH > 1).float().mean()), float((aH > 2).float().mean()), eH, float((gH1 * gH0 < 0).float().mean())))
    if lagst is not None:                                             # second step of a diagnostic: lag-1 of the held-out coordinate's changes
        if lagst[2] == tp.version:
            d1 = lagst[1] - lagst[0]; d2 = tp.coords(grad_of(XV[:128], YV[:128])[0]) - lagst[1]; lw = tp.lu
            REC['lag'].append((t, float((d1 * d2 / lw).sum() / (d1 * d1 / lw).sum()), float((d1 * d2).sum() / (d1 * d1).sum())))
        lagst = None
    if dg: lagst = (gH0, gH1, tp.version)
    REC['loss'].append(loss); REC['wall'].append(t_train)
    if not math.isfinite(loss): log(f'   step {t}: loss not finite, stop'); json.dump(REC, open(OUT, 'w'), default=float); sys.exit(3)
    if (t + 1) % VAL_EVERY == 0 or t_train >= TMAX:
        REC['val'].append((t + 1, t_train, val_loss()))
        rr = REC['resp'][-1] if REC['resp'] else None
        log(f'   step {t + 1}: val {REC["val"][-1][2]:.5e} train {np.mean(REC["loss"][-VAL_EVERY:]):.5e} | {t_train:.0f}s ({t_train / (t + 1):.2f} s/step) | s {s_mul:.3g}'
            + (f' rho {rho:.3f}' if REC['rho'] else '') + (f' top {REC["ntop"][-1]} gain median {REC["gain"][-1]:.3f}' if TOP else '')
            + (f' | stepped {REC["top"][-1][0]} (checked {REC["top"][-1][1]}), response factor median {REC["top"][-1][2]:.2f} (>1.5: {REC["top"][-1][3]:.2f}), top multiplier {st_mul:.3g}' if TOP else '')
            + (f' | top response a median / >1 / >2: same batch {rr[1]:.2f} / {rr[2]:.2f} / {rr[3]:.2f}, held out {rr[4]:.2f} / {rr[5]:.2f} / {rr[6]:.2f}; top energy held out {rr[7]:.3e}, sign flips {rr[8]:.2f}' if rr else '')
            + (f' | lag-1 of held-out changes (energy-weighted) median {np.median([x[1] for x in REC["lag"][-8:]]):+.2f}' if REC['lag'] else '')
            + (f' | basis updates {len(tp.secs)}, staleness {tp.stale[-1]:.3f}' if TOP and tp.stale else ''))
    if t_train >= TMAX: break
if MEAS: REC.update(refresh_secs=tp.secs, staleness=tp.stale)
os.makedirs(os.path.dirname(OUT), exist_ok=True); json.dump(REC, open(OUT, 'w'), default=float); log(f'wrote {OUT}')
