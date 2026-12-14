#!/usr/bin/env python
"""tb_m1m1.py -- Tb.m1.m1 (contract theory/inbox/Tb.m1.m1.md md5 466050e6e8844ac5caae567ca18f823f): where the content of the
D gradient x_mu, of u_mu = T_lin(x_mu) and of w_mu = T(x_mu) sits against the singular directions of Muon's blended buffer M.
Direction record only; decides nothing.  CPU, float64, saved tensors, no model evaluation, no G product, no line search.
Muon is a reference point, not a bar; no rankings.

Per matrix tensor:  M = 0.05 g_B + 0.95 m' (m' = 0.95 m + 0.05 g_B), x = g_D's tensor, (s_i, U_i) the singular values (of
X = M/(|M| + 1e-7)) and vectors on the smaller side, s ascending, as tb_m1.py q_of; rank q_i = (i - 1/2)/n.
  q_z = sum q_i |U_i^T z|^2 / |z|^2 (z = x, u, w);  q_e = the same mean weighted by h(s_i) |U_i^T x|^2.
  Pooled over the 12: sums of numerators over sums of denominators.  The order-1 slope x.u is -sum_n c_n sum_i h_i |U_i^T x|^2,
  so the pooled q_e is printed twice: weights h |U^T x|^2 (the contract's words) and c_n h |U^T x|^2 (the split of x.u).
  Item 1 on the saved x: Q_U acts on the rows of M, Q_R on the columns, both V h(S) V^T with h(0) on the complement.
Gate (exit 8): -c Q x rebuilt from these reproduces the saved u_mu to 1e-8 relative per tensor (c, Q as tb_m1.py).
Env: YOUT (new dir) YDEV=cpu.  Smoke only (YTBM1M1_SMOKE=1, GATE unset): the gate runs on the real inputs, the readings on
seeded random tensors in place of x, u, w; no PRED line and no pass line is printed.
"""
import hashlib
import json
import math
import os
import sys

import torch

CONTRACT = "theory/inbox/Tb.m1.m1.md 466050e6e8844ac5caae567ca18f823f"
F64 = torch.float64
NS = (3.4445, -4.7750, 2.0315)                    # muon.py L16 (copied from tb_m1.py)
K_RUN = 600
TOL_U = 1e-8                                      # contract gate
SEED_SMOKE = 31081                                # smoke's random x, u, w [disclosed choice; reaches no reading]
NAMES = ["b%d.%s" % (b, s) for b in (0, 1) for s in ("q", "k", "v", "o", "w1", "w2")]
STATES = (500, 150)                               # 500 scored, 150 record
# md5 of: the MF3 state file, Tb.m1's results.json (whose manifest holds g_B, u_mu, w_mu), Tb's g_D.pt
PINS = {500: {"state": "476acf40dad8c10126ba8e717d38bc61", "results": "b9f7722066e77194a5b74566f17e74e0",
              "g_D": "7c920aa65345b91097c7e641c2f8e377"},
        150: {"state": "c176aa2a0187f2fdb846b7d02418cf15", "results": "ed3c4db5b126ebc386dc4e06ddb660a8",
              "g_D": "f2218ef907a6532f22c0df143635bde8"}}


class Stop(Exception):
    pass


def md5(f):
    h = hashlib.md5()
    with open(f, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def pinned(f, want):
    got = md5(f)
    if got != want:
        sys.exit("ABORT: %s md5 %s is not %s" % (f, got, want))
    return f


def h_of(s):
    """h(s) = p^o5(s)/s without a division: the product of p(x)/x along the five iterates of s (tb_m1.py h_of)"""
    h, x = torch.ones_like(s), s.clone()
    for _ in range(5):
        x2 = x * x
        f = NS[0] + NS[1] * x2 + NS[2] * x2 * x2
        h, x = h * f, x * f
    return h


def eig_side(X, rows):
    """(s ascending, V, h(s), V h(s) V^T) of X X^T (rows) or X^T X (columns)"""
    lam, V = torch.linalg.eigh(X @ X.T if rows else X.T @ X)
    s = lam.clamp_min(0).sqrt()
    h = h_of(s)
    return s, V, h, (V * h) @ V.T


def weights(V, z, left):
    """|U_i^T z|^2 per singular direction i of the smaller side"""
    return ((V.T @ z) ** 2).sum(1) if left else ((z @ V) ** 2).sum(0)


def ratio(a, b):
    return float(a / b) if float(b) > 0 else float("nan")


def cum(w):
    t = w.sum()
    return (w.cumsum(0) / t).tolist() if float(t) > 0 else [float("nan")] * len(w)


def state_readings(k, SCR, smoke):
    pin = PINS[k]
    st_f = os.path.join(SCR, "hn_logs/bso_P6_muon/lrgrid_mse/states/mse_s5_l0.04/lr0.04_aux0.08/state_%05d.pt" % k)
    tdir = os.path.join(SCR, "hn_logs/bso_Tbm1/mse_r1/s%d" % k)
    st = torch.load(pinned(st_f, pin["state"]), map_location="cpu", weights_only=False)
    if (st["k"], st["K"], st["loss"], st["seed"]) != (k, K_RUN, "mse", 5):
        sys.exit("ABORT: state file is k=%s K=%s loss=%s seed=%s" % (st["k"], st["K"], st["loss"], st["seed"]))
    res = json.load(open(pinned(os.path.join(tdir, "results.json"), pin["results"])))
    if set(res["h_range"]) != set(NAMES):
        sys.exit("ABORT: Tb.m1's matrix tensors are not the 12 expected")

    def load(f, want):
        return {n: v.to(F64) for n, v in torch.load(pinned(f, want), map_location="cpu", weights_only=True).items()}

    ten = {t: load(os.path.join(tdir, "tensors", t + ".pt"), res["manifest"]["tensors/%s.pt" % t]) for t in ("g_B", "u_mu", "w_mu")}
    gD = load(os.path.join(SCR, "hn_logs/bso_Tb/mse/s%d/tensors/g_D.pt" % k), pin["g_D"])
    lrM = st["arm"]["lr0"] * (1 - k / K_RUN)          # bso.muon_set_lr at call k+1 (tb_m1.py)
    w = 0.05 + 0.95 * (1 - 0.95 ** (k + 1))
    gen = torch.Generator().manual_seed(SEED_SMOKE + k)

    per, pool = {}, {}
    gate_rel = {}

    def add(key, num, den):
        a = pool.setdefault(key, [0.0, 0.0])
        a[0] += float(num)
        a[1] += float(den)

    merged = []                                       # (q_i, |U^T x|^2, |U^T u|^2, |U^T w|^2) over the 12
    for n in NAMES:
        g = ten["g_B"][n]
        m1 = 0.95 * st["momentum_buffer"][n].to(F64).reshape(g.shape) + 0.05 * g
        M = 0.05 * g + 0.95 * m1
        nm = float(M.norm()) + 1e-7
        X = M / nm
        left = X.shape[0] <= X.shape[1]
        s, V, h, Q = eig_side(X, left)
        _, _, _, Qo = eig_side(X, not left)
        c = lrM * max(1.0, M.shape[0] / M.shape[1]) ** 0.5 * w / nm
        x, u, wm = gD[n], ten["u_mu"][n], ten["w_mu"][n]
        u_re = -c * (Q @ x if left else x @ Q)
        gate_rel[n] = ratio((u_re - u).norm(), u.norm())
        if not gate_rel[n] <= TOL_U:
            raise Stop("state %d tensor %s: rebuilt -cQx differs from u_mu by %.3g relative (<= %g)" % (k, n, gate_rel[n], TOL_U))
        if smoke:
            x, u, wm = (torch.randn(M.shape, generator=gen, dtype=F64) for _ in range(3))
        nn = len(s)
        q = (torch.arange(1, nn + 1, dtype=F64) - 0.5) / nn
        wx, wu, ww = weights(V, x, left), weights(V, u, left), weights(V, wm, left)
        for key, wz in (("qx", wx), ("qu", wu), ("qw", ww), ("qe", h * wx), ("qe_slope", c * h * wx)):
            add(key, (q * wz).sum(), wz.sum())
        Qrow, Qcol = (Q, Qo) if left else (Qo, Q)
        a_M, a_x = Qrow @ M, Qrow @ x
        merged.extend(zip(q.tolist(), wx.tolist(), wu.tolist(), ww.tolist()))
        per[n] = {"shape": list(M.shape), "n": nn, "c": c, "u_rebuild_rel": gate_rel[n],
                  "qx": ratio((q * wx).sum(), wx.sum()), "qu": ratio((q * wu).sum(), wu.sum()),
                  "qw": ratio((q * ww).sum(), ww.sum()), "qe": ratio((q * h * wx).sum(), (h * wx).sum()),
                  "commute_M": ratio((a_M - M @ Qcol).norm(), a_M.norm()),
                  "commute_x": ratio((a_x - x @ Qcol).norm(), a_x.norm()),
                  "s_below_1e-6": int((s <= 1e-6).sum()),       # near-null directions: their q_i order is arbitrary
                  "curve": {"q": q.tolist(), "s": s.tolist(), "h": h.tolist(),
                            "cum_x": cum(wx), "cum_u": cum(wu), "cum_w": cum(ww)}}
    merged.sort(key=lambda r: r[0])
    cols = [torch.tensor(c_, dtype=F64) for c_ in zip(*merged)]
    pooled = {key: ratio(a, b) for key, (a, b) in pool.items()}
    pooled["qx_minus_qu"] = pooled["qx"] - pooled["qu"]
    pooled["qw_minus_qu"] = pooled["qw"] - pooled["qu"]
    curve = {"q": cols[0].tolist(), "cum_x": cum(cols[1]), "cum_u": cum(cols[2]), "cum_w": cum(cols[3])}
    return {"pooled": pooled, "per_tensor": per, "pooled_curve": curve, "u_rebuild_rel_max": max(gate_rel.values())}


def finite(o):
    if isinstance(o, dict):
        return all(finite(v) for v in o.values())
    if isinstance(o, list):
        return all(finite(v) for v in o)
    return not isinstance(o, float) or math.isfinite(o)


def main():
    for v in ("YOUT", "YDEV", "SCRATCH"):
        if v not in os.environ:
            sys.exit("tb_m1m1.py: %s must be set" % v)
    if os.environ["YDEV"] != "cpu":
        sys.exit("tb_m1m1.py: a CPU run (YDEV=cpu)")
    smoke = os.environ.get("YTBM1M1_SMOKE", "") == "1"
    if smoke and os.environ.get("GATE"):
        sys.exit("tb_m1m1.py: the smoke switch needs GATE unset")
    out = os.path.join(os.environ["YOUT"], "results.json")
    if os.path.exists(out):
        sys.exit("tb_m1m1.py: %s exists (never overwritten)" % out)
    os.makedirs(os.environ["YOUT"], exist_ok=True)
    res = {"contract": CONTRACT, "smoke": smoke, "complete": False, "states": {},
           "labels": "1 seed (5), MSE, one batch, preliminary; direction record, decides nothing; state 500 scored, state 150 record only"}
    if smoke:
        res["labels"] = "SMOKE: not usable (x, u, w replaced by seeded random tensors)"
        print("SMOKE: not usable (x, u, w replaced by seeded random tensors in the readings)", flush=True)
    rc = 0
    try:
        for k in STATES:
            r = state_readings(k, os.environ["SCRATCH"], smoke)
            res["states"][str(k)] = r
            print("GATE state %d OK: -cQx against u_mu, largest relative difference %.3g (<= %g)" % (k, r["u_rebuild_rel_max"], TOL_U))
            for n, p in r["per_tensor"].items():
                print("TENSOR %d %s qx %.4f qu %.4f qw %.4f qe %.4f commute_M %.3g commute_x %.3g s<=1e-6 %d/%d"
                      % (k, n, p["qx"], p["qu"], p["qw"], p["qe"], p["commute_M"], p["commute_x"], p["s_below_1e-6"], p["n"]))
            print("POOLED %d%s %s" % (k, " (record only)" if k == 150 else "",
                                      " ".join("%s %.6f" % kv for kv in r["pooled"].items())), flush=True)
        if not finite(res["states"]):
            raise Stop("a reading is not finite")
        res["complete"] = True
    except Stop as e:
        print("INVESTIGATE: Tb.m1.m1 %s" % e, flush=True)
        res["stop"] = str(e)
        rc = 8
    with open(out, "w") as f:
        json.dump(res, f)
    if rc == 0:
        if smoke:
            print("TBM1M1 SMOKE DONE: not usable", flush=True)
        else:
            p = res["states"]["500"]["pooled"]
            for key, val in (("qx_minus_qu", p["qx_minus_qu"]), ("qw_minus_qu", p["qw_minus_qu"]), ("qx", p["qx"])):
                print("PRED %s_mu_500 = %.6f" % (key, val))
            print("TBM1M1 OK", flush=True)
    return rc


if __name__ == "__main__":
    sys.exit(main())
