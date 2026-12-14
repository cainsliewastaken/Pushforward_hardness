#!/usr/bin/env python
"""q1r1u2u2_mr.py -- q1.r1.u2.u2 (contract bs_optimizer/theory/inbox/q1.r1.u2.u2.md).  MEASURE-ONLY: nothing is stepped,
scored or line-searched.

Is -G_D^+ on SOAP's m unsolved by CG 250 on MSE because b keeps a null part, or because of CG's iterate?  On q1.r1.u2's saved
right-hand sides (seed 6) at q1.r1's saved states, float64, TF32 off, G products by stepgap.Gv on D (1024, seed 43006):
  P' : q1r1u2_cg.py's limit_projection (by ast, unchanged) with lin_proj replaced by (remove E) o lin_proj, so that E is out
       of its `base` BEFORE theta_S is orthogonalised against it (contract D1).  E = {every row of emb + c, every row of pos - c,
       c of zero feature mean}; the orthogonal projection onto E in closed form: coefficient c = (sum emb rows - sum pos rows,
       feature mean removed) / (V + T), emb rows get c, pos rows get -c.
  b* = P' (saved Pinfm b) at all 7 states; g* = P' (saved g_D) at the failing run's calls 52 and 97.
  One solve each: the recursion of q1r1u2_cg.py's cg (M = identity) with minimal-residual smoothing beside it,
       s <- s + eta (r - s), y <- y + eta (u - y), eta = -s.(r - s)/|r - s|^2, s = r and y = u at the start.
  True residual |G y + b|/|b| every 125 iterations; stop at the first such check <= 0.2 at degree >= 250, else degree 2000.
  [truncation: minimum-residual iterate, Krylov degree <= 2000, no reorthogonalisation]; G is [order 1 Gauss-Newton on 1024
  sequences].
Env: YOUT, YDEV, YLOSS=mse, YSEED=6 (required); YBENCH (bench modules; default this file's directory); YIN (q1.r1.u2's seed-6
folder; default $SCRATCH/hn_logs/bso_q1r1u2/s6); YSTATES (q1.r1's states folder; default $SCRATCH/hn_logs/bso_q1r1/s6/states).
argv[1]: smoke | run.  smoke: state (failing run, call 52), b* and g*, D of 64 sequences, 20 iterations, one true-residual
check; Verification 2 and 3; Verification 1 skipped (the CPU draw differs); no number is read.
Exit: 0; 8 a check failed or a non-finite value ("Q1R1U2U2 INVESTIGATE: ..."; code or arithmetic fault, nothing is read).
"""
import ast
import hashlib
import json
import math
import os
import subprocess
import sys
import time

MODE = sys.argv[1] if len(sys.argv) > 1 else ""
if MODE not in ("smoke", "run"):
    sys.exit("usage: q1r1u2u2_mr.py smoke|run")
for _v in ("YOUT", "YDEV", "YLOSS", "YSEED"):
    if _v not in os.environ:
        sys.exit("q1r1u2u2_mr.py: %s must be set" % _v)
if os.environ["YLOSS"] != "mse" or os.environ["YSEED"] != "6":
    sys.exit("q1r1u2u2_mr.py: YLOSS=mse and YSEED=6 only")

import torch  # noqa: E402

HERE = os.path.dirname(os.path.realpath(__file__))
BENCH = os.path.realpath(os.environ.get("YBENCH", HERE))
sys.path.insert(0, BENCH)
import yardstick_seq as ys  # noqa: E402
import stepgap as sg  # noqa: E402

if os.environ["YDEV"] != ys.DEV:
    sys.exit("q1r1u2u2_mr.py: YDEV=%s but the device picked is %s" % (os.environ["YDEV"], ys.DEV))

DEV, F64, SEED = ys.DEV, torch.float64, ys.SEED
SMOKE = MODE == "smoke"
if not SMOKE and DEV != "cuda":
    sys.exit("q1r1u2u2_mr.py: run mode needs the GPU (the contract's set D is the GPU draw)")
OUT = os.environ["YOUT"]
IN = os.environ.get("YIN") or os.path.join(os.environ["SCRATCH"], "hn_logs/bso_q1r1u2/s6")
STATES = os.environ.get("YSTATES") or os.path.join(os.environ["SCRATCH"], "hn_logs/bso_q1r1/s6/states")
T0 = time.time()

PINS = {"q1r1_parts.py": "08d00e330905c9ba1e2d3db11f290a84", "e9r_rounds.py": "36cef7cb9dc64849226f6f9b4e9ee940",
        "q1r1u2_cg.py": "15ca0f468ec8c73ec344c096c85be569"}
RESULTS_MD5 = "9d69a6b9d1ea4b6f232466de145a8757"
FINE, FAIL = 0.025, 0.03
STATE_MD5 = {(FINE, 22): "39cda99f3d75aa278cdfebda0e4a1b7d", (FINE, 37): "993ffff954099e6fb30ed9dae2fe4db9",
             (FINE, 52): "27dc1416f52c2bf15999b27b5c1ce854", (FINE, 97): "5d78241b34428cd2775378d43cb6e564",
             (FAIL, 22): "b308614897f45d496af59bf5eb33f6ca", (FAIL, 52): "3cb1bd4458c01a91e6310aceb97a0769",
             (FAIL, 97): "9cd52d55c0a46bdfd59b90d3fb054260"}
VEC_MD5 = {(FINE, 22): "ddac84929397e0e583a62c37cc990170", (FINE, 37): "042dfb991cb962803cf415eeae7b2735",
           (FINE, 52): "9e79f7483bcaf89e377aa83edca37d2c", (FINE, 97): "b2e31baa75859b1344b0121645d2360d",
           (FAIL, 22): "ec353d0d507c2e819a93a6f68f51d985", (FAIL, 52): "c3460aa54be69a290812b6d1b5ce6b86",
           (FAIL, 97): "26bee3a7a36853c1e5913b4103bff3d4"}
# the failing run's calls with a g* solve first, so that Verification 1 is checked before the long solves
ORDER = [(FAIL, 52), (FAIL, 97), (FAIL, 22), (FINE, 22), (FINE, 37), (FINE, 52), (FINE, 97)]
GSTAR = [(FAIL, 52), (FAIL, 97)]
N_SET = 64 if SMOKE else 1024
DEG = 20 if SMOKE else 2000
EVERY = 20 if SMOKE else 125
MIN_STOP, SNAP, ACCEPT, FLAT = 250, 250, 0.2, 0.9
V1_J, V1_REL, NULL_REL, V2_STEP, V2_OUT, V3_REL, MONO_REL, GAP = 20, 1e-6, 1e-12, 1e-2, 1e-10, 3e-3, 1e-12, 1.5
LABEL = ("1 seed (6), MSE, 7 states, single problem (synthetic teacher-sequence bench), preliminary, per state only; "
         "[truncation: minimum residual, degree <= %d, no reorthogonalisation]; [order 1 Gauss-Newton on %d sequences]%s"
         % (DEG, N_SET, "; SMOKE, no number is read" if SMOKE else ""))
RES = {"labels": LABEL, "task": "q1.r1.u2.u2", "mode": MODE, "seed": SEED, "complete": False, "flags": [], "states": [],
       "inputs": {}, "settings": {"N_D": N_SET, "seed_D": 43000 + SEED, "degree": DEG, "check_every": EVERY,
                                  "min_stop": MIN_STOP, "accept": ACCEPT, "in_dir": IN, "states_dir": STATES, "device": DEV,
                                  "torch": torch.__version__}}


def log(s):
    print("[%7.1fs] %s" % (time.time() - T0, s), flush=True)


def dump():
    tmp = os.path.join(OUT, "results.json.tmp")
    with open(tmp, "w") as f:
        json.dump(RES, f, indent=1, default=str)
    os.replace(tmp, os.path.join(OUT, "results.json"))


def halt(why):
    """a failed check is a code or arithmetic fault: nothing is read"""
    RES["flags"].append(why)
    dump()
    print("Q1R1U2U2 INVESTIGATE: " + why, flush=True)
    sys.exit(8)


def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def pinned(path, want):
    got = md5(path)
    if got != want:
        halt("input md5 %s: %s != pinned %s" % (path, got, want))
    RES["inputs"][path] = got
    return path


def extract(name, funcs, consts, ns):
    """the named top-level functions and assignments of bench/<name>, verbatim by ast, executed in ns (the module is not run)"""
    path = pinned(os.path.join(BENCH, name), PINS[name])
    with open(path) as f:
        body = ast.parse(f.read()).body
    keep, seen = [], []
    for n in body:
        if isinstance(n, ast.FunctionDef) and n.name in funcs:
            keep.append(n)
            seen.append(n.name)
        elif isinstance(n, ast.Assign) and len(n.targets) == 1:
            t = n.targets[0]
            names = [e.id for e in (t.elts if isinstance(t, ast.Tuple) else [t]) if isinstance(e, ast.Name)]
            if names and all(x in consts for x in names):
                keep.append(n)
                seen.extend(names)
    if sorted(seen) != sorted(funcs + consts):
        halt("%s: expected each of %s once, found %s" % (name, funcs + consts, seen))
    exec(compile(ast.Module(body=keep, type_ignores=[]), path, "exec"), ns)
    log("%s md5 %s: taken verbatim: %s" % (name, PINS[name], " ".join(funcs + consts)))
    return ns


# ------------------------------------------------------------------------------------------------ the exchange family E
def exch_coef(a):
    """c with proj_E(a) = (emb rows c, pos rows -c): (sum of emb rows - sum of pos rows), feature mean removed, / (V + T)"""
    c = a["emb"].sum(0) - a["pos"].sum(0)
    return (c - c.mean()) / (a["emb"].shape[0] + a["pos"].shape[0])


def remove_exch(a):
    c = exch_coef(a)
    x = dict(a)
    x["emb"] = a["emb"] - c[None, :]
    x["pos"] = a["pos"] + c[None, :]
    return x


def exch_norm(a):
    """|E^T a|: the norm of the orthogonal projection of a onto E"""
    return float(exch_coef(a).norm()) * math.sqrt(a["emb"].shape[0] + a["pos"].shape[0])


NS = {"torch": torch, "math": math, "F64": F64, "ys": ys, "sg": sg, "DEV": DEV, "halt": halt}
extract("q1r1_parts.py", ["lin_proj", "to64", "add", "norm"], [], NS)
lin_proj0, to64, add, norm = NS["lin_proj"], NS["to64"], NS["add"], NS["norm"]
NS["pair_columns"] = extract("e9r_rounds.py", ["pair_columns"], [], {"torch": torch, "F64": F64})["pair_columns"]
# limit_projection resolves lin_proj in NS when called: its `base` then removes E together with the linear list
NS["lin_proj"] = lambda a: remove_exch(lin_proj0(a))
limit_projection = extract("q1r1u2_cg.py", ["limit_projection"], ["CUT"], NS)["limit_projection"]


def theta_s(th):
    """theta_S: theta on the set S of limit_projection, zero elsewhere"""
    S = [k for k in th if k in ("emb", "pos") or k.split(".")[-1] in ("o", "w2", "c2")]
    return {k: (th[k] if k in S else torch.zeros_like(th[k])) for k in th}


# ------------------------------------------------------------------------------------------------ CG with smoothing
def solve(op, b, degree, every, accept, min_stop, snap, on_r=None):
    """op(y) = -b from 0.  CG as q1r1u2_cg.cg (M = identity) giving u_j, r_j = -(op u_j + b); beside it the minimal-residual
    smoothing s, y.  Returns (record, {"y": last, "y250": y at degree snap or None}).  on_r(j, |r_j|) after iteration j."""
    u = {k: torch.zeros_like(v) for k, v in b.items()}
    y = {k: torch.zeros_like(v) for k, v in b.items()}
    r = {k: -v for k, v in b.items()}
    s = {k: v.clone() for k, v in r.items()}
    q = {k: v.clone() for k, v in r.items()}
    rz = r0 = sg.dot(r, r)
    nb = math.sqrt(r0)
    alpha, beta, rnorm, snorm = [], [], [nb], [nb]
    true, stop, y_snap = {}, "degree", None

    def true_res():
        Gy = op(y)
        return math.sqrt(sum(float(((Gy[k] + b[k]) ** 2).sum()) for k in b) / r0)
    for it in range(1, degree + 1):
        Gq = op(q)
        qGq = sg.dot(q, Gq)
        if not math.isfinite(qGq):
            halt("non-finite q^T G q at CG iteration %d" % it)
        if qGq <= 0:
            stop = "q^T G q <= 0 at iteration %d" % it
            break
        al = rz / qGq
        u = sg.axpy(al, q, u)
        r = sg.axpy(-al, Gq, r)
        rn = sg.dot(r, r)
        if not math.isfinite(rn):
            halt("non-finite |r|^2 at CG iteration %d" % it)
        diff = {k: r[k] - s[k] for k in r}
        dd = sg.dot(diff, diff)
        if dd > 0:
            eta = -sg.dot(s, diff) / dd
            s = sg.axpy(eta, diff, s)
            y = sg.axpy(eta, {k: u[k] - y[k] for k in u}, y)
        sn = math.sqrt(sg.dot(s, s))
        if not sn <= snorm[-1] * (1.0 + MONO_REL):                                          # Verification 4
            halt("|s_j| is not non-increasing at iteration %d (%.17g after %.17g)" % (it, sn, snorm[-1]))
        alpha.append(al)
        beta.append(rn / rz)
        rnorm.append(math.sqrt(rn))
        snorm.append(sn)
        if on_r is not None:
            on_r(it, rnorm[-1])
        if it == snap:
            y_snap = {k: v.clone() for k, v in y.items()}
        if it % every == 0:
            true[it] = true_res()
            if true[it] <= accept and it >= min_stop:
                stop = "accepted"
                break
        if rn <= 0:
            stop = "|r|^2 = 0 at iteration %d" % it
            break
        q = sg.axpy(rn / rz, q, r)
        rz = rn
    k = len(alpha)
    if k == 0:
        halt("CG made no iteration")
    if k not in true:
        true[k] = true_res()
    if not all(math.isfinite(v) for v in true.values()):
        halt("non-finite true residual")
    gaps = {str(i): true[i] / (snorm[i] / nb) for i in sorted(true)
            if not (snorm[i] / nb / GAP <= true[i] <= snorm[i] / nb * GAP)}
    rec = {"degree": k, "stopped": stop, "r0": r0, "alpha": alpha, "beta": beta, "r_norm": rnorm, "s_norm": snorm,
           "residual_true": {str(i): v for i, v in sorted(true.items())},
           "residual_smoothed": {str(i): snorm[i] / nb for i in sorted(true)}, "gap_records": gaps}
    return rec, {"y": y, "y250": y_snap}


# ------------------------------------------------------------------------------------------------ reading rule
def classify(rec):
    true = {int(i): v for i, v in rec["residual_true"].items()}
    if min(true.values()) <= ACCEPT:
        return "solved"
    if rec["degree"] < 2000:                  # breakdown of the recursion before the stated degree: unsolved, not flat/falling
        return "stopped"
    return "flat" if true[2000] > FLAT * true[1000] else "falling"


def read_rule(states):
    """states: list of {rate, k, class: {rhs name: class}}"""
    solved = [(s["rate"], s["k"]) for s in states if s["class"]["bstar"] == "solved"]
    fine, fail = sorted(k for r, k in solved if r == FINE), sorted(k for r, k in solved if r == FAIL)
    n = len(solved)
    if n == 7:
        ans = "iterate"
    elif n == 0:
        ans = "open"
    else:
        ans = "iterate where solved, open elsewhere (solved: fine run calls %s; failing run calls %s)" % (fine, fail)
    return {"answer": ans, "NSOLVED": n, "NSOLVED_FINE": len(fine), "NSOLVED_FAIL": len(fail),
            "NGD": sum(s["class"].get("gstar") == "solved" for s in states),
            "per_state": {"r%g_k%d" % (s["rate"], s["k"]): s["class"] for s in states}}


def selftest():
    """the recursion, its smoothing (D3, D2), the projection onto E and the reading rule on built inputs"""
    g = torch.Generator().manual_seed(3)
    ev = torch.logspace(-3, 0, 8, dtype=F64)
    b = {"x": torch.randn(8, dtype=F64, generator=g)}
    rec, _ = solve(lambda v: {"x": ev * v["x"]}, b, 6, 2, 0.0, 99, 4)
    for k in range(1, 7):                                       # D3: |s_k|^-2 = sum_{j<=k} |r_j|^-2
        want = 1.0 / math.sqrt(sum(x ** -2 for x in rec["r_norm"][:k + 1]))
        assert abs(rec["s_norm"][k] / want - 1.0) < 1e-6, (k, rec["s_norm"][k], want)
    for i, v in rec["residual_true"].items():                   # y is the iterate whose residual is s
        assert abs(v / rec["residual_smoothed"][i] - 1.0) < 1e-6, (i, v, rec["residual_smoothed"][i])
    ev0 = ev.clone()
    ev0[0] = 0.0
    b0 = abs(float(b["x"][0])) / float(b["x"].norm())
    rec, _ = solve(lambda v: {"x": ev0 * v["x"]}, b, 7, 1, 0.0, 99, 4)
    assert all(v >= b0 * (1 - 1e-8) for v in rec["residual_true"].values()), (b0, rec["residual_true"])      # D2
    a = {"emb": torch.randn(5, 4, dtype=F64, generator=g), "pos": torch.randn(3, 4, dtype=F64, generator=g)}
    c = torch.randn(4, dtype=F64, generator=g)
    c -= c.mean()
    p = remove_exch(a)
    assert exch_norm(p) < 1e-12 and norm(add(remove_exch(p), p, -1.0)) < 1e-12
    assert abs(float((p["emb"] * c).sum() - (p["pos"] * c).sum())) < 1e-12
    fm = torch.ones(1, 4, dtype=F64)                            # a feature-mean exchange is not in E: left alone
    assert exch_norm({"emb": fm.expand(5, 4).clone(), "pos": -fm.expand(3, 4).clone()}) < 1e-12

    def st(rate, k, cb, cg=None):
        return {"rate": rate, "k": k, "class": dict({"bstar": cb}, **({"gstar": cg} if cg else {}))}
    all7 = [st(r, k, "solved", "solved" if (r, k) in GSTAR else None) for r, k in ORDER]
    v = read_rule(all7)
    assert (v["answer"], v["NSOLVED"], v["NSOLVED_FINE"], v["NSOLVED_FAIL"], v["NGD"]) == ("iterate", 7, 4, 3, 2), v
    assert read_rule([st(r, k, "flat") for r, k in ORDER])["answer"] == "open"
    v = read_rule([st(r, k, "solved" if r == FINE else "falling") for r, k in ORDER])
    assert v["answer"].startswith("iterate where solved") and (v["NSOLVED_FINE"], v["NSOLVED_FAIL"]) == (4, 0), v
    assert classify({"degree": 2000, "residual_true": {"1000": 1.0, "2000": 0.95}}) == "flat"
    assert classify({"degree": 2000, "residual_true": {"1000": 1.0, "2000": 0.8}}) == "falling"
    assert classify({"degree": 40, "residual_true": {"40": 0.5}}) == "stopped"
    assert classify({"degree": 250, "residual_true": {"125": 0.3, "250": 0.1}}) == "solved"
    log("self-test OK (CG with smoothing: D3 and D2; projection onto E; reading rule)")


# ------------------------------------------------------------------------------------------------ one state
def null_shares(x, ts):
    nx = norm(x)
    return exch_norm(x) / nx, abs(sg.dot(ts, x)) / (norm(ts) * nx)


def one_state(rate, k, xD, logged):
    t = time.time()
    tag = "s%d_r%g_k%d" % (SEED, rate, k)
    st = torch.load(pinned(os.path.join(STATES, tag + ".pt"), STATE_MD5[(rate, k)]), map_location=DEV, weights_only=False)
    if st["rate"] != rate or st["k"] != k:
        halt("state %s holds rate %s call %s" % (tag, st["rate"], st["k"]))
    th = to64(st["th"])
    vec = torch.load(pinned(os.path.join(IN, "vectors", tag + ".pt"), VEC_MD5[(rate, k)]), map_location=DEV)
    pm, gD = vec["Pinfm"]["b"], vec["gD"]["b"]
    rec = {"rate": rate, "k": k, "class": {}, "solves": {}}
    project, rec["pinf"] = limit_projection(th)                 # P' : E is inside its base
    ts = theta_s(th)
    rhs = {}
    if (rate, k) in GSTAR:
        rhs["gstar"] = project(gD)
    rhs["bstar"] = project(pm)
    rec["gD_exch_share"] = exch_norm(gD) / norm(gD)
    if not rec["gD_exch_share"] <= NULL_REL:                                                        # Verification 2
        halt("|E^T g_D|/|g_D| = %.3g > %g at rate %g call %d" % (rec["gD_exch_share"], NULL_REL, rate, k))
    rec["null_shares"] = {}
    for name, x in rhs.items():
        e, s = null_shares(x, ts)
        rec["null_shares"][name] = {"exch": e, "theta_S": s}
        if not (e <= NULL_REL and s <= NULL_REL):                                                   # Verification 2
            halt("%s keeps E or theta_S at rate %g call %d (%.3g, %.3g > %g)" % (name, rate, k, e, s, NULL_REL))
    # one direction of E, a step of 1e-2 |theta|: the outputs do not move
    c = torch.randn(ys.D, dtype=F64, generator=torch.Generator().manual_seed(11)).to(DEV)
    c -= c.mean()
    h = V2_STEP * norm(th) / (float(c.norm()) * math.sqrt(ys.V + ys.T))
    th2 = dict(th, emb=th["emb"] + h * c[None, :], pos=th["pos"] - h * c[None, :])
    with torch.no_grad():
        z = ys.fwd(th, xD[:64])
        rec["exch_step_output_rel"] = float((ys.fwd(th2, xD[:64]) - z).norm() / z.norm())
    if not rec["exch_step_output_rel"] <= V2_OUT:                                                   # Verification 2
        halt("a step along E changes the outputs by %.3g > %g at rate %g call %d"
             % (rec["exch_step_output_rel"], V2_OUT, rate, k))
    rec["bstar_minus_Pinfm_rel"] = norm(add(rhs["bstar"], pm, -1.0)) / norm(pm)
    if not rec["bstar_minus_Pinfm_rel"] <= V3_REL:                                                  # Verification 3
        halt("|b* - P_inf m|/|P_inf m| = %.3g > %g at rate %g call %d" % (rec["bstar_minus_Pinfm_rel"], V3_REL, rate, k))
    log("rate %g call %d: |b*-b|/|b| %.3e, |E^T g_D|/|g_D| %.1e, step along E moves outputs by %.1e, shares %s"
        % (rate, k, rec["bstar_minus_Pinfm_rel"], rec["gD_exch_share"], rec["exch_step_output_rel"],
           " ".join("%s: E %.1e theta_S %.1e" % (n, v["exch"], v["theta_S"]) for n, v in rec["null_shares"].items())))
    RES["states"].append(rec)
    op = lambda v: sg.Gv(th, xD, v)  # noqa: E731
    saved = {}
    for name, x in rhs.items():
        t1 = time.time()
        on_r, v1 = None, {"max_rel": None, "checked": 0}
        if name == "gstar" and not SMOKE:                                                           # Verification 1
            want = logged[(rate, k)]["solves"]["gD"]["r_norm"]

            def check(j, rn, want=want, v1=v1):
                if j > V1_J:
                    return
                for i, got in ((0, norm(x)), (1, rn)) if j == 1 else ((j, rn),):
                    rel = abs(got / want[i] - 1.0)
                    v1["max_rel"] = rel if v1["max_rel"] is None else max(v1["max_rel"], rel)
                    v1["checked"] += 1
                    if not rel <= V1_REL:
                        halt("|r_%d| of g* differs from q1.r1.u2's g_D at rate %g call %d (rel %.3g > %g)"
                             % (i, rate, k, rel, V1_REL))
            on_r = check
        s, ys_out = solve(op, x, DEG, EVERY, ACCEPT, MIN_STOP, SNAP, on_r)
        if on_r is not None:
            if v1["checked"] != V1_J + 1:
                halt("Verification 1 compared %d values, expected %d" % (v1["checked"], V1_J + 1))
            s["verification1_max_rel"] = v1["max_rel"]
            log("  Verification 1: |r_j| j<=%d against q1.r1.u2's g_D: max rel %.2e" % (V1_J, v1["max_rel"]))
        y = ys_out["y"]
        ny = norm(y)
        s["exch_share_y"] = exch_norm(y) / ny if ny > 0 else 0.0
        s["seconds"] = time.time() - t1
        rec["solves"][name] = s
        rec["class"][name] = classify(s)
        saved[name] = {"b": {n: v.cpu() for n, v in x.items()}, "y": {n: v.cpu() for n, v in y.items()},
                       "y250": None if ys_out["y250"] is None else {n: v.cpu() for n, v in ys_out["y250"].items()}}
        torch.save(saved, os.path.join(OUT, "vectors", tag + ".pt"))
        dump()                                                                                      # after every solve
        log("  %-5s: degree %d (%s), true residual %s, %s, |E^T y|/|y| %.1e [%.0fs]"
            % (name, s["degree"], s["stopped"], " ".join("@%s %.4g" % kv for kv in s["residual_true"].items()),
               "not read (smoke)" if SMOKE else rec["class"][name], s["exch_share_y"], s["seconds"]))
        if s["gap_records"]:
            log("  record: %s true residual differs from |s|/|b| by more than a factor %g at %s (only true residuals are read)"
                % (name, GAP, s["gap_records"]))
    rec["seconds"] = time.time() - t
    dump()


# ------------------------------------------------------------------------------------------------ main
def main():
    if ys.LOSS != "mse" or SEED != 6:
        sys.exit("q1r1u2u2_mr.py: MSE, seed 6 only")
    os.makedirs(os.path.join(OUT, "vectors"), exist_ok=True)
    try:
        head = subprocess.run(["git", "-C", BENCH, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    except OSError as e:
        head = "unknown (%s)" % e
    mods = [ys, sg] + [sys.modules[n] for n in ("diag", "series", "bso")]
    RES["provenance"] = {"commit": head or "unknown",
                         "md5": {os.path.realpath(x.__file__): md5(x.__file__) for x in mods}}
    RES["provenance"]["md5"][os.path.realpath(__file__)] = md5(__file__)
    for f, h in sorted(RES["provenance"]["md5"].items()):
        log("import md5 %s  %s" % (h, f))
    log("q1.r1.u2.u2 %s: commit %s device %s%s torch %s; %s" % (MODE, RES["provenance"]["commit"], DEV,
        " (%s)" % torch.cuda.get_device_name(0) if DEV == "cuda" else "", torch.__version__, LABEL))
    torch.backends.cuda.matmul.allow_tf32 = False                                       # before the draw, as q1r1u2_cg
    selftest()
    rj = json.load(open(pinned(os.path.join(IN, "results.json"), RESULTS_MD5)))
    logged = {(x["rate"], x["k"]): x for x in rj["states"]}
    if sorted(logged) != sorted(ORDER) or not rj["complete"]:
        halt("q1.r1.u2's results.json is not the complete run over the seven states: %s" % sorted(logged))
    xD, _ = ys.draw(N_SET, torch.Generator(device=DEV).manual_seed(43000 + SEED))
    if DEV == "cuda":
        torch.cuda.reset_peak_memory_stats()
    for rate, k in ([(FAIL, 52)] if SMOKE else ORDER):
        one_state(rate, k, xD, logged)
    if DEV == "cuda":
        RES["peak_GPU_MiB"] = torch.cuda.max_memory_allocated() / 2 ** 20
        log("peak GPU memory %.0f MiB (stated limit 4000)" % RES["peak_GPU_MiB"])
    RES["seconds"] = time.time() - T0
    if SMOKE:
        RES["complete"] = True
        dump()
        log("smoke done in %.0f s: no number is read" % RES["seconds"])
        return

    v = read_rule(RES["states"])
    RES["reading"] = v
    print("\nPer state (true residual |G y + b|/|b|; '-' = no check at that degree)")
    print("%-6s %-5s %-6s %-7s %-10s %-10s %-10s %-10s %-10s %-10s %s"
          % ("rate", "call", "rhs", "degree", "@125", "@250", "@500", "@1000", "last", "|E^Ty|/|y|", "class"))
    for s in sorted(RES["states"], key=lambda s: (s["rate"], s["k"])):
        for name, q in s["solves"].items():
            t = q["residual_true"]
            print("%-6g %-5d %-6s %-7d %-10s %-10s %-10s %-10s %-10.4g %-10.1e %s"
                  % ((s["rate"], s["k"], name, q["degree"])
                     + tuple("%.4g" % t[d] if d in t else "-" for d in ("125", "250", "500", "1000"))
                     + (t[str(q["degree"])], q["exch_share_y"], s["class"][name])))
    print("")
    log("VERDICT: %s" % v["answer"])
    RES["complete"] = True
    dump()
    # the contract's keys: column 0, one number each (node/predict_score.py takes the last number after the key)
    print("Q1R1U2U2_NSOLVED = %d" % v["NSOLVED"])
    print("Q1R1U2U2_NSOLVED_FINE = %d" % v["NSOLVED_FINE"])
    print("Q1R1U2U2_NSOLVED_FAIL = %d" % v["NSOLVED_FAIL"])
    print("Q1R1U2U2_NGD = %d" % v["NGD"], flush=True)
    log("done in %.0f s; flags %s" % (RES["seconds"], RES["flags"] or "none"))


if __name__ == "__main__":
    main()
