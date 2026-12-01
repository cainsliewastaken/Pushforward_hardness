#!/usr/bin/env python
"""a1s2_ladder.py -- A1 stage 2: the series ladder d_(n) inside S = {rho_hat_32 > 1} at the stage 1b state
(contract active/inbox/2026-11-29_1900_main_A1-stage2-ladder-contract-v3.md).  MEASURE-ONLY.

Phi_n(d) = mean over D of the real CE of  sum_{j<=n} z_j(d)  (z_j: Taylor coefficients of eta -> Y(theta + eta d) from
series.taylor, z_0 = Y(theta)) [truncation: order n]; full coupling; gradient by autograd through taylor, chunks of 128.
Region, solve, rescaling, caps, end checks: a1s1b_red.py (solve with phi = Phi_n; same root test, line check at the edge).
Series check (the gate, before any solve): err_n = max |sum_{j<=n} z_j - Y(theta + d)| for n = 0..12 on D at s d_lo and
s d_SOAP with s = 0.5 / m(d); pass when the fitted rate over n = 4..12 is <= 0.6 and err_12 <= 2.4e-3 err_0.
Starts per order: (a) the chain d_(n-1) (zero before the first order); (b) d_lo only when (a)'s true decrease on D is within
20% of d_lo's or (a)'s check is inconclusive.  Stop early when two consecutive orders are within 10% of d_lo's decrease on D
and of each other.  YNOREF=1 (contract v4, 1b inconclusive): start (b) off; stop when two consecutive eligible orders (finite
dec_D > 0, at least one accepted step, not cut by the soft deadline) are within 10% of each other on D; d_lo ratios for orientation.  Name: NAME below; never "best", never "d*".  Every number: 1 seed, 1 state, preliminary.
Smoke (YN <= 64): orders 1 and 3, 5 iterations; d_lo may be a stand-in (YDLO from a smoke), labelled; prints the projection.
Env: YOUT YIN YRESMD5 YDLO YDLOMD5 (required); YORDERS (default "1 2 3"; smoke "1 3"); YITERS (default 100; smoke 5);
YSTARTB (default 0: start (b) off); YN YNF YTMAX; projection: YORDERS_FULL ("1 2 3"), YITERS_FULL (100), YPROJRT (2.48 s).
"""
import json
import math
import os
import sys
import time

import numpy as np
import torch

HERE = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, HERE)
for _v in ("YDLO", "YDLOMD5"):
    if _v not in os.environ:
        sys.exit("a1s2_ladder.py: %s must be set" % _v)
if int(os.environ.get("YN", "1024")) > 64:
    os.environ.setdefault("YITERS", "100")      # stage 2 default (interactive-node window); a1s1b_red's own default stays 200
import a1s1b_red as A  # noqa: E402  (checks YOUT YIN YRESMD5; owns RES, flops, solve, end checks)
import series  # noqa: E402

ys, sg, DEV, F64 = A.ys, A.sg, A.DEV, A.F64
SMOKE, N, log = A.SMOKE, A.N, A.log
ORDERS_FULL = [int(v) for v in os.environ.get("YORDERS_FULL", "1 2 3").replace(",", " ").split()]   # for the projection
ORDERS = [int(v) for v in A.E("YORDERS", "1 3" if SMOKE else "1 2 3").replace(",", " ").split()]
NOREF = A.E("YNOREF", "0") == "1"             # owner option 2 (2026-11-29): 1b inconclusive; stop rule without d_lo
START_B = A.E("YSTARTB", "0") == "1" and not NOREF           # start (b) off by default (owner window, 2026-11-29)
ITERS_FULL = int(os.environ.get("YITERS_FULL", "100"))
RT_PROJ = float(os.environ.get("YPROJRT", "2.48"))   # root test on 1024 rows (s) for the second projection (1b smoke)
KS = 12
TOL2 = {"series_rate_max": 0.6, "series_err12_max": 2.4e-3, "series_m_target": 0.5, "stop_within": 0.10, "b_trigger": 0.20}
NAME = ("d_(n): lowest found of Phi_n in {rho_hat_32 > 1} [truncation: order n] (root-test estimate of R at order 32, order 24 "
        "reported, error 2-9%; stand-in; 1 seed, 1 state, preliminary)")
RES = A.RES
RES["stage"] = "A1 stage 2 ladder"
RES["ladder"], RES["series_check"] = {}, {}


def make_phi(n):
    def phi(th, d, x, y):
        zs, _ = series.taylor(th, d, x, n)
        A.CNT["extra_fwd"] += x.shape[0] * (n + 1) * (n + 2) / 2 * (3 if torch.is_grad_enabled() else 1)
        return ys.loss_fn(sum(zs), y)
    return phi


def series_errors(th, d, x):
    """err_n, n = 0..KS, max over rows, tokens and outputs; chunks of 128"""
    err = torch.zeros(KS + 1, dtype=F64, device=DEV)
    with torch.no_grad():
        for i in range(0, x.shape[0], 128):
            xc = x[i:i + 128]
            zs, _ = series.taylor(th, d, xc, KS)
            Y = ys.fwd(A.add(th, d), xc).to(F64)
            part = torch.zeros_like(Y)
            for n_, z in enumerate(zs):
                part = part + z.to(F64)
                err[n_] = torch.maximum(err[n_], (part - Y).abs().max())
            A.CNT["extra_fwd"] += xc.shape[0] * (KS + 1) * (KS + 2) / 2
    e = err.cpu().numpy()
    ns = np.arange(4, KS + 1)
    rate = float(np.exp(np.polyfit(ns, np.log(np.maximum(e[4:], 1e-300)), 1)[0]))
    return e.tolist(), rate


def series_check(th, pts, xD):
    ok = True
    for nm, d in pts.items():
        r = A.rho_of(th, d, xD, "series %s" % nm)
        e, rate = series_errors(th, d, xD)
        RES["series_check"][nm] = {"m": r["m"], "err": e, "rate_4_12": rate, "gate": False}
        if r["nonfinite"]:                                  # rho_fix: unclassified point: the gate refuses (was skipped as m = 0)
            RES["series_check"][nm].update({"gate": True, "pass": False, "class": A.UNCLASSIFIED})
            ok = False
            log("series check %s: %s -> FAIL (gate refuses an unclassified point)" % (nm, A.UNCLASSIFIED))
        elif r["m"] > 0:
            s = TOL2["series_m_target"] / r["m"]
            ds = A.scale(d, s)
            r2 = A.rho_of(th, ds, xD, "series %s rescaled" % nm)
            e2, rate2 = series_errors(th, ds, xD)
            p = rate2 <= TOL2["series_rate_max"] and e2[KS] <= TOL2["series_err12_max"] * e2[0]
            RES["series_check"][nm + "_rescaled"] = {"s": s, "m_measured": r2["m"], "err": e2, "rate_4_12": rate2,
                                                     "err12_over_err0": e2[KS] / e2[0], "gate": True, "pass": bool(p)}
            ok &= bool(p)
            log("series check %s: m %.4g, rate %.3f; rescaled s %.4g (m %.4g): rate %.3f, err12/err0 %.3g -> %s" % (
                nm, r["m"], rate, s, r2["m"], rate2, e2[KS] / e2[0], "pass" if p else "FAIL"))
    return ok


def dist(d, ref):
    out = {}
    blocks = {"all": A.KEYS, "head_hb": [k for k in A.KEYS if k in ("head", "hb")],
              "rest": [k for k in A.KEYS if k not in ("head", "hb")]}
    for b, ks in blocks.items():
        a_ = torch.cat([d[k].reshape(-1) for k in ks])
        r_ = torch.cat([ref[k].reshape(-1) for k in ks])
        rn = float(r_.norm())
        out[b] = {"rel_dist": float((a_ - r_).norm()) / rn if rn > 0 else None,
                  "cos": float(a_.dot(r_)) / max(float(a_.norm()) * rn, 1e-300)}
    return out


def record(n, nm, run, dlo, lo, LD0, LF0, th, xD, yD, dS):
    e = run["end"]
    d = {k: v.to(DEV) for k, v in torch.load(os.path.join(A.OUT, "tensors", e["file"] + ".pt")).items()}
    rec = {"labels": A.LABEL, "start": nm, "Phi_n": e["obj_D"], "L_D": e["L_D"], "L_F": e["L_F"],
           "Phi_minus_L_D": e["obj_D"] - e["L_D"], "dec_D": e["dec_D"], "dec_F": e["dec_F"],
           "dec_D_over_lo": e["dec_D"] / lo["dec_D"] if lo["dec_D"] else None,
           "dec_F_over_lo": e["dec_F"] / lo["dec_F"] if lo["dec_F"] else None,
           "m": e["m"], "rho24": e["rho"]["rho24"], "edge": e["edge"], "edge_label": e["edge_label"], "check": e["check"]["verdict"],
           "in_S": e["in_S"], "distance_to_d_lo": dist(d, dlo), "end_reason": run["end_reason"],
           "best_iter": e.get("best_iter")}
    return rec, d


def main():
    torch.backends.cuda.matmul.allow_tf32 = False
    import signal
    signal.signal(signal.SIGTERM, A.on_term)
    RES["settings"] = {"YN": N, "YNF": A.NF, "YITERS": A.ITERS, "orders": ORDERS, "start_b": START_B, "series_orders": KS, "tolerances": A.TOL,
                       "tolerances_stage2": TOL2, "YDLO": os.environ["YDLO"], "d_lo_stand_in": SMOKE, "no_reference": NOREF, "torch": torch.__version__}
    if NOREF:
        RES["flags"].append("no 1b reference (1b INCONCLUSIVE; owner option 2, 2026-11-29): stop = two consecutive eligible orders "
                            "within 10% of each other on D; every ratio to d_lo is for orientation only")
    log("A1 stage 2 ladder: N=%d orders=%s iterations=%d smoke=%s" % (N, ORDERS, A.ITERS, SMOKE))
    RES["imports_start"] = A.imported_md5s()
    for f_, h_ in sorted(RES["imports_start"].items()):
        log("import md5 %s  %s" % (h_, f_))
    try:
        rj = os.path.join(A.YIN, "results.json")
        if A.md5(rj) != os.environ["YRESMD5"]:
            sys.exit("ABORT: 1a results.json md5 is not YRESMD5")
        if A.md5(os.environ["YDLO"]) != os.environ["YDLOMD5"]:
            sys.exit("ABORT: d_lo %s md5 is not YDLOMD5" % os.environ["YDLO"])
        man1 = json.load(open(rj))["manifest"]
        th = A.load_checked("tensors/theta_150.pt", man1)
        A.KEYS = list(th.keys())
        dS = A.load_checked("tensors/d_soap.pt", man1)
        dlo = {k: v.to(DEV).to(F64) for k, v in torch.load(os.environ["YDLO"]).items()}
        gD, gF = torch.Generator(device=DEV).manual_seed(A.SEED_D), torch.Generator(device=DEV).manual_seed(A.SEED_F)
        xD, yD = ys.draw(N, gD)
        xF, yF = ys.draw(A.NF, gF)
        LD0, LF0 = A.loss_on(th, xD, yD), A.loss_on(th, xF, yF)
        g0 = A.norm(A.grad_on(th, xD, yD))
        lo = {"L_D": A.loss_on(A.add(th, dlo), xD, yD), "L_F": A.loss_on(A.add(th, dlo), xF, yF)}
        lo["dec_D"], lo["dec_F"] = LD0 - lo["L_D"], LF0 - lo["L_F"]
        sp = A.add(th, dS)
        soap = {"L_D": A.loss_on(sp, xD, yD), "L_F": A.loss_on(sp, xF, yF)}
        soap["dec_D"], soap["dec_F"] = LD0 - soap["L_D"], LF0 - soap["L_F"]
        soap["Phi_n_minus_L_D"] = {str(n): A.obj_on(th, dS, xD, yD, make_phi(n)) - soap["L_D"] for n in range(1, 7)}
        RES.update({"theta": {"L_D": LD0, "L_F": LF0, "grad_norm_D": g0}, "d_lo": lo, "soap": soap})
        RES["timing"]["setup_s"] = time.time() - A.T0
        log("setup: theta L_D %.6f; d_lo dec_D %.4e dec_F %.4e; SOAP dec_F %.4e" % (LD0, lo["dec_D"], lo["dec_F"], soap["dec_F"]))
        t = time.time()
        ok = series_check(th, {"d_lo": dlo, "d_soap": dS}, xD)
        RES["timing"]["series_check_s"] = time.time() - t
        A.dump()
        if not ok:
            RES["flags"].append("series check FAILED: the run stops (contract v3)")
            return 8
        deadline = A.T0 + A.TMAX
        chain = {k: torch.zeros_like(v) for k, v in th.items()}
        prev_ok = None
        for n in ORDERS:
            if time.time() > deadline:
                RES["flags"].append("soft deadline before order %d" % n)
                break
            phi = make_phi(n)
            t = time.time()
            ra = A.solve("n%d_a" % n, th, chain, xD, yD, xF, yF, LD0, LF0, g0, deadline, phi=phi)
            recs = {"a": record(n, "a", ra, dlo, lo, LD0, LF0, th, xD, yD, dS)}
            fa = recs["a"][0]["dec_D_over_lo"]
            if START_B and ((fa is not None and abs(fa - 1) <= TOL2["b_trigger"]) or recs["a"][0]["check"] == "inconclusive"):
                rb = A.solve("n%d_b" % n, th, dlo, xD, yD, xF, yF, LD0, LF0, g0, deadline, phi=phi)
                recs["b"] = record(n, "b", rb, dlo, lo, LD0, LF0, th, xD, yD, dS)
            best = min(recs, key=lambda k_: recs[k_][0]["Phi_n"])
            row = {"labels": A.LABEL, "name": NAME, "reported": best, "starts": {k_: v_[0] for k_, v_ in recs.items()},
                   "seconds": time.time() - t,
                   "soap_dec_F_over_dec_F": soap["dec_F"] / recs[best][0]["dec_F"] if recs[best][0]["dec_F"] else None}
            if "b" in recs:
                da, db = recs["a"][0]["dec_D"], recs["b"][0]["dec_D"]
                row["starts_agree_rel"] = abs(da - db) / max(abs(da), abs(db), 1e-300)
            RES["ladder"][str(n)] = row
            chain = recs[best][1]
            r0 = recs[best][0]
            log("ORDER %d: start %s Phi %.6f L_D %.6f (gap %.3g) dec_D %.4e (%.3g of d_lo%s) dec_F %.4e m %.4f edge %s check %s" % (
                n, best, r0["Phi_n"], r0["L_D"], r0["Phi_minus_L_D"], r0["dec_D"], float("nan") if r0["dec_D_over_lo"] is None else r0["dec_D_over_lo"], ", orientation" if NOREF else "",
                r0["dec_F"], r0["m"], r0["edge"], r0["check"]))
            A.dump()
            ok_n = (not NOREF) or (math.isfinite(r0["dec_D"]) and r0["dec_D"] > 0 and (r0["best_iter"] or 0) > 0
                                   and not r0["end_reason"].startswith("soft deadline"))   # audit H1/H2/S5/H3 (v4): YNOREF only
            row["stop_eligible"] = ok_n
            near = ok_n and (NOREF or (r0["dec_D_over_lo"] is not None and abs(r0["dec_D_over_lo"] - 1) <= TOL2["stop_within"]))
            if near and prev_ok is not None and abs(r0["dec_D"] - prev_ok) <= TOL2["stop_within"] * abs(prev_ok):
                RES["flags"].append("stop condition met at order %d" % n)
                break
            prev_ok = r0["dec_D"] if near else None
        beat = [int(n) for n, r in RES["ladder"].items() if r["starts"][r["reported"]]["dec_F"] > soap["dec_F"]]
        RES["soap_smallest_n_beating_on_F"] = min(beat) if beat else None
        if SMOKE:
            projection(th, dS, xD, yD)
        RES["complete"] = True
    finally:
        RES["imports_end"] = A.imported_md5s()
        for f_, h_ in sorted(RES["imports_end"].items()):
            log("import md5 %s  %s" % (h_, f_))
        A.dump()
        log("DONE %.0fs complete=%s flags=%s" % (time.time() - A.T0, RES["complete"], RES["flags"] or "none"))
    return 0


def projection(th, dS, xD, yD):
    """smoke counts per iteration x 200 iterations, Phi_n timings at 1024 rows from 256-row chunks (n = 1, 3 measured; others
    interpolated linearly in (n+1)(n+2)/2, labelled), root test as 1b; worst: 6 orders x 2 starts; expected: orders 1-4 start (a),
    start (b) at 2 orders"""
    g = torch.Generator(device=DEV).manual_seed(31009)
    xT, yT = ys.draw(256, g)
    sync = torch.cuda.synchronize if DEV == "cuda" else (lambda: None)
    c0 = dict(A.CNT)
    t = time.time(); A.rho_of(th, dS, xT, "timing chunk"); sync(); t_rt = 4 * (time.time() - t)
    tp = {}
    for n in (1, 3):
        t = time.time(); A.obj_grad(th, dS, xT, yT, make_phi(n)); sync(); tp[n] = 4 * (time.time() - t)
    A.CNT.update(c0)
    c = lambda n: (n + 1) * (n + 2) / 2.0  # noqa: E731
    b_ = (tp[3] - tp[1]) / (c(3) - c(1))
    tphi = {n: tp[1] + b_ * (c(n) - c(1)) for n in range(1, 7)}
    runs = list(RES["runs"].values())
    it = sum(len(r["history"]) for r in runs) or 1
    rt = sum(len(r["t_eval"]) + r["rescales"] for r in runs) / it
    fb = sum(r["n_fb"] for r in runs) / it
    ns_ = 2 if START_B else 1
    sc = RES["timing"].get("series_check_s", 0) * 1024.0 / N
    setup = 6 * tphi[3] / 3                                                       # Phi_1..6 at d_SOAP, no gradient (rough)
    ft = sg.bso.F_TOK * ys.T * 1024
    out = {}
    for tag, trt in (("measured_root_test", t_rt), ("root_test_%.2fs" % RT_PROJ, RT_PROJ)):
        per = lambda n: rt * trt + fb * tphi[n]  # noqa: E731
        end = lambda n: 2 * trt + 4 * tphi[n]  # noqa: E731
        worst = sc + setup + sum(ns_ * (ITERS_FULL * per(n) + end(n)) for n in ORDERS_FULL)
        out[tag] = {"worst_s": worst, "root_test_1024_s": trt}
    fl_w = sum(ns_ * ITERS_FULL * (rt * 561 * ft + fb * 3 * c(n) * ft) for n in ORDERS_FULL)
    w = out["root_test_%.2fs" % RT_PROJ]["worst_s"]
    RES["projection"] = {"worst_s": w, "by_root_test_time": out, "worst_flops": fl_w, "orders": ORDERS_FULL, "iterations": ITERS_FULL,
                         "starts_per_order": ns_, "Phi_fb_1024_s (n=1,3 measured; others interpolated)": tphi,
                         "per_iteration": {"root_tests": rt, "closures": fb}, "series_check_s (rows-scaled)": sc,
                         "basis": "worst case: every order runs ITERS_FULL iterations, no early stop"}
    log("PROJECTION orders %s, %d iterations, %d start(s): worst %.0f s (%.2f h) at %.2f s per root test, %.0f s (%.2f h) at the "
        "measured %.2f s; %.3g flops; Phi_1 %.2fs Phi_3 %.2fs per 1024 rows; %.2f root tests, %.1f closures per iteration "
        "-> GATE (worst <= 8100 s): %s" % (
            ORDERS_FULL, ITERS_FULL, ns_, w, w / 3600, RT_PROJ, out["measured_root_test"]["worst_s"],
            out["measured_root_test"]["worst_s"] / 3600, t_rt, fl_w, tp[1], tp[3], rt, fb,
            "OK" if w <= 8100 else "EXCEEDS: to the owner"))


if __name__ == "__main__":
    sys.exit(main())
