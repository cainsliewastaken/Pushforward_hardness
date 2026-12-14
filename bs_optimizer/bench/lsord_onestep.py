#!/usr/bin/env python
"""lsord_onestep.py -- LSORD rev 2 (contract active/inbox/2026-12-13_2359_propose-next_active.md, md5
d6e6765a2536e2b23fd6616009552dd7): per-step contrast of the order-1 and order-k line scales at saved states.

  lsord_onestep.py STATES_DIR OUT_DIR      (env: YDEV, YLOSS, YSEED=5 as oh1.py; LSORD_SMOKE=1 for the CPU smoke)
    mse: STATES_DIR = bso_MSEgap_B/mse_s5_gapB_states (state_k{60,100,300,500}.pt, pools.pt)
    ce : STATES_DIR = bso_BESTGAIN/states_ce          (a2/state_k{60,100}.pt, a1/state_k300.pt)

Objects (every order is a truncation and a design choice of the scale rule; nothing here is the best step):
  u         the saved direction.  mse: u_c = S["uc"] (fixed gain 0.1; primary), u1 = S["u1"] (pooled gain; secondary).  ce: u_taken =
            S["tens"][*]["u_taken"] (a2 fixed gain; a1 pooled).  The step is theta + eta u.
  series    z_j, j = 0..32, of the outputs along u on a scale batch (series.taylor, float64).
  eta_jvp   (reported only)  -a_1 / den on the scale batch: a_1 = sum r0.z_1 / N (raw residual oh1.resid0; no filter, no shrink),
            den = u^T G u (Gauss-Newton; oh1.py's eta=jvp arithmetic L1037-L1070); den <= 0 gives 0.  Clipped two-sided to the cap.
  eta_Lk    oh1.line_min (unchanged) on [0, top] of the batch loss of the output series sum_{j<=k} eta^j z_j, k = 1, 2, 4, 8,
            with no correction terms (dl = [], the xfit objective).  eta_L1 is the order-1 arm of the decision.
  end point a line scale >= top (1 - 1e-5) is set to top.
  same step |eta_k - eta_L1| <= 1e-5 top sets eta_k = eta_L1 (per-sequence differences exactly 0); same for eta_jvp against eta_L1.
  caps      top = 0.999 rho^, two root-test ESTIMATES (rootR.py), never R:  C-des (decides): mse rho^_32 on the 256 cap pool
            (pools.pt) union the batch (per-order norms added, oh1.pool_norms/_nadd); ce rho^_32 on the batch.  C-arm (attribution):
            rho^_24 on the batch (orders 0..24 of the same series).  A C-arm step with |eta| above the C-des rho^_32 is counted
            "left R or unclassified".  No step is called inside R.
  Delta     per batch b and scoring sequence s: L_s(theta) - L_s(theta + eta(b) u), real loss, float64 forward; F = 2048 fresh
            sequences (seed 71900).  Positive = decrease.  A scale of exactly 0 gives Delta exactly 0.
Scale batches: 64 x 32 sequences, seeds 71000..71063, drawn with TF32 off, independent of u; F and the batches are checked by
content hash against the states' xsep sets and the cap pool (any overlap: INVESTIGATE).
Checks (any failure: INVESTIGATE, exit 8, no verdict):
  E1  on the saved xe the saved direction reproduces the stored values to 1e-3 relative (mse: u1's rho^24, rho^32 (pool union xe)
      and eta* by a float32 jvp, as the run; ce: the U check u(g, nu) = u_taken, relative, at the level of the state's saved
      gain_rule (U_TOL: ppool 1e-6, const 1e-4; contract theory/inbox/LSORD.u3.md, a disclosed convention; an absent or
      other rule stops the run), and step_log eta*).
  E2  mse only: eta_L1 (after the end-point rule) = min(max(eta_jvp, 0), top) under the same cap to 1e-3 relative.  A pair no
      further apart than 1e-5 top is the contract's "same step" and also passes (its count is printed).
  E3  every scale, cap and loss finite.
Decision rule (per state and k = 2, 4, 8; C-des; primary direction), SE by THEORY.md section 8(b) (two-term over batches and F
sequences), two delta readings, delta = 0 and delta = delta_k (0.18, 0.45, 1.07; disclosed constants):
  Z = mean[Delta_k - (1 + delta) Delta_1], D = mean[Delta_k - Delta_1]; "resolved positive" = mean > 0 and >= 2 SE (section 8(d)).
  every batch "same step": "keep" (delta > 0) or "same" (delta = 0).  Otherwise, Delta_1 resolved positive: "raise" if Z and D
  are resolved positive and Delta_k is resolved positive; "keep" if Z < 0 and Z <= -2 SE; else "indeterminate".  Delta_1 not
  resolved positive: "raise" if D and Delta_k are resolved positive, else "indeterminate" (Z is a ratio contrast and does not
  decide there).  k = 2, delta_2: if 0.13 (series count only) in place of 0.18 changes the verdict it is "indeterminate".
  Per loss and delta reading: "raise to k" if at least half the states say "raise" and none has D < 0 with D <= -2 SE; "keep
  order 1" if no state says "raise"; else "state-dependent".
Metric keys for the theory note's PREDICT lines are printed once each, value last on the line (CAPFRAC, D k=2 Carm, NRAISE).
Pass marker "LSORD OK"; stop marker "INVESTIGATE" (exit 8).  Output: OUT_DIR/lsord_<loss>.pt (per-batch scales and caps,
per-sequence decreases) and lsord_<loss>.json (the table).  One seed (5): every reading preliminary.
LSORD_SMOKE=1 (CPU wrapper smoke only): 1 state (the first), 2 batches, F 64, checks E1-E3 and the arms; no verdict, no metric
key; the 256 cap pool is used whole (E1 needs it).
"""
import hashlib
import json
import math
import os
import sys
import time

import torch
from torch.func import jvp

import oh1
ys, series, rootR = oh1.ys, oh1.series, oh1.rootR
DEV, LOSS, B = oh1.DEV, oh1.LOSS, oh1.B
F64 = torch.float64
SMOKE = os.environ.get("LSORD_SMOKE", "") == "1"
NB = 2 if SMOKE else 64
NF = 64 if SMOKE else 2048
SEED_B0, SEED_F, FCHUNK = 71000, 71900, 512
KR, KR2, RCAP, JSUB = 32, 24, 0.999, 32
KS = (2, 4, 8)
ARMS = ("jvp", "L1", "L2", "L4", "L8")
CAPS = ("Cdes", "Carm")
SNAP, KSE = 1e-5, 2.0
U_TOL = {"ppool": 1e-6, "const": 1e-4}       # CE E1 U check, by the state's saved gain_rule (LSORD.u3); same values as bgprior_align.py
DELTA = {2: 0.18, 4: 0.45, 8: 1.07}
DELTA2_ALT = 0.13
MSE_STATES = [("state_k%d.pt" % k, k) for k in (60, 100, 300, 500)]
CE_STATES = [("a2/state_k60.pt", 60), ("a2/state_k100.pt", 100), ("a1/state_k300.pt", 300)]


def md5f(path):
    with open(path, "rb") as fh:
        return hashlib.md5(fh.read()).hexdigest()


def stop(msg):
    print("INVESTIGATE " + msg, flush=True)
    sys.exit(8)


def fin(x, what):
    """E3: every scale, cap and loss finite"""
    if not math.isfinite(x):
        stop("E3 not finite: %s = %r" % (what, x))
    return x


def rel(a, b):
    return 0.0 if a == b else abs(a - b) / max(abs(a), abs(b))


class TF32Off:
    def __enter__(self):
        self.s = (torch.backends.cuda.matmul.allow_tf32, torch.backends.cudnn.allow_tf32)
        torch.backends.cuda.matmul.allow_tf32 = torch.backends.cudnn.allow_tf32 = False

    def __exit__(self, *a):
        torch.backends.cuda.matmul.allow_tf32, torch.backends.cudnn.allow_tf32 = self.s


def per_seq_loss(pd, x, y):
    out = []
    with torch.no_grad():
        for c0 in range(0, x.shape[0], FCHUNK):
            z = ys.fwd(pd, x[c0:c0 + FCHUNK])
            yy = y[c0:c0 + FCHUNK]
            if LOSS == "mse":
                out.append((0.5 * ((z - yy) ** 2).sum(-1).mean(-1)).double())
            else:
                out.append(torch.nn.functional.cross_entropy(z.reshape(-1, oh1.O), yy.reshape(-1), reduction="none")
                           .view(z.shape[0], -1).mean(-1).double())
    return torch.cat(out)


def jvp_scale(z0, z1, y):
    """oh1.py eta=jvp (L1037-L1045, L1069): -a_1 / den, den = u^T G u (Gauss-Newton) on the same sequences; den <= 0 gives 0"""
    N = z0.shape[0] * z0.shape[1]
    if LOSS == "mse":
        den = float((z1 ** 2).sum()) / N
    else:
        pr = torch.softmax(z0, -1)
        den = float(((pr * z1 ** 2).sum(-1) - (pr * z1).sum(-1) ** 2).sum()) / N
    a1 = float((oh1.resid0(z0, y) * z1).sum()) / N
    if not (math.isfinite(den) and math.isfinite(a1)):
        stop("E3 not finite: jvp scale den %r a1 %r" % (den, a1))
    return -a1 / den if den > 0 else 0.0


def line_scale(zs, y, k, top):
    """oh1.line_min unchanged on the order-k output series; end-point rule"""
    eta = oh1.line_min(zs[:k + 1], y, [], top)[0]
    fin(eta, "line scale k=%d" % k)
    return top if eta >= top * (1 - SNAP) else eta


def cap_top(r, what):
    if not (math.isfinite(r) and r > 0):
        stop("E3 cap not usable: rho^ %s = %r (no finite positive edge in the root-test estimate)" % (what, r))
    return RCAP * r


def crossed(z):
    """THEORY.md section 8(b): z (B, F); mean and two-term SE, SE^2 = Var_b(batch means)/B + Var_s(sequence means)/F"""
    nb, nf = z.shape
    return (float(z.mean()), math.sqrt(float(z.mean(1).var(unbiased=True)) / nb + float(z.mean(0).var(unbiased=True)) / nf))


def resolved(ms):
    return ms[0] > 0 and ms[0] >= KSE * ms[1]


def resolved_neg(ms):
    return ms[0] < 0 and ms[0] <= -KSE * ms[1]


def state_verdict(dk, d1, same_all, delta):
    """dk, d1: (B, F) decreases of the order-k and order-1 line arms"""
    Z = crossed(dk - (1 + delta) * d1)
    D = crossed(dk - d1)
    if same_all:
        v = "keep" if delta > 0 else "same"
    elif resolved(crossed(d1)):
        if resolved(Z) and resolved(D) and resolved(crossed(dk)):
            v = "raise"
        elif resolved_neg(Z):
            v = "keep"
        else:
            v = "indeterminate"
    else:
        v = "raise" if resolved(D) and resolved(crossed(dk)) else "indeterminate"
    return dict(verdict=v, Z=Z[0], SE_Z=Z[1], D=D[0], SE_D=D[1])


def load_states(sdir):
    """-> list of dict(k, file, md5, names, theta, dirs {name: u}, xe, ye, S), primary direction first"""
    out = []
    for f, k in (MSE_STATES if LOSS == "mse" else CE_STATES)[:1 if SMOKE else None]:
        p = os.path.join(sdir, f)
        S = torch.load(p, map_location="cpu", weights_only=False)
        if S["loss"] != LOSS or S["seed"] != ys.SEED or S["k"] != k:
            stop("state %s is loss %s seed %d k %d; expected %s %d %d" % (p, S["loss"], S["seed"], S["k"], LOSS, ys.SEED, k))
        names = S["names"]
        th = {nm: S["theta"][nm].to(DEV) for nm in names}
        if LOSS == "mse":
            if (S["kR"], S["kR2"], S["rcap"], S["jsub"]) != (KR, KR2, RCAP, JSUB):
                stop("state %s: kR, kR2, rcap, jsub = %s" % (p, (S["kR"], S["kR2"], S["rcap"], S["jsub"])))
            dirs = dict(u_c={nm: S["uc"][nm].to(DEV) for nm in names}, u1={nm: S["u1"][nm].to(DEV) for nm in names})
        else:
            a = dict(oh1.ARM0, **S["arm"])
            if (a["eta"], a["xfit"], a["ashr"], a["c"], a["decay"], a["kR"], a["kR2"], a["capset"], min(a["jsub"], B)) != \
                    ("jvp", 1, 0, 1.0, 0, KR, KR2, "batch", JSUB):
                stop("state %s: unexpected arm %s" % (p, S["arm"]))
            dirs = dict(u_taken={nm: S["tens"][nm]["u_taken"].to(DEV) for nm in names})
        out.append(dict(k=k, file=f, md5=md5f(p), names=names, theta=th, dirs=dirs, xe=S["xe"].to(DEV), ye=S["ye"].to(DEV), S=S))
    return out


def check_e1(st, XP):
    S, names, th = st["S"], st["names"], st["theta"]
    xj, yj = st["xe"][:JSUB], st["ye"][:JSUB]
    dn = "u1" if LOSS == "mse" else "u_taken"
    u = st["dirs"][dn]
    z_, dz_ = jvp(lambda q_: ys.fwd(q_, xj), (th,), (u,))          # float32, as the run
    es = jvp_scale(z_, dz_, yj)
    if LOSS == "mse":
        p64 = {nm: th[nm].double() for nm in names}
        u64 = {nm: u[nm].double() for nm in names}
        with torch.no_grad():
            zR, _ = series.taylor(p64, u64, st["xe"], KR)
            nu2 = oh1._nadd(oh1.pool_norms(p64, u64, XP[0], KR), rootR.norms(torch.stack(zR)))
        r24, r32 = rootR.radius_from_norms(nu2[:KR2 + 1]), rootR.radius_from_norms(nu2)
        got = dict(rho24=(r24, S["rho24"]), rho32=(r32, S["rho32"]), eta_star=(es, S["eta_star"]))
        du = None
    else:
        rule = S.get("gain_rule")
        if rule not in U_TOL:
            stop("E1 k=%d: gain rule %r has no U-check level (known: %s)" % (st["k"], rule, sorted(U_TOL)))
        TT = S["tens"]
        sopt = oh1.SOAP([torch.zeros(1, device=DEV, requires_grad=True)])    # only for SOAP's project_back
        du, um = 0.0, 0.0
        for nm, shp in zip(names, S["shapes"]):
            lam = TT[nm]["lam"].to(DEV)
            tol = max(shp) * torch.finfo(lam.dtype).eps * float(lam.max())
            pinv = torch.where(lam > tol, 1 / lam.clamp_min(1e-300), torch.zeros_like(lam))
            m = TT[nm]["m_minus"].to(DEV) + float(TT[nm]["g"]) * TT[nm]["nu"].to(DEV)
            Q = [q.to(DEV) if torch.is_tensor(q) else q for q in TT[nm]["Q"]]
            du = max(du, float((sopt.project_back(-(pinv * m), {"Q": Q}) - u[nm]).abs().max()))
            um = max(um, float(u[nm].abs().max()))
        du = du / um
        got = dict(eta_star=(es, S["step_log"]["eta_star"]))
    diffs = {kk: rel(a, b) for kk, (a, b) in got.items()}
    lev = {} if du is None else dict(gain_rule=rule, u_tol=U_TOL[rule])
    bad = [kk for kk, v in diffs.items() if not v <= 1e-3] + ([] if du is None or du <= lev["u_tol"] else ["U"])
    print("E1 k=%d %s: %s%s%s" % (st["k"], dn, " ; ".join("%s %.7g stored %.7g (rel %.2g)" % (kk, a, b, diffs[kk])
                                                          for kk, (a, b) in got.items()),
                                  "" if du is None else " ; U check rel %.3g (gain rule %s, level %g)" % (du, rule, lev["u_tol"]),
                                  "" if not bad else "  NOT REPRODUCED"), flush=True)
    if bad:
        stop("E1 k=%d: stored values not reproduced: %s" % (st["k"], bad))
    return dict(diffs=diffs, u_check=du, **lev)


def run_dir(st, dn, bats, XF, YF, L0, XP):
    """one state and direction: scales of every arm under both caps on every batch, per-sequence decreases on F"""
    names = st["names"]
    p64 = {nm: st["theta"][nm].double() for nm in names}
    u64 = {nm: st["dirs"][dn][nm].double() for nm in names}
    ns2P = None
    if LOSS == "mse":
        ns2P = oh1.pool_norms(p64, u64, XP[0], KR)                 # one pool series per state and direction
    D = {c: {a: torch.zeros(NB, NF, dtype=F64) for a in ARMS} for c in CAPS}
    eta = {c: {a: [] for a in ARMS} for c in CAPS}
    raw_jvp, tops, rhos = [], {c: [] for c in CAPS}, {c: [] for c in CAPS}
    e2_floor = 0
    for b, (xb, yb) in enumerate(bats):
        with torch.no_grad():
            zs, _ = series.taylor(p64, u64, xb, KR)
            nx = rootR.norms(torch.stack(zs))
        r_des = rootR.radius_from_norms(oh1._nadd(ns2P, nx) if LOSS == "mse" else nx)
        r_arm = rootR.radius_from_norms(nx[:KR2 + 1])
        ej = jvp_scale(zs[0], zs[1], yb)
        fin(ej, "jvp scale")
        raw_jvp.append(ej)
        done = {0.0: torch.zeros(NF, dtype=F64)}                   # equal scales are evaluated once
        for c, r in (("Cdes", r_des), ("Carm", r_arm)):
            top = cap_top(r, "%s k_state=%d %s b=%d" % (c, st["k"], dn, b))
            tops[c].append(top)
            rhos[c].append(r)
            e = {"L%d" % k: line_scale(zs, yb, k, top) for k in (1,) + KS}
            eL1 = e["L1"]
            e["jvp"] = math.copysign(min(abs(ej), top), ej)
            if LOSS == "mse":
                ref = min(max(ej, 0.0), top)
                if rel(eL1, ref) > 1e-3:
                    if abs(eL1 - ref) > SNAP * top:
                        stop("E2 k=%d %s %s b=%d: eta_L1 %.10g vs min(max(eta_jvp, 0), top) %.10g" % (st["k"], dn, c, b, eL1, ref))
                    e2_floor += 1
            for a in ("jvp",) + tuple("L%d" % k for k in KS):
                if abs(e[a] - eL1) <= SNAP * top:
                    e[a] = eL1
            for a in ARMS:
                v = e[a]
                eta[c][a].append(v)
                if v not in done:
                    Ls = per_seq_loss({nm: p64[nm] + v * u64[nm] for nm in names}, XF, YF)
                    if not bool(torch.isfinite(Ls).all()):
                        stop("E3 not finite: loss on F at k=%d %s %s b=%d eta=%r" % (st["k"], dn, c, b, v))
                    done[v] = (L0 - Ls).cpu()
                D[c][a][b] = done[v]
    if LOSS == "mse":
        print("E2 k=%d %s: eta_L1 = min(max(eta_jvp, 0), top) on %d batches x 2 caps (passed by the same-step threshold only: %d)"
              % (st["k"], dn, NB, e2_floor), flush=True)
    return dict(D=D, eta=eta, raw_jvp=raw_jvp, top=tops, rho=rhos, e2_floor=e2_floor)


def summarize(k, dn, R):
    """the table of one state and direction (printed and returned)"""
    T = dict(k=k, dir=dn, neg_jvp=sum(e < 0 for e in R["raw_jvp"]) / NB, caps={})
    print("STATE k=%d dir %s: fraction of batches with eta_jvp < 0: %.3f" % (k, dn, T["neg_jvp"]))
    for c in CAPS:
        top = R["top"][c]
        med = sorted(top)[NB // 2]
        C = T["caps"][c] = dict(top_median=med, top_min=min(top), top_max=max(top), arms={}, contrasts={})
        C["left"] = {a: sum(abs(e) > rd for e, rd in zip(R["eta"][c][a], R["rho"]["Cdes"])) for a in ARMS} if c == "Carm" else None
        print("  %s: top = 0.999 rho^ median %.4g [%.4g, %.4g] (a root-test ESTIMATE)%s"
              % (c, med, min(top), max(top), "" if c == "Cdes" else " ; steps above the C-des rho^_32 (left R or unclassified): "
                 + " ".join("%s %d" % (a, n) for a, n in C["left"].items())))
        for a in ARMS:
            e = R["eta"][c][a]
            mu = sum(e) / NB
            sd = math.sqrt(sum((x - mu) ** 2 for x in e) / max(NB - 1, 1))
            dm, se = crossed(R["D"][c][a])
            A = C["arms"][a] = dict(eta_median=sorted(e)[NB // 2], eta_mean=mu, eta_sd=sd, eta_min=min(e), eta_max=max(e),
                                    capset=sum(abs(x) == t for x, t in zip(e, top)) / NB,
                                    same=sum(x == y for x, y in zip(e, R["eta"][c]["L1"])) / NB,
                                    gap_L1=sum(abs(x - y) / t for x, y, t in zip(e, R["eta"][c]["L1"], top)) / NB, Delta=dm, SE=se)
            print("    arm %-3s eta median %.4g (sd %.3g, [%.4g, %.4g]) ; cap-set %.3f ; same step as L1 %.3f ; "
                  "mean |eta - eta_L1|/top %.3g ; Delta %.6g (SE %.2g)"
                  % (a, A["eta_median"], sd, min(e), max(e), A["capset"], A["same"], A["gap_L1"], dm, se))
        d1 = R["D"][c]["L1"]
        m, s = crossed(d1 - R["D"][c]["jvp"])
        C["L1_minus_jvp"] = (m, s)
        print("    Delta_L1 - Delta_jvp %.6g (SE %.2g) (no decision)" % (m, s))
        for kk in KS:
            dk = R["D"][c]["L%d" % kk]
            same_all = C["arms"]["L%d" % kk]["same"] == 1.0
            v0, vk = state_verdict(dk, d1, same_all, 0.0), state_verdict(dk, d1, same_all, DELTA[kk])
            alt = None
            if kk == 2:
                alt = state_verdict(dk, d1, same_all, DELTA2_ALT)["verdict"]
                if alt != vk["verdict"]:
                    vk = dict(vk, verdict="indeterminate", at_018=vk["verdict"])
            C["contrasts"][kk] = dict(delta0=v0, deltak=vk, alt_013=alt)
            print("    k=%d: D %.6g (SE %.2g) ; delta 0: Z %.6g (SE %.2g) -> %s ; delta %.2f: Z %.6g (SE %.2g) -> %s%s"
                  % (kk, v0["D"], v0["SE_D"], v0["Z"], v0["SE_Z"], v0["verdict"], DELTA[kk], vk["Z"], vk["SE_Z"], vk["verdict"],
                     "" if alt is None else " (with delta 0.13: %s)" % alt))
    return T


def loss_verdicts(tables, primary):
    """per loss: the rule over the states (C-des, primary direction), one verdict per delta reading and k"""
    ts = [t for t in tables if t["dir"] == primary]
    out = {}
    for kk in KS:
        for rd in ("delta0", "deltak"):
            vs = [t["caps"]["Cdes"]["contrasts"][kk][rd] for t in ts]
            nr = sum(v["verdict"] == "raise" for v in vs)
            veto = any(resolved_neg((v["D"], v["SE_D"])) for v in vs)
            if nr == 0:
                v = "keep order 1"
            elif 2 * nr >= len(vs) and not veto:
                v = "raise to %d" % kk
            else:
                v = "state-dependent (designs stay at order 1)"
            dl = 0.0 if rd == "delta0" else DELTA[kk]
            ratio = sum(t["caps"]["Cdes"]["arms"]["L%d" % kk]["Delta"] for t in ts) / len(ts) / (1 + dl)
            out["k%d_%s" % (kk, rd)] = dict(verdict=v, nraise=nr, veto=veto, states=[x["verdict"] for x in vs], mean_ratio=ratio)
            print("VERDICT %s k=%d %s: %s (states %s ; veto %s ; mean Delta_k/(1+delta) %.6g, readout)"
                  % (LOSS, kk, rd, v, " ".join(x["verdict"] for x in vs), "yes" if veto else "no", ratio))
    return out


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sdir, odir = sys.argv[1], sys.argv[2]
    if SMOKE and DEV != "cpu":
        sys.exit("lsord_onestep.py: STOP: LSORD_SMOKE=1 is for the CPU smoke only (YDEV=cpu)")
    if ys.SEED != 5 or B != 32 or oh1.T != 32:
        sys.exit("lsord_onestep.py: STOP: the contract's setting is YSEED=5, B=32, T=32")
    if os.path.exists(odir) and os.listdir(odir):
        sys.exit("lsord_onestep.py: STOP: %s exists and is not empty; never overwritten" % odir)
    torch.set_num_threads(int(os.environ.get("OMP_NUM_THREADS", "2")))
    t0 = time.time()
    print("PROVENANCE lsord_onestep.py md5 %s ; oh1.py md5 %s ; series.py md5 %s ; rootR.py md5 %s" % (
        md5f(os.path.abspath(__file__)), md5f(oh1.__file__), md5f(series.__file__), md5f(rootR.__file__)))
    print("CONFIG loss %s seed %d device %s ; batches %d x %d (seeds %d..) ; F %d (seed %d) ; series order %d ; smoke %s"
          % (LOSS, ys.SEED, DEV, NB, B, SEED_B0, NF, SEED_F, KR, SMOKE), flush=True)
    states = load_states(sdir)
    for st in states:
        print("STATE FILE %s md5 %s" % (st["file"], st["md5"]))
    XP = None
    if LOSS == "mse":
        pp = os.path.join(sdir, "pools.pt")
        P = torch.load(pp, map_location="cpu", weights_only=False)
        hp = hashlib.md5("".join(oh1.seq_hashes(P["xp"])).encode()).hexdigest()
        print("POOL cap pool %d seqs (seed %d) hash-list md5 %s (saved %s) ; pools.pt md5 %s"
              % (P["xp"].shape[0], P["seed_pool"], hp, P["hash_pool"], md5f(pp)))
        if P["seed"] != ys.SEED or hp != P["hash_pool"] or P["xp"].shape[0] != 256:
            stop("the cap pool differs from its saved hash list, seed or size")
        XP = (P["xp"].to(DEV), P["yp"].to(DEV))
    # draws (TF32 off) and overlap checks by content hash
    with TF32Off():
        XF, YF = ys.draw(NF, torch.Generator(device=DEV).manual_seed(SEED_F))
        bats = [ys.draw(B, torch.Generator(device=DEV).manual_seed(SEED_B0 + j)) for j in range(NB)]
    hF = set(oh1.seq_hashes(XF))
    hB = [set(oh1.seq_hashes(x)) for x, _ in bats]
    hall = set().union(*hB)
    hS = set()
    for st in states:
        hS |= set(oh1.seq_hashes(st["xe"]))
    hP = set(oh1.seq_hashes(XP[0])) if XP is not None else set()
    ov = dict(F_batches=len(hF & hall), F_statexsep=len(hF & hS), F_cappool=len(hF & hP), batches_statexsep=len(hall & hS),
              batches_cappool=len(hall & hP), batches_pairwise=sum(len(h) for h in hB) - len(hall), F_dup=NF - len(hF))
    print("SETS overlaps %s" % ov, flush=True)
    if any(ov.values()):
        stop("sequence overlap between F, the batches, the states' xsep sets or the cap pool")
    e1 = {st["k"]: check_e1(st, XP) for st in states}           # E1 at every state before any arm is computed
    os.makedirs(odir, exist_ok=True)
    tables, raw = [], {}
    for st in states:
        names = st["names"]
        L0 = per_seq_loss({nm: st["theta"][nm].double() for nm in names}, XF, YF)
        if not bool(torch.isfinite(L0).all()):
            stop("E3 not finite: loss on F at theta, k=%d" % st["k"])
        for dn in st["dirs"]:
            ts = time.time()
            R = run_dir(st, dn, bats, XF, YF, L0, XP)
            tables.append(summarize(st["k"], dn, R))
            raw["k%d_%s" % (st["k"], dn)] = dict(D=R["D"], eta=R["eta"], eta_jvp_raw=R["raw_jvp"], top=R["top"], rho=R["rho"])
            print("  state k=%d dir %s done in %.0fs" % (st["k"], dn, time.time() - ts), flush=True)
    meta = dict(loss=LOSS, seed=ys.SEED, smoke=SMOKE, batches=NB, F=NF, overlaps=ov, e1=e1,
                states={st["file"]: st["md5"] for st in states}, delta=DELTA, delta2_alt=DELTA2_ALT,
                code=dict(lsord=md5f(os.path.abspath(__file__)), oh1=md5f(oh1.__file__)),
                labels="seed 5 only: preliminary ; caps are root-test ESTIMATES, never R ; every order is a truncation of the "
                       "scale rule ; one step only")
    primary = "u_c" if LOSS == "mse" else "u_taken"
    out = dict(meta=meta, tables=tables)
    if not SMOKE:
        out["verdicts"] = loss_verdicts(tables, primary)
        C = {t["k"]: t["caps"] for t in tables if t["dir"] == primary}
        if LOSS == "mse":                                       # the theory note's metric keys, value last on the line
            print("CAPFRAC k=2 Cdes uc k=60: %.6g" % C[60]["Cdes"]["arms"]["L2"]["capset"])
            for k in (300, 500):
                print("D k=2 Carm uc k=%d: %.6g" % (k, C[k]["Carm"]["contrasts"][2]["delta0"]["D"] + 0.0))
        for rd in ("delta0", "deltak"):
            print("NRAISE k=2 Cdes %s %s: %d" % (rd, LOSS, out["verdicts"]["k2_" + rd]["nraise"]))
    torch.save(dict(meta=meta, raw=raw), os.path.join(odir, "lsord_%s.pt" % LOSS))
    with open(os.path.join(odir, "lsord_%s.json" % LOSS), "w") as fh:
        json.dump(out, fh)
    print("SAVE %s md5 %s ; wall %.0fs" % (os.path.join(odir, "lsord_%s.pt" % LOSS),
                                           md5f(os.path.join(odir, "lsord_%s.pt" % LOSS)), time.time() - t0))
    print("LSORD OK %s: %d states%s ; 1 seed, preliminary" % (LOSS, len(states), " (smoke: no verdict)" if SMOKE else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
