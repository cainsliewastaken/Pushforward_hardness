"""MEASUREMENT (2026-10-20; paper/notes/RKHS_FIBER.md 9): depth-recursive held-ness and the fibre move, on a stored checkpoint.

For the held direction e (the Krylov-slow part of the probe batch's residual at gamma = GAM x top, Lanczos MS on K) and for each layer
split s in SPLITS (tensors [0, s) are "below", the rest "at/above"; the Swin's tensors are embed 0-3, blocks of 16, head 68):
  (a) the layer leverage profile: ||(J^T e)_tensor||^2 per tensor, summed below / above the split;
  (b) the lift capacity below the split, kappa_s = lambda_max(P_< M_e^2 P_<) (power iteration, NPI steps, two residual-Hessian products
      each; RKHS_FIBER (3) for the whole network's features at and above the split), against the unrestricted lambda_max(M_e^2);
  (c) the fibre move: delta = the top eigenvector of (b) (unit, below the split), compensated above by least squares,
      y = argmin ||J_>= y + J_< delta|| (NCG conjugate-gradient iterations on the normal equations in the upper block), v = delta + y;
      reported: ||y|| / ||delta||, the compensation residual ||J v|| / ||J delta|| on the probe batch B and on the independent batch I
      (the move's transfer), cos(v, g);
  (d) along v_hat: the lift quartic's coefficients (c_1 should be ~0 after compensation; the survival sign is <r, f''[v, v]> <= 0, the
      descending branch exists iff c_2 < 0), the predicted lift (2/N) ||J^T e + t M_e v_hat||^2, a scan of the stage errors rho_1 / rho_2 and
      the losses on B and H along +-t (TS points up to TMAX), the step t = sign x min(|quartic minimiser|, t_2), and after the step the
      realised leverage of e on B and of I's own slow direction on I, <e, r_B>, the losses on B / I / H; weights restored after each split.
  python fiber_probe.py  (env SEED, CK, NB, NI, NH, MS, GAM, NPI, NCG, TS, TMAX, RHO, BUD, SPLITS, PSMOKE, OUT)"""
import os, sys, math, json, time
import numpy as np, torch, torch.nn.functional as F
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lift_probe as LP
from lift_probe import K, DEV, log, net, params, flat, unflat, pairs, fwd, loss_on, grad_on, JT, Jv, Mv, f2, set_w, lanczos_out, slow_part, shares, power_top, cross, n
E = os.environ.get
NB = int(E('NB', 16)); NI = int(E('NI', 16)); NH = int(E('NH', 128)); MS = int(E('MS', 48)); GAM = float(E('GAM', 1e-3)); NPI = int(E('NPI', 10)); NCG = int(E('NCG', 30))
TS = int(E('TS', 12)); TMAX = float(E('TMAX', 1.0)); RHO = float(E('RHO', 0.1)); BUD = float(E('BUD', 0.02)); SPLITS = [int(x) for x in E('SPLITS', '4,20,36,52,68').split(',')]; SMK = int(E('PSMOKE', 0))
if SMK: NB, NI, NH, MS, NPI, NCG, TS, SPLITS = 4, 4, 8, 8, 2, 4, 4, [4, 36]
CK = LP.CK; OUT = os.path.expandvars(E('OUT', f'$SCRATCH/kx_tests/fiber_probe_{CK.replace(":", "")}_s{K.SEED}{"_smoke" if SMK else ""}.json'))
NAMES = K.NAMES; sizes = [p.numel() for p in params]; offs = np.cumsum([0] + sizes)


def mask_below(s):
    m = torch.zeros(n, device=DEV); m[:offs[s]] = 1.0; return m


def main():
    t00 = time.time(); kind_, step = CK.split(':')
    st = torch.load(os.path.expandvars(f'$SCRATCH/swin_long24/state/L_{kind_}_s{K.SEED}/state_{step}.pt'), weights_only=False, map_location='cpu'); net.load_state_dict(st['net']); del st
    w0 = flat([p.detach().clone() for p in params])
    XB, YB = pairs(NB, 21); XI, YI = pairs(NI, 22); XH, YH = pairs(NH, 23); XB, YB, XI, YI = XB.to(DEV), YB.to(DEV), XI.to(DEV), YI.to(DEV)
    N = XB[0].numel() * NB; NI_ = XI[0].numel() * NI
    Kop = lambda X: (lambda u: (2 / X[0].numel() / len(X)) * Jv(X, JT(X, u)))
    f0 = fwd(XB); r = f0 - YB.flatten(); L0B = float(F.mse_loss(f0, YB.flatten())); L0I, L0H = loss_on(XI, YI), loss_on(XH, YH)
    LB = lanczos_out(Kop(XB), r, MS); top = float(LB['th'].max()); gam = GAM * top; Eg = slow_part(LB, gam); e = Eg / Eg.norm(); share = float(Eg @ Eg) / float(r @ r)
    rI = fwd(XI) - YI.flatten(); LI = lanczos_out(Kop(XI), rI, MS); EgI = slow_part(LI, GAM * float(LI['th'].max())); eI = EgI / EgI.norm()
    JTe = JT(XB, e); ell2 = (2 / N) * float(JTe @ JTe); JTeI = JT(XI, eI); ellI2 = (2 / NI_) * float(JTeI @ JTeI)
    g = grad_on(XB, YB); ghat = g / g.norm()
    prof = [float(JTe[offs[i]:offs[i + 1]].norm() ** 2) * (2 / N) for i in range(len(sizes))]
    R = dict(ck=CK, seed=K.SEED, nb=NB, ni=NI, nh=NH, ms=MS, gam=gam, top=top, slow_share=share, ell2=ell2, ellI2=ellI2, e_r=float(e @ r), loss_B=L0B, loss_I=L0I, loss_H=L0H,
             names=NAMES, sizes=sizes, profile=prof, splits=SPLITS, smoke=SMK, per_split={})
    def save(): R['secs'] = time.time() - t00; json.dump(R, open(OUT, 'w'), default=float)
    log(f'== fiber_probe {CK} seed {K.SEED}: B {NB} I {NI} H {NH}; top {top:.4g}, gamma {gam:.3g}; slow share {share:.3f}; leverage of e {ell2:.3e} (I {ellI2:.3e}); loss B {L0B:.4e} I {L0I:.4e} H {L0H:.4e}; {time.time() - t00:.0f}s')
    byblock = {}
    for i, nm in enumerate(NAMES):
        key = nm.split('.')[0] if not nm.startswith('blocks') else 'blocks.' + nm.split('.')[1]; byblock[key] = byblock.get(key, 0.0) + prof[i]
    log('   layer leverage profile of e (share of ell^2 by block): ' + ', '.join(f'{k} {v / ell2:.3f}' for k, v in byblock.items())); R['profile_by_block'] = byblock
    Mop = lambda v: Mv(XB, e, v)
    gen = torch.Generator(device=DEV); gen.manual_seed(5 + K.SEED); v0 = torch.randn(n, device=DEV, generator=gen); v0 /= v0.norm()
    lam_full, _ = power_top(lambda v: Mop(Mop(v)), v0, NPI); R['kappa_full'] = lam_full
    log(f'   unrestricted lambda_max(M_e^2) = {lam_full:.4g} (|m_1| = {math.sqrt(lam_full):.4g}; power {NPI}); {time.time() - t00:.0f}s'); save()

    def evaluate(vh, Jw, rec):                                         # along the unit direction vh with J vh = Jw: quartic, scan, two steps
        fww = f2(XB, vh, vh); Mw = Mop(vh)
        c1, c2, c3, c4 = 2 * float(r @ Jw) / N, (float(Jw @ Jw) + float(r @ fww)) / N, float(Jw @ fww) / N, float(fww @ fww) / 4 / N
        Lq = lambda t: c1 * t + c2 * t ** 2 + c3 * t ** 3 + c4 * t ** 4
        roots = np.roots([4 * c4, 3 * c3, 2 * c2, c1]); roots = [float(x.real) for x in roots if abs(x.imag) < 1e-9 * max(1, abs(x.real))]
        mins = sorted([x for x in roots if 12 * c4 * x * x + 6 * c3 * x + 2 * c2 > 0 and abs(x) > 1e-6], key=abs)
        rec['quartic'] = dict(c=[c1, c2, c3, c4], output_cost=float(Jw @ Jw) / N, feature_term=float(r @ fww) / N, minimisers=mins, norm_Mw=float(Mw.norm()), Q_e_unit=(2 / N) * float(Mw @ Mw))
        log(f'      along v_hat: output cost ||J v||^2/N {rec["quartic"]["output_cost"]:.3e}, feature term <r, f\'\'[v,v]>/N {rec["quartic"]["feature_term"]:+.3e} (survival sign), c_1 {c1:+.3e}, c_3 {c3:+.3e}, c_4 {c4:.3e}; '
            f'minimisers {mins}; Q_e per unit step {rec["quartic"]["Q_e_unit"]:.3e} (= {rec["quartic"]["Q_e_unit"] / ell2:.3g} x ell^2)')
        ts = np.geomspace(1e-3, TMAX, TS); scan = {}
        for sg in (+1, -1):
            rho1, rho2, lB, lH, lev = [], [], [], [], []
            for t in ts:
                set_w(w0 + sg * t * vh); ft = fwd(XB); lB.append(float(F.mse_loss(ft, YB.flatten()))); lH.append(loss_on(XH, YH))
                lin = sg * t * Jw; quad = lin + 0.5 * t * t * fww; d = ft - f0; rho1.append(float((d - lin).norm() / lin.norm())); rho2.append(float((d - quad).norm() / quad.norm()))
                J1 = JT(XB, e); lev.append((2 / N) * float(J1 @ J1)); set_w(w0)
            scan[sg] = dict(ts=ts.tolist(), rho1=rho1, rho2=rho2, loss_B=lB, loss_H=lH, ell2=lev, t1=cross(ts, rho1, RHO), t2=cross(ts, rho2, RHO))
            log(f'      sign {sg:+d}: t_1 {scan[sg]["t1"]:.3g}, t_2 {scan[sg]["t2"]:.3g}; loss B along the scan {min(lB):.4e} at t {ts[int(np.argmin(lB))]:.3g} (start {L0B:.4e}); H min {min(lH):.4e} (start {L0H:.4e}); '
                f'leverage of e at the largest t {lev[-1]:.3e} (x{lev[-1] / ell2:.3g})')
        def after(sg, tl, tag):                                       # the state after the step sg x tl x v_hat, weights restored
            set_w(w0 + sg * tl * vh); f1 = fwd(XB); r1 = f1 - YB.flatten(); J1 = JT(XB, e); ell2_1 = (2 / N) * float(J1 @ J1); pred = (2 / N) * float((JTe + sg * tl * Mw) @ (JTe + sg * tl * Mw))
            JI1 = JT(XI, eI); ellI2_1 = (2 / NI_) * float(JI1 @ JI1); L1B = float(F.mse_loss(f1, YB.flatten())); L1I, L1H = loss_on(XI, YI), loss_on(XH, YH)
            LB1 = lanczos_out(Kop(XB), r1, MS); Eg1 = slow_part(LB1, gam); set_w(w0)
            out = dict(sign=sg, t=tl, ell2_before=ell2, ell2_after=ell2_1, ell2_predicted=pred, ellI2_before=ellI2, ellI2_after=ellI2_1, e_r_before=float(e @ r), e_r_after=float(e @ r1),
                       loss_B=L1B, loss_I=L1I, loss_H=L1H, held_share_after=float(Eg1 @ Eg1) / float(r1 @ r1), top_after=float(LB1['th'].max()))
            log(f'      {tag}: step {sg:+d} x {tl:.4g}: leverage of e on B {ell2:.3e} -> {ell2_1:.3e} (x{ell2_1 / ell2:.3g}; predicted {pred:.3e}); on I (own slow part) {ellI2:.3e} -> {ellI2_1:.3e} (x{ellI2_1 / ellI2:.3g}); '
                f'<e, r> {float(e @ r):+.4e} -> {float(e @ r1):+.4e}; loss B {L0B:.4e} -> {L1B:.4e}, I {L0I:.4e} -> {L1I:.4e}, H {L0H:.4e} -> {L1H:.4e}; slow share {share:.3f} -> {out["held_share_after"]:.3f}')
            return out
        t2p = scan[+1]['t2'] if math.isfinite(scan[+1]['t2']) else TMAX; t2m = scan[-1]['t2'] if math.isfinite(scan[-1]['t2']) else TMAX
        sgr = +1 if Lq(t2p) <= Lq(-t2m) else -1; rec['step_radius'] = after(sgr, t2p if sgr > 0 else t2m, 'at the second-order radius t_2')
        best = None                                                       # the largest step on the scan within the loss budget on B
        for sg in (+1, -1):
            ok = [i for i, lb in enumerate(scan[sg]['loss_B']) if lb <= L0B * (1 + BUD)]
            if ok and (best is None or ts[ok[-1]] > best[1]): best = (sg, float(ts[ok[-1]]))
        rec['step_budget'] = after(best[0], best[1], f'within a {BUD:.0%} loss budget on B') if best else None
        rec['quartic']['minimiser_step'] = (mins[0] if mins else None); rec['scan'] = {str(k): v for k, v in scan.items()}

    for s in SPLITS:
        ts0 = time.time(); mb = mask_below(s); ma = 1.0 - mb; rec = dict(split=s, below_tensors=s, p_below=int(offs[s]), p_above=int(n - offs[s]),
                                                                       ell2_below=float(sum(prof[:s])), ell2_above=float(sum(prof[s:])))
        # (b) lift capacity below the split
        Mop2 = lambda v: mb * Mop(Mop(mb * v)); vs = mb * v0; vs /= vs.norm(); kappa, delta = power_top(Mop2, vs, NPI); delta = mb * delta; delta /= delta.norm()
        rec['kappa'] = kappa; rec['kappa_share'] = kappa / lam_full
        Md = Mop(delta); rec['Q_e_unit'] = (2 / N) * float(Md @ Md); rec['cos_Mdelta_JTe'] = float(Md @ JTe) / float(Md.norm() * JTe.norm())
        log(f'   split {s} ({NAMES[s] if s < len(NAMES) else "head only above"}; {offs[s]} params below): leverage of e below / above {rec["ell2_below"]:.3e} / {rec["ell2_above"]:.3e}; '
            f'kappa_s {kappa:.4g} = {kappa / lam_full:.3f} of the unrestricted; Q_e per unit step (2/N)||M_e delta||^2 {rec["Q_e_unit"]:.3e} (= {rec["Q_e_unit"] / ell2:.3g} x ell^2); cos(M_e delta, J^T e) {rec["cos_Mdelta_JTe"]:+.3f}')
        # (c) compensation above the split: y = argmin ||J_>= y + J_< delta||, CG on the normal equations
        Jd = Jv(XB, delta); rhs = -(ma * JT(XB, Jd)); Gup = lambda y: ma * JT(XB, Jv(XB, ma * y))
        y = torch.zeros_like(rhs); rr = rhs.clone(); pq = rr.clone(); rs = float(rr @ rr); rs0 = rs
        for _ in range(NCG):
            Gp = Gup(pq); a_ = rs / max(float(pq @ Gp), 1e-30); y += a_ * pq; rr -= a_ * Gp; rsn = float(rr @ rr); pq = rr + (rsn / rs) * pq; rs = rsn
        v = delta + y; Jvv = Jv(XB, v); nv = float(v.norm()); vh = v / nv
        JdI = Jv(XI, delta); JvI = Jv(XI, v)
        rec['comp'] = dict(norm_y_over_delta=float(y.norm()), cg_residual=math.sqrt(rs / rs0), resid_B=float(Jvv.norm() / Jd.norm()), resid_I=float(JvI.norm() / JdI.norm()),
                           out_change_I_over_B=float((JvI.norm() / math.sqrt(NI_)) / (Jvv.norm() / math.sqrt(N))), cos_v_g=float(vh @ ghat), vGv=(2 / N) * float(Jvv @ Jvv) / nv ** 2, dGd=(2 / N) * float(Jd @ Jd))
        log(f'      compensation: |y|/|delta| {rec["comp"]["norm_y_over_delta"]:.3g}, CG residual {rec["comp"]["cg_residual"]:.3g}; output change left ||J v|| / ||J delta||: B {rec["comp"]["resid_B"]:.3g}, I {rec["comp"]["resid_I"]:.3g} '
            f'(per-output change on I / on B {rec["comp"]["out_change_I_over_B"]:.3g}); v^T G v {rec["comp"]["vGv"]:.3e} (delta: {rec["comp"]["dGd"]:.3e}); cos(v, g) {rec["comp"]["cos_v_g"]:+.3f}')
        evaluate(vh, Jvv / nv, rec)
        R['per_split'][str(s)] = rec; save()
    # the held direction's own gradient J^T e (first-order output change K e, small because e is held), in three forms; the plain gradient and a random direction as references
    R['directions'] = {}
    rnd = torch.randn(n, device=DEV, generator=gen); rnd /= rnd.norm()
    for tag, m in (('JTe_full', torch.ones(n, device=DEV)), ('JTe_head', 1.0 - mask_below(len(sizes) - 1)), ('JTe_nohead', mask_below(len(sizes) - 1)), ('grad', None), ('random', None)):
        ts0 = time.time(); u = (m * JTe) if m is not None else (ghat if tag == 'grad' else rnd); u = u / u.norm(); Ju = Jv(XB, u); rec = dict(direction=tag, uGu=(2 / N) * float(Ju @ Ju), cos_u_g=float(u @ ghat), share_of_JTe=(float((m * JTe).norm() ** 2 / JTe.norm() ** 2) if m is not None else float('nan')))
        log(f'   direction {tag}: u^T G u {rec["uGu"]:.3e} (= {rec["uGu"] / ell2:.3g} x ell^2), cos(u, g) {rec["cos_u_g"]:+.3f}, share of ||J^T e||^2 {rec["share_of_JTe"]:.3f}')
        evaluate(u, Ju, rec); rec['secs'] = time.time() - ts0; R['directions'][tag] = rec; save()
    log(f'wrote {OUT} ({time.time() - t00:.0f}s)')


if __name__ == '__main__':
    main()
