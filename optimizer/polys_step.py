"""TEST (STABLE_PER_MODE_OPTIMIZER.md 17.12): one step of the exact top + a nonnegative-residual polynomial in the basis-preconditioned
operator, from a stored checkpoint. Nothing is trained; every arm starts from the same weights.

  S = T (I - U U^T) G_B (I - U U^T) T ,   T = P^1/2 ,   P = Q diag(1 / d) Q^T  (SOAP's eigenbasis from the saved state, d = each
  coordinate's curvature from deflated output probes; basis_compare.build('soap')),
  Delta_top  = - U diag(C / theta) U^T g                            (the stored top Ritz vectors, exact),
  Delta_bulk = - (I - U U^T) T z ,   z = C q(S) T (I - U U^T) g      (Chebyshev iteration on (S + mu) z = b over [mu, Lambda + mu],
                                                                   divided by 1 + eps: 0 <= a(s) = C s q(s) <= C on [0, Lambda], 10.2).
In the linear model on batch B each eigen-direction of S of the deflated gradient decays by 1 - a(s): every true direction, coupling
included, is held at a <= C. Lambda = MARGIN x a power-iteration estimate of the top of S; mu = MUF x 4 Lambda / D^2 (MUF = 1: the degree's resolution; MUF > 1: a damping, which rule 0 excludes, tested
because it limits the amplification of directions weak on the curvature batch).
g on the step batch (NB pairs), G_B on its first NCB pairs. Arms: the top alone, and top + bulk for each degree in DS.
Measured: loss on the step batch before / after, held-out loss (NH pairs), stage error on the curvature batch (halved while > RHO, as
poly_step), step norms, products and seconds; for DCHECK, the top step size of the bulk step operator on the curvature batch and on an
independent batch (power iteration, NPI steps): the guarantee holds on B; on other data it is measured.
  python polys_step.py  (env SEED, CK, DS, C, MARGIN, NB, NCB, NH, RHO, DCHECK, NPI, OUT; basis_compare's env for the basis)"""
import os, sys, math, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('GMEAS', '0')
import numpy as np, torch, torch.nn.functional as F
import basis_compare as BC
RR = BC.RR; K = BC.K; E = os.environ.get; DEV = BC.DEV; log = BC.log; net = BC.net; params = BC.params; n = BC.n; flat, unflat = BC.flat, BC.unflat
DS = [int(x) for x in E('DS', '8,12,16,24').split(',')]; C = float(E('C', 0.5)); MARGIN = float(E('MARGIN', 1.5)); NB = int(E('NB', 128))
NCB = int(E('NCB', 32)); NH = int(E('NH', 256)); RHO = float(E('RHO', 0.1)); DCHECK = int(E('DCHECK', 16)); MUF = [float(x) for x in E('MUF', '1').split(',')]; NPI = int(E('NPI', 10)); CS = BC.CS
OUT = os.path.expandvars(E('OUT', f'$SCRATCH/kx_tests/polys_step_s{K.SEED}.json'))
U = BC.U; TH = BC.TH.float().to(DEV); Pj = BC.Pj

XB, YB = BC.pairs(NB, 7); XH, YH = BC.pairs(NH, 8); XI, _ = BC.pairs(NCB, 9)
def loss_on(X, Y):
    with torch.no_grad(): return float(sum(F.mse_loss(net(X[i:i + CS].to(DEV)), Y[i:i + CS].to(DEV)) * len(X[i:i + CS]) for i in range(0, len(X), CS)) / len(X))
def grad_on(X, Y):
    out = torch.zeros(n, device=DEV)
    for c0 in range(0, len(X), CS):
        Xc, Yc = X[c0:c0 + CS].to(DEV), Y[c0:c0 + CS].to(DEV); l = F.mse_loss(net(Xc), Yc) * (len(Xc) / len(X))
        g = torch.autograd.grad(l, params, allow_unused=True); out += flat([torch.zeros_like(q) if g_ is None else g_ for g_, q in zip(g, params)])
    return out
def Gop(X):
    N = X[0].numel() * len(X); cnt = [0]
    def Gv(v):
        cnt[0] += 1; V = unflat(v); out = torch.zeros(n, device=DEV)
        for c0 in range(0, len(X), CS):
            Xc = X[c0:c0 + CS].to(DEV); f = net(Xc); u = RR.Jv_exact(Xc, V)
            g = torch.autograd.grad(f, params, grad_outputs=u, allow_unused=True)
            out += (2 / N) * flat([torch.zeros_like(q) if g_ is None else g_ for g_, q in zip(g, params)])
        return out
    return Gv, cnt
def Jv(X, v): V = unflat(v); return torch.cat([RR.Jv_exact(X[c0:c0 + CS].to(DEV), V).detach().flatten() for c0 in range(0, len(X), CS)])
def fwd(X):
    with torch.no_grad(): return torch.cat([net(X[c0:c0 + CS].to(DEV)).flatten() for c0 in range(0, len(X), CS)])
def set_w(v):
    with torch.no_grad():
        i = 0
        for p in params: k = p.numel(); p.copy_(v[i:i + k].view_as(p)); i += k

t00 = time.time(); w0 = flat([p.detach().clone() for p in params])
Qd = BC.build('soap', *BC.probes(1)); T = lambda v: BC.Phalf(Qd, v)
GB, cntB = Gop(XB[:NCB]); S = lambda v: T(Pj(GB(Pj(T(v)))))
g = grad_on(XB, YB); L0B, L0H = loss_on(XB, YB), loss_on(XH, YH)
gen = torch.Generator(device=DEV); gen.manual_seed(31 + K.SEED); v = torch.randn(n, device=DEV, generator=gen); v /= v.norm()
for _ in range(20): w = S(v); lamS = float(v @ w); v = w / w.norm()
Lam = MARGIN * lamS
log(f'== polys_step {BC.CK} seed {K.SEED}: {U.shape[0]} exact top modes; S on {NCB} of the {NB} step pairs; power top of S {lamS:.4g}, Lambda {Lam:.4g}; '
    f'loss: step batch {L0B:.5e}, held-out ({NH}) {L0H:.5e}; C {C}; setup {time.time() - t00:.0f}s')
top = -(U.T @ (C * (U @ g) / TH)); b = T(Pj(g))

def cheb(D, mu, b):                                                     # z ~ (S + mu)^-1 b, nonnegative residual (poly_step / 10.2)
    al, be = mu, Lam + mu; th = (be + al) / 2; dl = (be - al) / 2; s1 = th / dl; rho = 1 / s1
    z = torch.zeros_like(b); r = b.clone(); dv = r / th
    for k in range(D):
        z = z + dv
        if k + 1 == D: break
        Ad = S(dv) + mu * dv; r = r - Ad; rho1 = 1 / (2 * s1 - rho); dv = rho1 * rho * dv + (2 * rho1 / dl) * r; rho = rho1
    eps = 1 / math.cosh(D * math.acosh(s1)); return z / (1 + eps), eps

def evaluate(name, Dl, prods, secs):
    XC = XB[:NCB]; f0 = fwd(XC); JD = Jv(XC, Dl); s = 1.0
    for halv in range(7):
        set_w(w0 + s * Dl); f1 = fwd(XC); rho = float((f1 - f0 - s * JD).norm() / (s * JD).norm().clamp_min(1e-30))
        if rho <= RHO or halv == 6: break
        s *= 0.5
    LB, LH = loss_on(XB, YB), loss_on(XH, YH); set_w(w0)
    row = dict(arm=name, scale=s, rho=rho, step_norm=float(s * Dl.norm()), loss_B=LB, loss_H=LH, dB=LB / L0B - 1, dH=LH / L0H - 1, products=prods, secs=secs)
    log(f'   {name:14s}: step batch {100 * row["dB"]:+.2f} %, held-out {100 * row["dH"]:+.2f} %; stage error {rho:.3f} (scale {s:g}); |step| {row["step_norm"]:.3g}; '
        f'{prods} products, {secs:.0f}s')
    return row

R = dict(ck=BC.CK, seed=K.SEED, lamS=lamS, Lam=Lam, L0B=L0B, L0H=L0H, arms=[])
R['arms'].append(evaluate('top only', top, 0, 0.0)); json.dump(R, open(OUT, 'w'))
for D, mf in ([] if (E('ARMS', '') or E('STOPK', '')) else [(D_, m_) for D_ in DS for m_ in MUF]):
    t0 = time.time(); c0 = cntB[0]; mu = mf * 4 * Lam / D ** 2; z, eps = cheb(D, mu, b); bulk = -Pj(T(C * z))
    row = evaluate(f'top + bulk d{D}' + (f' mu x{mf:g}' if mf != 1 else ''), top + bulk, cntB[0] - c0, time.time() - t0); row.update(mu=mu, muf=mf, eps=eps, bulk_norm=float(bulk.norm()))
    if D == DCHECK and mf in (MUF[0], MUF[-1]):                                                  # top step size of the bulk step operator: on B (guaranteed <= C) and on independent data
        for tag, X_ in (('B', XB[:NCB]), ('indep', XI)):
            Gx, _ = Gop(X_); bq = torch.randn(n, device=DEV, generator=gen); bq /= bq.norm(); est = float('nan')
            for _ in range(NPI):                                     # M v = C T q(S) T Pj G_x Pj v (similar to a symmetric operator on B)
                zz, _ = cheb(D, mu, T(Pj(Gx(Pj(bq)))))
                w = Pj(T(C * zz)); est = float(w.norm() / bq.norm()); bq = w / w.norm()
            row[f'a_top_{tag}'] = est; log(f'      bulk step operator, top step size on {tag}: {est:.3f} (power iteration, {NPI} steps)')
    R['arms'].append(row); json.dump(R, open(OUT, 'w'))
ARMS = [tuple(float(y) for y in x.split(':')) for x in E('ARMS', '').split(',') if x]      # muf:etak, with the check on every arm
if ARMS:
    D = DS[0]
    for mf, ek in ARMS:                                              # Delta = -Pj T [C q(S) + eta r(S)] T Pj g, eta = ek / mu, r(S) = I - S q(S)
        t0 = time.time(); c0 = cntB[0]; mu = mf * 4 * Lam / D ** 2; eta = ek / mu
        def apply(w):
            zz, _ = cheb(D, mu, w); out = C * zz
            if eta > 0: out = out + eta * (w - S(zz))
            return out
        bulk = -Pj(T(apply(b)))
        row = evaluate(f'd{D} mu/L {mu / Lam:.3g} eta*mu {ek:g}', top + bulk, cntB[0] - c0, time.time() - t0); row.update(mu=mu, muf=mf, etak=ek, bulk_norm=float(bulk.norm()))
        for tag, X_ in (('B', XB[:NCB]), ('indep', XI)):
            Gx, _ = Gop(X_); bq = torch.randn(n, device=DEV, generator=gen); bq /= bq.norm(); est = float('nan')
            for _ in range(NPI):
                w = Pj(T(apply(T(Pj(Gx(Pj(bq))))))); est = float(w.norm() / bq.norm()); bq = w / w.norm()
            row[f'a_top_{tag}'] = est; log(f'      largest step size on {tag}: {est:.3f}')
        R['arms'].append(row); json.dump(R, open(OUT, 'w'))
STOPK = [int(x) for x in E('STOPK', '').split(',') if x]           # remove the top of S itself (the preconditioned operator), then the floor sweep
if STOPK:
    MSL = int(E('MSL', 400)); SFAC = [float(x) for x in E('SFAC', '8,16,32').split(',')]; D = DS[0]
    def cheb2(op, Lm, Dg, mu, bb):
        al, be = mu, Lm + mu; th = (be + al) / 2; dl = (be - al) / 2; s1 = th / dl; rho = 1 / s1
        z = torch.zeros_like(bb); r = bb.clone(); dv = r / th
        for k in range(Dg):
            z = z + dv
            if k + 1 == Dg: break
            r = r - (op(dv) + mu * dv); rho1 = 1 / (2 * s1 - rho); dv = rho1 * rho * dv + (2 * rho1 / dl) * r; rho = rho1
        return z / (1 + 1 / math.cosh(Dg * math.acosh(s1)))
    t0 = time.time(); Vb = torch.zeros(MSL, n, device=DEV); v0 = torch.randn(n, device=DEV, generator=gen); Vb[0] = v0 / v0.norm(); Tm = np.zeros((MSL, MSL)); blast = 0.0
    for j in range(MSL):                                             # Lanczos on S (full reorthogonalisation)
        w = S(Vb[j]); Tm[j, j] = float(w @ Vb[j])
        for _ in range(2): w = w - Vb[:j + 1].T @ (Vb[:j + 1] @ w)
        bj = float(w.norm())
        if j + 1 < MSL: Tm[j, j + 1] = Tm[j + 1, j] = bj; Vb[j + 1] = w / bj
        else: blast = bj
    thS, Ys = np.linalg.eigh(Tm); resS = np.abs(blast * Ys[-1]); order = np.argsort(-thS); thS, Ys, resS = thS[order], Ys[:, order], resS[order]
    conv = resS <= 0.1 * thS; nconv = int(conv.sum())
    log(f'== top of S: Lanczos {MSL} steps ({time.time() - t0:.0f}s), {nconv} Ritz pairs converged; top {thS[0]:.4g}; Ritz values above Lambda/8 / 16 / 32 / 64: '
        + ' / '.join(str(int((thS > lamS / f).sum())) + f' ({int(((thS > lamS / f) & conv).sum())} conv)' for f in (8, 16, 32, 64)))
    R['S_top'] = dict(theta=thS.tolist(), res=resS.tolist(), lamS=lamS)
    for k in STOPK:
        k = min(k, nconv); Vk = (torch.from_numpy(Ys[:, :k].T.copy()).float().to(DEV) @ Vb) if k else torch.zeros(0, n, device=DEV); thk = torch.from_numpy(thS[:k].copy()).float().to(DEV)
        Pk = (lambda x: x - Vk.T @ (Vk @ x)) if k else (lambda x: x); Sk = lambda x: Pk(S(Pk(x)))
        u = Pk(torch.randn(n, device=DEV, generator=gen)); u /= u.norm()
        for _ in range(15): w = Sk(u); lk = float(u @ w); u = w / w.norm()
        Lk = MARGIN * lk
        log(f'   k = {k}: top of the remaining S {lk:.4g} (was {lamS:.4g}), next removed theta {thS[k - 1] if k else float("nan"):.4g}')
        for f in SFAC:
            mu = Lk / f; t1 = time.time(); c0 = cntB[0]
            def apply(wv):
                out = C * cheb2(Sk, Lk, D, mu, Pk(wv))
                if k: out = out + Vk.T @ (C * (Vk @ wv) / thk)
                return out
            bulk = -Pj(T(apply(b)))
            row = evaluate(f'S-top k{k} mu=L/{f:g}', top + bulk, cntB[0] - c0, time.time() - t1); row.update(k=k, f=f, mu=mu, Lk=Lk, lamS0=lamS)
            for tag, X_ in (('B', XB[:NCB]), ('indep', XI)):
                Gx, _ = Gop(X_); bq = torch.randn(n, device=DEV, generator=gen); bq /= bq.norm(); est = float('nan')
                for _ in range(NPI):
                    w = Pj(T(apply(T(Pj(Gx(Pj(bq))))))); est = float(w.norm() / bq.norm()); bq = w / w.norm()
                row[f'a_top_{tag}'] = est; log(f'      largest step size on {tag}: {est:.3f}')
            R['arms'].append(row); json.dump(R, open(OUT, 'w'))
log(f'wrote {OUT} ({time.time() - t00:.0f}s)')
