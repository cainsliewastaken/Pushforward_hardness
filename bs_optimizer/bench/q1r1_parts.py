#!/usr/bin/env python
"""q1r1_parts.py -- q1.r1 (contract bs_optimizer/active/inbox/2026-12-13_q1.r1.md, v2).  MEASURE-ONLY, per step only.

One seed per process (YSEED), MSE.  Phase 1 replays published SOAP (unmodified class) at the seed's rates to step 102 in the
a2_steps.py loop (K = 600, batch 32), checks the held-out loss every 10 steps against the F1c json (relative 1e-4; GPU only,
the CPU random stream differs) and saves theta and the optimizer state at the read calls.  Phase 2 splits each read call's
one-step decrease on a fixed scoring set S.  Phase 3 applies the contract's reading rule.
  D (1024, seed 43000+YSEED) g_D, G_D.  A (1024, 44000+YSEED) line search and root test.  S (1024, 45000+YSEED) scoring only.
  Corners: a = SOAP's own step dS (= P m, m unprojected); b = P g_D; c = -G_D^+ P_range m; d = -G_D^+ g_D  (CG, 250);
  each at its line optimum on A.  a1 = dS at s = 1.  a_v = a with v recomputed from the past gradients in the current basis.
  a1 = d - I - O - C,  I = [(b-a)+(d-c)]/2,  O = [(c-a)+(d-b)]/2,  C = a - a1;  i, o, c = shares of d;  f = 1 - a1/d.
The corners and d are order-1 Gauss-Newton stand-ins [truncation: order 1, CG 250], not the best step.

Copied code (the source modules need another task's environment at import):
  soap_parts  : a1s3_split.py soap_parts
  projector   : d1_scale.py lin_proj / _sylv / make_project (= a1late.py's), with the hb mean removal and the head dim-0 mean
                removal DROPPED (THEORY 2.8: they are cross-entropy nulls only); head dim-1 (LayerNorm centring) is kept.
Disclosed choices (not fixed by the contract; no reading is made from their values):
  line grid   : 25 log points s0 * 10^[-2, 2], s0 = |dS| / |u| (SOAP's step length along u), plus s = 1 for a, b, a_v; an
                end-of-grid optimum is flagged and the grid extended once by 2 decades; one parabolic step in log s at an
                interior optimum, kept only if it is lower on A.
  root test   : order 24, set A; inside m < 0.9, undetermined 0.9 <= m < 1.1, outside m >= 1.1 (a2_steps.py BAND).
  CG residual : the true |G u + rhs| / |rhs| (one extra product) decides "not a G+ solve" at > 0.2 (the contract's setting).
  projection  : the CPU smoke cannot time the GPU; the 1 h stop rule is applied to the first analysed state of each GPU run.
                Read calls are analysed in the order 22, 52, 97, 37, 77, so the cut keeps 22, 52, 97.
Env: YOUT, YDEV, YLOSS=mse, YSEED (required); YBENCH (bench modules; default this file's directory).  argv[1]: smoke | run.
"""
import copy
import hashlib
import json
import math
import os
import sys
import time

MODE = sys.argv[1] if len(sys.argv) > 1 else ""
if MODE not in ("smoke", "run"):
    sys.exit("usage: q1r1_parts.py smoke|run")
for _v in ("YOUT", "YDEV", "YLOSS", "YSEED"):
    if _v not in os.environ:
        sys.exit("q1r1_parts.py: %s must be set" % _v)
if os.environ["YLOSS"] != "mse":
    sys.exit("q1r1_parts.py: YLOSS=mse only")

import torch  # noqa: E402

HERE = os.path.dirname(os.path.realpath(__file__))
BENCH = os.path.realpath(os.environ.get("YBENCH", HERE))
sys.path.insert(0, BENCH)
import yardstick_seq as ys  # noqa: E402
import bso  # noqa: E402
import series  # noqa: E402
import rootR  # noqa: E402
import stepgap as sg  # noqa: E402
from diag import soap_rot  # noqa: E402

SOAP_DIR = os.path.join(os.environ["SCRATCH"], "swin_long24/code/optimizer/bench/third_party/soap")
sys.path.insert(0, SOAP_DIR)
from soap import SOAP  # noqa: E402

if os.environ["YDEV"] != ys.DEV:
    sys.exit("q1r1_parts.py: YDEV=%s but the device picked is %s" % (os.environ["YDEV"], ys.DEV))

DEV, B, F64, SEED = ys.DEV, ys.B, torch.float64, ys.SEED
SMOKE = MODE == "smoke"
if not SMOKE and DEV != "cuda":
    sys.exit("q1r1_parts.py: run mode needs the GPU (the F1c reproduction gate is a GPU random stream)")
OUT = os.environ["YOUT"]
T0 = time.time()

K, TOP = 600, 102
RATES_ALL = {5: [0.02, 0.025, 0.04, 0.05], 6: [0.025, 0.03], 7: [0.02, 0.025]}
PAIRS = {5: [(0.04, 0.05), (0.02, 0.025)], 6: [(0.025, 0.03)], 7: [(0.02, 0.025)]}          # (fine, failing)
READ = [22, 37, 52, 77, 97]
ORDER = [22, 52, 97, 37, 77]                       # analysis order (the cut of the 1 h rule keeps the first three)
REF_MD5 = {5: "a9c0fb6cf1e25e3021ed3687fa3335ba", 6: "f255250964aaf4cf1ff6ee0b38ca76f1", 7: "70bcfd390e445f7d4005707c4acf4dac"}
REF = os.path.join(os.environ["SCRATCH"], "hn_logs/bso_A1_sweep0b/mse_s%d.json" % SEED)
GATE_REL, REBUILD_REL, CG_ACCEPT, VCHECK_REL = 1e-4, 1e-3, 0.2, 1e-2
VCHECK_CALL = 9                                    # before SOAP's first basis refresh (call 11): v_ex must equal SOAP's v
N_SET = 64 if SMOKE else 1024
CGIT = 10 if SMOKE else 250
NBOOT = 200 if SMOKE else 1000
KRT, BAND = 24, (0.9, 1.1)
BETA1, BETA2, EPS = 0.9, 0.95, 1e-8
CORNERS = ("a", "b", "c", "d", "a_v")
PARTS = ("information", "operator", "scale", "v_handling")
SHARE = {"information": "i", "operator": "o", "scale": "c", "v_handling": "ov"}
LABEL = ("per step only; 3 seeds, preliminary; d and c are order-1 Gauss-Newton stand-ins [truncation: order 1, CG %d], not the "
         "best step; line optima are over the real loss and may leave the estimated R; inside/outside: root test at order %d on "
         "set A [truncation: finite K; an estimate of R]%s" % (CGIT, KRT, "; SMOKE, nothing measured is kept" if SMOKE else ""))
RES = {"labels": LABEL, "task": "q1.r1", "seed": SEED, "mode": MODE, "flags": [], "replay": {}, "states": [], "pairs": [],
       "complete": False}


def log(*a):
    print("[%7.1fs]" % (time.time() - T0), *a, flush=True)


def md5(path):
    with open(path, "rb") as f:
        return hashlib.md5(f.read()).hexdigest()


def dump():
    tmp = os.path.join(OUT, "results.json.tmp")
    with open(tmp, "w") as f:
        json.dump(RES, f, indent=1, default=str)
    os.replace(tmp, os.path.join(OUT, "results.json"))


def stop(why):
    """a failed check is a bug: fix, do not read (contract Decision, Stop)"""
    RES["flags"].append(why)
    dump()
    print("INVESTIGATE: " + why, flush=True)
    sys.exit(7)


# ------------------------------------------------------------------------------------------------ dict algebra
def add(a, b, s=1.0):
    return {k: a[k] + s * b[k] for k in a}


def scale(a, s):
    return {k: s * v for k, v in a.items()}


def norm(a):
    return math.sqrt(sum(float((v * v).sum()) for v in a.values()))


def to64(a):
    return {k: v.detach().to(F64) for k, v in a.items()}


# ------------------------------------------------------------------------------------------------ projector (d1_scale.py, MSE)
def lin_proj(a):
    a = {k: v.clone() for k, v in a.items()}
    for k in a:
        s = k.split(".")[-1]
        if k in ("emb", "pos") or s in ("q", "k", "v", "w1"):
            a[k] -= a[k].mean(1, keepdim=True)
        if s in ("o", "w2"):
            a[k] -= a[k].mean(0, keepdim=True)
        if s == "c2":                                  # d1_scale also removes hb's mean: a cross-entropy null only
            a[k] -= a[k].mean()
        if k == "head":
            a[k] -= a[k].mean(1, keepdim=True)         # d1_scale also removes the dim-0 mean: a cross-entropy null only
    return a


def _sylv(Am, Bm):
    a, Ua = torch.linalg.eigh(Am)
    b, Ub = torch.linalg.eigh(Bm)
    S = b[:, None] + a[None, :]
    tol = torch.finfo(F64).eps * (Am.shape[0] ** 2) * float(S.abs().max())
    inv = torch.where(S.abs() > tol, 1.0 / S, torch.zeros_like(S))
    return lambda C: Ub @ ((Ub.T @ C @ Ua) * inv) @ Ua.T


def make_project(th):
    th = to64(th)
    S = [k for k in th if k in ("emb", "pos") or k.split(".")[-1] in ("o", "w2", "c2")]
    s_den = sum(float((th[k] ** 2).sum()) for k in S)
    sol = {}
    for b in range(ys.NB):
        q, k_, v, o = (th["b%d.%s" % (b, s)] for s in "qkvo")
        sol[b] = (_sylv(q @ q.T, k_ @ k_.T), _sylv(v @ v.T, o.T @ o))

    def nl_null(a):
        z = {k: torch.zeros_like(w) for k, w in a.items()}
        c = sum(float((a[k] * th[k]).sum()) for k in S) / s_den          # LayerNorm scale direction (null up to its eps)
        for k in S:
            z[k] += c * th[k]
        for b in range(ys.NB):
            q, k_, v, o = (th["b%d.%s" % (b, s)] for s in "qkvo")
            rq, rk, rv, ro = (a["b%d.%s" % (b, s)] for s in "qkvo")
            M = sol[b][0](rq @ q.T - k_ @ rk.T)
            z["b%d.q" % b] += M @ q
            z["b%d.k" % b] += -M.T @ k_
            M2 = sol[b][1](rv @ v.T - o.T @ ro)
            z["b%d.v" % b] += M2 @ v
            z["b%d.o" % b] += -o @ M2
        return z

    def project(a, rounds=6):                                              # [truncation: 6 alternating rounds]
        r = lin_proj(to64(a))
        for _ in range(rounds):
            r = {k: r[k] - w for k, w in nl_null(r).items()}
            r = lin_proj(r)
        return r
    return project


# ------------------------------------------------------------------------------------------------ SOAP's call (a1s3_split.py)
def soap_parts(pre, gB, lr_call, tf32):
    """the call: m_rot and sqrt v + eps in soap.py's own arithmetic (float32, the replay's TF32 flag), its step rebuilt from
    them; m = Q m_rot Q^T and the operator P(g) = -step_size Q ((Q^T g Q) ./ (sqrt v + eps)) Q^T in float64."""
    def soap_arith(f):
        old = torch.backends.cuda.matmul.allow_tf32
        torch.backends.cuda.matmul.allow_tf32 = tf32
        try:
            return f()
        finally:
            torch.backends.cuda.matmul.allow_tf32 = old
    ea, Q, den, t = {}, {}, {}, None
    for kk, st in pre.items():
        gp = soap_arith(lambda: soap_rot(gB[kk], st["Q"]))
        ea[kk] = st["exp_avg"].clone().mul_(BETA1).add_(gp, alpha=1 - BETA1)
        den[kk] = st["exp_avg_sq"].clone().mul_(BETA2).add_(gp.square(), alpha=1 - BETA2).sqrt().add_(EPS)
        Q[kk] = st["Q"]
        t = st["step"] + 1
    ss = lr_call * (1 - BETA2 ** t) ** 0.5 / (1 - BETA1 ** t)
    step = soap_arith(lambda: {kk: (-ss * sg.soap_back(ea[kk] / den[kk], Q[kk])).to(F64) for kk in ea})
    Q64 = {kk: [q if len(q) == 0 else q.to(F64) for q in Q[kk]] for kk in ea}
    m = {kk: sg.soap_back(ea[kk].to(F64), Q64[kk]) for kk in ea}
    P = lambda g: {kk: -ss * sg.soap_back(soap_rot(g[kk], Q64[kk]) / den[kk].to(F64), Q64[kk]) for kk in g}  # noqa: E731
    ea64 = {kk: ea[kk].to(F64) for kk in ea}
    return m, P, step, ea64, Q64, ss, t


def v_exact(grads, Q):
    """the same beta2 average of squared gradients as SOAP's v (calls 2..k, the current one included; soap.py skips call 1),
    every gradient rotated into the CURRENT basis Q, float64, no re-sorting"""
    out = {kk: None for kk in Q}
    for g in grads:
        for kk in Q:
            r2 = soap_rot(g[kk].to(F64), [q if len(q) == 0 else q.to(F64) for q in Q[kk]]).square()
            out[kk] = (1 - BETA2) * r2 if out[kk] is None else out[kk].mul_(BETA2).add_(r2, alpha=1 - BETA2)
    return out


# ------------------------------------------------------------------------------------------------ phase 1: replay
def ref_held():
    if md5(REF) != REF_MD5.get(SEED):
        sys.exit("ABORT: %s md5 %s is not the F1c json md5 %s" % (REF, md5(REF), REF_MD5.get(SEED)))
    r = json.load(open(REF))["res"]
    return {float(a["arm"]["lr0"]): {int(s): h for s, _, h in a["hl"]} for a in r if a["arm"].get("opt") == "soap"}


def replay(lr0, pool, refh, reads, top):
    """a2_steps.run's loop (= bso.run_soap's), steps 1..top; saves the call's inputs at each read call"""
    p = {k: v.clone().requires_grad_(True) for k, v in ys.init(SEED).items()}
    names = list(p.keys())
    opt = SOAP(list(p.values()), lr=lr0, betas=(BETA1, BETA2), weight_decay=0.0, precondition_frequency=10)
    tf32 = bool(torch.backends.cuda.matmul.allow_tf32)
    grads, saved = [], {}
    gate = {"checked": 0, "max_rel": 0.0, "gpu_only": DEV != "cuda"}
    info = {"lr0": lr0, "gate": gate, "tf32": tf32}
    RES["replay"][str(lr0)] = info
    for k in range(1, top + 1):
        x, y = pool[0][(k - 1) * B:k * B], pool[1][(k - 1) * B:k * B]
        for g in opt.param_groups:
            g["lr"] = lr0 * (1 - (k - 1) / K)
        opt.zero_grad()
        ys.loss_fn(ys.fwd(p, x), y).backward()
        if k >= 2:
            grads.append({n: p[n].grad.detach().clone() for n in names})
        take = k in reads or k == VCHECK_CALL
        if take:
            th = {n: p[n].detach().clone() for n in names}
            pre = {n: copy.deepcopy(opt.state[p[n]]) for n in names}
            lr_call = opt.param_groups[0]["lr"]
        opt.step()
        if k == VCHECK_CALL:
            v32 = {n: pre[n]["exp_avg_sq"].clone().mul_(BETA2).add_(
                soap_rot(grads[-1][n], pre[n]["Q"]).square(), alpha=1 - BETA2).to(F64) for n in names}
            ve = v_exact(grads, {n: pre[n]["Q"] for n in names})
            rel = norm(add(ve, v32, -1.0)) / norm(v32)
            info["vcheck_rel"] = rel
            log("rate %g call %d: v_ex against SOAP's v (no refresh yet) rel %.3e" % (lr0, k, rel))
            if not rel <= VCHECK_REL:
                stop("v_ex does not reproduce SOAP's v before the first refresh at rate %g (rel %.3e)" % (lr0, rel))
        if k in reads:
            st = {"th": th, "dS": {n: p[n].detach().to(F64) - th[n].to(F64) for n in names}, "pre": pre,
                  "gB": {n: grads[-1][n] for n in names}, "lr_call": lr_call, "tf32": tf32,
                  "v_ex": v_exact(grads, {n: pre[n]["Q"] for n in names}), "rate": lr0, "k": k}
            path = os.path.join(OUT, "states", "s%d_r%g_k%d.pt" % (SEED, lr0, k))
            torch.save(st, path)
            saved[k] = path
        if k % ys.EVAL == 0:
            with torch.no_grad():
                h = ys.held({n: v.detach() for n, v in p.items()})
            if DEV == "cuda":
                ref = refh.get(lr0, {}).get(k)
                rel = abs(h - ref) / abs(ref) if ref is not None else None
                gate["checked"] += 1
                log("rate %g step %d held %.6f ref %s rel %s" % (lr0, k, h, ref, rel))
                if rel is None or not rel <= GATE_REL:
                    stop("REPRO MISMATCH at rate %g step %d (held %.6f, ref %s)" % (lr0, k, h, ref))
                gate["max_rel"] = max(gate["max_rel"], rel)
            else:
                log("rate %g step %d held %.6f (not compared: CPU random stream)" % (lr0, k, h))
    return saved


# ------------------------------------------------------------------------------------------------ phase 2: one state
def seq_losses(p, x, y):
    out = []
    with torch.no_grad():
        for i in range(0, x.shape[0], 128):
            z = ys.fwd(p, x[i:i + 128])
            out.append(0.5 * ((z - y[i:i + 128].to(F64)) ** 2).sum(-1).mean(-1))
    return torch.cat(out)


def mean_loss(p, x, y):
    return float(seq_losses(p, x, y).mean())


@torch.no_grad()
def root_test(th, d, x):
    """m = 1/rho_hat at the step d, order KRT, on x; per-order norms overflow-safe (rootR.ssq_safe).  An ESTIMATE of R."""
    if norm(d) == 0.0:
        return {"m": 0.0, "band": "inside"}
    chunks = []
    for i in range(0, x.shape[0], 128):
        zs, _ = series.taylor(th, d, x[i:i + 128], KRT)
        chunks.append(torch.stack([rootR.ssq_safe(z) for z in zs]))
    nk = torch.stack([rootR.ssq_safe(c) for c in torch.stack(chunks).T])
    rho = rootR.radius_from_norms(nk)
    if math.isnan(rho) or rho <= 0 or not bool(torch.isfinite(nk).all()):
        return {"m": None, "band": "unclassified"}
    m = 0.0 if rho == float("inf") else 1.0 / rho
    return {"m": m, "band": "inside" if m < BAND[0] else ("outside" if m >= BAND[1] else "undetermined")}


def line(th, u, x, y, grid):
    vals = []
    for s in grid:
        v = mean_loss(add(th, u, s), x, y)
        vals.append(v if math.isfinite(v) else float("inf"))
    i = min(range(len(grid)), key=lambda j: vals[j])
    return grid[i], vals[i], i, vals


def line_opt(th, u, x, y, s0, with_one, tag):
    """line optimum on A (disclosed grid, see the head)"""
    def grid(lo, hi, n=25):
        g = [s0 * 10 ** (lo + (hi - lo) * i / (n - 1)) for i in range(n)]
        return sorted(set(g + ([1.0] if with_one else [])))
    g = grid(-2, 2)
    s, v, i, vals = line(th, u, x, y, g)
    flag, nonfin = "", [g[j] for j in range(len(g)) if not math.isfinite(vals[j])]
    if i in (0, len(g) - 1):
        flag = "lo" if i == 0 else "hi"
        g2 = grid(-4, -2, 13) if i == 0 else grid(2, 4, 13)
        s2, v2, i2, vals2 = line(th, u, x, y, g2)
        nonfin += [g2[j] for j in range(len(g2)) if not math.isfinite(vals2[j])]
        flag += " extended"
        if v2 < v:
            s, v = s2, v2
            if s2 in (min(g2), max(g2)):
                flag += ", still at the end"
    else:
        x0, x1, x2 = math.log(g[i - 1]), math.log(g[i]), math.log(g[i + 1])
        y0, y1, y2 = vals[i - 1], vals[i], vals[i + 1]
        num = (x1 - x0) ** 2 * (y1 - y2) - (x1 - x2) ** 2 * (y1 - y0)
        den = (x1 - x0) * (y1 - y2) - (x1 - x2) * (y1 - y0)
        if math.isfinite(num) and math.isfinite(den) and den != 0:
            xv = x1 - 0.5 * num / den
            if x0 < xv < x2:
                vv = mean_loss(add(th, u, math.exp(xv)), x, y)
                if vv < v:
                    s, v = math.exp(xv), vv
    if nonfin:
        rt = root_test(th, scale(u, min(nonfin)), x)
        if rt["band"] == "inside":
            stop("non-finite loss at a line point inside R's estimate (%s, s %.4g, m %s): a bug until shown otherwise"
                 % (tag, min(nonfin), rt["m"]))
        flag += " nonfinite points (left R or unclassified)"
    return s, v, flag


def cg_solve(th, xD, rhs, tag):
    """G_D u = -rhs by CG (stepgap.cg); returns u, the recursive residuals at 64 / 250 and the true residual at the end"""
    snaps = sg.cg(th, xD, rhs, iters=CGIT, snaps=(min(64, CGIT), CGIT))
    last = max(snaps)
    u = snaps[last][0]
    true = norm(add(sg.Gv(th, xD, u), rhs)) / norm(rhs)
    rec = {"iterations": last, "residual_recursive": {str(i): r for i, (_, r) in snaps.items()}, "residual_true": true,
           "solved": bool(math.isfinite(true) and true <= CG_ACCEPT)}
    log("  CG %s: %d iterations, residuals %s, true %.3g%s" % (tag, last, rec["residual_recursive"], true,
                                                              "" if rec["solved"] else "  NOT A G+ SOLVE"))
    return u, rec


def analyse(path, sets, idx, partner):
    t = time.time()
    st = torch.load(path, map_location=DEV, weights_only=False)
    lr0, k = st["rate"], st["k"]
    (xD, yD), (xA, yA), (xS, yS) = sets
    th, dS = to64(st["th"]), st["dS"]
    m, P, step, ea64, Q64, ss, tstep = soap_parts(st["pre"], st["gB"], st["lr_call"], st["tf32"])
    rec = {"seed": SEED, "rate": lr0, "partner_rate": partner, "k": k, "soap_step_t": tstep}
    rec["rebuild_step_rel"] = norm(add(step, dS, -1.0)) / norm(dS)
    rec["Pm_vs_step_rel"] = norm(add(P(m), dS, -1.0)) / norm(dS)
    if not rec["rebuild_step_rel"] <= REBUILD_REL:              # the contract's check
        stop("SOAP's step is not rebuilt at rate %g call %d (rel %.3g > %g)" % (lr0, k, rec["rebuild_step_rel"], REBUILD_REL))
    # Pm_vs_step_rel is reported only: it round-trips m through the float32 basis Q (not exactly orthogonal; 1/(sqrt v + eps)
    # spans orders of magnitude).  No corner uses that round trip: a is dS itself and c solves on G_D, not on P.
    gD = sg.big_grad(th, xD, yD)
    project = make_project(th)
    mP = project(m)
    rec["m_outside_range_share"] = norm(add(m, mP, -1.0)) / norm(m)
    rec["gD_removed_by_projector_share"] = norm(add(gD, project(gD), -1.0)) / norm(gD)      # ~0 up to LayerNorm's eps
    rec["G_of_removed_over_G_m"] = norm(sg.Gv(th, xD, add(m, mP, -1.0))) / norm(sg.Gv(th, xD, m))
    u = {"a": dS, "b": P(gD)}
    u["c"], cg_c = cg_solve(th, xD, mP, "c")
    u["d"], cg_d = cg_solve(th, xD, gD, "d")
    u["a_v"] = {n: -ss * sg.soap_back(ea64[n] / st["v_ex"][n].sqrt().add(EPS), Q64[n]) for n in ea64}
    rec["cg"] = {"c": cg_c, "d": cg_d}
    L0 = seq_losses(th, xS, yS)
    rec["L_S"] = float(L0.mean())
    seq, steps, pts = {}, {}, {}

    def score(name, d, extra):
        dec = L0 - seq_losses(add(th, d), xS, yS)
        if not bool(torch.isfinite(dec).all()):
            rt = root_test(th, d, xA)
            if rt["band"] == "inside":
                stop("non-finite decrease of a step inside R's estimate (%s, rate %g call %d)" % (name, lr0, k))
            stop("non-finite decrease on S (%s, rate %g call %d; root test %s): no reading from this state; "
                 "left R or unclassified" % (name, lr0, k, rt["band"]))
        seq[name], steps[name] = dec.cpu(), {n: v.cpu() for n, v in d.items()}
        pts[name] = dict(extra, dec_S=float(dec.mean()), norm=norm(d), root_test=root_test(th, d, xA))

    score("a1", dS, {"s": 1.0})
    score("a1_partner", scale(dS, partner / lr0), {"s": partner / lr0})
    for name in CORNERS:
        s0 = norm(dS) / norm(u[name])
        s, _, flag = line_opt(th, u[name], xA, yA, s0, name in ("a", "b", "a_v"), "%s rate %g call %d" % (name, lr0, k))
        score(name, scale(u[name], s), {"s": s, "grid_flag": flag or None})
        rt = pts[name]["root_test"]
        if rt["band"] != "inside" and rt["m"]:                       # reach only (THEORY 2.8a): the line inside the estimate
            smax = 0.999 * s / rt["m"]
            sin, _, _, _ = line(th, u[name], xA, yA, [smax * 10 ** (-4 * (1 - i / 24)) for i in range(25)])
            dec = L0 - seq_losses(add(th, u[name], sin), xS, yS)
            pts[name]["inside_reach_only"] = {"s": sin, "dec_S": float(dec.mean()), "cap_set": bool(sin >= smax * (1 - 1e-9)),
                                              "root_test": root_test(th, scale(u[name], sin), xA)}
    rec["points"] = pts
    rec["established"] = {"c_solved": cg_c["solved"], "d_solved": cg_d["solved"]}
    torch.save({"steps_scaled": steps, "decrease_per_sequence_S": seq, "loss_per_sequence_S_at_theta": L0.cpu()}, os.path.join(OUT, "corners", os.path.basename(path)))
    rec.update(shares(seq, idx))
    rec["seconds"] = time.time() - t
    log("STATE rate %g call %d: a1 %.4e a %.4e b %.4e c %.4e d %.4e a_v %.4e | I %.3e O %.3e C %.3e O_v %.3e | f %.3f i %.3f "
        "o %.3f c %.3f o_v %.3f | c solved %s, d solved %s | m outside range %.3f | rebuild %.2e, P(m) against the step %.2e [%.0fs]" %
        ((lr0, k) + tuple(pts[n]["dec_S"] for n in ("a1", "a", "b", "c", "d", "a_v")) +
         tuple(rec["nats"][n] for n in ("I", "O", "C", "O_v")) + tuple(rec["share"][n][0] for n in ("f", "i", "o", "c", "ov")) +
         (cg_c["solved"], cg_d["solved"], rec["m_outside_range_share"], rec["rebuild_step_rel"], rec["Pm_vs_step_rel"], rec["seconds"])))
    log("  root test (inside/outside estimate): " + ", ".join("%s %s (m %s)" % (n, pts[n]["root_test"]["band"],
        "%.3g" % pts[n]["root_test"]["m"] if pts[n]["root_test"]["m"] is not None else "-") for n in pts))
    log("  same-state scale contrast: a1 %.4e, partner-rate step (rate %g) %.4e" % (pts["a1"]["dec_S"], partner,
                                                                                    pts["a1_partner"]["dec_S"]))
    return rec


# ------------------------------------------------------------------------------------------------ shares, bootstrap, reading rule
def parts_of(x):
    """x: name -> decrease (a float or a vector of resample means)"""
    I = ((x["b"] - x["a"]) + (x["d"] - x["c"])) / 2
    O = ((x["c"] - x["a"]) + (x["d"] - x["b"])) / 2
    C = x["a"] - x["a1"]
    return I, O, C, x["a_v"] - x["a"]


def boot_shares(seq, idx):
    """the shares on S and on each resample (rows of idx)"""
    bm = {n: seq[n][idx].mean(1) for n in ("a1", "a", "b", "c", "d", "a_v")}
    I, O, C, Ov = parts_of(bm)
    d = bm["d"]
    return {"f": 1 - bm["a1"] / d, "i": I / d, "o": O / d, "c": C / d, "ov": Ov / d, "a1": bm["a1"], "d": d}


def shares(seq, idx):
    mean = {n: float(seq[n].mean()) for n in ("a1", "a", "b", "c", "d", "a_v")}
    I, O, C, Ov = parts_of(mean)
    bs = boot_shares(seq, idx)
    d = mean["d"]
    pt = {"f": 1 - mean["a1"] / d, "i": I / d, "o": O / d, "c": C / d, "ov": Ov / d, "a1": mean["a1"], "d": d} if d != 0 else \
         {n: float("nan") for n in ("f", "i", "o", "c", "ov", "a1", "d")}
    return {"nats": {"I": I, "O": O, "C": C, "O_v": Ov, "identity_residual": d - I - O - C - mean["a1"]},
            "share": {n: [pt[n], float(bs[n].std())] for n in pt},
            "d_positive": bool(d > 0), "d_resolved_2SE": bool(d > 2 * float(bs["d"].std()))}


def usable(rec, part):
    """Protocol 7: which quantities a part and delta f use"""
    if not (rec["established"]["d_solved"] and rec["d_positive"]):
        return False
    return rec["established"]["c_solved"] if part in ("information", "operator") else True


def pair_step(fine, fail, seq_fine, seq_fail, idx):
    """delta = failing - fine on S, paired bootstrap (the same resamples for both runs)"""
    bf, bg = boot_shares(seq_fine, idx), boot_shares(seq_fail, idx)
    out = {"k": fine["k"], "established": {p: usable(fine, p) and usable(fail, p) for p in PARTS},
           "d_resolved_2SE_both": fine["d_resolved_2SE"] and fail["d_resolved_2SE"]}
    for n in ("a1", "d", "f", "i", "o", "c", "ov"):
        out["delta_" + n] = [fail["share"][n][0] - fine["share"][n][0], float((bg[n] - bf[n]).std())]
    for p in PARTS:
        n = SHARE[p]
        out["Z_" + p] = [out["delta_" + n][0] - 0.5 * out["delta_f"][0],
                         float(((bg[n] - bf[n]) - 0.5 * (bg["f"] - bf["f"])).std())]
    return out


def above(v):
    """clears + 2 SE"""
    return bool(math.isfinite(v[0]) and v[0] > 2 * v[1])


def pair_verdict(steps):
    out = {}
    for p in PARTS:
        est = [s for s in steps if s["established"][p]]
        passed = [s["k"] for s in est if above(s["delta_f"]) and above(s["Z_" + p])]
        v = "indeterminate" if len(est) < 4 else ("accounts" if len(passed) >= 4 else "does not account")
        out[p] = {"verdict": v, "established_steps": [s["k"] for s in est], "passed_steps": passed}
    f_est = [s for s in steps if s["established"]["scale"]]
    in_d = [s["k"] for s in f_est if s["delta_a1"][0] < 0 and not above(s["delta_f"])]
    if any(out[p]["verdict"] == "accounts" for p in PARTS):
        note = "accounts: " + ", ".join(p for p in PARTS if out[p]["verdict"] == "accounts")
    elif len(in_d) >= 4:
        note = ("a1 is lower in the failing run and delta f is within 2 SE: the difference is in d, not in a part of SOAP's "
                "step; open (a path reading needs its own contract)")
    else:
        note = "no part passes: the shares are reported; open"
    out["a1_lower_with_delta_f_within_2SE_steps"] = in_d
    out["note"] = note
    return out


def seed_reading(results):
    """rate 0.025 across seeds (seed 6 fine; seeds 5 and 7 failing), unpaired SE (each seed has its own S)"""
    at = {s: {r["k"]: r for r in results[s]["states"] if abs(r["rate"] - 0.025) < 1e-12} for s in (5, 6, 7)}
    out = {"rate": 0.025, "note": "three seeds: a description, not a cause of the difference in a part; F14 finds no stall in "
                                  "seed 5's milder pair (0.02 / 0.025)", "parts": {}}
    for p in PARTS:
        n, per = SHARE[p], {}
        for s in (5, 7):
            rows = []
            for k in READ:
                x, y = at[s].get(k), at[6].get(k)
                if x is None or y is None or not (usable(x, p) and usable(y, p)):
                    continue
                dv = x["share"][n][0] - y["share"][n][0]
                se = math.sqrt(x["share"][n][1] ** 2 + y["share"][n][1] ** 2)
                rows.append({"k": k, "delta": dv, "se": se, "above": above([dv, se])})
            npass = sum(r["above"] for r in rows)
            per[str(s)] = {"steps": rows, "verdict": "indeterminate" if len(rows) < 4 else
                           ("differs, same order as the outcomes" if npass >= 4 else "not shown")}
        both = all(per[s]["verdict"].startswith("differs") for s in ("5", "7"))
        out["parts"][p] = {"per_failing_seed": per, "depends_on_seed_through_this_part": both}
    return out


def reading_selftest():
    """the rule on built inputs: a shortfall put in scale only is read as scale; with 3 established steps, indeterminate"""
    g = torch.Generator().manual_seed(7)
    n = 256
    idx = torch.randint(0, n, (NBOOT, n), generator=g)
    base = 1.0 + 0.05 * torch.randn(n, generator=g, dtype=F64)

    def state(a1, c_ok=True):
        seq = {"a1": a1 * base, "a": 0.8 * base, "b": 0.85 * base, "c": 0.9 * base, "d": 1.0 * base, "a_v": 0.8 * base}
        r = {"k": 0, "established": {"c_solved": c_ok, "d_solved": True}}
        r.update(shares(seq, idx))
        return r, seq
    (fr, fs), (gr, gs) = state(0.7), state(0.2)
    steps = [dict(pair_step(fr, gr, fs, gs, idx), k=k) for k in READ]
    v = pair_verdict(steps)
    assert v["scale"]["verdict"] == "accounts", v
    assert v["information"]["verdict"] == "does not account" and v["operator"]["verdict"] == "does not account", v
    assert abs(fr["nats"]["identity_residual"]) < 1e-12
    (hr, hs) = state(0.2, c_ok=False)
    v = pair_verdict([dict(pair_step(fr, hr, fs, hs, idx), k=k) for k in READ])
    assert v["information"]["verdict"] == "indeterminate" and v["scale"]["verdict"] == "accounts", v
    log("reading-rule self-test OK")


# ------------------------------------------------------------------------------------------------ main
def main():
    if ys.LOSS != "mse" or SEED not in RATES_ALL:
        sys.exit("q1r1_parts.py: MSE, seeds 5 6 7 only")
    if SMOKE and SEED != 6:
        sys.exit("q1r1_parts.py: the smoke is seed 6")
    for d in ("states", "corners"):
        os.makedirs(os.path.join(OUT, d), exist_ok=True)
    mods = (ys, bso, series, rootR, sg, sys.modules["diag"], sys.modules["soap"])
    RES["imports"] = {os.path.realpath(m.__file__): md5(m.__file__) for m in mods}
    RES["imports"][os.path.realpath(__file__)] = md5(__file__)
    for f, h in sorted(RES["imports"].items()):
        log("import md5 %s  %s" % (h, f))
    log("q1.r1 %s: seed %d device %s%s torch %s; %s" % (MODE, SEED, DEV, (" (%s)" % torch.cuda.get_device_name(0))
                                                        if DEV == "cuda" else "", torch.__version__, LABEL))
    reading_selftest()
    rates = [0.025] if SMOKE else RATES_ALL[SEED]
    reads = [22] if SMOKE else READ
    order = [22] if SMOKE else ORDER
    top = 22 if SMOKE else TOP
    refh = ref_held()
    for r in rates:
        if r not in refh:
            sys.exit("ABORT: rate %g not in the F1c json" % r)
    pool = bso.make_pool(K)                                    # as bso.main: drawn first, from ys.gs
    paths = {r: replay(r, pool, refh, reads, top) for r in rates}
    del pool
    t_replay = time.time() - T0
    dump()
    torch.backends.cuda.matmul.allow_tf32 = False              # the readings are float64
    sets = [ys.draw(N_SET, torch.Generator(device=DEV).manual_seed(base + SEED)) for base in (43000, 44000, 45000)]
    idx = torch.randint(0, N_SET, (NBOOT, N_SET), generator=torch.Generator().manual_seed(46000 + SEED))
    if DEV == "cuda":
        torch.cuda.reset_peak_memory_stats()
    partner = {}
    for fine, fail in PAIRS[SEED]:
        partner[fine], partner[fail] = fail, fine
    todo, done = list(order), 0
    while todo:
        k = todo.pop(0)
        for r in rates:
            RES["states"].append(analyse(paths[r][k], sets, idx, partner[r]))
            done += 1
            if done == 1:
                t1 = RES["states"][0]["seconds"]
                proj = t_replay + t1 * len(rates) * len(order)
                RES["projection_s"] = proj
                log("PROJECTION for this seed: %.0f s (%d states x %.0f s + replay %.0f s); limit 3600 s%s" %
                    (proj, len(rates) * len(order), t1, t_replay, "" if not SMOKE else " (CPU smoke: not a GPU time)"))
                if not SMOKE and proj > 3600:
                    todo = [kk for kk in todo if kk in (52, 97)]
                    RES["flags"].append("READ STEPS CUT to 22, 52, 97 (projection %.0f s > 3600 s): no part can reach 4 "
                                        "established steps, so every pair verdict is indeterminate" % proj)
                    log(RES["flags"][-1])
            dump()
        for fine, fail in (PAIRS[SEED] if not SMOKE else []):     # interim lines: a timeout leaves whole pairs
            a1 = {x["rate"]: x["points"]["a1"]["dec_S"] for x in RES["states"] if x["k"] == k}
            log("call %d pair %g/%g: a1 fine %.4e failing %.4e" % (k, fine, fail, a1[fine], a1[fail]))
    if DEV == "cuda":
        RES["peak_GPU_MiB"] = torch.cuda.max_memory_allocated() / 2 ** 20
        log("peak GPU memory %.0f MiB (stated limit 12000)" % RES["peak_GPU_MiB"])

    by = {(x["rate"], x["k"]): x for x in RES["states"]}
    seq_of = lambda r, k: torch.load(os.path.join(OUT, "corners", os.path.basename(paths[r][k])),  # noqa: E731
                                     map_location="cpu", weights_only=False)["decrease_per_sequence_S"]
    for fine, fail in (PAIRS[SEED] if not SMOKE else []):
        steps = [pair_step(by[(fine, k)], by[(fail, k)], seq_of(fine, k), seq_of(fail, k), idx)
                 for k in READ if (fine, k) in by and (fail, k) in by]
        v = pair_verdict(steps)
        RES["pairs"].append({"seed": SEED, "fine": fine, "failing": fail, "steps": steps, "verdict": v})
        for s in steps:
            log("PAIR %g/%g call %d: " % (fine, fail, s["k"]) + " ".join("d%s %+.4g(%.2g)" % ((n,) + tuple(s["delta_" + n]))
                for n in ("a1", "d", "f", "i", "o", "c", "ov")) + " established %s" % s["established"])
        log("VERDICT seed %d pair %g/%g: %s | %s" % (SEED, fine, fail, v["note"],
                                                    "; ".join("%s: %s" % (p, v[p]["verdict"]) for p in PARTS)))
    if not SMOKE:
        results = {SEED: RES}
        for s in (5, 6, 7):
            f = os.path.join(OUT, "..", "s%d" % s, "results.json")
            if s != SEED and os.path.exists(f):
                r = json.load(open(f))
                if r.get("complete") and r["imports"].get(os.path.realpath(__file__)) == md5(__file__):
                    results[s] = r
        if len(results) == 3:
            RES["seed_reading"] = seed_reading(results)
            for p in PARTS:
                x = RES["seed_reading"]["parts"][p]
                log("SEED %s: %s; seed 5 %s, seed 7 %s" % (p, "depends on the seed through this part"
                    if x["depends_on_seed_through_this_part"] else "not shown", x["per_failing_seed"]["5"]["verdict"],
                    x["per_failing_seed"]["7"]["verdict"]))
        else:
            log("seed reading: waits for the other seeds (complete results present for %s)" % sorted(results))
    RES["complete"] = True
    RES["seconds"] = time.time() - T0
    dump()
    log("done in %.0f s; flags %s" % (RES["seconds"], RES["flags"] or "none"))


if __name__ == "__main__":
    main()
