#!/usr/bin/env python
"""bgpu1_read.py -- BGPRIOR.u1 (contract theory/inbox/BGPRIOR.u1.md): at five saved states k of OH1 v4 CE, the end slope S of
step k-1 on fresh data, its split (Identity 1), and the split of alpha into the part along that step and the rest (Identity 2).
Read-only: saved states in, a new OUT_DIR written.

  bgpu1_read.py STATES_ROOT OUT_DIR BG_STATES_CE ALIGN_SUMMARY     (states <root>/a1, <root>/a2 from bestgain_save.py)
  bgpu1_read.py STATES_ROOT OUT_DIR                                (BG_SMOKE=1 only: no BESTGAIN states, no DF82 values)
  (env as oh1.py: YDEV, YLOSS=ce, YSEED=5.  BG_SMOKE=1: CPU smoke, F 64, one state per arm at k = BG_SMOKE_K; checks are
   printed and do not stop.)

Per state k (theta, G_F = Gauss-Newton of the mean CE over F; F = 2048 sequences, seed 31021, drawn with TF32 off):
  d = eta u_taken of state k-1 (eta = the logged applied scale of step k-1)
  S  = grad L_F(theta_k) . d ; H0 = grad L_F(theta_{k-1}) . d ; Q = d' G_F(theta_{k-1}) d
  H0x, Qx = the same on state k-1's saved xsep sequences (xe, ye)
  S = N + C + R + K :  N = H0 - H0x ; C = Q - Qx ; R = S - H0 - Q ; K = H0x + Qx
  a  = -G~_k^+ m^-   (BGPRIOR's a: state k's lambda^, basis and m^-) ;  alpha = -grad L_F(theta_k) . a
  a' = -G~_{k-1}^+ m^-  (state k-1's lambda^ and basis applied to the same m^- as a weight-space vector)
  c  = <a, d>_G / <d, d>_G  at theta_k, G = G_F(theta_k) (the contract's c)
  alpha = -c S - grad L_F . a_perp ;  grad L_F . a_perp = grad L_F.(a - a') + (grad L_F.a' - c S)
Nothing here is a statement about the best step, R or training; G_F and Q are order 1 (R dropped, kernel at theta), a truncation;
a cap is an estimate rho^ of rho(u).
Reading rule per state, in order: |S| < 2 SE -> "end slope unresolved" ; |grad L_F . a_perp| > |alpha|/2 -> "direction moved"
(the larger part named) ; else "linked", carried by the one X in {N, C, R} with X/S > 1/2, else "several".
Verification (else INVESTIGATE, exit 8, no table): theta_k = BESTGAIN's (rel <= 1e-6); alpha = DF82's (rel <= 1e-3);
|theta_k - theta_{k-1} - d| <= 1e-3 |d|; recomputed eta* = logged (1e-3), capped = 0, |K| <= 1e-3 |H0x|.
Pass marker "BGPU1 READ OK".  Stop markers "INVESTIGATE" (exit 8), "STOP".
"""
import json
import math
import os
import sys

import torch
from torch.func import jvp

import bgprior_align as bga             # State (BGPRIOR's a), alpha_on_F (BGPRIOR's alpha); installs the NaN guard via the grid

bg, oh1, ys = bga.bg, bga.oh1, bga.bg.oh1.ys
DEV, LOSS, B = oh1.DEV, oh1.LOSS, oh1.B
SMOKE = bg.SMOKE
NF, CHUNK = bg.NF, bga.CHUNK_F
STATES = [("a1", 60), ("a1", 100), ("a1", 300), ("a2", 60), ("a2", 100)]
STATE_TOL = 1e-6        # contract Verification: theta_k against the BESTGAIN state
ALPHA_TOL = 1e-3        # alpha against DF82
STEP_TOL = 1e-3         # theta_k - theta_{k-1} against d
ETA_TOL = 1e-3          # recomputed eta* against the logged one
K_TOL = 1e-3            # |K| / |H0x|
ALIGN_MD5 = "7ca06ebbecd83b0033d070bef920deef"     # bso_BGPRIOR/align/summary.json (DF82's values)


def stop(msg):
    bga.stop(msg)


def fin(x, what):
    return bga.finite(float(x), what)


def vnorm(v, names):
    return math.sqrt(sum(float((v[nm].double() ** 2).sum()) for nm in names))


def vdiff(x, y, names):
    return {nm: x[nm].double() - y[nm].double() for nm in names}


def mean_se(v):
    return float(v.mean()), float(v.std(unbiased=True)) / math.sqrt(v.numel())


def same_basis(q1, q2, names):
    eq = lambda x, y: torch.equal(x, y) if torch.is_tensor(x) else (not torch.is_tensor(y) and x == y)
    return all(len(q1[nm]) == len(q2[nm]) and all(eq(x, y) for x, y in zip(q1[nm], q2[nm])) for nm in names)


def per_seq(th, X, Y, tans, pairs):
    """per-sequence directional derivatives grad L . t (t in tans) and Gauss-Newton products t1' G t2 (pairs), over X"""
    first = {n: [] for n in tans}
    sec = {p: [] for p in pairs}
    for c0 in range(0, X.shape[0], CHUNK):
        x, y = X[c0:c0 + CHUNK], Y[c0:c0 + CHUNK]
        dz, z = {}, None
        for n, t in tans.items():
            z, dz[n] = jvp(lambda q_: ys.fwd(q_, x), (th,), (t,))
        r = oh1.resid0(z, y)
        pr = torch.softmax(z, -1)
        for n in tans:
            first[n].append((r * dz[n]).sum(-1).mean(-1).double().cpu())
        for n1, n2 in pairs:
            d1, d2 = dz[n1], dz[n2]
            v = (pr * d1 * d2).sum(-1) - (pr * d1).sum(-1) * (pr * d2).sum(-1)
            sec[(n1, n2)].append(v.mean(-1).double().cpu())
    return {n: torch.cat(v) for n, v in first.items()}, {p: torch.cat(v) for p, v in sec.items()}


def read_state(arm, k, root, sopt, XF, YF, bgdir, df82):
    d_ = os.path.join(root, arm)
    s0, s1 = bga.State(arm, k - 1, d_, sopt), bga.State(arm, k, d_, sopt)
    names, tag = s1.names, s1.tag
    if s0.names != names:
        stop("parameter names differ between k-1 and k at %s" % tag)
    log = s0.S["step_log"]
    eta, eta_log, capped, rho32 = float(log["eta"]), float(log["eta_star"]), int(log["capped"]), float(log["rho32"])
    if eta == 0.0 or not math.isfinite(eta):
        stop("step k-1 of %s has no finite nonzero scale (eta %r)" % (tag, eta))
    u = {nm: s0.S["tens"][nm]["u_taken"].to(DEV) for nm in names}
    d = {nm: eta * u[nm].double() for nm in names}
    step_rel = vnorm(vdiff(vdiff(s1.th, s0.th, names), d, names), names) / vnorm(d, names)

    xe, ye = s0.S["xe"].to(DEV), s0.S["ye"].to(DEV)
    hF = set(oh1.seq_hashes(XF))
    overlap = len(hF & set(s0.S["xsep_hashes"])) + len(hF & set(s1.S["xsep_hashes"]))
    if overlap:
        stop("F and a state's xsep sequences overlap at %s (%d)" % (tag, overlap))
    if oh1.seq_hashes(xe) != s0.S["xsep_hashes"]:
        stop("saved xe of state k-1 differs from its hash list at %s" % tag)
    # ---- step k-1's own scale, on its own xsep sequences (the design's arithmetic, oh1.py: a1h, den over all tokens) ----
    z_, dz_ = jvp(lambda q_: ys.fwd(q_, xe), (s0.th,), (u,))
    a1h = float((oh1.resid0(z_, ye) * dz_).sum()) / (z_.shape[0] * z_.shape[1])
    den = bga.curv(z_, dz_, dz_)
    eta_rec = -a1h / den if den > 0 else 0.0
    H0x, Qx = eta * a1h, eta * eta * den

    # ---- a, a', alpha (BGPRIOR's a and alpha arithmetic) ----
    a = s1.back(s1.mm)
    alpha, alpha_se, _, _ = bga.alpha_on_F(s1, a, XF, YF)
    mw = {nm: s1.pb(s1.mm[nm], nm) for nm in names}                      # m^- in weight space
    ap = s0.back({nm: s0.pj(mw[nm], nm) for nm in names})

    f0, g0 = per_seq(s0.th, XF, YF, dict(u=u), [("u", "u")])
    f1, g1 = per_seq(s1.th, XF, YF, dict(u=u, a=a, ap=ap), [("u", "u"), ("a", "u"), ("a", "a")])
    S, S_se = mean_se(eta * f1["u"])
    H0, H0_se = mean_se(eta * f0["u"])
    Q, Q_se = mean_se(eta * eta * g0[("u", "u")])
    Guu, Gau, Gaa = (float(g1[p].mean()) for p in (("u", "u"), ("a", "u"), ("a", "a")))
    if not (Guu > 0 and Gaa > 0):
        stop("d' G d or a' G a not positive at %s" % tag)
    c = Gau / (eta * Guu)
    cS = c * S
    ga, gap = float(f1["a"].mean()), float(f1["ap"].mean())                # grad L_F . a (= -alpha), grad L_F . a'
    perp = -alpha - cS
    part_lam, part_rest = ga - gap, gap - cS
    N, C, R, K = H0 - H0x, Q - Qx, S - H0 - Q, H0x + Qx
    for what, v in (("S", S), ("H0", H0), ("Q", Q), ("H0x", H0x), ("Qx", Qx), ("c", c), ("perp", perp), ("ga", ga), ("gap", gap),
                    ("eta*", eta_rec), ("step_rel", step_rel)):
        fin(v, "%s at %s" % (what, tag))

    # ---- reading rule (contract, per state, in this order) ----
    carrier = None
    if abs(S) < 2 * S_se:
        outcome = "end slope unresolved"
    elif abs(perp) > abs(alpha) / 2:
        outcome = "direction moved"
        carrier = "lambda^ change (a - a')" if abs(part_lam) > abs(part_rest) else "the rest (a' - c d)"
    else:
        outcome = "linked"
        big = [n for n, x in (("N", N), ("C", C), ("R", R)) if x / S > 0.5]
        carrier = big[0] if len(big) == 1 else "several"
    sign_link = alpha * cS < 0

    # ---- records ----
    uinv = {nm: (1.0 - eta) * u[nm].double() for nm in names}
    ap_rel = vnorm(vdiff(ap, uinv, names), names) / max(vnorm(uinv, names), 1e-300)
    lam_p = {nm: s1.S["tens"][nm]["lam_prior"] for nm in names}
    lam_rel = max(float((lam_p[nm] - s0.S["tens"][nm]["lam"]).abs().max() / s0.S["tens"][nm]["lam"].abs().max()) for nm in names
                  if lam_p[nm] is not None)
    rec = dict(tag=tag, arm=arm, k=k, state_md5=s1.md5, prev_md5=s0.md5, alpha=alpha, alpha_se=alpha_se,
               alpha_from_ga=-ga, S=S, S_se=S_se, H0=H0, H0_se=H0_se, Q=Q, Q_se=Q_se, H0x=H0x, Qx=Qx, N=N, C=C, R=R, K=K, c=c,
               cS=cS, a_perp=perp, part_lambda=part_lam, part_rest=part_rest, outcome=outcome, carrier=carrier,
               sign_link=bool(sign_link), cos_a_d=Gau * math.copysign(1.0, eta) / math.sqrt(Gaa * Guu),
               same_basis=same_basis(s0.Qs, s1.Qs, names), eta=eta, eta_star_logged=eta_log, eta_star_recomputed=eta_rec,
               capped=capped, rho32=rho32, a_prime_vs_one_minus_eta_u=ap_rel, lam_prior_vs_lam_prev=lam_rel)

    # ---- verification ----
    checks = dict(step_rel=step_rel,
                  eta_rel=abs(eta_rec - eta_log) / max(abs(eta_log), 1e-300), K_rel=abs(K) / max(abs(H0x), 1e-300), capped=capped)
    ok = dict(step=step_rel <= STEP_TOL, eta=checks["eta_rel"] <= ETA_TOL, cap=capped == 0, K=checks["K_rel"] <= K_TOL)
    if bgdir is not None:
        pb = os.path.join(bgdir, arm, "state_k%d.pt" % k)
        if bg._md5f(pb) != df82[tag]["state_md5"]:
            stop("BESTGAIN state %s is not the file DF82 was read from" % pb)
        tb = torch.load(pb, map_location="cpu", weights_only=False)["theta"]
        th_new = {nm: s1.th[nm].cpu() for nm in names}
        checks["state_rel"] = vnorm(vdiff(th_new, tb, names), names) / vnorm(tb, names)
        checks["state_rel_tensor_max"] = max(float((th_new[nm].double() - tb[nm].double()).norm() / tb[nm].double().norm())
                                             for nm in names if float(tb[nm].double().norm()) > 0)
        checks["alpha_rel"] = abs(alpha - df82[tag]["alpha"]) / abs(df82[tag]["alpha"])
        ok["state"] = checks["state_rel"] <= STATE_TOL
        ok["alpha"] = checks["alpha_rel"] <= ALPHA_TOL
    rec["checks"], rec["ok"] = checks, {n: bool(v) for n, v in ok.items()}
    print("CHECK %s: %s ; %s" % (tag, " ".join("%s %.3g" % (n, v) for n, v in checks.items()),
                                 " ".join("%s=%s" % (n, "yes" if v else "NO") for n, v in ok.items())), flush=True)
    return rec


def main():
    if len(sys.argv) != (3 if SMOKE else 5):
        sys.exit(__doc__)
    root, odir = sys.argv[1], sys.argv[2]
    bgdir, alignf = (None, None) if SMOKE else (sys.argv[3], sys.argv[4])
    if LOSS != "ce" or ys.SEED != 5:
        sys.exit("bgpu1_read.py: STOP: YLOSS=ce and YSEED=5 only (got %s, %s)" % (LOSS, ys.SEED))
    if SMOKE and (DEV != "cpu" or os.environ.get("GATE")):
        sys.exit("bgpu1_read.py: STOP: BG_SMOKE=1 is for the CPU smoke only (YDEV=cpu, GATE unset)")
    if os.path.exists(odir) and os.listdir(odir):
        sys.exit("bgpu1_read.py: STOP: %s exists and is not empty; never overwritten" % odir)
    os.makedirs(odir, exist_ok=True)
    states = STATES
    if SMOKE:
        k_ = int(os.environ.get("BG_SMOKE_K", "12"))
        states = [("a1", k_), ("a2", k_)]
    df82 = None
    if not SMOKE:
        if bg._md5f(alignf) != ALIGN_MD5:
            sys.exit("bgpu1_read.py: STOP: %s is not DF82's summary.json" % alignf)
        df82 = {s["tag"]: s for s in json.load(open(alignf))["states"]}
    print("PROVENANCE bgpu1_read.py md5 %s ; bgprior_align.py md5 %s ; bestgain_grid.py md5 %s ; oh1.py md5 %s ; smoke %s ; F %d "
          "(seed %d)" % (bg._md5f(os.path.abspath(__file__)), bg._md5f(bga.__file__), bg._md5f(bg.__file__), bg._md5f(oh1.__file__),
                         SMOKE, NF, bg.SEED_F), flush=True)
    sopt = oh1.SOAP([torch.zeros(1, device=DEV, requires_grad=True)])      # only for SOAP's project / project_back
    with bg.TF32Off():                                                     # BGPRIOR's set F, the same draw
        XF, YF = ys.draw(NF, torch.Generator(device=DEV).manual_seed(bg.SEED_F))
    recs = [read_state(arm, k, root, sopt, XF, YF, bgdir, df82) for arm, k in states]

    bad = ["%s:%s" % (r["tag"], n) for r in recs for n, v in r["ok"].items() if not v]
    state_max = alpha_max = None
    if not SMOKE:
        state_max = max(r["checks"]["state_rel"] for r in recs)
        alpha_max = max(r["checks"]["alpha_rel"] for r in recs)
        print("BGPU1_STATE_MAX = %.6g" % state_max)
        print("BGPU1_ALPHA_REPRO_MAX = %.6g" % alpha_max, flush=True)
    if bad and not SMOKE:
        stop("verification failed (%s); no number of the table is read" % " ".join(bad))
    if bad:
        print("SMOKE: checks not met (readout only): %s" % " ".join(bad))
    for r in recs:
        print("ROW %s: alpha %.6g (SE %.3g) ; S %.6g (SE %.3g) ; H0 %.6g (SE %.3g) ; Q %.6g (SE %.3g) ; N %.6g ; C %.6g ; R %.6g ; "
              "K %.6g ; c %.6g ; cS %.6g ; grad.a_perp %.6g = lambda %.6g + rest %.6g" % (
                  r["tag"], r["alpha"], r["alpha_se"], r["S"], r["S_se"], r["H0"], r["H0_se"], r["Q"], r["Q_se"], r["N"], r["C"],
                  r["R"], r["K"], r["c"], r["cS"], r["a_perp"], r["part_lambda"], r["part_rest"]))
        print("RECORD %s: cos_GF(a, d) %.4g ; same basis k-1,k %s ; eta %.5g ; rho^32 %.5g ; |a' - (1-eta)u| / |(1-eta)u| %.3g ; "
              "lam_prior(k) vs lam(k-1) %.3g" % (r["tag"], r["cos_a_d"], r["same_basis"], r["eta"], r["rho32"],
                                                r["a_prime_vs_one_minus_eta_u"], r["lam_prior_vs_lam_prev"]))
        print("OUTCOME %s: %s%s ; sign(alpha) = -sign(cS) %s" % (r["tag"], r["outcome"],
                                                             "" if r["carrier"] is None else " ; " + r["carrier"],
                                                             "yes" if r["sign_link"] else "no"), flush=True)
    linked = sum(r["outcome"] == "linked" for r in recs)
    signn = sum(r["sign_link"] for r in recs)
    if not SMOKE:
        print("BGPU1_LINKED_N = %d" % linked)
        print("BGPU1_SIGN_N = %d" % signn)
    p = os.path.join(odir, "summary.json")
    with open(p + ".tmp", "w") as fh:
        json.dump(dict(task="BGPRIOR.u1", loss=LOSS, seed=ys.SEED, smoke=SMOKE, states=recs, state_max=state_max,
                       alpha_repro_max=alpha_max, linked_n=linked, sign_n=signn, labels=dict(
                           seed="seed 5, CE, 1 seed, preliminary", curvature="order 1 (R dropped, kernel at theta): truncation",
                           cap="rho^_32 is an ESTIMATE of the edge of R")), fh)
    os.replace(p + ".tmp", p)
    print("SAVE %s md5 %s" % (p, bg._md5f(p)))
    print("BGPU1 READ OK", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
