"""MEASUREMENT (2026-10-20; RKHS_FIBER.md 10.16): the whole-error lift direction u = M_E g (M_E the residual Hessian, g = grad L on the batch)
at a stored state: g^T M_E g against ||g||^2 (the first-order loss change of a step along u, which sets the loss budget), ||M_E g|| / ||g||,
cos(u, g), the lift of the whole-residual direction e = E/||E|| per unit step along u and along -g (GD's own), and the consistency of u across
batches. python lift_whole.py (env SEED, CK, BS, NBB, PSMOKE, OUT)"""
import os, sys, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, torch
import lift_probe as LP
from lift_probe import K, DEV, log, net, params, flat, pairs, fwd, grad_on, JT, Jv, Mv, n
E = os.environ.get; BS = int(E('BS', 128)); NBB = int(E('NBB', 4)); SMK = int(E('PSMOKE', 0))
if SMK: BS, NBB = 8, 2
CK = E('CK', 'soap:18000'); OUT = os.path.expandvars(E('OUT', f'$SCRATCH/kx_tests/lift_whole_{CK.replace(":", "")}_s{K.SEED}{"_smoke" if SMK else ""}.json'))


def main():
    t00 = time.time(); kind_, step0 = CK.split(':')
    st = torch.load(os.path.expandvars(f'$SCRATCH/swin_long24/state/L_{kind_}_s{K.SEED}/state_{step0}.pt'), weights_only=False, map_location='cpu'); net.load_state_dict(st['net']); del st
    torch.backends.cuda.matmul.allow_tf32 = False; torch.backends.cudnn.allow_tf32 = False
    R = dict(ck=CK, seed=K.SEED, bs=BS, batches=[]); us = []
    for k in range(NBB):
        X, Y = pairs(BS, 4 * 10 ** 6 + k); X, Y = X.to(DEV), Y.to(DEV); N = X[0].numel() * BS; r = fwd(X) - Y.flatten(); e = r / r.norm()
        g = grad_on(X, Y); u = Mv(X, r, g) * (2 / N)                     # (2/N) M_E g: the lift part of grad ||grad L||^2 (up to the factor 2)
        gMg = float(g @ u); g2 = float(g @ g); nu = float(u.norm()); Kg = (2 / N) * JT(X, Jv(X, g)); gGg = float(g @ Kg)
        JTe = JT(X, e); Me_u = Mv(X, e, u); Me_g = Mv(X, e, g)           # the lift of the whole-residual direction per unit step: d ell^2(e)/dt = (4/N) <M_e v, J^T e> along v
        lift_u = (4 / N) * float(Me_u @ JTe) / nu; lift_g = -(4 / N) * float(Me_g @ JTe) / float(g.norm()); ell2 = (2 / N) * float(JTe @ JTe)
        b = dict(k=k, loss=float(r @ r) / N, g2=g2, gMg=gMg, gGg=gGg, norm_u=nu, cos_u_g=gMg / (nu * float(g.norm())), ell2_e=ell2, lift_per_unit_u=lift_u, lift_per_unit_minus_g=lift_g,
                 ratio_lift=lift_u / abs(lift_g) if lift_g != 0 else float('nan'), tau_budget_per_lr=(g2 / gMg if gMg > 0 else float('inf')))
        R['batches'].append(b); us.append(u / nu)
        log(f'   batch {k}: loss {b["loss"]:.4e}; ||g||^2 {g2:.3e}, g^T G g {gGg:.3e} (GN curvature along g {gGg / g2:.3g}), g^T M_E g {gMg:+.3e} (residual curvature along g {gMg / g2:+.3g}); ||M_E g|| / ||g|| {nu / float(g.norm()):.3g}, cos(u, g) {b["cos_u_g"]:+.3f}; '
            f'lift of e per unit step: along u {lift_u:+.3e}, along -g (GD) {lift_g:+.3e} (ratio {b["ratio_lift"]:.3g}); ell^2(e) {ell2:.3e}; budget tau/lr = ||g||^2 / g^T M_E g = {b["tau_budget_per_lr"]:.3g}; {time.time() - t00:.0f}s')
    R['cos_u_across_batches'] = [[float(a @ b_) for b_ in us] for a in us]; log(f'   cos(u_k, u_l) across batches: {np.round(np.array(R["cos_u_across_batches"]), 3).tolist()}')
    json.dump(R, open(OUT, 'w'), default=float); log(f'wrote {OUT} ({time.time() - t00:.0f}s)')


if __name__ == '__main__':
    main()
