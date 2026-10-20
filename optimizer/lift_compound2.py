"""TEST (2026-10-20; paper/notes/RKHS_FIBER.md 10, definitions and predictions P1-P4 written there before this ran).

Cycles from a stored checkpoint. LIFT=1: per cycle one MOVE (t v_hat: v_hat = (delta + y)/|delta + y|, delta the unit top eigenvector of
P M_{e0}^2 P with P the projector onto the parameters below the head, y the least-squares head compensation, sign continuing the
displacement of J^T e0, |t| = the second-order radius t_2 from a scan), then NF FIT STEPS (10-iteration CG Gauss-Newton step on a fresh
NFB-pair batch, stage-error guard), then one SLOW STEP (-t u, u = J^T a / |J^T a|, a = gamma (K + gamma)^-2 r from a fresh Lanczos at the
current state; t = -c_1 / 2 c_2 from the quadratic model, halved while the first-order stage error > RHO). LIFT=0: the same without the move.
e0 = the slow part of B's residual at cycle 0, FIXED. Per cycle: the leverage of e0 before / after the move / after the fit steps / after
the slow step (and the move's first-order prediction), the returned fraction, <e0, r_B>, the slow step's predicted and realised loss
change and drain of <e0, r>, the leverage of I's fixed slow direction, the losses on B / I / H, cos(delta_k, delta_{k-1}), the slow share of
r_B, the top of G every TOPEVERY cycles. Weights are not restored between cycles.
  python lift_compound2.py  (env SEED, CK, NC, NF, NCG, RHO, NPI, NCGH, TS, TMAX, GAM, MS, NB, NI, NH, NFB, LIFT, TOPEVERY, PSMOKE, OUT)"""
import os, sys, math, json, time
import numpy as np, torch, torch.nn.functional as F
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lift_probe as LP
from lift_probe import K, DEV, log, net, params, flat, pairs, fwd, loss_on, grad_on, JT, Jv, Mv, f2, set_w, lanczos_out, slow_part, shares, power_top, cross, n
E = os.environ.get
NC = int(E('NC', 10)); NF = int(E('NF', 5)); NCG = int(E('NCG', 10)); RHO = float(E('RHO', 0.1)); NPI = int(E('NPI', 8)); NCGH = int(E('NCGH', 30)); TS = int(E('TS', 12)); TMAX = float(E('TMAX', 0.4))
GAM = float(E('GAM', 1e-3)); MS = int(E('MS', 48)); NB = int(E('NB', 16)); NI = int(E('NI', 16)); NH = int(E('NH', 128)); NFB = int(E('NFB', 32)); LIFT = int(E('LIFT', 1)); TOPEVERY = int(E('TOPEVERY', 5)); SMK = int(E('PSMOKE', 0))
if SMK: NC, NF, NCG, NPI, NCGH, TS, MS, NB, NI, NH, NFB, TOPEVERY = 2, 2, 4, 2, 4, 4, 8, 4, 4, 8, 4, 1
CK = LP.CK; OUT = os.path.expandvars(E('OUT', f'$SCRATCH/kx_tests/lift_compound2_{CK.replace(":", "")}_s{K.SEED}_{"lift" if LIFT else "ctrl"}{"_smoke" if SMK else ""}.json'))
sizes = [p.numel() for p in params]; offs = np.cumsum([0] + sizes); P_BELOW = int(offs[len(sizes) - 1])   # the head is the last tensor


def main():
    t00 = time.time(); kind_, step = CK.split(':')
    st = torch.load(os.path.expandvars(f'$SCRATCH/swin_long24/state/L_{kind_}_s{K.SEED}/state_{step}.pt'), weights_only=False, map_location='cpu'); net.load_state_dict(st['net']); del st
    w0 = flat([p.detach().clone() for p in params])
    XB, YB = pairs(NB, 21); XI, YI = pairs(NI, 22); XH, YH = pairs(NH, 23); XB, YB, XI, YI = XB.to(DEV), YB.to(DEV), XI.to(DEV), YI.to(DEV)
    N = XB[0].numel() * NB; NI_ = XI[0].numel() * NI
    Kop = lambda X: (lambda u: (2 / X[0].numel() / len(X)) * Jv(X, JT(X, u)))
    Gop = lambda X: (lambda v: (2 / X[0].numel() / len(X)) * JT(X, Jv(X, v)))
    mb = torch.zeros(n, device=DEV); mb[:P_BELOW] = 1.0; mh = 1.0 - mb
    # e0 and e_I, fixed
    f0 = fwd(XB); r = f0 - YB.flatten(); LB = lanczos_out(Kop(XB), r, MS); top0 = float(LB['th'].max()); gam = GAM * top0
    Eg = slow_part(LB, gam); e0 = Eg / Eg.norm(); share0 = float(Eg @ Eg) / float(r @ r)
    rI = fwd(XI) - YI.flatten(); LI = lanczos_out(Kop(XI), rI, MS); EgI = slow_part(LI, GAM * float(LI['th'].max())); eI = EgI / EgI.norm()
    def lev(X, N_, ev): J_ = JT(X, ev); return (2 / N_) * float(J_ @ J_), J_
    ell2_0, JTe = lev(XB, N, e0); ellI2_0, _ = lev(XI, NI_, eI)
    gen = torch.Generator(device=DEV); gen.manual_seed(5 + K.SEED); v0 = torch.randn(n, device=DEV, generator=gen); v0 /= v0.norm()
    lamtop, vtop = power_top(Gop(XB), v0, 10)
    R = dict(ck=CK, seed=K.SEED, lift=LIFT, nc=NC, nf=NF, ncg=NCG, rho=RHO, npi=NPI, ncgh=NCGH, gam=gam, ms=MS, nb=NB, ni=NI, nh=NH, nfb=NFB, smoke=SMK,
             start=dict(loss_B=float(F.mse_loss(f0, YB.flatten())), loss_I=loss_on(XI, YI), loss_H=loss_on(XH, YH), top_B=top0, slow_share=share0, ell2=ell2_0, ellI2=ellI2_0, e_r=float(e0 @ r), lamtop=lamtop), cycles=[])
    def save(): R['secs'] = time.time() - t00; json.dump(R, open(OUT, 'w'), default=float)
    log(f'== lift_compound2 {CK} seed {K.SEED} {"LIFT" if LIFT else "CONTROL"}: {NC} cycles x ({"move + " if LIFT else ""}{NF} CG-{NCG} fit steps + 1 twice-filtered slow step); B {NB} I {NI} H {NH}; '
        f'top {top0:.4g}, gamma {gam:.3g}; slow share {share0:.3f}; leverage of e0 {ell2_0:.3e} (I {ellI2_0:.3e}); <e0, r> {float(e0 @ r):+.4e}; loss B {R["start"]["loss_B"]:.4e} I {R["start"]["loss_I"]:.4e} H {R["start"]["loss_H"]:.4e}; {time.time() - t00:.0f}s'); save()
    Me = lambda v: Mv(XB, e0, v)
    state = dict(delta_prev=None, JTe=JTe)

    def move():                                                        # the MOVE of RKHS_FIBER 10; returns its record; weights left displaced
        base = flat([p.detach() for p in params]); fb = fwd(XB); rb = fb - YB.flatten(); J0 = state['JTe']; ell2_b = (2 / N) * float(J0 @ J0)
        Mop2 = lambda v: mb * Me(Me(mb * v)); start = (mb * (state['delta_prev'] if state['delta_prev'] is not None else v0)); start /= start.norm()
        kappa, delta = power_top(Mop2, start, NPI); delta = mb * delta; delta /= delta.norm()
        cos_prev = float(abs(delta @ state['delta_prev'])) if state['delta_prev'] is not None else 1.0; state['delta_prev'] = delta.clone()
        Jd = Jv(XB, delta); rhs = -(mh * JT(XB, Jd)); Gup = lambda y: mh * JT(XB, Jv(XB, mh * y))
        y = torch.zeros_like(rhs); rr = rhs.clone(); pq = rr.clone(); rs = float(rr @ rr); rs0 = rs
        for _ in range(NCGH):
            Gp = Gup(pq); a_ = rs / max(float(pq @ Gp), 1e-30); y += a_ * pq; rr -= a_ * Gp; rsn = float(rr @ rr); pq = rr + (rsn / rs) * pq; rs = rsn
        v = delta + y; nv = float(v.norm()); vh = v / nv; Jw = Jv(XB, vh); fww = f2(XB, vh, vh); Mw = Me(vh)
        c1, c2, c3, c4 = 2 * float(rb @ Jw) / N, (float(Jw @ Jw) + float(rb @ fww)) / N, float(Jw @ fww) / N, float(fww @ fww) / 4 / N
        Lq = lambda t: c1 * t + c2 * t ** 2 + c3 * t ** 3 + c4 * t ** 4
        cosMJ = float(Mw @ J0) / float(Mw.norm() * J0.norm()); sg = int(np.sign(cosMJ)) if abs(cosMJ) > 0.02 else (+1 if Lq(TMAX) <= Lq(-TMAX) else -1)
        ts = np.geomspace(1e-3, TMAX, TS); rho2 = []
        for t in ts:
            set_w(base + sg * t * vh); ft = fwd(XB); quad = sg * t * Jw + 0.5 * t * t * fww; rho2.append(float((ft - fb - quad).norm() / quad.norm()))
        set_w(base); t2 = cross(ts, rho2, RHO); tl = t2 if math.isfinite(t2) else TMAX
        set_w(base + sg * tl * vh); f1 = fwd(XB); r1 = f1 - YB.flatten(); J1 = JT(XB, e0); ell2_a = (2 / N) * float(J1 @ J1); pred = (2 / N) * float((J0 + sg * tl * Mw) @ (J0 + sg * tl * Mw))
        state['JTe'] = J1
        rec = dict(kappa=kappa, cos_delta_prev=cos_prev, comp_norm_y_over_delta=float(y.norm()), comp_cg_residual=math.sqrt(rs / rs0), comp_resid_B=float(Jw.norm() * nv / Jd.norm()), vGv=(2 / N) * float(Jw @ Jw),
                   output_cost=float(Jw @ Jw) / N, feature_term=float(rb @ fww) / N, cos_Mw_JTe=cosMJ, sign=sg, t=tl, t2=t2, ell2_before=ell2_b, ell2_after=ell2_a, ell2_predicted=pred,
                   loss_B_before=float(F.mse_loss(fb, YB.flatten())), loss_B_after=float(F.mse_loss(f1, YB.flatten())), e_r_before=float(e0 @ rb), e_r_after=float(e0 @ r1))
        log(f'   move: cos(delta, prev) {cos_prev:.3f}; compensation |y|/|delta| {rec["comp_norm_y_over_delta"]:.3g}, output change left {rec["comp_resid_B"]:.3f}; 2c_2 {2 * c2:.3e} (output cost {rec["output_cost"]:.3e}, feature term {rec["feature_term"]:+.3e}); '
            f'cos(M v, J^T e0) {cosMJ:+.3f}; t {sg:+d} x {tl:.4g} (t_2 {t2:.3g}); leverage of e0 {ell2_b:.3e} -> {ell2_a:.3e} (x{ell2_a / ell2_b:.3f}; predicted x{pred / ell2_b:.3f}); loss B {rec["loss_B_before"]:.4e} -> {rec["loss_B_after"]:.4e}; <e0, r> {rec["e_r_before"]:+.3e} -> {rec["e_r_after"]:+.3e}')
        return rec

    def fit_step(key):                                                 # the FIT STEP of RKHS_FIBER 10
        Xf, Yf = pairs(NFB, key); Xf, Yf = Xf.to(DEV), Yf.to(DEV); g = grad_on(Xf, Yf); Gf = Gop(Xf)
        d = torch.zeros_like(g); rr = -g; pq = rr.clone(); rs = float(rr @ rr); rs0 = rs
        for _ in range(NCG):
            Gp = Gf(pq); a_ = rs / float(pq @ Gp); d += a_ * pq; rr -= a_ * Gp; rsn = float(rr @ rr); pq = rr + (rsn / rs) * pq; rs = rsn
        base = flat([p.detach() for p in params]); s = 1.0; rho = float('nan'); nh = 0; Xg = Xf[:4]; fb = fwd(Xg); Jd = Jv(Xg, d)
        for _ in range(5):
            set_w(base + s * d); fa = fwd(Xg); rho = float((fa - fb - s * Jd).norm() / (s * Jd.norm()).clamp_min(1e-30))
            if rho <= RHO or nh >= 4: break
            s *= 0.5; nh += 1
        return dict(rho=rho, s=s, step_norm=float(s * d.norm()), cg_residual=math.sqrt(rs / rs0))

    def slow_step():                                                   # the SLOW STEP of RKHS_FIBER 10: -t u, u = J^T a / |J^T a|, a = gamma (K + gamma)^-2 r
        base = flat([p.detach() for p in params]); fb = fwd(XB); rb = fb - YB.flatten(); L = lanczos_out(Kop(XB), rb, MS); topc = float(L['th'].max())
        c = L['S'] @ ((gam / (L['th'] + gam) ** 2) * L['S'][0]); a = L['b0'] * (torch.from_numpy(c).float().to(DEV) @ L['Q'])
        Egc = slow_part(L, gam); share = float(Egc @ Egc) / float(rb @ rb); cos_e0 = float(abs(e0 @ Egc) / Egc.norm())
        u = JT(XB, a); u /= u.norm(); Ju = Jv(XB, u); fuu = f2(XB, u, u)
        c1, c2 = 2 * float(rb @ Ju) / N, (float(Ju @ Ju) + float(rb @ fuu)) / N; tq = -c1 / (2 * c2) if c2 > 0 else -0.05 * np.sign(c1)
        pred_dL = -c1 * c1 / (4 * c2) if c2 > 0 else float('nan'); e0Ju = float(e0 @ Ju); pred_drain = tq * e0Ju
        LH0 = loss_on(XH, YH); t = tq; rho1 = float('nan'); nh = 0
        for _ in range(5):
            set_w(base + t * u); fa = fwd(XB); rho1 = float((fa - fb - t * Ju).norm() / (abs(t) * Ju.norm()))
            if rho1 <= RHO or nh >= 4: break
            t *= 0.5; nh += 1
        ra = fa - YB.flatten(); LH1 = loss_on(XH, YH)
        rec = dict(top_B=topc, slow_share=share, cos_e0_slow=cos_e0, uGu=(2 / N) * float(Ju @ Ju), c1=c1, c2=c2, t_quadratic=tq, t=t, halvings=nh, rho1=rho1, e0_Ju=e0Ju,
                   pred_dloss_B=pred_dL, real_dloss_B=float(F.mse_loss(fa, YB.flatten())) - float(F.mse_loss(fb, YB.flatten())), pred_drain=pred_drain, real_drain=float(e0 @ ra) - float(e0 @ rb),
                   loss_H_before=LH0, loss_H_after=LH1)
        log(f'   slow step: slow share {share:.3f} (cos with e0 {cos_e0:.3f}); u^T G u {rec["uGu"]:.3e}; c_1 {c1:+.3e} c_2 {c2:.3e}; t {t:+.4g} (quadratic {tq:+.4g}, {nh} halvings, rho_1 {rho1:.3g}); '
            f'loss B change predicted {pred_dL:+.3e} realised {rec["real_dloss_B"]:+.3e}; <e0, r> change predicted {pred_drain:+.3e} realised {rec["real_drain"]:+.3e} (<e0, J u> {e0Ju:+.3e}); loss H {LH0:.4e} -> {LH1:.4e}')
        return rec

    for cyc in range(NC):
        tc = time.time(); rec = dict(cycle=cyc)
        if LIFT: rec['move'] = move()
        fits = [fit_step(1000 + 100 * cyc + k) for k in range(NF)]
        rec['fit'] = dict(rho_max=max(f_['rho'] for f_ in fits), s_min=min(f_['s'] for f_ in fits), step_norm_mean=float(np.mean([f_['step_norm'] for f_ in fits])), cg_residual_mean=float(np.mean([f_['cg_residual'] for f_ in fits])))
        ell2_f, J_ = lev(XB, N, e0); rec['ell2_after_fit'] = ell2_f
        rec['slow'] = slow_step()
        fB = fwd(XB); rB = fB - YB.flatten(); ell2, J_ = lev(XB, N, e0); state['JTe'] = J_; ellI2, _ = lev(XI, NI_, eI)
        if LIFT:
            m = rec['move']; gain = m['ell2_after'] - m['ell2_before']; rec['returned_fraction'] = (m['ell2_after'] - ell2) / gain if gain > 0 else float('nan')
        rec.update(ell2=ell2, ellI2=ellI2, e_r=float(e0 @ rB), loss_B=float(F.mse_loss(fB, YB.flatten())), loss_I=loss_on(XI, YI), loss_H=loss_on(XH, YH), disp=float((flat([p.detach() for p in params]) - w0).norm()))
        if TOPEVERY and cyc % TOPEVERY == TOPEVERY - 1: lamtop, vtop = power_top(Gop(XB), vtop, 5); rec['lamtop'] = lamtop
        rec['secs'] = time.time() - tc; R['cycles'].append(rec); save()
        log(f'   cycle {cyc} end: leverage of e0 {ell2:.3e} (x{ell2 / ell2_0:.3f} of start' + (f'; after the move x{rec["move"]["ell2_after"] / ell2_0:.3f}, after the fit x{ell2_f / ell2_0:.3f}; returned fraction {rec["returned_fraction"]:.3f}' if LIFT else f'; after the fit x{ell2_f / ell2_0:.3f}') +
            f'); I x{ellI2 / ellI2_0:.3f}; <e0, r> {rec["e_r"]:+.4e}; loss B {rec["loss_B"]:.4e} I {rec["loss_I"]:.4e} H {rec["loss_H"]:.4e}; fit rho max {rec["fit"]["rho_max"]:.3g} s min {rec["fit"]["s_min"]:.3g}; |theta - theta_0| {rec["disp"]:.3g}; ' + (f'top {rec["lamtop"]:.4g}; ' if 'lamtop' in rec else '') + f'{rec["secs"]:.0f}s')
    set_w(w0); log(f'wrote {OUT} ({time.time() - t00:.0f}s)')


if __name__ == '__main__':
    main()
