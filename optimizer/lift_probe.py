"""ANALYSIS (2026-10-19; paper/notes/LIFT_STEP.md section 5): the lift probe. Stored checkpoint only; the trial steps below are undone.

Does the network's second derivative, contracted with the held direction e (the Krylov-slow part of the residual, THEORY 20(viii)),
have a direction w along which one step lifts the kernel on e by far more than a gradient step does, and does that lift transfer?
Objects as named in THEORY.md section 25. Exact products, fp32 (TF32 off): forward-mode J v (repr_routes.Jv_exact), J^T by autograd,
the residual Hessian M_e v by reverse-over-reverse on the scalar <e, f(theta)>, f''[u, v] by forward-over-forward.

Batches (targets included, own RNG): B = NB probe pairs (everything is chosen on B), I = NI independent pairs (transfer), H = NH pairs
(held-out loss). Readouts (numbered as in the note's table):
  0  spectral measure of B's residual in K = (2/N) J J^T (Lanczos from r, MS steps): top Ritz value, share of the energy below
     1e-2 / 1e-3 / 1e-5 x top; the slow part E_gamma at each gamma in GAM (x top): its share of ||r||^2 and the leverage of e;
  1  lift efficiency: ||M_e w||^2 against ||M_e u||^2 for u = the gradient direction, a random direction and the top eigenvector of G;
     w = the eigenvector of M_e of largest |eigenvalue| (Lanczos, ML steps); the extreme Ritz values of both signs; w^T G w;
  2  leverage of e on B and of e' (I's own slow part) on I before and after the lift step t w (t from 5), against the prediction
     (2/N) ||J^T e + t M_e w||^2;
  3  transverse fraction tau of the lift: Q e = (2/N) t^2 f''[w, M_e w], a = <e, Q e>, tau = ||Q e - a e|| / a (and the consistency
     check <e, f''[w, M_e w]> = ||M_e w||^2);
  4  top eigenvalue of G on B before / after the lift (power iteration, NPI steps, warm-started);
  5  along w: the lift quartic's coefficients and first minimiser, the linear and second-order Taylor radii t_1, t_2 for both signs
     (scan of forwards on B over TS points), and the loss on B and on H along the scan; t = sign x min(|t*|, t_2);
  6  spectral measure of B's residual after the lift (SPEC=1; another MS products);
  7  held-out loss after: the lift alone; the lift then a GN step along p = M_e w / ||M_e w|| (one-dimensional ridge, stage error
     <= RHO by halving); the GN step along p without the lift; an exact line search along -g without the lift; the lift then -g.
w is projected against the gradient direction (PROJG=1) so that the quartic's first-order term vanishes and its minimiser measures the
second order; with DEFL=1 the lift direction is the top eigenvector of P M_e P, P = I - U U^T with U the stored converged top modes of
G (basis_repro set A, theta >= 1), so that the step has little first-order output response (the undeflated direction is reported as a
reference row: the smoke found w^T G w ~ 10 for it, far from J's null space); readout 3 compares the lift step's transverse fraction
with that of a step along the gradient (GD's own increments were 5x transverse at n = 200, THEORY 23.3), not with an absolute bound.
  python lift_probe.py  (env SEED, CK, NB, NI, NH, MS, ML, GAM, NPI, CS, TS, TMAX, RHO, SPEC, PROJG, DEFL, BASIS, PSMOKE, OUT)"""
import os, sys, math, json, time
os.environ.setdefault('NCACHE', '2'); os.environ.setdefault('SMOKE', '1')     # repr_routes' own run sizes are not used
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, torch, torch.nn.functional as F
from torch.func import functional_call, jvp
from torch.nn.attention import sdpa_kernel, SDPBackend
import repr_routes as RR
K = RR.K; E = os.environ.get; DEV = K.DEV; log = K.log; net = K.net; params = K.params; NAMES = K.NAMES
torch.backends.cuda.matmul.allow_tf32 = False; torch.backends.cudnn.allow_tf32 = False
PROBE_SMOKE = int(E('PSMOKE', 0))
CK = E('CK', 'soap:24000'); NB = int(E('NB', 32)); NI = int(E('NI', 32)); NH = int(E('NH', 128)); MS = int(E('MS', 48)); ML = int(E('ML', 30))
GAM = [float(x) for x in E('GAM', '1e-3,1e-2').split(',')]; NPI = int(E('NPI', 15)); CS = int(E('CS', 16)); CSM = int(E('CSM', 4)); TS = int(E('TS', 14))
TMAX = float(E('TMAX', 30)); RHO = float(E('RHO', 0.1)); SPEC = int(E('SPEC', 1)); PROJG = int(E('PROJG', 1)); DEFL = int(E('DEFL', 1))
BASIS = os.path.expandvars(E('BASIS', f'$SCRATCH/basis_repro/basis_s{K.SEED}_nc256_A_grad.pt'))
if PROBE_SMOKE: NB, NI, NH, MS, ML, NPI, CS, TS = 4, 4, 8, 6, 6, 4, 4, 6
OUT = os.path.expandvars(E('OUT', f'$SCRATCH/kx_tests/lift_probe_{CK.replace(":", "")}_s{K.SEED}{"_smoke" if PROBE_SMOKE else ""}.json'))
n = sum(q.numel() for q in params); flat = RR.flat; unflat = RR.unflat

def pairs(m, key):                                                   # deterministic pairs with targets, as frontier_probe.py
    _r = np.random.default_rng([7373, K.SEED, key, m]); xs, ys = [], []
    for c_, o_ in zip(_r.choice(K.starts, m), _r.integers(0, K.CH, m)):
        fr = (torch.from_numpy(np.asarray(K.om[int(c_) + int(o_):int(c_) + int(o_) + K.LEAD + 1:K.LEAD], dtype=np.float32)) - K.TM) / K.TS
        xs.append(fr[0]); ys.append((fr[1] - fr[0]) / K.YSC)
    return torch.stack(xs)[:, None], torch.stack(ys)[:, None]

def fwd(X):
    with torch.no_grad(): return torch.cat([net(X[c0:c0 + CS].to(DEV)).flatten() for c0 in range(0, len(X), CS)])
def loss_on(X, Y):
    with torch.no_grad(): return float(sum(F.mse_loss(net(X[c0:c0 + CS].to(DEV)), Y[c0:c0 + CS].to(DEV)) * len(X[c0:c0 + CS]) for c0 in range(0, len(X), CS)) / len(X))
def grad_on(X, Y):
    out = torch.zeros(n, device=DEV)
    for c0 in range(0, len(X), CS):
        Xc, Yc = X[c0:c0 + CS].to(DEV), Y[c0:c0 + CS].to(DEV); l = F.mse_loss(net(Xc), Yc) * (len(Xc) / len(X))
        g = torch.autograd.grad(l, params, allow_unused=True); out += flat([torch.zeros_like(q) if g_ is None else g_ for g_, q in zip(g, params)])
    return out
def JT(X, u):                                                        # J^T u, flat; u a flat output vector in fwd(X)'s order
    out = torch.zeros(n, device=DEV); i = 0
    for c0 in range(0, len(X), CS):
        Xc = X[c0:c0 + CS].to(DEV); f = net(Xc); k = f.numel()
        g = torch.autograd.grad(f, params, grad_outputs=u[i:i + k].view_as(f), allow_unused=True); i += k
        out += flat([torch.zeros_like(q) if g_ is None else g_ for g_, q in zip(g, params)])
    return out
def Jv(X, v): V = unflat(v); return torch.cat([RR.Jv_exact(X[c0:c0 + CS].to(DEV), V).detach().flatten() for c0 in range(0, len(X), CS)])
def Mv(X, e, v):                                                     # residual Hessian product: grad_theta <grad_theta <e, f>, v>
    V = unflat(v); out = torch.zeros(n, device=DEV); i = 0
    for c0 in range(0, len(X), CSM):                                 # double backward: smaller chunks (the login GPU is shared)
        Xc = X[c0:c0 + CSM].to(DEV)
        with torch.enable_grad(), sdpa_kernel(SDPBackend.MATH):
            f = net(Xc); k = f.numel(); h = (f.flatten() * e[i:i + k]).sum(); i += k
            gh = torch.autograd.grad(h, params, create_graph=True, allow_unused=True)
            dot = sum((x * y).sum() for x, y in zip(gh, V) if x is not None)
            hv = torch.autograd.grad(dot, params, allow_unused=True)
        out += flat([torch.zeros_like(q) if x is None else x.detach() for x, q in zip(hv, params)])
    return out
def f2(X, u, v):                                                     # f''[u, v] (forward over forward), flat output vector
    U = tuple(unflat(u)); V = tuple(unflat(v)); w = tuple(p.detach() for p in params); out = []
    for c0 in range(0, len(X), CSM):
        Xc = X[c0:c0 + CSM].to(DEV)
        def jvu(*ps):
            with sdpa_kernel(SDPBackend.MATH): return jvp(lambda *qs: functional_call(net, dict(zip(NAMES, qs)), (Xc,)), ps, U)[1]
        with sdpa_kernel(SDPBackend.MATH): out.append(jvp(jvu, w, V)[1].detach().flatten())
    return torch.cat(out)
def set_w(v):
    with torch.no_grad():
        for p, x in zip(params, unflat(v)): p.copy_(x)

def lanczos_out(Kop, r, m):                                          # output-space Lanczos from r, full reorthogonalisation
    N = r.numel(); Q = torch.zeros(m + 1, N, device=DEV); b0 = float(r.norm()); Q[0] = r / b0; al, be = [], []
    for j in range(m):
        w = Kop(Q[j]); al.append(float(w @ Q[j]))
        for _ in range(2): w = w - Q[:j + 1].T @ (Q[:j + 1] @ w)
        be.append(float(w.norm())); Q[j + 1] = w / max(be[-1], 1e-30)
    T = np.diag(al) + np.diag(be[:-1], 1) + np.diag(be[:-1], -1); th, S = np.linalg.eigh(T); tau = S[0] ** 2
    return dict(th=th, S=S, tau=tau, Q=Q[:m], b0=b0, beta_last=be[-1])
def slow_part(L, gamma):                                             # Krylov approximation of gamma (K + gamma)^-1 r
    c = L['S'] @ ((gamma / (L['th'] + gamma)) * L['S'][0]); return L['b0'] * (torch.from_numpy(c).float().to(DEV) @ L['Q'])
def shares(L, top): return {f'{d:g}': float(L['tau'][L['th'] < d * top].sum()) for d in (1e-2, 1e-3, 1e-5)}
def lanczos_par(Op, m, seed):                                        # parameter-space Lanczos, full reorthogonalisation; all Ritz pairs
    g_ = torch.Generator(device=DEV); g_.manual_seed(seed); q = torch.randn(n, device=DEV, generator=g_)
    Q = torch.zeros(m, n, device=DEV); Q[0] = q / q.norm(); T = np.zeros((m, m)); mm = m; blast = 0.0
    for j in range(m):
        w = Op(Q[j]); T[j, j] = float(w @ Q[j])
        for _ in range(2): w = w - Q[:j + 1].T @ (Q[:j + 1] @ w)
        b_ = float(w.norm())
        if j + 1 < m:
            if b_ < 1e-12: mm = j + 1; break
            T[j, j + 1] = T[j + 1, j] = b_; Q[j + 1] = w / b_
        else: blast = b_
    th, S = np.linalg.eigh(T[:mm, :mm]); res = np.abs(blast * S[-1]) if mm == m else np.zeros(mm)
    return th, S, res, Q[:mm]
def ritz(Q, S, i): return torch.from_numpy(S[:, i].copy()).float().to(DEV) @ Q
def power_top(Gop, v, m):
    for _ in range(m): w = Gop(v); lam = float(v @ w); v = w / w.norm()
    return lam, v
def cross(ts, rh, tau):                                              # smallest t with rho >= tau (log interpolation); inf if never
    for i in range(1, len(ts)):
        if rh[i] >= tau and rh[i - 1] < tau:
            a_, b_ = math.log(max(rh[i - 1], 1e-12)), math.log(rh[i]); fr_ = (math.log(tau) - a_) / (b_ - a_)
            return float(math.exp(math.log(ts[i - 1]) + fr_ * (math.log(ts[i]) - math.log(ts[i - 1]))))
    return float('inf') if rh[-1] < tau else float(ts[0])

def main():
    t00 = time.time(); kind_, step = CK.split(':')
    st = torch.load(os.path.expandvars(f'$SCRATCH/swin_long24/state/L_{kind_}_s{K.SEED}/state_{step}.pt'), weights_only=False, map_location='cpu')
    net.load_state_dict(st['net']); del st; w0 = flat([p.detach().clone() for p in params])
    XB, YB = pairs(NB, 21); XI, YI = pairs(NI, 22); XH, YH = pairs(NH, 23); XB, YB, XI, YI = XB.to(DEV), YB.to(DEV), XI.to(DEV), YI.to(DEV)
    R = dict(ck=CK, seed=K.SEED, nb=NB, ni=NI, nh=NH, ms=MS, ml=ML, gam=GAM, smoke=PROBE_SMOKE)
    def save(): R['secs'] = time.time() - t00; json.dump(R, open(OUT, 'w'), default=float)
    log(f'== lift_probe {CK} seed {K.SEED}: B {NB} pairs, I {NI}, H {NH}; Lanczos out {MS}, M {ML}; gamma {GAM} x top')

    # ---- 0. residual, its spectral measure, the held direction on B and on I
    f0 = fwd(XB); r = f0 - YB.flatten(); N = r.numel(); L0B, L0I, L0H = loss_on(XB, YB), loss_on(XI, YI), loss_on(XH, YH)
    Kop = lambda X: (lambda u: (2 / X[0].numel() / len(X)) * Jv(X, JT(X, u)))
    Gop = lambda X: (lambda v: (2 / X[0].numel() / len(X)) * JT(X, Jv(X, v)))
    LB = lanczos_out(Kop(XB), r, MS); topB = float(LB['th'].max()); shB = shares(LB, topB)
    held = {}
    for gm in GAM:
        Eg = slow_part(LB, gm * topB); e_ = Eg / Eg.norm(); JTe = JT(XB, e_); ell2 = (2 / N) * float(JTe @ JTe)
        held[gm] = dict(E=Eg, e=e_, JTe=JTe, ell2=ell2, share=float(Eg @ Eg) / float(r @ r), rayleigh=float(e_ @ Kop(XB)(e_)))
        log(f'   gamma {gm:g} x top: slow part holds {held[gm]["share"]:.3f} of ||r||^2; leverage ell^2 = (2/N)||J^T e||^2 = {ell2:.3e} '
            f'(Rayleigh e^T K e {held[gm]["rayleigh"]:.3e}; top {topB:.4g})')
    R['step0'] = dict(loss_B=L0B, loss_I=L0I, loss_H=L0H, N=N, residual_energy=float(r @ r), top_B=topB, shares_below=shB,
                      held={f'{gm:g}': dict(share=held[gm]['share'], ell2=held[gm]['ell2'], rayleigh=held[gm]['rayleigh']) for gm in GAM})
    log(f'   B: loss {L0B:.5e} (I {L0I:.5e}, H {L0H:.5e}); residual energy below 1e-2 / 1e-3 / 1e-5 x top: {shB["0.01"]:.3f} / {shB["0.001"]:.3f} / {shB["1e-05"]:.3f}')
    gm0 = GAM[0]; e = held[gm0]['e']; JTe0 = held[gm0]['JTe']; ell2_0 = held[gm0]['ell2']
    fI = fwd(XI); rI = fI - YI.flatten(); NI_ = rI.numel(); LI = lanczos_out(Kop(XI), rI, MS); topI = float(LI['th'].max())
    EgI = slow_part(LI, gm0 * topI); eI = EgI / EgI.norm(); JTeI0 = JT(XI, eI); ellI2_0 = (2 / NI_) * float(JTeI0 @ JTeI0)
    log(f'   I: top {topI:.4g}; its slow part at gamma {gm0:g} holds {float(EgI @ EgI) / float(rI @ rI):.3f} of ||r_I||^2, leverage {ellI2_0:.3e}; setup {time.time() - t00:.0f}s'); save()

    # ---- 4a. top of G on B, and the gradient
    gen = torch.Generator(device=DEV); gen.manual_seed(77 + K.SEED); v0 = torch.randn(n, device=DEV, generator=gen); v0 /= v0.norm()
    lamtop0, vtop = power_top(Gop(XB), v0, NPI); g = grad_on(XB, YB); ghat = g / g.norm()
    rnd = torch.randn(n, device=DEV, generator=gen); rnd /= rnd.norm()
    log(f'   top eigenvalue of G_B {lamtop0:.4g} (power, {NPI} steps); |g| {float(g.norm()):.3e}')

    # ---- 1. the residual Hessian of the held direction: extreme eigenpairs, the lift direction, lift efficiencies
    t0 = time.time(); Mraw = lambda v: Mv(XB, e, v)
    U = None
    if DEFL and os.path.exists(BASIS):                                # the stored top modes of G (basis_repro set A): the lift is sought outside them
        dU = torch.load(BASIS, weights_only=False); thU = torch.as_tensor(dU['th']); resU = torch.as_tensor(dU['res']); keep = (thU >= 1.0) & (resU <= 0.1 * thU)
        U = dU['V'][torch.nonzero(keep).flatten()].float(); U /= U.norm(dim=1, keepdim=True); del dU      # kept on the CPU (3 GB; the GPU is shared)
        log(f'   deflation: {U.shape[0]} stored top modes of G (theta >= 1, converged) projected out of the lift direction')
    def Pd(v):
        if U is None: return v
        vc = v.cpu(); return v - (U.T @ (U @ vc)).to(DEV)
    Mop = (lambda v: Pd(Mraw(Pd(v)))) if U is not None else Mraw
    thM, SM, resM, QM = lanczos_par(Mop, ML, 11 + K.SEED)
    order = np.argsort(-np.abs(thM)); top5 = [(float(thM[i]), float(resM[i])) for i in order[:5]]
    iw = int(order[0]); w = ritz(QM, SM, iw); w /= w.norm(); m1 = float(thM[iw]); del QM
    if U is not None:                                                 # the undeflated direction as the reference row
        thR, SR, resR, QR_ = lanczos_par(Mraw, ML, 11 + K.SEED); ir = int(np.argmax(np.abs(thR))); wr = ritz(QR_, SR, ir); wr /= wr.norm(); del QR_
        Mwr = Mraw(wr); R['M_raw'] = dict(m1=float(thR[ir]), residual=float(resR[ir]), norm_Mw=float(Mwr.norm()), wGw=float(wr @ Gop(XB)(wr)), cos_w_grad=float(wr @ ghat))
        log(f'   undeflated M_e: m_1 {float(thR[ir]):+.4g} (residual {float(resR[ir]):.2g}), ||M w|| {float(Mwr.norm()):.4g}, w^T G w {R["M_raw"]["wGw"]:.3e}, cos(w, g) {R["M_raw"]["cos_w_grad"]:+.3f}')
        del Mwr, wr
    Mop = Mraw                                                        # products below use the full residual Hessian along the chosen w
    cos_wg0 = float(w @ ghat)
    if PROJG: w = w - (w @ ghat) * ghat; w /= w.norm()                # zero first-order term: the quartic then measures the lift, not a fit
    Mw = Mop(w); Mg = Mop(ghat); Mr = Mop(rnd); Mt = Mop(vtop); nMw = float(Mw.norm())
    eff = dict(grad=nMw ** 2 / float(Mg @ Mg), rand=nMw ** 2 / float(Mr @ Mr), top=nMw ** 2 / float(Mt @ Mt))
    wGw = float(w @ Gop(XB)(w)); cos_wg = float(w @ ghat); cos_wtop = float(w @ vtop)
    R['M'] = dict(ritz_top5_by_abs=top5, m_max=float(thM.max()), m_min=float(thM.min()), m1=m1, ritz_residual_w=float(resM[iw]), norm_Mw=nMw,
                  rayleigh_w=float(w @ Mw), lift_efficiency=eff, wGw=wGw, cos_w_grad_before_projection=cos_wg0, cos_w_grad=cos_wg, cos_w_top=cos_wtop,
                  norm_Mg=float(Mg.norm()), projected_against_grad=bool(PROJG), secs=time.time() - t0)
    log(f'   M_e: extreme Ritz values {thM.max():+.4g} / {thM.min():+.4g}; lift direction m_1 {m1:+.4g} (residual {float(resM[iw]):.2g}); cos(w, g) {cos_wg0:+.3f} before '
        f'projection, {cos_wg:+.3f} after; ||M w|| {nMw:.4g} (w^T M w {float(w @ Mw):+.4g}), ||M g_hat|| {float(Mg.norm()):.4g}; w^T G w {wGw:.3e}; cos(w, v_top) {cos_wtop:+.3f}')
    log(f'   lift efficiency ||M w||^2 / ||M u||^2: gradient {eff["grad"]:.3g}, random {eff["rand"]:.3g}, top eigenvector of G {eff["top"]:.3g}; {time.time() - t0:.0f}s'); save()

    # ---- 5. along w: the lift quartic, the radii (both signs), the loss along the scan
    Jw = Jv(XB, w); fww = f2(XB, w, w); ts_min = 1e-3
    c1, c2, c3, c4 = 2 * float(r @ Jw) / N, (float(Jw @ Jw) + float(r @ fww)) / N, float(Jw @ fww) / N, float(fww @ fww) / 4 / N
    Lq = lambda t: L0B + c1 * t + c2 * t ** 2 + c3 * t ** 3 + c4 * t ** 4
    roots = np.roots([4 * c4, 3 * c3, 2 * c2, c1]); roots = [float(x.real) for x in roots if abs(x.imag) < 1e-9 * max(1, abs(x.real))]
    mins = sorted([x for x in roots if 12 * c4 * x * x + 6 * c3 * x + 2 * c2 > 0 and abs(x) > 1e-3 * ts_min], key=abs)   # the root at 0 (c1 ~ 0) is not a lift
    ts = np.geomspace(1e-3, TMAX, TS); scan = {}
    for sg in (+1, -1):
        rho1, rho2, lB, lH = [], [], [], []
        for t in ts:
            set_w(w0 + sg * t * w); ft = fwd(XB); lB.append(float(F.mse_loss(ft, YB.flatten()))); lH.append(loss_on(XH, YH)); set_w(w0)
            lin = sg * t * Jw; quad = lin + 0.5 * t * t * fww; d = ft - f0
            rho1.append(float((d - lin).norm() / lin.norm())); rho2.append(float((d - quad).norm() / quad.norm()))
        scan[sg] = dict(ts=ts.tolist(), rho1=rho1, rho2=rho2, loss_B=lB, loss_H=lH, t1=cross(ts, rho1, RHO), t2=cross(ts, rho2, RHO),
                        quartic_B=[Lq(sg * t) for t in ts])
        log(f'   sign {sg:+d}: linear radius t_1 {scan[sg]["t1"]:.3g}, second-order radius t_2 {scan[sg]["t2"]:.3g} (ratio {scan[sg]["t2"] / scan[sg]["t1"]:.3g}); '
            f'loss on B along the scan min {min(lB):.5e} at t {ts[int(np.argmin(lB))]:.3g} (quartic {Lq(sg * ts[int(np.argmin(lB))]):.5e}); held-out min {min(lH):.5e} at t {ts[int(np.argmin(lH))]:.3g}')
    tstar = mins[0] if mins else None
    if tstar is not None and abs(tstar) <= scan[int(np.sign(tstar))]['t2']: sg, tl = int(np.sign(tstar)), abs(tstar)
    else:
        sg = +1 if Lq(scan[+1]['t2'] if math.isfinite(scan[+1]['t2']) else TMAX) <= Lq(-(scan[-1]['t2'] if math.isfinite(scan[-1]['t2']) else TMAX)) else -1
        tl = scan[sg]['t2'] if math.isfinite(scan[sg]['t2']) else TMAX
    R['quartic'] = dict(c=[c1, c2, c3, c4], loss0=L0B, real_roots=roots, minimisers=mins, t_star=tstar, chosen_sign=sg, chosen_t=tl,
                        linear_radius=scan[sg]['t1'], second_order_radius=scan[sg]['t2'], scan={str(k): v for k, v in scan.items()})
    log(f'   lift quartic: c = {c1:.3e}, {c2:.3e}, {c3:.3e}, {c4:.3e}; first-order term 2<r,Jw>/N {c1:+.3e} (|c1| / 2 sqrt(L0 c2) = {abs(c1) / 2 / math.sqrt(max(L0B * abs(c2), 1e-300)):.3g}); '
        f'<r, f\'\'[w,w]>/N {float(r @ fww) / N:+.3e} against ||Jw||^2/N {float(Jw @ Jw) / N:.3e}; minimisers {mins}; chosen t = {sg:+d} x {tl:.4g}'); save()

    # ---- 3. transverse fraction of the lift at the chosen t, and the consistency check
    fwMw = f2(XB, w, Mw / nMw) * nMw; a_unit = float(e @ fwMw)                     # <e, f''[w, M w]> should equal ||M w||^2
    Qe = (2 / N) * tl * tl * fwMw; a = float(e @ Qe); tau = float((Qe - a * e).norm() / abs(a))
    nMg = float(Mg.norm()); fgMg = f2(XB, ghat, Mg / nMg) * nMg; ag = float(e @ fgMg); taug = float((fgMg - ag * e).norm() / abs(ag))   # the same for a gradient step
    R['transverse'] = dict(check_e_fwMw=a_unit, norm_Mw2=nMw ** 2, a=a, tau=tau, tau_grad_step=taug, check_e_fgMg=ag, norm_Mg2=nMg ** 2)
    log(f'   lift on e at t {tl:.4g}: a = <e, Q e> = {a:.3e} (predicted (2/N) t^2 ||M w||^2 = {(2 / N) * tl * tl * nMw ** 2:.3e}; check <e, f\'\'[w, Mw]> / ||Mw||^2 = {a_unit / nMw ** 2:.4f}); '
        f'transverse fraction tau {tau:.3g}, against {taug:.3g} for a step along the gradient (check {ag / nMg ** 2:.4f})')

    # ---- 2, 4b, 6. the realized lift, the top of G, the spectral measure after the step
    d_lift = sg * tl * w; set_w(w0 + d_lift); f1 = fwd(XB); r1 = f1 - YB.flatten(); L1B = float(F.mse_loss(f1, YB.flatten())); L1I, L1H = loss_on(XI, YI), loss_on(XH, YH)
    JTe1 = JT(XB, e); ell2_1 = (2 / N) * float(JTe1 @ JTe1); pred = (2 / N) * float((JTe0 + sg * tl * Mw) @ (JTe0 + sg * tl * Mw))
    JTeI1 = JT(XI, eI); ellI2_1 = (2 / NI_) * float(JTeI1 @ JTeI1)
    lamtop1, _ = power_top(Gop(XB), vtop, NPI)
    R['lift'] = dict(t=tl, sign=sg, loss_B=L1B, loss_I=L1I, loss_H=L1H, ell2_B_before=ell2_0, ell2_B_after=ell2_1, ell2_B_predicted=pred,
                     ell2_I_before=ellI2_0, ell2_I_after=ellI2_1, lamtop_before=lamtop0, lamtop_after=lamtop1)
    log(f'   after the lift step: leverage of e on B {ell2_0:.3e} -> {ell2_1:.3e} (x{ell2_1 / ell2_0:.3g}; predicted {pred:.3e}); on I (its own slow part) '
        f'{ellI2_0:.3e} -> {ellI2_1:.3e} (x{ellI2_1 / max(ellI2_0, 1e-300):.3g}); top of G_B {lamtop0:.4g} -> {lamtop1:.4g}; '
        f'loss B {L0B:.5e} -> {L1B:.5e}, I {L0I:.5e} -> {L1I:.5e}, H {L0H:.5e} -> {L1H:.5e}')
    if SPEC:
        LB1 = lanczos_out(Kop(XB), r1, MS); sh1 = shares(LB1, max(float(LB1['th'].max()), lamtop1)); R['lift']['shares_below_after'] = sh1
        Eg1 = slow_part(LB1, gm0 * topB); R['lift']['held_share_after'] = float(Eg1 @ Eg1) / float(r1 @ r1)
        log(f'   residual energy below 1e-2 / 1e-3 / 1e-5 x top after: {sh1["0.01"]:.3f} / {sh1["0.001"]:.3f} / {sh1["1e-05"]:.3f} (before {shB["0.01"]:.3f} / {shB["0.001"]:.3f} / {shB["1e-05"]:.3f}); '
            f'slow share at gamma {gm0:g}: {held[gm0]["share"]:.3f} -> {R["lift"]["held_share_after"]:.3f}')
    save()

    # ---- 7. harvesting: one-dimensional GN steps, with and without the lift
    def gn_step(base, fb, rb, pdir, tag):                            # exact one-dimensional ridge along pdir from weights base, stage error <= RHO
        set_w(base); Jp = Jv(XB, pdir); s = -float(rb @ Jp) / float(Jp @ Jp); rho = float('nan')
        for _ in range(8):
            set_w(base + s * pdir); fa = fwd(XB); rho = float((fa - fb - s * Jp).norm() / (abs(s) * Jp.norm() + 1e-30))
            if rho <= RHO: break
            s *= 0.5
        out = dict(s=s, rho=rho, loss_B=float(F.mse_loss(fa, YB.flatten())), loss_I=loss_on(XI, YI), loss_H=loss_on(XH, YH), lin_out_change=float(abs(s) * Jp.norm() / rb.norm()))
        set_w(w0); log(f'   {tag}: s {s:+.3e}, stage error {rho:.3g}, |s J p| / |r| {out["lin_out_change"]:.3g}; loss B {out["loss_B"]:.5e}, I {out["loss_I"]:.5e}, H {out["loss_H"]:.5e}'); return out
    p = Mw / nMw
    H = dict(p_after_lift=gn_step(w0 + d_lift, f1, r1, p, 'lift + GN along p'), p_alone=gn_step(w0, f0, r, p, 'GN along p, no lift'),
             g_alone=gn_step(w0, f0, r, -ghat, 'line search along -g, no lift'), g_after_lift=gn_step(w0 + d_lift, f1, r1, -ghat, 'lift + line search along -g'))
    R['harvest'] = H; set_w(w0); save()
    log(f'   held-out loss: start {L0H:.5e}; lift {L1H:.5e}; lift+p {H["p_after_lift"]["loss_H"]:.5e}; p alone {H["p_alone"]["loss_H"]:.5e}; '
        f'-g alone {H["g_alone"]["loss_H"]:.5e}; lift-g {H["g_after_lift"]["loss_H"]:.5e}')
    log(f'wrote {OUT} ({time.time() - t00:.0f}s)')

if __name__ == '__main__':
    main()
