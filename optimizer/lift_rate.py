"""ANALYSIS (2026-10-19; LIFT_STEP.md 11): the lift along SOAP's own run. On the stored SOAP checkpoints (steps in CKS, seeds in SEEDS), the
same fixed probe batch B for every checkpoint, exact products:
  - the residual's spectral measure in K (Lanczos from r, MS steps): energy BELOW ABSOLUTE eigenvalues (LAMS; the top moves, so shares
    relative to it would not compare across checkpoints), the energy-weighted eigenvalue, the top Ritz value, and the residual energy;
  - the held direction e at an absolute rate GAMMA (the Krylov-slow part): its share of the residual and its leverage ell^2 = e^T K e;
  - the lift rate along the gradient drive: Q_e per unit step squared, (2/N) ||M_e g_hat||^2, and the same for the top eigenvector of G
    (where the sharpening goes); the top eigenvalue of G (power iteration);
  - loss on B and on the held-out set H.
Read together across checkpoints: does the held error's leverage grow during the stable phase (the lift SOAP's cooldown harvests), does
the energy below fixed eigenvalues fall, and does the per-step lift rate fall as training proceeds (which would set when to start the decay).
  python lift_rate.py  (env SEEDS, CKS, GAMMA, LAMS, NB, NH, MS, NPI, CSM)"""
import os, sys, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, torch
import lift_probe as LP
K = LP.K; log = LP.log; net = LP.net; params = LP.params; flat = LP.flat; DEV = LP.DEV; E = os.environ.get
SEEDS = [int(x) for x in E('SEEDS', '3,4,5').split(',')]; CKS = [int(x) for x in E('CKS', '6000,12000,18000,24000').split(',')]
GAMMA = float(E('GAMMA', 0.2)); LAMS = [float(x) for x in E('LAMS', '1e-3,1e-2,0.1,1,10').split(',')]
OUT = os.path.expandvars(E('OUT', '$SCRATCH/kx_tests/lift_rate_soap.json'))

def main():
    t00 = time.time(); R = dict(seeds=SEEDS, cks=CKS, gamma=GAMMA, lams=LAMS, nb=LP.NB, ms=LP.MS, rows=[])
    XB, YB = LP.pairs(LP.NB, 21); XH, YH = LP.pairs(LP.NH, 23); XB, YB = XB.to(DEV), YB.to(DEV)
    gen = torch.Generator(device=DEV); gen.manual_seed(77); v0 = torch.randn(LP.n, device=DEV, generator=gen); v0 /= v0.norm()
    log(f'== lift_rate: seeds {SEEDS}, checkpoints {CKS}; B {LP.NB} pairs, H {LP.NH}; Lanczos {LP.MS}; gamma {GAMMA} (absolute); thresholds {LAMS}')
    for s in SEEDS:
        for ck in CKS:
            p = os.path.expandvars(f'$SCRATCH/swin_long24/state/L_soap_s{s}/state_{ck}.pt')
            if not os.path.exists(p): log(f'   seed {s} step {ck}: no checkpoint'); continue
            t0 = time.time(); st = torch.load(p, weights_only=False, map_location='cpu'); net.load_state_dict(st['net']); del st
            f0 = LP.fwd(XB); r = f0 - YB.flatten(); N = r.numel(); LB_loss = float(((r @ r) / N)); LH = LP.loss_on(XH, YH)
            Kop = lambda u: (2 / N) * LP.Jv(XB, LP.JT(XB, u)); Gop = lambda v: (2 / N) * LP.JT(XB, LP.Jv(XB, v))
            LB = LP.lanczos_out(Kop, r, LP.MS); th, tau = LB['th'], LB['tau']; top = float(th.max()); rr = float(r @ r)
            below = {f'{l:g}': float(tau[th < l].sum()) for l in LAMS}; ew = float((tau * th).sum())
            Eg = LP.slow_part(LB, GAMMA); e = Eg / Eg.norm(); JTe = LP.JT(XB, e); ell2 = (2 / N) * float(JTe @ JTe); share = float(Eg @ Eg) / rr
            g = LP.grad_on(XB, YB); gh = g / g.norm(); lamtop, vtop = LP.power_top(Gop, v0, LP.NPI)
            Mg = LP.Mv(XB, e, gh); Mt = LP.Mv(XB, e, vtop); qg = (2 / N) * float(Mg @ Mg); qt = (2 / N) * float(Mt @ Mt)
            cross_g = (4 / N) * float(JTe @ Mg)                              # the first-order change of ell^2 per unit step along -g_hat has the opposite sign
            row = dict(seed=s, step=ck, loss_B=LB_loss, loss_H=LH, residual_energy=rr, top_ritz=top, lam_top_G=lamtop, energy_below=below,
                       energy_weighted_lambda=ew, held_share=share, held_ell2=ell2, Q_rate_grad=qg, Q_rate_top=qt, cross_rate_grad=cross_g, secs=time.time() - t0)
            R['rows'].append(row); json.dump(R, open(OUT, 'w'))
            log(f'   seed {s} step {ck:5d}: loss B {LB_loss:.4e} H {LH:.4e}; top {top:.4g} (G {lamtop:.4g}); energy-weighted lambda {ew:.3g}; energy below ' +
                ' / '.join(f'{k}: {v:.3f}' for k, v in below.items()) + f'; held (gamma {GAMMA}) share {share:.3f}, leverage {ell2:.3e}; '
                f'lift rate along g_hat (2/N)||M_e g||^2 {qg:.4g} (along the top eigenvector {qt:.4g}); cross rate {cross_g:+.3e}; {time.time() - t0:.0f}s')
    R['secs'] = time.time() - t00; json.dump(R, open(OUT, 'w')); log(f'wrote {OUT} ({R["secs"]:.0f}s)')

if __name__ == '__main__':
    main()
