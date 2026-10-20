"""TEST (2026-10-19; paper/notes/LIFT_STEP.md section 12): does the lift compound across stages?

LIFT_STEP 8 measured one lift step: x1.17 / x1.41 on the leverage of the held direction e at the second-order radius, against a x4
threshold set for a single step. Section 11 found the gradient's own per-step lift (x1.3) sums to nothing over 18,000 SOAP steps,
because the Jacobian changes of alternating steps cancel (Theorem 12: the net lift is M_e times the net displacement). A direction
held consistently across stages would not cancel; whether it compounds was never tested. This script runs cycles from a stored
checkpoint, with no SOAP and no Euler bounce:
    fit:  NF exact kernel steps of the stage, G d = -g on a fresh batch of NFB pairs solved by NCG conjugate-gradient iterations (the
          Gauss-Newton step: the batch's top Krylov directions exactly, the rest partially, no stored basis, no Euler overshoot), the
          step halved while its stage error on 4 pairs exceeds RHO (a first version with a plain gradient step on the deflated bulk
          diverged in the smoke: whatever the stored basis leaks of the top gets a step ~100x too large);
    lift: one step  t w  with w the eigenvector of largest |eigenvalue| of P M_e P (P = I - U U^T, U = the stored converged top modes of G,
          basis_repro set A, refreshed by Rayleigh-Ritz every REFRESH cycles on 8 pairs; Lanczos ML steps at cycle 0, then
          NPI warm-started power iterations), projected against the gradient (first-order loss change zero), sign by the lift
          quartic at cycle 0 and afterwards by the sign that continues the displacement of J^T e (SIGN=lev: sign <M_e w, J^T e>; the
          smoke showed that the loss-preferred sign flips after the first lift and undoes it, the cancellation of section 11 reborn;
          SIGN=loss keeps the loss's choice), t = T0 halved while the second-order stage error exceeds RHO.
The held direction e is FIXED at cycle 0 (the Krylov-slow part of B's residual at gamma GAM x top), so that the leverage tracked is the
length of the gradient of the one scalar phi = <e, f(theta)> (THEORY 25). Per cycle: leverage of e on B before / after the lift / after
the fit (and the stage identity's prediction), the residual along e <e, r_B>, the loss on B / I / H, the leverage of I's own fixed
slow direction (transfer), cos(w_k, w_{k-1}) and cos(w_k, w_0) (does the lift direction persist?), the top of G (every TOPEVERY cycles),
and with SPEC the slow share of B's residual. LIFT=0 runs the same cycles without the lift step (the control, same fit batches).
  python lift_compound.py  (env SEED, CK, NC, NF, NCG, RHO, T0, SIGN, NPI, ML, REFRESH, GAM, MS, NB, NI, NH, NFB, LIFT, SPEC, TOPEVERY, UDEV, OUT)"""
import os, sys, math, json, time
import numpy as np, torch, torch.nn.functional as F
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lift_probe as LP
from lift_probe import K, DEV, log, net, params, flat, unflat, pairs, fwd, loss_on, grad_on, JT, Jv, Mv, f2, set_w, lanczos_out, slow_part, shares, lanczos_par, ritz, power_top, n
E = os.environ.get
NC = int(E('NC', 30)); NF = int(E('NF', 5)); NCG = int(E('NCG', 10)); RHO = float(E('RHO', 0.1)); T0 = float(E('T0', 0.01))
NPI = int(E('NPI', 8)); ML = int(E('ML', 20)); REFRESH = int(E('REFRESH', 10)); GAM = float(E('GAM', 1e-3)); MS = int(E('MS', 48)); NB = int(E('NB', 32)); NI = int(E('NI', 32)); NH = int(E('NH', 128))
NFB = int(E('NFB', 32)); LIFT = int(E('LIFT', 1)); SIGN = E('SIGN', 'lev'); SPEC = int(E('SPEC', 5)); TOPEVERY = int(E('TOPEVERY', 5)); UDEV = E('UDEV', 'cuda'); SMK = int(E('PSMOKE', 0))
if SMK: NC, NF, NCG, ML, MS, NB, NI, NH, NFB, NPI, SPEC, TOPEVERY = 2, 2, 4, 6, 8, 4, 4, 8, 4, 2, 1, 1
CK = LP.CK; BASIS = LP.BASIS
OUT = os.path.expandvars(E('OUT', f'$SCRATCH/kx_tests/lift_compound_{CK.replace(":", "")}_s{K.SEED}_{"lift" if LIFT else "ctrl"}{"_smoke" if SMK else ""}.json'))


def main():
    t00 = time.time(); kind_, step = CK.split(':')
    st = torch.load(os.path.expandvars(f'$SCRATCH/swin_long24/state/L_{kind_}_s{K.SEED}/state_{step}.pt'), weights_only=False, map_location='cpu')
    net.load_state_dict(st['net']); del st; w0 = flat([p.detach().clone() for p in params])
    XB, YB = pairs(NB, 21); XI, YI = pairs(NI, 22); XH, YH = pairs(NH, 23); XB, YB, XI, YI = XB.to(DEV), YB.to(DEV), XI.to(DEV), YI.to(DEV)
    N = XB[0].numel() * NB; NI_ = XI[0].numel() * NI
    Kop = lambda X: (lambda u: (2 / X[0].numel() / len(X)) * Jv(X, JT(X, u)))
    Gop = lambda X: (lambda v: (2 / X[0].numel() / len(X)) * JT(X, Jv(X, v)))
    R = dict(ck=CK, seed=K.SEED, lift=LIFT, nc=NC, nf=NF, ncg=NCG, rho=RHO, t0=T0, npi=NPI, ml=ML, refresh=REFRESH, gam=GAM, ms=MS, nb=NB, ni=NI, nh=NH, nfb=NFB, smoke=SMK, cycles=[])
    def save(): R['secs'] = time.time() - t00; json.dump(R, open(OUT, 'w'), default=float)
    log(f'== lift_compound {CK} seed {K.SEED} {"LIFT" if LIFT else "CONTROL"}: {NC} cycles x ({NF} GN-CG fit steps [{NCG} iterations, rho {RHO}] + {"one lift step [t0 " + str(T0) + "]" if LIFT else "no lift"}); B {NB}, I {NI}, H {NH}, fit batch {NFB}')

    # ---- the stored top modes (deflation for the lift direction, the exact part of the fit step)
    dU = torch.load(BASIS, weights_only=False); thU = torch.as_tensor(dU['th']); resU = torch.as_tensor(dU['res']); keep = (thU >= 1.0) & (resU <= 0.1 * thU)
    U = dU['V'][torch.nonzero(keep).flatten()].float().to(UDEV); U /= U.norm(dim=1, keepdim=True); th = thU[keep].float().to(UDEV); del dU
    if SMK: U = U[:8]; th = th[:8]
    log(f'   {U.shape[0]} stored top modes (theta {float(th.min()):.3g} .. {float(th.max()):.4g}) on {UDEV}')
    def Pd(v): return v - (U.T @ (U @ v.to(UDEV))).to(DEV)
    def refresh_top(X):                                               # Rayleigh-Ritz in span(U) at the current weights (hybrid_top.refresh_top)
        nonlocal U, th
        W = torch.zeros_like(U)
        for i in range(U.shape[0]): W[i] = Gop(X)(U[i].to(DEV)).to(UDEV)
        M = U @ W.T; M = 0.5 * (M + M.T); t_, Q = torch.linalg.eigh(M.double()); U = (Q.float().T @ U); th = t_.float().clamp_min(1e-3); del W

    # ---- the held direction e on B (fixed), I's own (fixed); the residual's spectral measure
    f0 = fwd(XB); r = f0 - YB.flatten(); LB = lanczos_out(Kop(XB), r, MS); top0 = float(LB['th'].max())
    Eg = slow_part(LB, GAM * top0); e = Eg / Eg.norm(); share0 = float(Eg @ Eg) / float(r @ r)
    rI = fwd(XI) - YI.flatten(); LI = lanczos_out(Kop(XI), rI, MS); EgI = slow_part(LI, GAM * float(LI['th'].max())); eI = EgI / EgI.norm()
    def leverage(X, N_, ev): J_ = JT(X, ev); return (2 / N_) * float(J_ @ J_), J_
    ell2_0, JTe = leverage(XB, N, e); ellI2_0, _ = leverage(XI, NI_, eI)
    gen = torch.Generator(device=DEV); gen.manual_seed(77 + K.SEED); v0 = torch.randn(n, device=DEV, generator=gen); v0 /= v0.norm()
    lamtop, vtop = power_top(Gop(XB), v0, 10)
    R['start'] = dict(loss_B=float(F.mse_loss(f0, YB.flatten())), loss_I=loss_on(XI, YI), loss_H=loss_on(XH, YH), top_B=top0, held_share=share0, ell2=ell2_0, ellI2=ellI2_0,
                      e_r=float(e @ r), shares_below=shares(LB, top0), lamtop=lamtop)
    log(f'   start: loss B {R["start"]["loss_B"]:.5e} I {R["start"]["loss_I"]:.5e} H {R["start"]["loss_H"]:.5e}; top {top0:.4g}; held share {share0:.3f}, leverage {ell2_0:.3e} (I {ellI2_0:.3e}); <e, r> {float(e @ r):+.4e}; {time.time() - t00:.0f}s'); save()

    # ---- the fit step: the exact kernel step of the stage, G d = -g on the fit batch by NCG conjugate-gradient iterations (no stored
    #      basis, no Euler overshoot: CG fits the batch's top Krylov directions exactly and the rest partially), scaled down by the guard
    def fit_step(key):
        Xf, Yf = pairs(NFB, key); Xf, Yf = Xf.to(DEV), Yf.to(DEV); g = grad_on(Xf, Yf); Gf = Gop(Xf)
        d = torch.zeros_like(g); rr = -g; pq = rr.clone(); rs = float(rr @ rr); rs0 = rs
        for _ in range(NCG):
            Gp = Gf(pq); a = rs / float(pq @ Gp); d += a * pq; rr -= a * Gp; rsn = float(rr @ rr); pq = rr + (rsn / rs) * pq; rs = rsn
        base = flat([p.detach() for p in params]); s = 1.0; rho = float('nan'); nh = 0; Xg = Xf[:4]; fb = fwd(Xg); Jd = Jv(Xg, d)
        for _ in range(5):                                               # stage-error guard on 4 pairs: halve the step while rho > RHO
            set_w(base + s * d); fa = fwd(Xg); rho = float((fa - fb - s * Jd).norm() / (s * Jd.norm()).clamp_min(1e-30))
            if rho <= RHO or nh >= 4: break
            s *= 0.5; nh += 1
        cg = U @ g.to(UDEV)
        return dict(loss_f=float(F.mse_loss(fa, Yf[:4].flatten())), rho=rho, s=s, step_norm=float(s * d.norm()), cg_residual=math.sqrt(rs / rs0), grad_top_share=float(cg @ cg) / float(g @ g))

    # ---- the lift direction
    w_prev = None; w_first = None
    def lift_direction(ghat):
        nonlocal w_prev, w_first
        Mop = lambda v: Pd(Mv(XB, e, Pd(v)))
        if w_prev is None:
            thM, SM, resM, QM = lanczos_par(Mop, ML, 11 + K.SEED); i = int(np.argmax(np.abs(thM))); w = ritz(QM, SM, i); m1 = float(thM[i]); del QM
        else:
            m1, w = power_top(Mop, w_prev, NPI)
        w /= w.norm(); cos_g = float(w @ ghat); w = w - cos_g * ghat; w /= w.norm()
        rec = dict(m1=m1, cos_w_grad_before=cos_g, cos_w_prev=(float(abs(w @ w_prev)) if w_prev is not None else 1.0), cos_w_first=(float(abs(w @ w_first)) if w_first is not None else 1.0))
        w_prev = w.clone()
        if w_first is None: w_first = w.clone()
        return w, rec

    def lift_step(cyc):
        base = flat([p.detach() for p in params]); fb = fwd(XB); rb = fb - YB.flatten(); g = grad_on(XB, YB); ghat = g / g.norm()
        w, rec = lift_direction(ghat); Jw = Jv(XB, w); fww = f2(XB, w, w); Mw = Mv(XB, e, w)
        c1, c2, c3, c4 = 2 * float(rb @ Jw) / N, (float(Jw @ Jw) + float(rb @ fww)) / N, float(Jw @ fww) / N, float(fww @ fww) / 4 / N
        Lq = lambda t: c1 * t + c2 * t ** 2 + c3 * t ** 3 + c4 * t ** 4
        J0 = JT_cache['J']; cosMJ = float(Mw @ J0) / float(Mw.norm() * J0.norm()); sg_loss = +1 if Lq(T0) <= Lq(-T0) else -1
        sg = (int(np.sign(cosMJ)) if (SIGN == 'lev' and abs(cosMJ) > 0.02) else sg_loss); t = T0; rho2 = float('nan'); nh = 0   # continue the displacement of J^T e, not the loss's preference
        for _ in range(5):                                               # second-order stage error at t: halve while > RHO
            lin = sg * t * Jw; quad = lin + 0.5 * t * t * fww; set_w(base + sg * t * w); fa = fwd(XB); d = fa - fb
            rho2 = float((d - quad).norm() / quad.norm()); rho1 = float((d - lin).norm() / lin.norm())
            if rho2 <= RHO or nh >= 4: break
            t *= 0.5; nh += 1
        J1 = JT(XB, e); ell2_after = (2 / N) * float(J1 @ J1); pred = (2 / N) * float((J0 + sg * t * Mw) @ (J0 + sg * t * Mw))
        rec.update(sign=sg, sign_loss=sg_loss, t=t, halvings=nh, rho1=rho1, rho2=rho2, quartic=[c1, c2, c3, c4], dloss_quartic=Lq(sg * t), dloss_quartic_other_sign=Lq(-sg * t), loss_B_before=float(F.mse_loss(fb, YB.flatten())), loss_B_after=float(F.mse_loss(fa, YB.flatten())),
                   norm_Mw=float(Mw.norm()), ell2_before=(2 / N) * float(J0 @ J0), ell2_after=ell2_after, ell2_predicted=pred, cos_Mw_JTe=cosMJ)
        JT_cache['J'] = J1
        return rec
    JT_cache = dict(J=JTe)

    # ---- the cycles
    for cyc in range(NC):
        tc = time.time(); rec = dict(cycle=cyc)
        if REFRESH and cyc % REFRESH == 0 and cyc > 0:
            refresh_top(XB[:min(NB, 8)]); rec['refreshed'] = True; rec['th_max'] = float(th.max()); rec['th_min'] = float(th.min())
        if LIFT:
            rec['lift'] = lift_step(cyc)
            L = rec['lift']; log(f'   cycle {cyc} lift: m1 {L["m1"]:+.4g}, cos(w, w_prev) {L["cos_w_prev"]:.3f}, cos(w, w_0) {L["cos_w_first"]:.3f}, cos(Mw, JTe) {L["cos_Mw_JTe"]:+.3f}, t {L["sign"]:+d} x {L["t"]:.4g} (loss sign {L["sign_loss"]:+d}; rho2 {L["rho2"]:.3g}, {L["halvings"]} halvings); '
                                  f'leverage {L["ell2_before"]:.3e} -> {L["ell2_after"]:.3e} (x{L["ell2_after"] / L["ell2_before"]:.3f}; predicted {L["ell2_predicted"]:.3e}); loss B {L["loss_B_before"]:.5e} -> {L["loss_B_after"]:.5e}')
        fits = [fit_step(1000 + 100 * cyc + k) for k in range(NF)]
        rec['fit'] = dict(loss_f_last=fits[-1]['loss_f'], rho_max=max(f_['rho'] for f_ in fits), s_min=min(f_['s'] for f_ in fits), step_norm_mean=float(np.mean([f_['step_norm'] for f_ in fits])),
                          cg_residual_mean=float(np.mean([f_['cg_residual'] for f_ in fits])), grad_top_share_mean=float(np.mean([f_['grad_top_share'] for f_ in fits])))
        fB = fwd(XB); rB = fB - YB.flatten(); ell2, J_ = leverage(XB, N, e); JT_cache['J'] = J_; ellI2, _ = leverage(XI, NI_, eI)
        rec.update(loss_B=float(F.mse_loss(fB, YB.flatten())), loss_I=loss_on(XI, YI), loss_H=loss_on(XH, YH), ell2=ell2, ellI2=ellI2, e_r=float(e @ rB),
                   disp=float((flat([p.detach() for p in params]) - w0).norm()), JTe_disp=float((J_ - JTe).norm()), JTe_norm=float(J_.norm()))
        if TOPEVERY and cyc % TOPEVERY == TOPEVERY - 1: lamtop, vtop = power_top(Gop(XB), vtop, 5); rec['lamtop'] = lamtop
        if SPEC and cyc % SPEC == SPEC - 1:
            LBc = lanczos_out(Kop(XB), rB, MS); topc = float(LBc['th'].max()); Egc = slow_part(LBc, GAM * top0); rec['held_share'] = float(Egc @ Egc) / float(rB @ rB); rec['top_B'] = topc
            rec['shares_below'] = shares(LBc, top0); rec['cos_e_slow'] = float(abs(e @ Egc) / Egc.norm())
        rec['secs'] = time.time() - tc; R['cycles'].append(rec); save()
        log(f'   cycle {cyc} end: loss B {rec["loss_B"]:.5e} I {rec["loss_I"]:.5e} H {rec["loss_H"]:.5e}; leverage of e {ell2:.3e} (x{ell2 / ell2_0:.3f} of start; I x{ellI2 / ellI2_0:.3f}); <e, r> {rec["e_r"]:+.4e}; '
            f'fit rho max {rec["fit"]["rho_max"]:.3g} s min {rec["fit"]["s_min"]:.3g} |d| {rec["fit"]["step_norm_mean"]:.3g} cg res {rec["fit"]["cg_residual_mean"]:.3g}, top share of g {rec["fit"]["grad_top_share_mean"]:.3f}; |theta - theta_0| {rec["disp"]:.3g}; '
            + (f'top {rec["lamtop"]:.4g}; ' if 'lamtop' in rec else '') + (f'held share {rec["held_share"]:.3f} cos(e, slow) {rec["cos_e_slow"]:.3f}; ' if 'held_share' in rec else '') + f'{rec["secs"]:.0f}s')
    set_w(w0); log(f'wrote {OUT} ({time.time() - t00:.0f}s)')


if __name__ == '__main__':
    main()
