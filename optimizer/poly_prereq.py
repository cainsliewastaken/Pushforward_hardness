"""ANALYSIS (fork, 2026-10-18): the two prerequisites of STABLE_PER_MODE_OPTIMIZER.md 10.6 / 10.7, on stored checkpoints, nothing
trained, exact forward-mode products throughout (repr_routes.Jv_exact).

A. Lambda, the polynomial step's upper bound on the top eigenvalue of G = (2/N) J^T J (32-sample product batches, as the step uses):
   per batch b (NB batches), the top eigenvalue by Lanczos from a random start (MA steps) and the top Ritz value of the Krylov space
   started from that batch's gradient (MG steps, the space the polynomial's own products span); the spread over batches; the top
   eigenvector of batch 0 evaluated on the other batches (Rayleigh quotient), i.e. how well one batch's top transfers.
B. The noise assumption of 10.5 (observation noise along a direction proportional to its eigenvalue): directions u = the MA Ritz vectors
   of batch 0 (Rayleigh quotients lambda_u = u^T G_0 u spanning the spectrum) and NR random unit directions; R_u = the variance over NG
   independent training batches of 128 pairs of u . g_b; reported R_u / lambda_u against lambda_u. A constant ratio supports the assumption.
  python poly_prereq.py  (env SEED, CK, NB, MA, MG, NG, NR)"""
import os, sys, math, json, time
os.environ.setdefault('NCACHE', '4')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, torch, torch.nn.functional as F
import repr_routes as RR
K = RR.K; E = os.environ.get; DEV = K.DEV; log = K.log; net = K.net; params = K.params
CK = E('CK', 'soap:24000'); NB = int(E('NB', 8)); MA = int(E('MA', 40)); MG = int(E('MG', 20)); NG = int(E('NG', 24)); NR = int(E('NR', 16))
OUT = os.path.expandvars(E('OUT', f'$SCRATCH/kx_tests/poly_prereq_{CK.replace(":", "")}_s{K.SEED}.json'))

_r = np.random.default_rng(6060 + K.SEED)
def pairs(m):                                                        # m random training pairs (x, y), read directly from the h5 file
    xs, ys = [], []
    for c_, o_ in zip(_r.choice(K.starts, m), _r.integers(0, K.CH, m)):
        fr = (torch.from_numpy(np.asarray(K.om[int(c_) + int(o_):int(c_) + int(o_) + K.LEAD + 1:K.LEAD], dtype=np.float32)) - K.TM) / K.TS
        xs.append(fr[0]); ys.append((fr[1] - fr[0]) / K.YSC)
    return torch.stack(xs)[:, None].to(DEV), torch.stack(ys)[:, None].to(DEV)

def krylov_top(Gv, b, m):                                            # top Ritz value of span{b, G b, ..., G^(m-1) b}
    n = sum(q.numel() for q in params); Q = torch.zeros(m, n, device=DEV); q = RR.flat(b); Q[0] = q / q.norm(); T = np.zeros((m, m)); mm = m
    for j in range(m):
        w = RR.flat(Gv(RR.unflat(Q[j]))); T[j, j] = float(w @ Q[j]); w = w - Q[:j + 1].T @ (Q[:j + 1] @ w); w = w - Q[:j + 1].T @ (Q[:j + 1] @ w)
        if j + 1 < m:
            bb = float(w.norm())
            if bb < 1e-12: mm = j + 1; break
            T[j, j + 1] = T[j + 1, j] = bb; Q[j + 1] = w / bb
    del Q; return float(np.linalg.eigvalsh(T[:mm, :mm]).max())

R = {}
kind_, step = CK.split(':')
net.load_state_dict(torch.load(os.path.expandvars(f'$SCRATCH/swin_long24/state/L_{kind_}_s{K.SEED}/state_{step}.pt'), weights_only=False, map_location='cpu')['net'])
t0 = time.time(); A = []; U0 = None
for b in range(NB):
    X, Y = pairs(32); Gv, cnt = RR.gn(X); th, U, res = RR.lanczos_param(Gv, MA, seed=b); g = RR.grad(X, Y); kt = krylov_top(Gv, g, MG)
    row = dict(batch=b, top=th[0], next=th[1:5], top_residual=res[0], krylov_from_gradient=kt, ratio=kt / th[0])
    if b == 0: U0, th0, Gv0 = U, th, Gv                                # batch 0's operator is kept for part B
    else: u = RR.unflat(U0[:, 0]); row['batch0_top_rayleigh'] = RR.dot(u, Gv(u)) / RR.dot(u, u)
    A.append(row); log(f'   A batch {b}: top {th[0]:.2f} (residual {res[0]:.2e}; next {", ".join(f"{x:.1f}" for x in th[1:5])}) | Krylov from the gradient, {MG} steps: {kt:.2f} = {kt / th[0]:.3f} of top'
                       + (f' | batch-0 top vector here: {row["batch0_top_rayleigh"]:.2f}' if b else ''))
    if b: del U
tops = np.array([r['top'] for r in A]); R['A'] = dict(rows=A, top_median=float(np.median(tops)), top_max_over_median=float(tops.max() / np.median(tops)),
                                                     top_min_over_median=float(tops.min() / np.median(tops)))
log(f'== A {CK} seed {K.SEED}: top over {NB} batches median {np.median(tops):.2f}, max/median {tops.max() / np.median(tops):.3f}, min/median {tops.min() / np.median(tops):.3f}; '
    f'Krylov-from-gradient / Lanczos median {np.median([r["ratio"] for r in A]):.3f} (min {min(r["ratio"] for r in A):.3f}) ({time.time() - t0:.0f}s)')

t0 = time.time()
g_ = torch.Generator(device=DEV); g_.manual_seed(77 + K.SEED); n = U0.shape[0]
Rnd = torch.randn(n, NR, device=DEV, generator=g_); Rnd = Rnd / Rnd.norm(dim=0, keepdim=True); D = torch.cat([U0, Rnd], 1)   # directions
lam = list(th0[:MA]) + [RR.dot(RR.unflat(D[:, j]), Gv0(RR.unflat(D[:, j]))) for j in range(MA, MA + NR)]   # all on batch 0's G
P = torch.zeros(NG, D.shape[1], device=DEV)
for k in range(NG):
    X, Y = pairs(128); P[k] = RR.flat(RR.grad(X, Y)) @ D
var = P.var(0, unbiased=True).tolist(); mean = P.mean(0).tolist()
rows = [dict(kind='ritz' if j < MA else 'random', lam=float(lam[j]), noise_var=var[j], mean=mean[j], ratio=var[j] / max(lam[j], 1e-30)) for j in range(D.shape[1])]
R['B'] = rows; rr = np.array([r['ratio'] for r in rows]); ll = np.array([r['lam'] for r in rows])
o = np.argsort(ll)
log(f'== B {CK} seed {K.SEED}: noise variance over {NG} batches of 128 along {MA} Ritz + {NR} random directions ({time.time() - t0:.0f}s)')
for j in o: log(f'   {rows[j]["kind"]:6s} lambda {rows[j]["lam"]:10.4f}  noise var {rows[j]["noise_var"]:.3e}  mean {rows[j]["mean"]:+.3e}  var / lambda {rows[j]["ratio"]:.3e}')
sl = np.polyfit(np.log(np.clip(ll, 1e-12, None)), np.log(np.clip(np.array(var), 1e-30, None)), 1)[0]
R['B_loglog_slope'] = float(sl); log(f'   log-log slope of noise variance against lambda: {sl:.3f} (1 = proportional)')
json.dump(R, open(OUT, 'w'), default=float); log('wrote', OUT)
