"""MEASUREMENT (2026-10-20; RKHS_FIBER.md 10.3): how consistent is grad F_gamma across independent probe batches, as a function of the
probe size? At a stored state, for each size NB in SIZES, two independent batches B1, B2 of NB pairs; on each, with fgamma_drive's own
products (Lanczos MS on K from the residual, E_gamma, a, the error part (2/N) gamma J^T a, the lift part -(2/N)^2 (M_a J^T E_gamma +
M_E_gamma J^T a), and for NB <= FILTMAX the filtered drive with the fast part of its output change removed):
    cos(grad F_gamma(B1), grad F_gamma(B2)), the same for the error part, the lift part, the filtered drive, the slow residual's gradient
    J^T E_gamma, and the loss gradient J^T r (reference), plus F_gamma, the slow share and the leverage of e on each batch.
The consistent fraction c = cos(B1, B2) is the share of the drive that an EMA over batches of that size can accumulate; the EMA needs
~1/c^2 refreshes to be population-dominated. gamma = GAM x the top Ritz value of each batch.
  python fgamma_consistency.py  (env SEED, CK, SIZES, MS, GAM, FILTMAX, PSMOKE, OUT)"""
import os, sys, json, time
import numpy as np, torch
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lift_probe as LP
from lift_probe import K, DEV, log, net, params, pairs
from fgamma_drive import FGammaDrive
E = os.environ.get
SIZES = [int(x) for x in E('SIZES', '16,64,256').split(',')]; MS = int(E('MS', 32)); GAM = float(E('GAM', 1e-3)); FILTMAX = int(E('FILTMAX', 64)); SMK = int(E('PSMOKE', 0))
if SMK: SIZES, MS, FILTMAX = [4, 8], 6, 8
CK = LP.CK; OUT = os.path.expandvars(E('OUT', f'$SCRATCH/kx_tests/fgamma_consistency_{CK.replace(":", "")}_s{K.SEED}{"_smoke" if SMK else ""}.json'))


def cos(a, b): return float(a @ b) / float(a.norm() * b.norm())


def main():
    t00 = time.time(); kind_, step = CK.split(':')
    st = torch.load(os.path.expandvars(f'$SCRATCH/swin_long24/state/L_{kind_}_s{K.SEED}/state_{step}.pt'), weights_only=False, map_location='cpu'); net.load_state_dict(st['net']); del st
    D = FGammaDrive(net, lambda *a_, **k_: None, None, ms=MS, gamma_rel=GAM)
    torch.backends.cuda.matmul.allow_tf32 = False; torch.backends.cudnn.allow_tf32 = False
    R = dict(ck=CK, seed=K.SEED, sizes=SIZES, ms=MS, gam_rel=GAM, filtmax=FILTMAX, smoke=SMK, per_size={})
    def save(): R['secs'] = time.time() - t00; json.dump(R, open(OUT, 'w'), default=float)
    log(f'== fgamma_consistency {CK} seed {K.SEED}: sizes {SIZES}, Lanczos {MS}, gamma {GAM} x top, filter up to {FILTMAX} pairs')
    for nb in SIZES:
        t0 = time.time(); vec = []
        for key in (31, 32):
            X, Y = pairs(nb, key); X, Y = X.to(DEV), Y.to(DEV)
            with torch.no_grad():
                r = D._fwd(X) - Y.flatten(); N = r.numel(); th, fK = D._lanczos(X, r, N); top = float(th.max()); gam = GAM * top
                Eg = fK(gam / (th + gam)); a = fK(gam / (th + gam) ** 2); JTEg = D._JT(X, Eg); JTa = D._JT(X, a); g = D._JT(X, r)
                err = (2 / N) * gam * JTa; lift = -(2 / N) ** 2 * (D._Mv(X, a, JTEg) + D._Mv(X, Eg, JTa)); gF = err + lift
                rec = dict(top=top, F_gamma=float(Eg @ Eg) / N, slow_share=float(Eg @ Eg) / float(r @ r), ell2=(2 / N) * float(JTEg @ JTEg) / float(Eg @ Eg), loss=float(r @ r) / N,
                           norm_err=float(err.norm()), norm_lift=float(lift.norm()), cos_err_lift=cos(err, lift))
                vecs = dict(gF=gF, err=err, lift=lift, JTEg=JTEg, g=g)
                if nb <= FILTMAX:
                    u = D._Jv(X, gF); thu, fKu = D._lanczos(X, u, N); corr = (2 / N) * D._JT(X, fKu(np.where(thu > gam, 1.0 / np.maximum(thu, 1e-30), 0.0))); gFf = gF - corr
                    vecs['gF_filt'] = gFf; rec['filt_norm_ratio'] = float(gFf.norm() / gF.norm()); rec['filt_out_change_ratio'] = float(D._Jv(X, gFf).norm() / u.norm())
            vec.append((rec, vecs))
        cs = {k: cos(vec[0][1][k], vec[1][1][k]) for k in vec[0][1]}
        R['per_size'][str(nb)] = dict(batches=[v[0] for v in vec], cos=cs, secs=time.time() - t0); save()
        log(f'   {nb} pairs: cos between independent batches: grad F_gamma {cs["gF"]:+.3f} (error part {cs["err"]:+.3f}, lift part {cs["lift"]:+.3f}' + (f', filtered {cs["gF_filt"]:+.3f}' if 'gF_filt' in cs else '') +
            f'); J^T E_gamma {cs["JTEg"]:+.3f}; loss gradient {cs["g"]:+.3f} | per batch: F_gamma {vec[0][0]["F_gamma"]:.3e} / {vec[1][0]["F_gamma"]:.3e}, slow share {vec[0][0]["slow_share"]:.3f} / {vec[1][0]["slow_share"]:.3f}, '
            f'ell2 {vec[0][0]["ell2"]:.3e} / {vec[1][0]["ell2"]:.3e}, |err| / |lift| {vec[0][0]["norm_err"]:.2e} / {vec[0][0]["norm_lift"]:.2e}; {time.time() - t0:.0f}s')
    log(f'wrote {OUT} ({time.time() - t00:.0f}s)')


if __name__ == '__main__':
    main()
