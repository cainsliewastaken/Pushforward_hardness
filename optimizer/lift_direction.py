"""MEASUREMENT (2026-10-20; paper/notes/LIFT_OBJECTIVE.md): where does the lift part of the held rough error's gradient live in G's spectrum?

The held rough error H_gamma = (1/N) ||E_gamma||^2, E_gamma = gamma (K + gamma)^-1 E, has the gradient (LIFT_OBJECTIVE 2)
    grad H = (2/N) [ gamma J^T a  -  (2/N) (M_a J^T E_gamma + M_{E_gamma} J^T a) ],   a = (K + gamma)^-1 E_gamma,
an error part (fit the slow residual) and a lift part (the steepest ascent of the slow residual's leverage). A displacement along the
lift part survives the cooldown only where the loss is flatter than the leverage it creates (LIFT_STEP 12: the fit reverses a
displacement at the rate of the loss curvature along it, lambda_d, while e is fitted at ell^2; survival needs lambda_d << ell^2).
So the question is the spectral measure of the lift part u in G: how much of ||u||^2 lies below lambda = ell^2(e) ~ 1e-2, below 1e-1, 1, 10.
Lanczos on G from u (MG steps, Ritz measure, as lift_probe's shares); the same for the gradient g, for the error part, and for the
Q-direction w of section 8 (the extreme eigenvector of P M_e P) for reference. Also reported: ||u||, the ascent rate per unit length
(4/N) ||u|| against the leverage, cos(u, g), and the gain needed for a 10 % lift per stage at the Taylor radius T2.
  python lift_direction.py  (env SEED, CK, NB, MS, GAM, MG, T2, PSMOKE, OUT)"""
import os, sys, math, json, time
import numpy as np, torch
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lift_probe as LP
from lift_probe import K, DEV, log, net, params, flat, pairs, fwd, grad_on, JT, Jv, Mv, lanczos_out, slow_part, lanczos_par, ritz, n
E = os.environ.get
NB = int(E('NB', 32)); MS = int(E('MS', 48)); GAM = float(E('GAM', 1e-3)); MG = int(E('MG', 48)); T2 = float(E('T2', 0.02)); ML = int(E('ML', 20)); SMK = int(E('PSMOKE', 0))
if SMK: NB, MS, MG, ML = 4, 8, 8, 6
CK = LP.CK; OUT = os.path.expandvars(E('OUT', f'$SCRATCH/kx_tests/lift_direction_{CK.replace(":", "")}_s{K.SEED}{"_smoke" if SMK else ""}.json'))


def main():
    t00 = time.time(); kind_, step = CK.split(':')
    st = torch.load(os.path.expandvars(f'$SCRATCH/swin_long24/state/L_{kind_}_s{K.SEED}/state_{step}.pt'), weights_only=False, map_location='cpu'); net.load_state_dict(st['net']); del st
    XB, YB = pairs(NB, 21); XB, YB = XB.to(DEV), YB.to(DEV); N = XB[0].numel() * NB
    Kop = lambda u: (2 / N) * Jv(XB, JT(XB, u)); Gop = lambda v: (2 / N) * JT(XB, Jv(XB, v))
    f0 = fwd(XB); r = f0 - YB.flatten(); L = lanczos_out(Kop, r, MS); top = float(L['th'].max()); gam = GAM * top
    Eg = slow_part(L, gam); e = Eg / Eg.norm(); share = float(Eg @ Eg) / float(r @ r)
    c = L['S'] @ ((gam / (L['th'] + gam) ** 2) * L['S'][0]); a = L['b0'] * (torch.from_numpy(c).float().to(DEV) @ L['Q'])   # a = (K + gamma)^-1 E_gamma = gamma (K + gamma)^-2 r
    JTe = JT(XB, e); ell2 = (2 / N) * float(JTe @ JTe); JTEg = JTe * float(Eg.norm()); JTa = JT(XB, a)
    g = grad_on(XB, YB); ghat = g / g.norm()
    log(f'== lift_direction {CK} seed {K.SEED}: B {NB}; top {top:.4g}, gamma {gam:.3g}; slow share {share:.3f}, leverage of e {ell2:.3e}; |E_gamma| {float(Eg.norm()):.4g}, |a| {float(a.norm()):.4g}; {time.time() - t00:.0f}s')
    # the two parts of grad H
    err = (2 / N) * gam * JTa                                                                      # error part
    Mu = Mv(XB, e, JTa) * float(Eg.norm()) + Mv(XB, a / a.norm(), JTEg) * float(a.norm())            # M_{E_gamma} J^T a + M_a J^T E_gamma
    lift = -(2 / N) * (2 / N) * Mu                                                                  # lift part of grad H (descent direction is -grad H)
    u = (4 / N) * Mv(XB, e, JTe)                                                                    # grad of ell^2(e): the steepest ascent of the held direction's leverage
    R = dict(ck=CK, seed=K.SEED, nb=NB, ms=MS, gam=gam, top=top, slow_share=share, ell2=ell2, norm_Eg=float(Eg.norm()), norm_a=float(a.norm()), norm_g=float(g.norm()),
             norm_err=float(err.norm()), norm_lift=float(lift.norm()), norm_u=float(u.norm()), cos_lift_err=float(lift @ err) / float(lift.norm() * err.norm()),
             cos_lift_g=float(lift @ ghat), cos_u_g=float(u @ ghat), cos_u_lift=float(u @ lift) / float(u.norm() * lift.norm()),
             ascent_per_unit_length=float(u.norm()), lift_per_stage_at_T2=T2 * float(u.norm()), lift_per_stage_over_ell2=T2 * float(u.norm()) / ell2,
             gain_needed_10pct=0.1 * ell2 / (T2 * (4 / N) * float(JTe.norm())), gain_actual=float(Mv(XB, e, JTe).norm()) / float(JTe.norm()))
    log(f'   grad H: error part |.| {R["norm_err"]:.3e}, lift part |.| {R["norm_lift"]:.3e} (cos between {R["cos_lift_err"]:+.3f}; cos(lift, g) {R["cos_lift_g"]:+.3f}); '
        f'grad ell^2(e) |.| {R["norm_u"]:.3e}, cos(u, g) {R["cos_u_g"]:+.3f}, cos(u, lift part) {R["cos_u_lift"]:+.3f}')
    log(f'   ascent of ell^2 per unit length {R["norm_u"]:.3e}; at a stage of T2 = {T2}: {R["lift_per_stage_at_T2"]:.3e} = {R["lift_per_stage_over_ell2"]:.3g} x ell^2 (unprojected, first order); '
        f'gain ||M_e J^T e|| / ||J^T e|| = {R["gain_actual"]:.4g}, needed for 10 %/stage: {R["gain_needed_10pct"]:.4g}')
    # spectral measure in G of: u (ascent of ell^2), the lift part, the error part, g, and the Q-direction w (extreme eigenvector of M_e deflated against g only)
    def measure(v, name):
        vv = v / v.norm(); Lz = lanczos_out(Gop, vv, MG)              # lanczos_out is generic: Kop -> Gop, r -> v (parameter space)
        th_, tau = Lz['th'], Lz['tau']; out = {f'below_{d:g}': float(tau[th_ < d].sum()) for d in (1e-3, 1e-2, 1e-1, 1, 10)}
        out['rayleigh'] = float(vv @ Gop(vv)); out['top_ritz'] = float(th_.max()); out['rayleigh_over_ell2'] = out['rayleigh'] / ell2
        log(f'   {name}: v^T G v {out["rayleigh"]:.3e} ({out["rayleigh_over_ell2"]:.3g} x ell^2); share of ||v||^2 below lambda = 1e-3 / 1e-2 / 1e-1 / 1 / 10: '
            f'{out["below_0.001"]:.3f} / {out["below_0.01"]:.3f} / {out["below_0.1"]:.3f} / {out["below_1"]:.3f} / {out["below_10"]:.3f}; top Ritz {out["top_ritz"]:.4g}')
        return out
    R['measure'] = dict(ascent_u=measure(u, 'grad ell^2(e)'), lift_part=measure(lift, 'lift part of grad H'), err_part=measure(err, 'error part of grad H'), gradient=measure(g, 'gradient g'))
    uP = u - (u @ ghat) * ghat; R['measure']['ascent_u_perp_g'] = measure(uP, 'grad ell^2(e) projected against g')
    Mop = lambda v: Mv(XB, e, v); thM, SM, resM, QM = lanczos_par(Mop, ML, 11 + K.SEED); i = int(np.argmax(np.abs(thM))); w = ritz(QM, SM, i); w = w - (w @ ghat) * ghat; del QM
    R['measure']['Q_direction_w'] = measure(w, 'Q-direction w (extreme eigenvector of M_e, against g)'); R['m1'] = float(thM[i])
    # the surviving ascent: u filtered below ell^2 (Ritz filter from u's own Lanczos), its norm and its Rayleigh quotient
    Lz = lanczos_out(Gop, u / u.norm(), MG); th_, S_ = Lz['th'], Lz['S']; keep = th_ < ell2
    cf = S_[:, keep] @ S_[0, keep]; uf = float(u.norm()) * (torch.from_numpy(cf).float().to(DEV) @ Lz['Q'])
    R['filtered'] = dict(threshold=ell2, norm_uf=float(uf.norm()), share=float((cf ** 2).sum()), rayleigh=float(uf @ Gop(uf)) / float(uf @ uf) if float(uf.norm()) > 0 else float('nan'),
                         lift_per_stage_over_ell2=T2 * float(uf.norm()) / ell2, cos_uf_g=float(uf @ ghat) / max(float(uf.norm()), 1e-30))
    log(f'   grad ell^2(e) filtered to G-eigenvalues below ell^2 = {ell2:.3e} (Ritz filter, {MG} steps): |.| {R["filtered"]["norm_uf"]:.3e} ({R["filtered"]["share"]:.3f} of the energy), '
        f'Rayleigh {R["filtered"]["rayleigh"]:.3e}; lift per stage at T2 along it {R["filtered"]["lift_per_stage_over_ell2"]:.3g} x ell^2; cos with g {R["filtered"]["cos_uf_g"]:+.3f}')
    R['secs'] = time.time() - t00; json.dump(R, open(OUT, 'w'), default=float); log(f'wrote {OUT} ({R["secs"]:.0f}s)')


if __name__ == '__main__':
    main()
