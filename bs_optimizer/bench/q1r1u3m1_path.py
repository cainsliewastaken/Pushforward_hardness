#!/usr/bin/env python
"""q1r1u3m1_path.py -- q1.r1.u3.m1 (contract bs_optimizer/active/inbox/2026-12-14_q1.r1.u3.m1.md).  MEASURE-ONLY, CPU, float64.

Why is the displacement over SOAP's memory, Dbar, smaller in the failing MSE run (rate 0.03) than in the fine run (0.025)?
Reads the parent's two replays (row t-1: theta_{t-1}, g_t of call t; calls 1..97), its results.json and A2's step lengths.

theta_j = weights after step j, u_j = theta_j - theta_{j-1}.  At read call k: theta = theta_{k-1}, t = 2..k-1,
c_t = 0.1 * 0.9^(k-t), T = sum c|g|; D_t = |theta_{k-1} - theta_{t-1}|, P_t = sum_{j=t}^{k-1} |u_j|.
  L = sum c P / sum c, S = sum c D / sum c P, Z = 1/|theta_{k-1}|, W = (sum c|g|D / T) / (sum c D / sum c),
  Dbar = sum c|g| D / T / |theta_{k-1}| = L * S * Z * W                                    [identity of the definitions]
delta_f = ln f(rate 0.03) - ln f(rate 0.025).  A factor carries if delta_f < delta_D / 2 (delta_D < 0; contract's chosen line).
Records over q, k, v, o: D_t, P_t, |theta| over those weights; the c_t |g_t| weights stay over all weights (the parent's
restricted Dbar, so L*S*Z*W there is its Dbar_qkvo_weights).

Usage (in bs_optimizer/bench):  [env YDEV=cpu] CUDA_VISIBLE_DEVICES= ... python -u q1r1u3m1_path.py --in DIR --steps FILE --out DIR
End: "Q1R1U3M1 OK" (exit 0) or "Q1R1U3M1 INVESTIGATE: <why>" (exit 9, no end state, no decision key).
"""
import argparse
import hashlib
import json
import math
import os
import subprocess
import sys
import time

T0 = time.time()
if os.environ.get("YDEV", "cpu") != "cpu":
    sys.exit("q1r1u3m1_path.py: a CPU script; YDEV=%s" % os.environ["YDEV"])

import torch  # noqa: E402

F64 = torch.float64
HERE = os.path.dirname(os.path.realpath(__file__))
CONTRACT = "active/inbox/2026-12-14_q1.r1.u3.m1.md"
LABEL = ("1 seed (6), MSE, published SOAP rates 0.025 (fine) and 0.03 (failing), calls up to 97, single problem (synthetic "
         "teacher-sequence bench), preliminary; a description of the two saved paths, per read call")
# the four inputs: md5 pinned by the contract (R-H0b products)
MD5 = {"replay_r0.025.pt": "a291ddc12cda8fa2ceb67f7b0c92537f", "replay_r0.03.pt": "502f3b9465d36542c25946f2a3e3a4cc",
       "results.json": "f5f1cd9db3b4a52e11b5c5a75b3ba2a9", "steps": "72cff28001837f3d3f9cc8a163d3e9db"}
FINE, FAIL = 0.025, 0.03
RATES = (FINE, FAIL)
K_SCHED = 600                                                     # lr_j = rate * (1 - (j-1)/600)
B1 = 0.9
CALLS = 97
READ, END = (22, 37, 52, 77, 97), (52, 97)
FACTORS = ("L", "S", "Z", "W")
KEYS = {"L": "DLNLEN", "S": "DLNSTR", "Z": "DLNNORM", "W": "DLNW"}
TOL_REPRO, TOL_PROD, TOL_S, TOL_STEP, TOL_SUM = 1e-10, 1e-10, 1e-12, 1e-6, 1e-8

RES = {"contract": CONTRACT, "labels": LABEL, "task": "q1.r1.u3.m1", "complete": False, "stop": [], "inputs": {},
       "rows": {}, "steps": {}, "checks": {}, "gaps": {}, "end_state": None}
OUT, LOGF = None, None


def out(s):
    print(s, flush=True)
    LOGF.write(s + "\n")
    LOGF.flush()


def log(s):
    out("[%7.1fs] %s" % (time.time() - T0, s))


def dump():
    tmp = os.path.join(OUT, "results.json.tmp")
    with open(tmp, "w") as f:
        json.dump(RES, f, indent=1, allow_nan=True)
    os.replace(tmp, os.path.join(OUT, "results.json"))


def halt(why):
    RES["stop"].append(why)
    dump()
    out("Q1R1U3M1 INVESTIGATE: %s" % why)                           # column 0: the stop marker
    sys.exit(9)


def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def rel(a, b):
    return abs(a - b) / abs(b) if b else (0.0 if a == 0 else float("inf"))


def nrm(v):
    return float(torch.linalg.vector_norm(v))


# ------------------------------------------------------------------------------------------------ the factors
def factors(TH, gn, k, ulen):
    """the four factors at read call k; TH: rows theta_0.. over the weights used; gn[t-1] = |g_t| (all weights);
    ulen[j-1] = |u_j| over the weights of TH"""
    past = list(range(2, k))
    c = torch.tensor([(1 - B1) * B1 ** (k - t) for t in past], dtype=F64)
    w = c * gn[[t - 1 for t in past]]
    theta = TH[k - 1]
    D = torch.linalg.vector_norm(theta - TH[[t - 1 for t in past]], dim=1)
    P = torch.stack([ulen[t - 1:k - 1].sum() for t in past])
    Cs, T = float(c.sum()), float(w.sum())
    cD, cP = float((c * D).sum()), float((c * P).sum())
    wD, wP = float((w * D).sum()), float((w * P).sum())
    d_t = D / nrm(theta)
    L, S, Z = cP / Cs, cD / cP, 1.0 / nrm(theta)
    W = (wD / T) / (cD / Cs)
    Dbar = float((w * d_t).sum()) / T                              # the parent's arithmetic (q1r1u3_mem.py)
    return {"factors": {"L": L, "S": S, "Z": Z, "W": W}, "Dbar": Dbar, "rel_product": rel(L * S * Z * W, Dbar),
            "L_gweighted": wP / T, "S_gweighted": wD / wP, "d_t": d_t.tolist(), "age": [k - t for t in past]}


def analyse(data, names, shapes):
    TH, G = data["theta"].to(F64), data["g"].to(F64)
    lr0 = float(data["rate"])
    qkvo = torch.cat([torch.full((math.prod(s),), n.split(".")[-1] in ("q", "k", "v", "o"), dtype=torch.bool)
                      for n, s in zip(names, shapes)])
    if qkvo.numel() != TH.shape[1]:
        halt("shapes give %d weights, theta has %d" % (qkvo.numel(), TH.shape[1]))
    TQ = TH[:, qkvo]
    gn = torch.linalg.vector_norm(G, dim=1)
    U = TH[1:] - TH[:-1]                                            # row j-1: u_j, j = 1..96
    ulen = torch.linalg.vector_norm(U, dim=1)
    ulen_q = torch.linalg.vector_norm(U[:, qkvo], dim=1)
    steps = []
    for j in range(1, U.shape[0] + 1):
        a, na = U[j - 1], float(ulen[j - 1])
        nb = float(ulen[j - 2]) if j > 1 else 0.0
        cos = float(torch.dot(a, U[j - 2])) / (na * nb) if na > 0 and nb > 0 else None
        lr = lr0 * (1 - (j - 1) / K_SCHED)
        steps.append({"j": j, "u": na, "lr": lr, "u_over_lr": na / lr, "cos_prev": cos})
    RES["steps"][str(lr0)] = steps
    rows = {}
    for k in READ:
        rec = factors(TH, gn, k, ulen)
        rec["qkvo"] = factors(TQ, gn, k, ulen_q)
        rec.update({"rate": lr0, "k": k})
        rows[k] = rec
        RES["rows"]["%g_%d" % (lr0, k)] = rec
        log("ROW rate %g call %d | %s | Dbar %.6g | g-weighted L %.6g S %.6g | qkvo %s Dbar %.6g" % (
            lr0, k, " ".join("%s %.6g" % (f, rec["factors"][f]) for f in FACTORS), rec["Dbar"], rec["L_gweighted"],
            rec["S_gweighted"], " ".join("%s %.6g" % (f, rec["qkvo"]["factors"][f]) for f in FACTORS), rec["qkvo"]["Dbar"]))
    return rows, ulen.tolist()


# ------------------------------------------------------------------------------------------------ reading rule
def carriers(delta, dD):
    return [f for f in FACTORS if delta[f] < dD / 2]


def end_state(C52, C97):
    """contract, Stop condition: exactly one end state, from the carrier sets at calls 52 and 97"""
    a, b = tuple(C52), tuple(C97)
    if not a and not b:
        return "(d) both empty"
    if a != b:
        return "(c) C_52 and C_97 differ: C_52 = {%s}, C_97 = {%s}" % (" ".join(a), " ".join(b))
    if len(a) == 1:
        return "(a) the same single factor at both: %s" % a[0]
    return "(b) the same set of factors at both: %s" % " ".join(a)


def reading_selftest():
    assert end_state(["S"], ["S"]).startswith("(a)") and end_state(["S", "L"], ["S", "L"]).startswith("(b)")
    assert end_state(["S"], ["L"]).startswith("(c)") and end_state([], ["L"]).startswith("(c)")
    assert end_state([], []).startswith("(d)")
    assert carriers({"L": 0.2, "S": -0.4, "Z": -0.1, "W": -0.16}, -0.31) == ["S", "W"]


# ------------------------------------------------------------------------------------------------ main
def main(argv=None):
    global OUT, LOGF
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--in", dest="inp", required=True, help="the parent's run folder (two replays and results.json)")
    ap.add_argument("--steps", required=True, help="A2's results_s6.json")
    ap.add_argument("--out", required=True, help="new folder for log.txt and results.json")
    a = ap.parse_args(argv)
    OUT = a.out
    if os.path.exists(OUT) and (not os.path.isdir(OUT) or os.listdir(OUT)):
        sys.exit("q1r1u3m1_path.py: %s exists and is not empty (never written into)" % OUT)
    os.makedirs(OUT, exist_ok=True)
    LOGF = open(os.path.join(OUT, "log.txt"), "w")
    torch.set_num_threads(min(4, torch.get_num_threads()))          # shared login node
    reading_selftest()
    try:
        head = subprocess.run(["git", "-C", HERE, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    except OSError:
        head = ""
    RES["provenance"] = {"commit": head or "unknown", "md5_script": md5(os.path.realpath(__file__)),
                         "torch": torch.__version__, "threads": torch.get_num_threads()}
    log("q1.r1.u3.m1 %s | %s | CPU float64 | %s" % (CONTRACT, LABEL, RES["provenance"]))

    # Verification 1: the four input md5 values
    paths = {n: os.path.join(a.inp, n) for n in ("replay_r0.025.pt", "replay_r0.03.pt", "results.json")}
    paths["steps"] = a.steps
    for n, p in paths.items():
        got = md5(p)
        RES["inputs"][n] = {"path": p, "md5": got}
        log("input %s md5 %s" % (p, got))
        if got != MD5[n]:
            halt("V1 md5 of %s is %s, expected %s" % (p, got, MD5[n]))
    with open(paths["results.json"]) as f:
        parent = json.load(f)
    with open(paths["steps"]) as f:
        a2 = json.load(f)
    if parent.get("complete") is not True:
        halt("the parent's results.json is not complete")

    rows, ulens, layout = {}, {}, None
    for r in RATES:
        data = torch.load(paths["replay_r%g.pt" % r], map_location="cpu", weights_only=True)
        names, shapes = list(data["names"]), [tuple(s) for s in data["shapes"]]
        if float(data["rate"]) != r or data["theta"].shape[0] != CALLS or data["g"].shape != data["theta"].shape:
            halt("replay of rate %g: rate %s, theta %s, g %s" % (r, data["rate"], tuple(data["theta"].shape),
                                                              tuple(data["g"].shape)))
        if layout is not None and (names, shapes) != layout:
            halt("the two replays have different weight layouts")
        layout = (names, shapes)
        if not (bool(torch.isfinite(data["theta"]).all()) and bool(torch.isfinite(data["g"]).all())):
            halt("non-finite entry in the replay of rate %g" % r)
        rows[r], ulens[r] = analyse(data, names, shapes)

    fails = []
    # Verification 2: Dbar and every d_t against the parent's saved values (all ten rows)
    worst_D = worst_d = worst_q = 0.0
    for r in RATES:
        for k in READ:
            x, want = rows[r][k], parent["rows"]["%g_%d" % (r, k)]
            eD = rel(x["Dbar"], want["factors"]["Dbar"])
            if x["age"] != want["age"] or len(x["d_t"]) != len(want["d_t"]):
                halt("V2 rate %g call %d: ages differ from the parent's" % (r, k))
            ed = max(rel(u, v) for u, v in zip(x["d_t"], want["d_t"]))
            worst_D, worst_d = max(worst_D, eD), max(worst_d, ed)
            worst_q = max(worst_q, rel(x["qkvo"]["Dbar"], want["Dbar_qkvo_weights"]))           # record only
            if not eD <= TOL_REPRO:
                fails.append("V2 rate %g call %d Dbar rel %.3g" % (r, k, eD))
            if not ed <= TOL_REPRO:
                fails.append("V2 rate %g call %d d_t rel %.3g" % (r, k, ed))
    out("V2 largest relative difference: Dbar %.3g, d_t %.3g (limit %g); record: qkvo Dbar %.3g" % (worst_D, worst_d,
                                                                                               TOL_REPRO, worst_q))
    # Verification 3: the product and 0 < S <= 1
    worst_prod, smax = 0.0, 0.0
    for r in RATES:
        for k in READ:
            x = rows[r][k]
            worst_prod, smax = max(worst_prod, x["rel_product"]), max(smax, x["factors"]["S"])
            if not x["rel_product"] <= TOL_PROD:
                fails.append("V3 rate %g call %d L S Z W against Dbar rel %.3g" % (r, k, x["rel_product"]))
            if not 0 < x["factors"]["S"] <= 1 + TOL_S:
                fails.append("V3 rate %g call %d S = %.17g outside (0, 1]" % (r, k, x["factors"]["S"]))
            if not all(math.isfinite(v) and v > 0 for v in x["factors"].values()):
                fails.append("V3 rate %g call %d non-finite or non-positive factor" % (r, k))
    out("V3 largest |L S Z W / Dbar - 1| %.3g (limit %g); largest S %.12g" % (worst_prod, TOL_PROD, smax))
    # Verification 4: |u_j| against A2's dnorm, every j = 1..96, both rates
    worst_step = 0.0
    for r in RATES:
        dn = {int(x["k"]): float(x["dnorm"]) for x in a2["runs"]["%g" % r]["rows"]}
        missing = [j for j in range(1, CALLS) if j not in dn]
        if missing:
            halt("V4 rate %g: A2 has no dnorm at steps %s" % (r, missing[:5]))
        for j in range(1, CALLS):
            u, d = ulens[r][j - 1], dn[j]
            e = rel(u, d)
            worst_step = max(worst_step, e)
            if not abs(u - d) <= TOL_STEP * d:                      # d = 0 asks u = 0
                fails.append("V4 rate %g step %d |u| %.17g dnorm %.17g rel %.3g" % (r, j, u, d, e))
    out("V4 largest relative difference |u_j| against A2 dnorm: %.3g (limit %g)" % (worst_step, TOL_STEP))
    RES["checks"] = {"V2_Dbar": worst_D, "V2_d_t": worst_d, "record_qkvo_Dbar": worst_q, "V3_product": worst_prod,
                     "V3_S_max": smax, "V4_step": worst_step, "fails": fails}
    dump()
    if fails:
        halt("verification failed (%d; first: %s); no end state" % (len(fails), "; ".join(fails[:4])))

    for k in READ:
        F, G = rows[FINE][k], rows[FAIL][k]
        delta = {f: math.log(G["factors"][f] / F["factors"][f]) for f in FACTORS}
        dD = math.log(G["Dbar"] / F["Dbar"])
        if not abs(sum(delta.values()) - dD) <= TOL_SUM:
            halt("the four log ratios do not sum to delta_D at call %d" % k)
        if k in END and not dD < 0:
            halt("delta_D = %.6g at call %d is not negative: the carrying criterion is undefined" % (dD, k))
        car = carriers(delta, dD) if dD < 0 else None               # a record call with delta_D >= 0 has no C
        dq = {f: math.log(G["qkvo"]["factors"][f] / F["qkvo"]["factors"][f]) for f in FACTORS}
        RES["gaps"][str(k)] = {"delta_D": dD, "delta": delta, "carry": car, "decides": k in END, "delta_qkvo": dq,
                               "delta_D_qkvo": math.log(G["qkvo"]["Dbar"] / F["qkvo"]["Dbar"]),
                               "delta_L_per_unit_rate": delta["L"] - math.log(FAIL / FINE),
                               "delta_L_gweighted": math.log(G["L_gweighted"] / F["L_gweighted"]),
                               "delta_S_gweighted": math.log(G["S_gweighted"] / F["S_gweighted"])}
        g = RES["gaps"][str(k)]
        out("call %d%s: delta_D %.6g | %s | carry: %s | record: delta_L - ln 1.2 %.6g, g-weighted d_L %.6g d_S %.6g, "
            "qkvo d_D %.6g %s" % (k, "" if k in END else " (record only)", dD,
                                   " ".join("d_%s %.6g" % (f, delta[f]) for f in FACTORS),
                                   "undefined" if car is None else (" ".join(car) or "none"), g["delta_L_per_unit_rate"],
                                   g["delta_L_gweighted"], g["delta_S_gweighted"], g["delta_D_qkvo"],
                                   " ".join("d_%s %.6g" % (f, dq[f]) for f in FACTORS)))
    for k in READ:                                                  # the keys predict_score.py reads
        for f in FACTORS:
            out("Q1R1U3M1_%s_%d = %.6g" % (KEYS[f], k, RES["gaps"][str(k)]["delta"][f]))
    RES["end_state"] = end_state(*(RES["gaps"][str(k)]["carry"] for k in END))
    RES["seconds"] = time.time() - T0
    RES["complete"] = True
    dump()
    out("Q1R1U3M1 END STATE: %s" % RES["end_state"])
    log("done in %.1f s" % (time.time() - T0))
    out("Q1R1U3M1 OK")
    LOGF.close()


if __name__ == "__main__":
    main()
