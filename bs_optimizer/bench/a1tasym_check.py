#!/usr/bin/env python
"""a1tasym_check.py -- A1-T-asym check of the saved 1a coefficients (contract v2,
active/inbox/2026-11-28_2100_worker_A1-T-asym-contract-v2.md, section 3; consolidated audit calib/asym_v2_consolidated.md).
MEASURE-ONLY, numpy (+ rootR, which uses torch on CPU).  Run by run_a1tasym_check.sh (provenance outside the image).

Env (required): YOUT (new, empty directory), YIN (the 1a pilot directory), YPRED (the committed predictions file),
YRESMD5 (pinned md5 of YIN/results.json).  Optional: YC4 = 1 (default) runs C4 on the full array, 0 skips it.

Order (fixed by the contract; nothing here is tuned to the data):
  P   rule PR (derivation section 10) on the PREDICTION_INPUTS block of YPRED -> pred.json.  Runs BEFORE any .npy is opened.
  C0  integrity: md5s against the pilot manifest, lengths, dtype, K24 vectors = prefixes of K32 vectors, start_zero zeros,
      rootR / numpy tf_check port / logged rho_hat (actual discrepancies logged).
  C1  envelope-selected index j_k in the fit ranges of orders 24 and 32.
  C2  rho_hat(E1) for K' = 20..32 from prefixes; class hlc / flat / osc / other; second differences of log e_k.
  C3  fits M0-M3 on log n_k, k = 8..24 (orders 0..24 only), BIC, predicted n_25..32, predicted rho_hat_32 ratio; pass rule.
  C4  (YC4=1) per-sequence and per-(sequence, position) shares of n_32^2 from the full array; coherence estimate.
Writes YOUT/check.json, YOUT/pred.json, YOUT/manifest.json.  Exit 0 (verdicts written), 3 (abort before C0), 4 (C0 failed).
Every number: 1 seed (5), 1 state (theta_150), preliminary.
"""
import hashlib
import json
import math
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, HERE)

WIN = 8                       # rootR window
TOL_LEN_PREFIX = 1e-12        # contract v2 C0
TOL_RHO = 1e-10               # contract v2 C0
C2_STEP = 1e-3                # contract v2 C2
C1_FRAC = 0.9                 # contract v2 C1
C3_REL, C3_ABS = 0.30, 0.004  # contract v2 C3 per-point tolerance
FIT_LO, FIT_HI = 8, 24        # contract v2 C3 fit range (orders)


def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def log(*a):
    print(*a, flush=True)


def imported_md5s():
    out = {}
    for m in list(sys.modules.values()):
        f = getattr(m, "__file__", None)
        if not f or not os.path.isabs(f) or not os.path.isfile(f):
            continue
        rp = os.path.realpath(f)
        if rp.startswith(HERE + os.sep):
            out[rp] = md5(rp)
    return out


# ---------------------------------------------------------------- estimators (shared with a1tasym_hi.py)
def s_K(K, regime):
    """exact LS slope of log j_k over the E1 fit range of order K (entries 0..K): k in [(K+1)//2, K];
    j_k = k - 7 (decaying regime) or k (growing regime).  Derivation T2(e)."""
    ks = np.arange((K + 1) // 2, K + 1, dtype=float)
    j = ks - (WIN - 1) if regime == "decaying" else ks
    x = ks - ks.mean()
    return float((x * np.log(j)).sum() / (x * x).sum())


def regime_of(r):
    return "decaying" if r > 1 else "growing"


def rho_E1(nk):
    """rootR.radius_from_norms (the estimator of record)"""
    import torch
    import rootR
    return float(rootR.radius_from_norms(torch.as_tensor(np.asarray(nk, dtype=np.float64))))


def rho_np_tfcheck(nk):
    """numpy port of tf_check.radius, line for line (tf_check.py itself is not imported: it sets the default dtype)"""
    nk = np.asarray(nk, dtype=np.float64)
    Kk = len(nk)
    ks = np.arange(Kk // 2, Kk)
    env = np.array([nk[max(0, k - 7):k + 1].max() for k in ks])
    if np.all(env < 1e-280):
        return np.inf
    slope = np.polyfit(ks, np.log(env + 1e-300), 1)[0]
    return float(np.exp(-slope))


def env_index(nk, k):
    lo = max(0, k - (WIN - 1))
    return lo + int(np.argmax(nk[lo:k + 1]))


def rho_E2(nk):
    """E2 (derivation T2(e'), section 9): LS fit of log n_j on (1, j, log j) through the distinct envelope-selected
    indices j_k, k in the E1 fit range; rho = exp(-coefficient of j)."""
    nk = np.asarray(nk, dtype=np.float64)
    K = len(nk)
    ks = range(K // 2, K)
    env = np.array([nk[max(0, k - (WIN - 1)):k + 1].max() for k in ks])
    if np.all(env < 1e-280):
        return float("inf")
    js = sorted({env_index(nk, k) for k in ks})
    js = [j for j in js if j >= 1 and nk[j] > 1e-300]
    if len(js) < 3:
        return float("nan")
    j = np.array(js, dtype=float)
    X = np.stack([np.ones_like(j), j, np.log(j)], 1)
    coef = np.linalg.lstsq(X, np.log(nk[js]), rcond=None)[0]
    return float(np.exp(-coef[1]))


# ---------------------------------------------------------------- predictions (rule PR, derivation section 10)
def read_pred_inputs(path):
    txt = open(path).read()
    m = re.search(r"```json PREDICTION_INPUTS\s*\n(.*?)\n```", txt, re.S)
    if not m:
        raise SystemExit("PREDICTION_INPUTS block not found in %s" % path)
    return json.loads(m.group(1))


def rule_PR(p, orders):
    r24, r32 = float(p["rho24"]), float(p["rho32"])
    g24, g32 = regime_of(r24), regime_of(r32)
    a_raw = (math.log(r24) - math.log(r32)) / (s_K(24, g24) - s_K(32, g32))
    a = max(0.0, a_raw)
    lrinf = math.log(r32) - a * s_K(32, g32)
    rinf = math.exp(lrinf)
    gK = regime_of(rinf)
    E1 = {str(K): math.exp(lrinf + a * s_K(K, gK)) for K in orders}
    E2 = {str(K): rinf for K in orders}
    return {"alpha_eff_raw": a_raw, "alpha_eff": a, "rho_inf": rinf, "regime_24": g24, "regime_32": g32,
            "regime_pred": gK, "E1": E1, "E2": E2}


def all_predictions(inputs):
    orders = inputs["orders_scored"]
    out = {}
    for p in inputs["points"]:
        out["%s/%s" % (p["point"], p["set"])] = dict(rule_PR(p, orders), scored_E2=bool(p["scored_E2"]))
    return out


# ---------------------------------------------------------------- C3 models
def legendre(x, K):
    """P_0..P_K at complex x (array), three-term recurrence"""
    P = np.zeros((K + 1,) + np.shape(x), dtype=complex)
    P[0] = 1.0
    if K >= 1:
        P[1] = x
    for k in range(1, K):
        P[k + 1] = ((2 * k + 1) * x * P[k] - k * P[k - 1]) / (k + 1)
    return P


def fit_models(nk):
    """contract v2 C3, fixed: returns per-model dict with RSS (in y = log n), p, BIC and predicted y for k = 25..32"""
    k = np.arange(FIT_LO, FIT_HI + 1, dtype=float)
    y = np.log(nk[FIT_LO:FIT_HI + 1])
    kp = np.arange(25, 33, dtype=float)
    n = len(k)
    res = {}
    # M0: y = a + b k - 0.5 log k
    X = np.stack([np.ones_like(k), k], 1)
    c0 = np.linalg.lstsq(X, y + 0.5 * np.log(k), rcond=None)[0]
    f0 = X @ c0 - 0.5 * np.log(k)
    res["M0"] = {"p": 2, "rss": float(((y - f0) ** 2).sum()), "par": {"a": c0[0], "b": c0[1]},
                 "ypred": (c0[0] + c0[1] * kp - 0.5 * np.log(kp)).tolist()}
    bM0 = float(c0[1])
    # M1: y = a + b k - alpha log k, alpha clipped to [0, 1.5]
    X1 = np.stack([np.ones_like(k), k, -np.log(k)], 1)
    c1 = np.linalg.lstsq(X1, y, rcond=None)[0]
    al = float(c1[2])
    if al < 0 or al > 1.5:
        al = min(1.5, max(0.0, al))
        cc = np.linalg.lstsq(X, y + al * np.log(k), rcond=None)[0]
        c1 = np.array([cc[0], cc[1], al])
    f1 = X1 @ c1
    res["M1"] = {"p": 3, "rss": float(((y - f1) ** 2).sum()), "par": {"a": c1[0], "b": c1[1], "alpha": c1[2]},
                 "ypred": (c1[0] + c1[1] * kp - c1[2] * np.log(kp)).tolist()}
    # M2: y = log A + log|P_k(cosh zeta)| - k log R ; zeta = u + i v on the grid
    us = np.round(np.arange(0, 0.30 + 1e-9, 0.005), 6)
    vs = np.round(np.arange(0, 0.50 + 1e-9, 0.005), 6)
    U, Vv = np.meshgrid(us, vs, indexing="ij")
    Z = np.cosh(U + 1j * Vv)
    P = legendre(Z, 32)                                   # (33, nu, nv)
    with np.errstate(divide="ignore", invalid="ignore"):
        L = np.log(np.abs(P))
    best = None
    Lk = L[FIT_LO:FIT_HI + 1]                             # (n, nu, nv)
    ok = np.all(np.isfinite(L), axis=0)
    Xc = np.stack([np.ones_like(k), k], 1)
    pinv = np.linalg.pinv(Xc)                             # (2, n)
    R = y[:, None, None] - Lk                             # target per grid point
    coef = np.einsum("in,nab->iab", pinv, R)
    fit = np.einsum("ni,iab->nab", Xc, coef) + Lk
    rss = ((y[:, None, None] - fit) ** 2).sum(0)
    rss = np.where(ok, rss, np.inf)
    ia, ib = np.unravel_index(np.argmin(rss), rss.shape)
    cA, cB = coef[0, ia, ib], coef[1, ia, ib]
    yp2 = cA + cB * kp + L[25:33, ia, ib]
    res["M2"] = {"p": 4, "rss": float(rss[ia, ib]), "par": {"u": float(us[ia]), "v": float(vs[ib]), "logA": float(cA),
                 "b": float(cB), "k_star": (1 / abs(us[ia] + 1j * vs[ib])) if (us[ia] or vs[ib]) else float("inf")},
                 "ypred": yp2.tolist()}
    # M3: n_k^2 = k^-1 (A1 e^{2 b1 k} + A2 e^{2 b2 k}), (b1, b2) on the grid b_M0 +- 0.30 step 0.002, NNLS weights n_k^-4
    bs = bM0 + np.round(np.arange(-0.30, 0.30 + 1e-9, 0.002), 6)
    z = nk[FIT_LO:FIT_HI + 1] ** 2
    B1, B2 = np.meshgrid(bs, bs, indexing="ij")
    sel = B1 > B2
    b1, b2 = B1[sel], B2[sel]                             # (m,)
    g1 = np.exp(2 * np.outer(b1, k) - np.log(k)[None, :]) / z[None, :]   # relative design columns, (m, n)
    g2 = np.exp(2 * np.outer(b2, k) - np.log(k)[None, :]) / z[None, :]
    S11, S22, S12 = (g1 * g1).sum(1), (g2 * g2).sum(1), (g1 * g2).sum(1)
    T1, T2 = g1.sum(1), g2.sum(1)
    det = S11 * S22 - S12 ** 2
    with np.errstate(divide="ignore", invalid="ignore"):
        A1 = (S22 * T1 - S12 * T2) / det
        A2 = (S11 * T2 - S12 * T1) / det
    s1 = np.clip(T1 / S11, 0, None)                       # one-term fallbacks
    s2 = np.clip(T2 / S22, 0, None)

    def rss_y(a1, a2):
        mod = a1[:, None] * g1 + a2[:, None] * g2         # model / z
        with np.errstate(divide="ignore", invalid="ignore"):
            r = 0.5 * np.log(mod)                         # y_model - y
        return np.where(np.all(mod > 0, 1), (r ** 2).sum(1), np.inf)

    # NNLS per grid point (code audit B1): the unconstrained solution where feasible; otherwise the one-term optimum with
    # the lower NNLS objective (sum (1 - a1 g1 - a2 g2)^2 falls by T1^2/S11 or T2^2/S22); then the grid point by y-RSS
    feas = (A1 >= 0) & (A2 >= 0) & np.isfinite(det) & (det != 0)
    use1 = (T1 ** 2 / S11) >= (T2 ** 2 / S22)
    a1 = np.where(feas, A1, np.where(use1, s1, 0.0))
    a2 = np.where(feas, A2, np.where(use1, 0.0, s2))
    r = rss_y(a1, a2)
    i = int(np.argmin(r))
    best_rss, best_par = float(r[i]), (float(b1[i]), float(b2[i]), float(a1[i]), float(a2[i]))
    bb1, bb2, aa1, aa2 = best_par
    zp = (aa1 * np.exp(2 * bb1 * kp) + aa2 * np.exp(2 * bb2 * kp)) / kp
    w = (aa2 / aa1) if aa1 > 0 else float("inf")
    res["M3"] = {"p": 4, "rss": best_rss, "par": {"b1": bb1, "b2": bb2, "A1": aa1, "A2": aa2, "gap_b1_minus_b2": bb1 - bb2,
                 "weight_ratio_A2_over_A1": w}, "ypred": (0.5 * np.log(zp)).tolist()}
    for m in res.values():
        m["bic"] = float(n * math.log(max(m["rss"], 1e-300) / n) + m["p"] * math.log(n)) if np.isfinite(m["rss"]) else float("inf")
    return res


# ---------------------------------------------------------------- main
def main():
    for v in ("YOUT", "YIN", "YPRED", "YRESMD5"):
        if v not in os.environ:
            sys.exit("a1tasym_check.py: %s must be set" % v)
    OUT, IN, PRED, RESMD5 = (os.environ[v] for v in ("YOUT", "YIN", "YPRED", "YRESMD5"))
    C4ON = os.environ.get("YC4", "1") == "1"
    os.makedirs(OUT, exist_ok=True)
    CHK = {"labels": "1 seed (5), 1 state (theta_150), preliminary", "verdicts": {}}
    log("a1tasym_check  YIN=%s  YPRED=%s (md5 %s)  YC4=%d" % (IN, PRED, md5(PRED), C4ON))
    CHK["pred_file_md5"] = md5(PRED)

    # ---- P: predictions, before any vector is opened
    inputs = read_pred_inputs(PRED)
    preds = all_predictions(inputs)
    json.dump({"inputs": inputs, "predictions": preds}, open(os.path.join(OUT, "pred.json"), "w"), indent=1)
    for kk, pr in preds.items():
        log("P %-22s alpha_eff %.4f rho_inf %.6g  E1 %s  E2 %.6g" % (kk, pr["alpha_eff"], pr["rho_inf"],
            " ".join("%s:%.6g" % kv for kv in pr["E1"].items()), pr["rho_inf"]))
    for K in (24, 32, 48, 64, 96, 128):
        log("s_K order %3d: decaying %.6f  growing %.6f" % (K, s_K(K, "decaying"), s_K(K, "growing")))
    CHK["s_K"] = {str(K): {"decaying": s_K(K, "decaying"), "growing": s_K(K, "growing")} for K in range(16, 129)}

    # ---- C0
    rp = os.path.join(IN, "results.json")
    got = md5(rp)
    log("pilot results.json md5 %s (pinned %s)" % (got, RESMD5))
    if got != RESMD5:
        log("ABORT: results.json md5 differs from the pinned value")
        sys.exit(3)
    RES = json.load(open(rp))
    man = RES["manifest"]
    bad, vec, disc_logged, disc_tf = [], {}, 0.0, 0.0
    for rec in RES["records"]:
        rel = "coeffs/" + rec["norms_file"]
        path = os.path.join(IN, rel)
        if md5(path) != man.get(rel):
            bad.append("md5 mismatch " + rel)
            continue
        nk = np.load(path)
        log("C0 %-40s dtype %s len %d" % (rec["norms_file"], nk.dtype, len(nk)))
        if nk.dtype != np.float64:
            bad.append("dtype %s in %s" % (nk.dtype, rel))
        if len(nk) != rec["len"]:
            bad.append("length %d != %d in %s" % (len(nk), rec["len"], rel))
        for key, saved in rec["rho"].items():
            mo = re.fullmatch(r"rho(\d+)", key)
            if not mo:
                continue
            order = int(mo.group(1))
            r1, r2, sv = rho_E1(nk[:order + 1]), rho_np_tfcheck(nk[:order + 1]), float(saved)
            if math.isinf(sv) or math.isinf(r1):
                if not (math.isinf(sv) and math.isinf(r1) and math.isinf(r2)):
                    bad.append("inf mismatch %s order %d" % (rel, order))
                continue
            d1, d2 = abs(r1 - sv) / abs(sv), abs(r1 - r2) / abs(r1)
            disc_logged, disc_tf = max(disc_logged, d1), max(disc_tf, d2)
            if d1 > TOL_RHO or d2 > TOL_RHO:
                bad.append("rho mismatch %s order %d: rootR %.17g logged %.17g np-tf_check %.17g" % (rel, order, r1, sv, r2))
        vec[(rec["point"], rec["set"], rec["order"])] = nk
    CHK["C0"] = {"max_rel_rootR_vs_logged": disc_logged, "max_rel_rootR_vs_np_tfcheck": disc_tf,
                 "series_dtype": sorted({str(v.dtype) for v in vec.values()})}
    log("C0 actual discrepancies: rootR vs logged %.3e; rootR vs numpy tf_check port %.3e" % (disc_logged, disc_tf))
    for (pt, st, od), nk in vec.items():
        if od == 24 and (pt, st, 32) in vec:
            n32 = vec[(pt, st, 32)][:25]
            d = float(np.max(np.abs(nk - n32) / np.maximum(np.abs(n32), 1e-300)))
            CHK["C0"]["prefix_%s_%s" % (pt, st)] = d
            log("C0 prefix %s/%s: max rel diff K24 vs K32[:25] %.3e" % (pt, st, d))
            if d > TOL_LEN_PREFIX:
                bad.append("prefix mismatch %s/%s %.3e" % (pt, st, d))
    z = vec.get(("start_zero", "D", 32))
    if z is None or np.any(z[1:] > 1e-300):
        bad.append("start_zero: missing or n_k != 0 for k >= 1")
    pts = inputs["points"]
    for p in pts:
        if (p["point"], p["set"], 32) not in vec:
            bad.append("point %s/%s has no order-32 vector" % (p["point"], p["set"]))
    full_rel = "coeffs/d_soap_D_K32_full.npy"
    if C4ON:
        if md5(os.path.join(IN, full_rel)) != man.get(full_rel):
            bad.append("md5 mismatch " + full_rel)
    CHK["C0"]["failures"] = bad
    CHK["verdicts"]["C0"] = "PASS" if not bad else "FAIL"
    log("C0 %s %s" % (CHK["verdicts"]["C0"], bad or ""))
    if bad:
        json.dump(CHK, open(os.path.join(OUT, "check.json"), "w"), indent=1, default=str)
        write_manifest(OUT)
        sys.exit(4)

    # ---- C1
    c1 = {}
    for p in pts:
        nk = vec[(p["point"], p["set"], 32)]
        row = {}
        for K in (24, 32):
            ks = list(range((K + 1) // 2, K + 1))
            js = [env_index(nk[:K + 1], k) for k in ks]
            row[str(K)] = {"frac_k_minus_7": float(np.mean([j == k - 7 for j, k in zip(js, ks)])),
                           "frac_k": float(np.mean([j == k for j, k in zip(js, ks)])), "j": js}
        want = {"decaying": "frac_k_minus_7", "growing": "frac_k"}.get(p["C1"])
        row["predicted"] = p["C1"]
        row["pass"] = None if want is None else all(row[K][want] >= C1_FRAC for K in ("24", "32"))
        c1["%s/%s" % (p["point"], p["set"])] = row
        log("C1 %-22s pred %-9s 24: k-7 %.2f k %.2f | 32: k-7 %.2f k %.2f  pass %s" % (
            p["point"] + "/" + p["set"], p["C1"], row["24"]["frac_k_minus_7"], row["24"]["frac_k"],
            row["32"]["frac_k_minus_7"], row["32"]["frac_k"], row["pass"]))
    scored = [v["pass"] for v in c1.values() if v["pass"] is not None]
    CHK["C1"] = c1
    CHK["verdicts"]["C1"] = "%d of %d named points pass" % (sum(scored), len(scored))

    # ---- C2
    c2, match = {}, 0
    for p in pts:
        nk = vec[(p["point"], p["set"], 32)]
        rh = [rho_E1(nk[:K + 1]) for K in range(20, 33)]
        steps = [rh[i + 1] / rh[i] - 1 for i in range(len(rh) - 1)]
        tot = rh[-1] / rh[0] - 1
        if any(s > C2_STEP for s in steps):
            cls = "osc"
        elif all(abs(s) <= C2_STEP for s in steps) and abs(tot) <= C2_STEP:
            cls = "flat"
        elif tot <= -C2_STEP:
            cls = "hlc"
        else:
            cls = "other"
        le = np.log([max(nk[max(0, k - 7):k + 1].max(), 1e-300) for k in range(0, 33)])
        d2 = [le[k + 1] - 2 * le[k] + le[k - 1] for k in range(3, 32)]
        c2["%s/%s" % (p["point"], p["set"])] = {"rho_K20_32": rh, "steps": steps, "total": tot, "class": cls,
                                                "assigned": p["C2"], "n_negative_second_diff": int(sum(x < -1e-12 for x in d2)),
                                                "second_diff": d2}
        match += cls == p["C2"]
        log("C2 %-22s class %-5s assigned %-5s total %+.4f  neg 2nd diff %d" % (
            p["point"] + "/" + p["set"], cls, p["C2"], tot, sum(x < -1e-12 for x in d2)))
    CHK["C2"] = c2
    CHK["verdicts"]["C2"] = "%s (%d of %d in assigned class; need 6)" % ("PASS" if match >= 6 else "FAIL", match, len(pts))

    # ---- C3
    c3, npass, sse_sel, sse_m0 = {}, 0, 0.0, 0.0
    for p in pts:
        nk = vec[(p["point"], p["set"], 32)]
        r24 = rho_E1(nk[:25])
        meas = rho_E1(nk) / r24
        models = fit_models(nk[:25])
        selname = min(models, key=lambda m: models[m]["bic"])

        def pred_ratio(m):
            ext = np.concatenate([nk[:25], np.exp(np.array(models[m]["ypred"]))])
            return rho_E1(ext) / r24

        rs, r0 = pred_ratio(selname), pred_ratio("M0")
        err, err0 = abs(math.log(rs) - math.log(meas)), abs(math.log(r0) - math.log(meas))
        tol = max(C3_REL * abs(math.log(meas)), C3_ABS)
        ok = err <= tol
        npass += ok
        sse_sel += err ** 2
        sse_m0 += err0 ** 2
        rmsy = float(np.sqrt(np.mean((np.array(models[selname]["ypred"]) - np.log(nk[25:33])) ** 2)))
        c3["%s/%s" % (p["point"], p["set"])] = {"selected": selname, "ratio_meas": meas, "ratio_pred": rs,
                                                "ratio_pred_M0": r0, "ln_err": err, "ln_err_M0": err0, "tol": tol,
                                                "pass": ok, "rms_log_n_25_32": rmsy, "row": p["row"],
                                                "models": {m: {kk: v for kk, v in d.items()} for m, d in models.items()}}
        log("C3 %-22s sel %s  meas %.4f pred %.4f (M0 %.4f)  |ln err| %.4f tol %.4f  %s" % (
            p["point"] + "/" + p["set"], selname, meas, rs, r0, err, tol, "pass" if ok else "fail"))
    overall = npass >= 6 and sse_sel < 0.5 * sse_m0
    CHK["C3"] = c3
    CHK["C3_summary"] = {"n_pass": npass, "sse_selected": sse_sel, "sse_M0": sse_m0,
                         "label": "out-of-sample in k; the target ratios were known (contract v2 C3)"}
    CHK["verdicts"]["C3"] = "%s (%d of 7 points; SSE selected %.3e vs M0 %.3e)" % ("PASS" if overall else "FAIL", npass, sse_sel, sse_m0)

    # ---- C4
    if C4ON:
        CHK["C4"] = c4(os.path.join(IN, full_rel), inputs["C4"])
        CHK["verdicts"]["C4"] = "PASS" if CHK["C4"]["pass"] else "FAIL"
    else:
        CHK["verdicts"]["C4"] = "not run (YC4=0)"

    CHK["imports"] = imported_md5s()
    for f_, h_ in sorted(CHK["imports"].items()):
        log("import md5 %s  %s" % (h_, f_))
    json.dump(CHK, open(os.path.join(OUT, "check.json"), "w"), indent=1, default=str)
    write_manifest(OUT)
    for k_, v_ in CHK["verdicts"].items():
        log("VERDICT %s: %s" % (k_, v_))
    log("A1TASYM CHECK DONE")


def c4(path, crit):
    c = np.load(path, mmap_mode="r")                      # (33, N, T, V) float64
    K1, N, T, V = c.shape
    sq = np.zeros((K1, N, T))
    for k in range(K1):
        sq[k] = (np.asarray(c[k]) ** 2).sum(-1)
    tot = sq.sum((1, 2))
    st_share = sq[-1] / tot[-1]
    s_idx, t_idx = np.unravel_index(np.argmax(st_share), st_share.shape)
    seq = sq.sum(2)                                       # (33, N)
    seq_share = seq[-1] / tot[-1]
    order = np.sort(seq_share)[::-1]
    n_half = int(np.searchsorted(np.cumsum(order), 0.5) + 1)
    rho_seq = np.array([rho_E1(np.sqrt(seq[:, s])) for s in range(N)])
    fin = np.isfinite(rho_seq) & (rho_seq > 0)
    fastest = int(np.argmin(np.where(fin, rho_seq, np.inf)))
    # coherence estimate at the top (sequence, position): rows c_k * rho^k, k = 16..32, top-2 singular values
    nst = np.sqrt(sq[:, s_idx, t_idx])
    r_st = rho_E1(nst)
    X = np.stack([np.asarray(c[k, s_idx, t_idx]) * (r_st ** k) for k in range(16, 33)])
    sv = np.linalg.svd(X, compute_uv=False) ** 2
    kappa = float((sv[0] - sv[1]) / (sv[0] + sv[1])) if len(sv) > 1 else float("nan")
    out = {"top1_seqpos_share": float(st_share[s_idx, t_idx]), "top1_seqpos": [int(s_idx), int(t_idx)],
           "n_seq_for_half": n_half, "fastest_seq": fastest, "fastest_seq_rho32": float(rho_seq[fastest]),
           "fastest_seq_share": float(seq_share[fastest]), "aggregate_rho32": rho_E1(np.sqrt(tot)),
           "rho_top1_seqpos": r_st, "kappa_est": kappa, "two_dim_fraction": float((sv[0] + sv[1]) / sv.sum()),
           "label": "kappa_est is an estimate (rows rescaled by rho^k; assumes spread phases); reported, not scored"}
    out["pass"] = (out["top1_seqpos_share"] < crit["top1_seqpos_share_max"] and n_half >= crit["n_seq_for_half_min"]
                   and out["fastest_seq_share"] < crit["fastest_seq_share_max"])
    log("C4 top1 (seq,pos) share %.3f at %s; sequences for half %d; fastest seq %d rho32 %.4g share %.3g; aggregate rho32 %.4g; "
        "kappa_est %.3f (2-dim fraction %.3f)  pass %s" % (out["top1_seqpos_share"], out["top1_seqpos"], n_half, fastest,
        out["fastest_seq_rho32"], out["fastest_seq_share"], out["aggregate_rho32"], kappa, out["two_dim_fraction"], out["pass"]))
    return out


def write_manifest(OUT):
    files = [f for f in sorted(os.listdir(OUT)) if f.endswith(".json") and f != "manifest.json"]
    json.dump({f: md5(os.path.join(OUT, f)) for f in files}, open(os.path.join(OUT, "manifest.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
