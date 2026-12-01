#!/usr/bin/env python
"""a1s1b_red.py -- A1 stage 1b, reduced (contract active/inbox/2026-11-29_1900_main_A1-stage1b-reduced-contract-v3.md;
charter §2 R-H2a, owner 2026-11-29: R by the simplest method that meets the decision's precision).  MEASURE-ONLY.

Region S = {d : rho_hat_32(d) > 1}: rho_hat from the real root test (bench/rootR.py radius_from_norms, as a1s1a.py) on the
per-order norms of the output Taylor coefficients along d (series.taylor, orders 0..32, on D); rho_hat_24 from the prefix is
reported.  An ESTIMATE of R, error 2-9% (24/32 gap and the 1a validation), against the ~10% the decision needs.  m = 1/rho_32.
Solve: L-BFGS on L_D (as a1s1a.py: torch LBFGS, strong Wolfe, history 20), one iteration at a time; an iterate with m >= 1 is
rescaled by s = 1/(m (1 + 1e-3)).  The root test is homogeneous only approximately (rho_hat(s d) = rho_hat(d)/s up to its
FLOOR and fit), so rho_hat is re-checked after every rescale (up to 3 rescales).  The L-BFGS pair uses the actual
displacement.  Starts: 1a's start_{zero,d_soap,lbmin,pcg2}, rescaled into S the same way.
End checks: interior (m < 0.97, see TOL) -> |grad L_D| / its start value; edge -> a LINE check only (the loss gradient against the
direction d: does L still fall outward along d?), no gradient of the region; the tangential gradient is reported, not tested.
Name: NAME below.  Never "d*".  Every number: 1 seed (5), 1 state, preliminary.
Smoke (YN <= 64, 5 iterations): prints the projection of the full run (time, flops).  Smoke outputs go to no inbox.
Env: YOUT YIN YRESMD5 (required); YN YNF YITERS YTMAX YEVALMAX.
"""
import hashlib
import json
import math
import os
import signal
import sys
import time

import numpy as np
import torch

HERE = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, HERE)
for _v in ("YOUT", "YIN", "YRESMD5"):
    if _v not in os.environ:
        sys.exit("a1s1b_red.py: %s must be set" % _v)
import yardstick_seq as ys  # noqa: E402
import series  # noqa: E402
import stepgap as sg  # noqa: E402
import rootR  # noqa: E402

E, DEV, T = ys.E, ys.DEV, ys.T
F64 = torch.float64
OUT, YIN = os.environ["YOUT"], os.environ["YIN"]
N = int(E("YN", "1024"))
SMOKE = N <= 64
NF = int(E("YNF", "128" if SMOKE else "2048"))
ITERS = int(E("YITERS", "5" if SMOKE else "200"))
TMAX = float(E("YTMAX", "6600"))                    # soft deadline (s): stop iterating, still run the end checks; wrapper: timeout 2h
K32, K24 = 32, 24
# interior_m 0.97: a rescale aimed at m = 0.999 lands at m = 0.98-0.997 (the root test's homogeneity is approximate; first
# smoke), so points within the test's own error of the edge count as on the edge
TOL = {"rescale_margin": 1e-3, "max_rescales": 3, "interior_m": 0.97, "grad_pass": 1e-4, "grad_fail": 1e-2,
       "line_tol": 1e-3, "tangential_max": 1e-2, "starts_agree": 0.10, "stall_nats_per_10": 1e-7, "max_reverts": 3,
       "eval_max_s": float(E("YEVALMAX", "60")), "root_test_error": "2-9% (24/32 gap; 1a validation)"}
SEED_D, SEED_F = 31001, 31002
STARTS = ("zero", "d_soap", "lbmin", "pcg2")
NAME = ("lowest found in {rho_hat_32 > 1} (root-test estimate of R at order 32, order 24 reported, error 2-9%; "
        "stand-in for the best step; 1 seed, 1 state, preliminary)")
LABEL = "1 seed, 1 state, preliminary"
EDGE_LABEL = "on the edge of {rho_hat_32 > 1} (root-test estimate of R, error 2-9%)"
TAGS = ["%s%d" % (n_, b_) for b_ in range(ys.NB) for n_ in ("LNa", "smx", "LNm", "tanh")] + ["LNf"]
T0 = time.time()
os.makedirs(os.path.join(OUT, "tensors"), exist_ok=True)
RES = {"labels": LABEL, "smoke": SMOKE, "complete": False, "settings": {}, "flags": [], "timing": {}, "runs": {}}
CNT = {"fb_rows": 0, "f_rows": 0, "taylor_rows": 0, "extra_fwd": 0}   # extra_fwd: forward-equivalent rows of a caller objective (stage 2)
KEYS = None


class EvalTimeout(RuntimeError):
    pass


def log(*a):
    print("[%7.1fs]" % (time.time() - T0), *a, flush=True)


def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def imported_md5s():
    out = {}
    for m in list(sys.modules.values()):
        f = getattr(m, "__file__", None)
        if f and os.path.isabs(f) and os.path.isfile(f) and os.path.realpath(f).startswith(HERE + os.sep):
            out[os.path.realpath(f)] = md5(os.path.realpath(f))
    return out


def load_checked(rel, manifest):
    p = os.path.join(YIN, rel)
    if manifest.get(rel) != md5(p):
        raise SystemExit("ABORT: %s md5 %s does not match its manifest %s" % (p, md5(p), manifest.get(rel)))
    return {k: v.to(DEV).to(F64) for k, v in torch.load(p).items()}


def save_t(name, t):
    torch.save({k: v.detach().cpu() for k, v in t.items()}, os.path.join(OUT, "tensors", name + ".pt"))
    return name


def add(a, b, s=1.0):
    return {k: a[k] + s * b[k] for k in a}


def scale(a, s):
    return {k: s * v for k, v in a.items()}


def flat(dct):
    return torch.cat([dct[k].reshape(-1) for k in KEYS])


def norm(a):
    return float(flat(a).norm())


# ---------------------------------------------------------------- flops (analytic, matrix products, as bso.F_TOK)
def flops():
    ft = sg.bso.F_TOK * T
    return (3 * ft * CNT["fb_rows"] + ft * CNT["f_rows"] + (K32 + 1) * (K32 + 2) / 2 * ft * CNT["taylor_rows"]
            + ft * CNT["extra_fwd"])


def loss_on(p, x, y):
    CNT["f_rows"] += x.shape[0]
    return sg.loss_on(p, x, y)


def grad_on(p, x, y):
    CNT["fb_rows"] += x.shape[0]
    return sg.big_grad(p, x, y)


def obj_on(th, d, x, y, phi=None):
    """the objective at theta + d on (x, y): L (phi None) or phi, mean over rows, chunks of 128, no gradient"""
    if phi is None:
        return loss_on(add(th, d), x, y)
    tot = 0.0
    with torch.no_grad():
        for i in range(0, x.shape[0], 128):
            tot += float(phi(th, d, x[i:i + 128], y[i:i + 128])) * x[i:i + 128].shape[0]
    return tot / x.shape[0]


def obj_grad(th, d, x, y, phi=None):
    """gradient of the objective in d (= in the weights), chunks of 128"""
    if phi is None:
        return grad_on(add(th, d), x, y)
    dq = {k: v.detach().clone().requires_grad_(True) for k, v in d.items()}
    for i in range(0, x.shape[0], 128):
        (phi(th, dq, x[i:i + 128], y[i:i + 128]) * (x[i:i + 128].shape[0] / x.shape[0])).backward()
    return {k: dq[k].grad.detach() for k in KEYS}


# ---------------------------------------------------------------- the root test (a1s1a.py series_norms / root_test)
N_EVAL = [0]
# rho_fix (code-auditor proposal active/inbox/2026-11-30_1614_code-auditor-cam_rho_of-overflow-NaN.md): a non-finite root test is
# kept apart from a genuine infinite radius.  m = NaN and nonfinite = True mean "unclassified": never "inside", never compared.
UNCLASSIFIED = "unclassified (root test non-finite)"


def m_of(rho):
    """m = 1/rho_hat: 0.0 for a genuine infinite radius (every envelope entry below rootR.ENV_ZERO), NaN (unclassified) when
    rho_hat is NaN or not positive.  Callers test math.isnan(m) (or the record's "nonfinite") before any comparison of m."""
    if math.isnan(rho) or rho <= 0:
        return float("nan")
    return 0.0 if rho == float("inf") else 1.0 / rho


def ssq_safe(z):
    """2-norm of z in float64 without overflowing the square: max|z| * sqrt(sum((z / max|z|)^2)) (LAPACK dnrm2's scaling).
    Equals sqrt(sum z^2) to rounding wherever that is finite; finite wherever every entry of z is finite."""
    z = z.to(F64)
    a = z.abs().max()
    if not bool(torch.isfinite(a)) or float(a) == 0.0:
        return z.pow(2).sum().sqrt()                   # zero coefficient (exactly 0) or a non-finite entry (propagates)
    return a * (z / a).pow(2).sum().sqrt()


def rho_of(th, d, x, ctx=""):
    """rho_hat at orders 32 and 24 (prefix) on the set x, chunks of 256, float64; m = 1/rho_32.
    VARIANT B (rho_fix alternative to the proposal's normalisation): the estimator is the installed one, evaluated along d itself;
    only the per-order norms are accumulated without forming n_k^2 (ssq_safe per chunk, then the chunk norms combined with the same
    scaling), so n_32^2 = inf at |d| ~ 1e6 (p7r5_item2) no longer arises.  Overflow returns only when a coefficient ENTRY exceeds
    1.8e308.  "nonfinite": the order-32 estimate is NaN or not positive (m NaN; UNCLASSIFIED)."""
    N_EVAL[0] += 1
    t = time.time()
    nd = float(torch.linalg.vector_norm(torch.cat([v.reshape(-1).to(F64) for v in d.values()])))    # |d|, reported only
    chunks = []
    per = None
    with torch.no_grad():
        for i in range(0, x.shape[0], 256):
            zs, _ = series.taylor(th, d, x[i:i + 256], K32)
            chunks.append(torch.stack([ssq_safe(z) for z in zs]))
            rr = series.LAST["rates"]
            per = rr if per is None else [max(a_, b_) for a_, b_ in zip(per, rr)]
            CNT["taylor_rows"] += x[i:i + 256].shape[0]
            if time.time() - t > TOL["eval_max_s"]:
                raise EvalTimeout("root test %d (%s) exceeded its time limit of %.0f s (YEVALMAX); the run stops here"
                                  % (N_EVAL[0], ctx, TOL["eval_max_s"]))
    nk = torch.stack([ssq_safe(c) for c in torch.stack(chunks).T])      # per order: the chunk norms combined, overflow-safe
    r32, r24 = rootR.radius_from_norms(nk), rootR.radius_from_norms(nk[:K24 + 1])
    top = sorted(zip(per, TAGS), reverse=True)[:3] if per else []
    m = m_of(r32)
    out = {"rho32": r32, "rho24": r24, "m": m, "nonfinite": math.isnan(m), "norm_d": nd,
           "gap_32_24": (r32 / r24 - 1) if (math.isfinite(r32) and math.isfinite(r24) and r24 > 0) else None,
           "top_sources (linearised estimate)": [[t_, v_] for v_, t_ in top], "seconds": time.time() - t}
    if out["nonfinite"]:
        out["class"] = UNCLASSIFIED
    if SMOKE or N_EVAL[0] <= 3 or out["seconds"] > 10 or out["nonfinite"]:
        log("  root test %d (%s): rho32 %.6g rho24 %.6g m %.6g |d| %.4g%s [%.2fs]" % (
            N_EVAL[0], ctx, r32, r24, m, nd, (" " + UNCLASSIFIED) if out["nonfinite"] else "", out["seconds"]))
    return out


def into_S(th, d, xD, r, ctx):
    """rescale until rho_32 > 1 by approximate homogeneity, re-checking rho after each rescale; an unclassified record (non-finite
    root test) is returned as it is, never rescaled and never taken as inside: the caller checks r["nonfinite"]"""
    n = 0
    while (not r["nonfinite"]) and r["m"] >= 1 and n < TOL["max_rescales"]:
        s = 1.0 / (r["m"] * (1 + TOL["rescale_margin"]))
        d = scale(d, s)
        n += 1
        r2 = rho_of(th, d, xD, "%s rescale %d" % (ctx, n))
        r2["homogeneity_check"] = {"predicted_m": r["m"] * s, "measured_m": r2["m"]}
        r = r2
    return d, r, n


def verdict(v, lo, hi):
    return "pass" if v <= lo else ("fail" if v >= hi else "inconclusive")


# ---------------------------------------------------------------- the solve from one start
def solve(name, th, d0, xD, yD, xF, yF, LD0, LF0, g0, deadline, phi=None):
    """phi: optional objective phi(th, d, x, y) -> mean loss tensor on the chunk (stage 2: Phi_n); default the real L_D"""
    t_start, f_start = time.time(), flops()
    run = {"labels": LABEL, "iters": 0, "reverts": 0, "rescales": 0, "history": [], "best_L_D": [], "t_eval": [], "n_fb": 0}
    RES["runs"][name] = run
    r = rho_of(th, d0, xD, "start %s" % name)
    run["start"] = {"rho": dict(r), "L_D": obj_on(th, d0, xD, yD, phi)}
    d0, r, ns = into_S(th, d0, xD, r, "start %s" % name)
    run["start"].update({"rescales": ns, "rho_after": r, "L_D_after": obj_on(th, d0, xD, yD, phi)})
    if r["nonfinite"]:
        RES["flags"].append("start %s: root test non-finite after %d rescales: %s" % (name, ns, UNCLASSIFIED))
    elif r["m"] >= 1:
        RES["flags"].append("start %s: still m >= 1 after %d rescales" % (name, ns))
    gs = norm(obj_grad(th, d0, xD, yD, phi))
    run["start"]["grad_norm_D"] = gs
    log("start %-6s m %.6g -> %.6g after %d rescales, L_D %.6f" % (name, run["start"]["rho"]["m"], r["m"], ns, run["start"]["L_D_after"]))
    q = {k: (th[k] + d0[k]).clone().requires_grad_(True) for k in KEYS}
    params = [q[k] for k in KEYS]

    def new_opt():
        return torch.optim.LBFGS(params, lr=1, max_iter=1, max_eval=25, history_size=20, line_search_fn="strong_wolfe",
                                 tolerance_grad=0, tolerance_change=0)

    def closure():
        opt.zero_grad()
        tot = 0.0
        for i in range(0, xD.shape[0], 128):
            xc, yc = xD[i:i + 128], yD[i:i + 128]
            l_ = (ys.loss_fn(ys.fwd(q, xc), yc) if phi is None else phi(th, {k: q[k] - th[k] for k in KEYS}, xc, yc)) * (xc.shape[0] / xD.shape[0])
            l_.backward()
            tot += float(l_)
        CNT["fb_rows"] += xD.shape[0]
        run["n_fb"] += 1
        return torch.tensor(tot, dtype=F64)

    def cur_d():
        return {k: q[k].detach() - th[k] for k in KEYS}

    opt = new_opt()
    L_prev = run["start"]["L_D_after"]
    best = {"L_D": L_prev, "d": {k: v.clone() for k, v in d0.items()}, "rho": r, "iter": 0}
    run["end_reason"] = "iteration cap %d reached" % ITERS
    bad = 0
    for it in range(1, ITERS + 1):
        if time.time() > deadline:
            run["end_reason"] = "soft deadline YTMAX reached at iteration %d" % it
            break
        x_old = flat(cur_d()).clone()
        opt.step(closure)
        d = cur_d()
        moved = bool((flat(d) - x_old).abs().max() > 0)
        te = time.time()
        r = rho_of(th, d, xD, "%s it %d" % (name, it))
        proj = False
        if (not r["nonfinite"]) and r["m"] >= 1:
            d, r, ns = into_S(th, d, xD, r, "%s it %d" % (name, it))
            with torch.no_grad():
                for k in KEYS:
                    q[k].copy_(th[k] + d[k])
            proj = True
            st = opt.state[opt._params[0]]
            st["d"], st["t"] = flat(d) - x_old, 1.0          # the next secant pair uses the actual displacement
            run["rescales"] += ns
        run["t_eval"].append(time.time() - te)
        inside = (not r["nonfinite"]) and r["m"] < 1        # unclassified (non-finite root test): never inside, not accepted
        if r["nonfinite"]:
            run["unclassified_iters"] = run.get("unclassified_iters", 0) + 1
        LD = obj_on(th, d, xD, yD, phi) if inside else float("inf")    # still outside after the rescales: not accepted
        run["iters"] = it
        run["history"].append([it, LD, r["m"], proj, run["t_eval"][-1]])   # iteration, L_D, m, rescaled, seconds of the root tests
        if LD < best["L_D"]:
            best = {"L_D": LD, "d": {k: v.clone() for k, v in d.items()}, "rho": r, "iter": it}
            bad = 0
        if (not moved) or LD > L_prev:                       # no descent direction, or the rescale raised L_D: revert, new history
            bad += 1
            run["reverts"] += 1
            with torch.no_grad():
                for k in KEYS:
                    q[k].copy_(th[k] + best["d"][k])
            LD = best["L_D"]
            opt = new_opt()
            if bad >= TOL["max_reverts"]:
                run["end_reason"] = "%d reverts in a row at iteration %d (stalled)" % (bad, it)
                break
        L_prev = LD
        run["best_L_D"].append(best["L_D"])
        if it > 10 and run["best_L_D"][-11] - best["L_D"] < TOL["stall_nats_per_10"]:
            run["end_reason"] = "decrease below %g nats over 10 iterations at iteration %d" % (TOL["stall_nats_per_10"], it)
            break
        if it % 10 == 0 or SMOKE:
            log("run %-6s it %3d L_D %.6f m %.6f rescales %d reverts %d" % (name, it, best["L_D"], best["rho"]["m"], run["rescales"], run["reverts"]))
        if (it % 10 == 0 and not best["rho"]["nonfinite"] and best["rho"]["m"] < TOL["interior_m"]
                and norm(obj_grad(th, best["d"], xD, yD, phi)) / gs <= TOL["grad_pass"]):
            run["end_reason"] = "interior gradient test met at iteration %d" % it
            break
        if it % 20 == 0:
            save_t("best_%s" % name, best["d"])
            dump()
    run["t_solve_s"] = time.time() - t_start
    run["end"] = end_checks(name, th, best["d"], xD, yD, xF, yF, LD0, LF0, g0, gs, phi)
    run["end"]["best_iter"] = best["iter"]
    run["t_eval_mean"] = float(np.mean(run["t_eval"])) if run["t_eval"] else None
    run["seconds"] = time.time() - t_start
    run["flops"] = flops() - f_start
    e = run["end"]
    log("run %-6s END %s: L_D %.6f L_F %.6f m %.6f (rho24 %.4g) edge %s check %s in_S %s [%.0fs, %.3g flops]" % (
        name, run["end_reason"], e["L_D"], e["L_F"], e["m"], e["rho"]["rho24"], e["edge"], e["check"]["verdict"], e["in_S"],
        run["seconds"], run["flops"]))
    return run


def end_checks(name, th, d, xD, yD, xF, yF, LD0, LF0, g0, gs, phi=None):
    save_t("end_%s" % name, d)
    r = rho_of(th, d, xD, "end %s" % name)
    p = add(th, d)
    gL = obj_grad(th, d, xD, yD, phi)
    gf = flat(gL)
    m = r["m"]
    unc = r["nonfinite"]                                       # unclassified: in_S and edge None, never "inside"
    rec = {"labels": LABEL, "file": "end_%s" % name, "rho": r, "m": m, "in_S": None if unc else bool(m < 1),
           "L_D": loss_on(p, xD, yD), "L_F": loss_on(p, xF, yF), "grad_rel_start": float(gf.norm()) / gs,
           "grad_rel_theta": float(gf.norm()) / g0, "edge": None if unc else bool(m >= TOL["interior_m"]),
           "attaining (linearised estimate)": (r["top_sources (linearised estimate)"] or [[None]])[0][0],
           "run_off": {"head": float(d["head"].norm()), "hb": float(d["hb"].norm()), "all": norm(d)}}
    rec["obj_D"] = rec["L_D"] if phi is None else obj_on(th, d, xD, yD, phi)
    rec["dec_D"], rec["dec_F"] = LD0 - rec["L_D"], LF0 - rec["L_F"]
    rec["edge_label"] = EDGE_LABEL if rec["edge"] else None
    if unc:
        rec["class"] = UNCLASSIFIED
        rec["check"] = {"type": "none: the root test at the end point is non-finite", "value": None, "verdict": UNCLASSIFIED}
        RES["flags"].append("end %s: %s (in_S and edge not set)" % (name, UNCLASSIFIED))
    elif not rec["edge"]:
        v = rec["grad_rel_start"]
        rec["check"] = {"type": "interior: |grad L_D| / its start value", "value": v,
                        "verdict": verdict(v, TOL["grad_pass"], TOL["grad_fail"])}
    else:
        dfl = flat(d)
        dn = float(dfl.norm())
        gd = float(gf.dot(dfl)) / dn                           # dL/ds along the unit direction
        cosv = gd / max(float(gf.norm()), 1e-300)
        tang = float((gf - (gd / dn) * dfl).norm()) / max(float(gf.norm()), 1e-300)
        Ls = {str(s_): obj_on(th, scale(d, s_), xD, yD, phi) for s_ in (0.98, 0.99)}
        tang_abs = float((gf - (gd / dn) * dfl).norm()) / g0
        v = "pass" if cosv <= -TOL["line_tol"] else ("fail" if cosv >= TOL["line_tol"] else "inconclusive")
        rec["check"] = {"type": "edge: line check only (grad L_D against the direction d; the edge binds on the line if L "
                                "still falls outward); the region's gradient is not used", "value": cosv,
                        "cos(grad L_D, d)": cosv, "dL/ds per unit |d|": gd, "tangential |grad| / |grad| (reported, not tested)": tang,
                        "tangential |grad| / |grad L_D(theta)|": tang_abs, "objective at s d": Ls, "verdict": v,
                        "converged_along_edge": bool(tang_abs <= TOL["tangential_max"])}
        if tang_abs > TOL["tangential_max"]:
            rec["edge_label"] = EDGE_LABEL + "; not converged along the edge (tangential |grad| / |grad L_D(theta)| %.3g > %g)" % (
                tang_abs, TOL["tangential_max"])
    return rec


# ---------------------------------------------------------------- results
def dump():
    RES["timing"]["total_s"] = time.time() - T0
    RES["flops_total"] = flops()
    RES["manifest"] = {os.path.join("tensors", f_): md5(os.path.join(OUT, "tensors", f_))
                       for f_ in sorted(os.listdir(os.path.join(OUT, "tensors")))}
    with open(os.path.join(OUT, "results.json.tmp"), "w") as f:
        json.dump(RES, f, indent=1, default=str)
    os.replace(os.path.join(OUT, "results.json.tmp"), os.path.join(OUT, "results.json"))


def summary():
    ends = {nm: r["end"] for nm, r in RES["runs"].items() if "end" in r}
    valid = {nm: e for nm, e in ends.items() if e["in_S"]}
    out = {"name": NAME, "starts_run": list(ends), "starts_in_S": list(valid)}
    s = RES["soap"]
    out["soap_dec_D"], out["soap_dec_F"] = s["dec_D"], s["dec_F"]
    if valid:
        low = min(valid, key=lambda nm: valid[nm]["L_D"])
        e = valid[low]
        decs = [v["dec_D"] for v in valid.values()]
        spread = (max(decs) - min(decs)) / abs(e["dec_D"]) if e["dec_D"] != 0 else float("inf")
        out.update({"lowest_start": low, "L_D": e["L_D"], "L_F": e["L_F"], "dec_D": e["dec_D"], "dec_F": e["dec_F"],
                    "m": e["m"], "rho24": e["rho"]["rho24"], "edge": e["edge"], "edge_label": e["edge_label"],
                    "attaining (linearised estimate)": e["attaining (linearised estimate)"], "check": e["check"]["verdict"],
                    "dec_D_spread_rel": spread,
                    "soap_dec_F_over_lowest_dec_F": (s["dec_F"] / e["dec_F"]) if e["dec_F"] != 0 else None})
        ok = (len(valid) == len(STARTS) and spread <= TOL["starts_agree"] and e["check"]["verdict"] in ("pass", "fail"))
        out["verdict"] = ("STOP CONDITION MET: starts agree to %.1f%% on D, optimality check %s" % (100 * spread, e["check"]["verdict"])
                          if ok else "INCONCLUSIVE: to the owner with the numbers (starts in S %d/%d, spread %.3g, check %s)"
                          % (len(valid), len(STARTS), spread, e["check"]["verdict"]))
    else:
        out["verdict"] = "INCONCLUSIVE: no end point in {rho_hat_32 > 1}"
    RES["result"] = out
    log("RESULT %s" % json.dumps(out, default=str))


def projection(th, dS):
    """per-operation counts of the smoke x 256-row chunk timings at the full size (root tests and losses run in chunks, so
    small-N times do not scale linearly with rows); iterations x 200/ITERS (worst case, no early stop)"""
    g = torch.Generator(device=DEV).manual_seed(31009)
    xT, yT = ys.draw(256, g)
    sync = torch.cuda.synchronize if DEV == "cuda" else (lambda: None)
    c0 = dict(CNT)
    t = time.time(); rho_of(th, dS, xT, "timing chunk"); sync(); t_rt = (time.time() - t) * 4          # D = 4 chunks of 256
    t = time.time(); grad_on(th, xT, yT); sync(); t_fb = (time.time() - t) * 4
    t = time.time(); loss_on(th, xT, yT); sync(); t_f = (time.time() - t) * 4
    CNT.update(c0)
    rt = sum(len(r["t_eval"]) + r["rescales"] for r in RES["runs"].values())       # root tests inside the iterations
    fb = sum(r["n_fb"] for r in RES["runs"].values())                               # L-BFGS closures inside the iterations
    it = sum(len(r["history"]) for r in RES["runs"].values()) or 1
    fI = (200.0 * len(STARTS)) / it
    t_iter = fI * (rt * t_rt + fb * t_fb + 2 * it * t_f)
    t_fix = len(STARTS) * (3 * t_rt + 2 * t_fb + 4 * t_f) + (2 * t_rt + 6 * t_f) + 30                # starts, end checks, setup
    t_all = t_iter + t_fix
    fl_rt = (K32 + 1) * (K32 + 2) / 2 * sg.bso.F_TOK * T * 1024
    fl = fI * (rt * fl_rt + fb * 3 * sg.bso.F_TOK * T * 1024) + len(STARTS) * 5 * fl_rt
    RES["projection"] = {"full_run_s": t_all, "full_run_flops": fl, "root_test_1024_s": t_rt, "grad_1024_s": t_fb,
                         "loss_1024_s": t_f, "smoke_counts": {"root_tests": rt, "closures": fb, "iterations": it},
                         "basis": "smoke counts per iteration x 200 iterations x 4 starts (worst case) x 256-row chunk timings x 4"}
    log("PROJECTION full run: %.0f s (%.2f h), %.3g flops [root test on 1024 %.2fs, grad %.2fs; %.2f root tests and %.1f "
        "closures per iteration] -> GATE (<= 7200 s): %s" % (t_all, t_all / 3600, fl, t_rt, t_fb, rt / it, fb / it,
                                                              "OK" if t_all <= 7200 else "EXCEEDS: the run must not start; to the owner"))


def on_term(*a):
    raise SystemExit(124)              # timeout: the finally block writes the partial results


def main():
    global KEYS
    torch.backends.cuda.matmul.allow_tf32 = False
    signal.signal(signal.SIGTERM, on_term)
    RES["settings"] = {"YN": N, "YNF": NF, "YITERS": ITERS, "YTMAX": TMAX, "orders": [K24, K32], "tolerances": TOL,
                       "seeds": {"D": SEED_D, "F": SEED_F}, "starts": list(STARTS), "dtype": "float64", "torch": torch.__version__,
                       "rootR": {"WIN": rootR.WIN, "ENV_ZERO": rootR.ENV_ZERO, "FLOOR": rootR.FLOOR},
                       "flops": "analytic, matrix products (bso.F_TOK): fwd 1, fwd+bwd 3 per token; series.taylor at order 32 "
                                "counted as (K+1)(K+2)/2 = 561 forwards per token (Cauchy products; an upper estimate)"}
    log("A1s1b reduced (root test): N=%d NF=%d ITERS=%d TMAX=%.0f smoke=%s tol=%s" % (N, NF, ITERS, TMAX, SMOKE, TOL))
    RES["imports_start"] = imported_md5s()
    for f_, h_ in sorted(RES["imports_start"].items()):
        log("import md5 %s  %s" % (h_, f_))
    log("device %s%s" % (DEV, (" (%s)" % torch.cuda.get_device_name(0)) if DEV == "cuda" else ""))
    try:                                                      # everything below writes results.json on any exit (timeout included)
        rj = os.path.join(YIN, "results.json")
        if md5(rj) != os.environ["YRESMD5"]:
            sys.exit("ABORT: 1a results.json md5 %s is not YRESMD5" % md5(rj))
        man1 = json.load(open(rj))["manifest"]
        th = load_checked("tensors/theta_150.pt", man1)
        KEYS = list(th.keys())
        dS = load_checked("tensors/d_soap.pt", man1)
        starts = {nm: load_checked("tensors/start_%s.pt" % nm, man1) for nm in STARTS}
        gD, gF = torch.Generator(device=DEV).manual_seed(SEED_D), torch.Generator(device=DEV).manual_seed(SEED_F)
        xD, yD = ys.draw(N, gD)
        xF, yF = ys.draw(NF, gF)
        LD0, LF0 = loss_on(th, xD, yD), loss_on(th, xF, yF)
        g0 = norm(grad_on(th, xD, yD))
        RES["theta"] = {"L_D": LD0, "L_F": LF0, "grad_norm_D": g0}
        log("setup: tensors checked, D %d / F %d drawn; theta L_D %.6f L_F %.6f |grad| %.4e" % (N, NF, LD0, LF0, g0))
        rS = rho_of(th, dS, xD, "d_SOAP")
        pS = add(th, dS)
        RES["soap"] = {"rho": rS, "m": rS["m"], "L_D": loss_on(pS, xD, yD), "L_F": loss_on(pS, xF, yF), "labels": LABEL}
        RES["soap"]["dec_D"], RES["soap"]["dec_F"] = LD0 - RES["soap"]["L_D"], LF0 - RES["soap"]["L_F"]
        RES["timing"]["setup_s"] = time.time() - T0
        log("SOAP: m %.6g dec_D %.4e dec_F %.4e" % (rS["m"], RES["soap"]["dec_D"], RES["soap"]["dec_F"]))
        dump()
        deadline = T0 + TMAX
        for nm in STARTS:
            if time.time() > deadline:
                RES["flags"].append("soft deadline reached before start %s: not run" % nm)
                break
            solve(nm, th, starts[nm], xD, yD, xF, yF, LD0, LF0, g0, deadline)
            dump()
        summary()
        if SMOKE:
            dump()
            projection(th, dS)
        RES["complete"] = True
    finally:
        RES["imports_end"] = imported_md5s()
        for f_, h_ in sorted(RES["imports_end"].items()):
            log("import md5 %s  %s" % (h_, f_))
        if RES["imports_end"] != RES["imports_start"]:
            RES["flags"].append("IMPORTS CHANGED during the run")
        dump()
        log("DONE %.0fs complete=%s flags=%s" % (time.time() - T0, RES["complete"], RES["flags"] or "none"))
    return 7 if "IMPORTS CHANGED during the run" in RES["flags"] else 0


if __name__ == "__main__":
    sys.exit(main())
