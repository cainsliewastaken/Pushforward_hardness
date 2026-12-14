#!/usr/bin/env python
"""bgprior_align.py -- BGPRIOR part 1 and M8 (contract active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md): at saved
states, how the carried prior m- and the reading nu combine in the step.  Read-only: saved states in, a new out dir written.

  bgprior_align.py align        STATES_CE_DIR  OUT_DIR  GRID_CE_A2_DIR     (states <dir>/a1 k60,100,300 and <dir>/a2 k60,100)
  bgprior_align.py align_mse    STATES_MSE_DIR OUT_DIR  CE_ALIGN_DIR       (states k100,300; CE_ALIGN_DIR: lineopt.json only)
  bgprior_align.py align_mse_a2 STATES_DIR     OUT_DIR  GRID_MSE_A2_DIR    (state k100 of arm 2)
  bgprior_align.py keycheck     STATE_DIR K REF_MD5                        (the keys the grid and U CHECK read, and pools.pt)
  bgprior_align.py gridcheck    STATES_DIR GRID_DIR K[,K] GRID_LOG GRID_EXIT   (part 2 / grid_mse_a2: the const-arm acceptance
    rule of the unchanged bestgain_grid.py, its run-log lines and the gbest_lo_k<k> keys)
  (env as oh1.py: YDEV, YLOSS, YSEED.  Arm-1 SCALE CHECK references: $SCRATCH/hn_logs/bso_BESTGAIN/grid_{ce,mse}.
   The CPU smoke of align has no GRID_CE_A2_DIR.)

Objects (stand-ins and order-1 fits; nothing here is the best step):
  a = -G+ m-,  b = -G+ nu_b  (G+ = pinv of the saved lambda^ in SOAP's saved basis; nu_b = P(g^_b) - m-, batches 41000..41007)
  alpha = gbar_F . G+ m- = -(mean over F of the per-sequence derivative of the loss along a), per-sequence SE over F
  per batch: H = [a^T G a, a^T G b; ., b^T G b], r = [x.a, x.b] by jvp on b's own xsep sequences (the design scale's
    arithmetic, oh1.py L1030-L1042) [truncation: order 1, remainder dropped, kernel at theta]; free / same-sign / family
    fits (signfit.py); each fitted direction d as a whole gets the two-sided cap: eta = min(1, 0.999 rho^_32(d))
    ("cap-set", the cap an ESTIMATE of the edge of R, never "inside R").
  design steps eta*(u) u, u(g) = -G+(m- + g nu_b) by ONE back-projection (bestgain_grid.py u_of), capped by design_cap.
  every scored step: real loss on F (2048 sequences, seed 31021) at theta + step, per sequence, minus L0.
Checks (gate on the GPU; printed readouts in the CPU smoke): U CHECK (saved g and nu give u_taken: ppool 1e-6, const 1e-4),
  SCALE CHECK (eta*^ and rho^_32 at g 0, 0.1, 1.0 equal the grid json's to 1e-6 relative), set overlaps by content hash.
Line-optimum readout (no rule, branch or check reads it): after every decision quantity is printed and summary.json written, the
  real-loss line optimum s_A of u(0.1) on set A (1024 sequences, seed 31031): 25 log-spaced points per sign in
  [1e-4, 1] x 0.999 rho^_32 (stepgap.line's grid, both signs); V_b = sign(s_A) (eta*^_b - s_A).  Written to lineopt.json.
BG_SMOKE=1 (CPU smoke only): 2 batches, F 64, A 64, the MSE cap pool cut to BG_POOLN (32).
Pass marker "ALIGN OK".  Stop markers: "INVESTIGATE" (exit 8), refusal.
"""
import hashlib
import json
import math
import os
import re
import statistics
import sys
import time

import torch
from torch.func import jvp

import bestgain_grid as bg              # also installs the grid's NaN/inf guard on stdout
import signfit

oh1, ys, series, rootR = bg.oh1, bg.oh1.ys, bg.oh1.series, bg.oh1.rootR
DEV, LOSS, B = oh1.DEV, oh1.LOSS, oh1.B
F64 = torch.float64
SMOKE = bg.SMOKE
NB, NF = bg.NB, bg.NF
SEED_A = 31031
NA = 64 if SMOKE else 1024
GD = [0.0, 0.1, 0.5, 1.0]
GSCALE = [0.0, 0.1, 1.0]
SCALE_TOL = 1e-6
U_TOL = {"ppool": 1e-6, "const": 1e-4}       # by the state's saved gain_rule (contract)
NGRID = 25
CHUNK_F = 256
REF = {"ce": {"a1": "9827064c9ab612698a0f51db3d497da9", "a2": "2f8618a891582a1c0181b7f4e6efee4e"},
       "mse": {"a1": "a0bf2041cd0c170d2de88d482634c52c", "a2": "d9fc47f0"}}
RULE = {"a1": "ppool", "a2": "const"}
STATES = {"align": [("a1", 60), ("a1", 100), ("a1", 300), ("a2", 60), ("a2", 100)],
          "align_mse": [("a1", 100), ("a1", 300)],
          "align_mse_a2": [("a2", 100)]}


def stop(msg):
    print("INVESTIGATE " + msg + ": STOP", flush=True)
    sys.exit(8)


def finite(x, what):
    if not math.isfinite(x):
        stop("non-finite value (%s = %r)" % (what, x))
    return x


def num(x):
    return "unbounded" if math.isinf(x) else "%.6g" % x


def state_keys_ok(S):
    """every key bestgain_grid.py, the U CHECK and this script read; returns the list of missing ones"""
    miss = [k for k in ("k", "names", "shapes", "arm", "loss", "seed", "theta", "tens", "xsep_hashes", "gain_rule", "step_log",
                        "window", "ref_md5", "K") if k not in S]
    if not miss:
        for nm in S["names"]:
            T_ = S["tens"].get(nm)
            if T_ is None:
                miss.append("tens[%s]" % nm)
                continue
            miss += ["tens[%s][%s]" % (nm, k) for k in ("Q", "m_minus", "nu", "lam", "u_taken", "g", "diagG", "diagG_se", "T")
                     if k not in T_]
    if not miss and "eta" not in S["step_log"]:
        miss.append("step_log[eta]")
    return miss


def keycheck(sdir, k, refmd5):
    sf, pf = os.path.join(sdir, "state_k%d.pt" % k), os.path.join(sdir, "pools.pt")
    if not (os.path.exists(sf) and os.path.exists(pf)):
        print("KEYCHECK no: %s or pools.pt absent in %s" % (os.path.basename(sf), sdir))
        return 1
    S = torch.load(sf, map_location="cpu", weights_only=False)
    P = torch.load(pf, map_location="cpu", weights_only=False)
    miss = state_keys_ok(S) + ["pools[%s]" % x for x in ("xp", "yp", "hash_pool", "seed_pool") if x not in P]
    ref = str(S.get("ref_md5", ""))
    ok = not miss and ref.startswith(refmd5) and S["k"] == k and S["loss"] == LOSS and S["seed"] == ys.SEED
    print("KEYCHECK %s: %s md5 %s ; pools.pt md5 %s ; ref md5 %s ; missing keys %s" % (
        "yes" if ok else "no", sf, bg._md5f(sf), bg._md5f(pf), ref, miss or "none"))
    return 0 if ok else 1


def gridcheck(sdir, gdir, ks, logf, rc):
    """bestgain_grid.py stays unchanged: its 1e-6 U CHECK can stop (exit 3) on a const-arm state.  Accept iff exit 0 with
    'GRID OK', or exit 3 and (a) every grid json written, (b) the only INVESTIGATE lines are STATE U CHECK lines and the closing
    line, (c) on the GPU every state's gain rule const and delta_u <= 1e-4.  CPU smoke: (a), (b) and no NaN / traceback."""
    lines = open(logf).read().splitlines()
    shown = re.compile(r"^(PROVENANCE|POOL|SMOKE|STATE|SETS|  design scale|  cap2|  \(i\)|    ghat|  \(ii\)|  S6|S6|FLOPS|GRID OK)")
    closing = "INVESTIGATE: a check failed (see above)"
    state_re = re.compile(r"^STATE k=(\d+) .*U CHECK .*max \|diff\| (\S+?)(  INVESTIGATE)?$")
    bad = []
    if rc not in (0, 3):
        bad.append("bestgain_grid.py exit %d" % rc)
    ok_line = any(l.startswith("GRID OK") for l in lines)
    if rc == 0 and not ok_line:
        bad.append("exit 0 without GRID OK")
    for l in lines:
        m = state_re.match(l)
        if "INVESTIGATE" in l and not (rc == 3 and (l == closing or (m and m.group(3)))):
            bad.append("line: " + l)
        if l.startswith("Traceback") or re.match(r"NONFINITE [1-9]", l):
            bad.append("line: " + l)
    du = {int(m.group(1)): float(m.group(2)) for m in (state_re.match(l) for l in lines) if m}
    recs, delta = {}, {}
    for k in ks:
        pj_, sf = os.path.join(gdir, "grid_k%d.json" % k), os.path.join(sdir, "state_k%d.pt" % k)
        if not (os.path.exists(pj_) and os.path.exists(sf) and k in du):
            bad.append("k=%d: grid json, state file or STATE line missing" % k)
            continue
        recs[k] = json.load(open(pj_))
        S = torch.load(sf, map_location="cpu", weights_only=False)
        delta[k] = du[k] / max(float(S["tens"][nm]["u_taken"].abs().max()) for nm in S["names"])
        if not SMOKE and not (S["gain_rule"] == "const" and delta[k] <= U_TOL["const"]):
            bad.append("k=%d: gain rule %s, delta_u %.3g against the const-arm level 1e-4" % (k, S["gain_rule"], delta[k]))
    if bad:                                              # every other case stops: the raw lines are shown unchanged
        print("\n".join(l for l in lines if shown.match(l) or "INVESTIGATE" in l or "NONFINITE" in l))
        print("\n".join(lines[-15:]))
        print("INVESTIGATE grid check: %s: STOP" % " ; ".join(bad))
        return 8
    for l in lines:
        if l != closing and shown.match(l):
            print(l.replace("  INVESTIGATE", " (above 1e-6, within the const-arm 1e-4)" if not SMOKE else
                            " (smoke: CPU arithmetic, readout)") if l.startswith("STATE ") else l)
    for k in ks:
        g = recs[k]["i"]
        am = "%.6f" % g["argmin"]
        print("gbest_lo_k%d = %.6g" % (k, g["union"][0]))
        print("  k=%d bracket [%.4g, %.4g] ; 2-SE union [%.4g, %.4g] (%s) ; J(0.1) - J(argmin g=%s) = %.6g [argmin selected on "
              "the scored batches and F: biased toward beaten; readout]" % (
                  k, g["bracket"][0], g["bracket"][1], g["union"][0], g["union"][1], "unresolved" if g["unresolved"] else "resolved",
                  am, g["J"]["0.100000"] - g["J"][am]))
    if not SMOKE:
        print("GRID OK (const arm: U CHECK delta_u = %s <= 1e-4)" % ", ".join("k%d %.3g" % (k, delta[k]) for k in ks))
    print("GRID OK", flush=True)
    return 0


class State:
    """one saved state: the grid's own objects, formed as bestgain_grid.grid_state forms them"""

    def __init__(self, arm, k, sdir, sopt):
        self.arm_label, self.k = arm, k
        self.tag = "%s_k%d" % (arm, k)
        self.sf = os.path.join(sdir, "state_k%d.pt" % k)
        if not os.path.exists(self.sf):
            stop("no state file %s" % self.sf)
        S = torch.load(self.sf, map_location="cpu", weights_only=False)
        miss = state_keys_ok(S)
        if miss:
            stop("state %s lacks %s" % (self.sf, miss))
        if S["loss"] != LOSS or S["seed"] != ys.SEED or S["k"] != k:
            stop("state %s is loss %s seed %d k %d; wanted %s %d %d" % (self.sf, S["loss"], S["seed"], S["k"], LOSS, ys.SEED, k))
        if not str(S["ref_md5"]).startswith(REF[LOSS][arm]) or S["gain_rule"] != RULE[arm]:
            stop("state %s is not arm %s (ref md5 %s, gain rule %s)" % (self.sf, arm, S["ref_md5"], S["gain_rule"]))
        a = dict(oh1.ARM0, **S["arm"])
        if a["ashr"] != 0 or a["cap2"] != 1 or a["c"] != 1.0 or a["eta"] != "jvp" or not a["xsep"] or a.get("xfit") != 1:
            stop("arm of %s is not eta=jvp, xsep, xfit 1, ashr 0, cap2 1, c 1" % self.sf)
        self.kR, self.jsub, self.capset = a["kR"], min(a["jsub"], B), a["capset"]
        if self.capset != ("pool" if LOSS == "mse" else "batch"):
            stop("capset %s at loss %s" % (self.capset, LOSS))
        self.S, self.names = S, S["names"]
        self.md5 = bg._md5f(self.sf)
        names = self.names
        self.th = {nm: S["theta"][nm].to(DEV) for nm in names}
        self.p64 = {nm: self.th[nm].double() for nm in names}
        TT = S["tens"]
        self.Qs = {nm: [q.to(DEV) if torch.is_tensor(q) else q for q in TT[nm]["Q"]] for nm in names}
        self.mm = {nm: TT[nm]["m_minus"].to(DEV) for nm in names}
        lam = {nm: TT[nm]["lam"].to(DEV) for nm in names}
        self.pinv = {}
        for nm, shp in zip(names, S["shapes"]):
            tol = max(shp) * torch.finfo(lam[nm].dtype).eps * float(lam[nm].max())
            self.pinv[nm] = torch.where(lam[nm] > tol, 1 / lam[nm].clamp_min(1e-300), torch.zeros_like(lam[nm]))
        self.ghat = {nm: float(TT[nm]["g"]) for nm in names}
        self.sopt = sopt

    def pb(self, X, nm):
        return self.sopt.project_back(X, {"Q": self.Qs[nm]})

    def pj(self, X, nm):
        return self.sopt.project(X, {"Q": self.Qs[nm]})

    def u_of(self, gv, nub):                          # bestgain_grid.py u_of, one back-projection
        mm, pinv = self.mm, self.pinv
        return {nm: self.pb(-(pinv[nm] * (mm[nm] + (gv[nm] if isinstance(gv, dict) else gv) * nub[nm])), nm) for nm in self.names}

    def back(self, v):                                # -G+ v (the fits' a and b, formed separately)
        return {nm: self.pb(-(self.pinv[nm] * v[nm]), nm) for nm in self.names}

    def at(self, s, d):
        return {nm: self.th[nm] + s * d[nm] for nm in self.names}

    def u_check(self, gate):
        TT = self.S["tens"]
        ut = self.u_of(self.ghat, {nm: TT[nm]["nu"].to(DEV) for nm in self.names})
        du = max(float((ut[nm] - TT[nm]["u_taken"].to(DEV)).abs().max()) for nm in self.names)
        du /= max(float(TT[nm]["u_taken"].abs().max()) for nm in self.names)
        tol = U_TOL[self.S["gain_rule"]]
        ok = du <= tol
        print("U CHECK %s (gain rule %s) u(saved g, saved nu) vs u_taken: delta_u %.3g (level %g) %s" % (
            self.tag, self.S["gain_rule"], du, tol, ("yes" if ok else "no") if gate else "(smoke: CPU arithmetic, readout)"),
            flush=True)
        if gate and not ok:
            stop("U CHECK at %s: delta_u %.3g above %g" % (self.tag, du, tol))
        return du


def rho32(st, d, xs, XP, flops):
    """root test at order kR along d, on the design's point set (bestgain_grid.py design()): CE b's xsep rows, MSE pool + xsep"""
    d64 = {nm: d[nm].double() for nm in st.names}
    flops["F"] += oh1.series_flops(st.kR, (xs.shape[0] + (XP[0].shape[0] if st.capset == "pool" else 0)) / B) / oh1.F_FWD
    with torch.no_grad():
        zR, _ = series.taylor(st.p64, d64, xs, st.kR)
        if st.capset == "pool":
            nu2 = oh1._nadd(oh1.pool_norms(st.p64, d64, XP[0], st.kR), rootR.norms(torch.stack(zR)))
            r = rootR.radius_from_norms(nu2)
        else:
            r = rootR.radius(torch.stack(zR))
    if math.isnan(r) or r <= 0:
        stop("rho^_32 not usable at %s (%r)" % (st.tag, r))
    return r


def lin_terms(st, d, xs, ysx):
    """(dz along d on the xsep sequences, x.d) as the design scale's numerator"""
    z_, dz_ = jvp(lambda q_: ys.fwd(q_, xs), (st.th,), (d,))
    N_ = z_.shape[0] * z_.shape[1]
    return z_, dz_, float((oh1.resid0(z_, ysx) * dz_).sum()) / N_


def curv(z_, d1, d2):
    """d1^T H_out d2 / N (MSE: plain; CE: softmax-weighted), the design scale's den for d1 = d2"""
    N_ = z_.shape[0] * z_.shape[1]
    if LOSS == "mse":
        return float((d1 * d2).sum()) / N_
    pr_ = torch.softmax(z_, -1)
    return float(((pr_ * d1 * d2).sum(-1) - (pr_ * d1).sum(-1) * (pr_ * d2).sum(-1)).sum()) / N_


def alpha_on_F(st, a, XF, YF):
    """alpha = gbar_F . G+ m- from per-sequence JVPs along a over F; cos_G from gbar_F"""
    d_s = []
    for c0 in range(0, XF.shape[0], CHUNK_F):
        x, y = XF[c0:c0 + CHUNK_F], YF[c0:c0 + CHUNK_F]
        z_, dz_ = jvp(lambda q_: ys.fwd(q_, x), (st.th,), (a,))
        d_s.append((oh1.resid0(z_, y) * dz_).sum(-1).mean(-1).double().cpu())
    d_s = torch.cat(d_s)
    alpha = -float(d_s.mean())
    se = float(d_s.std(unbiased=True)) / math.sqrt(d_s.numel())
    q = [st.th[nm].detach().requires_grad_(True) for nm in st.names]
    qd = dict(zip(st.names, q))
    gF = None
    for c0 in range(0, XF.shape[0], CHUNK_F):
        x, y = XF[c0:c0 + CHUNK_F], YF[c0:c0 + CHUNK_F]
        g = torch.autograd.grad(ys.loss_fn(ys.fwd(qd, x), y), q)
        w = x.shape[0] / XF.shape[0]
        gF = [w * g_ for g_ in g] if gF is None else [s + w * g_ for s, g_ in zip(gF, g)]
    gp = {nm: st.pj(gF[i].detach(), nm) for i, nm in enumerate(st.names)}
    gg = sum(float((st.pinv[nm].double() * gp[nm].double() ** 2).sum()) for nm in st.names)
    mgm = sum(float((st.pinv[nm].double() * st.mm[nm].double() ** 2).sum()) for nm in st.names)
    agr = sum(float((st.pinv[nm].double() * gp[nm].double() * st.mm[nm].double()).sum()) for nm in st.names)
    cos = alpha / math.sqrt(gg * mgm) if gg > 0 and mgm > 0 else 0.0
    return finite(alpha, "alpha"), finite(se, "SE alpha"), finite(cos, "cos_G"), finite(agr, "alpha from gbar_F")


def scale_check(st, gate, refdir, mine):
    """eta*^ and rho^_32 at g 0, 0.1, 1.0 against the grid json's i.info[g].es / .r32"""
    if refdir is None:
        if gate:
            stop("SCALE CHECK reference folder missing for %s" % st.tag)
        print("SCALE CHECK %s: no grid reference given (smoke)" % st.tag, flush=True)
        return None
    pj_ = os.path.join(refdir, "grid_k%d.json" % st.k)
    if not os.path.exists(pj_):
        if gate:
            stop("SCALE CHECK reference %s missing" % pj_)
        print("SCALE CHECK %s: %s absent (smoke)" % (st.tag, pj_), flush=True)
        return None
    R = json.load(open(pj_))
    if R["md5"] != st.md5:
        if gate:
            stop("SCALE CHECK reference %s was made on state md5 %s, not %s" % (pj_, R["md5"], st.md5))
        print("SCALE CHECK %s: %s was made on another state file (smoke)" % (st.tag, pj_), flush=True)
    rel = lambda x, y: 0.0 if x == y else abs(x - y) / max(abs(y), 1e-300)
    worst = 0.0
    for g in GSCALE:
        ref = R["i"]["info"]["%.6f" % g]
        for b in range(NB):
            es, r = mine[(g, b)]
            e = max(rel(es, ref["es"][b]), rel(r, ref["r32"][b]))
            worst = max(worst, e) if e == e else float("inf")
    ok = worst <= SCALE_TOL
    print("SCALE CHECK %s: eta*^ and rho^_32 at g 0, 0.1, 1.0 vs %s (md5 %s): worst relative difference %s %s" % (
        st.tag, pj_, bg._md5f(pj_), num(worst), ("yes" if ok else "no") if gate else "(smoke: CPU arithmetic, readout)"), flush=True)
    if gate and not ok:
        stop("SCALE CHECK at %s: %s above %g" % (st.tag, num(worst), SCALE_TOL))
    return dict(worst=worst, ref=pj_, argmin=R["i"]["argmin"], J=R["i"]["J"])


def align_state(st, sets, XP, gate, refdir, flops):
    XF, YF, bats = sets
    names, th = st.names, st.th
    du = st.u_check(gate)
    L0 = bg.per_seq_loss(th, XF, YF)
    flops["F"] += NF / B
    a = st.back(st.mm)
    alpha, se, cos, agr = alpha_on_F(st, a, XF, YF)
    flops["F"] += 4 * NF / B + 3 * NF / B
    print("alpha_%s = %.6g (SE %.3g over %d sequences of F) ; cos_G %.4g ; alpha from the F gradient %.6g ; L0 %.6g" % (
        st.tag, alpha, se, NF, cos, agr, float(L0.mean())), flush=True)
    tabs = {n: [] for n in ("free", "same", "family", "g0.1", "g0.5", "g1.0")}
    fits, mine, rows, u01 = [], {}, [], []
    for j, (xb, yb, xs, ysx) in enumerate(bats):
        q = [th[nm].detach().requires_grad_(True) for nm in names]
        qd = dict(zip(names, q))
        gh = []
        for xh, yh in ((xb[:B // 2], yb[:B // 2]), (xb[B // 2:], yb[B // 2:])):
            gh.append(torch.autograd.grad(ys.loss_fn(ys.fwd(qd, xh), yh), q))
        gb_ = [0.5 * (u_ + v_) for u_, v_ in zip(*gh)]
        nub = {nm: st.pj(gb_[i].detach(), nm) - st.mm[nm] for i, nm in enumerate(names)}
        flops["F"] += 3
        b = st.back(nub)
        z_, dza, xa = lin_terms(st, a, xs, ysx)
        _, dzb, xbb = lin_terms(st, b, xs, ysx)
        H = (curv(z_, dza, dza), curv(z_, dza, dzb), curv(z_, dzb, dzb))
        r = (xa, xbb)
        for what, v in zip(("Haa", "Hab", "Hbb", "ra", "rb"), H + r):
            finite(v, "%s at %s b=%d" % (what, st.tag, j))
        fit = signfit.fit_span(H, r)
        fits.append(fit)
        flops["F"] += 6 * st.jsub / B
        row = dict(b=j, H=H, r=r, cond=fit["cond"], c={}, eta={}, cap={}, J={}, r32={})
        done = {}
        for n in ("free", "same", "family"):              # each fitted direction capped as a whole
            c = fit[n]
            row["c"][n] = c
            if c in done:                                 # two fits coincide: not recomputed
                m = done[c]
                row["eta"][n], row["cap"][n], row["r32"][n] = row["eta"][m], row["cap"][m], row["r32"][m]
                tabs[n].append(tabs[m][j])
                row["J"][n] = row["J"][m]
                continue
            done[c] = n
            d = {nm: c[0] * a[nm] + c[1] * b[nm] for nm in names}
            r32 = rho32(st, d, xs, XP, flops)
            eta, capped, _ = bg.design_cap(1.0, r32)
            Lb = (bg.per_seq_loss(st.at(eta, d), XF, YF) - L0).cpu()
            flops["F"] += NF / B
            if not bool(torch.isfinite(Lb).all()):
                stop("non-finite J at %s b=%d %s" % (st.tag, j, n))
            tabs[n].append(Lb)
            row["eta"][n], row["cap"][n], row["r32"][n], row["J"][n] = eta, capped, r32, float(Lb.mean())
        for g in GD:                                      # the design steps: one back-projection each
            u = st.u_of(g, nub)
            z_g, dz_g, a1h = lin_terms(st, u, xs, ysx)
            den = curv(z_g, dz_g, dz_g)
            finite(den, "den"), finite(a1h, "a1")
            es = finite(-a1h / den if den > 0 else 0.0, "eta*^")
            flops["F"] += 3 * st.jsub / B
            r32 = rho32(st, u, xs, XP, flops)
            if g in GSCALE:
                mine[(g, j)] = (es, r32)
            n = "g%.1f" % g
            if g == 0.0:
                continue
            eta, capped, _ = bg.design_cap(es, r32)
            Lb = (bg.per_seq_loss(st.at(eta, u), XF, YF) - L0).cpu()
            flops["F"] += NF / B
            if not bool(torch.isfinite(Lb).all()):
                stop("non-finite J at %s b=%d %s" % (st.tag, j, n))
            tabs[n].append(Lb)
            row["eta"][n], row["cap"][n], row["r32"][n], row["J"][n] = eta, capped, r32, float(Lb.mean())
            if g == 0.1:
                u01.append(dict(u=u, es=es, r32=r32, xs=xs))
        rows.append(row)
        fr = fit["free"]
        print("  %s b=%d c_a %.5g c_b %.5g cond(H) %s%s ; same (%.5g, %.5g) ; family (%.5g, %.5g)" % (
            st.tag, j, fr[0], fr[1], num(fit["cond"]), " (sign of c_a indeterminate)" if fit["cond"] > signfit.COND_MAX else "",
            fit["same"][0], fit["same"][1], fit["family"][0], fit["family"][1]))
        print("    J: " + " ; ".join("%s %.6g eta %.4g%s" % (
            n, row["J"][n], row["eta"][n], " cap-set (at 0.999 rho^_32)" if row["cap"][n] else "") for n in tabs), flush=True)
    sc = scale_check(st, gate, refdir, mine)
    T = {n: torch.stack(v) for n, v in tabs.items()}
    J = {n: float(T[n].mean()) for n in T}
    con = {}
    for key, x, y in (("dJ_free_same", "free", "same"), ("dJ_free_family", "free", "family"), ("dJ_same_family", "same", "family"),
                      ("d01_05", "g0.1", "g0.5"), ("d01_10", "g0.1", "g1.0")):
        c = bg.e12_crossed(T[x] - T[y])
        finite(c["mean"], key), finite(c["se"], key + " SE")
        con[key] = c
    n_opp, n_ind = signfit.ca_count(fits)
    n_neg = sum(1 for f in fits if f["cond"] <= signfit.COND_MAX and f["free"][0] < 0)
    ca_med = statistics.median([f["free"][0] for f in fits])
    rules = signfit.state_rules(alpha, se, n_opp, con["dJ_free_same"]["mean"], con["dJ_free_same"]["se"], J["same"])
    beaten = any(con[k]["mean"] > bg.KSE * con[k]["se"] for k in ("d01_05", "d01_10"))
    print("STATE %s md5 %s ; mean J: %s" % (st.tag, st.md5, " ".join("%s %.6g" % (n, J[n]) for n in T)))
    print("ca_%s = %.6g (median c_a over %d batches) ; c_a < 0 on %d, c_a < 0 opposite to c_b on %d, indeterminate by cond %d" % (
        st.tag, ca_med, NB, n_neg, n_opp, n_ind))
    for key in ("dJ_free_same", "dJ_free_family", "dJ_same_family", "d01_05", "d01_10"):
        print("%s_%s = %.6g (SE %.3g, E12 crossed, batch dof %d)" % (key, st.tag, con[key]["mean"], con[key]["se"], NB - 1))
    if sc is not None and st.arm_label == "a1":
        am = "%.6f" % sc["argmin"]
        print("  grid J(0.1) - J(argmin g=%s) = %.6g [argmin selected on the scored batches and F: biased toward beaten; readout]" % (
            am, sc["J"]["0.100000"] - sc["J"][am]))
    print("RULE %s: alpha %s ; delta_s %.4g ; (a) with delta_s %s, with max(1e-4, delta_s) %s%s ; verdict %s ; 0.1 beaten %s" % (
        st.tag, "resolved" if rules["alpha_resolved"] else "unresolved", rules["delta"], rules["a_primary"], rules["a_floor"],
        " floor-sensitive" if rules["floor_sensitive"] else "", rules["verdict"], "yes" if beaten else "no"), flush=True)
    rec = dict(tag=st.tag, k=st.k, arm=st.arm_label, state_md5=st.md5, u_check=du, alpha=alpha, alpha_se=se, cos_G=cos,
               alpha_grad=agr, L0=float(L0.mean()), J=J, contrasts=con, n_ca_opposite=n_opp, n_ca_neg=n_neg, n_cond=n_ind,
               ca_median=ca_med, beaten=beaten, rows=rows,
               scale_check=None if sc is None else dict(worst=sc["worst"], ref=sc["ref"]))
    rec.update(rules)
    return rec, u01


def line_optimum(st, u01, sets, A, flops):
    """READOUT only.  Real-loss line optimum along u(0.1) on A, both signs, inside 0.999 rho^_32"""
    XF, YF, _ = sets
    XA, YA = A
    L0 = float(bg.per_seq_loss(st.th, XF, YF).mean())
    q4 = [slice(q * XA.shape[0] // 4, (q + 1) * XA.shape[0] // 4) for q in range(4)]
    out = []
    for j, D in enumerate(u01):
        u, es = D["u"], D["es"]
        unb = math.isinf(D["r32"])
        top = bg.RCAP * D["r32"] if not unb else 10.0 * max(abs(es), 1.0)
        pos = [top * 10 ** (-4 * (1 - i / (NGRID - 1))) for i in range(NGRID)]
        grid = [-s for s in reversed(pos)] + pos
        L = torch.stack([bg.per_seq_loss(st.at(s, u), XA, YA).cpu() for s in grid])      # (50, A)
        flops["F"] += len(grid) * XA.shape[0] / B
        if not bool(torch.isfinite(L).all()):
            stop("non-finite loss on A at %s b=%d" % (st.tag, j))
        i = int(torch.argmin(L.mean(1)))
        sA = grid[i]
        sq = [grid[int(torch.argmin(L[:, sl].mean(1)))] for sl in q4]
        capset = i in (0, len(grid) - 1)
        dF = float(bg.per_seq_loss(st.at(sA, u), XF, YF).mean()) - L0
        flops["F"] += XF.shape[0] / B
        sgn = 1.0 if sA > 0 else -1.0
        out.append(dict(b=j, s_A=sA, s_quarters=sq, es=es, r32=D["r32"], top=top, no_finite_edge=unb, cap_set=capset,
                        dL_F=finite(dF, "dL_F"), V=sgn * (es - sA), Vq=[sgn * (es - s) for s in sq],
                        sign_differs=bool((es > 0) != (sA > 0))))
    n = len(out)
    V = sum(r["V"] for r in out) / n
    seb = statistics.stdev([r["V"] for r in out]) / math.sqrt(n)
    ser = statistics.stdev([sum(r["Vq"][q] for r in out) / n for q in range(4)]) / 2.0
    se = math.sqrt(seb ** 2 + ser ** 2)
    anycap = any(r["cap_set"] or r["no_finite_edge"] for r in out)
    if V < -2 * se:
        call = "short"
    elif V > 2 * se:
        call = "past undecidable (s_A cap-set)" if anycap else "past"
    else:
        call = "unresolved"
    print("LINEOPT %s (readout; 25 points per sign): s_A %s ; eta*^ %s ; V = %.6g (SE %.3g = batch %.3g and 4-quarter refit %.3g, "
          "covariance ignored) -> %s ; sign(eta*^) != sign(s_A) on %d of %d ; s_A cap-set on %d ; mean dL_F at s_A %.6g" % (
              st.tag, " ".join("%.4g" % r["s_A"] for r in out), " ".join("%.4g" % r["es"] for r in out), V, se, seb, ser, call,
              sum(r["sign_differs"] for r in out), n, sum(r["cap_set"] for r in out), sum(r["dL_F"] for r in out) / n), flush=True)
    return dict(tag=st.tag, V=V, se=se, call=call, cap_set=anycap, rows=out)


def draw_sets():
    with bg.TF32Off():
        XF, YF = ys.draw(NF, torch.Generator(device=DEV).manual_seed(bg.SEED_F))
        bats = []
        for j in range(NB):
            gj = torch.Generator(device=DEV).manual_seed(bg.SEED_B0 + j)
            xb, yb = ys.draw(B, gj)
            xs, ysx = ys.draw(B, gj)                      # jsub = B at these arms (checked per state)
            bats.append((xb, yb, xs, ysx))
        XA, YA = ys.draw(NA, torch.Generator(device=DEV).manual_seed(SEED_A))
    return (XF, YF, bats), (XA, YA)


def overlaps(st, sets, XA, XP):
    XF, _, bats = sets
    hF, hA = set(oh1.seq_hashes(XF)), set(oh1.seq_hashes(XA))
    hB = [set(oh1.seq_hashes(b[0])) | set(oh1.seq_hashes(b[2])) for b in bats]
    hS = set(st.S["xsep_hashes"])
    hP = set(oh1.seq_hashes(XP[0])) if XP is not None else set()
    ov = dict(F_batches=sum(len(hF & h) for h in hB), F_statexsep=len(hF & hS), F_cappool=len(hF & hP),
              batches_statexsep=sum(len(h & hS) for h in hB), batches_cappool=sum(len(h & hP) for h in hB),
              batches_pairwise=sum(len(hB[i] & hB[j]) for i in range(NB) for j in range(i + 1, NB)), F_dup=NF - len(hF),
              A_F=len(hA & hF), A_batches=sum(len(hA & h) for h in hB), A_statexsep=len(hA & hS), A_cappool=len(hA & hP))
    print("SETS %s: F %d (seed %d), batches %d x (%d + xsep %d) (seeds %d..%d), A %d (seed %d) ; overlaps %s" % (
        st.tag, NF, bg.SEED_F, NB, B, st.jsub, bg.SEED_B0, bg.SEED_B0 + NB - 1, NA, SEED_A, ov), flush=True)
    if any(ov.values()):
        stop("set overlap at %s" % st.tag)
    return ov


def dump(path, rec):
    with open(path + ".tmp", "w") as fh:
        json.dump(rec, fh)
    os.replace(path + ".tmp", path)


def main():
    if len(sys.argv) == 5 and sys.argv[1] == "keycheck":
        return keycheck(sys.argv[2], int(sys.argv[3]), sys.argv[4])
    if len(sys.argv) == 7 and sys.argv[1] == "gridcheck":
        return gridcheck(sys.argv[2], sys.argv[3], [int(x) for x in sys.argv[4].split(",")], sys.argv[5], int(sys.argv[6]))
    if len(sys.argv) not in (4, 5) or sys.argv[1] not in STATES:
        sys.exit(__doc__)
    mode, sdir, odir = sys.argv[1], sys.argv[2], sys.argv[3]
    ref = sys.argv[4] if len(sys.argv) == 5 else None
    if LOSS != ("ce" if mode == "align" else "mse"):
        sys.exit("bgprior_align.py: STOP: mode %s with YLOSS %s" % (mode, LOSS))
    if SMOKE and (DEV != "cpu" or os.environ.get("GATE")):
        sys.exit("bgprior_align.py: STOP: BG_SMOKE=1 is for the CPU smoke only (YDEV=cpu, GATE unset)")
    gate = not SMOKE
    if gate and ref is None:
        sys.exit("bgprior_align.py: STOP: the reference folder argument is needed outside the smoke")
    if os.path.exists(odir) and os.listdir(odir):
        sys.exit("bgprior_align.py: STOP: %s exists and is not empty; never overwritten" % odir)
    os.makedirs(odir, exist_ok=True)
    print("PROVENANCE bgprior_align.py md5 %s ; signfit.py md5 %s ; oh1.py md5 %s ; bestgain_grid.py md5 %s ; mode %s ; "
          "smoke %s (batches %d, F %d, A %d)" % (bg._md5f(os.path.abspath(__file__)), bg._md5f(signfit.__file__),
                                                 bg._md5f(oh1.__file__), bg._md5f(bg.__file__), mode, SMOKE, NB, NF, NA), flush=True)
    XP = None
    if LOSS == "mse":
        pp = os.path.join(sdir, "pools.pt")
        if not os.path.exists(pp):
            stop("no cap pool %s" % pp)
        P = torch.load(pp, map_location=DEV, weights_only=False)
        hp = hashlib.md5("".join(oh1.seq_hashes(P["xp"])).encode()).hexdigest()
        print("POOL cap pool %d seqs (seed %d) hash-list md5 %s (saved %s) ; pools.pt md5 %s" % (
            P["xp"].shape[0], P["seed_pool"], hp, P["hash_pool"], bg._md5f(pp)))
        if hp != P["hash_pool"]:
            stop("the cap pool differs from its saved hash list")
        XP = (P["xp"], P["yp"])
        if SMOKE:
            n_ = int(os.environ.get("BG_POOLN", "32"))
            XP = (XP[0][:n_], XP[1][:n_])
            print("SMOKE cap pool cut to %d sequences" % n_)
    sopt = oh1.SOAP([torch.zeros(1, device=DEV, requires_grad=True)])      # only for SOAP's project / project_back
    if SMOKE and mode == "align_mse_a2" and os.environ.get("BG_SMOKE_K"):      # smoke: the cut replay's save step
        STATES[mode] = [("a2", int(os.environ["BG_SMOKE_K"]))]
    sets, A = draw_sets()
    flops = dict(F=0.0)
    t0 = time.time()
    refa1 = os.path.join(os.environ["SCRATCH"], "hn_logs/bso_BESTGAIN/grid_%s" % LOSS)
    # ---- decision quantities ----
    recs, kept = [], []
    for arm, k in STATES[mode]:
        d = os.path.join(sdir, arm) if mode == "align" else sdir
        st = State(arm, k, d, sopt)
        if st.jsub != B:
            stop("jsub %d != B %d at %s" % (st.jsub, B, st.tag))
        ts = time.time()
        ov = overlaps(st, sets, A[0], XP)
        refdir = refa1 if (mode != "align_mse_a2" and arm == "a1") else ref
        rec, u01 = align_state(st, sets, XP, gate, refdir, flops)
        rec["overlaps"] = ov
        recs.append(rec)
        kept.append((st, u01))
        print("  state %s done in %.0fs" % (st.tag, time.time() - ts), flush=True)
    outcome = None
    if mode != "align_mse_a2":
        outcome = signfit.loss_outcome(recs)
        print("OUTCOME %s over its %d states: %s (the task decision is read over CE and MSE states together)" % (
            LOSS, len(recs), outcome), flush=True)
    dump(os.path.join(odir, "summary.json"), dict(mode=mode, loss=LOSS, smoke=SMOKE, outcome=outcome, states=recs, labels=dict(
        cap="cap-set (at 0.999 rho^_32): an ESTIMATE of the edge of R", fits="[truncation: order 1, R dropped, kernel at theta]",
        seed="seed 5, %d batches per state, preliminary" % NB)))
    # ---- READOUT, after every decision quantity: line optimum along u(0.1) ----
    if mode != "align_mse_a2":
        lo = [line_optimum(st, u01, sets, A, flops) for st, u01 in kept]
        dump(os.path.join(odir, "lineopt.json"), dict(loss=LOSS, smoke=SMOKE, states=lo))
    if mode == "align_mse":
        pc = os.path.join(ref, "lineopt.json") if ref else None
        if pc is None or not os.path.exists(pc):
            if gate:
                stop("no CE lineopt.json (%s)" % pc)
            print("a3b key not formed (smoke: no CE lineopt.json)")
        else:
            ce = json.load(open(pc))["states"]
            n = {(l, c): sum(1 for s in S_ if s["call"] == c) for l, S_ in (("ce", ce), ("mse", lo)) for c in ("short", "past")}
            key = int((n[("ce", "short")] >= 2 and n[("mse", "past")] >= 2) or (n[("mse", "short")] >= 2 and n[("ce", "past")] >= 2))
            print("LINEOPT counts over %d CE and %d MSE states: CE short %d past %d ; MSE short %d past %d" % (
                len(ce), len(lo), n[("ce", "short")], n[("ce", "past")], n[("mse", "short")], n[("mse", "past")]))
            print("a3b_opposite_sides = %d" % key, flush=True)
    print("FLOPS %.3g (%.0f F, approximate count: forwards, jvps and root tests) ; wall %.0fs" % (
        flops["F"] * oh1.F_FWD, flops["F"], time.time() - t0))
    print("labels: seed 5, %d batches per state, preliminary" % NB)
    print("ALIGN OK", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
