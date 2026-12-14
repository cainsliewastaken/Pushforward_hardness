#!/usr/bin/env python
"""mcos.py -- MCOS rev 2 (R20): on published SOAP's trajectory, is the error of the first moment m, as an estimate of the current
mean gradient, batch noise or old gradients?  MEASURE-ONLY.
Contract: bs_optimizer/active/inbox/2026-12-13_2354_propose-next_active.md (md5 pinned in run_mcos.sh).  1 seed (5), CE, one
optimizer's trajectory, six states, preliminary; single-problem (synthetic teacher-sequence bench).  Nothing here is a theory result.

Per state theta_k (k = 105 150 305 500 545 585; the weights after k calls of published SOAP, rate 0.025, seed 5):
  m      bias-corrected first moment of call k+1 (includes that call's batch gradient gB): soap_parts' m / (1 - 0.9^t), t = k.
  m-     SOAP's exp_avg before call k+1, rotated back to weights, no bias factor (DF21's |m-|).
  g_j    n = 96 group gradients of 32 iid sequences at theta_k: D (1024, seed 31001) as 32 consecutive groups, then F (2048,
         seed 31002) as 64 groups.  g_D = mean over D's 32 groups.  None of these sequences is in SOAP's training stream.
  metric Euclidean, and the step's loss metric |a|_M^2 = (P a)^T G (P a) (Proposition 5.3): P = soap_parts' operator,
         G = Psi^T H Psi / N on H (256 sequences, seed 31097, in no group) [stand-ins: order-2 CE truncation on 256 sequences;
         P's denominator includes gB].  One forward-mode product per vector (m and the 96 g_j); the sum by linearity.
  In each metric (i over the n groups):
         S  = (|sum g|^2 - sum |g_j|^2) / (n (n - 1))      unbiased for |gbar|^2
         s2 = sum |g_j - mean|^2 / (n - 1)                  one batch's noise energy (sigma^2)
         c  = m . mean(g)                                   unbiased for m . gbar
         E  = |m|^2 - 2 c + S                               unbiased for |m - gbar|^2 given m
         V  = S2 s2,  S2 = sum_i w_i^2, w_i = 0.1 0.9^(k+1-i) / (1 - 0.9^k), i = 2..k+1
         rho = V / E  (rhoM_k decides; rhoE_k Euclidean);  Q = |m|^2 - c^2 / S, rho_Q = V / Q (key rho_k, printed only)
         SEs by delete-one-group jackknife (H's draw is not carried).
Reading per state on rhoM: E_M - 2 SE <= 0 unresolved; >= 0.5 noise; <= 0.25 old gradients; else mixed.  At least 5 of 6 noise ->
averaging; at least 5 of 6 old gradients -> transport; else the reading does not order the two.
Checks (a miss: column-0 INVESTIGATE, exit 8, before any rho is computed): replay on F1c's held-out values exactly; call step
t = k; m at 150 and 500 equal to the saved repro_r22 files' (rel <= 1e-6); cos(m, g_D) = F22's within 0.0006; at k = 150
|g_D| = 0.1572 +- 0.0005 (DF21) and |m-| = 0.07717 +- 0.00005.  A non-finite value or a failed code cross-check also stops.

Env: YDEV (cpu|cuda, = the device in use), YOUT (new or empty folder), YSEED 5, YLOSS ce, YLR 0.025, YK 600.
     MCOS_SMOKE=1: tiny model (YB YT YD YV YHO set by the wrapper), K = YK, states 15 25 35, small groups; no pins, no F1c.
"""
import copy
import hashlib
import json
import math
import os
import sys
import time

HERE = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, HERE)
for _v in ("YDEV", "YOUT"):
    if _v not in os.environ:
        sys.exit("mcos.py: %s must be set" % _v)
import torch  # noqa: E402
import yardstick_seq as ys  # noqa: E402
if os.environ["YDEV"] != ys.DEV:      # device pinning: checked before any tensor of this script is made
    sys.exit("mcos.py: YDEV=%r but yardstick_seq picked %r (CPU smokes: env CUDA_VISIBLE_DEVICES= YDEV=cpu ...)"
             % (os.environ["YDEV"], ys.DEV))
if ys.LOSS != "ce":
    sys.exit("mcos.py: CE only (contract); YLOSS=%s" % ys.LOSS)
from torch.func import jvp  # noqa: E402
import stepgap as sg  # noqa: E402
from diag import soap_rot  # noqa: E402

SC = os.environ["SCRATCH"]
SOAP_DIR = os.path.realpath(os.path.join(SC, "swin_long24/code/optimizer/bench/third_party/soap"))
sys.path.insert(0, SOAP_DIR)
from soap import SOAP  # noqa: E402

E, DEV, B, T, O = ys.E, ys.DEV, ys.B, ys.T, ys.O
F64 = torch.float64
SMOKE = E("MCOS_SMOKE", "0") == "1"
OUT = os.environ["YOUT"]
LR, K = float(E("YLR", "0.025")), int(E("YK", "600"))
STATES = [15, 25, 35] if SMOKE else [105, 150, 305, 500, 545, 585]
SAVED = [15, 35] if SMOKE else [150, 500]                      # states with a saved repro_r22 file
ND_G, NF_G, GSZ, NH = (32, 64, 2, 8) if SMOKE else (32, 64, 32, 256)
SEED_D, SEED_F, SEED_H = 31001, 31002, 31097
NG = ND_G + NF_G
NEED_STATES = 5                                                # "at least 5 of 6" (contract, a convention)
F22_COS = {105: 0.048, 150: 0.049, 305: 0.009, 500: 0.075, 545: 0.121, 585: 0.160}
COS_TOL = 0.0006
GD150, GD150_TOL, MM150, MM150_TOL = 0.1572, 0.0005, 0.07717, 0.00005            # DF21
DF63_500 = {"g_D": 0.09506, "m_prev": 0.08177}                                   # record only (DF63)
MTOL = 1e-6
XTOL = 1e-6                                                    # code cross-checks only
F1C = (os.path.join(SC, "hn_logs/bso_A1_sweep0b/ce_s5.json"), "a9cde7cfa7983fead9a44a5b06d18384")
SAVED_DIR = os.path.join(SC, "hn_logs/bso_D4/repro_r22/states")
SAVED_MD5 = {150: "fcae3116e772a67c7e8d130ba9830d76", 500: "366d11c86e94ecb6b1be96ed4a571e8b"}
D4G_DIR = os.path.join(SC, "hn_logs/bso_D4/onestep_r26")
D4G_MD5 = {150: "7262183ee3a8a4cc641c490c42b3a945", 500: "c28f7f31bbaf962c0ae452f7e4c45235"}
LABEL = "1 seed (%d), CE, published SOAP's trajectory (rate %g), %d states, single-problem, preliminary" % (ys.SEED, LR, len(STATES))
T0 = time.time()
RES = {"script": "mcos.py", "labels": LABEL, "smoke": SMOKE, "complete": False, "states": {}}
FL = {"F": 0.0}                                                # F = one forward pass on B sequences


class Investigate(Exception):
    pass


def log(*a):
    print(*a, flush=True)


def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def pinned(path, want):
    if md5(path) != want:
        raise SystemExit("ABORT: %s md5 is not the pinned %s" % (path, want))
    return path


def imported_md5s():
    out = {}
    for m_ in list(sys.modules.values()):
        f = getattr(m_, "__file__", None)
        if f and os.path.isabs(f) and os.path.isfile(f):
            rf = os.path.realpath(f)
            if any(rf.startswith(r_ + os.sep) for r_ in (HERE, os.path.dirname(os.path.realpath(ys.__file__)), SOAP_DIR)):
                out[rf] = md5(rf)
    return out


def dump():
    tmp = os.path.join(OUT, "results.json.tmp")
    with open(tmp, "w") as f:
        json.dump(RES, f, indent=1, default=str, allow_nan=True)
    os.replace(tmp, os.path.join(OUT, "results.json"))


def need_finite(what, *vals):
    for v in vals:
        ok = bool(torch.isfinite(v).all()) if torch.is_tensor(v) else math.isfinite(v)
        if not ok:
            raise Investigate("non-finite value: %s" % what)


def tf32_off():
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.backends.cudnn.allow_tf32 = False


# ---------------------------------------------------------------- replay (bench/d3_scale.py replay, copied; F1c check as there)
def f1c_ref():
    if SMOKE:
        return None
    pinned(*F1C)
    arms = [a for a in json.load(open(F1C[0]))["res"] if a["arm"].get("opt") == "soap" and abs(float(a["arm"]["lr0"]) - LR) < 1e-12]
    if len(arms) != 1:
        raise SystemExit("ABORT: F1c json has %d soap arms at rate %g (need 1)" % (len(arms), LR))
    return {int(k): h for k, _, h in arms[0]["hl"]}


def replay(need):
    """published SOAP at (LR, K) (betas 0.9/0.95, wd 0, pf 10, lr = LR (1 - (k-1)/K)), torch defaults.  For every j in need:
    theta_j (before call j+1), SOAP's state and the batch gradient of call j+1."""
    pool = sg.bso.make_pool(K)
    p = {k: v.clone().requires_grad_(True) for k, v in ys.init(ys.SEED).items()}
    names = list(p.keys())
    opt = SOAP(list(p.values()), lr=LR, betas=(0.9, 0.95), weight_decay=0.0, precondition_frequency=10)
    ref = f1c_ref()
    keep, chk = {}, {"n": 0, "exact": 0, "mismatch": []}
    last = max(need) + 1
    if last > K:
        raise SystemExit("ABORT: state %d needs call %d > K %d" % (max(need), last, K))
    for k in range(1, last + 1):
        x, y = pool[0][(k - 1) * B:k * B], pool[1][(k - 1) * B:k * B]
        for g in opt.param_groups:
            g["lr"] = LR * (1 - (k - 1) / K)
        j = k - 1
        if j in need:
            th = {kk: v.detach().clone() for kk, v in p.items()}
            lr_call = opt.param_groups[0]["lr"]
        opt.zero_grad()
        ys.loss_fn(ys.fwd(p, x), y).backward()
        if j in need:
            pre = {kk: copy.deepcopy(opt.state[p[kk]]) for kk in names}
            gB = {kk: p[kk].grad.detach().clone() for kk in names}
        opt.step()
        FL["F"] += 4.14
        if j in need:
            keep[j] = {"th": th, "pre": pre, "gB": gB, "lr_call": lr_call}
        if ref is not None and k % ys.EVAL == 0:
            with torch.no_grad():
                h = ys.held({kk: v.detach() for kk, v in p.items()})
            chk["n"] += 1
            if k in ref and h == ref[k]:
                chk["exact"] += 1
            else:
                chk["mismatch"].append([k, h, ref.get(k)])
    return keep, chk


# ---------------------------------------------------------------- bench/d3_scale.py soap_parts, verbatim in substance
def soap_parts(pre, gB, lr_call, tf32):
    """a1s3_split.py:106-131 as in d3_scale.py: m in float64 (exp_avg after the call's update, projected back), the operator P,
    and the call's step count t (soap.py's own)"""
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
        ea[kk] = st["exp_avg"].clone().mul_(0.9).add_(gp, alpha=0.1)
        den[kk] = st["exp_avg_sq"].clone().mul_(0.95).add_(gp.square(), alpha=0.05).sqrt().add_(1e-8)
        Q[kk] = st["Q"]
        t = int(st["step"]) + 1
    ss = lr_call * (1 - 0.95 ** t) ** 0.5 / (1 - 0.9 ** t)
    Q64 = {kk: [q if len(q) == 0 else q.to(F64) for q in Q[kk]] for kk in ea}
    m = {kk: sg.soap_back(ea[kk].to(F64), Q64[kk]) for kk in ea}
    P = lambda g: {kk: -ss * sg.soap_back(soap_rot(g[kk], Q64[kk]) / den[kk].to(F64), Q64[kk]) for kk in g}  # noqa: E731
    return m, P, {"soap_step_t": t, "step_size": ss, "lr_of_call": lr_call}


def m_prev(pre):
    """SOAP's memory before the call, in weight space (no bias factor; DF21's m-)"""
    out = {}
    for kk, st in pre.items():
        Q64 = [q if len(q) == 0 else q.to(F64) for q in st["Q"]]
        out[kk] = sg.soap_back(st["exp_avg"].to(F64), Q64)
    return out


def load_saved(path, k):
    """a repro_r22 state file (d4_onestep.py cmd_replay's layout)"""
    S = torch.load(path, map_location=DEV)
    if S["k"] != k:
        raise SystemExit("ABORT: %s holds k = %s, not %d" % (path, S["k"], k))
    pre = {n: S["state"][n] for n in S["names"]}
    return {"th": {n: S["theta"][n] for n in S["names"]}, "pre": pre, "gB": {n: S["gB"][n] for n in S["names"]},
            "lr_call": S["lr_call"]}


def smoke_save(rec, path, k):
    """smoke only: a replayed state written in the repro_r22 layout, so the loader path runs on the tiny model"""
    names = list(rec["th"])
    torch.save({"k": k, "names": names, "theta": rec["th"], "gB": rec["gB"], "lr_call": rec["lr_call"],
                "state": {n: {kk: rec["pre"][n][kk] for kk in ("exp_avg", "exp_avg_sq", "Q", "step")} for n in names}}, path)


# ---------------------------------------------------------------- vectors and estimators
def flat(d, keys):
    return torch.cat([d[k].reshape(-1) for k in keys]).to(F64)


def stats(K_, S2):
    """K_: (n+1) x (n+1) Gram (index 0 = m, 1.. = the group gradients) in one metric, a float64 CPU tensor.  Returns the point
    values, their delete-one-group jackknife SEs, and r_eff = (tr C)^2 / tr C^2 of the group noise covariance C (plug-in,
    biased low; a record)."""
    m2 = float(K_[0, 0])
    G = K_[1:, 1:]
    kv = K_[0, 1:]
    n = G.shape[0]
    rows, dg = G.sum(1), torch.diagonal(G)
    tot, dsum, ksum = float(G.sum()), float(dg.sum()), float(kv.sum())

    def point(n_, tot_, d_, k_):
        S = (tot_ - d_) / (n_ * (n_ - 1))
        s2 = (d_ - tot_ / n_) / (n_ - 1)
        c = k_ / n_
        Ev = m2 - 2 * c + S
        V = S2 * s2
        Q = m2 - c * c / S if S > 0 else float("nan")
        return {"S": S, "sigma2": s2, "c": c, "E": Ev, "V": V, "rho": V / Ev if Ev != 0 else float("nan"), "Q": Q,
                "rho_Q": V / Q if (S > 0 and Q != 0) else float("nan")}

    full = point(n, tot, dsum, ksum)
    loo = [point(n - 1, tot - 2 * float(rows[j]) + float(dg[j]), dsum - float(dg[j]), ksum - float(kv[j])) for j in range(n)]
    se = {}
    for key in ("S", "sigma2", "c", "E", "rho", "rho_Q"):
        v = [r[key] for r in loo]
        mu = sum(v) / n
        se[key] = math.sqrt((n - 1) / n * sum((a - mu) ** 2 for a in v))
    C = G - rows[:, None] / n - rows[None, :] / n + tot / n ** 2
    tr, tr2 = float(torch.diagonal(C).sum()), float((C * C).sum())
    full["r_eff"] = tr * tr / tr2 if tr2 > 0 else float("nan")
    full["m2"] = m2
    full["SE"] = se
    return full


def selftest_stats():
    """code check of stats() against the same estimators written on explicit vectors (CPU, synthetic numbers)"""
    g = torch.Generator().manual_seed(1)
    n, d = 12, 30
    mm = torch.randn(d, dtype=F64, generator=g)
    X = torch.randn(n, d, dtype=F64, generator=g) + 0.3
    A = torch.cat([mm[None], X])
    got = stats(A @ A.T, 1 / 19)

    def direct(idx):
        Y = X[idx]
        n_ = Y.shape[0]
        S = float((Y.sum(0) @ Y.sum(0) - (Y * Y).sum()) / (n_ * (n_ - 1)))
        s2 = float(((Y - Y.mean(0)) ** 2).sum() / (n_ - 1))
        c = float(mm @ Y.mean(0))
        return S, s2, c, float(mm @ mm) - 2 * c + S

    S, s2, c, Ev = direct(list(range(n)))
    loo = [direct([i for i in range(n) if i != j])[3] for j in range(n)]
    se = math.sqrt((n - 1) / n * sum((a - sum(loo) / n) ** 2 for a in loo))
    for a, b in ((got["S"], S), (got["sigma2"], s2), (got["c"], c), (got["E"], Ev), (got["SE"]["E"], se)):
        if not abs(a - b) <= 1e-9 * max(1.0, abs(b)):
            raise Investigate("stats() differs from the direct computation: %.15g vs %.15g" % (a, b))
    log("SELFTEST stats OK")


def read_state(sm):
    if not sm["E"] - 2 * sm["SE"]["E"] > 0:
        return "unresolved"
    if sm["rho"] >= 0.5:
        return "noise"
    if sm["rho"] <= 0.25:
        return "old gradients"
    return "mixed"


def weights_S2(k):
    w = [0.1 * 0.9 ** (k + 1 - i) / (1 - 0.9 ** k) for i in range(2, k + 2)]
    if not abs(sum(w) - 1) < 1e-9:
        raise Investigate("k=%d: memory weights sum to %.12g" % (k, sum(w)))
    return sum(v * v for v in w)


def group_grads(th, x, y, ng):
    out = []
    for j in range(ng):
        out.append(sg.big_grad(th, x[j * GSZ:(j + 1) * GSZ], y[j * GSZ:(j + 1) * GSZ]))
        FL["F"] += 3 * GSZ / B
    return out


def gn_factor(th, v, xH, chunk=128):
    """t = S dz on H along v, one forward-mode product: S dz = sqrt(p) (dz - p.dz), so t_a . t_b / N = a^T G b (N = sequences x
    positions; G as stepgap.Gv)"""
    out = []
    for i in range(0, xH.shape[0], chunk):
        xc = xH[i:i + chunk]
        z, dz = jvp(lambda q: ys.fwd(q, xc), (th,), (v,))
        pr = torch.softmax(z, -1)
        out.append((pr.sqrt() * (dz - (pr * dz).sum(-1, keepdim=True))).reshape(-1))
    FL["F"] += 3 * xH.shape[0] / B
    return torch.cat(out)


def key_line(key, v):
    log("%s = %.6g" % (key, v) if math.isfinite(v) else "%s undefined" % key)


def run():
    if not SMOKE and (ys.SEED, K, LR) != (5, 600, 0.025):
        raise SystemExit("ABORT: gated run needs YSEED=5 YK=600 YLR=0.025 (got %s %s %s)" % (ys.SEED, K, LR))
    selftest_stats()
    tf32_default = bool(torch.backends.cuda.matmul.allow_tf32)
    RES["tf32_in_replay"] = tf32_default
    keep, chk = replay(STATES)
    RES["F1c_check"] = chk
    if not SMOKE:
        log("F1c check: %d held-out points, exactly equal %d, mismatches %d" % (chk["n"], chk["exact"], len(chk["mismatch"])))
        if chk["mismatch"] or chk["n"] == 0:
            raise Investigate("replay mismatch against F1c: %s" % chk["mismatch"][:5])
    keys = list(keep[STATES[0]]["th"].keys())

    # m from the saved files (contract check at 150 and 500)
    mm = {}
    for k in STATES:
        rec = keep[k]
        m, P, call = soap_parts(rec["pre"], rec["gB"], rec["lr_call"], tf32_default)
        if call["soap_step_t"] != k:
            raise Investigate("k=%d: SOAP's call step t = %d, not k" % (k, call["soap_step_t"]))
        mm[k] = (m, P, call)
    for k in SAVED:
        if SMOKE:
            path = os.path.join(OUT, "state_k%d.pt" % k)
            smoke_save(keep[k], path, k)
        else:
            path = pinned(os.path.join(SAVED_DIR, "state_k%d.pt" % k), SAVED_MD5[k])
        S = load_saved(path, k)
        ms = soap_parts(S["pre"], S["gB"], S["lr_call"], tf32_default)[0]
        a, b = flat(mm[k][0], keys), flat(ms, keys)
        rel = float((a - b).norm() / b.norm())
        th_rel = float((flat(keep[k]["th"], keys) - flat(S["th"], keys)).norm() / flat(S["th"], keys).norm())
        log("REPLAY k=%d: m vs saved file rel %.3g (limit %g); theta rel %.3g; file %s" % (k, rel, MTOL, th_rel, path))
        RES.setdefault("saved", {})[k] = {"file": path, "m_rel": rel, "theta_rel": th_rel}
        if not rel <= MTOL:
            raise Investigate("k=%d: m from the replay differs from the saved file (rel %.3g > %g)" % (k, rel, MTOL))

    # sets: TF32 off at draws and measurements
    tf32_off()
    xD, yD = ys.draw(ND_G * GSZ, torch.Generator(device=DEV).manual_seed(SEED_D))
    xF, yF = ys.draw(NF_G * GSZ, torch.Generator(device=DEV).manual_seed(SEED_F))
    xH, _ = ys.draw(NH, torch.Generator(device=DEV).manual_seed(SEED_H))
    RES["sets"] = {"D": [SEED_D, ND_G, GSZ], "F": [SEED_F, NF_G, GSZ], "H": [SEED_H, NH]}

    # ---- phase 1: D's groups, the norms and the checks, all states, before any rho
    base, bad = {}, []
    for k in STATES:
        th = {n: keep[k]["th"][n].detach().to(F64) for n in keys}
        m, P, call = mm[k]
        mh = {n: m[n] / (1 - 0.9 ** call["soap_step_t"]) for n in keys}
        gj = group_grads(th, xD, yD, ND_G)
        fm, fg = flat(mh, keys), flat({n: sum(g[n] for g in gj) / ND_G for n in keys}, keys)
        fprev, fB = flat(m_prev(keep[k]["pre"]), keys), flat(keep[k]["gB"], keys)
        need_finite("k=%d: m, g_D, m- or gB" % k, fm, fg, fprev, fB)
        big = flat(sg.big_grad(th, xD, yD), keys)
        FL["F"] += 3 * xD.shape[0] / B
        xrel = float((fg - big).norm() / big.norm())
        if not xrel <= XTOL:
            raise Investigate("k=%d: mean of D's group gradients differs from big_grad(D) (rel %.3g)" % (k, xrel))
        nm, ng = float(fm.norm()), float(fg.norm())
        cos = float(fm @ fg) / (nm * ng)
        a = float(fm @ fg) / (ng * ng)
        rec = {"m": nm, "m_prev": float(fprev.norm()), "g_D": ng, "gB": float(fB.norm()), "cos": cos, "a": a, "a_g_D": abs(a) * ng,
               "m_off_g_D": float((fm - a * fg).norm()), "soap_call": call}
        need_finite("k=%d: cos" % k, cos)
        log("NORMS k=%d |m| %.6g |m-| %.6g |g_D| %.6g |gB| %.6g a=m.g_D/|g_D|^2 %.6g |a g_D| %.6g |m - a g_D| %.6g"
            % (k, nm, rec["m_prev"], ng, rec["gB"], a, rec["a_g_D"], rec["m_off_g_D"]))
        key_line("cos_%d" % k, cos)
        if not SMOKE:
            if abs(cos - F22_COS[k]) > COS_TOL:
                bad.append("k=%d cos(m, g_D) %.5f vs F22 %.3f" % (k, cos, F22_COS[k]))
            if k == 150 and abs(ng - GD150) > GD150_TOL:
                bad.append("k=150 |g_D| %.6g vs DF21 %g" % (ng, GD150))
            if k == 150 and abs(rec["m_prev"] - MM150) > MM150_TOL:
                bad.append("k=150 |m-| %.6g vs DF21 %g" % (rec["m_prev"], MM150))
            if k == 500:
                log("RECORD k=500: |g_D| %.6g (DF63 %g), |m-| %.6g (DF63 %g)" % (ng, DF63_500["g_D"], rec["m_prev"], DF63_500["m_prev"]))
        base[k] = (rec, th, mh, gj)
        RES["states"][k] = rec
        dump()
    if bad:
        raise Investigate("indexing or code check missed: " + "; ".join(bad))

    # D's 8 group means at the saved states, in d4_onestep.py's x_groups layout (four consecutive groups of D each)
    for k in SAVED:
        gj = base[k][3]
        x8 = [{n: sum(g[n] for g in gj[4 * i:4 * i + 4]) / 4 for n in keys} for i in range(8)]
        path = os.path.join(OUT, "x_groups_k%d.pt" % k)
        torch.save({"k": k, "names": keys, "rows_each": 4 * GSZ, "set": "D (seed %d), index order" % SEED_D,
                    "x_groups": {n: torch.stack([x[n].cpu() for x in x8]) for n in keys}}, path)
        RES["states"][k]["x_groups"] = {"path": path, "md5": md5(path)}
        if not SMOKE:
            d4 = torch.load(pinned(os.path.join(D4G_DIR, "x_groups_k%d.pt" % k), D4G_MD5[k]), map_location="cpu")
            rel = max(float((flat({n: d4["x_groups"][n][i] for n in keys}, keys) - flat(x8[i], keys).cpu()).norm()
                            / flat(x8[i], keys).norm()) for i in range(8))
            RES["states"][k]["x_groups"]["max_rel_vs_D4"] = rel
            log("RECORD k=%d: D's 8 group means vs D4's x_groups (onestep_r26), max rel %.3g" % (k, rel))

    # ---- phase 2: F's groups, H products, the estimators
    labels = {}
    for k in STATES:
        tk = time.time()
        rec, th, mh, gj = base[k]
        P = mm[k][1]
        gj = gj + group_grads(th, xF, yF, NF_G)
        vecs = [mh] + gj
        A = torch.stack([flat(v, keys) for v in vecs])
        need_finite("k=%d: group gradients" % k, A)
        KE = (A @ A.T).cpu()
        Th = None
        for i, v in enumerate(vecs):
            t = gn_factor(th, P(v), xH)
            if Th is None:
                Th = torch.empty(len(vecs), t.numel(), dtype=F64, device=t.device)
            Th[i] = t
        need_finite("k=%d: forward-mode products on H" % k, Th)
        N = xH.shape[0] * T
        KM = (Th @ Th.T).cpu() / N
        # code check: |m|_M^2 against a Gauss-Newton product on H (stepgap.Gv)
        w = P(mh)
        ref = float(flat(w, keys) @ flat(sg.Gv(th, xH, w), keys))
        FL["F"] += 6 * xH.shape[0] / B
        xrel = abs(float(KM[0, 0]) - ref) / abs(ref)
        if not xrel <= XTOL:
            raise Investigate("k=%d: |m|_M^2 %.12g differs from w^T Gv(H, w) %.12g (rel %.3g)" % (k, float(KM[0, 0]), ref, xrel))
        S2 = weights_S2(k)
        se_, sm = stats(KE, S2), stats(KM, S2)
        for nm_, st in (("Euclidean", se_), ("metric M", sm)):
            need_finite("k=%d %s: S, sigma2, c, E, V, rho or an SE" % (k, nm_), st["S"], st["sigma2"], st["c"], st["E"], st["V"],
                        st["rho"], st["SE"]["E"], st["SE"]["rho"])
        cls = read_state(sm)
        labels[k] = cls
        rec.update({"S2": S2, "euclid": se_, "M": sm, "reading": cls, "m_M_crosscheck_rel": xrel, "seconds": time.time() - tk})
        for nm_, st in (("E", se_), ("M", sm)):
            E_s2 = st["E"] / st["sigma2"] if st["sigma2"] else float("nan")
            log("EST k=%d [%s] |m|^2 %.6g S %.6g (SE %.3g) c %.6g (SE %.3g) sigma^2 %.6g (SE %.3g) S2 %.6g V %.6g E %.6g (SE %.3g) "
                "E/sigma^2 %.4g Q %.6g r_eff %.3g" % (k, nm_, st["m2"], st["S"], st["SE"]["S"], st["c"], st["SE"]["c"],
                                                     st["sigma2"], st["SE"]["sigma2"], S2, st["V"], st["E"], st["SE"]["E"], E_s2,
                                                     st["Q"], st["r_eff"]))
        low = math.sqrt(se_["S"] / (se_["S"] + se_["sigma2"] / ND_G)) if se_["S"] > 0 else float("nan")
        rec["cos_factor_from_g_D_noise"] = low
        log("GDNOISE k=%d sqrt(S / (S + sigma^2/%d)) %.4g" % (k, ND_G, low))
        key_line("rhoM_%d" % k, sm["rho"])
        key_line("rhoE_%d" % k, se_["rho"])
        key_line("rho_%d" % k, se_["rho_Q"])
        log("STATE %d: rho_M %.4g (SE %.2g) rho_E %.4g (SE %.2g) rho_Q %.4g (SE %.2g, printed only) | E_M - 2 SE %.4g -> %s"
            % (k, sm["rho"], sm["SE"]["rho"], se_["rho"], se_["SE"]["rho"], se_["rho_Q"], se_["SE"]["rho_Q"],
               sm["E"] - 2 * sm["SE"]["E"], cls))
        dump()

    cnt = {c: sum(1 for v in labels.values() if v == c) for c in ("noise", "old gradients", "mixed", "unresolved")}
    nxt = "averaging" if cnt["noise"] >= NEED_STATES else ("transport" if cnt["old gradients"] >= NEED_STATES else "not ordered")
    RES["counts"], RES["next_item"] = cnt, nxt
    head = "%-5s %-9s %-9s %-9s %-9s %-9s %-9s %-9s %s" % ("k", "cos", "rho_M", "SE", "rho_E", "SE", "rho_Q", "E/s2_E", "reading")
    rows = [head]
    for k in STATES:
        r = RES["states"][k]
        rows.append("%-5d %-9.4g %-9.4g %-9.2g %-9.4g %-9.2g %-9.4g %-9.4g %s" % (
            k, r["cos"], r["M"]["rho"], r["M"]["SE"]["rho"], r["euclid"]["rho"], r["euclid"]["SE"]["rho"], r["euclid"]["rho_Q"],
            r["euclid"]["E"] / r["euclid"]["sigma2"], r["reading"]))
    with open(os.path.join(OUT, "table.txt"), "w") as f:
        f.write(LABEL + "\n" + "\n".join(rows) + "\n")
    for row in rows:
        log("TABLE " + row)
    log("READING: next item = %s (noise %d, old gradients %d, mixed %d, unresolved %d of %d states; 5 of 6 needed; a convention, "
        "not a test; %s)" % (nxt, cnt["noise"], cnt["old gradients"], cnt["mixed"], cnt["unresolved"], len(STATES), LABEL))


def main():
    if os.path.exists(OUT) and os.listdir(OUT):
        sys.exit("ABORT: %s exists and is not empty (each run writes to a new folder)" % OUT)
    os.makedirs(OUT, exist_ok=True)
    RES["settings"] = {"YDEV": os.environ["YDEV"], "seed": ys.SEED, "LR": LR, "K": K, "states": STATES,
                       "model": {"T": T, "V": ys.V, "D": ys.D, "NB": ys.NB, "B": B}, "torch": torch.__version__,
                       "host": os.uname().nodename}
    RES["imports_start"] = imported_md5s()
    log("CONFIG %s" % json.dumps(RES["settings"]))
    for f_, h_ in sorted(RES["imports_start"].items()):
        log("PROVENANCE import md5 %s  %s" % (h_, f_))
    rc = 1
    try:
        run()
        rc = 0
        RES["complete"] = True
    except Investigate as e:
        RES["investigate"] = str(e)
        log("INVESTIGATE %s" % e)
        rc = 8
    finally:
        RES["imports_end"] = imported_md5s()
        if rc == 0 and RES["imports_end"] != RES["imports_start"]:
            log("IMPORTS CHANGED during the run")
            rc = 7
            RES["complete"] = False
        RES["flops_F"] = FL["F"]
        RES["flops"] = FL["F"] * sg.bso.F_FWD
        RES["wall_s"] = time.time() - T0
        dump()
        log("MCOS flops %.4g F (%.3g flops) wall %.0fs rc %d" % (FL["F"], RES["flops"], RES["wall_s"], rc))
    if rc == 0:
        log("MCOS OK")
    return rc


if __name__ == "__main__":
    sys.exit(main())
