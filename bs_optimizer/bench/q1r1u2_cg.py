#!/usr/bin/env python
"""q1r1u2_cg.py -- q1.r1.u2 (contract bs_optimizer/theory/inbox/q1.r1.u2.md).  MEASURE-ONLY: nothing is stepped or scored.

Why is -G_D^+ on SOAP's m not solved on MSE, and -G_D^+ g_D unsolved only in the failing run?  On q1.r1's saved seed-6 states:
  m by soap_parts and P_6 by make_project (q1r1_parts.py, taken by ast unchanged); G products by stepgap.Gv; float64, TF32 off.
  P_inf: the projection onto the complement of the span of the same null set, solved directly [exact for this span, up to the
  SVD cut 1e-10 sigma_max]: mean directions of emb, pos, w1, w2, c2, head as in q1r1's lin_proj; per block and pair (q,k),
  (v,o) a dense SVD of [mean, symmetry tangent] columns (e9r_rounds.pair_columns, by ast); then the LayerNorm scale direction
  theta_S orthogonalised against those and removed.
  Three solves of G_D u = -b per state, b = P_6 m, P_inf m, g_D: the recursion of stepgap.cg with M = identity [truncation:
  CG CGIT], saving alpha_j, beta_j, |r_j| and the true residual at 64 and CGIT.
  Readings: R = true residual at CGIT; delta6 = |P_6 m - P_inf m| / |P_inf m|; Ritz values and weights of the Lanczos matrix
  built from alpha, beta (tb_u2_ritz.quadrature, by ast, plus its own weights); kappa = theta_max * sum_j alpha_j |r_{j-1}|^2
  / |b|^2; the weight of b on Ritz values below 1e-3 .. 1e-6 theta_max; rho = sum_j alpha_j |r_{j-1}|^2 / (2 L_D).
  [truncation: Krylov degree CGIT without reorthogonalisation; kappa and the weights are quadrature estimates, lower bounds for
  kappa only in exact arithmetic]
Smoke and Verification 1: the states were saved by a GPU replay with TF32 matmuls (st["tf32"]); soap_parts repeats that
arithmetic on the GPU (q1.r1: rebuild 2e-6), a CPU cannot (rebuild 0.04-0.07 in float32; with TF32 rounding emulated on the
CPU 0.002-0.005, so the gap is arithmetic).  The smoke therefore REPORTS the rebuild and ENFORCES the share comparison, which
does not depend on the draw (CPU against q1.r1: 5e-6): the reverse of the contract's smoke wording.  The run enforces both at
every state.
Env: YOUT, YDEV, YLOSS=mse, YSEED=6 (required); YBENCH (bench modules; default this file's directory); YIN (q1.r1's seed-6
folder; default $SCRATCH/hn_logs/bso_q1r1/s6).  argv[1]: smoke | run.
Exit: 0; 8 a check failed or a non-finite value ("Q1R1U2 INVESTIGATE: ..."; code or arithmetic fault, nothing is read).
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
    sys.exit("usage: q1r1u2_cg.py smoke|run")
for _v in ("YOUT", "YDEV", "YLOSS", "YSEED"):
    if _v not in os.environ:
        sys.exit("q1r1u2_cg.py: %s must be set" % _v)
if os.environ["YLOSS"] != "mse" or os.environ["YSEED"] != "6":
    sys.exit("q1r1u2_cg.py: YLOSS=mse and YSEED=6 only")

import numpy as np  # noqa: E402
import torch  # noqa: E402

HERE = os.path.dirname(os.path.realpath(__file__))
BENCH = os.path.realpath(os.environ.get("YBENCH", HERE))
sys.path.insert(0, BENCH)
import yardstick_seq as ys  # noqa: E402
import stepgap as sg  # noqa: E402
from diag import soap_rot  # noqa: E402

if os.environ["YDEV"] != ys.DEV:
    sys.exit("q1r1u2_cg.py: YDEV=%s but the device picked is %s" % (os.environ["YDEV"], ys.DEV))

DEV, F64, SEED = ys.DEV, torch.float64, ys.SEED
SMOKE = MODE == "smoke"
if not SMOKE and DEV != "cuda":
    sys.exit("q1r1u2_cg.py: run mode needs the GPU (the contract's scoring set D is the GPU draw)")
OUT = os.environ["YOUT"]
IN = os.environ.get("YIN") or os.path.join(os.environ["SCRATCH"], "hn_logs/bso_q1r1/s6")
T0 = time.time()

PINS = {"q1r1_parts.py": "08d00e330905c9ba1e2d3db11f290a84", "e9r_rounds.py": "36cef7cb9dc64849226f6f9b4e9ee940",
        "tb_u2_ritz.py": "744fa391472d08fefb2cf32cfea9f425"}
RESULTS_MD5 = "e2ce23455da2f4e7edee009258877378"
STATE_MD5 = {(0.025, 22): "39cda99f3d75aa278cdfebda0e4a1b7d", (0.025, 37): "993ffff954099e6fb30ed9dae2fe4db9",
             (0.025, 52): "27dc1416f52c2bf15999b27b5c1ce854", (0.025, 97): "5d78241b34428cd2775378d43cb6e564",
             (0.03, 22): "b308614897f45d496af59bf5eb33f6ca", (0.03, 52): "3cb1bd4458c01a91e6310aceb97a0769",
             (0.03, 97): "9cd52d55c0a46bdfd59b90d3fb054260"}
FINE, FAIL = 0.025, 0.03
MATCHED = (22, 52, 97)
ORDER = [(FINE, 22), (FAIL, 22), (FINE, 52), (FAIL, 52), (FINE, 97), (FAIL, 97), (FINE, 37)]
N_SET = 64 if SMOKE else 1024
CGIT = 10 if SMOKE else 250
SNAP1 = min(64, CGIT)
CUT = 1e-10
REBUILD_REL, SHARE_REL, NULL_REL, CG_ACCEPT, RHO_MAX = 1e-3, 1e-3, 1e-8, 0.2, 1.0
WEIGHT_CUTS = (1e-3, 1e-4, 1e-5, 1e-6)
BS = ("P6m", "Pinfm", "gD")
LABEL = ("1 seed (6), MSE, 7 states, single problem (synthetic teacher-sequence bench), preliminary, per state only; "
         "[truncation: CG %d, no reorthogonalisation]; kappa and weights are quadrature estimates%s"
         % (CGIT, "; SMOKE, nothing measured is kept" if SMOKE else ""))
RES = {"labels": LABEL, "task": "q1.r1.u2", "mode": MODE, "seed": SEED, "complete": False, "flags": [], "states": [],
       "inputs": {}, "settings": {"N_D": N_SET, "seed_D": 43000 + SEED, "CGIT": CGIT, "svd_cut": CUT, "in_dir": IN,
                                  "device": DEV, "torch": torch.__version__}}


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
    print("Q1R1U2 INVESTIGATE: " + why, flush=True)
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


NS = {"torch": torch, "math": math, "F64": F64, "ys": ys, "sg": sg, "soap_rot": soap_rot}
Q1 = extract("q1r1_parts.py", ["lin_proj", "_sylv", "make_project", "soap_parts", "to64", "add", "norm"],
             ["BETA1", "BETA2", "EPS"], NS)
lin_proj, make_project, soap_parts = Q1["lin_proj"], Q1["make_project"], Q1["soap_parts"]
to64, add, norm = Q1["to64"], Q1["add"], Q1["norm"]
pair_columns = extract("e9r_rounds.py", ["pair_columns"], [], {"torch": torch, "F64": F64})["pair_columns"]
quadrature = extract("tb_u2_ritz.py", ["quadrature"], [], {"np": np})["quadrature"]


def cell(fn, name):
    """a free variable of an installed closure (the projector's own nl_null)"""
    return dict(zip(fn.__code__.co_freevars, (c.cell_contents for c in fn.__closure__)))[name]


# ------------------------------------------------------------------------------------------------ the limit projection
def limit_projection(th):
    """P_inf at theta (th float64): orthogonal projection onto the complement of the span of q1r1's constraint set"""
    U, stats = {}, {}
    for b in range(ys.NB):
        for pair in ("qk", "vo"):
            u, s, _ = torch.linalg.svd(pair_columns(th, b, pair), full_matrices=False)
            kept = s > CUT * s[0]
            U[(b, pair)] = u[:, kept].to(DEV)                  # pair_columns builds on the CPU (SVD there, as the smoke's)
            stats["b%d.%s" % (b, pair)] = {"columns": int(s.numel()), "kept": int(kept.sum()),
                                           "smallest_kept_over_max": float(s[kept].min() / s[0]),
                                           "largest_cut_over_max": float(s[~kept].max() / s[0]) if bool((~kept).any()) else None}

    def base(a):
        x = lin_proj(a)                                     # emb, pos, w1, w2, c2, head (hb, c1 untouched); q k v o replaced below
        for b in range(ys.NB):
            for pair in ("qk", "vo"):
                names = ["b%d.%s" % (b, s) for s in pair]
                v = torch.cat([a[n].reshape(-1) for n in names])
                u = U[(b, pair)]
                v = v - u @ (u.T @ v)
                n0 = a[names[0]].numel()
                x[names[0]] = v[:n0].reshape(a[names[0]].shape).clone()
                x[names[1]] = v[n0:].reshape(a[names[1]].shape).clone()
        return x

    S = [k for k in th if k in ("emb", "pos") or k.split(".")[-1] in ("o", "w2", "c2")]          # make_project's S
    ts = {k: (th[k].clone() if k in S else torch.zeros_like(th[k])) for k in th}
    tsp = base(ts)
    n_ts, n_tsp = norm(ts), norm(tsp)
    if not n_tsp > CUT * n_ts:
        halt("theta_S lies in the span of the other constraints (|perp|/|theta_S| = %.3g)" % (n_tsp / n_ts))
    e = {k: v / n_tsp for k, v in tsp.items()}
    stats["theta_S_perp_over_theta_S"] = n_tsp / n_ts

    def project(a):
        x = base(to64(a))
        c = sg.dot(x, e)
        return {k: x[k] - c * e[k] for k in x}
    return project, stats


# ------------------------------------------------------------------------------------------------ CG and Ritz
def cg(op, b, iters, snap1):
    """the recursion of stepgap.cg (stepgap.py:97-118), M = identity, for op(u) = -b from 0; keeps alpha, beta, |r| and the
    true residual |op(u) + b| / |b| at snap1 and at the last iterate"""
    d = {k: torch.zeros_like(v) for k, v in b.items()}
    r = {k: -v for k, v in b.items()}
    q = {k: v.clone() for k, v in r.items()}
    rz = r0 = sg.dot(r, r)
    alpha, beta, rnorm, true, stop = [], [], [math.sqrt(r0)], {}, None

    def true_res():
        Gd = op(d)
        return math.sqrt(sum(float(((Gd[k] + b[k]) ** 2).sum()) for k in b) / r0)
    for it in range(1, iters + 1):
        Gq = op(q)
        qGq = sg.dot(q, Gq)
        if not math.isfinite(qGq):
            halt("non-finite q^T G q at CG iteration %d" % it)
        if qGq <= 0:
            stop = "q^T G q <= 0 at iteration %d" % it
            break
        al = rz / qGq
        d = sg.axpy(al, q, d)
        r = sg.axpy(-al, Gq, r)
        rn = sg.dot(r, r)
        if not math.isfinite(rn):
            halt("non-finite |r|^2 at CG iteration %d" % it)
        alpha.append(al)
        beta.append(rn / rz)
        rnorm.append(math.sqrt(rn))
        if it == snap1:
            true[it] = true_res()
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
    return d, {"iterations": k, "stopped": stop, "r0": r0, "alpha": alpha, "beta": beta, "r_norm": rnorm,
               "residual_recursive": {str(i): rnorm[i] / math.sqrt(r0) for i in sorted(true)},
               "residual_true": {str(i): v for i, v in sorted(true.items())}}


def ritz(rec, L_D):
    """Ritz values and weights of T_k (tb_u2_ritz.quadrature's matrix), kappa, the weight below cuts * theta_max, rho"""
    k = rec["iterations"]
    a, bt = np.array(rec["alpha"][:k]), np.array(rec["beta"][:k - 1])
    Bm = np.diag(1.0 / np.sqrt(a))
    if k > 1:
        Bm[np.arange(k - 1), np.arange(1, k)] = np.sqrt(bt / a[:k - 1])
    _, sig, vt = np.linalg.svd(Bm)
    theta, w = sig ** 2, vt[:, 0] ** 2
    q = quadrature(rec["alpha"], rec["beta"], rec["r0"], k)
    total = float(sum(al * rec["r_norm"][j] ** 2 for j, al in enumerate(rec["alpha"])))     # sum_j alpha_j |r_{j-1}|^2
    tmax = float(theta.max())
    if tmax != q["theta_max"]:
        halt("Ritz matrix differs from tb_u2_ritz.quadrature's (theta_max %.17g vs %.17g)" % (tmax, q["theta_max"]))
    return {"theta_max": tmax, "theta_min": float(theta.min()), "kappa": tmax * total / rec["r0"],
            "weight_below": {"%g" % c: float(w[theta < c * tmax].sum()) for c in WEIGHT_CUTS},
            "rho": total / (2.0 * L_D), "quadrature_vs_alpha_sum_rel": abs(2.0 * q["delta_quad"] - total) / abs(total),
            "ritz_values": theta.tolist(), "ritz_weights": w.tolist()}


# ------------------------------------------------------------------------------------------------ reading rule
def read_rule(states):
    """contract Reading rule; states: list of {rate, k, R: {b: true residual}, kappa: {b: value}}"""
    cls = {}
    for s in states:
        r6, rinf = s["R"]["P6m"], s["R"]["Pinfm"]
        cls["r%g_k%d" % (s["rate"], s["k"])] = "leftover" if rinf <= CG_ACCEPT else ("helped" if rinf <= r6 / 2 else "not leftover")
    out = {"per_state": cls, "NSOLVED": sum(v == "leftover" for v in cls.values()),
           "NHELPED": sum(v == "helped" for v in cls.values())}
    n_not = sum(v == "not leftover" for v in cls.values())
    out["cause_of_c"] = ("leftover" if out["NSOLVED"] >= 6 else "not leftover" if n_not >= 6 else
                         "mixed: " + ", ".join("%s %s" % kv for kv in sorted(cls.items())))
    by = {(s["rate"], s["k"]): s for s in states}
    for name, b in (("m", "Pinfm"), ("g_D", "gD")):
        calls = [k for k in MATCHED if (FINE, k) in by and (FAIL, k) in by]
        up = [k for k in calls if by[(FAIL, k)]["kappa"][b] > by[(FINE, k)]["kappa"][b]]
        out["kappa_up_" + name] = {"calls": calls, "failing_larger": up,
                                   "reading": "the failing run's b has more weight on small eigenvalues"
                                   if len(calls) == 3 and len(up) == 3 else "not shown"}
    return out


def selftest():
    """the recursion, the Ritz quadrature and the reading rule on built inputs"""
    g = torch.Generator().manual_seed(3)
    ev = torch.logspace(-3, 0, 8, dtype=F64)
    b = {"x": torch.randn(8, dtype=F64, generator=g)}
    u, rec = cg(lambda v: {"x": ev * v["x"]}, b, 8, 2)
    q = ritz(rec, 1.0)
    assert rec["residual_true"][str(rec["iterations"])] < 1e-4, rec["residual_true"]
    assert abs(sum(q["ritz_weights"]) - 1.0) < 1e-8 and abs(q["theta_max"] - 1.0) < 1e-4 and abs(q["theta_min"] - 1e-3) < 1e-4, q
    kap = float(ev.max() * (b["x"] ** 2 / ev).sum() / (b["x"] ** 2).sum())
    assert abs(q["kappa"] / kap - 1.0) < 1e-4, (q["kappa"], kap)

    def st(rate, k, r6, rinf, km, kd):
        return {"rate": rate, "k": k, "R": {"P6m": r6, "Pinfm": rinf, "gD": 0.1}, "kappa": {"P6m": 1.0, "Pinfm": km, "gD": kd}}
    base = [st(r, k, 1.0, 0.1, 2.0 if r == FAIL else 1.0, 1.0) for r, k in ORDER]
    v = read_rule(base)
    assert v["cause_of_c"] == "leftover" and v["NSOLVED"] == 7 and len(v["kappa_up_m"]["failing_larger"]) == 3, v
    assert v["kappa_up_m"]["reading"] != "not shown" and v["kappa_up_g_D"]["reading"] == "not shown", v
    v = read_rule([st(r, k, 1.0, 0.9, 1.0, 1.0) for r, k in ORDER])
    assert v["cause_of_c"] == "not leftover" and v["NHELPED"] == 0, v
    v = read_rule([st(r, k, 1.0, 0.5, 1.0, 1.0) for r, k in ORDER])
    assert v["cause_of_c"].startswith("mixed") and v["NHELPED"] == 7, v
    log("self-test OK (CG recursion, Ritz quadrature, reading rule)")


# ------------------------------------------------------------------------------------------------ one state
def one_state(rate, k, xD, yD, logged):
    t = time.time()
    path = pinned(os.path.join(IN, "states", "s%d_r%g_k%d.pt" % (SEED, rate, k)), STATE_MD5[(rate, k)])
    st = torch.load(path, map_location=DEV, weights_only=False)
    if st["rate"] != rate or st["k"] != k:
        halt("%s holds rate %s call %s" % (path, st["rate"], st["k"]))
    th, dS = to64(st["th"]), st["dS"]
    m, _, step, _, _, _, _ = soap_parts(st["pre"], st["gB"], st["lr_call"], st["tf32"])
    q1 = logged[(rate, k)]
    rec = {"rate": rate, "k": k, "rebuild_step_rel": norm(add(step, dS, -1.0)) / norm(dS)}
    if not SMOKE and not rec["rebuild_step_rel"] <= REBUILD_REL:                                # Verification 1
        halt("SOAP's step is not rebuilt at rate %g call %d (rel %.3g > %g)" % (rate, k, rec["rebuild_step_rel"], REBUILD_REL))
    project6 = make_project(th)
    p6m = project6(m)
    rec["m_outside_range_share"] = norm(add(m, p6m, -1.0)) / norm(m)
    rec["m_outside_range_share_q1r1"] = q1["m_outside_range_share"]
    rec["share_rel"] = abs(rec["m_outside_range_share"] / q1["m_outside_range_share"] - 1.0)
    log("rate %g call %d: rebuild %.2e, share P6 removes from m %.6g (q1.r1 %.6g, rel %.2e)"
        % (rate, k, rec["rebuild_step_rel"], rec["m_outside_range_share"], q1["m_outside_range_share"], rec["share_rel"]))
    if not rec["share_rel"] <= SHARE_REL:                                                       # Verification 1
        halt("the share P6 removes from m differs from q1.r1's at rate %g call %d (rel %.3g)" % (rate, k, rec["share_rel"]))
    if SMOKE:
        log("  smoke, CPU: the rebuild is reported, not enforced (TF32 replay; see the head)")
    pinf, rec["pinf"] = limit_projection(th)
    pim = pinf(m)
    nl_null = cell(project6, "nl_null")
    rec["pinf_vs_lin_proj"] = norm(add(lin_proj(pim), pim, -1.0)) / norm(m)
    rec["pinf_vs_nl_null"] = norm(nl_null(pim)) / norm(m)
    log("  P_inf m: |lin_proj x - x|/|m| %.2e, |nl_null x|/|m| %.2e; SVD %s"
        % (rec["pinf_vs_lin_proj"], rec["pinf_vs_nl_null"], rec["pinf"]))
    if not (rec["pinf_vs_lin_proj"] <= NULL_REL and rec["pinf_vs_nl_null"] <= NULL_REL):        # Verification 2
        halt("P_inf m is changed by lin_proj or nl_null at rate %g call %d (%.3g, %.3g > %g)"
             % (rate, k, rec["pinf_vs_lin_proj"], rec["pinf_vs_nl_null"], NULL_REL))
    rec["delta6"] = norm(add(p6m, pim, -1.0)) / norm(pim)
    gD = sg.big_grad(th, xD, yD)
    rec["L_D"] = sg.loss_on(th, xD, yD)
    rec["gD_removed_by_P_inf_share"] = norm(add(gD, pinf(gD), -1.0)) / norm(gD)
    rhs = {"P6m": p6m, "Pinfm": pim, "gD": gD}
    op = lambda v: sg.Gv(th, xD, v)  # noqa: E731
    rec["solves"], rec["R"], rec["kappa"] = {}, {}, {}
    saved = {}
    logged_res = {"P6m": q1["cg"]["c"], "gD": q1["cg"]["d"]}
    for name in BS:
        t1 = time.time()
        u, s = cg(op, rhs[name], CGIT, SNAP1)
        s.update(ritz(s, rec["L_D"]))
        s["seconds"] = time.time() - t1
        s["residual_q1r1"] = logged_res.get(name, {}).get("residual_true") if not SMOKE else None
        rec["solves"][name] = s
        rec["R"][name] = s["residual_true"][str(s["iterations"])]
        rec["kappa"][name] = s["kappa"]
        saved[name] = {"b": {n: v.cpu() for n, v in rhs[name].items()}, "u": {n: v.cpu() for n, v in u.items()}}
        log("  CG %-5s: %d it%s, true residual %s%s, kappa %.4g, weight below %s, rho %.4g, quad/alpha rel %.1e [%.0fs]"
            % (name, s["iterations"], " (%s)" % s["stopped"] if s["stopped"] else "",
               " ".join("@%s %.4g" % kv for kv in s["residual_true"].items()),
               "" if s["residual_q1r1"] is None else " (q1.r1 logged %.4g at %d)" % (s["residual_q1r1"],
                                                                                     logged_res[name]["iterations"]),
               s["kappa"], " ".join("%s:%.3g" % kv for kv in s["weight_below"].items()), s["rho"],
               s["quadrature_vs_alpha_sum_rel"], s["seconds"]))
        torch.save(saved, os.path.join(OUT, "vectors", "s%d_r%g_k%d.pt" % (SEED, rate, k)))
        partial = [x for x in RES["states"] if (x["rate"], x["k"]) != (rate, k)]
        RES["states"] = partial + [rec]
        dump()                                                                                  # after every solve
    rho = rec["solves"]["gD"]["rho"]
    if not rho <= RHO_MAX:                                                                      # Verification 3
        halt("rho(g_D) = %.6g > 1 at rate %g call %d (G's or g's normalisation)" % (rho, rate, k))
    rec["seconds"] = time.time() - t
    dump()


# ------------------------------------------------------------------------------------------------ main
def main():
    if ys.LOSS != "mse" or SEED != 6:
        sys.exit("q1r1u2_cg.py: MSE, seed 6 only")
    os.makedirs(os.path.join(OUT, "vectors"), exist_ok=True)
    try:
        head = subprocess.run(["git", "-C", BENCH, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    except OSError as e:
        head = "unknown (%s)" % e
    mods = (ys, sg, sys.modules["diag"], sys.modules["series"], sys.modules["bso"])
    RES["provenance"] = {"commit": head or "unknown",
                         "md5": {os.path.realpath(x.__file__): md5(x.__file__) for x in mods}}
    RES["provenance"]["md5"][os.path.realpath(__file__)] = md5(__file__)
    for f, h in sorted(RES["provenance"]["md5"].items()):
        log("import md5 %s  %s" % (h, f))
    log("q1.r1.u2 %s: commit %s device %s%s torch %s; %s" % (MODE, RES["provenance"]["commit"], DEV,
        " (%s)" % torch.cuda.get_device_name(0) if DEV == "cuda" else "", torch.__version__, LABEL))
    torch.backends.cuda.matmul.allow_tf32 = False                                       # before the draw, as q1r1_parts
    selftest()
    rj = json.load(open(pinned(os.path.join(IN, "results.json"), RESULTS_MD5)))
    logged = {(x["rate"], x["k"]): x for x in rj["states"]}
    if sorted(logged) != sorted(ORDER):
        halt("q1.r1's results.json holds states %s, expected the seven of the contract" % sorted(logged))
    xD, yD = ys.draw(N_SET, torch.Generator(device=DEV).manual_seed(43000 + SEED))
    if DEV == "cuda":
        torch.cuda.reset_peak_memory_stats()
    for rate, k in ([(FINE, 22)] if SMOKE else ORDER):
        one_state(rate, k, xD, yD, logged)
    if DEV == "cuda":
        RES["peak_GPU_MiB"] = torch.cuda.max_memory_allocated() / 2 ** 20
        log("peak GPU memory %.0f MiB (stated limit 12000)" % RES["peak_GPU_MiB"])
    RES["seconds"] = time.time() - T0
    if SMOKE:
        RES["complete"] = True
        dump()
        log("smoke done in %.0f s: no number is read" % RES["seconds"])
        return

    v = read_rule(RES["states"])
    v["DELTA6_MAX"] = max(s["delta6"] for s in RES["states"])
    RES["reading"] = v
    print("\nPer state (R = true residual at the last iteration; q1r1 = q1.r1's logged value)")
    print("%-6s %-5s %-10s %-10s %-10s %-10s %-10s %-9s %-11s %-11s %-11s %-9s %s"
          % ("rate", "call", "R(P6m)", "q1r1 c", "R(Pinfm)", "R(gD)", "q1r1 d", "delta6", "kappa P6m", "kappa Pinf",
             "kappa gD", "rho gD", "class"))
    for s in sorted(RES["states"], key=lambda s: (s["rate"], s["k"])):
        print("%-6g %-5d %-10.4g %-10.4g %-10.4g %-10.4g %-10.4g %-9.3g %-11.4g %-11.4g %-11.4g %-9.3g %s"
              % (s["rate"], s["k"], s["R"]["P6m"], s["solves"]["P6m"]["residual_q1r1"], s["R"]["Pinfm"], s["R"]["gD"],
                 s["solves"]["gD"]["residual_q1r1"], s["delta6"], s["kappa"]["P6m"], s["kappa"]["Pinfm"], s["kappa"]["gD"],
                 s["solves"]["gD"]["rho"], v["per_state"]["r%g_k%d" % (s["rate"], s["k"])]))
    print("")
    log("VERDICT cause of c: %s" % v["cause_of_c"])
    for n in ("m", "g_D"):
        x = v["kappa_up_" + n]
        log("VERDICT failing against fine, %s: kappa larger in the failing run at calls %s of %s: %s"
            % (n, x["failing_larger"], x["calls"], x["reading"]))
    RES["complete"] = True
    dump()
    # the contract's keys: column 0, one number each (node/predict_score.py takes the last number after the key)
    print("Q1R1U2_NSOLVED = %d" % v["NSOLVED"])
    print("Q1R1U2_NHELPED = %d" % v["NHELPED"])
    print("Q1R1U2_DELTA6_MAX = %.6g" % v["DELTA6_MAX"])
    print("Q1R1U2_KM_UP = %d" % len(v["kappa_up_m"]["failing_larger"]))
    print("Q1R1U2_KD_UP = %d" % len(v["kappa_up_g_D"]["failing_larger"]), flush=True)
    log("done in %.0f s; flags %s" % (RES["seconds"], RES["flags"] or "none"))


if __name__ == "__main__":
    main()
