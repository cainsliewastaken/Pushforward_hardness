"""ANALYSIS (2026-10-19): one-step test of a lift step for SOAP / SOAP + Kalman (KALMAN_PLAN.md 4e). Stored constant-lr checkpoints
($SCRATCH/swin_long24/state/L_{soap,kal}_s{SEED}/state_{CK}.pt); nothing is trained.

On a training batch R (NR pairs): residual r = f - y, gradient g = (2/N) J^T r, kernel K = (2/N) J J^T (so K r = J g), lambda_top of G.
The stage identity (THEORY.md 8): over a step delta the kernel along r changes, to first order, by a cross term whose steepest-ascent
direction is B_r g, B_w = (2/N) sum_i w_i Hess f_i (the Hessian of the scalar (2/N) <w, f> with w held fixed: one Hessian-vector product).
Directions tested, each preconditioned by the optimizer's own P = lr Q diag(1/(sqrt v + eps)) Q^T at the checkpoint:
  lift      +P B_r g
  liftf     +P B_rf gf, with the filtered residual rf = r - K r / lambda_top (each direction damped in proportion to its kernel value;
            continuous, no split) and gf = (2/N) J^T rf
  descent   -P g        (the optimizer's own momentum-free step direction: the size reference and a control)
  random    P^1/2 z     (control)
Step delta = eta x s0 x d / |P^-1/2 d|, s0 = |P^1/2 g| (whitened length of one momentum-free step), eta in ETAS; both signs not tried.
Evaluated on a held-out batch H (NH pairs, independent of R), at theta and at theta + delta, P held at its value at theta:
  dL       loss change on H (real forward pass)
  q, qf    kernel along the held-out residual r_H(theta) (and its filtered version), r^T K_H r / |r|^2: the instantaneous removal rate
  a_top    largest eigenvalue of P^1/2 G_H P^1/2 (power iteration, warm-started), against the momentum edge 2 (2 - K) / K
  E_T      the loss left after T steps of the linearised preconditioned flow from the actual residual: r^T exp(-2 T M) r / N,
           M = (2/N) J P J^T on H (Lanczos in output space from r, ML steps), T in TS. Includes the immediate cost of the step.
Decision criterion (stated before the run, 2026-10-19): a lift step is worth a training run only if, on all three seeds, some eta gives
E_T(theta + delta) <= 0.9 E_T(theta) (T = 100 or 1000) with a_top below its edge.
  python lift_check.py  (env SEED, KIND soap|kal, CK, NR, NH, ML, PIT, ETAS, SMOKE)"""
import os, sys, math, json, time
os.environ.setdefault('NCACHE', '2')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bench/third_party/soap'))
import numpy as np, torch
from torch.nn.attention import sdpa_kernel, SDPBackend
import repr_routes as RR
from soap import SOAP
K_ = RR.K; E = os.environ.get; DEV = K_.DEV; log = K_.log; net = K_.net; params = K_.params
torch.backends.cuda.matmul.allow_tf32 = False; torch.backends.cudnn.allow_tf32 = False
KIND = E('KIND', 'soap'); CK = int(E('CK', 24000)); SMOKE = int(E('SMOKE', 0))
NR = int(E('NR', 128)); NH = int(E('NH', 64)); ML = int(E('ML', 0)); PIT = int(E('PIT', 12)); CS = 16
ETAS = [float(x) for x in E('ETAS', '1,3,10,30').split(',')]; TS = [100, 1000]
if SMOKE: NR, NH, PIT, ETAS = 32, 32, 4, [1.0]
OUT = os.path.expandvars(E('OUT', f'$SCRATCH/kx_tests/lift/lift_{KIND}{CK}_s{K_.SEED}{"_smoke" if SMOKE else ""}.json')); os.makedirs(os.path.dirname(OUT), exist_ok=True)
n = sum(q.numel() for q in params); flat = RR.flat; unflat = RR.unflat
pe = net.pos_embed.weight
order = [q for q in params if q.dim() >= 2 and q is not pe] + [pe] + [q for q in params if q.dim() < 2]
gi = {id(q): i for i, q in enumerate(order)}
n1 = sum(q.dim() < 2 for q in params); gset = [0] * (len(order) - 1 - n1) + [1] + [2] * n1
S_ = SOAP(params, lr=1e-3, merge_dims=True, max_precond_dim=10000)

def to_dev(x):
    if torch.is_tensor(x): return x.to(DEV)
    if isinstance(x, list): return [to_dev(y) for y in x]
    return x
st = torch.load(os.path.expandvars(f'$SCRATCH/swin_long24/state/L_{KIND}_s{K_.SEED}/state_{CK}.pt'), weights_only=False, map_location='cpu')
S = []
for q in params:
    i = gi[id(q)]; g_ = st['opt']['param_groups'][gset[i]]; s = st['opt']['state'][i]
    assert s['exp_avg_sq'].numel() == q.numel(), 'state order mismatch'
    S.append(dict(Q=to_dev(s['Q']), v=s['exp_avg_sq'].to(DEV).float(), m=s['exp_avg'].to(DEV).float(), md=g_['merge_dims'], mpd=g_['max_precond_dim'], lr=g_['lr'], eps=g_['eps'],
                  K=float(s['K']) if 'K' in s else None))
net.load_state_dict(st['net']); W0 = [p.detach().clone() for p in params]
Ks = [s['K'] for s in S if s['K'] is not None]; Kmom = float(np.median(Ks)) if Ks else 1 - st['opt']['param_groups'][0]['betas'][0]
EDGE = 2 * (2 - Kmom) / Kmom; del st

def inq(x, s): return S_.project(x, s, merge_dims=s['md'], max_precond_dim=s['mpd'])
def outq(y, s, x): return S_.project_back(y, s, merge_dims=s['md'], max_precond_dim=s['mpd']).reshape(x.shape)
def Ppow(v, e):     # P^e v, e in {0.5, -0.5}
    out = []
    for x, s in zip(unflat(v), S):
        y = inq(x, s); d = (s['v'].reshape(y.shape).sqrt() + s['eps']) ** (-e)
        out.append(outq(y * d, s, x) * s['lr'] ** e)
    return flat(out)
Phalf = lambda v: Ppow(v, 0.5); Pmhalf = lambda v: Ppow(v, -0.5); Pfull = lambda v: Phalf(Phalf(v))

def pairs(m, key):
    _r = np.random.default_rng([8181, K_.SEED, key, m]); xs, ys = [], []
    for c_, o_ in zip(_r.choice(K_.starts, m), _r.integers(0, K_.CH, m)):
        fr = (torch.from_numpy(np.asarray(K_.om[int(c_) + int(o_):int(c_) + int(o_) + K_.LEAD + 1:K_.LEAD], dtype=np.float32)) - K_.TM) / K_.TS
        xs.append(fr[0]); ys.append((fr[1] - fr[0]) / K_.YSC)
    return torch.stack(xs)[:, None], torch.stack(ys)[:, None]
XR, YR = pairs(NR, 1); XH, YH = pairs(NH, 2)
NOUT_R, NOUT_H = YR.numel(), YH.numel()

def setw(delta=None):
    for p, w, d in zip(params, W0, unflat(delta) if delta is not None else [None] * len(params)):
        p.data.copy_(w if d is None else w + d)
def chunks(X): return [(c0, X[c0:c0 + CS].to(DEV)) for c0 in range(0, len(X), CS)]
@torch.no_grad()
def fwd(X): return torch.cat([net(Xc) for _, Xc in chunks(X)])
def JT(X, u):       # J^T u (flat)
    out = torch.zeros(n, device=DEV)
    for c0, Xc in chunks(X):
        with torch.enable_grad():
            f = net(Xc); g = torch.autograd.grad(f, params, grad_outputs=u[c0:c0 + CS], allow_unused=True)
        out += flat([torch.zeros_like(q) if gg is None else gg for gg, q in zip(g, params)])
    return out
def Jv(X, v): V = unflat(v); return torch.cat([RR.Jv_exact(Xc, V) for _, Xc in chunks(X)])
def Bv(X, w, v, N):  # Hessian of (2/N) <w, f> times v (w fixed), double backward with the math attention backend
    out = torch.zeros(n, device=DEV); V = unflat(v)
    for c0, Xc in chunks(X):
        with torch.enable_grad(), sdpa_kernel(SDPBackend.MATH):
            f = net(Xc); s = (2 / N) * (w[c0:c0 + CS] * f).sum()
            g = torch.autograd.grad(s, params, create_graph=True, allow_unused=True)
            d = sum((gg * vv).sum() for gg, vv in zip(g, V) if gg is not None)
            h = torch.autograd.grad(d, params, allow_unused=True)
        out += flat([torch.zeros_like(q) if hh is None else hh.detach() for hh, q in zip(h, params)])
    return out
def Gv(X, v, N): return (2 / N) * JT(X, Jv(X, v))
def power(X, N, v0, it):   # top of P^1/2 G P^1/2 on X, warm-started
    v = v0 / v0.norm(); lam = 0.0
    for _ in range(it):
        y = Phalf(Gv(X, Phalf(v), N)); lam = float(v @ y); v = y / y.norm()
    return lam, v
def ET(X, r, N):   # r^T exp(-2 T M) r / N, M = (2/N) J P J^T, Lanczos in output space from r
    rf = r.reshape(-1); b0 = float(rf.norm()); Vb = [rf / b0]; al, be = [], []
    for j in range(ML):
        w = (2 / N) * Jv(X, Pfull(JT(X, Vb[j].view_as(r)))).reshape(-1)
        a = float(w @ Vb[j]); al.append(a); w = w - a * Vb[j] - (be[-1] * Vb[j - 1] if j else 0)
        for u in Vb: w = w - float(w @ u) * u
        b = float(w.norm())
        if j + 1 < ML:
            if b < 1e-10 * b0: break
            be.append(b); Vb.append(w / b)
    m = len(al); T = np.diag(al) + np.diag(be[:m - 1], 1) + np.diag(be[:m - 1], -1); mu, U = np.linalg.eigh(T)
    return {t: float(b0 ** 2 * (U[0] ** 2 * np.exp(-2 * t * np.clip(mu, 0, None))).sum() / N) for t in TS}, float(mu.max())

t00 = time.time(); gen = torch.Generator(device=DEV); gen.manual_seed(77 + K_.SEED)
setw()
rR = fwd(XR) - YR.to(DEV); g = (2 / NOUT_R) * JT(XR, rR)
v_ =torch.randn(n, device=DEV, generator=gen); v_ /= v_.norm(); lamG = 0.0
for _ in range(PIT + 8): y = Gv(XR, v_, NOUT_R); lamG = float(v_ @ y); v_ = y / y.norm()
rRf = rR - Jv(XR, g) / lamG; gf = (2 / NOUT_R) * JT(XR, rRf)
lift = Pfull(Bv(XR, rR, g, NOUT_R)); liftf = Pfull(Bv(XR, rRf, gf, NOUT_R)); desc = -Pfull(g); rnd = Phalf(torch.randn(n, device=DEV, generator=gen))
mstep = -flat([outq(s['m'] / (s['v'].sqrt() + s['eps']), s, s['m']) * s['lr'] for s in S])   # the optimizer's real step at the checkpoint
s0 = float(Pmhalf(mstep).norm())
log(f'== lift_check {KIND}{CK} seed {K_.SEED}: lambda_top(G_R) {lamG:.4g}, |rf|/|r| {float(rRf.norm() / rR.norm()):.3f}, momentum gain {Kmom:.4g} '
    f'(edge {EDGE:.4g}); cos(lift, desc) {float(lift @ desc / (lift.norm() * desc.norm())):+.3f}, cos(liftf, desc) {float(liftf @ desc / (liftf.norm() * desc.norm())):+.3f}; {time.time() - t00:.0f}s')
if SMOKE:   # B check against a finite difference of g_w(theta) = (2/N) J^T w along v (w fixed)
    gp = lambda d: (setw(d), (2 / NOUT_R) * JT(XR, rR))[1]
    for ep in (1e-3, 1e-4, 1e-5):
        v = lift / lift.norm() * ep * float(flat(W0).norm())
        fd = (gp(v) - gp(-v)) / 2; setw(); bv = Bv(XR, rR, v, NOUT_R)
        log(f'   B check eps {ep:g}: |Bv - FD| / |Bv| = {float((bv - fd).norm() / bv.norm()):.3e}, cos {float(bv @ fd / (bv.norm() * fd.norm())):.5f}')

# held-out reference at theta
rH0 = fwd(XH) - YH.to(DEV)
w_ = torch.randn(n, device=DEV, generator=gen); w_ /= w_.norm(); lamGH = 0.0
for _ in range(PIT + 8): y = Gv(XH, w_, NOUT_H); lamGH = float(w_ @ y); w_ = y / y.norm()
gH0 = JT(XH, rH0); rH0f = rH0 - (2 / NOUT_H) * Jv(XH, gH0) / lamGH
def measure(tag, delta, vtop):
    setw(delta); rH = fwd(XH) - YH.to(DEV); L = float((rH ** 2).mean())
    q = (2 / NOUT_H) * float(JT(XH, rH0).norm() ** 2) / float(rH0.norm() ** 2)
    qf = (2 / NOUT_H) * float(JT(XH, rH0f).norm() ** 2) / float(rH0f.norm() ** 2)
    at, vtop = power(XH, NOUT_H, vtop, PIT); et, mumax = ET(XH, rH, NOUT_H) if ML else ({t: float('nan') for t in TS}, float('nan')); setw()
    return dict(tag=tag, L=L, q=q, qf=qf, a_top=at, a_edge=at / EDGE, E=et, mu_max=mumax), vtop
base, vtop0 = measure('base', None, torch.randn(n, device=DEV, generator=gen))
R = dict(kind=KIND, ck=CK, seed=K_.SEED, lam_G=lamG, edge=EDGE, Kmom=Kmom, s0=s0, base=base, rows=[]); json.dump(R, open(OUT, 'w'))
log(f'   base: L {base["L"]:.4e}, q {base["q"]:.4g}, qf {base["qf"]:.4g}, a_top {base["a_top"]:.4g} ({base["a_edge"]:.2f} of edge), '
    f'E_100 {base["E"][100]:.4e}, E_1000 {base["E"][1000]:.4e}; {time.time() - t00:.0f}s')
for name, d in (('lift', lift), ('liftf', liftf), ('descent', desc), ('mstep', mstep), ('random', rnd)):
    dn = float(Pmhalf(d).norm())
    for eta in ETAS:
        row, _ = measure(name, d * (eta * s0 / dn), vtop0); row['eta'] = eta
        row.update(dL=row['L'] / base['L'] - 1, dq=row['q'] / base['q'] - 1, dqf=row['qf'] / base['qf'] - 1,
                   gain={t: 1 - row['E'][t] / base['E'][t] for t in TS})
        R['rows'].append(row); json.dump(R, open(OUT, 'w'))
        log(f'   {name:8s} eta {eta:5.2g}: dL {row["dL"]:+.3%}, dq {row["dq"]:+.2%}, dqf {row["dqf"]:+.2%}, a_top/edge {row["a_edge"]:.2f}, '
            f'E_100 {row["gain"][100]:+.2%}, E_1000 {row["gain"][1000]:+.2%} better; {time.time() - t00:.0f}s')
log(f'wrote {OUT}')
