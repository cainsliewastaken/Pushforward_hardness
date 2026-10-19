"""ANALYSIS (2026-10-18; STABLE_PER_MODE_OPTIMIZER.md 15.5): measurements that decide the adaptive frontier (15.3). Stored checkpoint,
basis from basis_repro.py (set A, NC pairs, gradient start), exact products, fp32 (TF32 off). Nothing is trained beyond R2's few steps.

R1  search depth after removing the top: U_k = A's top-k Ritz vectors (k on KGRID); on a fixed batch F of NF pairs, Lanczos (MS steps,
    full reorthogonalisation) on P G_F P from P g_F, P = I - U_k U_k^T. Reported per k: ||P g||^2 / ||g||^2, the top of P G P against
    theta_{k+1} (leak), and Ritz pairs against theta: count and share with residual <= 0.1 theta (as in the note's 15.1 table), plus
    where P g's energy lies (Lanczos weights).
R2  re-injection and lifetime: kept set = A's Ritz pairs with theta >= THK. NSTEP steps on fresh batches of NB pairs, each clearing the
    kept modes (Delta = -sum_k C (u_k . g) / theta_k u_k). Per step: stage error; on the step batch the kept coordinates after the step
    against before and against the linear prediction U (g + G Delta) (excess = re-injection from the kernel's change within the step);
    on a fixed batch E of NE pairs the kept coordinates and the frontier coordinates (A's vectors with theta < THK). At steps 0, NSTEP/2,
    NSTEP: for NL kept vectors log-spaced in theta, Rayleigh quotient and residual ||G_A u - theta u|| / theta on set A (staleness).
    At step NSTEP: R1's search at k = kept repeated on F; overlap of its converged frontier Ritz vectors with those of step 0.
R3  per-direction Taylor radius: on a batch of N3 pairs, for NV of A's vectors log-spaced in theta plus NR random directions: s = ||J u||,
    kappa = ||f''[u, u]|| (forward over forward), the output error along J u, and the stage error of the linear and of the quadratic
    model on a log grid of step lengths t (radii at rho = 0.1), hence the steps a first-order step would need to clear the direction.
R4  regrowth after forgetting: clear the kept modes once, then N4 steps on the complement only, (I - U U^T) g, each sized to a stage
    error ~RHO4; the kept coordinates on E after each step (how fast a dropped mode's error comes back).
  python frontier_probe.py  (env SEED, CK, NC, DIR, KGRID, MS, NF, NB, NE, NSTEP, THK, C, NL, N3, NV, NR, CS, PARTS, N4, RHO4, OUT)"""
import os, sys, math, json, time
os.environ.setdefault('NCACHE', '2')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, torch, torch.nn.functional as F
from torch.func import functional_call, jvp
from torch.nn.attention import sdpa_kernel, SDPBackend
import repr_routes as RR
K = RR.K; E = os.environ.get; DEV = K.DEV; log = K.log; net = K.net; params = K.params; NAMES = K.NAMES
torch.backends.cuda.matmul.allow_tf32 = False; torch.backends.cudnn.allow_tf32 = False
CK = E('CK', 'soap:24000'); NC = int(E('NC', 256)); DIR = os.path.expandvars(E('DIR', '$SCRATCH/basis_repro'))
KGRID = [int(x) for x in E('KGRID', '0,50,120,-1').split(',')]; MS = int(E('MS', 120)); NF = int(E('NF', 128)); NB = int(E('NB', 128))
NE = int(E('NE', 256)); NSTEP = int(E('NSTEP', 10)); THK = float(E('THK', 1.0)); C = float(E('C', 1.0)); NL = int(E('NL', 48))
N3 = int(E('N3', 32)); NV = int(E('NV', 48)); NR = int(E('NR', 8)); CS = int(E('CS', 64)); PARTS = E('PARTS', 'R3,R1,R2'); TAU = 0.1
OUT = os.path.expandvars(E('OUT', f'$SCRATCH/kx_tests/frontier_probe_{CK.replace(":", "")}_s{K.SEED}.json'))
n = sum(q.numel() for q in params); flat = RR.flat; unflat = RR.unflat

def pairs(m, key):                                                   # deterministic, independent of basis_repro's sets A / B
    _r = np.random.default_rng([7373, K.SEED, key, m]); xs, ys = [], []
    for c_, o_ in zip(_r.choice(K.starts, m), _r.integers(0, K.CH, m)):
        fr = (torch.from_numpy(np.asarray(K.om[int(c_) + int(o_):int(c_) + int(o_) + K.LEAD + 1:K.LEAD], dtype=np.float32)) - K.TM) / K.TS
        xs.append(fr[0]); ys.append((fr[1] - fr[0]) / K.YSC)
    return torch.stack(xs)[:, None], torch.stack(ys)[:, None]
def pairs_A(m):                                                      # basis_repro's set A (the basis's own curvature data)
    _r = np.random.default_rng([9191, K.SEED, 0, m]); xs, ys = [], []
    for c_, o_ in zip(_r.choice(K.starts, m), _r.integers(0, K.CH, m)):
        fr = (torch.from_numpy(np.asarray(K.om[int(c_) + int(o_):int(c_) + int(o_) + K.LEAD + 1:K.LEAD], dtype=np.float32)) - K.TM) / K.TS
        xs.append(fr[0]); ys.append((fr[1] - fr[0]) / K.YSC)
    return torch.stack(xs)[:, None], torch.stack(ys)[:, None]

def Gop(X):                                                          # G v = (2/N) J^T J v over all of X, chunked; v flat -> flat
    N = X[0].numel() * len(X)
    def Gv(v):
        V = unflat(v); out = torch.zeros(n, device=DEV)
        for c0 in range(0, len(X), CS):
            Xc = X[c0:c0 + CS].to(DEV); f = net(Xc); u = RR.Jv_exact(Xc, V)
            g = torch.autograd.grad(f, params, grad_outputs=u, allow_unused=True)
            out += (2 / N) * flat([torch.zeros_like(q) if gi is None else gi for gi, q in zip(g, params)])
        return out
    return Gv
def grad_loss(X, Y):                                                 # flat gradient of the mean squared error over X, and the loss
    out = torch.zeros(n, device=DEV); L = 0.0
    for c0 in range(0, len(X), CS):
        Xc, Yc = X[c0:c0 + CS].to(DEV), Y[c0:c0 + CS].to(DEV); w = len(Xc) / len(X)
        l = F.mse_loss(net(Xc), Yc) * w; L += float(l)
        g = torch.autograd.grad(l, params, allow_unused=True); out += flat([torch.zeros_like(q) if gi is None else gi for gi, q in zip(g, params)])
    return out, L
def fwd(X):
    with torch.no_grad(): return torch.cat([net(X[c0:c0 + CS].to(DEV)).flatten() for c0 in range(0, len(X), CS)])
def Jv(X, v):
    V = unflat(v); return torch.cat([RR.Jv_exact(X[c0:c0 + CS].to(DEV), V).detach().flatten() for c0 in range(0, len(X), CS)])
def f2(X, v):                                                        # f''[v, v] (forward over forward)
    V = tuple(unflat(v)); w = tuple(p.detach() for p in params); out = []
    for c0 in range(0, len(X), CS):
        Xc = X[c0:c0 + CS].to(DEV)
        def jvu(*ps):
            with sdpa_kernel(SDPBackend.MATH): return jvp(lambda *qs: functional_call(net, dict(zip(NAMES, qs)), (Xc,)), ps, V)[1]
        with sdpa_kernel(SDPBackend.MATH): out.append(jvp(jvu, w, V)[1].detach().flatten())
    return torch.cat(out)
def set_w(v):
    with torch.no_grad():
        for p, x in zip(params, unflat(v)): p.copy_(x)

def lanczos(Op, v0, m):                                              # full reorthogonalisation; Ritz values, residual estimates, weights of v0
    V = torch.zeros(m, n, device=DEV); V[0] = v0 / v0.norm(); T = np.zeros((m, m)); mm = m; blast = 0.0
    for j in range(m):
        w = Op(V[j]); T[j, j] = float(w @ V[j])
        for _ in range(2): w = w - V[:j + 1].T @ (V[:j + 1] @ w)
        b_ = float(w.norm())
        if j + 1 < m:
            if b_ < 1e-12 * max(1.0, abs(T[0, 0])): mm = j + 1; break
            T[j, j + 1] = T[j + 1, j] = b_; V[j + 1] = w / b_
        else: blast = b_
    th, S = np.linalg.eigh(T[:mm, :mm]); res = np.abs(blast * S[-1]) if mm == m else np.zeros(mm)
    return th, res, S[0] ** 2, V[:mm], S
def ritz_vectors(V, S, sel):
    St = torch.from_numpy(S[:, sel].T.copy()).float().to(DEV); return St @ V

EDGES = [0, 1e-4, 1e-3, 1e-2, 0.1, 1, 10, 100, 1e9]
def table(th, res, wt=None):
    rows = []
    for lo, hi in zip(EDGES[:-1], EDGES[1:]):
        sel = (th >= lo) & (th < hi)
        if sel.sum() == 0: continue
        rel = res[sel] / th[sel].clip(1e-30)
        rows.append(dict(lo=lo, hi=hi, n=int(sel.sum()), conv=int((rel <= TAU).sum()), med_rel=float(np.median(rel)),
                         energy=None if wt is None else float(wt[sel].sum())))
    return rows
def logtable(rows, tag):
    for r in rows:
        log(f'   {tag} theta [{r["lo"]:7.0e}, {r["hi"]:7.0e}): {r["n"]:4d} Ritz pairs, {r["conv"]:4d} converged, median res/theta {r["med_rel"]:.2g}'
            + (f', start-vector energy {r["energy"]:.3f}' if r['energy'] is not None else ''))

kind_, step = CK.split(':')
st = torch.load(os.path.expandvars(f'$SCRATCH/swin_long24/state/L_{kind_}_s{K.SEED}/state_{step}.pt'), weights_only=False, map_location='cpu')
net.load_state_dict(st['net']); w0 = flat([p.detach().clone() for p in params]); del st
dA = torch.load(f'{DIR}/basis_s{K.SEED}_nc{NC}_A_grad.pt', weights_only=False)
order = np.argsort(-dA['th']); thA = dA['th'][order]; resA = dA['res'][order]
UA = dA['V'][torch.from_numpy(order.copy())].to(DEV).float(); del dA
UA = UA / UA.norm(dim=1, keepdim=True)
nkept = int((thA >= THK).sum()); KG = [nkept if k < 0 else min(k, nkept) for k in KGRID]
log(f'== frontier_probe {CK} seed {K.SEED}: basis A on {NC} pairs, {len(thA)} Ritz pairs (theta {thA.min():.2g} .. {thA.max():.4g}), '
    f'{nkept} with theta >= {THK} (kept set); parts {PARTS}')
R = dict(ck=CK, seed=K.SEED, nc=NC, thA=thA.tolist(), resA=resA.tolist(), nkept=nkept, args={k: E(k) for k in
         ('KGRID', 'MS', 'NF', 'NB', 'NE', 'NSTEP', 'THK', 'C', 'NL', 'N3', 'NV', 'NR')}); t00 = time.time()
def save(): R['secs'] = time.time() - t00; json.dump(R, open(OUT, 'w'), default=float)
XF, YF = pairs(NF, 1)

def search(k, tag):                                                  # R1: Lanczos on P G_F P from P g_F
    U = UA[:k]; P = (lambda v: v - U.T @ (U @ v)) if k else (lambda v: v)
    GF = Gop(XF); g, L = grad_loss(XF, YF); pg = P(g); t0 = time.time()
    th, res, wt, V, S = lanczos(lambda v: P(GF(P(v))), pg, MS)
    rows = table(th, res, wt); top = float(th.max()); nxt = float(thA[k]) if k < len(thA) else float('nan')
    log(f'  [{tag}] k = {k}: ||P g||^2 / ||g||^2 = {float(pg @ pg / (g @ g)):.4f}; top of P G P {top:.4g} against theta_k+1 = {nxt:.4g} '
        f'(theta_k = {float(thA[k - 1]) if k else float("nan"):.4g}); {int((res <= TAU * th).sum())} of {len(th)} Ritz pairs converged; {time.time() - t0:.0f}s')
    logtable(rows, '     ')
    return dict(k=k, pg_share=float(pg @ pg / (g @ g)), top=top, theta_next=nxt, th=th.tolist(), res=res.tolist(), wt=wt.tolist(), rows=rows), (th, res, V, S)

if 'R3' in PARTS:
    X3, Y3 = pairs(N3, 3); f0 = fwd(X3); r = f0 - Y3.flatten().to(DEV); N = r.numel()
    idx = np.unique(np.round(np.geomspace(1, len(thA), NV)).astype(int) - 1); gen = torch.Generator(device=DEV); gen.manual_seed(31 + K.SEED)
    dirs = [('ritz', int(j), UA[j]) for j in idx] + [('rand', i, (lambda z: z / z.norm())(torch.randn(n, device=DEV, generator=gen))) for i in range(NR)]
    ts = np.geomspace(1e-4, 30, 16); out = []; t0 = time.time()
    log(f'== R3: per-direction Taylor radius on {N3} pairs, {len(dirs)} directions, t from {ts[0]:.0e} to {ts[-1]:.0f}')
    for kind, j, u in dirs:
        Ju = Jv(X3, u); s = float(Ju.norm()); lam = 2 / N * s * s; W = f2(X3, u); kap = float(W.norm()); e = float(-(r @ Ju) / s)
        rho1, rho2 = [], []
        for t in ts:
            set_w(w0 + t * u); ft = fwd(X3); set_w(w0)
            lin = t * Ju; quad = lin + 0.5 * t * t * W; d = ft - f0
            rho1.append(float((d - lin).norm() / lin.norm())); rho2.append(float((d - quad).norm() / quad.norm()))
        def cross(rh):                                               # smallest t with rho >= 0.1 (log interpolation), inf if never
            for i in range(1, len(ts)):
                if rh[i] >= TAU and rh[i - 1] < TAU:
                    a_, b_ = math.log(max(rh[i - 1], 1e-12)), math.log(rh[i]); fr_ = (math.log(TAU) - a_) / (b_ - a_)
                    return float(math.exp(math.log(ts[i - 1]) + fr_ * (math.log(ts[i]) - math.log(ts[i - 1]))))
            return float('inf') if rh[-1] < TAU else float(ts[0])
        t1, t2 = cross(rho1), cross(rho2); tpred = 2 * TAU * s / max(kap, 1e-30)
        steps1 = abs(e) / (s * t1) if math.isfinite(t1) and t1 > 0 else float('nan')
        out.append(dict(kind=kind, j=j, thetaA=float(thA[j]) if kind == 'ritz' else None, lam=lam, s=s, kappa=kap, e=e, t_lin=t1, t_quad=t2,
                        t_pred=tpred, steps_to_clear_lin=steps1, rho1=rho1, rho2=rho2, ts=ts.tolist()))
        log(f'   {kind} {j:4d}: lambda {lam:.3e} (theta_A {out[-1]["thetaA"] if kind == "ritz" else float("nan"):.3e}), s {s:.3e}, kappa {kap:.3e}, '
            f'error {e:+.3e}; radius linear {t1:.3g} (predicted 2 rho s / kappa {tpred:.3g}), quadratic {t2:.3g}; '
            f'first-order steps to clear {steps1:.3g}')
    lam_ = np.array([o['lam'] for o in out if o['kind'] == 'ritz']); kap_ = np.array([o['kappa'] for o in out if o['kind'] == 'ritz'])
    ok = (lam_ > 0) & (kap_ > 0); sl = float(np.polyfit(np.log(lam_[ok]), np.log(kap_[ok]), 1)[0]) if ok.sum() > 3 else float('nan')
    R['R3'] = dict(dirs=out, slope_logkappa_loglambda=sl); log(f'   slope of log kappa on log lambda (Ritz directions): {sl:.3f}; {time.time() - t0:.0f}s'); save()

if 'R1' in PARTS:
    log(f'== R1: search after removing the top-k (batch F, {NF} pairs, {MS} Lanczos steps), k = {KG}'); R['R1'] = []
    for k in KG:
        rec, _ = search(k, 'R1'); R['R1'].append(rec); save()

if 'R2' in PARTS:
    log(f'== R2: {NSTEP} steps clearing the {nkept} kept modes (c = {C}) on fresh batches of {NB}; fixed batch E of {NE}')
    U = UA[:nkept]; thK = torch.from_numpy(thA[:nkept].copy()).float().to(DEV); Ufr = UA[nkept:]
    XE, YE = pairs(NE, 2); XAa, _ = pairs_A(NC); GA = Gop(XAa)
    il = np.unique(np.round(np.geomspace(1, nkept, NL)).astype(int) - 1)
    def stale(tag):
        rows = []
        for j in il:
            u = U[j]; Gu = GA(u); th_ = float(u @ Gu); rows.append(dict(j=int(j), theta0=float(thA[j]), theta=th_, res_rel=float((Gu - th_ * u).norm() / th_)))
        rr = np.array([x['res_rel'] for x in rows]); dr = np.array([x['theta'] / x['theta0'] - 1 for x in rows])
        log(f'   [{tag}] staleness of {len(rows)} kept vectors on set A: res/theta median {np.median(rr):.3g}, max {rr.max():.3g}; '
            f'theta drift median {np.median(np.abs(dr)):.3g}, max {np.abs(dr).max():.3g}')
        return rows
    gE, LE = grad_loss(XE, YE); cE0 = (U @ gE); fE0 = (Ufr @ gE)
    R2 = dict(steps=[], stale={0: stale('step 0')}, cE0=cE0.tolist(), fE0=fE0.tolist(), LE0=LE)
    rec0, (th0, res0, V0, S0) = search(nkept, 'R2 frontier, step 0'); conv0 = np.where(res0 <= TAU * th0)[0]
    Y0 = ritz_vectors(V0, S0, conv0); del V0; R2['frontier0'] = rec0
    w = w0.clone()
    for t in range(1, NSTEP + 1):
        XB, YB = pairs(NB, 100 + t); set_w(w); g, L = grad_loss(XB, YB); c0 = U @ g
        D = -(U.T @ (C * c0 / thK)); GB = Gop(XB); GD = GB(D); clin = U @ (g + GD)
        fB = fwd(XB); JD = Jv(XB, D); set_w(w + D); fB1 = fwd(XB); rho = float((fB1 - fB - JD).norm() / JD.norm())
        g1, L1 = grad_loss(XB, YB); c1 = U @ g1; w = w + D
        gE, LEt = grad_loss(XE, YE); cE = U @ gE; fE = Ufr @ gE
        def bins(x, ref):
            o = {}
            for lo, hi in zip(EDGES[:-1], EDGES[1:]):
                sel = (thK >= lo) & (thK < hi)
                if sel.sum(): o[f'{lo:g}-{hi:g}'] = float((x[sel] ** 2).sum() / (ref[sel] ** 2).sum().clamp_min(1e-30))
            return o
        row = dict(t=t, loss_before=L, loss_after=L1, rho=rho, step_norm=float(D.norm()),
                   own_after_over_before=float((c1 @ c1) / (c0 @ c0)), own_lin_over_before=float((clin @ clin) / (c0 @ c0)),
                   own_excess_over_before=float(((c1 - clin) @ (c1 - clin)) / (c0 @ c0)), own_bins_after=bins(c1, c0), own_bins_excess=bins(c1 - clin, c0),
                   E_kept_over_start=float((cE @ cE) / (cE0 @ cE0)), E_frontier_over_start=float((fE @ fE) / (fE0 @ fE0)),
                   E_kept_energy=float(cE @ cE), E_frontier_energy=float(fE @ fE), E_grad_energy=float(gE @ gE), LE=LEt, E_kept_bins=bins(cE, cE0))
        R2['steps'].append(row)
        log(f'   step {t}: batch loss {L:.5e} -> {L1:.5e}, stage error {rho:.4f}, |D| {row["step_norm"]:.3g}; kept coordinates on the step batch '
            f'after / before {row["own_after_over_before"]:.3g} (linear prediction {row["own_lin_over_before"]:.3g}, excess {row["own_excess_over_before"]:.3g}); '
            f'on E: kept {row["E_kept_over_start"]:.3g} of start, frontier {row["E_frontier_over_start"]:.3g} of start, '
            f'kept / frontier / whole gradient energy {row["E_kept_energy"]:.3g} / {row["E_frontier_energy"]:.3g} / {row["E_grad_energy"]:.3g}, loss E {LEt:.5e}')
        if t == NSTEP // 2 or t == NSTEP: set_w(w); R2['stale'][t] = stale(f'step {t}')
        save()
    set_w(w); rec1, (th1, res1, V1, S1) = search(nkept, f'R2 frontier, step {NSTEP}'); conv1 = np.where(res1 <= TAU * th1)[0]
    Y1 = ritz_vectors(V1, S1, conv1); del V1; R2['frontier1'] = rec1
    ov = ((Y0 @ Y1.T) ** 2).sum(1).cpu().numpy() if len(conv0) and len(conv1) else np.array([])
    R2['frontier_overlap'] = dict(theta0=th0[conv0].tolist(), overlap=ov.tolist())
    for lo, hi in zip(EDGES[:-1], EDGES[1:]):
        sel = (th0[conv0] >= lo) & (th0[conv0] < hi)
        if sel.sum(): log(f'   frontier Ritz vectors converged at step 0, theta [{lo:7.0e}, {hi:7.0e}): {int(sel.sum())}, overlap with step {NSTEP}\'s converged set median {np.median(ov[sel]):.3f}, min {ov[sel].min():.3f}')
    R['R2'] = R2; set_w(w0); save()
if 'R4' in PARTS:                                                    # regrowth after forgetting: clear once, then leave the kept modes alone
    N4 = int(E('N4', 20)); RHO4 = float(E('RHO4', 0.03))
    log(f'== R4: clear the {nkept} kept modes once, then {N4} steps on the complement only (stage error ~{RHO4}); fixed batch E of {NE}')
    U = UA[:nkept]; thK = torch.from_numpy(thA[:nkept].copy()).float().to(DEV); Ufr = UA[nkept:]
    XE, YE = pairs(NE, 2); gE, _ = grad_loss(XE, YE); cE0 = U @ gE; fE0 = Ufr @ gE
    w = w0.clone(); set_w(w); XB, YB = pairs(NB, 200); g, _ = grad_loss(XB, YB); D = -(U.T @ (C * (U @ g) / thK)); w = w + D; set_w(w)
    gE, LE = grad_loss(XE, YE); cE1 = U @ gE
    R4 = dict(cE0=cE0.tolist(), cE_after_clear=cE1.tolist(), fE0=fE0.tolist(), steps=[]); eta = None
    log(f'   after the clearing step: kept coordinates on E {float(cE1 @ cE1 / (cE0 @ cE0)):.3g} of start, loss E {LE:.5e}')
    for t in range(1, N4 + 1):
        XB, YB = pairs(NB, 300 + t); g, L = grad_loss(XB, YB); d = g - U.T @ (U @ g); fB = fwd(XB)
        eta = eta or 1e-3 / float(d.norm())
        for _ in range(8):                                           # size the complement step to the target stage error
            D = -eta * d; JD = Jv(XB, D); set_w(w + D); fB1 = fwd(XB); set_w(w); rho = float((fB1 - fB - JD).norm() / JD.norm())
            if 0.5 * RHO4 <= rho <= RHO4: break
            eta *= (RHO4 / max(rho, 1e-12)) * 0.8
        w = w + D; set_w(w); gE, LEt = grad_loss(XE, YE); cE = U @ gE; fE = Ufr @ gE
        row = dict(t=t, rho=rho, step_norm=float(D.norm()), LE=LEt, kept_over_start=float(cE @ cE / (cE0 @ cE0)),
                   kept_over_after_clear=float(cE @ cE / (cE1 @ cE1).clamp_min(1e-30)), kept_energy=float(cE @ cE), frontier_energy=float(fE @ fE), cE=cE.tolist())
        R4['steps'].append(row)
        log(f'   step {t}: stage error {rho:.4f}, |D| {row["step_norm"]:.3g}; kept on E {row["kept_over_start"]:.3g} of start '
            f'({row["kept_over_after_clear"]:.3g} of after-clear), kept / frontier energy {row["kept_energy"]:.3g} / {row["frontier_energy"]:.3g}, loss E {LEt:.5e}')
        R['R4'] = R4; save()
    set_w(w0)
log(f'wrote {OUT} ({time.time() - t00:.0f}s)')
