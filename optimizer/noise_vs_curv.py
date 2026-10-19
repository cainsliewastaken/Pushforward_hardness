"""ANALYSIS (2026-10-18): check of the assumption in STABLE_PER_MODE_OPTIMIZER.md 10.5: is the minibatch gradient-noise variance along
a direction u proportional to its Gauss-Newton curvature u^T G u? Stored checkpoints only; nothing is trained.

Directions: the Ritz vectors of G on a 32-pair batch (MLZ exact-product Lanczos steps; they spread from the top of the spectrum down,
the lower ones unconverged) plus NRAND random unit directions (the bulk of the spectrum). For each direction u:
  lambda_u = u^T G u on a separate batch of NG pairs (exact forward-mode products; the population curvature along u, estimated);
  var_u    = the variance across NB independent batches of b pairs of the batch-gradient coordinate u . g_b, times b (per-sample noise);
  mean_u   = the mean of u . g_b over those batches.
If noise ~ G, var_u / lambda_u is the same for every u (log-log slope 1). Reported: the slope of log var_u on log lambda_u, the spread of
the ratio, and the ratio by direction class.
  python noise_vs_curv.py  (env SEED, CK soap:24000 | v4:24000, MLZ, NRAND, NB, B, NG)"""
import os, sys, math, json, time
os.environ.setdefault('SMOKE', '1')                                  # repr_routes' own run settings are not used here
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, torch, torch.nn.functional as F
import repr_routes as R
import kfac_topa as K
E = os.environ.get; DEV = K.DEV; net = R.net; params = R.params; log = K.log
CK = E('CK', 'soap:24000'); MLZ = int(E('MLZ', 40)); NRAND = int(E('NRAND', 20)); NB = int(E('NB', 64)); B = int(E('B', 8)); NG = int(E('NG', 64))
OUT = os.path.expandvars(E('OUT', f'$SCRATCH/kx_tests/noise_vs_curv_{CK.replace(":", "")}_s{K.SEED}.json'))
rng = np.random.default_rng(777 + K.SEED)

def pairs(m):
    xs, ys = [], []
    for c_, o_ in zip(rng.choice(K.starts, m), rng.integers(0, K.CH, m)):
        fr = (torch.from_numpy(np.asarray(K.om[int(c_) + int(o_):int(c_) + int(o_) + K.LEAD + 1:K.LEAD], dtype=np.float32)) - K.TM) / K.TS
        xs.append(fr[0]); ys.append((fr[1] - fr[0]) / K.YSC)
    return torch.stack(xs)[:, None].to(DEV), torch.stack(ys)[:, None].to(DEV)

def main():
    kind_, step = CK.split(':')
    path = os.path.expandvars(f'$SCRATCH/swin_v4long/state/v4_s{K.SEED}/state_{step}.pt' if kind_ == 'v4' else f'$SCRATCH/swin_long24/state/L_{kind_}_s{K.SEED}/state_{step}.pt')
    net.load_state_dict(torch.load(path, weights_only=False, map_location='cpu')['net']); t0 = time.time()
    n = sum(q.numel() for q in params)
    G32, _ = R.gn(R.XR); th, U, res = R.lanczos_param(G32, MLZ)            # Ritz vectors of G on the 32-pair batch
    g_ = torch.Generator(device=DEV); g_.manual_seed(31)
    Ur = torch.randn(n, NRAND, device=DEV, generator=g_); Ur = Ur / Ur.norm(dim=0, keepdim=True)
    D = torch.cat([U, Ur], 1); cls = ['ritz'] * U.shape[1] + ['random'] * NRAND; del U
    XG, YG = pairs(NG); GG, _ = R.gn(XG)                                  # curvature along each direction on a separate batch
    lam = []
    for j in range(D.shape[1]):
        u = R.unflat(D[:, j]); lam.append(float(D[:, j] @ R.flat(GG(u))))
    del GG
    coords = []                                                         # batch-gradient coordinates on NB batches of B pairs
    for b_ in range(NB):
        x, y = pairs(B); g = R.flat(R.grad(x, y)); coords.append((D.T @ g).cpu())
    C = torch.stack(coords).double(); var = (C.var(0) * B).numpy(); mean = C.mean(0).numpy(); lam = np.array(lam)
    ok = lam > 0; lv, ll = np.log(var[ok]), np.log(lam[ok]); slope, icpt = np.polyfit(ll, lv, 1); rat = var[ok] / lam[ok]
    cl = np.array(cls)[ok]
    out = dict(ck=CK, seed=K.SEED, n_dirs=int(D.shape[1]), NB=NB, B=B, NG=NG, ritz_values_32=th[:10], lam=lam.tolist(), var=var.tolist(),
               mean=mean.tolist(), cls=cls, slope=float(slope), corr=float(np.corrcoef(ll, lv)[0, 1]),
               ratio_quantiles=[float(x) for x in np.quantile(rat, [0.05, 0.25, 0.5, 0.75, 0.95])],
               ratio_by_class={c: [float(x) for x in np.quantile(rat[cl == c], [0.1, 0.5, 0.9])] for c in set(cl)}, secs=time.time() - t0)
    json.dump(out, open(OUT, 'w'))
    log(f'== {CK} seed {K.SEED}: {D.shape[1]} directions ({MLZ} Ritz vectors of G on 32 pairs, {NRAND} random); lambda_u on {NG} pairs; '
        f'noise from {NB} batches of {B} ({time.time() - t0:.0f}s)')
    log(f'   lambda_u range {lam[ok].min():.3e} .. {lam[ok].max():.3e} ({ok.sum()} positive); per-sample noise variance range {var.min():.3e} .. {var.max():.3e}')
    log(f'   log var on log lambda: slope {slope:.3f} (1 = noise proportional to G), correlation {out["corr"]:.3f}')
    log(f'   ratio var / lambda, quantiles 5/25/50/75/95 %: ' + ' '.join(f'{x:.3e}' for x in out['ratio_quantiles']))
    for c, q in out['ratio_by_class'].items(): log(f'   {c:6s} directions: ratio 10/50/90 %: ' + ' '.join(f'{x:.3e}' for x in q))
    o_ = np.argsort(-lam)
    log('   per direction (largest lambda first; class, lambda_u, var_u, ratio, mean^2 / var): ' + '; '.join(
        f'{cls[i][0]} {lam[i]:.2e} {var[i]:.2e} {var[i] / max(lam[i], 1e-30):.2e} {mean[i] ** 2 / max(var[i] / B, 1e-30):.2f}' for i in o_[:8]) + ' ... ' + '; '.join(
        f'{cls[i][0]} {lam[i]:.2e} {var[i]:.2e} {var[i] / max(lam[i], 1e-30):.2e}' for i in o_[-6:]))
    log(f'wrote {OUT}')


if __name__ == '__main__':
    main()
