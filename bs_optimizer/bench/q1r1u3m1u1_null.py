#!/usr/bin/env python
"""q1r1u3m1u1_null.py -- q1.r1.u3.m1.u1 (contract bs_optimizer/theory/inbox/q1.r1.u3.m1.u1.md).  MEASURE-ONLY, CPU, float64.

Why is the null fraction of SOAP's past gradients, per unit of weight displacement (Gamma), larger in the failing MSE run
(rate 0.03) than in the fine run (0.025)?  Reads the parent's two replays (row t-1: theta_{t-1}, g_t of call t; calls 1..97)
and its results.json.

At read call k: theta = theta_{k-1}, t = 2..k-1, c_t = 0.1 * 0.9^(k-t), T = sum c|g|, w_t = c_t |g_t| / T, n_t = N_theta g_t,
nu_t = |n_t| / |g_t|, d_t = |theta - theta_{t-1}| / |theta|.
  Nbar = sum w nu, Dbar = sum w d, Gamma = Nbar / Dbar, M2 = sum w nu^2, kappa = Nbar / sqrt(M2) (<= 1).
N_theta a = mean + symmetry + LayerNorm, mutually orthogonal: mean = a - lin_proj(a); symmetry = lin_proj(a) - pl(a), split
into the q,k blocks (family qk) and the v,o blocks (family vo); LayerNorm = coef z_perp (the pieces Null.__call__ forms).
M2 = sum_f M2_f over f in {qk, vo, LN, mean}.  For f in {qk, vo}, B_f = that family's blocks in both layers:
  beta2_t = |g_t on B_f|^2 / |g_t|^2, d_{f,t} = |theta - theta_{t-1}|_{B_f} / |theta|_{B_f},
  B = sum w beta2, R = M2_f / B (<= 1), D2 = sum w beta2 d^2 / B, H = R / D2, hence M2_f = B * D2 * H.
  [identity of the definitions; no model, no truncation; D2 with weights w is recorded beside D2]
delta_x = ln x(rate 0.03) - ln x(rate 0.025).  Carriers and end state: the contract's "Carriers" and "Stop condition".

Taken verbatim by ast, both files md5-checked (neither module is run): Null, flat, unflat, dot, norm, cell from
q1r1u3_mem.py; lin_proj, _sylv, make_project, to64 from q1r1_parts.py.

Usage (in bs_optimizer/bench):  env CUDA_VISIBLE_DEVICES= YDEV=cpu YLOSS=mse YSEED=6 ... python -u q1r1u3m1u1_null.py
                                --in DIR --out DIR
End: "Q1R1U3M1U1 OK" (exit 0) or "Q1R1U3M1U1 INVESTIGATE: <why>" (exit 9, no end state, no decision key).
Env: YDEV=cpu, YLOSS=mse, YSEED=6 (required); YBENCH (bench modules; default this file's directory).
"""
import argparse
import ast
import hashlib
import json
import math
import os
import subprocess
import sys
import time
import types

T0 = time.time()
for _v, _want in (("YDEV", "cpu"), ("YLOSS", "mse"), ("YSEED", "6")):
    if os.environ.get(_v) != _want:
        sys.exit("q1r1u3m1u1_null.py: %s=%s must be set (got %r)" % (_v, _want, os.environ.get(_v)))

import torch  # noqa: E402

F64 = torch.float64
HERE = os.path.dirname(os.path.realpath(__file__))
BENCH = os.path.realpath(os.environ.get("YBENCH", HERE))
CONTRACT = "theory/inbox/q1.r1.u3.m1.u1.md"
LABEL = ("1 seed (6), MSE, published SOAP rates 0.025 (fine) and 0.03 (failing), calls up to 97, single problem (synthetic "
         "teacher-sequence bench), preliminary; per state only")
CODE_MD5 = {"q1r1u3_mem.py": "058e44fc2be9374ebd98d430555baac4", "q1r1_parts.py": "08d00e330905c9ba1e2d3db11f290a84"}
MD5 = {"replay_r0.025.pt": "a291ddc12cda8fa2ceb67f7b0c92537f", "replay_r0.03.pt": "502f3b9465d36542c25946f2a3e3a4cc",
       "results.json": "f5f1cd9db3b4a52e11b5c5a75b3ba2a9"}
FINE, FAIL = 0.025, 0.03
RATES = (FINE, FAIL)
B1 = 0.9
CALLS = 97
READ, END = (22, 37, 52, 77, 97), (22, 52, 97)
FAMS = ("qk", "vo", "LN", "mean")
FAMB = {"qk": ("q", "k"), "vo": ("v", "o")}
FACTORS = ("B", "D2", "H")
TOL_NOG, TOL_RES, TOL_SPLIT, TOL_R, TOL_KAP, TOL_ID, TOL_PARENT = 1e-6, 1e-10, 1e-10, 1e-10, 1e-12, 1e-8, 1e-5

RES = {"contract": CONTRACT, "labels": LABEL, "task": "q1.r1.u3.m1.u1", "complete": False, "stop": [], "inputs": {},
       "rows": {}, "checks": {}, "gaps": {}, "end_state": None}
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
    out("Q1R1U3M1U1 INVESTIGATE: %s" % why)                         # column 0: the stop marker
    sys.exit(9)


def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def rel(a, b):
    return abs(a - b) / abs(b) if b else (0.0 if a == 0 else float("inf"))


def lr(a, b):
    """ln(a / b); nan when either is not positive"""
    return math.log(a / b) if a > 0 and b > 0 else float("nan")


# ------------------------------------------------------------------------------------------------ the parent's code, verbatim
def extract(fname, names, ns):
    """the named top-level functions/classes of bench/<fname>, verbatim by ast, executed in ns"""
    path = os.path.join(BENCH, fname)
    got = md5(path)
    if got != CODE_MD5[fname]:
        sys.exit("q1r1u3m1u1_null.py: %s md5 %s != %s" % (fname, got, CODE_MD5[fname]))
    with open(path) as f:
        body = ast.parse(f.read()).body
    keep = [n for n in body if isinstance(n, (ast.FunctionDef, ast.ClassDef)) and n.name in names]
    if sorted(n.name for n in keep) != sorted(names):
        sys.exit("q1r1u3m1u1_null.py: %s does not hold each of %s once" % (fname, names))
    exec(compile(ast.Module(body=keep, type_ignores=[]), path, "exec"), ns)


Q = {"__name__": "q1r1u3m1u1_verbatim", "torch": torch, "math": math, "F64": F64}
extract("q1r1_parts.py", ["lin_proj", "_sylv", "make_project", "to64"], Q)
extract("q1r1u3_mem.py", ["Null", "flat", "unflat", "dot", "norm", "cell"], Q)
Null, flat, unflat, dot, norm, lin_proj = (Q[n] for n in ("Null", "flat", "unflat", "dot", "norm", "lin_proj"))


def sq(d, keys):
    return sum(float((d[k] ** 2).sum()) for k in keys)


# ------------------------------------------------------------------------------------------------ analysis of one rate
def family_record(w, gsq, F2, gB, dB):
    """M2_f, B, R, D2, H of one block set; F2 = |n_t^f|^2, gB = |g_t on B|^2, gsq = |g_t|^2, dB = d_{f,t}"""
    beta2 = gB / gsq
    M2f = float((w * F2 / gsq).sum())
    B = float((w * beta2).sum())
    R = M2f / B
    D2 = float((w * beta2 * dB ** 2).sum()) / B
    H = R / D2
    return {"M2": M2f, "B": B, "R": R, "D2": D2, "H": H, "D2_w": float((w * dB ** 2).sum()), "d_t": dB.tolist(),
            "nf_over_g": (F2 / gsq).sqrt().tolist(), "rel_BD2H": rel(B * D2 * H, M2f)}


def analyse(data, names, shapes, parent):
    TH, G = data["theta"].to(F64), data["g"].to(F64)
    lr0 = float(data["rate"])
    layers = sorted({n.split(".")[0] for n in names if "." in n})
    Q["ys"] = types.SimpleNamespace(NB=len(layers))                 # make_project reads ys.NB only
    if layers != ["b%d" % b for b in range(len(layers))] or not layers:
        halt("layer names %s" % layers)
    every = list(names)
    groups = {"all": every}
    groups.update({b: [n for n in names if n.startswith(b + ".")] for b in layers})
    blocks = {(f, grp): [n for n in ks if n.split(".")[-1] in FAMB[f]] for f in FAMB for grp, ks in groups.items()}
    other = [n for n in names if "." not in n or n.split(".")[-1] not in ("q", "k", "v", "o")]
    W = [unflat(TH[j], names, shapes) for j in range(TH.shape[0])]
    Gd = [unflat(G[j], names, shapes) for j in range(G.shape[0])]
    rows = {}
    for k in READ:
        theta, th = TH[k - 1], W[k - 1]
        N = Null(theta, names, shapes)
        past = list(range(2, k))
        c = torch.tensor([(1 - B1) * B1 ** (k - t) for t in past], dtype=F64)
        gsq, nsq = [], []
        F2 = {(f, grp): [] for f in FAMS for grp in groups}
        worst = {"split": 0.0, "parts": 0.0, "sym_outside_qkvo": 0.0}
        for t in past:
            a = Gd[t - 1]
            n = unflat(N(G[t - 1]), names, shapes)
            lin, pl = lin_proj(a), N.pl(a)
            coef = dot(pl, N.zp) / N.zz
            mean = {x: a[x] - lin[x] for x in every}
            sym = {x: lin[x] - pl[x] for x in every}
            lnd = {x: coef * N.zp[x] for x in every}
            na, nn = sq(a, every), sq(n, every)
            gsq.append(na)
            nsq.append(nn)
            for grp, ks in groups.items():
                F2["qk", grp].append(sq(sym, blocks["qk", grp]))
                F2["vo", grp].append(sq(sym, blocks["vo", grp]))
                F2["LN", grp].append(sq(lnd, ks))
                F2["mean", grp].append(sq(mean, ks))
            worst["split"] = max(worst["split"], rel(sum(F2[f, "all"][-1] for f in FAMS), nn))
            worst["parts"] = max(worst["parts"],
                                 math.sqrt(sq({x: mean[x] + sym[x] + lnd[x] - n[x] for x in every}, every) / na))
            worst["sym_outside_qkvo"] = max(worst["sym_outside_qkvo"], math.sqrt(sq(sym, other) / na))
        gsq, nsq = torch.tensor(gsq, dtype=F64), torch.tensor(nsq, dtype=F64)
        F2 = {key: torch.tensor(v, dtype=F64) for key, v in F2.items()}
        nu = (nsq / gsq).sqrt()
        T = float((c * gsq.sqrt()).sum())
        w = c * gsq.sqrt() / T
        dt = torch.stack([torch.linalg.vector_norm(theta - TH[t - 1]) for t in past]) / torch.linalg.vector_norm(theta)
        Nbar, Dbar, M2 = float((w * nu).sum()), float((w * dt).sum()), float((w * nu ** 2).sum())
        fam = {}
        for grp in groups:
            for f in ("qk", "vo"):
                ks = blocks[f, grp]
                gB = torch.tensor([sq(Gd[t - 1], ks) for t in past], dtype=F64)
                den = sq(th, ks)
                dB = torch.tensor([math.sqrt(sq({x: th[x] - W[t - 1][x] for x in ks}, ks) / den) for t in past], dtype=F64)
                fam["%s:%s" % (f, grp)] = family_record(w, gsq, F2[f, grp], gB, dB)
            for f in ("LN", "mean"):
                fam["%s:%s" % (f, grp)] = {"M2": float((w * F2[f, grp] / gsq).sum()),
                                           "nf_over_g": (F2[f, grp] / gsq).sqrt().tolist()}
        sv = {}
        for b in layers:
            for s in "qkvo":
                v = torch.linalg.svdvals(th["%s.%s" % (b, s)]) / torch.linalg.vector_norm(th["%s.%s" % (b, s)])
                sv["%s.%s" % (b, s)] = [float(v.min()), float(v.max())]
        want = parent["rows"]["%g_%d" % (lr0, k)]
        if want["age"] != [k - t for t in past] or len(want["n_over_g"]) != len(past):
            halt("V2 rate %g call %d: ages differ from the parent's" % (lr0, k))
        rec = {"rate": lr0, "k": k, "Nbar": Nbar, "Dbar": Dbar, "Gamma": Nbar / Dbar, "M2": M2,
               "kappa": Nbar / math.sqrt(M2), "T": T, "M2_f": {f: fam[f + ":all"]["M2"] for f in FAMS},
               "families": fam, "singular_values_over_block_norm": sv, "age": [k - t for t in past],
               "n_over_g": nu.tolist(), "d_t": dt.tolist(), "worst": worst,
               "rel_n_over_g": max(rel(u, v) for u, v in zip(nu.tolist(), want["n_over_g"])),
               "rel_Dbar": rel(Dbar, want["factors"]["Dbar"])}
        rows[k] = rec
        RES["rows"]["%g_%d" % (lr0, k)] = rec
        dump()
        log("ROW rate %g call %d | Nbar %.6g Dbar %.6g Gamma %.6g M2 %.6g kappa %.6g | %s | %s" % (
            lr0, k, Nbar, Dbar, rec["Gamma"], M2, rec["kappa"],
            " ".join("M2_%s %.6g" % (f, rec["M2_f"][f]) for f in FAMS),
            " ".join("%s B %.6g D2 %.6g (w %.6g) H %.6g" % (f, fam[f + ":all"]["B"], fam[f + ":all"]["D2"],
                                                           fam[f + ":all"]["D2_w"], fam[f + ":all"]["H"])
                     for f in ("qk", "vo"))))
        for b in layers:
            log("  layer %s | %s | sv/|block| min,max %s" % (
                b, " ".join("M2_%s %.6g" % (f, fam["%s:%s" % (f, b)]["M2"]) for f in FAMS) + " | "
                + " ".join("%s B %.6g D2 %.6g H %.6g" % (f, fam["%s:%s" % (f, b)]["B"], fam["%s:%s" % (f, b)]["D2"],
                                                        fam["%s:%s" % (f, b)]["H"]) for f in ("qk", "vo")),
                " ".join("%s %.3g,%.3g" % (s, *sv["%s.%s" % (b, s)]) for s in "qkvo")))
    return rows


# ------------------------------------------------------------------------------------------------ reading rule
def carriers(dkap, dNbar, DM2, DM2f, dM2f, dfac):
    """contract, Carriers.  DM2, DM2f: differences (fail - fine); dkap, dNbar, dM2f, dfac: log ratios"""
    C = ["kappa"] if dkap > dNbar / 2 else []
    if DM2 > 0:
        for f in FAMS:
            if DM2f[f] > DM2 / 2:
                if f in FAMB:
                    got = ["%s:%s" % (f, x) for x in FACTORS if dfac[f][x] > dM2f[f] / 2]
                    C += got or ["%s:spread" % f]
                else:
                    C.append(f)
    return C


def end_state(C):
    """contract, Stop condition: exactly one end state; C: the carrier lists of calls 22, 52, 97"""
    sets = [tuple(c) for c in C]
    if all(not s for s in sets):
        return "(d) C is empty at all three calls"
    if len(set(sets)) != 1:
        return "(c) C differs between calls: %s" % " ".join("C_%d = {%s}" % (k, " ".join(s)) for k, s in zip(END, sets))
    if len(sets[0]) == 1:
        return "(a) the same single carrier at all three calls: %s" % sets[0][0]
    return "(b) the same set of carriers at all three calls: %s" % " ".join(sets[0])


def reading_selftest():
    z = dict.fromkeys(FAMS, 0.0)
    fac = {"qk": {"B": 0.1, "D2": 0.1, "H": 0.1}, "vo": {"B": 0.2, "D2": 0.1, "H": 1.2}}
    dm = {"qk": 0.3, "vo": 1.5}
    assert carriers(0.0, 1.0, 1.0, dict(z, vo=0.8), dm, fac) == ["vo:H"]
    assert carriers(0.0, 1.0, 1.0, dict(z, qk=0.8), dm, fac) == ["qk:spread"]
    assert carriers(0.6, 1.0, 1.0, dict(z, LN=0.6), dm, fac) == ["kappa", "LN"]
    assert carriers(0.0, 1.0, -1.0, dict(z, mean=0.0), dm, fac) == []
    assert carriers(0.6, 1.0, -1.0, dict(z, vo=-0.2), dm, fac) == ["kappa"]
    assert end_state([["vo:H"]] * 3).startswith("(a)") and end_state([["vo:H", "vo:B"]] * 3).startswith("(b)")
    assert end_state([["vo:H"], [], ["vo:H"]]).startswith("(c)") and end_state([[], [], []]).startswith("(d)")


# ------------------------------------------------------------------------------------------------ main
def main(argv=None):
    global OUT, LOGF
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--in", dest="inp", required=True, help="the parent's run folder (two replays and results.json)")
    ap.add_argument("--out", required=True, help="new folder for log.txt and results.json")
    a = ap.parse_args(argv)
    OUT = a.out
    if os.path.exists(OUT) and (not os.path.isdir(OUT) or os.listdir(OUT)):
        sys.exit("q1r1u3m1u1_null.py: %s exists and is not empty (never written into)" % OUT)
    os.makedirs(OUT, exist_ok=True)
    LOGF = open(os.path.join(OUT, "log.txt"), "w")
    torch.set_num_threads(min(4, torch.get_num_threads()))          # shared login node
    reading_selftest()
    try:
        head = subprocess.run(["git", "-C", BENCH, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    except OSError:
        head = ""
    mods = {n: md5(os.path.join(BENCH, n)) for n in CODE_MD5}
    mods["q1r1u3m1u1_null.py"] = md5(os.path.realpath(__file__))
    RES["provenance"] = {"commit": head or "unknown", "md5": mods, "torch": torch.__version__,
                         "threads": torch.get_num_threads()}
    log("q1.r1.u3.m1.u1 %s | %s | CPU float64 | %s" % (CONTRACT, LABEL, RES["provenance"]))

    # Verification 1: the input md5 values (the two code md5 values were checked at extraction)
    paths = {n: os.path.join(a.inp, n) for n in MD5}
    for n, p in paths.items():
        got = md5(p)
        RES["inputs"][n] = {"path": p, "md5": got}
        log("input %s md5 %s" % (p, got))
        if got != MD5[n]:
            halt("V1 md5 of %s is %s, expected %s" % (p, got, MD5[n]))
    with open(paths["results.json"]) as f:
        parent = json.load(f)
    if parent.get("complete") is not True:
        halt("the parent's results.json is not complete")

    rows, layout = {}, None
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
        rows[r] = analyse(data, names, shapes, parent)

    fails = []
    worst = {"n_over_g": 0.0, "Dbar_record": 0.0, "split": 0.0, "parts_record": 0.0, "sym_outside_qkvo_record": 0.0,
             "BD2H": 0.0, "R_max": 0.0, "kappa_max": 0.0, "identity": 0.0, "parent_delta_Gamma": 0.0}
    for r in RATES:
        for k in READ:
            x, tag = rows[r][k], "rate %g call %d" % (r, k)
            worst["n_over_g"] = max(worst["n_over_g"], x["rel_n_over_g"])
            worst["Dbar_record"] = max(worst["Dbar_record"], x["rel_Dbar"])
            worst["split"] = max(worst["split"], x["worst"]["split"])
            worst["parts_record"] = max(worst["parts_record"], x["worst"]["parts"])
            worst["sym_outside_qkvo_record"] = max(worst["sym_outside_qkvo_record"], x["worst"]["sym_outside_qkvo"])
            worst["kappa_max"] = max(worst["kappa_max"], x["kappa"])
            if not x["rel_n_over_g"] <= TOL_NOG:
                fails.append("V2 %s n_over_g rel %.3g" % (tag, x["rel_n_over_g"]))
            if not x["worst"]["split"] <= TOL_SPLIT:
                fails.append("V3 %s sum of families rel %.3g" % (tag, x["worst"]["split"]))
            if not x["kappa"] <= 1 + TOL_KAP:
                fails.append("V3 %s kappa %.17g" % (tag, x["kappa"]))
            for name, rec in x["families"].items():
                if "B" not in rec:
                    continue
                worst["BD2H"] = max(worst["BD2H"], rec["rel_BD2H"])
                worst["R_max"] = max(worst["R_max"], rec["R"])
                if not rec["rel_BD2H"] <= TOL_SPLIT:
                    fails.append("V3 %s %s B D2 H rel %.3g" % (tag, name, rec["rel_BD2H"]))
                if not rec["R"] <= 1 + TOL_R:
                    fails.append("V3 %s %s R %.17g" % (tag, name, rec["R"]))
                if not all(math.isfinite(rec[y]) and rec[y] > 0 for y in ("M2", "B", "D2", "H")):
                    fails.append("V3 %s %s non-finite or non-positive factor" % (tag, name))
    res_lin, res_nl = Null.worst["lin"], Null.worst["nl"]
    if not (res_lin <= TOL_RES and res_nl <= TOL_RES):
        fails.append("V2 projector residual lin %.3g nl %.3g" % (res_lin, res_nl))

    gaps = {}
    for k in READ:
        F, G = rows[FINE][k], rows[FAIL][k]
        dG, dN = lr(G["Gamma"], F["Gamma"]), lr(G["Nbar"], F["Nbar"])
        dkap, dM2, dD = lr(G["kappa"], F["kappa"]), lr(G["M2"], F["M2"]), lr(G["Dbar"], F["Dbar"])
        e_id = abs(dG - (dkap + 0.5 * dM2 - dD))
        e_par = abs(dG - parent["gaps"][str(k)]["delta"]["Gamma"])
        worst["identity"], worst["parent_delta_Gamma"] = max(worst["identity"], e_id), max(worst["parent_delta_Gamma"], e_par)
        if not e_id <= TOL_ID:
            fails.append("V4 call %d identity %.3g" % (k, e_id))
        if not e_par <= TOL_PARENT:
            fails.append("V4 call %d against the parent's delta Gamma %.3g" % (k, e_par))
        DM2 = G["M2"] - F["M2"]
        DM2f = {f: G["M2_f"][f] - F["M2_f"][f] for f in FAMS}
        dM2f = {f: lr(G["M2_f"][f], F["M2_f"][f]) for f in FAMS}
        dfac = {f: {x: lr(G["families"][f + ":all"][x], F["families"][f + ":all"][x]) for x in FACTORS} for f in FAMB}
        gaps[k] = {"delta_Gamma": dG, "delta_Nbar": dN, "delta_kappa": dkap, "delta_M2": dM2, "delta_Dbar": dD,
                   "Delta_M2": DM2, "Delta_M2_f": DM2f,
                   "share": {f: DM2f[f] / DM2 if DM2 else float("nan") for f in FAMS}, "delta_M2_f": dM2f,
                   "delta_factors": dfac,
                   "delta_D2_w": {f: lr(G["families"][f + ":all"]["D2_w"], F["families"][f + ":all"]["D2_w"]) for f in FAMB},
                   "carry": carriers(dkap, dN, DM2, DM2f, dM2f, dfac), "decides": k in END}
    RES["checks"] = dict(worst, projector_residual_lin=res_lin, projector_residual_nl=res_nl, fails=fails)
    for name in sorted(worst):
        out("check %s: %.3g" % (name, worst[name]))
    out("check projector residuals: lin %.3g nl %.3g (limit %g)" % (res_lin, res_nl, TOL_RES))
    dump()
    if fails:
        halt("verification failed (%d; first: %s); no end state" % (len(fails), "; ".join(fails[:4])))

    RES["gaps"] = {str(k): g for k, g in gaps.items()}
    for k in READ:
        g = gaps[k]
        out("call %d%s: delta_Gamma %.6g delta_Nbar %.6g delta_kappa %.6g delta_M2 %.6g delta_Dbar %.6g | Delta_M2 %.6g "
            "shares %s | %s | carry: %s" % (
                k, "" if k in END else " (record only)", g["delta_Gamma"], g["delta_Nbar"], g["delta_kappa"],
                g["delta_M2"], g["delta_Dbar"], g["Delta_M2"],
                " ".join("%s %.6g" % (f, g["share"][f]) for f in FAMS),
                " ".join("%s: d_M2 %.6g d_B %.6g d_D2 %.6g (w %.6g) d_H %.6g" % (
                    f, g["delta_M2_f"][f], g["delta_factors"][f]["B"], g["delta_factors"][f]["D2"], g["delta_D2_w"][f],
                    g["delta_factors"][f]["H"]) for f in FAMB),
                " ".join(g["carry"]) or "none"))
    for k in READ:                                                  # the keys predict_score.py reads
        g = gaps[k]
        out("Q1R1U3M1U1_DLNKAP_%d = %.6g" % (k, g["delta_kappa"]))
        for f in ("qk", "vo", "LN"):
            out("Q1R1U3M1U1_SH%s_%d = %.6g" % (f.upper(), k, g["share"][f]))
        for f in FAMB:
            for x in FACTORS:
                out("Q1R1U3M1U1_DLN%s%s_%d = %.6g" % (x, f.upper(), k, g["delta_factors"][f][x]))
    RES["end_state"] = end_state([gaps[k]["carry"] for k in END])
    RES["seconds"] = time.time() - T0
    RES["complete"] = True
    dump()
    out("Q1R1U3M1U1 END STATE: %s" % RES["end_state"])
    log("done in %.1f s" % (time.time() - T0))
    out("Q1R1U3M1U1 OK")
    LOGF.close()


if __name__ == "__main__":
    main()
