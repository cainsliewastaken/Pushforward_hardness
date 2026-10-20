"""ANALYSIS (2026-10-19; LIFT_STEP.md 10, idea 1 "steer the drive"): does the drive built from the Krylov-slow part of the residual,
d_gamma = J^T E_gamma, lift the held direction e more than the ordinary drive d = J^T E does? Stored checkpoint, exact products, nothing
trained. Reuses lift_probe's setup (batch B of NB pairs, Lanczos on K from the residual, the residual Hessian M_e).
Reported per gamma: ||M_e d_hat|| for d = J^T E, J^T E_gamma, J^T (E - E_gamma) (unit vectors); cos(d_gamma, d); the first-order loss
change per unit step <E, J d_hat> (the fit each drive buys); and the lift efficiency of d_gamma against d.
  python drive_check.py  (env SEED, CK, NB, MS, GAM, CSM)"""
import os, sys, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import torch
import lift_probe as LP
K = LP.K; log = LP.log; net = LP.net; params = LP.params; flat = LP.flat; DEV = LP.DEV
OUT = os.path.expandvars(os.environ.get('OUT', f'$SCRATCH/kx_tests/drive_check_{LP.CK.replace(":", "")}_s{K.SEED}.json'))

def main():
    t0 = time.time(); kind_, step = LP.CK.split(':')
    st = torch.load(os.path.expandvars(f'$SCRATCH/swin_long24/state/L_{kind_}_s{K.SEED}/state_{step}.pt'), weights_only=False, map_location='cpu')
    net.load_state_dict(st['net']); del st
    XB, YB = LP.pairs(LP.NB, 21); XB, YB = XB.to(DEV), YB.to(DEV)
    f0 = LP.fwd(XB); r = f0 - YB.flatten(); N = r.numel()
    Kop = lambda u: (2 / N) * LP.Jv(XB, LP.JT(XB, u))
    LB = LP.lanczos_out(Kop, r, LP.MS); top = float(LB['th'].max())
    d = LP.JT(XB, r); dh = d / d.norm(); R = dict(ck=LP.CK, seed=K.SEED, nb=LP.NB, ms=LP.MS, top=top, rows=[])
    log(f'== drive_check {LP.CK} seed {K.SEED}: B {LP.NB} pairs, top {top:.4g}; ||J^T E|| {float(d.norm()):.4g}')
    for gm in LP.GAM:
        Eg = LP.slow_part(LB, gm * top); e = Eg / Eg.norm(); share = float(Eg @ Eg) / float(r @ r)
        dg = LP.JT(XB, Eg); dgh = dg / dg.norm(); df = LP.JT(XB, r - Eg); dfh = df / df.norm()
        Me = lambda v: LP.Mv(XB, e, v)
        lift = {k: float(Me(v).norm()) for k, v in (('E', dh), ('E_gamma', dgh), ('E_fast', dfh))}
        fit = {k: float(r @ LP.Jv(XB, v)) / N for k, v in (('E', dh), ('E_gamma', dgh), ('E_fast', dfh))}
        row = dict(gamma=gm, slow_share=share, cos_dgamma_d=float(dgh @ dh), cos_dfast_d=float(dfh @ dh), norm_dgamma_over_d=float(dg.norm() / d.norm()),
                   lift_norm=lift, lift_efficiency_gamma_over_E=(lift['E_gamma'] / lift['E']) ** 2, first_order_fit_per_unit_step=fit)
        # finite-difference check, no Hessian machinery: step t along each unit drive, recompute the leverage of e by a fresh J^T e
        w0 = flat([p.detach().clone() for p in params]); JTe0 = LP.JT(XB, e); ell0 = (2 / N) * float(JTe0 @ JTe0); fd = {}
        for k, v in (('E', dh), ('E_gamma', dgh), ('E_fast', dfh)):
            Mu = Me(v); fd[k] = {}
            for t in (0.005, 0.01):
                out = {}
                for sg in (+1, -1):
                    LP.set_w(w0 + sg * t * v); JTe1 = LP.JT(XB, e); LP.set_w(w0)
                    out[sg] = (2 / N) * float(JTe1 @ JTe1)
                pred_even = (2 / N) * t * t * float(Mu @ Mu)              # the Q term: the sign-even part of the change
                meas_even = 0.5 * (out[1] + out[-1]) - ell0
                fd[k][str(t)] = dict(ell2_plus=out[1], ell2_minus=out[-1], even_change_measured=meas_even, even_change_predicted_Q=pred_even,
                                     odd_change_measured=0.5 * (out[1] - out[-1]), odd_predicted_cross=(4 / N) * t * float(JTe0 @ Mu))
        row['leverage_fd'] = dict(ell2_0=ell0, by_direction=fd)
        for t in ('0.005', '0.01'):
            log(f'      FD t = {t}: leverage of e {ell0:.4e}; sign-even change (the lift Q), measured / predicted: ' +
                ', '.join(f'{k} {fd[k][t]["even_change_measured"]:+.3e} / {fd[k][t]["even_change_predicted_Q"]:+.3e}' for k in fd) +
                '; sign-odd change (Cross), measured / predicted: ' + ', '.join(f'{k} {fd[k][t]["odd_change_measured"]:+.3e} / {fd[k][t]["odd_predicted_cross"]:+.3e}' for k in fd))
        R['rows'].append(row)
        log(f'   gamma {gm:g} x top: slow part holds {share:.3f} of ||r||^2; ||J^T E_gamma|| / ||J^T E|| {row["norm_dgamma_over_d"]:.3g}; cos(d_gamma, d) {row["cos_dgamma_d"]:+.3f}; '
            f'||M_e d_hat||: E {lift["E"]:.4g}, E_gamma {lift["E_gamma"]:.4g}, E - E_gamma {lift["E_fast"]:.4g}  (efficiency gamma / E {row["lift_efficiency_gamma_over_E"]:.3g}); '
            f'first-order fit per unit step <E, J d_hat>/N: E {fit["E"]:.3e}, E_gamma {fit["E_gamma"]:.3e}, E - E_gamma {fit["E_fast"]:.3e}')
    R['secs'] = time.time() - t0; json.dump(R, open(OUT, 'w')); log(f'wrote {OUT} ({R["secs"]:.0f}s)')

if __name__ == '__main__':
    main()
