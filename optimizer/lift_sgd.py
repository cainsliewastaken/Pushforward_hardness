"""TEST (2026-10-20; RKHS_FIBER.md 10.8): plain gradient descent on the loss, with lift steps during the held-learning-rate phase, then a
decay; against gradient descent alone. Predictions are written in the note before this runs.
  TRAINING   from the stored state CK: NSTEP SGD steps on BS-pair batches drawn from a buffer of NBUF data chunks, one chunk replaced
             every REPL steps (swin_kalman.py's stream; no momentum, no weight decay), learning rate LR held for
             NHOLD steps then linear to 0 over the remaining NSTEP - NHOLD (the decay = the cooldown);
  LIFT STEP  (LIFT=1) every KL steps while step < NHOLD: on a fresh NB-pair probe batch, e = its held direction (Krylov-slow part of the
             residual at gamma = GAM x top of K), the FLOOR DIRECTION v* = top eigenvector of Pi (4/N) M_e^2 Pi (Pi = I - (2/N) J^T K^+ P_{>gamma} J,
             the projector onto the directions whose output change the fit cannot see; MSP-step Lanczos for K^+ P; first estimate by an
             ML0-step Lanczos, then ML power steps warm-started from the previous v*; PASSES more projector passes), its SIGN chosen so the
             first-order loss change t (2/N) <r, J v*> is negative (SIGN=1; the lift is second order and even in the sign) or continued
             from the previous v* (SIGN=0); the weights displaced by T v* (outside the optimizer: there is no optimizer state);
  SCORING    every SL steps the leverage of the fixed e_S, <e_S, r> and the loss on S (one J^T product); every SC steps on one fixed NS-pair set S (same in every arm): loss, F_gamma = ||E_gamma||^2 / N, slow share, the leverage
             (2/N) ||J^T e_S||^2 of the FIXED held direction e_S (S's held direction at the start), <e_S, r>; every VAL steps and at the
             end: the loss on the fixed held-out set H (NH pairs) and on I (NI pairs). Divergence guard: loss on S above 10 x start stops the run.
  MODE=tau (RKHS_FIBER 10.9/10.10): the FLOW-MAP DIRECTION v_tau = top eigenvector of Phi_tau M_e^2 Phi_tau, Phi_tau = exp(-tau H), H the full loss
             Hessian on the probe batch (ME-step Lanczos, negative Ritz values weighted 1), TAU = LR x KL unless set; EPS > 0: the loss budget of 10.7
             on the persistent cost (the output change of Phi_tau v on S). PROJ=1 (10.11): the lift-preserving fitter, g' = g - max(0, <g, u>) u,
             u = grad ell^2(e) of the last probe batch's held direction, refreshed every PU steps (a probe drawn at the start when LIFT=0).
  WHOLE=1 (10.16): the whole-error lift every step, delta = -lr g + tau m_perp (m = EMA_BETA of (2/N) M_E g, m_perp its part orthogonal to g,
             tau = RHO lr ||g|| / ||m_perp||), kept in the cooldown when WHOLEC=1; no lift steps, no probe.
  TILT=1 (10.24): the tilt x = -s y, y = P M_E (I - P) a_e, (I - P) = exp(-TAUP G) (default TAUP = lr x 100) by an MEP-step Lanczos, P = I - that;
             TE=E: e = the batch residual's direction; TE=S: e = the fixed scoring direction e_S; s = RHO lr ||g|| / ||y||; refreshed every WEVERY steps.
  LRC > 0 (10.13): after NHOLD the learning rate is the constant LRC (a cooldown with a uniform clock in integrated lr) instead of the linear
             decay; PROJC = whether the lift-preserving fitter stays on during that cooldown (default = PROJ). CTRL = the control arm's json
             (10.15): the cooldown stops once the stock ratio to the control is <= STOP_STOCK and the loss-S ratio changed by <= STOP_DL over
             the last STOP_WIN steps (checked every SC steps after NHOLD + STOP_MIN); NSTEP is then a cap.
  python lift_sgd.py  (env SEED, CK, LR, NSTEP, NHOLD, BS, KL, T, LIFT, SIGN, MODE, TAU, ME, NPI, EPS, NB, NS, NI, NH, MS, MSP, ML, ML0, PASSES, GAM, SC, SL, VAL, TF32, PSMOKE, OUT)"""
import os, sys, json, math, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, torch, torch.nn.functional as F
import lift_probe as LP
from lift_probe import K, DEV, log, net, params, NAMES, flat, unflat, pairs, fwd, loss_on, grad_on, JT, Jv, Mv, set_w, lanczos_out, slow_part, lanczos_par, ritz, n
E = os.environ.get
LR = float(E('LR', 5e-3)); NSTEP = int(E('NSTEP', 6000)); NHOLD = int(E('NHOLD', 4800)); BS = int(E('BS', 128)); KL = int(E('KL', 100)); T = float(E('T', 0.05))
LIFT = int(E('LIFT', 1)); SIGN = int(E('SIGN', 1)); MODE = E('MODE', 'pi'); TAU = float(E('TAU', 0)); ME = int(E('ME', 20)); NPI = int(E('NPI', 6)); EPS = float(E('EPS', 0)); PROJ = int(E('PROJ', 0)); PU = int(E('PU', 10)); LRC = float(E('LRC', 0)); PROJC = int(E('PROJC', PROJ)); CTRL = E('CTRL', ''); STOP_STOCK = float(E('STOP_STOCK', 1.05)); STOP_DL = float(E('STOP_DL', 0.002)); STOP_WIN = int(E('STOP_WIN', 1000)); STOP_MIN = int(E('STOP_MIN', 1000)); WHOLE = int(E('WHOLE', 0)); RHO = float(E('RHO', 0.5)); BETA = float(E('BETA', 0.9)); WHOLEC = int(E('WHOLEC', 1)); WEVERY = int(E('WEVERY', 1)); TILT = int(E('TILT', 0)); TE = E('TE', 'E'); TAUP = float(E('TAUP', 0)); MEP = int(E('MEP', 12)); NB = int(E('NB', 16)); NS = int(E('NS', 64)); NI = int(E('NI', 64)); NH = int(E('NH', 256)); MS = int(E('MS', 32)); MSP = int(E('MSP', 48))
ML = int(E('ML', 5)); ML0 = int(E('ML0', 8)); PASSES = int(E('PASSES', 2)); GAM = float(E('GAM', 1e-3)); SC = int(E('SC', 100)); SL = int(E('SL', 25)); NBUF = int(E('NBUF', 8)); REPL = int(E('REPL', 100)); VAL = int(E('VAL', 500)); TF32 = int(E('TF32', 1)); SMK = int(E('PSMOKE', 0))
if SMK: NSTEP, NHOLD, BS, KL, NB, NS, NI, NH, MS, MSP, ML, ML0, SC, SL, VAL, NBUF, REPL = 30, 20, 8, 10, 4, 8, 8, 8, 6, 8, 2, 3, 10, 5, 10, 2, 10
if MODE == 'tau' and TAU <= 0: TAU = LR * KL                              # the horizon = the integrated lr to the next lift step
CK = E('CK', 'soap:18000'); TAG = E('TAG', f'tilt{TE}_rho{RHO:g}' if TILT else (f'whole_rho{RHO:g}_b{BETA:g}' + ('' if WHOLEC else '_hold')) if WHOLE else ('ctrl' + ('_proj' if PROJ else '')) if not LIFT else f'T{T:g}_k{KL}' + (f'_tau{TAU:g}' if MODE == 'tau' else ('_free' if MODE == 'free' else '')) + (f'_eps{EPS:g}' if EPS > 0 else '') + ('_proj' if PROJ else '') + (f'_cool{LRC:g}' + ('p' if PROJC else '') if LRC > 0 else '') + ('' if SIGN == 1 else ('_cont' if SIGN == 0 else '_lsign')))
OUT = os.path.expandvars(E('OUT', f'$SCRATCH/kx_tests/lift_sgd_{CK.replace(":", "")}_s{K.SEED}_{TAG}{"_smoke" if SMK else ""}.json'))


def main():
    t00 = time.time(); kind_, step0 = CK.split(':')
    st = torch.load(os.path.expandvars(f'$SCRATCH/swin_long24/state/L_{kind_}_s{K.SEED}/state_{step0}.pt'), weights_only=False, map_location='cpu'); net.load_state_dict(st['net']); del st
    torch.backends.cuda.matmul.allow_tf32 = False; torch.backends.cudnn.allow_tf32 = False
    XS, YS = pairs(NS, 41); XI, YI = pairs(NI, 22); XH, YH = pairs(NH, 23); XS, YS, XI, YI = XS.to(DEV), YS.to(DEV), XI.to(DEV), YI.to(DEV); NSo = XS[0].numel() * NS
    KopS = lambda u: (2 / NSo) * Jv(XS, JT(XS, u))

    def score(step):
        r = fwd(XS) - YS.flatten(); L = lanczos_out(KopS, r, MS); top = float(L['th'].max()); gam = GAM * top; Eg = slow_part(L, gam); nEg = float(Eg.norm())
        out = dict(step=step, loss_S=float(r @ r) / NSo, F_gamma=nEg ** 2 / NSo, slow_share=nEg ** 2 / float(r @ r), top=top)
        # REGIME DIAGNOSTIC (10.16): from the residual's spectral measure on K (Ritz values th, weights tau): the Rayleigh quotient r^T K r / r^T r = the
        # instantaneous removal rate of the loss per unit integrated lr under gradient flow on S; the share of the residual's energy the REMAINING
        # schedule cannot remove (theta A_rem < 1, the held share for the remaining budget); and Theorem 19's frozen-kernel prediction of the share
        # the remaining schedule removes, sum tau (1 - exp(-2 theta A_rem)).
        A_rem = (LR * (NHOLD - step) if step < NHOLD else 0.0) + (LRC * (NSTEP - max(step, NHOLD)) if LRC > 0 else LR * (NSTEP - max(step, NHOLD)) / 2)
        th_, tau_ = L['th'], L['tau']; out['rayleigh'] = float((th_ * tau_).sum()); out['A_rem'] = A_rem
        out['held_share_rem'] = float(tau_[th_ * max(A_rem, 1e-12) < 1].sum()); out['pred_removable_rem'] = float((tau_ * (1 - np.exp(-2 * th_ * A_rem))).sum())
        # GAUGE DIAGNOSTIC (10.17): the squared norms of the parameter groups whose scale is a symmetry of the function (q/k projections under QK-norm;
        # RMSNorm gains against their following linear): tr K changes along these at zero change of the error, so a "lift" along them is a
        # learning-rate change, not feature learning
        with torch.no_grad():
            grp = {'qk': 0.0, 'gain': 0.0, 'v_proj_mlp': 0.0, 'head_embed': 0.0, 'all': 0.0}
            for nm, p_ in zip(NAMES, params):
                v_ = float((p_ * p_).sum()); grp['all'] += v_
                if '.q.' in nm or '.k.' in nm: grp['qk'] += v_
                elif 'norm' in nm: grp['gain'] += v_
                elif 'head' in nm or 'embed' in nm: grp['head_embed'] += v_
                else: grp['v_proj_mlp'] += v_
            out['wnorm2'] = grp
        if score.e is None: score.e = Eg / nEg
        Je = JT(XS, score.e); out['ell2_eS'] = (2 / NSo) * float(Je @ Je); out['eS_r'] = float(score.e @ r); out['cos_eS_slow'] = float(abs(score.e @ Eg) / nEg); return out
    score.e = None
    def score_lev(step, g=None):                                     # the cheap score: the leverage of the fixed e_S, <e_S, r>, and the REMOVAL RATE of the error along e_S by the training gradient, <J_S^T e_S, g_B> (the change of <e_S, r> per unit lr under the step -lr g_B)
        r = fwd(XS) - YS.flatten(); Je = JT(XS, score.e); out = dict(step=step, loss_S=float(r @ r) / NSo, ell2_eS=(2 / NSo) * float(Je @ Je), eS_r=float(score.e @ r))
        if g is not None: out['rate_eS'] = float(Je @ g); out['cos_JTe_g'] = float(Je @ g) / (float(Je.norm()) * float(g.norm()) + 1e-30)
        return out
    def sgd_grad(X, Y):                                              # the training gradient, TF32 allowed (the probe and the scores stay fp32)
        torch.backends.cuda.matmul.allow_tf32 = bool(TF32); torch.backends.cudnn.allow_tf32 = bool(TF32)
        try: return grad_on(X, Y)
        finally: torch.backends.cuda.matmul.allow_tf32 = False; torch.backends.cudnn.allow_tf32 = False

    # TRAINING STREAM as swin_kalman.py's: a buffer of NBUF data chunks (K.CH frames each) in CPU memory, one chunk replaced every REPL steps,
    # batches drawn uniformly from the buffer (the h5 file is 152 GB in 256 MB chunks; drawing pairs one at a time reads two chunks per pair)
    CH = K.CH; XB = torch.empty(NBUF * CH, 256, 256); YB = torch.empty(NBUF * CH, 256, 256); crng = np.random.default_rng([4242, K.SEED]); order = crng.permutation(K.starts); slot = [0]; nxt = [0]
    def load_chunk(j):
        c0 = int(order[nxt[0] % len(order)]); nxt[0] += 1; fr = (torch.from_numpy(np.asarray(K.om[c0:c0 + CH + K.LEAD], dtype=np.float32)) - K.TM) / K.TS
        XB[j * CH:(j + 1) * CH] = fr[:CH]; YB[j * CH:(j + 1) * CH] = (fr[K.LEAD:] - fr[:-K.LEAD]) / K.YSC
    for j in range(NBUF): load_chunk(j)
    bgen = torch.Generator(device='cpu'); bgen.manual_seed(1000 + K.SEED)
    def train_batch(step):
        if step % REPL == 0: load_chunk(slot[0]); slot[0] = (slot[0] + 1) % NBUF
        idx = torch.randint(0, NBUF * CH, (BS,), generator=bgen); return XB[idx].to(DEV)[:, None], YB[idx].to(DEV)[:, None]
    log(f'   training stream: buffer of {NBUF} chunks x {CH} pairs, one replaced every {REPL} steps; {time.time() - t00:.0f}s')

    state = dict(v_prev=None, Xp=None, ep=None, u=None, removed=0.0, norm2=0.0, hits=0, nsteps=0)
    def lift_step(step, key, dL):
        X, Y = pairs(NB, key); X, Y = X.to(DEV), Y.to(DEV); N = X[0].numel() * NB; Kop = lambda u: (2 / N) * Jv(X, JT(X, u))
        r = fwd(X) - Y.flatten(); L = lanczos_out(Kop, r, MS); top = float(L['th'].max()); gam = GAM * top; Eg = slow_part(L, gam); e = Eg / Eg.norm()
        JTe = JT(X, e); ell2 = (2 / N) * float(JTe @ JTe); Me = lambda v: Mv(X, e, v); state['Xp'], state['ep'] = X, e; state['u'] = None
        def Kplus_fast(u):
            Lu = lanczos_out(Kop, u, MSP); th_ = Lu['th']; c = Lu['S'] @ (np.where(th_ > gam, 1.0 / np.maximum(th_, 1e-30), 0.0) * Lu['S'][0])
            return (2 / N) * JT(X, Lu['b0'] * (torch.from_numpy(c).float().to(DEV) @ Lu['Q']))
        def Pi(v): return v - Kplus_fast(Jv(X, v))
        def fast_share(u): Lu = lanczos_out(Kop, u, MS); return float(Lu['tau'][Lu['th'] > gam].sum())
        if MODE == 'free':                                              # the unconstrained lift direction: top eigenvector of M_e^2 (10.14's test used it at probe 256), warm-started
            if state['v_prev'] is None:
                gen = torch.Generator(device=DEV); gen.manual_seed(5 + K.SEED); v = torch.randn(n, device=DEV, generator=gen); v /= v.norm()
            else: v = state['v_prev'].clone()
            kap = float('nan')
            for _ in range(NPI): w_ = Me(Me(v)); kap = (4 / N) * float(v @ w_); v = w_ / w_.norm()
            pv = v; fs = fast_share(Jv(X, v))
        elif MODE == 'tau':                                             # RKHS_FIBER 10.9: v_tau = top eigenvector of Phi_tau M_e^2 Phi_tau, Phi_tau = exp(-tau H), H the full loss Hessian on the probe batch
            Gv = lambda v: (2 / N) * JT(X, Jv(X, v)); Mr = lambda v: (2 / N) * Mv(X, r, v); Hv = lambda v: Gv(v) + Mr(v)
            def Phi(v):
                nv = float(v.norm()); Q = torch.zeros(ME, n, device=DEV); Q[0] = v / nv; Tm = np.zeros((ME, ME)); mm = ME
                for j in range(ME):
                    w = Hv(Q[j]); Tm[j, j] = float(w @ Q[j])
                    for _ in range(2): w = w - Q[:j + 1].T @ (Q[:j + 1] @ w)
                    b_ = float(w.norm())
                    if j + 1 < ME:
                        if b_ < 1e-12: mm = j + 1; break
                        Tm[j, j + 1] = Tm[j + 1, j] = b_; Q[j + 1] = w / b_
                th, S_ = np.linalg.eigh(Tm[:mm, :mm]); c = S_ @ (np.exp(-TAU * np.maximum(th, 0.0)) * S_[0]); return nv * (torch.from_numpy(c).float().to(DEV) @ Q[:mm])
            A = lambda v: Phi((4 / N) * Me(Me(Phi(v))))
            if state['v_prev'] is None:
                gen = torch.Generator(device=DEV); gen.manual_seed(5 + K.SEED); v = torch.randn(n, device=DEV, generator=gen); v /= v.norm()
                for _ in range(NPI): w_ = Me(Me(v)); v = w_ / w_.norm()                     # start from the unconstrained lift direction
            else: v = state['v_prev'].clone()
            kap = float('nan')
            for _ in range(NPI): w_ = A(v); kap = float(v @ w_); v = w_ / w_.norm()
            v /= v.norm(); pv = Phi(v); fs = fast_share(Jv(X, v))
        else:
            A = lambda v: Pi((4 / N) * Me(Me(Pi(v))))
            if state['v_prev'] is None:
                thA, SA, resA, QA = lanczos_par(A, ML0, 11 + K.SEED); i = int(np.argmax(thA)); v = ritz(QA, SA, i); kap = float(thA[i]); del QA
            else:
                v = state['v_prev'].clone(); kap = float('nan')
                for _ in range(ML): w_ = A(v); kap = float(v @ w_); v = w_ / w_.norm()
            for _ in range(PASSES): v = Pi(v)
            v /= v.norm(); pv = v; fs = fast_share(Jv(X, v))
        if state['v_prev'] is not None and float(v @ state['v_prev']) < 0: v = -v
        cos_prev = float(v @ state['v_prev']) if state['v_prev'] is not None else 1.0; state['v_prev'] = v.clone()
        Jv_ = Jv(X, v); b = (2 / N) * float(r @ Jv_); a = float(Jv_ @ Jv_) / N            # loss change along t v: b t + a t^2 (exact to second order)
        if SIGN == 2:                                                   # sign by the FIRST-ORDER LIFT of the probe's e: <M_e v, J^T e> > 0 (10.12's alternation: the loss sign flips the orientation on alternate steps and undoes the previous lift)
            if float(Me(v) @ JTe) < 0: v = -v; pv = -pv; b = -b
        elif SIGN and b > 0: v = -v; pv = -pv; b = -b                                   # SIGN=1: the sign whose first-order loss change is negative
        t = T; gate = {}
        if EPS > 0:                                                     # LOSS BUDGET (10.7) on the PERSISTENT cost (10.10): the output change of Phi v on S, at most EPS x the loss drop on S over the last interval
            JvS = Jv(XS, pv); rS = fwd(XS) - YS.flatten(); a_ = float(JvS @ JvS) / NSo; b_ = (2 / NSo) * float(rS @ JvS); budget = EPS * dL
            t = min(T, (-b_ + math.sqrt(b_ * b_ + 4 * a_ * budget)) / (2 * a_)) if (budget > 0 and a_ > 0) else 0.0
            gate = dict(dL=dL, budget=budget, a=a_, b=b_, t=t, cost_pred=b_ * t + a_ * t * t)
        Mw = Me(v); pred = (2 / N) * float((JTe + t * Mw) @ (JTe + t * Mw)) / ell2; LB0 = float(r @ r) / N
        with torch.no_grad():
            for p, x in zip(params, unflat(v)): p.add_(t * x)
        J1 = JT(X, e); real = (2 / N) * float(J1 @ J1) / ell2; LB1 = float(F.mse_loss(fwd(X), Y.flatten()))
        rec = dict(step=step, t=t, gate=gate, kappa=kap, fast_share_Jv=fs, cos_v_prev=cos_prev, ell2_probe=ell2, slow_share_probe=float(Eg @ Eg) / float(r @ r), top_probe=top, a=a, b=b,
                   cost_pred=b * t + a * t * t, cost_quad=a * t * t, phi_norm=float(pv.norm()), lift_pred_probe=pred, lift_real_probe=real, loss_probe_before=LB0, loss_probe_after=LB1)
        log(f'   step {step} lift step: kappa {kap:.4g}, fast share of J v {fs:.3f}, |Phi v| {float(pv.norm()):.3f}, cos(v, prev) {cos_prev:+.3f}; t {t:.4f}' + (f' (budget {gate["budget"]:.2e} of dL {dL:.2e}, persistent cost pred {gate["cost_pred"]:.2e})' if gate else '') +
            f'; sign term b t {b * t:+.3e}, quadratic a t^2 {a * t * t:.3e} (loss {LB0:.4e}); lift on the probe predicted x{pred:.3f} realised x{real:.3f}; probe loss {LB0:.4e} -> {LB1:.4e} (x{LB1 / LB0:.4f}); {time.time() - t00:.0f}s')
        return rec

    R = dict(ck=CK, seed=K.SEED, tag=TAG, lift=LIFT, sign=SIGN, lr=LR, nstep=NSTEP, nhold=NHOLD, bs=BS, kl=KL, T=T, nb=NB, ns=NS, ni=NI, nh=NH, ms=MS, msp=MSP, ml=ML, ml0=ML0, passes=PASSES, gam_rel=GAM, sc=SC, smoke=SMK,
             scores=[], levs=[], lifts=[], vals=[], sl=SL, tf32=TF32, nbuf=NBUF, repl=REPL, mode=MODE, tau=TAU, me=ME, npi=NPI, eps=EPS, proj=PROJ, pu=PU, lrc=LRC, projc=PROJC, whole=WHOLE, rho=RHO, beta=BETA, wholec=WHOLEC, wevery=WEVERY, tilt=TILT, te=TE, taup=TAUP, mep=MEP, ctrl=CTRL, stop=dict(stock=STOP_STOCK, dl=STOP_DL, win=STOP_WIN, min=STOP_MIN))
    def save(): R['secs'] = time.time() - t00; json.dump(R, open(OUT, 'w'), default=float)
    s0 = score(0); R['scores'].append(s0); prev_loss_S = s0['loss_S']; v0 = dict(step=0, loss_H=loss_on(XH, YH), loss_I=loss_on(XI, YI)); R['vals'].append(v0)
    log(f'== lift_sgd {CK} seed {K.SEED} {TAG}: {NSTEP} SGD steps (lr {LR:g} held {NHOLD}, then linear to 0), batch {BS}' + (f'; lift step T {T:g} every {KL} steps, sign {"by first-order loss change" if SIGN else "continued"}' if LIFT else '') +
        f'; start: loss S {s0["loss_S"]:.4e} H {v0["loss_H"]:.4e} I {v0["loss_I"]:.4e}, F_gamma {s0["F_gamma"]:.3e}, slow share {s0["slow_share"]:.3f}, leverage of e_S {s0["ell2_eS"]:.3e}, top {s0["top"]:.4g}; {time.time() - t00:.0f}s'); save()
    for step in range(1, NSTEP + 1):
        lr = LR if step <= NHOLD else (LRC if LRC > 0 else LR * (NSTEP - step) / (NSTEP - NHOLD))     # LRC > 0: a constant-rate cooldown instead of the linear decay (10.13)
        Xb, Yb = train_batch(step); g = sgd_grad(Xb, Yb)
        if TILT:                                                        # THE TILT (10.24): x = -s y, y = P M_E (I - P) a_e, (I - P) = exp(-tau G) by Lanczos on the batch's GN Hessian, P = I - exp(-tau G); refreshed every WEVERY steps
            if step % WEVERY == 1 or WEVERY == 1 or state.get('y') is None:
                Nb = Xb[0].numel() * len(Xb); rb = fwd(Xb) - Yb.flatten(); tau_p = TAUP if TAUP > 0 else lr * 100
                Gop = lambda v: (2 / Nb) * JT(Xb, Jv(Xb, v))
                def Phi(v):                                             # exp(-tau G) v, Lanczos from v (MEP steps)
                    nv = float(v.norm()); Q = torch.zeros(MEP, n, device=DEV); Q[0] = v / nv; Tm = np.zeros((MEP, MEP)); mm = MEP
                    for j in range(MEP):
                        w = Gop(Q[j]); Tm[j, j] = float(w @ Q[j])
                        for _ in range(2): w = w - Q[:j + 1].T @ (Q[:j + 1] @ w)
                        b_ = float(w.norm())
                        if j + 1 < MEP:
                            if b_ < 1e-12: mm = j + 1; break
                            Tm[j, j + 1] = Tm[j + 1, j] = b_; Q[j + 1] = w / b_
                    th, S_ = np.linalg.eigh(Tm[:mm, :mm]); c = S_ @ (np.exp(-tau_p * np.maximum(th, 0.0)) * S_[0]); return nv * (torch.from_numpy(c).float().to(DEV) @ Q[:mm])
                if TE == 'S': a = Mv(XS, score.e, JT(XS, score.e))                                  # a_e for the fixed scoring direction
                else: a = Mv(Xb, rb / rb.norm(), JT(Xb, rb / rb.norm()))                           # a_E for the batch residual's direction
                a_null = Phi(a); m_ = Mv(Xb, rb / rb.norm(), a_null); y = m_ - Phi(m_)              # P M_E (I - P) a_e, M_E for the unit residual direction
                state['y'] = y; state['tilt'] = dict(norm_y=float(y.norm()), norm_a=float(a.norm()), kernel_share_a=float(a_null.norm()) / (float(a.norm()) + 1e-30), cos_y_g=float(y @ g) / (float(y.norm()) * float(g.norm()) + 1e-30), a_dot_g=float(a @ g))
            y = state['y']; sT = RHO * lr * float(g.norm()) / max(float(y.norm()), 1e-30); state['tilt']['s'] = sT
            with torch.no_grad():
                for p, x in zip(params, unflat(y)): p.sub_(sT * x)
        if WHOLE and (step <= NHOLD or WHOLEC):                         # WHOLE-ERROR LIFT (10.16): u = (2/N) M_E g; m = EMA(u); m_perp = m - <m, g-hat> g-hat; step tau m_perp with tau = RHO lr ||g|| / ||m_perp||
            if step % WEVERY == 1 or WEVERY == 1 or state.get('m') is None:            # u recomputed every WEVERY steps (its consistency across batches is 0.98); the EMA and the step use the latest
                Nb = Xb[0].numel() * len(Xb); rb = (fwd(Xb) - Yb.flatten()); u = (2 / Nb) * Mv(Xb, rb, g)
                state['m'] = u if state.get('m') is None else BETA * state['m'] + (1 - BETA) * u; state['u_last'] = u
            u = state['u_last']
            gh = g / g.norm(); mp = state['m'] - float(state['m'] @ gh) * gh; nmp = float(mp.norm()); tau = RHO * lr * float(g.norm()) / max(nmp, 1e-30)
            state['whole'] = dict(cos_u_m=float(u @ state['m']) / (float(u.norm()) * float(state['m'].norm()) + 1e-30), cos_u_g=float(u @ g) / (float(u.norm()) * float(g.norm()) + 1e-30), perp_share=nmp ** 2 / (float(state['m'] @ state['m']) + 1e-30), tau=tau)
            with torch.no_grad():
                for p, x in zip(params, unflat(mp)): p.add_(tau * x)
        if PROJ and (step <= NHOLD or PROJC):                           # LIFT-PRESERVING FITTER (10.11): remove g's component along grad ell^2(e) when it would lower the leverage of the last probe's e
            if state['Xp'] is None:
                Xp, Yp = pairs(NB, 2 * 10 ** 6 + KL); Xp = Xp.to(DEV); Np = Xp[0].numel() * NB; rp = fwd(Xp) - Yp.to(DEV).flatten()
                Lp = lanczos_out(lambda u: (2 / Np) * Jv(Xp, JT(Xp, u)), rp, MS); Egp = slow_part(Lp, GAM * float(Lp['th'].max())); state['Xp'], state['ep'] = Xp, Egp / Egp.norm(); del Lp
            if state['u'] is None or step % PU == 0: u_ = Mv(state['Xp'], state['ep'], JT(state['Xp'], state['ep'])); state['u'] = u_ / u_.norm()
            gu = float(g @ state['u']); state['nsteps'] += 1; state['norm2'] += float(g @ g)
            if gu > 0: g = g - gu * state['u']; state['removed'] += gu * gu; state['hits'] += 1
        with torch.no_grad():
            for p, x in zip(params, unflat(g)): p.sub_(lr * x)
        if LIFT and step <= NHOLD and step % KL == 0:
            R['lifts'].append(lift_step(step, 2 * 10 ** 6 + step, prev_loss_S - R['levs'][-1]['loss_S'] if R['levs'] else 0.0)); prev_loss_S = R['levs'][-1]['loss_S'] if R['levs'] else prev_loss_S
        if step % SL == 0 and step % SC != 0: R['levs'].append(score_lev(step, g)); R['levs'][-1].update(state.get('whole', {})); R['levs'][-1].update(state.get('tilt', {}))
        if step % SC == 0:
            sc = score(step); R['scores'].append(sc); lv = score_lev(step, g); sc['rate_eS'] = lv['rate_eS']; sc['cos_JTe_g'] = lv['cos_JTe_g']; R['levs'].append(lv); save()
            if not math.isfinite(sc['loss_S']) or sc['loss_S'] > 10 * s0['loss_S']:
                log(f'   DIVERGED at step {step}: loss S {sc["loss_S"]:.3e}'); R['diverged'] = step; save(); return
        if CTRL and step > NHOLD + STOP_MIN and step % SC == 0:         # STOPPING RULE (10.15): in the cooldown, stop once the stock is back at the control's AND the loss ratio has plateaued over STOP_WIN steps
            try:
                Cj = json.load(open(os.path.expandvars(CTRL))); cl = {l['step']: l for l in Cj['levs']}
                me = {l['step']: l for l in R['levs']}; st_ = [t for t in (step, step - STOP_WIN) if t in cl and t in me]
                if len(st_) == 2:
                    stock = me[step]['ell2_eS'] / cl[step]['ell2_eS']; rat0 = me[step - STOP_WIN]['loss_S'] / cl[step - STOP_WIN]['loss_S']; rat1 = me[step]['loss_S'] / cl[step]['loss_S']
                    R['stop_check'] = dict(step=step, stock=stock, loss_ratio=rat1, loss_ratio_prev=rat0)
                    if stock <= STOP_STOCK and abs(rat1 - rat0) <= STOP_DL:
                        log(f'   STOP at step {step}: stock {stock:.3f} <= {STOP_STOCK}, loss ratio {rat0:.4f} -> {rat1:.4f} over {STOP_WIN} steps'); R['stopped'] = step
                        vv = dict(step=step, loss_H=loss_on(XH, YH), loss_I=loss_on(XI, YI)); R['vals'].append(vv); save(); return
            except Exception as ex: log(f'   stop check skipped at {step}: {ex}')
        if step % VAL == 0 or step == NSTEP:
            vv = dict(step=step, loss_H=loss_on(XH, YH), loss_I=loss_on(XI, YI)); R['vals'].append(vv); sc = R['scores'][-1]
            if PROJ: R['proj'] = dict(removed_share=state['removed'] / max(state['norm2'], 1e-30), hits=state['hits'], steps=state['nsteps']); vv['proj_removed_share'] = R['proj']['removed_share']
            log(f'   step {step} lr {lr:.2e}: loss H {vv["loss_H"]:.4e} (x{vv["loss_H"] / v0["loss_H"]:.3f}) I {vv["loss_I"]:.4e}; S: loss {sc["loss_S"]:.4e} (x{sc["loss_S"] / s0["loss_S"]:.3f}), F_gamma {sc["F_gamma"]:.3e} (x{sc["F_gamma"] / s0["F_gamma"]:.3f}), '
                f'leverage of e_S {sc["ell2_eS"]:.3e} (x{sc["ell2_eS"] / s0["ell2_eS"]:.3f}), <e_S, r> {sc["eS_r"]:+.3e}; {time.time() - t00:.0f}s'); save()
    save(); log(f'wrote {OUT} ({time.time() - t00:.0f}s)')


if __name__ == '__main__':
    main()
