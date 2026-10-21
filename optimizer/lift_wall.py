"""MEASUREMENT (2026-10-20; RKHS_FIBER.md 10.18): the designed WALL MOVE against gradient descent's own. At the SGD steady state (NPRE SGD steps from
CK), on a probe batch X: the fast subspace of K (Lanczos from a random start, Ritz modes with theta > THR, Q the Ritz vectors), the held direction e
(Krylov-slow part of the residual at GAM x top), and for w on the fast subspace the surviving-lift operator B_jk = <M_e J^T q_j, M_e J^T q_k>:
   w* = argmax w^T B w / w^T K w  (generalised eigenproblem B c = mu Theta c), against w_g = P_fast E (GD's own direction): the gain mu* / mu_g.
Then the move delta = T J^T w* with T set so that its added output energy equals TMULT x that of one GD step (||lr K E||^2 restricted to the fast
modes): the lift of e and of the population held direction e_P (NP pairs), the slow share and the loss change of the move, and 200 SGD steps
from the moved and the unmoved state (survival of the lift, persistent cost). python lift_wall.py (env SEED, CK, NPRE, NB, NP, MS, THR, GAM, TMULT, NCTRL, LR, BS, PSMOKE, OUT)"""
import os, sys, json, math, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, torch
import lift_probe as LP
from lift_probe import K, DEV, log, net, params, flat, unflat, pairs, fwd, grad_on, JT, Jv, Mv, set_w, lanczos_out, slow_part, n
E = os.environ.get
NPRE = int(E('NPRE', 500)); NB = int(E('NB', 128)); NP = int(E('NP', 512)); MS = int(E('MS', 48)); THR = float(E('THR', 1.0)); GAM = float(E('GAM', 1e-3)); TMULT = [float(x) for x in E('TMULT', '1').split(',')]; EFRAC = [float(x) for x in E('EFRAC', '0.1,1').split(',')]
NCTRL = int(E('NCTRL', 200)); LR = float(E('LR', 5e-3)); BS = int(E('BS', 128)); SL = int(E('SL', 10)); NBUF = int(E('NBUF', 8)); REPL = int(E('REPL', 100)); SMK = int(E('PSMOKE', 0))
if SMK: NPRE, NB, NP, MS, NCTRL, BS, NBUF, REPL, TMULT, EFRAC = 10, 8, 16, 8, 20, 8, 2, 10, [1.0], [0.1]
CK = E('CK', 'soap:18000'); OUT = os.path.expandvars(E('OUT', f'$SCRATCH/kx_tests/lift_wall_{CK.replace(":", "")}_s{K.SEED}{"_smoke" if SMK else ""}.json'))


def main():
    t00 = time.time(); kind_, step0 = CK.split(':')
    st = torch.load(os.path.expandvars(f'$SCRATCH/swin_long24/state/L_{kind_}_s{K.SEED}/state_{step0}.pt'), weights_only=False, map_location='cpu'); net.load_state_dict(st['net']); del st
    torch.backends.cuda.matmul.allow_tf32 = False; torch.backends.cudnn.allow_tf32 = False
    CH = K.CH; XB = torch.empty(NBUF * CH, 256, 256); YB = torch.empty(NBUF * CH, 256, 256); order = np.random.default_rng([4242, K.SEED]).permutation(K.starts)
    def load_chunk(j, k):
        c0 = int(order[k % len(order)]); fr = (torch.from_numpy(np.asarray(K.om[c0:c0 + CH + K.LEAD], dtype=np.float32)) - K.TM) / K.TS
        XB[j * CH:(j + 1) * CH] = fr[:CH]; YB[j * CH:(j + 1) * CH] = (fr[K.LEAD:] - fr[:-K.LEAD]) / K.YSC
    for j in range(NBUF): load_chunk(j, j)
    def sgd(nsteps, step0_, gen, nxt, slot):
        for step in range(step0_ + 1, step0_ + nsteps + 1):
            if step % REPL == 0: load_chunk(slot[0], nxt[0]); nxt[0] += 1; slot[0] = (slot[0] + 1) % NBUF
            idx = torch.randint(0, NBUF * CH, (BS,), generator=gen); Xb, Yb = XB[idx].to(DEV)[:, None], YB[idx].to(DEV)[:, None]
            torch.backends.cuda.matmul.allow_tf32 = True; torch.backends.cudnn.allow_tf32 = True; g = grad_on(Xb, Yb); torch.backends.cuda.matmul.allow_tf32 = False; torch.backends.cudnn.allow_tf32 = False
            with torch.no_grad():
                for p, x in zip(params, unflat(g)): p.sub_(LR * x)
    gen = torch.Generator(device='cpu'); gen.manual_seed(1000 + K.SEED); nxt = [NBUF]; slot = [0]
    sgd(NPRE, 0, gen, nxt, slot); w0 = flat([p.detach().clone() for p in params]); gstate = gen.get_state(); nxt0, slot0 = nxt[0], slot[0]
    log(f'== lift_wall {CK} seed {K.SEED}: {NPRE} SGD steps to the steady state; {time.time() - t00:.0f}s')
    # probe batch, kernel's fast subspace (Lanczos from a random start), held direction
    X, Y = pairs(NB, 51); X, Y = X.to(DEV), Y.to(DEV); N = X[0].numel() * NB; Kop = lambda u: (2 / N) * Jv(X, JT(X, u))
    r = fwd(X) - Y.flatten(); Lr = lanczos_out(Kop, r, MS); top = float(Lr['th'].max()); gam = GAM * top; Eg = slow_part(Lr, gam); e = Eg / Eg.norm(); JTe = JT(X, e); ell2 = (2 / N) * float(JTe @ JTe)
    g0 = torch.Generator(device=DEV); g0.manual_seed(77 + K.SEED); v0 = torch.randn(r.numel(), device=DEV, generator=g0); Lq = lanczos_out(Kop, v0, MS)
    th = Lq['th']; Sm = Lq['S']; Qb = Lq['Q']; fast = np.where(th > THR)[0]; m = len(fast)
    Qf = torch.stack([torch.from_numpy(Sm[:, j].copy()).float().to(DEV) @ Qb for j in fast]); thf = th[fast]          # Ritz vectors (rows) of the fast modes, Ritz values thf
    XP, YP = pairs(NP, 61); XP, YP = XP.to(DEV), YP.to(DEV); NPo = XP[0].numel() * NP; rP = fwd(XP) - YP.flatten(); LP_ = lanczos_out(lambda u: (2 / NPo) * Jv(XP, JT(XP, u)), rP, 32); EgP = slow_part(LP_, GAM * float(LP_['th'].max())); eP = EgP / EgP.norm(); del LP_
    JTeP = JT(XP, eP); ellP = (2 / NPo) * float(JTeP @ JTeP)
    Me = lambda v: Mv(X, e, v)
    log(f'   probe {NB}: top {top:.4g}, gamma {gam:.3g}; fast subspace: {m} Ritz modes above {THR} (theta {thf.min():.3g}..{thf.max():.4g}); ell^2(e) {ell2:.3e}; population e_P on {NP}: ell^2 {ellP:.3e}; residual energy on the fast subspace {float((Qf @ r).norm() ** 2 / (r @ r)):.3f}; {time.time() - t00:.0f}s')
    # the surviving-lift operator on the fast subspace: y_j = M_e J^T q_j
    Ys = torch.stack([Me(JT(X, Qf[j])) for j in range(m)]); B = (Ys @ Ys.T).double().cpu().numpy(); Th = np.diag(thf)
    cr = (Qf @ r).double().cpu().numpy(); mu_g = float(cr @ B @ cr) / float(cr @ Th @ cr)               # GD's own direction on the fast subspace: w_g = P_fast E
    ev, Vc = np.linalg.eigh(np.linalg.inv(np.sqrt(Th)) @ B @ np.linalg.inv(np.sqrt(Th))); c_star = np.linalg.inv(np.sqrt(Th)) @ Vc[:, -1]; mu_star = float(ev[-1])
    c_star = c_star / math.sqrt(float(c_star @ Th @ c_star)); cr_n = cr / math.sqrt(float(cr @ Th @ cr))
    R = dict(ck=CK, seed=K.SEED, npre=NPRE, efrac=EFRAC, tmult=TMULT, nb=NB, np=NP, ms=MS, thr=THR, m_fast=m, theta_fast=thf.tolist(), ell2_e=ell2, ell2_eP=ellP, mu_star=mu_star, mu_g=mu_g, gain=mu_star / mu_g, mu_spectrum=ev.tolist(), smoke=SMK, moves={})
    log(f'   surviving-lift operator on the fast subspace: mu* = {mu_star:.4g}, mu_g (GD\'s own direction) = {mu_g:.4g}, GAIN mu*/mu_g = {mu_star / mu_g:.3g}; spectrum of mu: {np.round(ev[::-1][:5], 3).tolist()} ...; cos(c*, c_g) in the K metric {float(c_star @ Th @ cr_n):+.3f}; {time.time() - t00:.0f}s')
    def save(): R['secs'] = time.time() - t00; json.dump(R, open(OUT, 'w'), default=float)
    save()
    # the moves: delta = T J^T w, with the added output energy ||J delta||^2 / N matched to TMULT x one GD step's on the fast modes
    gX = grad_on(X, Y); Jg = Jv(X, gX); gd_energy = (LR ** 2) * float((Qf @ Jg) @ (Qf @ Jg)) / N            # one GD step's output change energy on the fast subspace
    def score_state(tag):
        r_ = fwd(X) - Y.flatten(); J1 = JT(X, e); JP1 = JT(XP, eP); rP_ = fwd(XP) - YP.flatten()
        return dict(tag=tag, loss=float(r_ @ r_) / N, ell2_e=(2 / N) * float(J1 @ J1), loss_P=float(rP_ @ rP_) / NPo, ell2_eP=(2 / NPo) * float(JP1 @ JP1), eP_r=float(eP @ rP_))
    base = score_state('base')
    def run_ctrl(tag):
        gen2 = torch.Generator(device='cpu'); gen2.set_state(gstate); nxt[0], slot[0] = nxt0, slot0; curve = [score_state(f'{tag}0')]
        for k in range(NCTRL // SL): sgd(SL, NPRE + k * SL, gen2, nxt, slot); curve.append(score_state(f'{tag}{(k + 1) * SL}'))
        return curve
    set_w(w0); ctrl = run_ctrl('ctrl'); R['control'] = ctrl; set_w(w0)
    for name, c in (('designed', c_star), ('gd_dir', cr_n)):
        w = torch.from_numpy(c).float().to(DEV) @ Qf; d = JT(X, w); Jd = Jv(X, d); dn = float((Qf @ Jd) @ (Qf @ Jd)) / N                    # unit-coefficient move; its fast output energy
        for tm, T in [(f'gd{tm:g}', math.sqrt(tm * gd_energy / dn)) for tm in TMULT] + [(f'e{ef:g}', math.sqrt(ef * base['loss'] / dn)) for ef in EFRAC]:   # sizes: TMULT x one GD step's fast output energy; EFRAC x the loss as added fast error
            set_w(w0 + T * d); mv = score_state(f'{name}_{tm}'); Ld = lanczos_out(Kop, T * Jd, 24); slow_sh = float(Ld['tau'][Ld['th'] < THR].sum())
            curve = run_ctrl(f'{name}_{tm}_'); set_w(w0)
            gain0 = mv['ell2_e'] - base['ell2_e']; surv = [(cu['ell2_e'] - cc['ell2_e']) / gain0 if gain0 != 0 else float('nan') for cu, cc in zip(curve, ctrl)]
            R['moves'][f'{name}_{tm}'] = dict(T=T, step_norm=float(T * d.norm()), move=mv, slow_share_output=slow_sh, lift_e=mv['ell2_e'] / base['ell2_e'], lift_eP=mv['ell2_eP'] / base['ell2_eP'], loss_change=mv['loss'] / base['loss'] - 1, loss_P_change=mv['loss_P'] / base['loss_P'] - 1,
                                                 survival=surv, loss_ratio_end=curve[-1]['loss'] / ctrl[-1]['loss'], lossP_ratio_end=curve[-1]['loss_P'] / ctrl[-1]['loss_P'], ell2_eP_ratio_end=curve[-1]['ell2_eP'] / ctrl[-1]['ell2_eP'], eP_r_ratio_end=curve[-1]['eP_r'] / ctrl[-1]['eP_r'])
            log(f'   move {name} {tm} (T {T:.3g}, |delta| {T * float(d.norm()):.3g}): lift of e x{mv["ell2_e"] / base["ell2_e"]:.3f}, of e_P x{mv["ell2_eP"] / base["ell2_eP"]:.3f}; loss x{mv["loss"] / base["loss"]:.3f} (P x{mv["loss_P"] / base["loss_P"]:.3f}); slow share of the output change {slow_sh:.3f}; '
                f'after {NCTRL} SGD steps: survival {surv[len(surv) // 4]:.2f} / {surv[len(surv) // 2]:.2f} / {surv[-1]:.2f}, loss / control {curve[-1]["loss"] / ctrl[-1]["loss"]:.4f} (P {curve[-1]["loss_P"] / ctrl[-1]["loss_P"]:.4f}), e_P leverage / control {curve[-1]["ell2_eP"] / ctrl[-1]["ell2_eP"]:.3f}, <e_P, r> / control {curve[-1]["eP_r"] / ctrl[-1]["eP_r"]:.4f}; {time.time() - t00:.0f}s'); save()
    log(f'wrote {OUT} ({time.time() - t00:.0f}s)')


if __name__ == '__main__':
    main()
