"""MEASUREMENT (2026-10-20; RKHS_FIBER.md 10.6): the floor's second-order lift capacity for the held direction, with the constraint
curvature, at a stored state. Predictions are written in the note before this runs.

Objects (probe batch B of NB pairs, N outputs; K = (2/N) J J^T; gamma = GAM x the top of K; P = P_{>gamma} the projector onto the fast output
modes; e = the held direction, the Krylov-slow part of B's residual at gamma; phi = <e, f>; J^T e = grad phi; M_u v = grad <grad <u, f>, v>):
  FLOOR         the directions whose output change has no fast part: Pi v = v - (2/N) J^T K^+ P J v (K^+ P by a Lanczos from J v, Ritz
                weights 1/theta above gamma), the orthogonal projector onto the complement of the row space of P J;
  ell^2(e)      = (2/N) ||J^T e||^2; grad ell^2 = (4/N) M_e J^T e; grad^2 ell^2 = (4/N) [ M_e^2 + T_e ], T_e v = grad^3 phi [v, ., J^T e]
                (T_e by a central difference of M_e(theta +- s v_hat) w with w = J^T e frozen);
  MULTIPLIERS   lambda = (2/N) K^+ P J grad ell^2 (first-order KKT of max ell^2 s.t. P f fixed); the constraint curvature term is M_{P lambda};
  LAGRANGIAN HESSIAN on the floor   H_L = (4/N)(M_e^2 + T_e) - M_{P lambda};   FLOOR CAPACITY  kappa_floor = lambda_max( Pi H_L Pi )  (Lanczos ML steps).
Also: lambda_max(Pi (4/N) M_e^2 Pi) (no curvature terms) and lambda_max((4/N) M_e^2) unconstrained (power iteration), the norms of the three
terms along the floor's top eigenvector v*, and a direct check along +-t v* for t in TS: the realised change of ell^2(e) on B, the loss on
B and H, the fast share of J v* (should be ~0), and the leverage of I's own slow direction (transfer).
  python floor_capacity.py  (env SEED, CK, NB, NI, NH, MS, GAM, ML, NPI, TS, FD, PSMOKE, OUT)"""
import os, sys, json, math, time
import numpy as np, torch, torch.nn.functional as F
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lift_probe as LP
from lift_probe import K, DEV, log, net, params, flat, pairs, fwd, loss_on, JT, Jv, Mv, set_w, lanczos_out, slow_part, lanczos_par, ritz, power_top, n
E = os.environ.get
NB = int(E('NB', 16)); NI = int(E('NI', 16)); NH = int(E('NH', 128)); MS = int(E('MS', 32)); GAM = float(E('GAM', 1e-3)); ML = int(E('ML', 12)); NPI = int(E('NPI', 8))
TS = [float(x) for x in E('TS', '0.02,0.05,0.1').split(',')]; FD = float(E('FD', 0.01)); SMK = int(E('PSMOKE', 0))
if SMK: NB, NI, NH, MS, ML, NPI, TS = 4, 4, 8, 6, 4, 2, [0.02]
CK = LP.CK; OUT = os.path.expandvars(E('OUT', f'$SCRATCH/kx_tests/floor_capacity_{CK.replace(":", "")}_s{K.SEED}{"_smoke" if SMK else ""}.json'))


def main():
    t00 = time.time(); kind_, step = CK.split(':')
    st = torch.load(os.path.expandvars(f'$SCRATCH/swin_long24/state/L_{kind_}_s{K.SEED}/state_{step}.pt'), weights_only=False, map_location='cpu'); net.load_state_dict(st['net']); del st
    w0 = flat([p.detach().clone() for p in params])
    XB, YB = pairs(NB, 21); XI, YI = pairs(NI, 22); XH, YH = pairs(NH, 23); XB, YB, XI, YI = XB.to(DEV), YB.to(DEV), XI.to(DEV), YI.to(DEV); N = XB[0].numel() * NB; NI_ = XI[0].numel() * NI
    Kop = lambda u: (2 / N) * Jv(XB, JT(XB, u))
    r = fwd(XB) - YB.flatten(); L = lanczos_out(Kop, r, MS); top = float(L['th'].max()); gam = GAM * top; Eg = slow_part(L, gam); e = Eg / Eg.norm(); share = float(Eg @ Eg) / float(r @ r)
    rI = fwd(XI) - YI.flatten(); LI = lanczos_out(Kop, rI, MS) if False else lanczos_out(lambda u: (2 / NI_) * Jv(XI, JT(XI, u)), rI, MS); EgI = slow_part(LI, GAM * float(LI['th'].max())); eI = EgI / EgI.norm()
    JTe = JT(XB, e); ell2 = (2 / N) * float(JTe @ JTe); JTeI = JT(XI, eI); ellI2 = (2 / NI_) * float(JTeI @ JTeI)
    Me = lambda v: Mv(XB, e, v)
    def Kplus_fast(u):                                              # (2/N) J^T K^+ P_{>gamma} J (.) applied to the OUTPUT vector u = J v: the correction part of Pi
        Lu = lanczos_out(Kop, u, MS); th_ = Lu['th']; c = Lu['S'] @ (np.where(th_ > gam, 1.0 / np.maximum(th_, 1e-30), 0.0) * Lu['S'][0])
        return (2 / N) * JT(XB, Lu['b0'] * (torch.from_numpy(c).float().to(DEV) @ Lu['Q']))
    def Pi(v): return v - Kplus_fast(Jv(XB, v))
    def fast_share(u):                                              # share of ||u||^2 on modes above gamma (Ritz measure)
        Lu = lanczos_out(Kop, u, MS); return float(Lu['tau'][Lu['th'] > gam].sum())
    A = lambda v: (4 / N) * Me(Me(v))                               # the M_e^2 term of grad^2 ell^2
    def T(v):                                                       # (4/N) grad^3 phi [v, ., J^T e] by a central difference, w = J^T e frozen
        nv = float(v.norm()); vh = v / nv; set_w(w0 + FD * vh); a_ = Mv(XB, e, JTe); set_w(w0 - FD * vh); b_ = Mv(XB, e, JTe); set_w(w0)
        return (4 / N) * (a_ - b_) * (nv / (2 * FD))
    gl = (4 / N) * Me(JTe)                                          # grad ell^2
    lam_out = None
    Lg = lanczos_out(Kop, Jv(XB, gl), MS); th_ = Lg['th']; c = Lg['S'] @ (np.where(th_ > gam, 1.0 / np.maximum(th_, 1e-30), 0.0) * Lg['S'][0])
    lam_out = (2 / N) * Lg['b0'] * (torch.from_numpy(c).float().to(DEV) @ Lg['Q'])      # lambda = (2/N) K^+ P J grad ell^2, an output vector (already P-projected)
    Cop = lambda v: Mv(XB, lam_out, v)                              # the constraint curvature term M_{P lambda}
    kkt_res = float(Pi(gl).norm() / gl.norm())
    R = dict(ck=CK, seed=K.SEED, nb=NB, ms=MS, ml=ML, gam=gam, top=top, slow_share=share, ell2=ell2, ellI2=ellI2, norm_grad_ell2=float(gl.norm()), kkt_residual=kkt_res, norm_lambda=float(lam_out.norm()), smoke=SMK)
    def save(): R['secs'] = time.time() - t00; json.dump(R, open(OUT, 'w'), default=float)
    log(f'== floor_capacity {CK} seed {K.SEED}: B {NB}; top {top:.4g}, gamma {gam:.3g}; slow share {share:.3f}; ell^2(e) {ell2:.3e}; |grad ell^2| {float(gl.norm()):.3e}; first-order KKT residual on the floor {kkt_res:.3f}; |lambda| {float(lam_out.norm()):.3e}; {time.time() - t00:.0f}s'); save()
    gen = torch.Generator(device=DEV); gen.manual_seed(5 + K.SEED); v0 = torch.randn(n, device=DEV, generator=gen); v0 /= v0.norm()
    kap_full, vfull = power_top(A, v0, NPI); R['kappa_unconstrained'] = kap_full
    log(f'   unconstrained lambda_max((4/N) M_e^2) = {kap_full:.4g}; {time.time() - t00:.0f}s'); save()
    HA = lambda v: Pi(A(Pi(v)))                                      # Pi (4/N) M_e^2 Pi
    thA, SA, resA, QA = lanczos_par(HA, ML, 11 + K.SEED); iA = int(np.argmax(thA)); R['kappa_floor_noCurv'] = float(thA[iA]); R['kappa_floor_noCurv_residual'] = float(resA[iA]); del QA
    log(f'   floor, no curvature terms: lambda_max(Pi (4/N) M_e^2 Pi) = {float(thA[iA]):.4g} (= {float(thA[iA]) / kap_full:.3g} of unconstrained; Ritz residual {float(resA[iA]):.2g}); {time.time() - t00:.0f}s'); save()
    HL = lambda v: Pi(A(Pi(v)) + T(Pi(v)) - Cop(Pi(v)))              # Pi H_L Pi
    thL, SL, resL, QL = lanczos_par(HL, ML, 11 + K.SEED); iL = int(np.argmax(thL)); vstar = ritz(QL, SL, iL); vstar = Pi(vstar); vstar /= vstar.norm(); del QL
    R['kappa_floor'] = float(thL[iL]); R['kappa_floor_residual'] = float(resL[iL]); R['floor_ritz_extremes'] = [float(thL.max()), float(thL.min())]
    pv = Pi(vstar); tA, tT, tC = A(pv), T(pv), Cop(pv)
    R['terms_along_vstar'] = dict(M2=float(pv @ tA), T=float(pv @ tT), curvature=float(pv @ tC), Q_e_unit=(2 / N) * float(Me(pv) @ Me(pv)), fast_share_Jv=fast_share(Jv(XB, pv)), cos_vstar_grad_ell2=float(pv @ gl) / float(gl.norm()))
    log(f'   floor, Lagrangian Hessian: kappa_floor = lambda_max(Pi H_L Pi) = {float(thL[iL]):.4g} (= {float(thL[iL]) / kap_full:.3g} of unconstrained; residual {float(resL[iL]):.2g}; Ritz extremes {thL.max():+.4g} / {thL.min():+.4g}); '
        f'along v*: M_e^2 term {R["terms_along_vstar"]["M2"]:+.3e}, third-derivative term {R["terms_along_vstar"]["T"]:+.3e}, constraint curvature {R["terms_along_vstar"]["curvature"]:+.3e}; Q_e per unit step {R["terms_along_vstar"]["Q_e_unit"]:.3e} (= {R["terms_along_vstar"]["Q_e_unit"] / ell2:.3g} x ell^2); '
        f'fast share of J v* {R["terms_along_vstar"]["fast_share_Jv"]:.3f}; cos(v*, grad ell^2) {R["terms_along_vstar"]["cos_vstar_grad_ell2"]:+.3f}; {time.time() - t00:.0f}s'); save()
    L0B, L0H = float(F.mse_loss(fwd(XB), YB.flatten())), loss_on(XH, YH); R['check'] = {}
    for t in TS:
        for sg in (+1, -1):
            set_w(w0 + sg * t * pv); J1 = JT(XB, e); l1 = (2 / N) * float(J1 @ J1); JI1 = JT(XI, eI); lI1 = (2 / NI_) * float(JI1 @ JI1); LB = float(F.mse_loss(fwd(XB), YB.flatten())); LH = loss_on(XH, YH); set_w(w0)
            R['check'][f'{sg:+d}{t:g}'] = dict(ell2_B=l1, ell2_I=lI1, loss_B=LB, loss_H=LH)
            log(f'   step {sg:+d} x {t:g} along v*: ell^2(e) on B x{l1 / ell2:.4f}; I\'s slow direction x{lI1 / ellI2:.4f}; loss B {L0B:.4e} -> {LB:.4e} (x{LB / L0B:.4f}), H {L0H:.4e} -> {LH:.4e} (x{LH / L0H:.4f})')
    save(); log(f'wrote {OUT} ({time.time() - t00:.0f}s)')


if __name__ == '__main__':
    main()
