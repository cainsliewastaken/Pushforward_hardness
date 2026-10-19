"""TEST (fork, 2026-10-18): the polynomial step of STABLE_PER_MODE_OPTIMIZER.md section 10, with the audit's safeguards (10.7), against
SOAP, from a stored checkpoint. Question: with every mode of the step's G inside its stability interval, is the next gradient predictable
from the linear model of the step just taken (the bulk-is-modelable hypothesis), and what does it cost?

Data: training pairs (x, y) from a buffer of NBUF chunks of the h5 file, one chunk replaced every 8 steps (as the harness); a fixed
validation set of NVAL pairs from other chunks; a fixed probe batch P (32 pairs).

OPT=poly, per step t:
  g = gradient on the step's batch (BS pairs); products G v = (2/N) J^T J v on its first NS pairs (exact forward-mode J v).
  filter (KG < 1): x_hat = x_hat^- + KG (g - x_hat^-); KG = 1: x_hat = g.
  Lambda: every REFRESH steps, Lanczos (ML steps, random start) on this step's G; Lambda = MARGIN x top Ritz value.
  step: Delta = -c q(G) x_hat by Chebyshev iteration on (G + mu) y = x_hat over [mu, Lambda + mu], D products, scaled by 1 / (1 + eps)
        (the nonnegative-residual polynomial of 10.2); mu = DELTA x Lambda.
  guard: u = G Delta (one product, also the filter prediction x_hat^- = x_hat + u). Inside the interval ||x_hat + u|| <= ||x_hat||;
        if it grows by more than GUARD_TOL, the step is rejected, Lambda doubled and the step recomputed (counted).
OPT=soap: SOAP with the checkpoint's optimizer state (lr 4.24e-3, b1 0.98, wd 0.01), plain training step; the same measurements, with
  x_hat^- = g + G Delta computed the same way (one product), so both optimizers are judged by the same linear one-step prediction.
Measured every step: training loss; the innovation ||g_t+1 - x_hat^-_t|| / ||g_t+1|| (prediction of the next batch's gradient from the
  last step's linear model) and its projection on 64 fixed directions (the top-32 Lanczos vectors of G_P at the start and 32 random
  ones; per direction: variance of g_j and of the innovation, so R^2 = 1 - var(innov_j) / var(g_j)); for poly: Lambda, mu, rejections.
Every LIN_EVERY steps: stage linearity on the product batch, ||g_S(w + Delta) - g_S(w) - G_S Delta|| / ||G_S Delta||, and the stage
  error rho = ||f(w + Delta) - f(w) - J Delta|| / ||J Delta||.  Every VAL_EVERY steps: validation loss.  Wall time and product counts.
Every SPEC_EVERY steps: the residual's spectral distribution on the probe batch P: Lanczos on K = (2/N) J_P J_P^T (output space, exact
  products) started from the residual r = f(P) - y_P, MS steps; Ritz values theta_j with weights ||r||^2 (V_0j)^2 (Gauss quadrature of
  r's spectral measure, continuous in lambda); logged as the residual energy at lambda >= each of a grid of values, and the energy-weighted
  mean r^T K r / r^T r.
PRECOND=soap (OPT=poly): the polynomial is applied to the preconditioned operator G_hat = P^1/2 G P^1/2, P = SOAP's preconditioner from the
  checkpoint (its eigenbasis Q and second moment v, frozen): P^1/2 g = Q_L [(Q_L^T g Q_R) (sqrt(v) + eps)^-1/2] Q_R^T per matrix, elementwise
  for the rest, eps = EPSREL x median sqrt(v); tensors without SOAP state get the median factor. Step Delta = -c P^1/2 q(G_hat) P^1/2 g;
  Lambda from Lanczos on G_hat; the guard in the preconditioned coordinates. Every mode of G_hat gets a(lambda_hat) as before; since the
  gradient noise follows lambda (slope 0.90-0.94), v ~ lambda and G_hat's spectrum is roughly lambda^1/2: the spread is compressed.
OPT=soap with COOL > 0: lr 4.24e-3 x max(0, 1 - t / COOL) (linear cooldown); MEAS=0 skips the per-step product and stage measurements.
  python polystep.py  (env SEED, CK, OPT, STEPS, C, D, DELTA, MARGIN, KG, REFRESH, ML, BS, NS, SPEC_EVERY, MS, COOL, MEAS, OUT)"""
import os, sys, math, json, time, copy
os.environ.setdefault('NCACHE', '2')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, '/global/u2/c/cainslie/Pushforward_hardness/optimizer/bench/third_party/soap')
import numpy as np, torch, torch.nn.functional as F
import repr_routes as RR
K = RR.K; E = os.environ.get; DEV = K.DEV; log = K.log; net = K.net; params = K.params
CK = E('CK', 'soap:24000'); OPT = E('OPT', 'poly'); STEPS = int(E('STEPS', 300)); C = float(E('C', 0.5)); D = int(E('D', 20))
PRECOND = E('PRECOND', ''); EPSREL = float(E('EPSREL', 1e-3)); DELTA = float(E('DELTA', 0.01)); MARGIN = float(E('MARGIN', 1.5)); KG = float(E('KG', 1.0)); REFRESH = int(E('REFRESH', 10)); ML = int(E('ML', 20))
BS = int(E('BS', 128)); NS = int(E('NS', 32)); NBUF = int(E('NBUF', 8)); NVAL = int(E('NVAL', 256)); GUARD_TOL = float(E('GUARD_TOL', 1e-3))
LIN_EVERY = int(E('LIN_EVERY', 10)); VAL_EVERY = int(E('VAL_EVERY', 25)); NTOP = int(E('NTOP', 32)); NRND = int(E('NRND', 32))
SPEC_EVERY = int(E('SPEC_EVERY', 25)); MS = int(E('MS', 40)); COOL = int(E('COOL', 0)); MEAS = int(E('MEAS', 1))
GRID = [100, 30, 10, 3, 1, 0.3, 0.1, 0.03, 0.01, 0.001]
OUT = os.path.expandvars(E('OUT', f'$SCRATCH/kx_tests/polystep_{OPT}_s{K.SEED}.json'))
torch.manual_seed(K.SEED)

# ---- data: a rotating buffer of chunks (pairs), a validation set and a probe batch from other chunks
_r = np.random.default_rng(8080 + K.SEED); _order = list(_r.permutation(K.starts))
def chunk(c0):
    fr = (torch.from_numpy(np.asarray(K.om[int(c0):int(c0) + K.CH + K.LEAD], dtype=np.float32)) - K.TM) / K.TS
    return fr[:-K.LEAD], (fr[K.LEAD:] - fr[:-K.LEAD]) / K.YSC
_vc = _order.pop(); _xv, _yv = chunk(_vc); _iv = _r.choice(K.CH, NVAL + 32, replace=False)
XV, YV = _xv[_iv[:NVAL]][:, None].to(DEV), _yv[_iv[:NVAL]][:, None].to(DEV); XP, YP = _xv[_iv[NVAL:]][:, None].to(DEV), _yv[_iv[NVAL:]][:, None].to(DEV)
BX = torch.empty(NBUF, K.CH, 256, 256); BY = torch.empty(NBUF, K.CH, 256, 256)
for k in range(NBUF): BX[k], BY[k] = chunk(_order.pop())
_slot = [0]; _ndraw = [0]; _gs = torch.Generator(); _gs.manual_seed(9090 + K.SEED)
def draw(m):
    _ndraw[0] += 1
    if _ndraw[0] % 8 == 0: BX[_slot[0]], BY[_slot[0]] = chunk(_order.pop()); _slot[0] = (_slot[0] + 1) % NBUF
    j = torch.randint(0, NBUF, (m,), generator=_gs); i = torch.randint(0, K.CH, (m,), generator=_gs)
    return BX[j, i][:, None].to(DEV), BY[j, i][:, None].to(DEV)

@torch.no_grad()
def val_loss(): return float(sum(F.mse_loss(net(XV[i:i + 64]), YV[i:i + 64]) for i in range(0, NVAL, 64)) / math.ceil(NVAL / 64))

def lanczos_top(Gv, m, seed):
    th, U, res = RR.lanczos_param(Gv, m, seed=seed); top = th[0]; del U; return top

def chebyshev(Gv, b, mu, Lam, d):                                    # y ~ (G + mu)^-1 b, residual T_d(l) / T_d(l(0)) on [mu, Lam + mu]
    al, be = mu, Lam + mu; th = (be + al) / 2; de = (be - al) / 2; s1 = th / de; rho = 1 / s1
    x = [torch.zeros_like(t) for t in b]; r = [t.clone() for t in b]; dd = RR.scl(r, 1 / th)
    for k in range(d):
        x = RR.add(x, dd)
        if k == d - 1: break
        Ad = RR.add(Gv(dd), dd, mu); r = RR.add(r, Ad, -1.0); rn = 1 / (2 * s1 - rho)
        dd = RR.add(RR.scl(dd, rn * rho), RR.scl(r, 2 * rn / de)); rho = rn
    eps = 1 / math.cosh(d * math.acosh(s1)); return RR.scl(x, 1 / (1 + eps)), eps    # (I - r) = (I - r_C) / (1 + eps)

kind_, step = CK.split(':')
S0 = torch.load(os.path.expandvars(f'$SCRATCH/swin_long24/state/L_{kind_}_s{K.SEED}/state_{step}.pt'), weights_only=False, map_location='cpu')
net.load_state_dict(S0['net'])
def make_phalf(state_of):                                           # P^1/2 from SOAP's checkpoint state, frozen
    ops = []
    for q in params:
        s_ = state_of(q); v = None if s_ is None else s_.get('exp_avg_sq')
        if v is None: ops.append(None); continue
        vh = v.float().to(DEV) / (1 - 0.95 ** max(int(s_.get('step', 1)), 1)); sq = vh.sqrt(); fac = (sq + EPSREL * float(sq.median()) + 1e-12) ** -0.5
        Q = s_.get('Q', []); two = q.dim() == 2 and len(Q) == 2 and len(Q[0]) and len(Q[1]) and tuple(vh.shape) == tuple(q.shape)
        if two: ops.append(('rot', Q[0].float().to(DEV), Q[1].float().to(DEV), fac))
        elif tuple(vh.shape) == tuple(q.shape) and not (len(Q) and any(len(x) for x in Q)): ops.append(('ew', fac))
        else: ops.append(None)
    med = float(torch.cat([o[-1].flatten() for o in ops if o is not None]).median())
    def Ph(V):
        out = []
        for v_, o in zip(V, ops):
            if o is None: out.append(v_ * med)
            elif o[0] == 'rot': out.append(o[1] @ ((o[1].T @ v_ @ o[2]) * o[3]) @ o[2].T)
            else: out.append(v_ * o[1])
        return out
    return Ph, sum(o is None for o in ops), med

Ph = None
if PRECOND == 'soap':
    from soap import SOAP as _SOAP
    _dec = [q for q in net.parameters() if q.dim() >= 2 and q is not net.pos_embed.weight]; _nod = [q for q in net.parameters() if q.dim() < 2]
    _o = _SOAP([dict(params=_dec, weight_decay=0.01), dict(params=[net.pos_embed.weight], weight_decay=0.01, max_precond_dim=1, merge_dims=False),
                dict(params=_nod, weight_decay=0.0)], lr=4.24e-3, betas=(0.98, 0.95), precondition_frequency=10, merge_dims=True)
    _o.load_state_dict(S0['opt']); Ph, _nn, _med = make_phalf(lambda q: _o.state.get(q)); del _o
    log(f'   preconditioner: SOAP checkpoint state, {_nn} tensors without state use the median factor {_med:.3e}')
if OPT == 'soap':
    from soap import SOAP
    dec = [q for q in net.parameters() if q.dim() >= 2 and q is not net.pos_embed.weight]; nod = [q for q in net.parameters() if q.dim() < 2]
    opt = SOAP([dict(params=dec, weight_decay=0.01), dict(params=[net.pos_embed.weight], weight_decay=0.01, max_precond_dim=1, merge_dims=False),
                dict(params=nod, weight_decay=0.0)], lr=4.24e-3, betas=(0.98, 0.95), precondition_frequency=10, merge_dims=True)
    opt.load_state_dict(S0['opt'])
    for g_ in opt.param_groups: g_['lr'] = 4.24e-3; g_['betas'] = (0.98, 0.95)
del S0

# ---- fixed directions for the per-direction predictability: top-NTOP Lanczos vectors of G_P at the start, and NRND random unit vectors
GvP, _ = RR.gn(XP); thP, UP, _ = RR.lanczos_param(GvP, max(NTOP + 8, 40), seed=1); n = UP.shape[0]
gR = torch.Generator(device=DEV); gR.manual_seed(31 + K.SEED); Rnd = torch.randn(n, NRND, device=DEV, generator=gR)
DIRS = torch.cat([UP[:, :NTOP], Rnd / Rnd.norm(dim=0, keepdim=True)], 1); LAMD = thP[:NTOP] + [RR.dot(RR.unflat(Rnd[:, j] / Rnd[:, j].norm()), GvP(RR.unflat(Rnd[:, j] / Rnd[:, j].norm()))) for j in range(NRND)]
del UP, GvP
log(f'== {OPT} {CK} seed {K.SEED}: {STEPS} steps' + (f', c {C}, degree {D}, mu {DELTA} x Lambda, margin {MARGIN}, filter gain {KG}, Lambda every {REFRESH} steps' if OPT == 'poly' else ', SOAP lr 4.24e-3 b1 0.98')
    + f'; batch {BS}, products on {NS}; probe-batch top eigenvalue {thP[0]:.2f}')

def spectrum():                                                     # the residual's spectral measure on the probe batch
    f0 = net(XP); N = f0.numel(); r = (f0 - YP).detach().flatten(); e2 = float(r @ r)
    def Kv(v):
        gq = torch.autograd.grad(f0, params, grad_outputs=v.view_as(f0), retain_graph=True, allow_unused=True)
        return (2 / N) * RR.Jv_exact(XP, [torch.zeros_like(q) if gi is None else gi for gi, q in zip(gq, params)]).flatten()
    Q = torch.zeros(MS, N, device=DEV); Q[0] = r / r.norm(); T = np.zeros((MS, MS)); mm = MS
    for j in range(MS):
        w = Kv(Q[j]); T[j, j] = float(w @ Q[j]); w = w - Q[:j + 1].T @ (Q[:j + 1] @ w); w = w - Q[:j + 1].T @ (Q[:j + 1] @ w)
        if j + 1 < MS:
            b_ = float(w.norm())
            if b_ < 1e-12: mm = j + 1; break
            T[j, j + 1] = T[j + 1, j] = b_; Q[j + 1] = w / b_
    th, V = np.linalg.eigh(T[:mm, :mm]); wts = e2 * V[0] ** 2; del Q, f0
    return dict(theta=th.tolist(), weight=wts.tolist(), energy=e2, mean_lambda=float(T[0, 0]),
                above=[float(wts[th >= x].sum() / e2) for x in GRID])

rec = dict(spec=[], loss=[], innov=[], gnorm=[], Lam=[], mu=[], rej=[], eps=[], lin=[], val=[], prods=[], wall=[], proj_g=[], proj_pred=[])
xhat = None; pred = None; Lam = None; nprod = [0]; t00 = time.time(); rejected = 0
rec['val'].append((0, val_loss())); log(f'   step 0: val {rec["val"][-1][1]:.5e}')
def log_spec(t):
    sp = spectrum(); rec['spec'].append((t, sp))
    log(f'   step {t}: residual energy {sp["energy"]:.4e}, energy-weighted lambda {sp["mean_lambda"]:.3f}; share at lambda >= ' + ', '.join(f'{x:g}: {a:.3f}' for x, a in zip(GRID, sp['above'])))
log_spec(0)
for t in range(STEPS):
    X, Y = draw(BS); g = RR.grad(X, Y); loss = float(F.mse_loss(net(X).detach(), Y))
    gf = RR.flat(g); pg = (gf @ DIRS)
    if pred is not None:                                             # innovation of the previous step's prediction on this new batch
        pf = RR.flat(pred); rec['innov'].append(float((gf - pf).norm() / gf.norm())); rec['proj_g'].append(pg.tolist()); rec['proj_pred'].append((pf @ DIRS).tolist())
    rec['loss'].append(loss); rec['gnorm'].append(float(gf.norm()))
    w0 = [q.detach().clone() for q in params]; XS, YS = X[:NS], Y[:NS]; lin_now = MEAS and t % LIN_EVERY == 0; cnt = [0]; Gv = None
    if OPT == 'poly':
        Gv, cnt = RR.gn(XS)
        if xhat is None or KG >= 1: xhat = g
        else: xhat = RR.add(pred, RR.add(g, pred, -1.0), KG)       # x_hat = x_hat^- + KG (g - x_hat^-)
        Gop = Gv if Ph is None else (lambda V, Gv=Gv: Ph(Gv(Ph(V))))   # the operator the polynomial sees
        b = xhat if Ph is None else Ph(xhat)
        if Lam is None or t % REFRESH == 0: Lam = MARGIN * lanczos_top(Gop, ML, seed=1000 + t)
        while True:
            mu = DELTA * Lam; y, eps = chebyshev(Gop, b, mu, Lam, D); yh = RR.scl(y, -C); dlt = yh if Ph is None else Ph(yh)
            u = Gv(dlt); pr = RR.add(xhat, u); prh = pr if Ph is None else Ph(pr)
            if RR.nrm(prh) <= (1 + GUARD_TOL) * RR.nrm(b): break
            rejected += 1; Lam *= 2.0; log(f'   step {t}: guard tripped (ratio {RR.nrm(prh) / RR.nrm(b):.3f}); Lambda -> {Lam:.1f}')
        rec['Lam'].append(Lam); rec['mu'].append(mu); rec['eps'].append(eps); rec['rej'].append(rejected); pred = pr
    else:                                                            # SOAP's step, then back to w for the products at w
        if COOL > 0:
            for g_ in opt.param_groups: g_['lr'] = 4.24e-3 * max(0.0, 1 - t / COOL)
        for q, gi in zip(params, g): q.grad = gi.clone()
        torch.nn.utils.clip_grad_norm_(params, 1.0); opt.step(); net.zero_grad(set_to_none=True)
        dlt = [q.detach() - q0 for q, q0 in zip(params, w0)]
        if MEAS:
            with torch.no_grad():
                for q, q0 in zip(params, w0): q.copy_(q0)
            Gv, cnt = RR.gn(XS); u = Gv(dlt); pred = RR.add(g, u)
    if lin_now:                                                      # at w: the stage's linear model on the product batch
        with torch.no_grad(): f0 = net(XS)
        gS0 = RR.grad(XS, YS); Jd = RR.Jv_exact(XS, dlt)
    with torch.no_grad():
        for q, q0, d_ in zip(params, w0, dlt): q.copy_(q0 + d_)       # take the step (Gv's graph is not used after this)
    del Gv
    if lin_now:                                                      # stage linearity and stage error at w + Delta
        with torch.no_grad(): f1 = net(XS)
        gS1 = RR.grad(XS, YS); lin = RR.nrm(RR.add(RR.add(gS1, gS0, -1.0), u, -1.0)) / max(RR.nrm(u), 1e-30)
        rho = float((f1 - f0 - Jd).norm() / Jd.norm()); rec['lin'].append((t, lin, rho)); del f0, f1, gS0, gS1, Jd
    del w0
    nprod[0] += cnt[0]; rec['prods'].append(nprod[0]); rec['wall'].append(time.time() - t00)
    if (t + 1) % SPEC_EVERY == 0 or t == STEPS - 1: log_spec(t + 1)
    if (t + 1) % VAL_EVERY == 0 or t == STEPS - 1:
        rec['val'].append((t + 1, val_loss()))
        log(f'   step {t + 1}: val {rec["val"][-1][1]:.5e} train {np.mean(rec["loss"][-VAL_EVERY:]):.5e} | innovation {np.mean(rec["innov"][-VAL_EVERY:]) if rec["innov"] else float("nan"):.3f}'
            + (f' | Lambda {Lam:.1f} mu {mu:.2f} rejected {rejected}' if OPT == 'poly' else '') + (f' | linearity {rec["lin"][-1][1]:.3f} rho {rec["lin"][-1][2]:.3f}' if rec['lin'] else '')
            + f' | products {nprod[0]} | {time.time() - t00:.0f}s')
# per-direction predictability over the run
Pg = np.array(rec['proj_g']); Pp = np.array(rec['proj_pred']); r2 = (1 - (Pg - Pp).var(0) / np.maximum(Pg.var(0), 1e-30)).tolist() if len(Pg) > 2 else []
rec['dirs'] = [dict(kind='top' if j < NTOP else 'random', lam=float(LAMD[j]), r2=r2[j] if r2 else None, lag1=float(np.corrcoef(Pg[1:, j], Pg[:-1, j])[0, 1]) if len(Pg) > 3 else None)
               for j in range(DIRS.shape[1])]
for kind in ('top', 'random'):
    v = [d_ for d_ in rec['dirs'] if d_['kind'] == kind and d_['r2'] is not None and d_['lag1'] is not None]
    if v:
        log(f'   per-direction, {kind}: R^2 of the one-step prediction median {np.median([d_["r2"] for d_ in v]):.3f} (range {min(d_["r2"] for d_ in v):.3f} to {max(d_["r2"] for d_ in v):.3f}); '
            f'lag-1 correlation of g_j median {np.median([d_["lag1"] for d_ in v]):+.3f}')
rec.update(precond=PRECOND, epsrel=EPSREL, cool=COOL, grid=GRID, opt=OPT, ck=CK, seed=K.SEED, steps=STEPS, c=C, degree=D, delta=DELTA, margin=MARGIN, kg=KG, refresh=REFRESH, bs=BS, ns=NS, probe_top=thP[0], secs=time.time() - t00)
del rec['proj_g'], rec['proj_pred']
json.dump(rec, open(OUT, 'w'), default=float); log(f'wrote {OUT} ({time.time() - t00:.0f}s)')
