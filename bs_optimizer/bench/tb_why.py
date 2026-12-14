#!/usr/bin/env python
"""tb_why.py -- Tb.u1 (contract theory/inbox/Tb.u1.md, md5 7a66ed13181818599b51f2cba8f4d6b9): why tuned Muon's s = 1 step passes the
line optimum of the whole step and of its aux part but not of its Muon part.  MEASURE-ONLY, one step at one state.  Muon is a
reference point, not a bar; no rankings.

One run per loss, states k = 150 and 500 of one saved tb_split.py replay (no replay, no CG here).  tb_split's mask and line_dir and
stepgap's grad_on, Gv, line are imported and used unchanged.  d = theta_{k+1} - theta_k; d_mu, d_a by bso.muon_split.
  1  on A: g_A; G_A d_mu, G_A d_a (stepgap.Gv); H d_mu, H d_a (exact Hessian-vector products of the A loss, double backward);
     a_x = -g.d_x, c_xy = d_x.G d_y, h_xy = d_x.H d_y; per aux tensor t: a_t, d_t.(G d_a)_t, d_t.(G d)_t.
  2  s*_GN = a/c (order 1, Theorem 2.4) and s*_H = a/h for u in {d, d_mu, d_a}.
  3  two-scale direction: (s_mu, s_a) = C^-1 a, u2 = s_mu d_mu + s_a d_a.
  4  real-loss line optimum (tb_split.line_dir) for d, d_mu, d_a, u2: root test on D, line on A over (0, 0.999 rho_hat_32], scored on F.
  5  decreases on F at s = 1 and at each line optimum; paired W = dec(u2) - dec(d at s_line) with its SE over sequences.
  6  one-step multiplier times the call's rate, s_two s_x lr_x(k), beside lr_x(k).
A failed code check is a code fault: nothing is read, INVESTIGATE line, exit 8.
Env: YDEV YLOSS YSEED YOUT (new) YIN (replay dir) YRESMD5; YSTATES ("150,500"), YN YNF YNA.  YN <= 64 is a smoke: not usable, and
the scored keys are printed with a "smoke_" prefix.
Labels: 1 seed (5), 2 states per loss, preliminary; full information on A (oracle slopes, not predictable); one step.
"""
import glob
import json
import math
import os
import signal
import sys
import time

HERE = os.path.dirname(os.path.realpath(__file__))
BENCH = os.environ.get("YBENCH", HERE)                      # staged copy: the bench modules
for _v in ("YOUT", "YDEV", "YIN", "YRESMD5"):
    if _v not in os.environ:
        sys.exit("tb_why.py: %s must be set" % _v)
if len(sys.argv) != 1:
    sys.exit("tb_why.py: takes no arguments")
STATES = [int(v) for v in os.environ.get("YSTATES", "150,500").replace(",", " ").split()]
os.environ["YTB_STATE"] = str(STATES[0])                    # tb_split reads it at import (its main() is not run here)
sys.path.insert(0, BENCH)
import torch  # noqa: E402

import tb_split as tb  # noqa: E402  (mask, line_dir, seq_losses, dot, check_finite; imports a1s1b_red, stepgap, rootR)

A, sg, ys, DEV, F64, log = tb.A, tb.sg, tb.ys, tb.DEV, tb.F64, tb.log
RES = A.RES

CONTRACT = "theory/inbox/Tb.u1.md 7a66ed13181818599b51f2cba8f4d6b9"
LABEL = ("1 seed (5), 2 states per loss, preliminary; full information on A (oracle slopes, not predictable); one step; "
         "no rankings")
FACTOR = 1.25                     # contract: reading rule
W_A, W_B = 0.10, 0.05             # contract: decision thresholds on W / dec(d at s_line)
SYM_TOL, UGU_TOL, FD_TOL, SPLIT_TOL = 1e-10, 1e-8, 1e-4, 1e-6     # contract: code checks
PHI_TOL = 1e-12                   # round-off allowance of the exact inequality [disclosed]
FD_EPS = 1e-4                     # central-difference step along u, in units of u [disclosed]
TB_AGREE = 0.01                   # contract: s_line against Tb's full runs
GRID_RATIO = 10 ** (4 / 24)       # stepgap.line's 25-point log grid
GROUPS = ("mu", "a")


def hvp(p, x, y, v):
    """H v, H the exact Hessian in the weights of the mean loss on (x, y): double backward, chunks of 128"""
    out = {k: torch.zeros_like(t) for k, t in p.items()}
    for xc, yc in sg.chunks(x, y):
        q = {k: t.detach().requires_grad_(True) for k, t in p.items()}
        g = torch.autograd.grad(ys.loss_fn(ys.fwd(q, xc), yc), list(q.values()), create_graph=True)
        s = sum((gi * v[k]).sum() for gi, k in zip(g, q))
        h = torch.autograd.grad(s, list(q.values()))
        for k, hi in zip(q, h):
            out[k] += hi.detach() * (xc.shape[0] / x.shape[0])
    return out


def uGu_chunked(p, x, u):
    """bso.uGu (one JVP, weighted by the loss's output Hessian), chunks of 128"""
    tot = 0.0
    for i in range(0, x.shape[0], 128):
        xc = x[i:i + 128]
        tot += float(sg.bso.uGu(p, xc, u)) * xc.shape[0]
    return tot / x.shape[0]


def within(a, b):
    return a is not None and b is not None and a > 0 and b > 0 and max(a / b, b / a) <= FACTOR


def classify(s_gn, s_h, s_line, cap):
    if s_line is None:
        return "not read (line not run)"
    if cap:
        return "not read (cap-set, E8)"
    if within(s_gn, s_line):
        return "order 1"
    if within(s_h, s_line):
        return "residual curvature"
    return "higher orders"


def fmt(v):
    return "none" if v is None else "%.6g" % v


def mean_se(v):
    n = v.numel()
    return float(v.mean()), float(v.std()) / math.sqrt(n)


def compare_tb(k, S):
    """s_line against Tb's full (non-smoke) runs at the same state, if any exist; reported, never gated"""
    found = []
    pat = os.path.join(os.environ.get("SCRATCH", ""), "hn_logs", "bso_Tb", "*", "s%d" % k, "results.json")
    for f in sorted(glob.glob(pat)):
        try:
            r = json.load(open(f))
        except (OSError, ValueError):
            continue
        st = r.get("settings", {})
        if r.get("mode") != "analysis" or r.get("smoke") or not r.get("complete") or st.get("loss") != ys.LOSS or st.get("state") != k:
            continue
        rec = {"file": f, "md5": A.md5(f), "per_dir": {}}
        for nm, key in (("d", "d"), ("mu", "d_mu"), ("a", "d_a")):
            theirs, mine = r.get("dirs", {}).get(key, {}).get("s_line"), S["lines"][nm].get("s_line")
            if theirs is None or mine is None:
                continue
            rel = abs(mine - theirs) / abs(theirs)
            rec["per_dir"][key] = {"tb": theirs, "here": mine, "rel_diff": rel, "agrees_1pct": rel <= TB_AGREE}
            log("TB S_LINE k=%d %s: Tb %.6g here %.6g rel diff %.3g %s (%s)"
                % (k, key, theirs, mine, rel, "agrees" if rel <= TB_AGREE else "DIFFERS by more than 1%", f))
        found.append(rec)
    if not found:
        log("TB S_LINE k=%d: no full Tb run of this loss found under %s" % (k, pat))
    return found


def state(k, th, th1, mk, ak, sets, lr):
    (xD, yD), (xF, yF), (xA, yA) = sets["D"], sets["F"], sets["A"]
    S = {"k": k, "labels": LABEL}
    RES["states"][str(k)] = S
    A.KEYS = list(th.keys())
    d = A.add(th1, th, -1.0)
    G = {"mu": set(mk), "a": set(ak)}
    dx = {"d": d, "mu": tb.mask(d, G["mu"]), "a": tb.mask(d, G["a"])}
    recon = A.norm(A.add(A.add(dx["mu"], dx["a"]), d, -1.0)) / A.norm(d)
    S["norm_d"] = {u: A.norm(v) for u, v in dx.items()}
    log("STATE k=%d |d| %.6g |d_mu| %.6g |d_a| %.6g" % (k, S["norm_d"]["d"], S["norm_d"]["mu"], S["norm_d"]["a"]))
    # ---------------- (1) slopes and curvatures on A
    g = sg.grad_on(th, xA, yA) if xA.shape[0] <= 128 else sg.big_grad(th, xA, yA)
    Gd = {x: sg.Gv(th, xA, dx[x]) for x in GROUPS}
    Hd = {x: hvp(th, xA, yA, dx[x]) for x in GROUPS}
    a = {x: -tb.dot(g, dx[x]) for x in GROUPS}
    c = {(x, y): tb.dot(dx[x], Gd[y]) for x in GROUPS for y in GROUPS}
    h = {(x, y): tb.dot(dx[x], Hd[y]) for x in GROUPS for y in GROUPS}
    cma = 0.5 * (c["mu", "a"] + c["a", "mu"])
    hma = 0.5 * (h["mu", "a"] + h["a", "mu"])
    au = {"d": a["mu"] + a["a"], "mu": a["mu"], "a": a["a"]}
    cu = {"d": c["mu", "mu"] + 2 * cma + c["a", "a"], "mu": c["mu", "mu"], "a": c["a", "a"]}
    hu = {"d": h["mu", "mu"] + 2 * hma + h["a", "a"], "mu": h["mu", "mu"], "a": h["a", "a"]}
    S.update({"a": au, "c": cu, "h": hu, "c_mua": cma, "h_mua": hma,
              "c_raw": {"%s_%s" % kk: v for kk, v in c.items()}, "h_raw": {"%s_%s" % kk: v for kk, v in h.items()}})
    # ---------------- code checks
    ck = {}

    def check(name, val, tol, ok=None):
        ok = bool(val <= tol) if ok is None else bool(ok)          # a NaN value compares False: a failure
        ck[name] = {"value": val, "tol": tol, "ok": ok}
        log("CHECK k=%d %-28s %.3g (tol %.3g) %s" % (k, name, val, tol, "pass" if ok else "FAIL"))

    check("d_mu+d_a=d (rel)", recon, SPLIT_TOL)
    for nm, m in (("G symmetry (rel)", c), ("H symmetry (rel)", h)):
        check(nm, abs(m["mu", "a"] - m["a", "mu"]) / max(abs(m["mu", "a"]), abs(m["a", "mu"]), 1e-300), SYM_TOL)
    for u in ("d", "mu", "a"):
        q = uGu_chunked(th, xA, dx[u])
        check("uGu by one JVP, %s (rel)" % u, abs(q - cu[u]) / max(abs(cu[u]), 1e-300), UGU_TOL)
    for u in ("d", "mu", "a"):
        fd = -(sg.loss_on(A.add(th, dx[u], FD_EPS), xA, yA) - sg.loss_on(A.add(th, dx[u], -FD_EPS), xA, yA)) / (2 * FD_EPS)
        check("a by central diff, %s (rel)" % u, abs(fd - au[u]) / max(abs(au[u]), 1e-300), FD_TOL)
    det = c["mu", "mu"] * c["a", "a"] - cma * cma
    pd = c["mu", "mu"] > 0 and c["a", "a"] > 0 and det > 0 and cu["d"] > 0
    check("C positive definite (det)", det, 0.0, ok=pd)
    s2 = None
    if pd:
        s2 = {"mu": (c["a", "a"] * a["mu"] - cma * a["a"]) / det, "a": (c["mu", "mu"] * a["a"] - cma * a["mu"]) / det}
        # order-1 quadratic model on A: a.s - s^T C s / 2 (CE: the second-order expansion of the order-1 model at s = 0)
        phi_two = 0.5 * (a["mu"] * s2["mu"] + a["a"] * s2["a"])
        phi_one = 0.5 * au["d"] ** 2 / cu["d"]
        phi_s1 = au["d"] - 0.5 * cu["d"]
        S["phi1_dec_A"] = {"two_scale": phi_two, "along_d_at_s_GN": phi_one, "at_s_1": phi_s1}
        check("Phi1 two >= along d >= s=1", max(phi_one - phi_two, phi_s1 - phi_one) / max(abs(phi_one), 1e-300), PHI_TOL)
    S["checks"] = ck
    if not all(v["ok"] for v in ck.values()):
        return S, [n for n, v in ck.items() if not v["ok"]]
    # ---------------- aux per tensor
    Gda = {t: Gd["a"][t] for t in ak}
    S["aux_per_tensor"] = {}
    for t in ak:
        row = {"a": -float((g[t] * d[t]).sum()), "d_G_da": float((d[t] * Gda[t]).sum()),
               "d_G_d": float((d[t] * (Gd["mu"][t] + Gda[t])).sum())}
        S["aux_per_tensor"][t] = row
        log("AUX k=%d %-6s a %.6g d.(G d_a) %.6g d.(G d) %.6g" % (k, t, row["a"], row["d_G_da"], row["d_G_d"]))
    # ---------------- (2) s*_GN, s*_H ; (3) two-scale direction
    s_gn = {u: au[u] / cu[u] for u in au}
    s_h = {u: (au[u] / hu[u] if hu[u] > 0 else None) for u in au}
    u2 = A.add(A.scale(dx["mu"], s2["mu"]), dx["a"], s2["a"])
    S.update({"s_GN": s_gn, "s_H": s_h, "two_scale": s2})
    A.save_t("u2_k%d" % k, u2)
    A.save_t("d_k%d" % k, d)
    # ---------------- (4) real-loss line optima
    LF = tb.seq_losses(th, xF, yF)
    S["perseq_mean_minus_loss_on_F"] = float(LF.mean()) - sg.loss_on(th, xF, yF)
    U = dict(dx, two=u2)
    S["lines"], lfl = {}, {}
    for nm in ("d", "mu", "a", "two"):
        S["lines"][nm], lfl[nm] = tb.line_dir("%s_k%d" % (nm, k), U[nm], th, xD, xA, yA, xF, yF, LF)
        A.dump()
    # ---------------- (5) decreases on F
    S["dec_F_s1"], S["dec_F_line"] = {}, {}
    seq = {"theta": LF}
    for u in ("d", "mu", "a"):
        lf1 = tb.seq_losses(A.add(th, dx[u]), xF, yF)
        seq["%s_s1" % u] = lf1
        m, se = mean_se(LF - lf1)
        S["dec_F_s1"][u] = {"value": m, "se": se, "inside_estimate": S["lines"][u].get("s1_inside_estimate")}
    for u, lf in lfl.items():
        if lf is not None:
            seq["%s_line" % u] = lf
            m, se = mean_se(LF - lf)
            S["dec_F_line"][u] = {"value": m, "se": se}
    torch.save(seq, os.path.join(A.OUT, "tensors", "F_seq_losses_k%d.pt" % k))
    # ---------------- table and classes
    S["class"] = {}
    for u in ("d", "mu", "a"):
        rec = S["lines"][u]
        S["class"][u] = classify(s_gn[u], s_h[u], rec.get("s_line"), rec.get("cap_set"))
        log("TABLE k=%d u=%-3s a %.6g c %.6g h %.6g s*_GN %s s*_H %s s_line %s cap-set %s class %s | dec_F s=1 %.6e (se %.2g, inside "
            "estimate %s) at s_line %s" % (k, u, au[u], cu[u], hu[u], fmt(s_gn[u]), fmt(s_h[u]), fmt(rec.get("s_line")),
                                           rec.get("cap_set"), S["class"][u], S["dec_F_s1"][u]["value"], S["dec_F_s1"][u]["se"],
                                           S["dec_F_s1"][u]["inside_estimate"], fmt(S["dec_F_line"].get(u, {}).get("value"))))
    log("TABLE k=%d c_mua %.6g h_mua %.6g order-1 interaction of the decreases at s=1 (-c_mua) %.6g ; line grid ratio %.4g "
        "(resolution of s_line)" % (k, cma, hma, -cma, GRID_RATIO))
    two, dl = S["lines"]["two"], S["lines"]["d"]
    why = []
    if lfl["d"] is None or lfl["two"] is None:
        why.append("a line was not run")
    else:
        if dl.get("cap_set"):
            why.append("d cap-set (E8)")
        if two.get("cap_set"):
            why.append("u2 cap-set (E8)")
        W, se = mean_se(lfl["d"] - lfl["two"])                    # dec(u2) - dec(d), paired per sequence
        base = S["dec_F_line"]["d"]["value"]
        S["W"] = {"mean": W, "se": se, "dec_d_at_s_line": base, "ratio": W / base if base > 0 else None}
        if base <= 0:
            why.append("dec(d at s_line) <= 0")
        log("TWO k=%d s_mu %.6g s_a %.6g s_two %.6g dec_F(u2) %.6e dec_F(d) %.6e W %.6e se %.3e W/dec %s"
            % (k, s2["mu"], s2["a"], two["s_line"], S["dec_F_line"]["two"]["value"], base, W, se, fmt(S["W"]["ratio"])))
        # ---------------- (6) one-step multiplier times the call's rate
        S["rate"] = {x: {"lr_call": lr[x], "multiplier_times_lr": two["s_line"] * s2[x] * lr[x]} for x in GROUPS}
        log("RATE k=%d one-step multiplier x call rate: mu %.6g (lr_M %.6g) ; a %.6g (lr_aux %.6g)"
            % (k, S["rate"]["mu"]["multiplier_times_lr"], lr["mu"], S["rate"]["a"]["multiplier_times_lr"], lr["a"]))
    S["unreadable_because"] = why
    S["tb_s_line"] = compare_tb(k, S)
    return S, []


def outcome(per):
    """contract Decision, per loss"""
    bad = {s["k"]: s["unreadable_because"] for s in per if s["unreadable_because"]}
    if bad:
        return "C", "indeterminate: not readable (%s)" % "; ".join("k=%d: %s" % (k, ", ".join(v)) for k, v in bad.items())
    if all(s["W"]["mean"] >= W_A * s["W"]["dec_d_at_s_line"] and s["W"]["mean"] >= 2 * s["W"]["se"] for s in per):
        return "A", "two scales: a per-group scale is a design candidate (1 seed, preliminary)"
    if all(s["W"]["mean"] < W_B * s["W"]["dec_d_at_s_line"] for s in per):
        return "B", "one scale: this reading opens no per-group candidate (1 seed; a fact with caveats, not a closure)"
    return "C", "indeterminate"


def main():
    signal.signal(signal.SIGTERM, A.on_term)
    torch.backends.cuda.matmul.allow_tf32 = False
    T0 = time.time()
    if os.environ["YDEV"] != DEV:
        sys.exit("tb_why.py: YDEV=%s but the device picked is %s" % (os.environ["YDEV"], DEV))
    for k_ in ("dirs", "rays", "s1", "fractions", "runs"):
        RES.pop(k_, None)
    RES.update({"mode": "tb_why", "contract": CONTRACT, "labels": LABEL, "smoke": A.SMOKE, "states": {}})
    RES["imports_start"] = A.imported_md5s()
    for f_, h_ in sorted(RES["imports_start"].items()):
        log("import md5 %s  %s" % (h_, f_))
    NA = int(os.environ.get("YNA", str(A.N)))
    log("Tb.u1 loss %s states %s N=%d NA=%d NF=%d smoke=%s device %s TF32 off float64" % (ys.LOSS, STATES, A.N, NA, A.NF, A.SMOKE, DEV))
    rc = 0
    try:
        rj = os.path.join(A.YIN, "results.json")
        if A.md5(rj) != os.environ["YRESMD5"]:
            sys.exit("ABORT: %s md5 is not YRESMD5" % rj)
        rp = json.load(open(rj))
        st = rp["settings"]
        if rp.get("mode") != "replay" or not rp.get("complete") or not rp.get("usable"):
            sys.exit("ABORT: %s is not a complete, usable tb_split.py replay" % rj)
        if (st["loss"], st["seed"]) != (ys.LOSS, ys.SEED):
            sys.exit("ABORT: replay is loss=%s seed=%s, this process loss=%s seed=%s" % (st["loss"], st["seed"], ys.LOSS, ys.SEED))
        missing = [k for k in STATES if str(k) not in rp.get("captured", {})]
        if missing:
            sys.exit("ABORT: states %s were not captured by the replay" % missing)
        RES["settings"] = {"states": STATES, "loss": ys.LOSS, "seed": ys.SEED, "lr_M": st["lr_M"], "lr_aux": st["lr_aux"],
                           "replay_dir": A.YIN, "replay_md5": os.environ["YRESMD5"], "YN": A.N, "YNA": NA, "YNF": A.NF,
                           "seeds": {"D": tb.SEED_D, "F": tb.SEED_F, "A": tb.SEED_A, "boot": tb.SEED_BOOT}, "tolerances": A.TOL,
                           "factor": FACTOR, "fd_eps": FD_EPS, "line_grid_ratio": GRID_RATIO, "torch": torch.__version__,
                           "device": DEV}
        sets = {nm: ys.draw(n, torch.Generator(device=DEV).manual_seed(sd))
                for nm, sd, n in (("D", tb.SEED_D, A.N), ("F", tb.SEED_F, A.NF), ("A", tb.SEED_A, NA))}
        per = []
        for k in STATES:
            th = A.load_checked("tensors/theta_%d.pt" % k, rp["manifest"])
            th1 = A.load_checked("tensors/theta_%d.pt" % (k + 1), rp["manifest"])
            mk, ak = sg.bso.muon_split(th)
            if [mk, ak] != [rp["names"]["muon_group"], rp["names"]["aux_group"]] or not rp["names"]["values_equal_init_by_name"]:
                sys.exit("ABORT: group mask differs from the replay's optimizer groups")
            cap = rp["captured"][str(k)]
            S, failed = state(k, th, th1, mk, ak, sets, {"mu": cap["lr_M_call"], "a": cap["lr_aux_call"]})
            per.append(S)
            A.dump()
            if failed:
                log("INVESTIGATE: code check failed at k=%d: %s ; a code fault, nothing is read" % (k, ", ".join(failed)))
                return 8
        RES["nonfinite_paths"] = tb.check_finite(RES["states"])
        if RES["nonfinite_paths"]:
            log("INVESTIGATE: non-finite value: %s" % ", ".join(RES["nonfinite_paths"][:8]))
            return 8
        code, text = outcome(per)
        RES["outcome"] = {"code": code, "text": text, "states": STATES}
        log("CODECHECKS all pass at states %s (P1)" % STATES)
        for S in per:
            k = S["k"]
            log("SIGNS k=%d s*_GN(d) %.6g s*_GN(d_a) %.6g s*_GN(d_mu) %.6g c_mua %.6g class d_a: %s"
                % (k, S["s_GN"]["d"], S["s_GN"]["a"], S["s_GN"]["mu"], S["c_mua"], S["class"]["a"]))
        pre = "smoke_" if A.SMOKE else ""
        for S in per:                                             # the scored keys, one per line, last number = the value
            k = S["k"]
            print("%ss1gn_d_k%d = %.6g" % (pre, k, S["s_GN"]["d"]), flush=True)
            print("%ss1gn_a_k%d = %.6g" % (pre, k, S["s_GN"]["a"]), flush=True)
            print("%ss1gn_mu_k%d = %.6g" % (pre, k, S["s_GN"]["mu"]), flush=True)
            if not S["unreadable_because"]:
                print("%sgain2_k%d = %.6g" % (pre, k, S["W"]["ratio"]), flush=True)
            else:
                log("GAIN not read at k=%d: %s" % (k, ", ".join(S["unreadable_because"])))
        log("OUTCOME %s %s: %s%s" % (ys.LOSS, code, text, " [SMOKE: not usable]" if A.SMOKE else
                                      ("" if len(per) == 2 else " [fewer than 2 states: not the contract's reading]")))
        per_row = lambda K_: (1 + 2 * K_) * tb.FT * (1 - tb.ATT) + (K_ + 1) * (K_ + 2) / 2 * tb.FT * tb.ATT
        fl = (A.N_EVAL[0] * per_row(A.K32) * A.N + len(STATES) * (3 + 4 * 3 + 2 * 6) * tb.FT * NA + tb.OPS["line_points"] * tb.FT * NA
              + tb.OPS["F_evals"] * tb.FT * A.NF)
        RES["cost"] = {"flops_estimate": fl, "root_tests": A.N_EVAL[0], "seconds": time.time() - T0,
                       "convention": "matrix products only; root test series_flops(32) per row of D; per state on A: g 3F, two G and "
                                     "two H products (G 3F, H counted 6F), line points and F scoring F per row; checks not counted"}
        log("COST %.3g flops (estimate), %d root tests, %.0f s" % (fl, A.N_EVAL[0], time.time() - T0))
        RES["complete"] = True
    finally:
        RES["imports_end"] = A.imported_md5s()
        if RES["imports_end"] != RES["imports_start"]:
            RES["flags"].append("IMPORTS CHANGED during the run")
            rc = 7
        A.dump()
        log("DONE %.0fs complete=%s flags=%s" % (time.time() - T0, RES["complete"], RES["flags"] or "none"))
    if rc == 0:
        log("TBU1 PY OK")
    return rc


if __name__ == "__main__":
    sys.exit(main())
