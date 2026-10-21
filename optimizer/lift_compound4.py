"""TEST (2026-10-20; RKHS_FIBER.md 10.6, the return test of the floor's second-order direction; predictions written there first).

Cycles from a stored checkpoint, no SOAP anywhere:
  (1) NF FIT STEPS: the exact kernel step of the stage (10-iteration CG Gauss-Newton on a fresh NFB-pair batch, stage-error guard);
  (2) (drive arm) the FLOOR DIRECTION v*: on a fresh NB-pair probe batch, e = its held direction (Krylov-slow part at gamma = GAM x top),
      Pi = I - (2/N) J^T K^+ P_{>gamma} J (the K^+ P solve by a Lanczos of MSP steps from the vector being projected), v* = the top Ritz vector of
      Pi (4/N) M_e^2 Pi (Lanczos ML steps, warm start from the previous cycle's v*), projected PASSES more times by Pi and normalised; the sign
      chosen to continue the previous cycle's direction (Q is even in v, so the lift is the same for both signs; the sign only sets the
      displacement's continuity), then one NUDGE theta <- theta + T v*;
  EPS > 0 (RKHS_FIBER 10.7): the LOSS BUDGET; the nudge t_k <= T is the larger root of t (2/N_S) <r_S, J_S v> + t^2 ||J_S v||^2 / N_S = EPS x (the
      fit's progress on S this cycle), zero when the fit made no progress; the direction estimate is updated every cycle regardless;
  fixed-set scoring (same 64-pair set S in every arm) after the fit steps and after the nudge: F_gamma, slow share, loss, the leverage of the
  FIXED e_S and <e_S, r>; losses on I and H; per nudge: the fast share of J v*, the predicted lift (2/N) t^2 ||M_e v*||^2 / ell^2 on the probe
  batch, the realised lift on the probe batch's e and on S's e_S, cos(v*_k, v*_{k-1}); the RETURNED FRACTION after the next cycle's fit steps.
  LIFT=0: control (fit only). NCOOL fit-only cycles appended.
  python lift_compound4.py  (env SEED, CK, NC, NCOOL, NF, NCG, RHO, NB, NS, NI, NH, NFB, MS, MSP, ML, PASSES, GAM, T, LIFT, PSMOKE, OUT)"""
import os, sys, math, json, time
import numpy as np, torch, torch.nn.functional as F
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lift_probe as LP
from lift_probe import K, DEV, log, net, params, flat, pairs, fwd, loss_on, grad_on, JT, Jv, Mv, set_w, lanczos_out, slow_part, lanczos_par, ritz, n
E = os.environ.get
NC = int(E('NC', 20)); NCOOL = int(E('NCOOL', 0)); NF = int(E('NF', 5)); NCG = int(E('NCG', 10)); RHO = float(E('RHO', 0.1)); NB = int(E('NB', 16)); NS = int(E('NS', 64)); NI = int(E('NI', 16)); NH = int(E('NH', 128)); NFB = int(E('NFB', 32))
MS = int(E('MS', 32)); MSP = int(E('MSP', 64)); ML = int(E('ML', 8)); PASSES = int(E('PASSES', 2)); GAM = float(E('GAM', 1e-3)); T = float(E('T', 0.05)); EPS = float(E('EPS', 0)); LIFT = int(E('LIFT', 1)); SMK = int(E('PSMOKE', 0))
if SMK: NC, NCOOL, NF, NCG, NB, NS, NI, NH, NFB, MS, MSP, ML = 2, 1, 2, 4, 4, 4, 4, 8, 4, 6, 6, 3
CK = LP.CK; TAG = 'ctrl' if not LIFT else f'floor_t{T:g}' + (f'_eps{EPS:g}' if EPS > 0 else '')
OUT = os.path.expandvars(E('OUT', f'$SCRATCH/kx_tests/lift_compound4_{CK.replace(":", "")}_s{K.SEED}_{TAG}{"_smoke" if SMK else ""}.json'))


def main():
    t00 = time.time(); kind_, step = CK.split(':')
    st = torch.load(os.path.expandvars(f'$SCRATCH/swin_long24/state/L_{kind_}_s{K.SEED}/state_{step}.pt'), weights_only=False, map_location='cpu'); net.load_state_dict(st['net']); del st
    torch.backends.cuda.matmul.allow_tf32 = False; torch.backends.cudnn.allow_tf32 = False
    w0 = flat([p.detach().clone() for p in params])
    XS, YS = pairs(NS, 41); XI, YI = pairs(NI, 22); XH, YH = pairs(NH, 23); XS, YS, XI, YI = XS.to(DEV), YS.to(DEV), XI.to(DEV), YI.to(DEV); NSo = XS[0].numel() * NS
    KopS = lambda u: (2 / NSo) * Jv(XS, JT(XS, u)); keys = iter(range(51, 51 + 10 * (NC + 1)))
    Gop = lambda X: (lambda v: (2 / X[0].numel() / len(X)) * JT(X, Jv(X, v)))

    def score(tag):
        r = fwd(XS) - YS.flatten(); L = lanczos_out(KopS, r, MS); top = float(L['th'].max()); gam = GAM * top; Eg = slow_part(L, gam); nEg = float(Eg.norm())
        out = dict(F_gamma=nEg ** 2 / NSo, slow_share=nEg ** 2 / float(r @ r), loss_S=float(r @ r) / NSo, top=top, tag=tag)
        if score.e is None: score.e = Eg / nEg
        Je = JT(XS, score.e); out['ell2_eS'] = (2 / NSo) * float(Je @ Je); out['eS_r'] = float(score.e @ r); out['cos_eS_slow'] = float(abs(score.e @ Eg) / nEg)
        out['loss_I'] = loss_on(XI, YI); out['loss_H'] = loss_on(XH, YH); return out
    score.e = None

    def fit_step(key):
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

    state = dict(v_prev=None, JTe_probe=None, e_probe=None, X_probe=None, N_probe=None)
    def floor_nudge(cyc, dL):                                       # dL = the fit's progress on S this cycle (loss budget, RKHS_FIBER 10.7)
        X, Y = pairs(NB, next(keys)); X, Y = X.to(DEV), Y.to(DEV); N = X[0].numel() * NB; Kop = lambda u: (2 / N) * Jv(X, JT(X, u))
        r = fwd(X) - Y.flatten(); L = lanczos_out(Kop, r, MS); top = float(L['th'].max()); gam = GAM * top; Eg = slow_part(L, gam); e = Eg / Eg.norm()
        JTe = JT(X, e); ell2 = (2 / N) * float(JTe @ JTe); Me = lambda v: Mv(X, e, v)
        def Kplus_fast(u):
            Lu = lanczos_out(Kop, u, MSP); th_ = Lu['th']; c = Lu['S'] @ (np.where(th_ > gam, 1.0 / np.maximum(th_, 1e-30), 0.0) * Lu['S'][0])
            return (2 / N) * JT(X, Lu['b0'] * (torch.from_numpy(c).float().to(DEV) @ Lu['Q']))
        def Pi(v): return v - Kplus_fast(Jv(X, v))
        def fast_share(u): Lu = lanczos_out(Kop, u, MS); return float(Lu['tau'][Lu['th'] > gam].sum())
        A = lambda v: Pi((4 / N) * Me(Me(Pi(v))))
        start = state['v_prev'] if state['v_prev'] is not None else None
        if start is None:
            thA, SA, resA, QA = lanczos_par(A, ML, 11 + K.SEED); i = int(np.argmax(thA)); v = ritz(QA, SA, i); kap = float(thA[i]); res = float(resA[i]); del QA
        else:                                                           # warm start: power iteration from the previous v*
            v = start.clone(); kap = float('nan')
            for _ in range(ML): w_ = A(v); kap = float(v @ w_); v = w_ / w_.norm()
            res = float('nan')
        for _ in range(PASSES): v = Pi(v)
        v /= v.norm(); fs = fast_share(Jv(X, v))
        if state['v_prev'] is not None and float(v @ state['v_prev']) < 0: v = -v
        cos_prev = float(v @ state['v_prev']) if state['v_prev'] is not None else 1.0; state['v_prev'] = v.clone()
        t = T; gate = {}
        if EPS > 0:                                                     # LOSS BUDGET: the nudge may cost at most EPS x the fit's progress on S; cost model exact on S to second order in t
            JvS = Jv(XS, v); rS = fwd(XS) - YS.flatten(); a_ = float(JvS @ JvS) / NSo; b_ = (2 / NSo) * float(rS @ JvS); budget = EPS * dL
            t = min(T, (-b_ + math.sqrt(b_ * b_ + 4 * a_ * budget)) / (2 * a_)) if budget > 0 else 0.0
            gate = dict(dL=dL, budget=budget, a=a_, b=b_, t=t, cost_pred=b_ * t + a_ * t * t)
        Mw = Me(v); pred = (2 / N) * float((JTe + t * Mw) @ (JTe + t * Mw)) / ell2
        base = flat([p.detach() for p in params]); LB0 = float(F.mse_loss(fwd(X), Y.flatten()))
        set_w(base + t * v); J1 = JT(X, e); real = (2 / N) * float(J1 @ J1) / ell2; LB1 = float(F.mse_loss(fwd(X), Y.flatten()))
        rec = dict(kappa=kap, t=t, gate=gate, ritz_residual=res, fast_share_Jv=fs, cos_v_prev=cos_prev, ell2_probe=ell2, slow_share_probe=float(Eg @ Eg) / float(r @ r), top_probe=top,
                   lift_pred_probe=pred, lift_real_probe=real, loss_probe_before=LB0, loss_probe_after=LB1, Q_e_unit_over_ell2=(2 / N) * float(Mw @ Mw) / ell2)
        log(f'   cycle {cyc} floor direction: kappa {kap:.4g} (residual {res:.2g}), fast share of J v* {fs:.3f} after {PASSES} projector passes, cos(v*, prev) {cos_prev:+.3f}; nudge {t:.4f}' + (f' (budget {gate["budget"]:.2e} of dL {dL:.2e}, cost pred {gate["cost_pred"]:.2e})' if gate else '') + f': lift on the probe batch predicted x{pred:.3f} realised x{real:.3f}; probe loss {LB0:.4e} -> {LB1:.4e} (x{LB1 / LB0:.4f})')
        return rec

    R = dict(ck=CK, seed=K.SEED, lift=LIFT, T=T, eps=EPS, nc=NC, ncool=NCOOL, nf=NF, ncg=NCG, nb=NB, ns=NS, ms=MS, msp=MSP, ml=ML, passes=PASSES, gam_rel=GAM, smoke=SMK, cycles=[])
    s0 = score('start'); R['start'] = s0
    def save(): R['secs'] = time.time() - t00; json.dump(R, open(OUT, 'w'), default=float)
    log(f'== lift_compound4 {CK} seed {K.SEED} {TAG}: {NC} cycles x ({NF} CG-{NCG} fit steps' + (f' + floor direction on {NB} pairs, nudge {T})' if LIFT else ')') + f' + {NCOOL} cooldown cycles; S: F_gamma {s0["F_gamma"]:.3e}, slow share {s0["slow_share"]:.3f}, leverage of e_S {s0["ell2_eS"]:.3e}, <e_S, r> {s0["eS_r"]:+.3e}, loss S {s0["loss_S"]:.4e} I {s0["loss_I"]:.4e} H {s0["loss_H"]:.4e}; {time.time() - t00:.0f}s'); save()
    prev_after_nudge = None; prev_loss_S = s0['loss_S']
    for cyc in range(NC + NCOOL):
        tc = time.time(); rec = dict(cycle=cyc, cooldown=(cyc >= NC))
        fits = [fit_step(1000 + 100 * cyc + k) for k in range(NF)]
        rec['fit'] = dict(rho_max=max(f_['rho'] for f_ in fits), s_min=min(f_['s'] for f_ in fits), step_norm_mean=float(np.mean([f_['step_norm'] for f_ in fits])))
        rec['after_fit'] = score('after_fit')
        if LIFT and prev_after_nudge is not None:                     # the RETURNED FRACTION of the previous nudge's lift of e_S after these fit steps
            gain = prev_after_nudge['ell2_eS'] - prev_after_nudge['ell2_before_nudge']; rec['returned_fraction'] = (prev_after_nudge['ell2_eS'] - rec['after_fit']['ell2_eS']) / gain if gain > 0 else float('nan')
        if LIFT and cyc < NC:
            rec['drive'] = floor_nudge(cyc, prev_loss_S - rec['after_fit']['loss_S']); rec['after_nudge'] = score('after_nudge'); rec['after_nudge']['ell2_before_nudge'] = rec['after_fit']['ell2_eS']; prev_after_nudge = rec['after_nudge']
            a, b = rec['after_fit'], rec['after_nudge']
            log(f'   cycle {cyc} nudge on S: F_gamma x{b["F_gamma"] / a["F_gamma"]:.3f}, leverage of e_S x{b["ell2_eS"] / a["ell2_eS"]:.3f}, loss S x{b["loss_S"] / a["loss_S"]:.3f} H x{b["loss_H"] / a["loss_H"]:.3f}' + (f'; previous nudge returned fraction {rec["returned_fraction"]:.3f}' if 'returned_fraction' in rec else ''))
        fin = rec.get('after_nudge', rec['after_fit']); prev_loss_S = fin['loss_S']; rec['secs'] = time.time() - tc; R['cycles'].append(rec); save()
        log(f'   cycle {cyc}{" (cooldown)" if cyc >= NC else ""} end: S F_gamma {fin["F_gamma"]:.3e} (x{fin["F_gamma"] / s0["F_gamma"]:.3f}), leverage of e_S {fin["ell2_eS"]:.3e} (x{fin["ell2_eS"] / s0["ell2_eS"]:.3f}), <e_S, r> {fin["eS_r"]:+.3e} (x{fin["eS_r"] / s0["eS_r"]:.3f}); '
            f'loss S {fin["loss_S"]:.4e} (x{fin["loss_S"] / s0["loss_S"]:.3f}) I {fin["loss_I"]:.4e} (x{fin["loss_I"] / s0["loss_I"]:.3f}) H {fin["loss_H"]:.4e} (x{fin["loss_H"] / s0["loss_H"]:.3f}); fit rho max {rec["fit"]["rho_max"]:.3g}; {rec["secs"]:.0f}s')
    set_w(w0); log(f'wrote {OUT} ({time.time() - t00:.0f}s)')


if __name__ == '__main__':
    main()
