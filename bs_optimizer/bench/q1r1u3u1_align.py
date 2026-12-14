#!/usr/bin/env python
"""q1r1u3u1_align.py -- q1.r1.u3.u1 (contract bs_optimizer/theory/inbox/q1.r1.u3.u1.md).  MEASURE-ONLY.

Why do the past gradients (C_g) and their null parts (C_n) cancel less across SOAP's memory in the failing MSE run (rate 0.03)
than in the fine run (0.025)?  Splits C^2 into the full-data gradients along the saved path, the batch noise, and the cross term.
Reads the parent's two replays (row t-1: theta_{t-1}, g_t of call t; calls 1..97) and its results.json; no optimizer replay.

At read call k: t = 2..k-1, c_t = 0.1 * 0.9^(k-t), p = sum c g_t, T = sum c|g_t|, C_g = |p|/T.  x_t^{Ei} = gradient of the mean
loss at theta_{t-1} on the held set Ei (never in the training pool), a_i = sum c x_t^{Ei}.  Then, for any a_1, a_2,
  C_g^2 = <a1,a2>/T^2 [P] + (<a1,p-a2> + <a2,p-a1>)/T^2 [K] + <p-a1,p-a2>/T^2 [N]                          [identity]
C_n: the same with n_t = N g_t, p = sum c n_t, T = sum c|n_t|, a_i -> N a_i; N = N_theta at theta = theta_{k-1}, the projector
of bench/q1r1u3_mem.py (class Null, imported; file md5 pinned).
Delta X = X(0.03) - X(0.025); share = Delta X / Delta(C^2); a part carries if Delta X > Delta(C^2)/2 (contract's chosen line).

Records (no decision), per rate and read call: H = sum (c|g|/T)^2; at lags l (pairs t, t-l both in the window, weight
w = c_t c_{t-l}): cos_g = sum w <g_t,g_{t-l}> / sum w |g_t||g_{t-l}|; cos_x = sum w <x_t^E1, x_{t-l}^E2> / sum w X_t X_{t-l},
X_t = sqrt(<x_t^E1, x_t^E2>) (pairs with <x^E1,x^E2> <= 0 left out, counted); within P: A_x = sqrt(<a1,a2>) / sum c X_t,
R_x = sum c X_t / T (P = (A_x R_x)^2 when every X_t exists).

Usage (in bs_optimizer/bench):  env YLOSS=mse YSEED=6 YDEV=cpu|cuda ... python -u q1r1u3u1_align.py [--smoke] --in DIR --out DIR
--smoke: CPU allowed; calls up to 22, held sets of 32 sequences, pool of 22 batches, no comparison of the regenerated batch
gradient, every key line carries the prefix SMOKE_, no end state; no number is usable.
End: "Q1R1U3U1 OK" (exit 0; smoke "Q1R1U3U1 SMOKE OK") or "Q1R1U3U1 INVESTIGATE: <why>" (exit 9, no end state).
Env: YLOSS=mse, YSEED=6, YDEV (required); YBENCH (bench modules; default this file's directory).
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
HERE = os.path.dirname(os.path.realpath(__file__))
BENCH = os.path.realpath(os.environ.get("YBENCH", HERE))
CONTRACT = "theory/inbox/q1.r1.u3.u1.md"
LABEL = ("1 seed (6), MSE, published SOAP rates 0.025 (fine) and 0.03 (failing), calls up to 97, single problem (synthetic "
         "teacher-sequence bench), preliminary; per state only")
MEM_MD5 = "058e44fc2be9374ebd98d430555baac4"                       # bench/q1r1u3_mem.py (the projector)
# input md5 pinned by the contract (R-H0b products)
MD5 = {"replay_r0.025.pt": "a291ddc12cda8fa2ceb67f7b0c92537f", "replay_r0.03.pt": "502f3b9465d36542c25946f2a3e3a4cc",
       "results.json": "f5f1cd9db3b4a52e11b5c5a75b3ba2a9"}
FINE, FAIL = 0.025, 0.03
RATES = (FINE, FAIL)
K_SCHED = 600                                                      # the pool: 600 batches, as the replay
B1 = 0.9
CALLS = 97
READ_REAL, END_REAL = (22, 37, 52, 77, 97), (52, 97)
READ_SMOKE, END_SMOKE = (12, 22), (12, 22)
LAGS = (1, 2, 3, 5, 10, 20)
E_SEEDS = (31001, 31002)
E_N, E_N_SMOKE, E_CHUNK = 1024, 32, 256
TOL_G, TOL_REPRO, TOL_SUM = 1e-3, 1e-6, 1e-10

for _v in ("YLOSS", "YSEED", "YDEV"):
    if _v not in os.environ:
        sys.exit("q1r1u3u1_align.py: %s must be set" % _v)
if os.environ["YLOSS"] != "mse" or os.environ["YSEED"] != "6":
    sys.exit("q1r1u3u1_align.py: YLOSS=mse and YSEED=6 only")


def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


if md5(os.path.join(BENCH, "q1r1u3_mem.py")) != MEM_MD5:
    sys.exit("q1r1u3u1_align.py: %s/q1r1u3_mem.py md5 != %s" % (BENCH, MEM_MD5))
sys.path.insert(0, BENCH)
import torch  # noqa: E402
import q1r1u3_mem as um  # noqa: E402  (module level only: imports and definitions; its main is not run)

ys, bso = um.ys, um.bso
Null, unflat, flat, dot, nrm = um.Null, um.unflat, um.flat, um.dot, um.nrm
F64 = torch.float64
DEV = ys.DEV

RES = {"contract": CONTRACT, "labels": LABEL, "task": "q1.r1.u3.u1", "complete": False, "stop": [], "inputs": {}, "rows": {},
       "checks": {}, "gaps": {}, "end_state": None}
OUT, SMOKE, LOGF = None, False, None


def out(s):
    print(s, flush=True)
    LOGF.write(s + "\n")
    LOGF.flush()


def log(s):
    out("[%7.1fs] %s" % (time.time() - T0, s))


def key(s):
    """a summary line: column 0, no time stamp (node/predict_score.py takes the last number after the key)"""
    out(("SMOKE_" if SMOKE else "") + s)


def dump():
    tmp = os.path.join(OUT, "results.json.tmp")
    with open(tmp, "w") as f:
        json.dump(RES, f, indent=1, default=str)
    os.replace(tmp, os.path.join(OUT, "results.json"))


def halt(why):
    RES["stop"].append(why)
    dump()
    out("Q1R1U3U1 INVESTIGATE: %s" % why)                           # column 0: the stop marker
    sys.exit(9)


def rel(a, b):
    return abs(a - b) / abs(b) if b else (0.0 if a == 0 else float("inf"))


# ------------------------------------------------------------------------------------------------ gradients
def grad(theta, names, shapes, x, y, chunk):
    """flat float32 gradient (on CPU) of ys.loss_fn at the saved float32 weights theta; a set larger than chunk is summed with
    weights n_chunk/n, which is the gradient of the mean over the whole set"""
    p = {n: v.to(DEV).requires_grad_(True) for n, v in unflat(theta, names, shapes).items()}
    n, total = x.shape[0], None
    for a in range(0, n, chunk):
        xc, yc = x[a:a + chunk], y[a:a + chunk]
        g = torch.autograd.grad(ys.loss_fn(ys.fwd(p, xc), yc), [p[k] for k in names])
        g = torch.cat([v.reshape(-1) for v in g]) * (xc.shape[0] / n)
        total = g if total is None else total + g
    return total.cpu()


def gradients(data, pool, sets, top, tf32):
    """t = 2..top-1: the batch gradient of pool batch t (TF32 as in the replay) and x_t on each held set (TF32 off), all at
    theta_{t-1}.  Returns |g_re - g_t|/|g_t| per t and the two stacks X_i[t-2] (float64)."""
    names, shapes, TH, G = data["names"], data["shapes"], data["theta"], data["g"]
    errs, X = [], ([], [])
    for t in range(2, top):
        x, y = pool[0][(t - 1) * ys.B:t * ys.B], pool[1][(t - 1) * ys.B:t * ys.B]
        with bso.tf32_set(tf32):
            gre = grad(TH[t - 1], names, shapes, x, y, ys.B)
        saved = G[t - 1].to(F64)
        errs.append(nrm(gre.to(F64) - saved) / nrm(saved))
        with bso.tf32_set(False):
            for i, (xe, ye) in enumerate(sets):
                X[i].append(grad(TH[t - 1], names, shapes, xe, ye, E_CHUNK).to(F64))
    return errs, torch.stack(X[0]), torch.stack(X[1])


# ------------------------------------------------------------------------------------------------ analysis
def split(p, a1, a2, T):
    """C^2 = |p|^2/T^2 and its three parts"""
    P = dot1(a1, a2) / T ** 2
    K = (dot1(a1, p - a2) + dot1(a2, p - a1)) / T ** 2
    N = dot1(p - a1, p - a2) / T ** 2
    C2 = dot1(p, p) / T ** 2
    return {"C": math.sqrt(C2), "C2": C2, "P": P, "K": K, "N": N, "sum_err": abs(P + K + N - C2)}


def dot1(a, b):
    return float(torch.dot(a, b))


def records(G, X1, X2, k):
    """G: rows t-1 (g_t); X_i: rows t-2"""
    past = list(range(2, k))
    c = {t: (1 - B1) * B1 ** (k - t) for t in past}
    gn = {t: nrm(G[t - 1]) for t in past}
    T = sum(c[t] * gn[t] for t in past)
    xx = {t: dot1(X1[t - 2], X2[t - 2]) for t in past}
    xn = {t: math.sqrt(v) for t, v in xx.items() if v > 0}
    lags = {}
    for l in LAGS:
        num_g = den_g = num_x = den_x = 0.0
        left = pairs = 0
        for t in past:
            s = t - l
            if s < 2:
                continue
            w = c[t] * c[s]
            pairs += 1
            num_g += w * dot1(G[t - 1], G[s - 1])
            den_g += w * gn[t] * gn[s]
            if t in xn and s in xn:
                num_x += w * dot1(X1[t - 2], X2[s - 2])
                den_x += w * xn[t] * xn[s]
            else:
                left += 1
        lags[str(l)] = {"pairs": pairs, "cos_g": num_g / den_g if den_g > 0 else None,
                        "cos_x": num_x / den_x if den_x > 0 else None, "x_pairs_left_out": left}
    ct = torch.tensor([c[t] for t in past], dtype=F64)
    a1, a2 = ct @ X1[[t - 2 for t in past]], ct @ X2[[t - 2 for t in past]]
    aa = dot1(a1, a2)
    lx = sum(c[t] * xn.get(t, 0.0) for t in past)
    return {"H": sum((c[t] * gn[t] / T) ** 2 for t in past), "lags": lags,
            "A_x": math.sqrt(aa) / lx if aa > 0 and lx > 0 else None, "R_x": lx / T,
            "X_missing": sum(t not in xn for t in past)}


def analyse(data, X1, X2, reads):
    names, shapes, lr0 = data["names"], data["shapes"], data["rate"]
    TH, G = data["theta"].to(F64), data["g"].to(F64)
    rows = {}
    for k in reads:
        null = Null(TH[k - 1], names, shapes)                       # theta = theta_{k-1}, as the parent
        past = list(range(2, k))
        c = torch.tensor([(1 - B1) * B1 ** (k - t) for t in past], dtype=F64)
        i = [t - 2 for t in past]
        Gp = torch.stack([G[t - 1] for t in past])
        a1, a2 = c @ X1[i], c @ X2[i]
        T = float((c * torch.linalg.vector_norm(Gp, dim=1)).sum())
        g = split(c @ Gp, a1, a2, T)
        n = torch.stack([null(G[t - 1]) for t in past])
        Tn = float((c * torch.linalg.vector_norm(n, dim=1)).sum())
        nl = split(c @ n, null(a1), null(a2), Tn)
        rec = {"rate": lr0, "k": k, "g": g, "n": nl, "T": T, "T_n": Tn, "records": records(G, X1, X2, k)}
        rows[k] = rec
        RES["rows"]["%g_%d" % (lr0, k)] = rec
        dump()
        log("ROW rate %g call %d | C_g %.6g P %.6g K %.6g N %.6g | C_n %.6g P %.6g K %.6g N %.6g" % (
            lr0, k, g["C"], g["P"], g["K"], g["N"], nl["C"], nl["P"], nl["K"], nl["N"]))
        r = rec["records"]
        log("REC rate %g call %d | H %.6g C_g^2-H %.6g A_x %s R_x %.6g X missing %d | %s" % (
            lr0, k, r["H"], g["C2"] - r["H"], r["A_x"], r["R_x"], r["X_missing"],
            " ".join("l%s cos_g %s cos_x %s" % (l, v["cos_g"], v["cos_x"]) for l, v in r["lags"].items())))
    return rows


# ------------------------------------------------------------------------------------------------ reading rule
def carriers(d):
    """d: {P, K, N, C2} differences; None where the gap is not positive (the line is undefined)"""
    return None if not d["C2"] > 0 else [x for x in ("P", "K", "N") if d[x] > d["C2"] / 2]


def end_state(sets):
    """contract, Stop condition; sets: the four carrier lists (C_g and C_n at calls 52 and 97)"""
    if all(s == ["P"] for s in sets):
        return "(a) P alone carries all four gaps"
    if all(s == ["N"] for s in sets):
        return "(b) N alone carries all four gaps"
    return "(c) anything else"


def reading_selftest():
    assert carriers({"P": 0.6, "K": 0.1, "N": 0.3, "C2": 1.0}) == ["P"] and carriers({"C2": 0.0}) is None
    assert carriers({"P": 0.7, "K": -0.4, "N": 0.7, "C2": 1.0}) == ["P", "N"]
    assert end_state([["P"]] * 4).startswith("(a)") and end_state([["N"]] * 4).startswith("(b)")
    assert end_state([["P"]] * 3 + [["N"]]).startswith("(c)") and end_state([["P", "N"]] * 4).startswith("(c)")
    assert end_state([["K"]] * 4).startswith("(c)") and end_state([[]] * 4).startswith("(c)")


# ------------------------------------------------------------------------------------------------ main
def provenance():
    try:
        head = subprocess.run(["git", "-C", BENCH, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    except OSError as e:
        head = "unknown (%s)" % e
    mods = {os.path.basename(f): md5(f) for f in (os.path.realpath(__file__), um.__file__, ys.__file__, bso.__file__,
                                                  um.sg.__file__, sys.modules["diag"].__file__,
                                                  os.path.join(BENCH, "q1r1_parts.py"))}
    return {"commit": head or "unknown", "md5": mods}


def main():
    global OUT, SMOKE, LOGF
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--in", dest="inp", required=True, help="the parent's run folder (two replays and results.json)")
    ap.add_argument("--out", required=True, help="new folder for log.txt and results.json")
    ap.add_argument("--smoke", action="store_true")
    a = ap.parse_args()
    OUT, SMOKE = a.out, a.smoke
    if os.environ["YDEV"] != DEV:
        sys.exit("q1r1u3u1_align.py: YDEV=%s but the device picked is %s" % (os.environ["YDEV"], DEV))
    if not SMOKE and DEV != "cuda":
        sys.exit("q1r1u3u1_align.py: the run regenerates GPU batches (YDEV=cuda); CPU only with --smoke")
    if os.path.exists(OUT) and (not os.path.isdir(OUT) or os.listdir(OUT)):
        sys.exit("q1r1u3u1_align.py: %s exists and is not empty (never written into)" % OUT)
    os.makedirs(OUT, exist_ok=True)
    LOGF = open(os.path.join(OUT, "log.txt"), "w")
    torch.set_num_threads(min(4, torch.get_num_threads()))          # shared login node
    reads, ends = (READ_SMOKE, END_SMOKE) if SMOKE else (READ_REAL, END_REAL)
    n_e = E_N_SMOKE if SMOKE else E_N
    top = max(reads)
    reading_selftest()
    RES["provenance"] = provenance()
    RES["settings"] = {"smoke": SMOKE, "reads": list(reads), "end_calls": list(ends), "rates": list(RATES), "device": DEV,
                       "set_size": n_e, "set_seeds": list(E_SEEDS), "torch": torch.__version__,
                       "gpu": torch.cuda.get_device_name(0) if DEV == "cuda" else None, "threads": torch.get_num_threads()}
    log("q1.r1.u3.u1 %s | %s | device %s | %s%s" % (CONTRACT, LABEL, DEV, RES["provenance"],
                                                    "  [SMOKE: not usable]" if SMOKE else ""))

    # Verification 1: the three input md5 values
    paths = {n: os.path.join(a.inp, n) for n in MD5}
    for n, path in paths.items():
        got = md5(path)
        RES["inputs"][n] = {"path": path, "md5": got}
        log("input %s md5 %s" % (path, got))
        if got != MD5[n]:
            halt("V1 md5 of %s is %s, expected %s" % (path, got, MD5[n]))
    with open(paths["results.json"]) as f:
        parent = json.load(f)
    if parent.get("complete") is not True:
        halt("the parent's results.json is not complete")

    data, layout = {}, None
    for r in RATES:
        d = torch.load(paths["replay_r%g.pt" % r], map_location="cpu", weights_only=True)
        d["names"], d["shapes"] = list(d["names"]), [tuple(s) for s in d["shapes"]]
        if float(d["rate"]) != r or d["theta"].shape[0] != CALLS or d["g"].shape != d["theta"].shape:
            halt("replay of rate %g: rate %s, theta %s, g %s" % (r, d["rate"], tuple(d["theta"].shape), tuple(d["g"].shape)))
        if d["theta"].dtype != torch.float32:
            halt("replay of rate %g: theta is %s, expected float32" % (r, d["theta"].dtype))
        if layout is not None and (d["names"], d["shapes"]) != layout:
            halt("the two replays have different weight layouts")
        layout = (d["names"], d["shapes"])
        if not (bool(torch.isfinite(d["theta"]).all()) and bool(torch.isfinite(d["g"]).all())):
            halt("non-finite entry in the replay of rate %g" % r)
        data[r] = d
    init = ys.init(ys.SEED)
    if (list(init), [tuple(v.shape) for v in init.values()]) != layout:
        halt("the replays' weight layout is not this bench model's (check the Y* environment)")
    del init

    # the pool as the replay drew it (TF32 as recorded there), and the two held sets (TF32 off)
    flags = {parent["replay"][str(r)]["tf32"] for r in RATES}
    if len(flags) != 1:
        halt("the parent's two replays ran under different TF32 flags")
    tf32 = bool(flags.pop())
    with bso.tf32_set(tf32):
        pool = bso.make_pool(top if SMOKE else K_SCHED)
    sets = []
    with bso.tf32_set(False):
        for seed in E_SEEDS:
            sets.append(ys.draw(n_e, torch.Generator(device=DEV).manual_seed(seed)))
    log("pool drawn (%d batches of %d, TF32 %s); held sets of %d sequences, seeds %s (TF32 off)"
        % (pool[0].shape[0] // ys.B, ys.B, tf32, n_e, E_SEEDS))

    X, errs = {}, {}
    for r in RATES:
        errs[r], X1, X2 = gradients(data[r], pool, sets, top, tf32)
        if not (bool(torch.isfinite(X1).all()) and bool(torch.isfinite(X2).all())):
            halt("non-finite held-set gradient at rate %g" % r)
        X[r] = (X1, X2)
        RES["checks"]["g_repro_rate_%g" % r] = errs[r]
        log("rate %g: gradients done (t = 2..%d), max |g_re - g_t|/|g_t| %.3g" % (r, top - 1, max(errs[r])))
    del pool, sets

    # Verification 2: the regenerated batch gradient; no number is read if it fails
    worst_g = max(max(errs[r]) if all(math.isfinite(e) for e in errs[r]) else float("inf") for r in RATES)
    key("Q1R1U3U1_GREPRO_MAX = %.6g" % worst_g)
    if not SMOKE and not worst_g <= TOL_G:
        halt("V2 regenerated batch gradient differs from the saved one by %.3g (limit %g); no number is read" % (worst_g, TOL_G))

    torch.backends.cuda.matmul.allow_tf32 = False                  # the readings are float64 on CPU
    rows = {r: analyse(data[r], X[r][0], X[r][1], reads) for r in RATES}

    fails = []
    # Verification 3: C_g and C_n from the saved g_t against the parent's (all ten rows; smoke: call 22 only)
    worst_c, compared = 0.0, 0
    for r in RATES:
        for k in reads:
            want = parent["rows"].get("%g_%d" % (r, k))
            if want is None:
                if not SMOKE:
                    fails.append("V3 rate %g call %d: the parent has no row" % (r, k))
                continue
            for name, mine, theirs in (("C_g", rows[r][k]["g"]["C"], 1.0 / want["factors"]["1/C_g"]),
                                       ("C_n", rows[r][k]["n"]["C"], want["factors"]["C_n"])):
                e = rel(mine, theirs)
                compared += 1
                worst_c = max(worst_c, e)
                if not e <= TOL_REPRO:
                    fails.append("V3 rate %g call %d %s %.12g against %.12g rel %.3g" % (r, k, name, mine, theirs, e))
    out("V3 largest relative difference of C_g, C_n against the parent's: %.3g over %d values (limit %g)"
        % (worst_c, compared, TOL_REPRO))
    # Verification 4: P + K + N = C^2
    worst_s = max(rows[r][k][q]["sum_err"] for r in RATES for k in reads for q in ("g", "n"))
    out("V4 largest |P + K + N - C^2| %.3g (limit %g)" % (worst_s, TOL_SUM))
    if not worst_s <= TOL_SUM:
        fails.append("V4 P+K+N differs from C^2 by %.3g" % worst_s)
    # the projector's own residuals (bench/q1r1u3_mem.py, Verification 3 there)
    res_lin, res_nl = Null.worst["lin"], Null.worst["nl"]
    log("projector residuals: |x - lin_proj x|/|a| %.3g, |nl_null x|/|a| %.3g (limit %g)" % (res_lin, res_nl, um.TOL_RES))
    if not (res_lin <= um.TOL_RES and res_nl <= um.TOL_RES):
        fails.append("projector residual lin %.3g nl %.3g" % (res_lin, res_nl))
    RES["checks"].update({"V2_g_repro_max": worst_g, "V3_rel_max": worst_c, "V4_sum_err_max": worst_s,
                          "projector_residual_lin": res_lin, "projector_residual_nl": res_nl, "fails": fails})
    dump()
    if fails:
        halt("verification failed (%d; first: %s); no end state" % (len(fails), "; ".join(fails[:4])))

    sets4 = []
    for k in reads:
        gap = {"decides": k in ends}
        for q, tag in (("g", "G"), ("n", "N")):
            F, G = rows[FINE][k][q], rows[FAIL][k][q]
            d = {x: G[x] - F[x] for x in ("P", "K", "N", "C2")}
            share = {x: d[x] / d["C2"] if d["C2"] else None for x in ("P", "K", "N")}
            car = carriers(d)
            gap[tag] = {"delta": d, "share": share, "carry": car}
            if k in ends:
                if car is None and not SMOKE:
                    halt("Delta(C^2) = %.6g of C_%s at call %d is not positive: the carrying line is undefined"
                         % (d["C2"], q, k))
                sets4.append(car)
        RES["gaps"][str(k)] = gap
        for tag, q in (("G", "g"), ("N", "n")):
            x = gap[tag]
            log("call %d%s C_%s: Delta(C^2) %.6g | dP %.6g dK %.6g dN %.6g | carry: %s" % (
                k, "" if k in ends else " (record only)", q, x["delta"]["C2"], x["delta"]["P"], x["delta"]["K"],
                x["delta"]["N"], "undefined" if x["carry"] is None else (" ".join(x["carry"]) or "none")))
    for k in reads:                                                 # the keys predict_score.py reads
        for tag in ("G", "N"):
            for part in ("P", "N"):
                v = RES["gaps"][str(k)][tag]["share"][part]
                key("Q1R1U3U1_%sSHARE_%s_%d = %s" % (part, tag, k, "%.6g" % v if v is not None else "undefined"))
    RES["end_state"] = "not read (smoke)" if SMOKE else end_state(sets4)
    RES["seconds"] = time.time() - T0
    if DEV == "cuda":
        RES["peak_GPU_MiB"] = torch.cuda.max_memory_allocated() / 2 ** 20
        log("peak GPU memory %.0f MiB" % RES["peak_GPU_MiB"])
    RES["complete"] = True
    dump()
    key("Q1R1U3U1 END STATE: %s" % RES["end_state"])
    log("done in %.1f s%s" % (time.time() - T0, "  SMOKE: not usable" if SMOKE else ""))
    out("Q1R1U3U1 SMOKE OK" if SMOKE else "Q1R1U3U1 OK")
    LOGF.close()


if __name__ == "__main__":
    main()
