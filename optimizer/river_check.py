"""ANALYSIS (2026-10-19): does the optimizer's existing momentum already point down the river, and how stiff is that direction?
Stored checkpoints of the constant-lr runs ($SCRATCH/swin_long24/state/L_{soap,kal}_s{SEED}/state_{6,12,18,24}000.pt); nothing is trained.
For t = 6k, 12k, 18k (N = 6000 steps to the next checkpoint):
  D_t = theta_{t+N} - c^N theta_t, c = 1 - lr wd on weight-decayed tensors (exactly -lr sum_k c^(N-k) u_k: the decay-weighted sum of
        the optimizer's updates over the window, with the weight decay's own shrink removed);
  u_t = -Q (m / (sqrt(v) + eps)) Q^T per tensor: the descent direction of the momentum m stored at t (SOAP's or the Kalman first moment);
  cosines cos(u_t, D_t) and cos(D_t, D_t+N), Euclidean and in the optimizer's whitened metric (x -> P^-1/2 x, P = lr Q diag(1/(sqrt v+eps)) Q^T at t);
  stiffness of a direction x under the optimizer's own step: a(x) = x^T G x / x^T P^-1 x (the Rayleigh quotient of the step operator
  A = P^1/2 G P^1/2 at P^-1/2 x), against a_top = lambda_max(A) (power iteration) and a random whitened direction; a plain step of
  m x lr along a fixed direction x is stable on the line for m a(x) < 2. G = (2/N) J^T J on NC independent pairs, exact products.
Null for a cosine between unrelated directions: ~1 / sqrt(n) = 5.5e-4.
  python river_check.py  (env SEED, KIND soap|kal, NC, PI, OUT)"""
import os, sys, math, json, time
os.environ.setdefault('NCACHE', '2')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bench/third_party/soap'))
import numpy as np, torch
import repr_routes as RR
from soap import SOAP
K = RR.K; E = os.environ.get; DEV = K.DEV; log = K.log; net = K.net; params = K.params
torch.backends.cuda.matmul.allow_tf32 = False; torch.backends.cudnn.allow_tf32 = False
KIND = E('KIND', 'soap'); NC = int(E('NC', 128)); PI = int(E('PI', 30)); CS = 64; STEPS = [6000, 12000, 18000, 24000]
OUT = os.path.expandvars(E('OUT', f'$SCRATCH/kx_tests/river/river_{KIND}_s{K.SEED}.json')); os.makedirs(os.path.dirname(OUT), exist_ok=True)
n = sum(q.numel() for q in params); flat = RR.flat; unflat = RR.unflat
pe = net.pos_embed.weight                                # harness order (swin_kalman.py): 2-D+ except pos_embed, pos_embed, 1-D
order = [q for q in params if q.dim() >= 2 and q is not pe] + [pe] + [q for q in params if q.dim() < 2]
gi = {id(q): i for i, q in enumerate(order)}
n1 = sum(q.dim() < 2 for q in params); gset = [0] * (len(order) - 1 - n1) + [1] + [2] * n1   # param group of each state index
S_ = SOAP(params, lr=1e-3, merge_dims=True, max_precond_dim=10000)

def to_dev(x):
    if torch.is_tensor(x): return x.to(DEV)
    if isinstance(x, list): return [to_dev(y) for y in x]
    return x
def load(step):
    st = torch.load(os.path.expandvars(f'$SCRATCH/swin_long24/state/L_{KIND}_s{K.SEED}/state_{step}.pt'), weights_only=False, map_location='cpu')
    groups = st['opt']['param_groups']; S = []
    for q in params:
        i = gi[id(q)]; g = groups[gset[i]]; s = st['opt']['state'][i]
        S.append(dict(Q=to_dev(s['Q']),exp_avg=s['exp_avg'].to(DEV).float(), exp_avg_sq=s['exp_avg_sq'].to(DEV).float(),
                      md=g['merge_dims'], mpd=g['max_precond_dim'], lr=g['lr'], wd=g['weight_decay'], eps=g['eps']))
        assert s['exp_avg_sq'].numel() == q.numel(), 'state order mismatch'
    W = [st['net'][nm].to(DEV).float() for nm, _ in net.named_parameters()]
    return st, S, W

def inq(x, s):  return S_.project(x, s, merge_dims=s['md'], max_precond_dim=s['mpd'])
def outq(y, s, x): return S_.project_back(y, s, merge_dims=s['md'], max_precond_dim=s['mpd']).reshape(x.shape)
def descent(S):  return flat([-outq(s['exp_avg'] / (s['exp_avg_sq'].sqrt() + s['eps']), s, s['exp_avg']) for s in S])
def Pmhalf(S, v):   # P^-1/2 x = Q (Q^T x sqrt(sqrt(v)+eps)) Q^T / sqrt(lr)
    return flat([outq(inq(x, s) * (s['exp_avg_sq'].reshape(inq(x, s).shape).sqrt() + s['eps']).sqrt(), s, x) / math.sqrt(s['lr']) for x, s in zip(unflat(v), S)])
def Phalf(S, v):
    return flat([outq(inq(x, s) / (s['exp_avg_sq'].reshape(inq(x, s).shape).sqrt() + s['eps']).sqrt(), s, x) * math.sqrt(s['lr']) for x, s in zip(unflat(v), S)])

def pairs(m, key):
    _r = np.random.default_rng([7171, K.SEED, key, m]); xs = []
    for c_, o_ in zip(_r.choice(K.starts, m), _r.integers(0, K.CH, m)):
        fr = (torch.from_numpy(np.asarray(K.om[int(c_) + int(o_):int(c_) + int(o_) + K.LEAD + 1:K.LEAD], dtype=np.float32)) - K.TM) / K.TS
        xs.append(fr[0])
    return torch.stack(xs)[:, None]
X = pairs(NC, 1); NOUT = X[0].numel() * len(X)
def Gv(v):
    V = unflat(v); out = torch.zeros(n, device=DEV)
    for c0 in range(0, len(X), CS):
        Xc = X[c0:c0 + CS].to(DEV)
        with torch.enable_grad():
            f = net(Xc); u = RR.Jv_exact(Xc, V)
            g = torch.autograd.grad(f, params, grad_outputs=u, allow_unused=True)
        out += (2 / NOUT) * flat([torch.zeros_like(q) if gg is None else gg for gg, q in zip(g, params)])
    return out

def cos(a, b): return float(a @ b / (a.norm() * b.norm()).clamp_min(1e-30))
def stiff(S, x):  # a(x) = x^T G x / x^T P^-1 x
    w = Pmhalf(S, x); return float(x @ Gv(x)) / float(w @ w)

R = dict(kind=KIND, seed=K.SEED, nc=NC, rows=[]); t00 = time.time(); gen = torch.Generator(device=DEV); gen.manual_seed(31 + K.SEED)
ck = {s: load(s) for s in STEPS}
log(f'== river_check {KIND} seed {K.SEED}: lr {ck[STEPS[0]][1][0]["lr"]:g}, sched {getattr(ck[STEPS[0]][0]["args"], "sched", "?")}, '
    f'decay_start {getattr(ck[STEPS[0]][0]["args"], "decay_start", "?")}; G on {NC} pairs')
Dprev = None
for t, t2 in zip(STEPS[:-1], STEPS[1:]):
    st, S, W = ck[t]; _, _, W2 = ck[t2]; N_ = t2 - t
    D = flat([w2 - (1 - s['lr'] * s['wd']) ** N_ * w for w, w2, s in zip(W, W2, S)])
    u = descent(S)
    for p_, w in zip(params, W): p_.data.copy_(w)       # network at t for the curvature
    Dw, uw = Pmhalf(S, D), Pmhalf(S, u)
    row = dict(t=t, cos_u_D=cos(u, D), cos_u_D_white=cos(uw, Dw), D_norm=float(D.norm()), dec_share=float(1 - (D.norm() / flat([w2 - w for w, w2 in zip(W, W2)]).norm())))
    if Dprev is not None: row.update(cos_Dprev_D=cos(Dprev, D), cos_Dprev_D_white=cos(Pmhalf(S, Dprev), Dw))
    v = torch.randn(n, device=DEV, generator=gen); v /= v.norm(); lam = 0.0
    for _ in range(PI):
        y = Phalf(S, Gv(Phalf(S, v))); lam = float(v @ y); v = y / y.norm()
    z = torch.randn(n, device=DEV, generator=gen)
    row.update(a_top=lam, a_u=stiff(S, u), a_D=stiff(S, D), a_rand=stiff(S, Phalf(S, z)))
    R['rows'].append(row); json.dump(R, open(OUT, 'w')); Dprev = D
    log(f'   t {t:5d}: cos(u, D) {row["cos_u_D"]:+.3f} (white {row["cos_u_D_white"]:+.3f})'
        + (f'; cos(D_prev, D) {row["cos_Dprev_D"]:+.3f} (white {row["cos_Dprev_D_white"]:+.3f})' if 'cos_Dprev_D' in row else '')
        + f'; a_top {lam:.4g}, a(u) {row["a_u"]:.4g}, a(D) {row["a_D"]:.4g}, a(random) {row["a_rand"]:.4g}; {time.time() - t00:.0f}s')
log(f'wrote {OUT}')
