"""ANALYSIS (STABLE_PER_MODE_OPTIMIZER.md 17.13): the roughness ratio Lambda / sigma_R^2 of the step's kernel, for several metrics P.

K_P = (2/N) J W J^T in output space on a batch of NCB pairs, W = (I - U U^T) P (I - U U^T) (exact top U projected out). The roughness
function is the Krylov functional (THEORY / Part I: the slow part of the current error under the current kernel): r_M = r - K_P x_M,
the residual of the best M-term Krylov fit of the batch residual r (MINRES on the Lanczos tridiagonal). Reported per M:
  rough share  ||r_M||^2 / ||r||^2       (what an M-term step in K_P cannot remove),
  sigma_R^2   = r^_M^T K_P r^_M          (the kernel's strength on it, Thm 1 / Cor 1: its energy falls at most at this rate),
  Lambda      = top Ritz value of K_P,   ratio Lambda / sigma_R^2, and d_pred = 2 sqrt(ratio): the degree a nonnegative polynomial in K_P
                needs to move that rough part at the full rate.
Metrics: G (P = I), soap (SOAP's basis, 1 / d per coordinate, floor FLOOR x layer median), kfac[:F] (deflated K-FAC basis, floor F x top),
soap^p (SOAP's basis with d^p: p = 0.5 compresses the log-spectrum by half), soapv (SOAP's own lr / sqrt(v) step metric).
The self-consistent degree is the M at which d_pred(M) ~ M (the rough part of an M-term fit needs about M terms).
  python sigma_r.py  (env SEED, CK, METRICS, NCB, MS, FLOOR, FLOORTOP_KFAC, OUT; basis_compare's env for the probes)"""
import os, sys, math, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('GMEAS', '0')
import numpy as np, torch, torch.nn.functional as F
import basis_compare as BC
RR = BC.RR; K = BC.K; E = os.environ.get; DEV = BC.DEV; log = BC.log; net = BC.net; params = BC.params; n = BC.n; flat, unflat = BC.flat, BC.unflat
METRICS = E('METRICS', 'G,soap,kfac').split(','); NCB = int(E('NCB', 32)); MS = int(E('MS', 32)); CS = BC.CS
FT_KFAC = float(E('FLOORTOP_KFAC', 1e-2)); OUT = os.path.expandvars(E('OUT', f'$SCRATCH/kx_tests/sigma_r_s{K.SEED}.json'))
U = BC.U; Pj = BC.Pj; MS_LIST = [m for m in (2, 4, 8, 16, 32, 64) if m <= MS]

X, Y = BC.pairs(NCB, 11); X, Y = X.to(DEV), Y.to(DEV)
with torch.no_grad(): f0 = torch.cat([net(X[c:c + CS]) for c in range(0, len(X), CS)])
r = (f0 - Y).flatten(); N = r.numel()
def JT(u):                                                           # J^T u, flat
    out = torch.zeros(n, device=DEV); uu = u.view_as(f0)
    for c in range(0, len(X), CS):
        f = net(X[c:c + CS]); g = torch.autograd.grad(f, params, grad_outputs=uu[c:c + CS], allow_unused=True)
        out += flat([torch.zeros_like(q) if g_ is None else g_ for g_, q in zip(g, params)])
    return out
def Jv(v): V = unflat(v); return torch.cat([RR.Jv_exact(X[c:c + CS], V).detach().flatten() for c in range(0, len(X), CS)])

def metric(name):
    if name == 'G': return lambda v: Pj(v)
    if name.startswith('soapv'):                                     # SOAP's own step metric: lr / (sqrt(v) + eps) in its basis (saved state)
        Qd = BC.build('soap', *P1); Q, d, ev, kind = Qd; lr = 4.24e-3
        for li, (nm, m) in enumerate(BC.MODS):
            if Q.get(li) is not None: d[li] = (BC.SST[BC.gi[id(m.weight)]]['exp_avg_sq'].float().to(DEV).reshape(d[li].shape).sqrt() + 1e-8) / lr
        for key in list(d):
            if isinstance(key, tuple):
                v_ = BC.SST[BC.gi[id(params[key[1]])]]['exp_avg_sq'].float().to(DEV)
                if v_.numel() == d[key].numel(): d[key] = (v_.reshape(d[key].shape).sqrt() + 1e-8) / lr
        return lambda v: Pj(BC.Phalf(Qd, BC.Phalf(Qd, Pj(v))))
    if name.startswith('soap'):                                      # soap or soap^p: per-coordinate curvature d raised to the power p
        Qd = BC.build('soap', *P1); pw = float(name.split('^')[1]) if '^' in name else 1.0
        if pw != 1.0:
            Q, d, ev, kind = Qd
            for k_ in d: d[k_] = d[k_] ** pw
        return lambda v: Pj(BC.Phalf(Qd, BC.Phalf(Qd, Pj(v))))
    else:                                                            # kfac or kfac:FLOORTOP
        ft = float(name.split(':')[1]) if ':' in name else FT_KFAC; BC.FLOORTOP = ft; Qd = BC.build('kfac', *P1); BC.FLOORTOP = 0.0
    return lambda v: Pj(BC.Phalf(Qd, BC.Phalf(Qd, Pj(v))))
P1 = BC.probes(1)
R = dict(ck=BC.CK, seed=K.SEED, ncb=NCB, N=N, rows=[]); t00 = time.time()
log(f'== sigma_r {BC.CK} seed {K.SEED}: residual on {NCB} pairs (N = {N}, ||r||^2 / N = {float(r @ r) / N:.4e}); {U.shape[0]} exact top modes '
    f'projected out of every metric; Lanczos {MS} steps from r')
for name in METRICS:
    W = metric(name); Kp = lambda u: (2 / N) * Jv(W(JT(u))); t0 = time.time()
    Qm = torch.zeros(MS + 1, N, device=DEV); beta0 = float(r.norm()); Qm[0] = r / beta0; al, be = [], []
    for j in range(MS):                                              # Lanczos in output space, full reorthogonalisation
        w = Kp(Qm[j]); al.append(float(w @ Qm[j]))
        for _ in range(2): w = w - Qm[:j + 1].T @ (Qm[:j + 1] @ w)
        be.append(float(w.norm())); Qm[j + 1] = w / be[-1]
    rows = []
    for M in MS_LIST:                                                # MINRES residual of the M-term Krylov fit
        Tb = np.zeros((M + 1, M)); Tb[np.arange(M), np.arange(M)] = al[:M]; Tb[np.arange(1, M + 1), np.arange(M)] = be[:M]
        Tb[np.arange(M - 1), np.arange(1, M)] = be[:M - 1]
        e1 = np.zeros(M + 1); e1[0] = beta0; y = np.linalg.lstsq(Tb, e1, rcond=None)[0]; coef = e1 - Tb @ y
        rM = torch.from_numpy(coef).float().to(DEV) @ Qm[:M + 1]; share = float(rM @ rM) / beta0 ** 2
        rh = rM / rM.norm(); sig2 = float(rh @ Kp(rh))
        Tm = np.diag(al[:M]) + np.diag(be[:M - 1], 1) + np.diag(be[:M - 1], -1); Lam = float(np.linalg.eigvalsh(Tm).max())
        rows.append(dict(M=M, rough_share=share, sigma_R2=sig2, Lambda=Lam, ratio=Lam / max(sig2, 1e-300), d_pred=2 * math.sqrt(Lam / max(sig2, 1e-300))))
        log(f'   {name:5s} M = {M:2d}: rough share {share:.3f}, sigma_R^2 {sig2:.4g}, Lambda {Lam:.4g}, Lambda / sigma_R^2 {Lam / max(sig2, 1e-300):.4g}, '
            f'degree needed ~ {rows[-1]["d_pred"]:.1f}')
    del Qm; R['rows'].append(dict(metric=name, rows=rows, secs=time.time() - t0)); json.dump(R, open(OUT, 'w'))
log(f'wrote {OUT} ({time.time() - t00:.0f}s)')
