"""MEASUREMENT (2026-10-20; RKHS_FIBER.md 10.19): the COUPLING MATRIX C_{eu} = <M_e J^T e, M_u J^T u> between held directions e and the fast
modes u_j of K, at the SGD steady state (NPRE SGD steps from CK). Fixing an error created along u leaves the net displacement -M_u delta (10.18
audit), so the surviving change of e's kernel form from a move delta = T J^T u is -(4/N) T^2 C_{eu}. MODE=matrix: a_e = M_e J^T e for e (probe) and e_P
(population, NP pairs), b_j = M_{u_j} J^T u_j for the fast Ritz modes; C, cosines, norms; writes the modes' coefficients. MODE=move with J_IDX (the
Ritz index to move along, or 'gd' for P_fast E): the wall move delta = T J^T u with added fast error EFRAC x the loss, then NCTRL SGD steps against the
control: the measured residue of phi_e and phi_eP against the prediction. python lift_couple.py (env SEED, CK, MODE, J_IDX, NPRE, NB, NP, MS, THR, GAM, EFRAC, NCTRL, LR, BS, PSMOKE, OUT)"""
import os, sys, json, math, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, torch
import lift_probe as LP
from lift_probe import K, DEV, log, net, params, flat, unflat, pairs, fwd, grad_on, JT, Jv, Mv, set_w, lanczos_out, slow_part, n
E = os.environ.get
MODE = E('MODE', 'matrix'); J_IDX = E('J_IDX', '0'); NPRE = int(E('NPRE', 500)); NB = int(E('NB', 128)); NP = int(E('NP', 512)); MS = int(E('MS', 48)); THR = float(E('THR', 1.0)); GAM = float(E('GAM', 1e-3))
EFRAC = float(E('EFRAC', 0.3)); NCTRL = int(E('NCTRL', 200)); LR = float(E('LR', 5e-3)); BS = int(E('BS', 128)); SL = int(E('SL', 10)); NBUF = int(E('NBUF', 8)); REPL = int(E('REPL', 100)); SMK = int(E('PSMOKE', 0))
if SMK: NPRE, NB, NP, MS, NCTRL, BS, NBUF, REPL = 10, 8, 16, 8, 20, 8, 2, 10
CK = E('CK', 'soap:18000'); OUT = os.path.expandvars(E('OUT', f'$SCRATCH/kx_tests/lift_couple_{CK.replace(":", "")}_s{K.SEED}_{MODE}{J_IDX if MODE == "move" else ""}{"_smoke" if SMK else ""}.json'))


def main():
    t00 = time.time(); kind_, step0 = CK.split(':')
    st = torch.load(os.path.expandvars(f'$SCRATCH/swin_long24/state/L_{kind_}_s{K.SEED}/state_{step0}.pt'), weights_only=False, map_location='cpu'); net.load_state_dict(st['net']); del st
    torch.backends.cuda.matmul.allow_tf32 = False; torch.backends.cudnn.allow_tf32 = False
    CH = K.CH; XB = torch.empty(NBUF * CH, 256, 256); YB = torch.empty(NBUF * CH, 256, 256); order = np.random.default_rng([4242, K.SEED]).permutation(K.starts)
    def load_chunk(j, k):
        c0 = int(order[k % len(order)]); fr = (torch.from_numpy(np.asarray(K.om[c0:c0 + CH + K.LEAD], dtype=np.float32)) - K.TM) / K.TS
        XB[j * CH:(j + 1) * CH] = fr[:CH]; YB[j * CH:(j + 1) * CH] = (fr[K.LEAD:] - fr[:-K.LEAD]) / K.YSC
    for j in range(NBUF): load_chunk(j, j)
    XB0, YB0 = XB.clone(), YB.clone()                                   # the initial buffer, restored before every scored run (the control and the lifted run must see the same stream)
    def sgd(nsteps, step0_, gen, nxt, slot):
        for step in range(step0_ + 1, step0_ + nsteps + 1):
            if step % REPL == 0: load_chunk(slot[0], nxt[0]); nxt[0] += 1; slot[0] = (slot[0] + 1) % NBUF
            idx = torch.randint(0, NBUF * CH, (BS,), generator=gen); Xb, Yb = XB[idx].to(DEV)[:, None], YB[idx].to(DEV)[:, None]
            torch.backends.cuda.matmul.allow_tf32 = True; torch.backends.cudnn.allow_tf32 = True; g = grad_on(Xb, Yb); torch.backends.cuda.matmul.allow_tf32 = False; torch.backends.cudnn.allow_tf32 = False
            with torch.no_grad():
                for p, x in zip(params, unflat(g)): p.sub_(LR * x)
    gen = torch.Generator(device='cpu'); gen.manual_seed(1000 + K.SEED); nxt = [NBUF]; slot = [0]
    sgd(NPRE, 0, gen, nxt, slot); w0 = flat([p.detach().clone() for p in params]); gstate = gen.get_state(); nxt0, slot0 = nxt[0], slot[0]; XB0.copy_(XB); YB0.copy_(YB)
    log(f'== lift_couple {CK} seed {K.SEED} {MODE} {J_IDX}: {NPRE} SGD steps to the steady state; {time.time() - t00:.0f}s')
    X, Y = pairs(NB, 51); X, Y = X.to(DEV), Y.to(DEV); N = X[0].numel() * NB; Kop = lambda u: (2 / N) * Jv(X, JT(X, u))
    r = fwd(X) - Y.flatten(); Lr = lanczos_out(Kop, r, MS); top = float(Lr['th'].max()); gam = GAM * top; Eg = slow_part(Lr, gam); e = Eg / Eg.norm(); JTe = JT(X, e); ell2 = (2 / N) * float(JTe @ JTe)
    g0 = torch.Generator(device=DEV); g0.manual_seed(77 + K.SEED); v0 = torch.randn(r.numel(), device=DEV, generator=g0); Lq = lanczos_out(Kop, v0, MS)
    th = Lq['th']; Sm = Lq['S']; Qb = Lq['Q']; fast = np.where(th > THR)[0][::-1]; m = len(fast)                                    # fast modes, largest theta first
    Qf = torch.stack([torch.from_numpy(Sm[:, j].copy()).float().to(DEV) @ Qb for j in fast]); thf = th[fast]
    XP, YP = pairs(NP, 61); XP, YP = XP.to(DEV), YP.to(DEV); NPo = XP[0].numel() * NP; rP = fwd(XP) - YP.flatten(); LP_ = lanczos_out(lambda u: (2 / NPo) * Jv(XP, JT(XP, u)), rP, 32); EgP = slow_part(LP_, GAM * float(LP_['th'].max())); eP = EgP / EgP.norm(); del LP_
    JTeP = JT(XP, eP); ellP = (2 / NPo) * float(JTeP @ JTeP)
    a_e = Mv(X, e, JTe); a_P = Mv(XP, eP, JTeP)                                                                                    # M_e J^T e (grad phi_e up to 4/N), on each batch
    log(f'   probe {NB}: top {top:.4g}; {m} fast modes above {THR} (theta {thf[-1]:.3g}..{thf[0]:.4g}); ell^2(e) {ell2:.3e} (e_P on {NP}: {ellP:.3e}); |a_e| {float(a_e.norm()):.3e}, |a_P| {float(a_P.norm()):.3e}, cos(a_e, a_P) {float(a_e @ a_P) / (float(a_e.norm()) * float(a_P.norm())):+.3f}; {time.time() - t00:.0f}s')
    R = dict(ck=CK, seed=K.SEED, mode=MODE, npre=NPRE, nb=NB, np=NP, m_fast=m, theta=thf.tolist(), ell2_e=ell2, ell2_eP=ellP, norm_a_e=float(a_e.norm()), norm_a_P=float(a_P.norm()), smoke=SMK)
    def save(): R['secs'] = time.time() - t00; json.dump(R, open(OUT, 'w'), default=float)
    if MODE == 'matrix':
        C_e, C_P, C_jj, cos_e, cos_P, bn = [], [], [], [], [], []
        for j in range(m):
            u = Qf[j]; JTu = JT(X, u); b = Mv(X, u, JTu); nb_ = float(b.norm()); bn.append(nb_)
            C_e.append(float(a_e @ b)); C_P.append(float(a_P @ b)); C_jj.append(nb_ ** 2); cos_e.append(float(a_e @ b) / (float(a_e.norm()) * nb_)); cos_P.append(float(a_P @ b) / (float(a_P.norm()) * nb_))
            if j % 5 == 0: log(f'   mode {j} (theta {thf[j]:.4g}): C_ej {C_e[-1]:+.3e} (cos {cos_e[-1]:+.3f}), C_Pj {C_P[-1]:+.3e} (cos {cos_P[-1]:+.3f}), |b_j| {nb_:.3e}; {time.time() - t00:.0f}s')
        R.update(C_e=C_e, C_P=C_P, C_jj=C_jj, cos_e=cos_e, cos_P=cos_P, norm_b=bn); cr = (Qf @ r).double().cpu().numpy(); R['gd_coeffs'] = (cr / np.linalg.norm(cr)).tolist()
        ce, cp = np.array(cos_e), np.array(cos_P)
        log(f'   C with e: cos range {ce.min():+.3f}..{ce.max():+.3f}, mean {ce.mean():+.3f}, |cos| > 0.3 on {int((abs(ce) > 0.3).sum())} of {m}; most anti-coupled mode {int(ce.argmin())} (theta {thf[ce.argmin()]:.4g}), most coupled {int(ce.argmax())}; top mode cos {ce[0]:+.3f} (C_e,v1 {C_e[0]:+.3e})')
        log(f'   C with e_P: cos range {cp.min():+.3f}..{cp.max():+.3f}, mean {cp.mean():+.3f}; most anti-coupled mode {int(cp.argmin())}, most coupled {int(cp.argmax())}; top mode cos {cp[0]:+.3f}')
        save(); log(f'wrote {OUT} ({time.time() - t00:.0f}s)'); return
    # MODE == move: the wall move along mode J_IDX (or GD's own direction), then NCTRL SGD steps against the control
    if J_IDX == 'gd': cr = Qf @ r; w = (cr / cr.norm()) @ Qf; label = 'gd'                                                              # GD's own direction as an output vector on the fast subspace
    else: w = Qf[int(J_IDX)]; label = f'mode{J_IDX}'
    JTw = JT(X, w); b = Mv(X, w, JTw); C_ew = float(a_e @ b); C_Pw = float(a_P @ b)
    Jd = Jv(X, JTw); dn = float((Qf @ Jd) @ (Qf @ Jd)) / N; loss0 = float(r @ r) / N; T = math.sqrt(EFRAC * loss0 / dn); d = T * JTw
    pred_e = -(4 / N) * T * T * C_ew; pred_P = -(4 / NPo) * T * T * C_Pw; first_e = (4 / N) * T * float(a_e @ JTw); first_P = (4 / NPo) * T * float(a_P @ JTw)
    def score():
        r_ = fwd(X) - Y.flatten(); J1 = JT(X, e); JP1 = JT(XP, eP); rP_ = fwd(XP) - YP.flatten()
        return dict(loss=float(r_ @ r_) / N, ell2_e=(2 / N) * float(J1 @ J1), loss_P=float(rP_ @ rP_) / NPo, ell2_eP=(2 / NPo) * float(JP1 @ JP1), eP_r=float(eP @ rP_))
    def run():
        gen2 = torch.Generator(device='cpu'); gen2.set_state(gstate); nxt[0], slot[0] = nxt0, slot0; XB.copy_(XB0); YB.copy_(YB0); curve = [score()]
        for k in range(NCTRL // SL): sgd(SL, NPRE + k * SL, gen2, nxt, slot); curve.append(score())
        return curve
    set_w(w0); ctrl = run(); set_w(w0 + d); mv = score(); lifted = run(); set_w(w0)
    res_e = [(lc['ell2_e'] - cc['ell2_e']) for lc, cc in zip(lifted, ctrl)]; res_P = [(lc['ell2_eP'] - cc['ell2_eP']) for lc, cc in zip(lifted, ctrl)]
    R.update(label=label, T=T, C_ew=C_ew, C_Pw=C_Pw, pred_residue_e=pred_e, pred_residue_P=pred_P, first_order_e=first_e, first_order_P=first_P, move=mv, control=ctrl, lifted=lifted, residue_e=res_e, residue_P=res_P,
             loss_ratio_end=lifted[-1]['loss'] / ctrl[-1]['loss'], lossP_ratio_end=lifted[-1]['loss_P'] / ctrl[-1]['loss_P'])
    log(f'   move {label} (T {T:.3g}, |delta| {float(d.norm()):.3g}, added fast error {EFRAC} x loss): C_ew {C_ew:+.3e}, C_Pw {C_Pw:+.3e}; immediate: ell^2(e) x{mv["ell2_e"] / ell2:.3f} (first-order term {first_e:+.3e}), e_P x{mv["ell2_eP"] / ellP:.3f}, loss x{mv["loss"] / loss0:.3f}; '
        f'after {NCTRL} SGD steps: residue of phi_e {res_e[-1]:+.3e} (predicted -(4/N) T^2 C_ew = {pred_e:+.3e}; at 50/100: {res_e[len(res_e) // 4]:+.3e} / {res_e[len(res_e) // 2]:+.3e}), of phi_eP {res_P[-1]:+.3e} (predicted {pred_P:+.3e}); loss / control {lifted[-1]["loss"] / ctrl[-1]["loss"]:.4f}; {time.time() - t00:.0f}s')
    save(); log(f'wrote {OUT} ({time.time() - t00:.0f}s)')


if __name__ == '__main__':
    main()
