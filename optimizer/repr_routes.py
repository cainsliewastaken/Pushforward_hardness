"""ANALYSIS (2026-10-18): three ways to apply the per-mode rule eta_k = c / (lambda_k + mu) without forming the training kernel, for
open question 1 of STABLE_PER_MODE_OPTIMIZER.md (the per-layer Kronecker representation alone fails: kfac_topa.py). Stored checkpoints
only; nothing is trained. Builds on kfac_topa.py (same data, Kronecker factors, probe operator).

Batches: R (32 training pairs with targets): the step's batch, from which the curvature G_R = (2/N) J_R^T J_R and the gradient g_R come;
P (kfac_topa's probe batch, 32 samples): where the true top a of each step operator is measured, (2/N) J_P F J_P^T. 'same' = probe on R.

Route A, solve for the step: x = c (G_R + mu)^-1 g by conjugate gradients with exact products G_R v (one finite-difference
  Jacobian-vector product and one vector-Jacobian product, no kernel stored), preconditioned by the Kronecker rule (lambda_hat + mu)^-1.
  Reported: iterations to relative residual 1e-1 / 1e-2 / 1e-3, with the Kronecker preconditioner ('kron', 'diag') and without;
  the true top a on P of the (converged) solve operator, i.e. how far curvature from one 32-sample batch carries to another;
  warm start: after a step of the solved direction (scaled to stage error rho <= 0.1), iterations to 1e-2 cold vs warm-started from the
  previous solution, same batch and a new batch.
Route B, exact top subspace + Kronecker rest: U = top-k eigenvectors of G_R (Lanczos), F_B = U c/(Lambda + mu) U^T + (I - UU^T) F_kron (I - UU^T).
Route C, Kronecker step corrected where it fails: H = F^1/2 G_R F^1/2 (F = the Kronecker rule); the number of eigenvalues of H above 1
  (stochastic Lanczos); the step rescaled along the top Ritz vectors of H with theta > 1 to theta = 1.
For B and C: the true top a on P ('other') and on R ('same'); the ideal is <= c.
  python repr_routes.py  (env SEED, CK e.g. soap:24000 or v4:24000, DELTAS, KB, MB, MC, MA, SMOKE)"""
import os, sys, math, json, time, copy
os.environ.setdefault('NCACHE', '4')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, torch, torch.nn.functional as F
from torch.func import jvp as _jvp, functional_call
from torch.nn.attention import sdpa_kernel, SDPBackend
import kfac_topa as K
E = os.environ.get; DEV = K.DEV; C = K.C; log = K.log; net = K.net; params = K.params
SMOKE = int(E('SMOKE', 0)); CK = E('CK', 'soap:24000'); DELTAS = [float(x) for x in E('DELTAS', '1e-2,1e-3').split(',')]
KB = [int(x) for x in E('KB', '16,64').split(',')]; MB = int(E('MB', 160)); MC = int(E('MC', 160)); MA = int(E('MA', 30))
NSLQ = int(E('NSLQ', 4)); MSLQ = int(E('MSLQ', 80)); CGMAX = int(E('CGMAX', 300))
if SMOKE: KB, MB, MC, MA, NSLQ, MSLQ, CGMAX, DELTAS = [4], 12, 12, 6, 1, 10, 15, DELTAS[:1]
OUT = os.path.expandvars(E('OUT', f'$SCRATCH/kx_tests/repr_routes_{CK.replace(":", "")}_s{K.SEED}{"_smoke" if SMOKE else ""}.json'))

# ---- the step's batch R: 32 training pairs with targets (own RNG; kfac_topa's cache holds inputs only)
_r = np.random.default_rng(5150 + K.SEED); _xr, _yr = [], []
for c_, o_ in zip(_r.choice(K.starts, 32), _r.integers(0, K.CH, 32)):
    fr = (torch.from_numpy(np.asarray(K.om[int(c_) + int(o_):int(c_) + int(o_) + K.LEAD + 1:K.LEAD], dtype=np.float32)) - K.TM) / K.TS
    _xr.append(fr[0]); _yr.append((fr[1] - fr[0]) / K.YSC)
XR, YR = torch.stack(_xr)[:, None].to(DEV), torch.stack(_yr)[:, None].to(DEV)
_xr2, _yr2 = [], []
for c_, o_ in zip(_r.choice(K.starts, 32), _r.integers(0, K.CH, 32)):
    fr = (torch.from_numpy(np.asarray(K.om[int(c_) + int(o_):int(c_) + int(o_) + K.LEAD + 1:K.LEAD], dtype=np.float32)) - K.TM) / K.TS
    _xr2.append(fr[0]); _yr2.append((fr[1] - fr[0]) / K.YSC)
XR2, YR2 = torch.stack(_xr2)[:, None].to(DEV), torch.stack(_yr2)[:, None].to(DEV)

dot = lambda A, B: sum(float((a * b).sum()) for a, b in zip(A, B))
nrm = lambda A: math.sqrt(dot(A, A))
add = lambda A, B, s=1.0: [a + s * b for a, b in zip(A, B)]
scl = lambda A, s: [a * s for a in A]
flat = lambda A: torch.cat([a.reshape(-1) for a in A])
def unflat(x):
    out, i = [], 0
    for q in params: out.append(x[i:i + q.numel()].view_as(q)); i += q.numel()
    return out

NAMES_ = [n for n, _ in net.named_parameters()]
def Jv_exact(X, V):
    """exact Jacobian-vector product by forward-mode AD (math attention backend). The central difference with a step of 1e-3 x the
    weight norm, used before 2026-10-18, is 20 % off along the top eigenvector and underestimates the spectrum (194 vs 180 at the top)"""
    w = tuple(p.detach() for p in params)
    with sdpa_kernel(SDPBackend.MATH):
        return _jvp(lambda *ps: functional_call(net, dict(zip(NAMES_, ps)), (X,)), w, tuple(v.detach() for v in V))[1]

def gn(X):
    """G v = (2/N) J^T J v on batch X (no kernel stored): exact forward-mode J v, J^T by autograd on a retained graph"""
    f0 = net(X); N = f0.numel(); cnt = [0]
    def Gv(V):
        cnt[0] += 1; u = Jv_exact(X, V)
        g = torch.autograd.grad(f0, params, grad_outputs=u, retain_graph=True, allow_unused=True)
        return [(2 / N) * (torch.zeros_like(q) if gi is None else gi) for gi, q in zip(g, params)]
    return Gv, cnt

def grad(X, Y):
    l = F.mse_loss(net(X), Y); g = torch.autograd.grad(l, params, allow_unused=True)
    return [torch.zeros_like(q) if gi is None else gi.detach() for gi, q in zip(g, params)]

def pcg(Gv, mu, b, Pinv=None, x0=None, tols=(1e-1, 1e-2, 1e-3), maxit=CGMAX):
    """(G + mu) x = b; returns x, {tol: iterations to reach it}, final relative residual"""
    A = lambda v: add(Gv(v), v, mu); x = [torch.zeros_like(t) for t in b] if x0 is None else [t.clone() for t in x0]
    r = add(b, A(x), -1.0) if x0 is not None else [t.clone() for t in b]; bn = nrm(b); z = Pinv(r) if Pinv else r; p = [t.clone() for t in z]
    rz = dot(r, z); hit = {}; it = 0; rel = nrm(r) / bn
    for t in tols:
        if rel <= t: hit[t] = 0
    while it < maxit and len(hit) < len(tols):
        Ap = A(p); al = rz / dot(p, Ap); x = add(x, p, al); r = add(r, Ap, -al); it += 1; rel = nrm(r) / bn
        for t in tols:
            if t not in hit and rel <= t: hit[t] = it
        z = Pinv(r) if Pinv else r; rz2 = dot(r, z); p = add(z, p, rz2 / rz); rz = rz2
    return x, hit, rel, it

def probe_op(Fn, X):                                                    # u -> (2/N) J_X F(J_X^T u), all on batch X, exact products
    f0 = net(X); N = f0.numel()
    def Ad(u):
        g = torch.autograd.grad(f0, params, grad_outputs=u.view_as(f0), retain_graph=True, allow_unused=True)
        W = Fn([torch.zeros_like(q) if gi is None else gi for gi, q in zip(g, params)])
        return (2 / N) * Jv_exact(X, W).flatten()
    return Ad, N

def top_a(Fn, X, m=MA):
    Ad, N = probe_op(Fn, X); th, _ = K.lanczos(Ad, N, m); return [float(t) for t in th[:3]]

def lanczos_param(Hv, m, seed=0):
    """Lanczos in parameter space with full reorthogonalisation; returns Ritz values (descending), Ritz vectors (flat, columns), residuals"""
    n = sum(q.numel() for q in params); g_ = torch.Generator(device=DEV); g_.manual_seed(seed)
    Q = torch.zeros(m, n, device=DEV); al = torch.zeros(m, dtype=torch.float64); be = torch.zeros(m, dtype=torch.float64)
    q = torch.randn(n, device=DEV, generator=g_); Q[0] = q / q.norm(); mm = m; blast = 0.0
    for j in range(m):
        w = flat(Hv(unflat(Q[j]))); al[j] = float(w @ Q[j])
        w = w - Q[:j + 1].T @ (Q[:j + 1] @ w); w = w - Q[:j + 1].T @ (Q[:j + 1] @ w); b_ = float(w.norm())
        if j + 1 < m:
            if b_ < 1e-12: mm = j + 1; break
            be[j] = b_; Q[j + 1] = w / b_
        else: blast = b_
    T = torch.diag(al[:mm]) + torch.diag(be[:mm - 1], 1) + torch.diag(be[:mm - 1], -1); th, V = torch.linalg.eigh(T)
    th, V = th.flip(0), V.flip(1); U = Q[:mm].T @ V.float().to(DEV)
    res = (blast * V[-1].abs()).tolist() if mm == m else [0.0] * mm               # |beta_m e_m^T y| = ||H u - theta u||
    del Q; return th.tolist(), U, res

def slq_count(Hv, cuts, nv=NSLQ, m=MSLQ):
    n = sum(q.numel() for q in params); est = []
    for r_ in range(nv):
        g_ = torch.Generator(device=DEV); g_.manual_seed(100 + r_)
        q = (torch.randint(0, 2, (n,), device=DEV, generator=g_).float() * 2 - 1); q = q / q.norm(); Qb = [q]; al, be = [], []
        for j in range(m):
            w = flat(Hv(unflat(Qb[j]))); al.append(float(w @ Qb[j])); QQ = torch.stack(Qb); w = w - QQ.T @ (QQ @ w); w = w - QQ.T @ (QQ @ w)
            if j + 1 < m: b_ = float(w.norm()); be.append(b_); Qb.append(w / b_)
        T = torch.diag(torch.tensor(al, dtype=torch.float64)) + torch.diag(torch.tensor(be, dtype=torch.float64), 1) + torch.diag(torch.tensor(be, dtype=torch.float64), -1)
        th, V = torch.linalg.eigh(T); tau = V[0] ** 2; est.append([float(tau[th > c].sum()) * n for c in cuts]); del Qb
    E_ = np.array(est); return E_.mean(0).tolist(), (E_.std(0) / math.sqrt(nv)).tolist()

def Fpow(L, EL, kind, mu, pw):                                           # the Kronecker rule raised to a power (pw = 1: the step operator)
    def Fn(G):
        out = [None] * len(params)
        for li, (n_, m) in enumerate(K.MODS):
            iw = K.PIDX[id(m.weight)]; ib = K.PIDX[id(m.bias)] if m.bias is not None else None
            g = K.stack(m, G[iw], G[ib] if ib is not None else None); l = L[li]
            y = l['US'] @ ((l['US'].T @ g @ l['UA']) * (C / (l[kind] + mu)) ** pw) @ l['UA'].T
            if ib is not None: out[iw] = y[:, :-1].reshape(G[iw].shape); out[ib] = y[:, -1].contiguous()
            else: out[iw] = y.reshape(G[iw].shape)
        for i, d in EL.items(): out[i] = G[i] * (C / (d + mu)) ** pw
        return out
    return Fn

def main():
    kind_, step = CK.split(':')
    path = os.path.expandvars(f'$SCRATCH/swin_v4long/state/v4_s{K.SEED}/state_{step}.pt' if kind_ == 'v4' else f'$SCRATCH/swin_long24/state/L_{kind_}_s{K.SEED}/state_{step}.pt')
    net.load_state_dict(torch.load(path, weights_only=False, map_location='cpu')['net']); t00 = time.time()
    GR, cntR = gn(XR); lt, _, _ = lanczos_param(GR, 24 if not SMOKE else 8); ltop = lt[0]
    R = dict(ck=CK, seed=K.SEED, lambda_top_R=ltop, smoke=SMOKE, A={}, B={}, C={})
    log(f'== {CK} seed {K.SEED}: top eigenvalue of G_R {ltop:.4e}; c = {C}; deltas {DELTAS}')
    L, EL = K.curvature(XR); g = grad(XR, YR); gnorm = nrm(g)
    for delta in DELTAS:
        mu = delta * ltop; FK = {k: Fpow(L, EL, k, mu, 1.0) for k in ('kron', 'diag')}
        # ---------------- route A
        t0 = time.time(); A = {}
        for pre in ('none', 'kron', 'diag'):
            Pinv = None if pre == 'none' else (lambda r, f=FK[pre]: scl(f(r), 1 / C))
            c0 = cntR[0]; x, hit, rel, it = pcg(GR, mu, g, Pinv); A[pre] = dict(iters=hit, final_rel=rel, products=cntR[0] - c0)
            log(f'   delta {delta:.0e} route A, preconditioner {pre:4s}: CG iterations to rel. residual 1e-1/1e-2/1e-3: '
                f'{hit.get(1e-1, ">")}/{hit.get(1e-2, ">")}/{hit.get(1e-3, ">")} (cap {CGMAX}; final {rel:.1e})')
            if pre == 'kron': xk = x
        Pk = lambda r: scl(FK['kron'](r), 1 / C); solve_it = []
        def Fsolve(G):
            x, hit, rel, it = pcg(GR, mu, G, Pk, tols=(1e-3,)); solve_it.append(it); return scl(x, C)
        A['top_a_other'] = top_a(Fsolve, K.XP, m=max(6, MA // 2)); A['solve_iters_median'] = float(np.median(solve_it))
        log(f'   delta {delta:.0e} route A: exact-solve operator, true top a on another batch {A["top_a_other"][0]:.3f} (next {A["top_a_other"][1]:.3f}); '
            f'median CG iterations per solve {A["solve_iters_median"]:.0f} (ideal top a <= c on the batch the curvature came from)')
        # warm start after a step of the solved direction, scaled to stage error rho <= 0.1
        w0 = [q.detach().clone() for q in params]; d = scl(xk, -C); s = 1.0
        with torch.no_grad(): f0 = net(XR)
        def rho_of(s):                                                   # stage error of the step s d on batch R (exact J d)
            with torch.no_grad():
                for q, q0, di in zip(params, w0, d): q.copy_(q0 + s * di)
                f1 = net(XR)
                for q, q0 in zip(params, w0): q.copy_(q0)
            lin = s * Jv_exact(XR, d); return float((f1 - f0 - lin).norm() / (lin.norm() + 1e-30))
        rhos = []
        for _ in range(12):
            r_ = rho_of(s); rhos.append((s, r_))
            if r_ <= 0.1: break
            s *= 0.5
        with torch.no_grad():
            for q, q0, di in zip(params, w0, d): q.copy_(q0 + s * di)
        G1, c1 = gn(XR); g1 = grad(XR, YR); G2, c2 = gn(XR2); g2 = grad(XR2, YR2)
        L1, EL1 = K.curvature(XR); P1 = lambda r, f=Fpow(L1, EL1, 'kron', mu, 1.0): scl(f(r), 1 / C)
        ws = {}
        for tag, Gx, bx in (('same batch', G1, g1), ('new batch', G2, g2)):
            _, hc, _, _ = pcg(Gx, mu, bx, P1, tols=(1e-1, 1e-2)); _, hw, _, _ = pcg(Gx, mu, bx, P1, x0=xk, tols=(1e-1, 1e-2))
            ws[tag] = dict(cold=hc, warm=hw)
        with torch.no_grad():
            for q, q0 in zip(params, w0): q.copy_(q0)
        GR, cntR = gn(XR)                                                # the weights were moved and restored: rebuild the product's graph
        A['warm'] = dict(step_scale=s, rho_trace=rhos, **ws)
        log(f'   delta {delta:.0e} route A warm start (step x {s:.3g}, stage error {rhos[-1][1]:.3f}): iterations to 1e-1/1e-2, cold vs warm: '
            + '; '.join(f'{t}: {v["cold"].get(1e-1, ">")}/{v["cold"].get(1e-2, ">")} vs {v["warm"].get(1e-1, ">")}/{v["warm"].get(1e-2, ">")}' for t, v in ws.items())
            + f' ({time.time() - t0:.0f}s)')
        R['A'][delta] = A
        # ---------------- route B
        t0 = time.time(); th, U, res = lanczos_param(GR, MB); B = dict(ritz_top=th[:5], base={})
        for src, X in (('other', K.XP), ('same', XR)): B['base'][src] = top_a(FK['kron'], X)
        log(f'   delta {delta:.0e} route B: Kronecker alone, true top a: other {B["base"]["other"][0]:.3f}, same {B["base"]["same"][0]:.3f}')
        for k in KB:
            Uk = U[:, :k]; lam = torch.tensor(th[:k], device=DEV, dtype=torch.float32)
            def FB(G, Uk=Uk, lam=lam):
                gf = flat(G); cU = Uk.T @ gf; rest = unflat(gf - Uk @ cU); fr = flat(FK['kron'](rest)); fr = fr - Uk @ (Uk.T @ fr)
                return unflat(Uk @ (C / (lam + mu) * cU) + fr)
            r = {src: top_a(FB, X) for src, X in (('other', K.XP), ('same', XR))}
            B[k] = dict(top_a=r, ritz_k=th[k - 1], ritz_res_k=res[k - 1] / max(th[k - 1], 1e-30))
            log(f'   delta {delta:.0e} route B, exact top {k:3d} of G_R (k-th Ritz value {th[k - 1]:.3e}, rel. residual {B[k]["ritz_res_k"]:.2e}): '
                f'true top a other {r["other"][0]:.3f}, same {r["same"][0]:.3f}')
        del U; B['secs'] = time.time() - t0; R['B'][delta] = B
        # ---------------- route C
        t0 = time.time(); Fh = Fpow(L, EL, 'kron', mu, 0.5); H = lambda V: Fh(GR(Fh(V)))
        cnt, err = slq_count(H, [1.0, 2.0, 10.0]); th, V, res = lanczos_param(H, MC, seed=1)
        nfix = sum(1 for t in th if t > 1); Vf = V[:, :nfix]; tf = torch.tensor(th[:nfix], device=DEV, dtype=torch.float32)
        def FC(G, Vf=Vf, tf=tf):                                          # F^1/2 (I - V (1 - 1/theta) V^T) F^1/2
            z = flat(Fh(G)); z = z - Vf @ ((1 - 1 / tf) * (Vf.T @ z)); return Fh(unflat(z))
        r = {src: top_a(FC, X) for src, X in (('other', K.XP), ('same', XR))}
        R['C'][delta] = dict(count_above=dict(zip(['1', '2', '10'], cnt)), count_err=err, ritz_top=th[:5], fixed=nfix, top_a=r, secs=time.time() - t0)
        log(f'   delta {delta:.0e} route C: eigenvalues of F^1/2 G_R F^1/2 above 1 / 2 / 10: ' + ' / '.join(f'{x:.0f}+-{e:.0f}' for x, e in zip(cnt, err))
            + f' (top {th[0]:.1f}); corrected along the {nfix} Ritz directions above 1 (of {MC}): true top a other {r["other"][0]:.3f}, same {r["same"][0]:.3f} ({time.time() - t0:.0f}s)')
        json.dump(R, open(OUT, 'w'), default=str)
    R['secs'] = time.time() - t00; R['products_R'] = cntR[0]; json.dump(R, open(OUT, 'w'), default=str); log(f'wrote {OUT} ({R["secs"]:.0f}s)')


if __name__ == '__main__':
    main()
