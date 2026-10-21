"""TEST (2026-10-20; paper/notes/RKHS_FIBER.md 10.5): the F_gamma drive under the exact kernel step, no SOAP anywhere.

From a stored checkpoint, NC cycles of:
  (1) NF FIT STEPS: each the 10-iteration conjugate-gradient Gauss-Newton step G_f d = -g on a fresh NFB-pair batch, scaled by s in
      {1, 1/2, ..., 1/16} so that the first-order stage error on 4 of its pairs is <= RHO (lift_compound2's fit step);
  (2) (drive arms) a REFRESH of the drive on a fresh NB-pair probe batch: grad F_gamma = error part + lift part (fgamma_drive's products;
      with FILT=1 the fast part of its output change is subtracted, d' = d - (2/N) J^T K^+ P_{>gamma} J d), folded into the EMA
      m <- beta m + (1 - beta) grad F_gamma; the directional check F_gamma(theta - TCHK m_hat) against its first-order prediction on the
      probe batch; then one NUDGE theta <- theta - T m / |m|.
Fixed-set scoring (same set in every arm: the first key of the schedule) after the fit steps and after the nudge: F_gamma, the slow
share, the loss, the leverage of the FIXED direction e_S (the slow part of the scoring set's residual at cycle 0) and <e_S, r_S>; the
losses on an independent batch I and a held-out batch H. Arms: LIFT=0 control (fit only); LIFT=1 with T and FILT as given.
  NCOOL > 0 appends a COOLDOWN of NCOOL fit-only cycles (no drive) after the NC cycles, scored every cycle: each arm's final error on the same footing.
  python lift_compound3.py  (env SEED, CK, NC, NCOOL, NF, NCG, RHO, NB, NS, NI, NH, NFB, MS, GAM, BETA, T, FILT, PART, TCHK, LIFT, PSMOKE, OUT)"""
import os, sys, math, json, time
import numpy as np, torch, torch.nn.functional as F
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lift_probe as LP
from lift_probe import K, DEV, log, net, params, flat, pairs, fwd, loss_on, grad_on, JT, Jv, set_w, n
from fgamma_drive import FGammaDrive
E = os.environ.get
NC = int(E('NC', 20)); NF = int(E('NF', 5)); NCG = int(E('NCG', 10)); RHO = float(E('RHO', 0.1)); NB = int(E('NB', 64)); NS = int(E('NS', 64)); NI = int(E('NI', 16)); NH = int(E('NH', 128)); NFB = int(E('NFB', 32))
MS = int(E('MS', 32)); GAM = float(E('GAM', 1e-3)); BETA = float(E('BETA', 0.7)); T = float(E('T', 0.02)); FILT = int(E('FILT', 0)); PART = E('PART', 'full'); TCHK = float(E('TCHK', 0.02)); LIFT = int(E('LIFT', 1)); SMK = int(E('PSMOKE', 0)); NCOOL = int(E('NCOOL', 0)); EMA2 = int(E('EMA2', 0)); BETA_ERR = float(E('BETA_ERR', 0.5)); BETA_LIFT = float(E('BETA_LIFT', 0.95))
if SMK: NC, NF, NCG, NB, NS, NI, NH, NFB, MS, NCOOL = 2, 2, 4, 4, 4, 4, 8, 4, 6, 1
CK = LP.CK; TAG = 'ctrl' if not LIFT else f't{T:g}{"_filt" if FILT else ""}{"" if PART == "full" else "_" + PART}{"_ema2" if EMA2 else ""}{"" if BETA == 0.7 else "_b" + str(BETA)}'
OUT = os.path.expandvars(E('OUT', f'$SCRATCH/kx_tests/lift_compound3_{CK.replace(":", "")}_s{K.SEED}_{TAG}{"_smoke" if SMK else ""}.json'))


def main():
    t00 = time.time(); kind_, step = CK.split(':')
    st = torch.load(os.path.expandvars(f'$SCRATCH/swin_long24/state/L_{kind_}_s{K.SEED}/state_{step}.pt'), weights_only=False, map_location='cpu'); net.load_state_dict(st['net']); del st
    torch.backends.cuda.matmul.allow_tf32 = False; torch.backends.cudnn.allow_tf32 = False
    w0 = flat([p.detach().clone() for p in params])
    XS, YS = pairs(NS, 41); XI, YI = pairs(NI, 22); XH, YH = pairs(NH, 23); XS, YS, XI, YI = XS.to(DEV), YS.to(DEV), XI.to(DEV), YI.to(DEV); NSo = XS[0].numel() * NS
    keys = iter(range(51, 51 + 10 * NC)); rows = []
    D = FGammaDrive(net, lambda metric, value, step=None: rows.append((metric, step, value)), lambda m: pairs(m, next(keys)), every=1, mu=1.0, beta=BETA, gamma_rel=GAM, nb=NB, ms=MS, check=1, tchk=TCHK, filt=FILT, part=PART, ema2=EMA2, beta_err=BETA_ERR, beta_lift=BETA_LIFT)
    Gop = lambda X: (lambda v: (2 / X[0].numel() / len(X)) * JT(X, Jv(X, v)))
    Kop = lambda X: (lambda u: (2 / X[0].numel() / len(X)) * Jv(X, JT(X, u)))

    def score(tag):                                                 # the fixed scoring set S: F_gamma, slow share, loss, leverage of the fixed e_S, <e_S, r_S>
        r = fwd(XS) - YS.flatten(); th, fK = D._lanczos(XS, r, NSo); top = float(th.max()); gam = GAM * top; Eg = fK(gam / (th + gam)); nEg = float(Eg.norm())
        out = dict(F_gamma=nEg ** 2 / NSo, slow_share=nEg ** 2 / float(r @ r), loss_S=float(r @ r) / NSo, top=top)
        if score.e is None: score.e = Eg / nEg
        Je = JT(XS, score.e); out['ell2_eS'] = (2 / NSo) * float(Je @ Je); out['eS_r'] = float(score.e @ r); out['cos_eS_slow'] = float(abs(score.e @ Eg) / nEg)
        out['loss_I'] = loss_on(XI, YI); out['loss_H'] = loss_on(XH, YH); out['tag'] = tag
        return out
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

    R = dict(ck=CK, seed=K.SEED, lift=LIFT, T=T, filt=FILT, part=PART, beta=BETA, ncool=NCOOL, ema2=EMA2, beta_err=BETA_ERR, beta_lift=BETA_LIFT, nc=NC, nf=NF, ncg=NCG, nb=NB, ns=NS, ms=MS, gam_rel=GAM, smoke=SMK, cycles=[])
    s0 = score('start'); R['start'] = s0
    def save(): R['secs'] = time.time() - t00; json.dump(R, open(OUT, 'w'), default=float)
    log(f'== lift_compound3 {CK} seed {K.SEED} {TAG}: {NC} cycles x ({NF} CG-{NCG} fit steps' + (f' + drive refresh on {NB} pairs, nudge {T} along -m_hat{", fast output change subtracted" if FILT else ""}, part {PART})' if LIFT else ')') +
        f'; scoring set {NS} pairs: F_gamma {s0["F_gamma"]:.3e}, slow share {s0["slow_share"]:.3f}, leverage of e_S {s0["ell2_eS"]:.3e}, <e_S, r> {s0["eS_r"]:+.3e}, loss S {s0["loss_S"]:.4e} I {s0["loss_I"]:.4e} H {s0["loss_H"]:.4e}; {time.time() - t00:.0f}s'); save()
    for cyc in range(NC + NCOOL):                                   # the last NCOOL cycles are the COOLDOWN: fit only, no drive, scored every cycle
        tc = time.time(); rec = dict(cycle=cyc, cooldown=(cyc >= NC))
        fits = [fit_step(1000 + 100 * cyc + k) for k in range(NF)]
        rec['fit'] = dict(rho_max=max(f_['rho'] for f_ in fits), s_min=min(f_['s'] for f_ in fits), step_norm_mean=float(np.mean([f_['step_norm'] for f_ in fits])))
        rec['after_fit'] = score('after_fit')
        if LIFT and cyc < NC:
            rows.clear(); D.refresh(cyc); rec['drive'] = {m_: v_ for m_, _, v_ in rows}
            with torch.no_grad():
                w = flat([p.detach() for p in params]); nm = float(D.m.norm()); set_w(w - (T / nm) * D.m)
            rec['after_nudge'] = score('after_nudge'); a, b = rec['after_fit'], rec['after_nudge']
            chk = rec['drive'].get('fgamma_check', {}); fg = rec['drive'].get('fgamma', {})
            log(f'   cycle {cyc} drive: |err| {fg.get("norm_err", float("nan")):.2e} |lift| {fg.get("norm_lift", float("nan")):.2e} cos_prev {fg.get("cos_gF_prev", float("nan")):+.2f} cos(m, m_prev) {fg.get("cos_m_prev", float("nan")):+.2f} cos(m, gF) {fg.get("cos_m_gF", float("nan")):+.2f}' + (f' | m_lift: cos prev {fg.get("cos_mlift_prev", float("nan")):+.2f}, cos lift {fg.get("cos_mlift_lift", float("nan")):+.2f}; m_err: cos prev {fg.get("cos_merr_prev", float("nan")):+.2f}' if EMA2 else '') + (f' filter norm {fg.get("filt_norm_ratio", float("nan")):.2f} out-change {fg.get("out_change_ratio", float("nan")):.2f}' if FILT else '') +
                f'; check at {TCHK}: dF pred {chk.get("dF_pred", float("nan")) / chk.get("F_before", 1):+.3f} real {chk.get("dF_real", float("nan")) / chk.get("F_before", 1):+.3f}, probe loss {(chk.get("loss_probe_after", float("nan")) / chk.get("loss_probe_before", 1) - 1):+.3f}; '
                f'nudge {T}: S F_gamma x{b["F_gamma"] / a["F_gamma"]:.3f}, leverage of e_S x{b["ell2_eS"] / a["ell2_eS"]:.3f}, loss S x{b["loss_S"] / a["loss_S"]:.3f} H x{b["loss_H"] / a["loss_H"]:.3f}')
        fin = rec.get('after_nudge', rec['after_fit']); rec['secs'] = time.time() - tc; R['cycles'].append(rec); save()
        log(f'   cycle {cyc}{" (cooldown)" if cyc >= NC else ""} end: S F_gamma {fin["F_gamma"]:.3e} (x{fin["F_gamma"] / s0["F_gamma"]:.3f}), slow share {fin["slow_share"]:.3f}, leverage of e_S {fin["ell2_eS"]:.3e} (x{fin["ell2_eS"] / s0["ell2_eS"]:.3f}), <e_S, r> {fin["eS_r"]:+.3e} (x{fin["eS_r"] / s0["eS_r"]:.3f}); '
            f'loss S {fin["loss_S"]:.4e} (x{fin["loss_S"] / s0["loss_S"]:.3f}) I {fin["loss_I"]:.4e} (x{fin["loss_I"] / s0["loss_I"]:.3f}) H {fin["loss_H"]:.4e} (x{fin["loss_H"] / s0["loss_H"]:.3f}); fit rho max {rec["fit"]["rho_max"]:.3g}; {rec["secs"]:.0f}s')
    set_w(w0); log(f'wrote {OUT} ({time.time() - t00:.0f}s)')


if __name__ == '__main__':
    main()
