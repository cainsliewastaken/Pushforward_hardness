"""TEST (2026-10-20; RKHS_FIBER.md 10.9): the lift that outlives gradient descent. Under GD a displacement relaxes by the linearised flow map
Phi_tau = exp(-tau H), H = grad^2 L = (2/N)(J^T J + M_r) the full loss Hessian (Prop. 29); the lift that survives tau is that of Phi_tau delta
(Theorem 12). DIRECTION at horizon tau: v_tau = top eigenvector of Phi_tau M_e^2 Phi_tau (power iteration, NPI steps); Phi_tau v by an ME-step
Lanczos of H from v (negative Ritz values weighted 1). MODE=pi: the floor direction of 10.6 (reference). Per run: the quadratic form v^T H v split
(Gauss-Newton / residual Hessian), kappa_0 = lambda_max(M_e^2 (4/N)) and kappa_tau, the fast share of J v, the loss cost of a T step; then
NCTRL SGD steps (lr LR, batch BS, the chunk-buffer stream of lift_sgd.py) from the state (control) and from the state + T v (lifted), scoring the
leverage of the FIXED e_S and the loss on S every SL steps: the survival curve lift(k) / lift(0).
PROJ=1 (10.11): the lift-preserving fitter, g' = g - max(0, <g, u>) u, u = grad ell^2(e) normalised, refreshed every PU steps, in both runs.
  python lift_horizon.py  (env SEED, CK, MODE=tau|pi, TAU, PROJ, PU, T, LR, BS, NCTRL, SL, NB, NS, MS, MSP, ME, NPI, ML0, PASSES, GAM, NBUF, REPL, PSMOKE, OUT)"""
import os, sys, json, math, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, torch, torch.nn.functional as F
import lift_probe as LP
from lift_probe import K, DEV, log, net, params, flat, unflat, pairs, fwd, loss_on, grad_on, JT, Jv, Mv, set_w, lanczos_out, slow_part, lanczos_par, ritz, n
E = os.environ.get
MODE = E('MODE', 'tau'); TAU = float(E('TAU', 1.0)); T = float(E('T', 0.05)); LR = float(E('LR', 5e-3)); BS = int(E('BS', 128)); NCTRL = int(E('NCTRL', 200)); SL = int(E('SL', 10))
NB = int(E('NB', 16)); NS = int(E('NS', 64)); MS = int(E('MS', 32)); MSP = int(E('MSP', 48)); ME = int(E('ME', 20)); NPI = int(E('NPI', 6)); ML0 = int(E('ML0', 8)); PASSES = int(E('PASSES', 2)); GAM = float(E('GAM', 1e-3))
NBUF = int(E('NBUF', 8)); REPL = int(E('REPL', 100)); PROJ = int(E('PROJ', 0)); PU = int(E('PU', 10)); SMK = int(E('PSMOKE', 0))
if SMK: BS, NCTRL, SL, NB, NS, MS, MSP, ME, NPI, ML0, NBUF, REPL = 8, 20, 5, 4, 8, 6, 8, 5, 2, 3, 2, 10
CK = E('CK', 'soap:18000'); TAG = E('TAG', (f'{MODE}{TAU:g}' if MODE == 'tau' else 'pi') + ('_proj' if PROJ else '')); OUT = os.path.expandvars(E('OUT', f'$SCRATCH/kx_tests/lift_horizon_{CK.replace(":", "")}_s{K.SEED}_{TAG}{"_smoke" if SMK else ""}.json'))


def main():
    t00 = time.time(); kind_, step0 = CK.split(':')
    st = torch.load(os.path.expandvars(f'$SCRATCH/swin_long24/state/L_{kind_}_s{K.SEED}/state_{step0}.pt'), weights_only=False, map_location='cpu'); net.load_state_dict(st['net']); del st
    torch.backends.cuda.matmul.allow_tf32 = False; torch.backends.cudnn.allow_tf32 = False
    w0 = flat([p.detach().clone() for p in params])
    XS, YS = pairs(NS, 41); XS, YS = XS.to(DEV), YS.to(DEV); NSo = XS[0].numel() * NS; KopS = lambda u: (2 / NSo) * Jv(XS, JT(XS, u))
    rS = fwd(XS) - YS.flatten(); LS = lanczos_out(KopS, rS, MS); EgS = slow_part(LS, GAM * float(LS['th'].max())); eS = EgS / EgS.norm(); del LS
    def score():
        r = fwd(XS) - YS.flatten(); Je = JT(XS, eS); return dict(loss_S=float(r @ r) / NSo, ell2_eS=(2 / NSo) * float(Je @ Je), eS_r=float(eS @ r))
    # probe batch, held direction, operators
    X, Y = pairs(NB, 51); X, Y = X.to(DEV), Y.to(DEV); N = X[0].numel() * NB; Kop = lambda u: (2 / N) * Jv(X, JT(X, u))
    r = fwd(X) - Y.flatten(); L = lanczos_out(Kop, r, MS); top = float(L['th'].max()); gam = GAM * top; Eg = slow_part(L, gam); e = Eg / Eg.norm(); del L
    JTe = JT(X, e); ell2 = (2 / N) * float(JTe @ JTe); Me = lambda v: Mv(X, e, v)
    Gv = lambda v: (2 / N) * JT(X, Jv(X, v)); Mr = lambda v: (2 / N) * Mv(X, r, v); Hv = lambda v: Gv(v) + Mr(v)        # the full loss Hessian on the probe batch
    def fast_share(u): Lu = lanczos_out(Kop, u, MS); return float(Lu['tau'][Lu['th'] > gam].sum())
    def Phi(v, tau):                                                 # exp(-tau H) v by Lanczos from v; negative Ritz values weighted 1
        nv = float(v.norm()); Q = torch.zeros(ME, n, device=DEV); Q[0] = v / nv; Tm = np.zeros((ME, ME)); mm = ME
        for j in range(ME):
            w = Hv(Q[j]); Tm[j, j] = float(w @ Q[j])
            for _ in range(2): w = w - Q[:j + 1].T @ (Q[:j + 1] @ w)
            b_ = float(w.norm())
            if j + 1 < ME:
                if b_ < 1e-12: mm = j + 1; break
                Tm[j, j + 1] = Tm[j + 1, j] = b_; Q[j + 1] = w / b_
        th, S = np.linalg.eigh(Tm[:mm, :mm]); c = S @ (np.exp(-tau * np.maximum(th, 0.0)) * S[0]); return nv * (torch.from_numpy(c).float().to(DEV) @ Q[:mm])
    A0 = lambda v: (4 / N) * Me(Me(v))
    gen = torch.Generator(device=DEV); gen.manual_seed(5 + K.SEED); v0 = torch.randn(n, device=DEV, generator=gen); v0 /= v0.norm()
    kap0, vu = LP.power_top(A0, v0, NPI); log(f'== lift_horizon {CK} seed {K.SEED} {TAG}: probe {NB} pairs, top {top:.4g}, gamma {gam:.3g}, ell^2(e) {ell2:.3e}; kappa_0 = {kap0:.4g} (unconstrained); {time.time() - t00:.0f}s')
    R = dict(ck=CK, seed=K.SEED, tag=TAG, mode=MODE, tau=TAU, proj=PROJ, pu=PU, T=T, lr=LR, bs=BS, nctrl=NCTRL, nb=NB, ns=NS, ms=MS, msp=MSP, me=ME, npi=NPI, gam=gam, top=top, ell2=ell2, kappa_0=kap0, smoke=SMK)
    def save(): R['secs'] = time.time() - t00; json.dump(R, open(OUT, 'w'), default=float)
    if MODE == 'pi':
        def Kplus_fast(u):
            Lu = lanczos_out(Kop, u, MSP); th_ = Lu['th']; c = Lu['S'] @ (np.where(th_ > gam, 1.0 / np.maximum(th_, 1e-30), 0.0) * Lu['S'][0])
            return (2 / N) * JT(X, Lu['b0'] * (torch.from_numpy(c).float().to(DEV) @ Lu['Q']))
        Pi = lambda v: v - Kplus_fast(Jv(X, v)); A = lambda v: Pi((4 / N) * Me(Me(Pi(v))))
        thA, SA, resA, QA = lanczos_par(A, ML0, 11 + K.SEED); i = int(np.argmax(thA)); v = ritz(QA, SA, i); kap = float(thA[i]); del QA
        for _ in range(PASSES): v = Pi(v)
        v /= v.norm(); surv = (4 / N) * float(Me(v) @ Me(v))
    else:
        A = lambda v: Phi((4 / N) * Me(Me(Phi(v, TAU))), TAU)
        v = vu.clone(); kap = float('nan')
        for _ in range(NPI): w_ = A(v); kap = float(v @ w_); v = w_ / w_.norm()
        pv = Phi(v, TAU); surv = (4 / N) * float(Me(pv) @ Me(pv)); R['phi_norm'] = float(pv.norm())        # ||Phi_tau v||: the surviving fraction of the displacement
    Jv_ = Jv(X, v); a = float(Jv_ @ Jv_) / N; b = (2 / N) * float(r @ Jv_)
    if b > 0: v = -v; b = -b; Jv_ = -Jv_                                                                  # sign by the first-order loss change
    hG, hM = float(v @ Gv(v)), float(v @ Mr(v)); Mw = Me(v); lift_pred = (2 / N) * float((JTe + T * Mw) @ (JTe + T * Mw)) / ell2
    R.update(kappa=kap, kappa_surviving=surv, hess_GN=hG, hess_resid=hM, hess=hG + hM, a=a, b=b, cost_pred=b * T + a * T * T, fast_share_Jv=fast_share(Jv_), lift_pred_probe=lift_pred, cos_v_unconstrained=float(abs(v @ vu)))
    log(f'   direction {TAG}: kappa {kap:.4g} (= {kap / kap0:.3g} kappa_0), surviving capacity (4/N)||M_e Phi v||^2 = {surv:.4g} (= {surv / kap0:.3g} kappa_0); v^T H v = {hG + hM:+.4g} (Gauss-Newton {hG:.4g}, residual Hessian {hM:+.4g}); '
        f'predicted lifetime 1/(lr v^T H v) = {1 / (LR * max(hG + hM, 1e-9)):.0f} steps; fast share of J v {R["fast_share_Jv"]:.3f}; cost of {T}: {b * T + a * T * T:+.3e} (linear {b * T:+.2e}, quadratic {a * T * T:.2e}); lift on the probe predicted x{lift_pred:.3f}; {time.time() - t00:.0f}s'); save()
    # training stream and the two runs
    CH = K.CH; XB = torch.empty(NBUF * CH, 256, 256); YB = torch.empty(NBUF * CH, 256, 256); order = np.random.default_rng([4242, K.SEED]).permutation(K.starts)
    def load_chunk(j, k):
        c0 = int(order[k % len(order)]); fr = (torch.from_numpy(np.asarray(K.om[c0:c0 + CH + K.LEAD], dtype=np.float32)) - K.TM) / K.TS
        XB[j * CH:(j + 1) * CH] = fr[:CH]; YB[j * CH:(j + 1) * CH] = (fr[K.LEAD:] - fr[:-K.LEAD]) / K.YSC
    for j in range(NBUF): load_chunk(j, j)
    def run(tag, v_step):
        set_w(w0)
        if v_step is not None:
            with torch.no_grad():
                for p, x in zip(params, unflat(v_step)): p.add_(T * x)
        bgen = torch.Generator(device='cpu'); bgen.manual_seed(1000 + K.SEED); nxt = [NBUF]; slot = [0]; curve = [dict(step=0, **score())]; proj = dict(u=None, removed=0.0, norm2=0.0, hits=0)
        for step in range(1, NCTRL + 1):
            if step % REPL == 0: load_chunk(slot[0], nxt[0]); nxt[0] += 1; slot[0] = (slot[0] + 1) % NBUF
            idx = torch.randint(0, NBUF * CH, (BS,), generator=bgen); Xb, Yb = XB[idx].to(DEV)[:, None], YB[idx].to(DEV)[:, None]
            torch.backends.cuda.matmul.allow_tf32 = True; torch.backends.cudnn.allow_tf32 = True; g = grad_on(Xb, Yb); torch.backends.cuda.matmul.allow_tf32 = False; torch.backends.cudnn.allow_tf32 = False
            if PROJ:                                                    # LIFT-PRESERVING FITTER (10.11): remove the component of g along grad ell^2(e) when it would lower the leverage of e
                if step % PU == 1 or PU == 1: u_ = Me(JT(X, e)); u_ /= u_.norm(); proj['u'] = u_
                gu = float(g @ proj['u'])
                if gu > 0: g = g - gu * proj['u']; proj['removed'] += gu * gu; proj['hits'] += 1
                proj['norm2'] += float(g @ g) + (gu * gu if gu > 0 else 0.0)
            with torch.no_grad():
                for p, x in zip(params, unflat(g)): p.sub_(LR * x)
            if step % SL == 0: curve.append(dict(step=step, **score()))
        if PROJ: R[f'proj_{tag}'] = dict(removed_share=proj['removed'] / max(proj['norm2'], 1e-30), hits=proj['hits'], steps=NCTRL); log(f'   {tag}: projection removed {proj["removed"] / max(proj["norm2"], 1e-30):.4f} of ||g||^2 on {proj["hits"]} of {NCTRL} steps')
        log(f'   {tag}: ' + ' '.join(f"{c['step']}:{c['ell2_eS']:.3e}/{c['loss_S']:.3e}" for c in curve[::max(1, len(curve) // 8)]) + f'; {time.time() - t00:.0f}s'); return curve
    R['control'] = run('control', None); save(); R['lifted'] = run('lifted', v); save()
    c0, l0 = R['control'], R['lifted']; base = c0[0]['ell2_eS']; gain0 = l0[0]['ell2_eS'] - base
    R['survival'] = [dict(step=lc['step'], lift_ratio=(lc['ell2_eS'] - cc['ell2_eS']) / gain0 if gain0 > 0 else float('nan'), lev_ratio=lc['ell2_eS'] / cc['ell2_eS'], loss_ratio=lc['loss_S'] / cc['loss_S']) for lc, cc in zip(l0, c0)]
    log(f'   survival of the lift (lifted - control) / initial gain: ' + ' '.join(f"{s['step']}:{s['lift_ratio']:.2f}" for s in R['survival']) + f'; loss lifted/control at the end {R["survival"][-1]["loss_ratio"]:.3f}; initial lift of e_S x{l0[0]["ell2_eS"] / base:.3f}')
    set_w(w0); save(); log(f'wrote {OUT} ({time.time() - t00:.0f}s)')


if __name__ == '__main__':
    main()
