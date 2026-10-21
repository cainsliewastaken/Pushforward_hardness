"""curvcap.py (2026-10-18, Swin chat): per mode, can the stiff-end oscillation be removed, and does the bulk then become predictable?
Design: CURVATURE_CAP_DESIGN.md (revision 4). Small Swin (embed 32, depth 2, head_dim 16, patch 4, window 8) on 2D turbulence average-pooled
256 -> 64, trained from scratch under WSD. Every --R steps the exact full-network Gauss-Newton matrix G = (2 / N_C) J_C^T J_C on a fixed
curvature batch C is built column by column (jvp then vjp) and eigendecomposed: modes U, curvatures lam.
Arms (--arm):
  E0  Adam in the exact basis (b1, b2), lr x WSD factor
  E1  exact basis, no momentum, step_k = c x f_t x w_k x g_k / lam_k with c = --c (1: no sign flips), w_k = gbar_k^2 / (gbar_k^2 + R_k)
      (Wiener factor: gbar EMA 0.9 of the mode's gradient, R EMA 0.9 of its batch-noise variance from the split-batch difference)
  E2  as E1 with --c 1.9 (near the 2 / lam bound)
  P0  Adam in KronQ's per-layer Kronecker basis from the random-sign Gauss-Newton probe ([W | b], A = E[x x^T], S = E[delta delta^T], EMA 0.95,
      bases refreshed every --R steps); parameters outside the Linear layers (convs, norm gains) Adam elementwise
  P1  as E1 in the probe basis, lam_ij = 2 (T / Npix) s_i a_j (T tokens per sample, Npix outputs per sample); non-Linear parameters Adam
States are carried across basis changes by overlaps (first moments O^T x, second moments (O^2)^T x). Clipping (1.0) only in E0 / P0.
Measurements in the exact basis (rebuilt every --R steps for every arm), over each R-step window, per mode as a function of lam (deciles for
display): lag-1 correlation of the gradient coordinate (oscillation), V(1) / 2 R_B (jitter), share of the same-batch change on C explained by
G Delta-w at D = 1, 5, 20 (predictability), the top eigenvalue of the linearised step map M^1/2 G M^1/2 (M the arm's step multiplier),
and a 100-step frozen-batch check at --frozen_at. Validation loss every --eval_every steps.
  python curvcap.py --arm E1 --seed 1 --out OUT.jsonl"""
import argparse, json, math, os, sys, time, copy
import numpy as np, torch, h5py, torch.nn.functional as F
from torch.func import functional_call, jvp, vjp, vmap
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import swin_turb as SW

p = argparse.ArgumentParser()
p.add_argument('--arm', required=True, choices=['E0', 'E1', 'E2', 'P0', 'P1']); p.add_argument('--seed', type=int, default=1)
p.add_argument('--steps', type=int, default=5000); p.add_argument('--warmup', type=int, default=100); p.add_argument('--decay_frac', type=float, default=0.2)
p.add_argument('--batch', type=int, default=64); p.add_argument('--ncb', type=int, default=32, help='curvature batch size')
p.add_argument('--R', type=int, default=100, help='exact rebuild / probe refresh period'); p.add_argument('--lr', type=float, default=2e-3)
p.add_argument('--c', type=float, default=None); p.add_argument('--b1', type=float, default=0.98); p.add_argument('--b2', type=float, default=0.95)
p.add_argument('--wd', type=float, default=0.01); p.add_argument('--lam_floor', type=float, default=1e-3, help='lam_k >= this x lam_max (Levenberg-Marquardt damping)')
p.add_argument('--eval_every', type=int, default=250); p.add_argument('--nval', type=int, default=512); p.add_argument('--frozen_at', default='2500,4500')
p.add_argument('--ncache', type=int, default=96); p.add_argument('--chunkcols', type=int, default=64)
p.add_argument('--embed', type=int, default=32); p.add_argument('--depth', type=int, default=2); p.add_argument('--head_dim', type=int, default=16)
p.add_argument('--trust_eps', type=float, default=0.1, help='E1 / E2 / P1 after the warm phase: Taylor-radius trust region, the measured nonlinear remainder of the predicted gradient change on C, |g(w - D) - g(w) + G D| / |G D|, is kept <= this by a step scale (THEORY.md Theorem 16)')
p.add_argument('--warm', type=int, default=500, help='E1 / E2 / P1: the first WARM steps use the Adam rule of E0 / P0 (Gauss-Newton is degenerate at initialisation)')
p.add_argument('--calib', type=int, default=0, help='P arms: compare lam_ij with the exact Rayleigh quotients at each rebuild')
p.add_argument('--out', required=True)
a = p.parse_args()
if a.c is None: a.c = 1.9 if a.arm == 'E2' else 1.0
DEV = 'cuda'; torch.manual_seed(a.seed); np.random.seed(a.seed); T0 = time.time()
torch.backends.cuda.matmul.allow_tf32 = False; torch.backends.cudnn.allow_tf32 = False
torch.backends.cuda.enable_flash_sdp(False); torch.backends.cuda.enable_mem_efficient_sdp(False)   # forward-mode AD needs the math backend
ROWS = []
def emit(metric, value, step): ROWS.append(dict(arm=a.arm, seed=a.seed, step=step, metric=metric, value=value))
def log(*x): print(*x, flush=True)

# ---------------- data: 2D turbulence, average-pooled 256 -> 64
LEAD, TR0, TR1, TE0 = 10, 20000, 420000, 420000
om = h5py.File(os.path.expandvars('$SCRATCH/training_data/2d_turbulence/full_index.h5'), 'r')['omega']; CH = om.chunks[0] if om.chunks else 1024
starts = np.arange(((TR0 + CH - 1) // CH) * CH, TR1 - CH - LEAD + 1, CH)
rng = np.random.default_rng(1000 + a.seed)
pool = lambda fr: F.avg_pool2d(torch.from_numpy(np.asarray(fr, dtype=np.float32))[:, None], 4)[:, 0]
ci = rng.choice(starts, min(a.ncache, len(starts)), replace=False)
FR = [pool(om[int(c0):int(c0) + CH + LEAD]) for c0 in ci]
TM = float(torch.cat([f_[:64] for f_ in FR]).mean()); TS = float(torch.cat([f_[:64] for f_ in FR]).std())
XC = torch.cat([(f_[:-LEAD] - TM) / TS for f_ in FR]); DY = torch.cat([(f_[LEAD:] - f_[:-LEAD]) / TS for f_ in FR]); YSC = float(DY.std()); YC = DY / YSC; del FR, DY
vf = (pool(om[TE0:TE0 + a.nval + LEAD]) - TM) / TS; XV = vf[:-LEAD][:, None].to(DEV); YV = ((vf[LEAD:] - vf[:-LEAD]) / YSC)[:, None].to(DEV); del vf
gen = torch.Generator().manual_seed(2000 + a.seed)
def draw(m):
    i = torch.randint(0, XC.shape[0], (m,), generator=gen); return XC[i][:, None].to(DEV), YC[i][:, None].to(DEV)
XCB, YCB = draw(a.ncb)                                                    # the fixed curvature batch C
log(f'data: {XC.shape[0]} cached training pairs at 64^2, val {a.nval}, curvature batch {a.ncb}; {time.time() - T0:.0f}s')

# ---------------- model and flat parameters
net = SW.build(a.embed, a.depth, head_dim=a.head_dim, patch_size=4, window_size=8, img=64).to(DEV)
PRM = list(net.parameters()); NAMES = [n for n, _ in net.named_parameters()]; SHP = [q.shape for q in PRM]; SZ = [q.numel() for q in PRM]
OFF = np.cumsum([0] + SZ); P = int(OFF[-1]); NPIX = 64 * 64
DECAY = torch.cat([torch.full((s,), 1.0 if q.dim() >= 2 else 0.0) for q, s in zip(PRM, SZ)]).to(DEV)   # decoupled decay on matrices only
def get_w(): return torch.cat([q.detach().flatten() for q in PRM])
def set_w(w):
    with torch.no_grad():
        for q, o0, o1 in zip(PRM, OFF[:-1], OFF[1:]): q.copy_(w[o0:o1].view_as(q))
def as_dict(w): return {n: w[o0:o1].view(s) for n, s, o0, o1 in zip(NAMES, SHP, OFF[:-1], OFF[1:])}
def fC(w): return functional_call(net, as_dict(w), (XCB,)).flatten()
def grad_on(x, y):
    net.zero_grad(set_to_none=True); F.mse_loss(net(x), y).backward()
    return torch.cat([(q.grad if q.grad is not None else torch.zeros_like(q)).flatten() for q in PRM])
@torch.no_grad()
def val(): return float(F.mse_loss(torch.cat([net(XV[i:i + 64]) for i in range(0, XV.shape[0], 64)]), YV))
log(f'model: {P} parameters')

def build_G(w):
    """exact Gauss-Newton matrix of the mean-squared loss on C, (2 / N_C) J^T J, column by column"""
    N = XCB.numel(); _, vjp_fn = vjp(fC, w); G = torch.empty(P, P, device=DEV)
    for i0 in range(0, P, a.chunkcols):
        k = min(a.chunkcols, P - i0); V = torch.zeros(k, P, device=DEV); V[torch.arange(k), i0 + torch.arange(k)] = 1.0
        JV = vmap(lambda v: jvp(fC, (w,), (v,))[1])(V); G[i0:i0 + k] = vmap(lambda u: vjp_fn(u)[0])(JV)
    G.mul_(2.0 / N); G = 0.5 * (G + G.T); lam, U = torch.linalg.eigh(G)
    return G, lam.clamp_min(0), U

# ---------------- probe (KronQ) basis for the P arms: Linear layers, [W | b]
LIN = [(n, m) for n, m in net.named_modules() if isinstance(m, torch.nn.Linear)]
LINP = {}                                                                 # layer -> (offset of weight, offset of bias or None, o, n)
for n, m in LIN:
    ow = OFF[NAMES.index(n + '.weight')]; ob = OFF[NAMES.index(n + '.bias')] if m.bias is not None else None
    LINP[n] = (int(ow), None if ob is None else int(ob), m.out_features, m.in_features)
INLIN = torch.zeros(P, dtype=torch.bool, device=DEV)
for n, (ow, ob, o, i) in LINP.items():
    INLIN[ow:ow + o * i] = True
    if ob is not None: INLIN[ob:ob + o] = True
class Probe:
    def __init__(s):
        s.A = {}; s.S = {}; s.cap = {}; s.basis = {}
        for n, m in LIN: m.register_forward_hook(s._hook(n))
        s.on = False
    def _hook(s, n):
        def h(m, inp, out):
            if not s.on: return
            x = inp[0].detach().reshape(-1, inp[0].shape[-1]); x = torch.cat([x, torch.ones_like(x[:, :1])], 1) if m.bias is not None else x
            s.cap[n] = x; out.register_hook(lambda g, n=n: s._out(n, g))
        return h
    def _out(s, n, g):
        d = g.detach().reshape(-1, g.shape[-1]); x = s.cap.pop(n); r = d.shape[0]
        Af, Sf = x.T @ x / r, d.T @ d / r
        s.A[n] = Af if n not in s.A else 0.95 * s.A[n] + 0.05 * Af; s.S[n] = Sf if n not in s.S else 0.95 * s.S[n] + 0.05 * Sf
    def stats(s, x):                                                      # random-sign probe backward on one half-batch
        s.on = True; out = net(x); s.on = False
        xi = torch.randint(0, 2, out.shape, device=DEV, generator=None).float() * 2 - 1
        net.zero_grad(set_to_none=True); (xi * out).sum().backward(); net.zero_grad(set_to_none=True)
    def refresh(s):
        new = {}
        for n in s.A:
            ea, UA = torch.linalg.eigh(s.A[n]); es, US = torch.linalg.eigh(s.S[n]); new[n] = (US, es.clamp_min(0), UA, ea.clamp_min(0))
        old = s.basis; s.basis = new; return old, new
TOK = None                                                                # tokens per sample, set at the first probe
def lin_mat(vec, n):                                                      # [W | b] matrix of layer n from a flat vector
    ow, ob, o, i = LINP[n]; W = vec[ow:ow + o * i].view(o, i)
    return torch.cat([W, vec[ob:ob + o][:, None]], 1) if ob is not None else W
def lin_put(vec, n, Mx):
    ow, ob, o, i = LINP[n]; vec[ow:ow + o * i] = Mx[:, :i].flatten()
    if ob is not None: vec[ob:ob + o] = Mx[:, i]

# ---------------- optimizer state
f_sched = lambda t: (min(1.0, t / a.warmup) if a.warmup else 1.0) * (1.0 if t <= (1 - a.decay_frac) * a.steps else max(0.0, (a.steps - t) / (a.decay_frac * a.steps)))
ST = {}
def init_state():
    z = lambda: torch.zeros(P, device=DEV)
    if a.arm == 'E0': ST.update(m=z(), v=z())
    if a.arm in ('E1', 'E2'): ST.update(gb=z(), R=z(), m=z(), v=z())
    if a.arm == 'P0': ST.update(m={}, v={}, me=z(), ve=z())
    if a.arm == 'P1': ST.update(gb={}, R={}, m={}, v={}, me=z(), ve=z())
    ST['t'] = 0
def transport_exact(Uo, Un):
    O = Un.T @ Uo; O2 = O * O
    for k in ('m', 'gb'):
        if k in ST and torch.is_tensor(ST[k]) and a.arm[0] == 'E': ST[k] = O @ ST[k]
    for k in ('v', 'R'):
        if k in ST and torch.is_tensor(ST[k]) and a.arm[0] == 'E': ST[k] = O2 @ ST[k]
def transport_probe(old, new):
    for n, (US, es, UA, ea) in new.items():
        if n not in old: continue
        US0, _, UA0, _ = old[n]; OS = US.T @ US0; OA = UA.T @ UA0
        for k in ('m', 'gb'):
            if k in ST and n in ST[k]: ST[k][n] = OS @ ST[k][n] @ OA.T
        for k in ('v', 'R'):
            if k in ST and n in ST[k]: ST[k][n] = (OS * OS) @ ST[k][n] @ (OA * OA).T
def adam_elementwise(g, mk, vk, lr, t):
    ST[mk].mul_(a.b1).add_(g, alpha=1 - a.b1); ST[vk].mul_(a.b2).addcmul_(g, g, value=1 - a.b2)
    return lr * (ST[mk] / (1 - a.b1 ** t)) / ((ST[vk] / (1 - a.b2 ** t)).sqrt() + 1e-8)

def step_update(w, g, d, t, U, lam, probe):
    """returns the weight change Delta (to subtract) and the per-mode step multiplier for the M operator"""
    f_ = f_sched(t); lr = a.lr * f_; ST['t'] = t
    arm = a.arm if t > a.warm else {'E1': 'E0', 'E2': 'E0', 'P1': 'P0'}.get(a.arm, a.arm)   # warm phase: the Adam rule
    if arm in ('E0', 'P0'):
        n_ = float(g.norm()); g = g * min(1.0, 1.0 / (n_ + 1e-6))      # clip 1.0 (Adam arms only)
    if arm == 'E0':
        gt = U.T @ g; ST['m'].mul_(a.b1).add_(gt, alpha=1 - a.b1); ST['v'].mul_(a.b2).addcmul_(gt, gt, value=1 - a.b2)
        mult = lr / ((ST['v'] / (1 - a.b2 ** t)).sqrt() + 1e-8); D = U @ (mult * ST['m'] / (1 - a.b1 ** t)); return D, ('E', mult)
    if arm in ('E1', 'E2'):
        gt, dt = U.T @ g, U.T @ d; ST['gb'].mul_(0.9).add_(gt, alpha=0.1); ST['R'].mul_(0.9).addcmul_(dt, dt, value=0.1)
        bc = 1 - 0.9 ** t; gb, R = ST['gb'] / bc, ST['R'] / bc; wk = gb * gb / (gb * gb + R + 1e-30)
        lf = lam.clamp_min(a.lam_floor * float(lam.max())); mult = a.c * f_ * wk / lf; return U @ (mult * gt), ('E', mult)
    # probe arms
    D = torch.zeros(P, device=DEV); multd = {}
    ge = torch.where(INLIN, torch.zeros_like(g), g)
    De = adam_elementwise(ge, 'me', 've', a.lr * f_, t); D = torch.where(INLIN, D, De)
    for n, (US, es, UA, ea) in probe.basis.items():
        Gm = US.T @ lin_mat(g, n) @ UA
        if arm == 'P0':
            if n not in ST['m']: ST['m'][n] = torch.zeros_like(Gm); ST['v'][n] = torch.zeros_like(Gm)
            ST['m'][n].mul_(a.b1).add_(Gm, alpha=1 - a.b1); ST['v'][n].mul_(a.b2).addcmul_(Gm, Gm, value=1 - a.b2)
            mult = lr / ((ST['v'][n] / (1 - a.b2 ** t)).sqrt() + 1e-8); Dm = mult * ST['m'][n] / (1 - a.b1 ** t)
        else:
            Dd = US.T @ lin_mat(d, n) @ UA
            if n not in ST['gb']: ST['gb'][n] = torch.zeros_like(Gm); ST['R'][n] = torch.zeros_like(Gm)
            ST['gb'][n].mul_(0.9).add_(Gm, alpha=0.1); ST['R'][n].mul_(0.9).addcmul_(Dd, Dd, value=0.1)
            bc = 1 - 0.9 ** t; gb, Rr = ST['gb'][n] / bc, ST['R'][n] / bc; wk = gb * gb / (gb * gb + Rr + 1e-30)
            lamij = 2.0 * (TOK / NPIX) * es[:, None] * ea[None, :]; lf = lamij.clamp_min(a.lam_floor * float(lamij.max()))
            mult = a.c * f_ * wk / lf; Dm = mult * Gm
        lin_put(D, n, US @ Dm @ UA.T); multd[n] = mult
    return D, ('P', multd, (a.lr * f_) / ((ST['ve'] / (1 - a.b2 ** t)).sqrt() + 1e-8))

def M_half(x, mspec, U):
    """M^1/2 x for the arm's step multiplier M (symmetric, PSD)"""
    if mspec[0] == 'E': return U @ (mspec[1].clamp_min(0).sqrt() * (U.T @ x))
    _, multd, me = mspec; y = torch.where(INLIN, torch.zeros_like(x), x * me.sqrt())
    for n, (US, es, UA, ea) in PROBE.basis.items():
        lin_put(y, n, US @ (multd[n].clamp_min(0).sqrt() * (US.T @ lin_mat(x, n) @ UA)) @ UA.T)
    return y
def top_step_eig(G, mspec, U, iters=40):
    x = torch.randn(P, device=DEV); x /= x.norm(); ev = 0.0
    for _ in range(iters):
        y = M_half(G @ M_half(x, mspec, U), mspec, U); ev = float(x @ y); x = y / (y.norm() + 1e-30)
    return ev

# ---------------- training loop with measurements
init_state(); PROBE = Probe() if a.arm[0] == 'P' else None
FROZEN = {int(s) for s in a.frozen_at.split(',') if s}
def dec(lam):                                                             # decile of each mode by curvature (display only)
    q = torch.quantile(lam, torch.linspace(0, 1, 11, device=DEV)[1:-1]); return torch.bucketize(lam, q)
def dmean(x, b): return (torch.zeros(10, device=DEV).index_add_(0, b, x) / torch.bincount(b, minlength=10).clamp_min(1)).tolist()
w = get_w(); U = lam = G = None; win = None; mspec = None
emit('config', dict(vars(a), P=P), 0); emit('val', val(), 0)
for t in range(1, a.steps + 1):
    if (t - 1) % a.R == 0:                                                # rebuild the exact basis; close and reopen the measurement window
        tb = time.time(); Gn, lamn, Un = build_G(w)
        if win is not None and len(win['g']) > 2:
            H = torch.stack(win['g']); Hd = torch.stack(win['d']); Hc = H - H.mean(0)
            ac = (Hc[1:] * Hc[:-1]).mean(0) / (Hc * Hc).mean(0).clamp_min(1e-30); V1 = ((H[1:] - H[:-1]) ** 2).mean(0); RB = (Hd * Hd).mean(0)
            b = dec(lam); emit('osc_lag1', dmean(ac, b), win['t0']); emit('frac_flip', dmean((ac < -0.3).float(), b), win['t0'])
            emit('jitter', dmean(V1 / (2 * RB).clamp_min(1e-30), b), win['t0'])
            for D_, (num, den) in win['pred'].items(): emit(f'pred_D{D_}', [1 - x / max(y, 1e-30) for x, y in zip(num, den)], win['t0'])
            emit('top_step_eig', win['tse'], win['t0']); emit('lam_top', lam.topk(20).values.tolist(), win['t0'])
            if mspec is not None and mspec[0] == 'E': emit('a_hist', np.histogram((mspec[1] * lam).clamp_min(1e-12).log10().cpu().numpy(), bins=np.arange(-8, 3.01, 0.5))[0].tolist(), win['t0'])
            log(f't {win["t0"]:5d}: lam_top {float(lam.max()):.3g}, top step eig {win["tse"]:.3g}, osc lag1 (low..high lam) ' + ' '.join(f'{x:+.2f}' for x in dmean(ac, b))
                + ' | jitter ' + ' '.join(f'{x:.2f}' for x in dmean(V1 / (2 * RB).clamp_min(1e-30), b))
                + ' | pred D1/5/20 (top decile) ' + ' '.join(f'{1 - win["pred"][D_][0][9] / max(win["pred"][D_][1][9], 1e-30):.2f}' for D_ in (1, 5, 20) if D_ in win['pred']))
        if a.arm[0] == 'E' and U is not None: transport_exact(U, Un)
        G, lam, U = Gn, lamn, Un
        if PROBE is not None and PROBE.A:
            old, new = PROBE.refresh(); transport_probe(old, new)
            if a.calib:                                                   # lam_ij (Kronecker) against the exact Rayleigh quotient q^T G q
                rat = []
                for n, (US, es, UA, ea) in PROBE.basis.items():
                    for (i, j) in ((-1, -1), (-1, 0), (0, -1), (US.shape[1] // 2, UA.shape[1] // 2)):
                        q = torch.zeros(P, device=DEV); lin_put(q, n, US[:, i][:, None] @ UA[:, j][None, :]); ex = float(q @ (G @ q))
                        kr = 2.0 * (TOK / NPIX) * float(es[i]) * float(ea[j]); rat.append((n, i, j, kr, ex))
                emit('calib', rat, t - 1)
                r_ = [kr / ex for _, _, _, kr, ex in rat if ex > 1e-12 * float(lam.max())]
                log(f'calib at {t - 1}: Kronecker lam / exact Rayleigh quotient, median {np.median(r_):.3g}, range {min(r_):.3g}..{max(r_):.3g} ({len(r_)} modes)')
        win = dict(t0=t - 1, g=[], d=[], w0=w.clone(), gC0=None, pred={}, tse=float('nan'))
        set_w(w); win['gC0'] = grad_on(XCB, YCB)
        emit('rebuild_s', time.time() - tb, t - 1)
    x, y = draw(a.batch); h = a.batch // 2
    if PROBE is not None:
        if TOK is None: TOK = int(np.prod(net.patch_embed(x[:1]).shape[-2:]))
        PROBE.stats(x[:h])
        if not PROBE.basis: PROBE.refresh()
    g1 = grad_on(x[:h], y[:h]); g2 = grad_on(x[h:], y[h:]); g = 0.5 * (g1 + g2); d = 0.5 * (g1 - g2)
    win['g'].append(U.T @ g); win['d'].append(U.T @ d)
    Dw, mspec = step_update(w, g, d, t, U, lam, PROBE)
    if a.arm in ('E1', 'E2', 'P1') and t > a.warm:                     # Taylor-radius trust region (stage error of the predicted change)
        sc = ST.get('trust', 1.0); gcur = grad_on(XCB, YCB); tries = 0
        while True:
            Dt = sc * Dw; GD = G @ Dt; set_w(w - Dt); gnew = grad_on(XCB, YCB); set_w(w)
            rr = float(((gnew - gcur) + GD).norm() / (GD.norm() + 1e-30)); tries += 1
            if rr <= a.trust_eps or tries >= 8: break
            sc *= max(0.1, 0.9 * a.trust_eps / rr)
        ST['trust'] = min(1.0, sc * 1.25); Dw = Dt
        if mspec[0] == 'E': mspec = ('E', mspec[1] * sc)
        else: mspec = ('P', {k: v * sc for k, v in mspec[1].items()}, mspec[2])
        if t % 50 == 0: emit('trust', dict(scale=sc, rem=rr, tries=tries), t)
        if t % a.eval_every == 0: log(f'  trust at {t}: scale {sc:.3g}, remainder {rr:.3f}, tries {tries}')
    if t - 1 == win['t0']: win['tse'] = top_step_eig(G, mspec, U)
    w = w - Dw - (a.lr * f_sched(t) * a.wd) * DECAY * w; set_w(w)
    for D_ in (1, 5, 20):                                                 # predictability of the same-batch change on C
        if t - win['t0'] == D_:
            ch = U.T @ (grad_on(XCB, YCB) - win['gC0']); pr = U.T @ (G @ (w - win['w0'])); b = dec(lam)
            win['pred'][D_] = (torch.zeros(10, device=DEV).index_add_(0, b, (ch - pr) ** 2).tolist(), torch.zeros(10, device=DEV).index_add_(0, b, ch ** 2).tolist())
    if t in FROZEN:                                                       # 100 steps on one fixed batch, on a copy of the state
        keep_w, keep_st = w.clone(), copy.deepcopy(ST); xf, yf = draw(a.batch); Hf = []
        for s in range(100):
            gf = grad_on(xf, yf); Hf.append(U.T @ gf); Dw_, _ = step_update(w, gf, torch.zeros_like(gf), t, U, lam, PROBE); w = w - Dw_; set_w(w)
        Hf = torch.stack(Hf); Vf = ((Hf[1:] - Hf[:-1]) ** 2).mean(0); Hn = torch.stack(win['g']) if len(win['g']) > 2 else None
        if Hn is not None:
            Vn = ((Hn[1:] - Hn[:-1]) ** 2).mean(0); emit('frozen_over_normal', dmean(Vf / Vn.clamp_min(1e-30), dec(lam)), t)
            log(f'frozen check at {t}: V1 frozen / normal (low..high lam) ' + ' '.join(f'{x:.2f}' for x in dmean(Vf / Vn.clamp_min(1e-30), dec(lam))))
        w = keep_w; set_w(w); ST.clear(); ST.update(keep_st)
    if t % a.eval_every == 0 or t == a.steps:
        v_ = val(); emit('val', v_, t); log(f'step {t} val {v_:.5g} wall {time.time() - T0:.0f}s')
        if not math.isfinite(v_) or v_ > 10 * ROWS[1]['value']: emit('diverged', 1, t); log('diverged'); break
with open(a.out, 'w') as fh:
    for r in ROWS: fh.write(json.dumps(r) + '\n')
log('wrote', a.out)
