"""MEASUREMENT (2026-10-20; RKHS_FIBER.md 10.14): does a lift step raise the removal rate of the held error under SGD, and does the answer
depend on the probe size? The removal rate of the error along a held direction e (on batch P) by a training step -lr g_B is <J_P^T e, g_B>
(the CROSS TERM); the leverage (2/N)||J_P^T e||^2 is that rate only for gradient flow on P itself. For NB in NBS: e_NB = the held direction of an
NB-pair probe, v_NB = top eigenvector of M_e^2 (NPI power steps), a step T along v_NB (sign by the first-order lift <M_e v, J^T e> > 0); before and
after: the leverage of e_P (P = NP pairs, the population stand-in), the cross term <J_P^T e_P, g_B> over NBB fresh BS-pair batches, and the same
for e_NB. python lift_cross.py (env SEED, CK, NBS, NP, NBB, BS, T, MS, NPI, GAM, PSMOKE, OUT)"""
import os, sys, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, torch
import lift_probe as LP
from lift_probe import K, DEV, log, net, params, flat, unflat, pairs, fwd, grad_on, JT, Jv, Mv, set_w, lanczos_out, slow_part, n
E = os.environ.get
NBS = [int(x) for x in E('NBS', '16,64,256').split(',')]; NP = int(E('NP', 512)); NBB = int(E('NBB', 8)); BS = int(E('BS', 128)); T = float(E('T', 0.05)); MS = int(E('MS', 32)); NPI = int(E('NPI', 8)); GAM = float(E('GAM', 1e-3)); SMK = int(E('PSMOKE', 0))
if SMK: NBS, NP, NBB, BS, MS, NPI = [4, 8], 16, 2, 8, 6, 2
CK = E('CK', 'soap:18000'); OUT = os.path.expandvars(E('OUT', f'$SCRATCH/kx_tests/lift_cross_{CK.replace(":", "")}_s{K.SEED}{"_smoke" if SMK else ""}.json'))


def held(X, Y):
    N = X[0].numel() * len(X); Kop = lambda u: (2 / N) * Jv(X, JT(X, u)); r = fwd(X) - Y.flatten(); L = lanczos_out(Kop, r, MS); Eg = slow_part(L, GAM * float(L['th'].max())); return Eg / Eg.norm(), N


def main():
    t00 = time.time(); kind_, step0 = CK.split(':')
    st = torch.load(os.path.expandvars(f'$SCRATCH/swin_long24/state/L_{kind_}_s{K.SEED}/state_{step0}.pt'), weights_only=False, map_location='cpu'); net.load_state_dict(st['net']); del st
    torch.backends.cuda.matmul.allow_tf32 = False; torch.backends.cudnn.allow_tf32 = False
    w0 = flat([p.detach().clone() for p in params])
    XP, YP = pairs(NP, 61); XP, YP = XP.to(DEV), YP.to(DEV); eP, NPo = held(XP, YP)
    BB = [pairs(BS, 3 * 10 ** 6 + k) for k in range(NBB)]; BB = [(x.to(DEV), y.to(DEV)) for x, y in BB]
    def cross(X, e, gs_old=None):                                     # mean over the training batches of <J_X^T e, g_B> (the removal rate of e's error per unit lr); the leverage of e on X; with gs_old: the same against the PRE-STEP gradients (the features' change alone)
        Je = JT(X, e); N = X[0].numel() * len(X); gs = [grad_on(xb, yb) for xb, yb in BB]; cs = [float(Je @ g) for g in gs]
        out = dict(cross_mean=float(np.mean(cs)), cross_std=float(np.std(cs)), cross=cs, lev=(2 / N) * float(Je @ Je), cos_mean=float(np.mean([c / (float(Je.norm()) * float(g.norm())) for c, g in zip(cs, gs)])), gs=gs)
        if gs_old is not None: co = [float(Je @ g) for g in gs_old]; out['cross_oldg_mean'] = float(np.mean(co)); out['cos_oldg_mean'] = float(np.mean([c / (float(Je.norm()) * float(g.norm())) for c, g in zip(co, gs_old)]))
        return out
    base_P = cross(XP, eP); R = dict(ck=CK, seed=K.SEED, np=NP, nbb=NBB, bs=BS, T=T, ms=MS, npi=NPI, smoke=SMK, before_P={k: v for k, v in base_P.items() if k != 'gs'}, probes={})
    log(f'== lift_cross {CK} seed {K.SEED}: population held direction on {NP} pairs: leverage {base_P["lev"]:.3e}, cross term with {NBB} training batches {base_P["cross_mean"]:+.3f} +- {base_P["cross_std"]:.3f} (cos {base_P["cos_mean"]:+.4f}); {time.time() - t00:.0f}s')
    def save(): R['secs'] = time.time() - t00; json.dump(R, open(OUT, 'w'), default=float)
    for NB in NBS:
        X, Y = pairs(NB, 51); X, Y = X.to(DEV), Y.to(DEV); e, N = held(X, Y); JTe = JT(X, e); Me = lambda v: Mv(X, e, v)
        gen = torch.Generator(device=DEV); gen.manual_seed(5 + K.SEED); v = torch.randn(n, device=DEV, generator=gen); v /= v.norm(); kap = float('nan')
        for _ in range(NPI): w_ = Me(Me(v)); kap = (4 / N) * float(v @ w_); v = w_ / w_.norm()
        if float(Me(v) @ JTe) < 0: v = -v
        before_e = cross(X, e)
        set_w(w0 + T * v); after_P = cross(XP, eP, base_P['gs']); after_e = cross(X, e, before_e['gs']); set_w(w0)
        strip = lambda d: {k: v for k, v in d.items() if k != 'gs'}; R['probes'][NB] = dict(kappa=kap, before_e=strip(before_e), after_e=strip(after_e), after_P=strip(after_P))
        log(f'   probe {NB}: kappa {kap:.4g}; step {T}: leverage of e_P x{after_P["lev"] / base_P["lev"]:.3f}, cross term of e_P {base_P["cross_mean"]:+.3f} -> {after_P["cross_mean"]:+.3f} with the new gradients, {after_P["cross_oldg_mean"]:+.3f} with the old (cos {base_P["cos_mean"]:+.4f} -> {after_P["cos_mean"]:+.4f} / {after_P["cos_oldg_mean"]:+.4f}); '
            f'probe\'s own e: leverage x{after_e["lev"] / before_e["lev"]:.3f}, cross term {before_e["cross_mean"]:+.3f} -> {after_e["cross_mean"]:+.3f} (old gradients {after_e["cross_oldg_mean"]:+.3f}); {time.time() - t00:.0f}s'); save()
    log(f'wrote {OUT} ({time.time() - t00:.0f}s)')


if __name__ == '__main__':
    main()
