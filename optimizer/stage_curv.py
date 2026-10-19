"""ANALYSIS (fork, 2026-10-18): does the kernel's change over one step limit the polynomial step toward the rough end? Stored checkpoint,
nothing trained, exact products. Per batch (NB batches of BS pairs; G and the step on the first NS pairs, as polystep.py) and per
mu = delta x Lambda (Lambda = 1.5 x the top eigenvalue, Lanczos), with degree d = ceil(2 sqrt(Lambda / mu)) (10 % accuracy, section 10.7):
the step Delta = -c q(G) g (nonnegative-residual Chebyshev), then, on the step's batch, for the step scaled by s in SCALES:
  rho      = ||f(w + s Delta) - f(w) - s J Delta|| / ||s J Delta||      (the stage error, measured)
  rho2     = ||(s^2/2) f''[Delta, Delta]|| / ||s J Delta||               (its second-order prediction; f'' by nested forward mode)
  rho_res  = ||f(w + s Delta) - f(w) - s J Delta - (s^2/2) f''|| / ||s J Delta||   (what the second-order term leaves)
  dL, dL1, dL2: loss change measured, first- and second-order predicted.
  python stage_curv.py  (env SEED, CK, NB, BS, NS, C, DELTAS, SCALES)"""
import os, sys, math, json, time
os.environ.setdefault('NCACHE', '2')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, torch, torch.nn.functional as F
from torch.func import jvp, functional_call
from torch.nn.attention import sdpa_kernel, SDPBackend
import repr_routes as RR
K = RR.K; E = os.environ.get; DEV = K.DEV; log = K.log; net = K.net; params = K.params; NAMES = [n for n, _ in net.named_parameters()]
CK = E('CK', 'soap:24000'); NB = int(E('NB', 3)); NS = int(E('NS', 32)); C = float(E('C', 0.5))
DELTAS = [float(x) for x in E('DELTAS', '1e-2,3e-3,1e-3').split(',')]; SCALES = [float(x) for x in E('SCALES', '1,2,4').split(',')]
OUT = os.path.expandvars(E('OUT', f'$SCRATCH/kx_tests/stage_curv_{CK.replace(":", "")}_s{K.SEED}.json'))
_r = np.random.default_rng(4040 + K.SEED)
def pairs(m):
    xs, ys = [], []
    for c_, o_ in zip(_r.choice(K.starts, m), _r.integers(0, K.CH, m)):
        fr = (torch.from_numpy(np.asarray(K.om[int(c_) + int(o_):int(c_) + int(o_) + K.LEAD + 1:K.LEAD], dtype=np.float32)) - K.TM) / K.TS
        xs.append(fr[0]); ys.append((fr[1] - fr[0]) / K.YSC)
    return torch.stack(xs)[:, None].to(DEV), torch.stack(ys)[:, None].to(DEV)

def chebyshev(Gv, b, mu, Lam, d):                                    # as polystep.py
    al, be = mu, Lam + mu; th = (be + al) / 2; de = (be - al) / 2; s1 = th / de; rho = 1 / s1
    x = [torch.zeros_like(t) for t in b]; r = [t.clone() for t in b]; dd = RR.scl(r, 1 / th)
    for k in range(d):
        x = RR.add(x, dd)
        if k == d - 1: break
        Ad = RR.add(Gv(dd), dd, mu); r = RR.add(r, Ad, -1.0); rn = 1 / (2 * s1 - rho)
        dd = RR.add(RR.scl(dd, rn * rho), RR.scl(r, 2 * rn / de)); rho = rn
    eps = 1 / math.cosh(d * math.acosh(s1)); return RR.scl(x, 1 / (1 + eps))

def f_of(X):
    return lambda *ps: functional_call(net, dict(zip(NAMES, ps)), (X,))
def second(X, D):                                                    # J D and f''[D, D] by nested forward mode
    w = tuple(p.detach() for p in params); D = tuple(d.detach() for d in D); fX = f_of(X)
    with sdpa_kernel(SDPBackend.MATH):
        (jd, hdd) = jvp(lambda *ps: jvp(fX, ps, D)[1], w, D)
    return jd, hdd

kind_, step = CK.split(':')
net.load_state_dict(torch.load(os.path.expandvars(f'$SCRATCH/swin_long24/state/L_{kind_}_s{K.SEED}/state_{step}.pt'), weights_only=False, map_location='cpu')['net'])
w0 = [p.detach().clone() for p in params]; R = []; t0 = time.time()
for b in range(NB):
    X, Y = pairs(NS); Gv, cnt = RR.gn(X); g = RR.grad(X, Y); th, U, _ = RR.lanczos_param(Gv, 20, seed=b); del U; Lam = 1.5 * th[0]
    with torch.no_grad(): f0 = net(X); L0 = float(F.mse_loss(f0, Y))
    steps = {}
    for delta in DELTAS:                                             # every step first: the weights are perturbed only afterwards
        mu = delta * Lam; d = math.ceil(2 * math.sqrt(Lam / mu)); steps[delta] = (mu, d, RR.scl(chebyshev(Gv, g, mu, Lam, d), -C))
    del Gv
    for delta in DELTAS:
        mu, d, Dl = steps[delta]
        jd, hdd = second(X, Dl); r0 = (f0 - Y)
        for s in SCALES:
            with torch.no_grad():
                for p, q0, dd in zip(params, w0, Dl): p.copy_(q0 + s * dd)
                f1 = net(X); L1 = float(F.mse_loss(f1, Y))
                for p, q0 in zip(params, w0): p.copy_(q0)
            lin = s * jd; quad = 0.5 * s * s * hdd; n_ = float(lin.norm())
            rho = float((f1 - f0 - lin).norm()) / n_; rho2 = float(quad.norm()) / n_; rres = float((f1 - f0 - lin - quad).norm()) / n_
            M = f0.numel(); dL1 = float(2 * (r0 * lin).sum() / M + (lin * lin).sum() / M); dL2 = dL1 + float((2 * (r0 + lin) * quad).sum() / M + (quad * quad).sum() / M)
            row = dict(batch=b, delta=delta, mu=mu, d=d, Lam=Lam, scale=s, step_norm=s * RR.nrm(Dl), rho=rho, rho2=rho2, rho_res=rres, dL=L1 - L0, dL_lin=dL1, dL_quad=dL2, L0=L0)
            R.append(row)
            log(f'   batch {b} mu {delta:.0e} x Lambda (d {d}) step x{s:g}: |step| {row["step_norm"]:.3e} | stage error {rho:.4f}, 2nd-order prediction {rho2:.4f}, left after it {rres:.4f} | '
                f'loss change {L1 - L0:+.3e} (linear {dL1:+.3e}, 2nd order {dL2:+.3e}) of {L0:.3e}')
        del Dl, jd, hdd
    del steps
json.dump(R, open(OUT, 'w')); log(f'wrote {OUT} ({time.time() - t0:.0f}s)')
