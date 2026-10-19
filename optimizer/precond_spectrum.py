"""ANALYSIS (2026-10-18): first check of STABLE_PER_MODE_OPTIMIZER.md section 13. Does a diagonal preconditioner in the fixed parameter
coordinates pull the residual's energy out of the rough end, where the isotropic polynomial step cannot reach it? Stored checkpoint only;
nothing is trained; exact forward-mode products (repr_routes.Jv_exact).

On the 32-pair batch R of repr_routes.py:
  d = diag(G), G = (2/N) J^T J, estimated as (2/N) mean_u (J^T u)^2 over NU Gaussian output probes (one backward each);
  candidates P = I, P = (d + floor)^-1/2 (the steady-state diagonal EKF, ~ Adam's 1/sqrt(v) when noise ~ G), P = (d + floor)^-1 (Jacobi),
  floor = FLOOR x median(d) so that parameters the batch barely sees do not get an unbounded P;
  for each P: Lambda_P = top eigenvalue of G_P = P^1/2 G P^1/2 (Lanczos in parameter space), and the residual's spectral measure in
  K_P = (2/N) J P J^T (Lanczos in output space started from the residual r: weight tau_i ||r||^2 at Ritz value theta_i).
Reported: Lambda_P; the share of the residual's energy below mu = delta x Lambda_P for delta = 1e-2, 1e-3, 1e-4; the delta below which only
10 % / 50 % of the energy lies, and the polynomial degree d ~ 2 sqrt(1 / delta) that would reach it.
  python precond_spectrum.py  (env SEED, CK soap:24000 | v4:24000, NU, MP, MK, FLOOR)"""
import os, sys, math, json, time
os.environ.setdefault('SMOKE', '1')                                  # repr_routes' own run settings are not used
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, torch, torch.nn.functional as F
import repr_routes as R
import kfac_topa as K
E = os.environ.get; DEV = K.DEV; net = R.net; params = R.params; log = K.log
CK = E('CK', 'soap:24000'); NU = int(E('NU', 64)); MP = int(E('MP', 60)); MK = int(E('MK', 80)); FLOOR = float(E('FLOOR', 1e-3))
OUT = os.path.expandvars(E('OUT', f'$SCRATCH/kx_tests/precond_spectrum_{CK.replace(":", "")}_s{K.SEED}.json'))
X, Y = R.XR, R.YR


def main():
    kind_, step = CK.split(':')
    path = os.path.expandvars(f'$SCRATCH/swin_v4long/state/v4_s{K.SEED}/state_{step}.pt' if kind_ == 'v4' else f'$SCRATCH/swin_long24/state/L_{kind_}_s{K.SEED}/state_{step}.pt')
    net.load_state_dict(torch.load(path, weights_only=False, map_location='cpu')['net']); t0 = time.time()
    f0 = net(X); N = f0.numel(); r = (f0 - Y).detach().flatten()
    def JT(u):
        g = torch.autograd.grad(f0, params, grad_outputs=u.view_as(f0), retain_graph=True, allow_unused=True)
        return [torch.zeros_like(q) if gi is None else gi for gi, q in zip(g, params)]
    gen = torch.Generator(device=DEV); gen.manual_seed(808)
    d = [torch.zeros_like(q) for q in params]                         # diag(G) by output probes
    for _ in range(NU):
        u = torch.randn(N, device=DEV, generator=gen); g = JT(u); d = [a + x * x for a, x in zip(d, g)]
    d = [(2 / N) * a / NU for a in d]; dflat = R.flat(d); med = float(dflat.median()); fl = FLOOR * med
    cands = {'identity': [torch.ones_like(a) for a in d], 'diag^-1/2 (steady-state EKF)': [(a + fl) ** -0.5 for a in d],
             'diag^-1 (Jacobi)': [(a + fl) ** -1.0 for a in d]}
    res = dict(ck=CK, seed=K.SEED, N=N, residual_energy=float(r @ r), diag_median=med, floor=fl, cands={})
    qs = torch.quantile(dflat[torch.randperm(dflat.numel(), device=DEV)[:1_000_000]], torch.tensor([0.01, 0.99], device=DEV))
    log(f'== {CK} seed {K.SEED}: batch of 32, N = {N}; diag(G) from {NU} probes: median {med:.3e}, 1 % {float(qs[0]):.3e}, 99 % {float(qs[1]):.3e}; floor {fl:.3e}')
    for name, P in cands.items():
        Ph = [p.sqrt() for p in P]
        def GPv(V):                                                    # P^1/2 G P^1/2 v
            W = [ph * v for ph, v in zip(Ph, V)]; u = R.Jv_exact(X, W).flatten(); g = JT(u)
            return [(2 / N) * ph * x for ph, x in zip(Ph, g)]
        th, _, _ = R.lanczos_param(GPv, MP); LamP = th[0]
        def KPu(u):                                                    # (2/N) J P J^T u in output space
            g = JT(u); W = [p * x for p, x in zip(P, g)]; return (2 / N) * R.Jv_exact(X, W).flatten()
        q = r / r.norm(); Qb = [q]; al, be = [], []                   # Lanczos from the residual: its spectral measure in K_P
        for j in range(MK):
            w = KPu(Qb[j]); al.append(float(w @ Qb[j])); QQ = torch.stack(Qb); w = w - QQ.T @ (QQ @ w); w = w - QQ.T @ (QQ @ w)
            if j + 1 < MK: b_ = float(w.norm()); be.append(b_); Qb.append(w / b_)
        del Qb
        T = torch.diag(torch.tensor(al, dtype=torch.float64)) + torch.diag(torch.tensor(be, dtype=torch.float64), 1) + torch.diag(torch.tensor(be, dtype=torch.float64), -1)
        ev, V = torch.linalg.eigh(T); tau = (V[0] ** 2).numpy(); ev = ev.numpy(); top = max(float(ev.max()), LamP)
        below = {dl: float(tau[ev < dl * top].sum()) for dl in (1e-2, 1e-3, 1e-4, 1e-5)}
        o_ = np.argsort(ev); cum = np.cumsum(tau[o_]); rel = ev[o_] / top
        d10 = float(rel[np.searchsorted(cum, 0.10)]); d50 = float(rel[np.searchsorted(cum, 0.50)])
        ewl = float((tau * ev).sum()) / top
        res['cands'][name] = dict(Lambda_P=LamP, top_ritz_K=float(ev.max()), share_below=below, delta10=d10, delta50=d50, energy_weighted_rel=ewl,
                                  degree_for_90pct=2 * math.sqrt(1 / max(d10, 1e-12)), degree_for_50pct=2 * math.sqrt(1 / max(d50, 1e-12)))
        c = res['cands'][name]
        log(f'   P = {name:30s}: Lambda_P {LamP:.3e}; residual energy below mu = 1e-2 / 1e-3 / 1e-4 / 1e-5 x top: ' + ' / '.join(f'{below[k]:.2f}' for k in (1e-2, 1e-3, 1e-4, 1e-5))
            + f'; 10 % of the energy lies below {d10:.1e} x top (degree ~ {c["degree_for_90pct"]:.0f} to reach 90 %), 50 % below {d50:.1e} x top (degree ~ {c["degree_for_50pct"]:.0f}); '
            f'energy-weighted eigenvalue / top {ewl:.2e}')
    res['secs'] = time.time() - t0; json.dump(res, open(OUT, 'w')); log(f'wrote {OUT} ({res["secs"]:.0f}s)')


if __name__ == '__main__':
    main()
