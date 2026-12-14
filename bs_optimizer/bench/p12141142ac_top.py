#!/usr/bin/env python
"""p12141142ac_top.py -- task P12141142ac (contract bs_optimizer/active/inbox/2026-12-14_1133_propose-next_active.md).
MEASURE-ONLY: nothing is stepped, replayed or scored.

Why is the top eigenvalue of G_D larger in the failing MSE run (published SOAP, rate 0.03 against 0.025, seed 6)?
At each of q1.r1's six matched saved states, on D (1024 sequences, generator seed 43000 + 6, drawn as q1r1u2_cg.py does),
G_D v = stepgap.Gv(theta, xD, v) [truncation: order 1 Gauss-Newton on D]; float64, TF32 off.
  Lanczos with full reorthogonalisation (two Gram-Schmidt passes) for the top two eigenpairs of
  (i) the body block P G_D P, P = the projection that sets the head and hb entries to zero, and (ii) the whole G_D,
  from one fixed random start (CPU generator seed START_SEED), until both pairs have |Gv - theta v|/theta <= 1e-6 or 120 steps.
On the body block dz = head . dc with c = LN(h) at the last LayerNorm, y~ = h - mean h, s = sqrt(mean y~^2 + 1e-6),
e = s dc = dy~ - c (c . dy~)/D.  With means over D's positions, S = median_p s_p (the median is a choice):
  R = mean|head dc|^2 / mean|dc|^2   read-out gain (<= sigma_max(head)^2)
  K = S^2 mean|dc|^2 / mean|e|^2     singularity factor
  U = mean|e|^2 / S^2                upstream factor
  theta_b = R K U                    (identity of the definitions)
Delta = ln(theta_b,fail / theta_b,fine) = Delta_R + Delta_K + Delta_U at each matched call; a factor carries if
Delta_X >= Delta / 2 (a chosen criterion).  Each run is split at its own maximiser: the split describes theta_b and is not a
cause or a one-factor counterfactual.  R and K here are not the region R or a kernel.
Second eigenvector: where theta_b2 / theta_b > 0.9 the factors are also formed on it; if a carrying set differs, the call is
"not unique".  A second pair still unconverged at 120 steps counts as close when (theta_2 + |residual|) / theta_1 > 0.9, and
the call is then "not unique".

Env: YOUT, YDEV, YLOSS=mse, YSEED=6 (required); YIN (DF92's folder, default $SCRATCH/hn_logs/bso_q1r1u2/s6);
YSTATES (q1.r1's states, default $SCRATCH/hn_logs/bso_q1r1/s6/states); YBENCH (bench modules, default this file's folder).
argv[1]: smoke | run.  Smoke: one state, 64 sequences; code paths only, no number is read (the CPU draw of D differs, so
the comparison with DF92's theta_max is reported, not enforced).
Exit: 0; 8 a check failed or a non-finite value ("P12141142AC INVESTIGATE: ...").
"""
import hashlib
import json
import math
import os
import subprocess
import sys
import time

MODE = sys.argv[1] if len(sys.argv) > 1 else ""
if MODE not in ("smoke", "run"):
    sys.exit("usage: p12141142ac_top.py smoke|run")
for _v in ("YOUT", "YDEV", "YLOSS", "YSEED"):
    if _v not in os.environ:
        sys.exit("p12141142ac_top.py: %s must be set" % _v)
if os.environ["YLOSS"] != "mse" or os.environ["YSEED"] != "6":
    sys.exit("p12141142ac_top.py: YLOSS=mse and YSEED=6 only")

import numpy as np  # noqa: E402
import torch  # noqa: E402
from torch.func import jvp  # noqa: E402

HERE = os.path.dirname(os.path.realpath(__file__))
BENCH = os.path.realpath(os.environ.get("YBENCH", HERE))
sys.path.insert(0, BENCH)
import yardstick_seq as ys  # noqa: E402
import stepgap as sg  # noqa: E402

if os.environ["YDEV"] != ys.DEV:
    sys.exit("p12141142ac_top.py: YDEV=%s but the device picked is %s" % (os.environ["YDEV"], ys.DEV))

DEV, F64, SEED = ys.DEV, torch.float64, ys.SEED
SMOKE = MODE == "smoke"
if not SMOKE and DEV != "cuda":
    sys.exit("p12141142ac_top.py: run mode needs the GPU (D is the GPU draw)")
OUT = os.environ["YOUT"]
IN = os.environ.get("YIN") or os.path.join(os.environ["SCRATCH"], "hn_logs/bso_q1r1u2/s6")
STATES = os.environ.get("YSTATES") or os.path.join(os.environ["SCRATCH"], "hn_logs/bso_q1r1/s6/states")
T0 = time.time()

RESULTS_MD5 = "9d69a6b9d1ea4b6f232466de145a8757"
STATE_MD5 = {(0.025, 22): "39cda99f3d75aa278cdfebda0e4a1b7d", (0.025, 52): "27dc1416f52c2bf15999b27b5c1ce854",
             (0.025, 97): "5d78241b34428cd2775378d43cb6e564", (0.03, 22): "b308614897f45d496af59bf5eb33f6ca",
             (0.03, 52): "3cb1bd4458c01a91e6310aceb97a0769", (0.03, 97): "9cd52d55c0a46bdfd59b90d3fb054260"}
FINE, FAIL = 0.025, 0.03
CALLS = (22, 52, 97)
ORDER = [(r, k) for k in CALLS for r in (FINE, FAIL)]
N_SET = 64 if SMOKE else 1024
STEPS, TOL, CLOSE, START_SEED = 120, 1e-6, 0.9, 7
THETA_REL, BOUND_REL, QUAD_REL, IDENT_REL, MODEL_REL = 1e-3, 1e-6, 1e-8, 1e-10, 1e-10
LN_EPS = 1e-6                                   # yardstick_seq.ln's constant
HEADS = ("head", "hb")
FACTORS = ("R", "K", "U")
LABEL = ("1 seed (6), MSE, published SOAP rates 0.025 and 0.03, calls 22 52 97, single problem (synthetic teacher-sequence "
         "bench), preliminary, per state only; [truncation: order 1 Gauss-Newton G_D on D, %d sequences, seed %d; Lanczos "
         "<= %d steps to %g]; R = read-out gain, K = singularity factor, U = upstream factor%s"
         % (N_SET, 43000 + SEED, STEPS, TOL, "; SMOKE, nothing measured is kept" if SMOKE else ""))
RES = {"labels": LABEL, "task": "P12141142ac", "mode": MODE, "seed": SEED, "complete": False, "flags": [], "states": [],
       "inputs": {}, "settings": {"N_D": N_SET, "seed_D": 43000 + SEED, "lanczos_steps": STEPS, "tol": TOL,
                                  "start_seed": START_SEED, "close": CLOSE, "in_dir": IN, "states_dir": STATES,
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
    print("P12141142AC INVESTIGATE: " + why, flush=True)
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


def rel(a, b):
    return abs(a - b) / max(abs(b), 1e-300)


# ------------------------------------------------------------------------------------------------ Lanczos
def lanczos(op, v0, steps=STEPS, tol=TOL):
    """top two eigenpairs of the symmetric operator op on flat float64 vectors, full reorthogonalisation.  Returns a dict:
    theta (2), vec (2), resid (2: the TRUE |op v - theta v| / theta), steps, converged (2)"""
    q = v0 / v0.norm()
    Q = torch.zeros(steps, q.numel(), dtype=F64, device=q.device)
    al, be = [], []
    Y = th = None
    for j in range(steps):
        Q[j] = q
        w = op(q)
        if not bool(torch.isfinite(w).all()):
            halt("non-finite G v at Lanczos step %d" % (j + 1))
        a = float(q @ w)
        al.append(a)
        w = w - a * q - (be[-1] * Q[j - 1] if j else 0.0)
        for _ in range(2):
            w = w - Q[:j + 1].T @ (Q[:j + 1] @ w)
        b = float(w.norm())
        T = np.diag(al) + np.diag(be, 1) + np.diag(be, -1)
        ev, S = np.linalg.eigh(T)
        done = b <= 1e-14 * max(abs(ev[-1]), 1.0)
        est = [b * abs(S[-1, -1 - i]) / abs(ev[-1 - i]) if j >= i else float("inf") for i in range(2)]
        if j >= 1 and (max(est) <= 0.5 * tol or done or j == steps - 1):
            th = [float(ev[-1]), float(ev[-2])]
            Y = []
            for i in range(2):
                y = torch.as_tensor(S[:, -1 - i].copy(), dtype=F64, device=q.device) @ Q[:j + 1]
                Y.append(y / y.norm())
            break
        if done:
            halt("Lanczos broke down at step %d" % (j + 1))
        be.append(b)
        q = w / b
    out = {"theta": [], "vec": Y, "resid": [], "steps": len(al)}
    for i in range(2):
        Gy = op(Y[i])
        t = float(Y[i] @ Gy)
        if not (math.isfinite(t) and t > 0):
            halt("Rayleigh quotient %r of eigenpair %d is not positive" % (t, i + 1))
        out["theta"].append(t)
        out["resid"].append(float((Gy - t * Y[i]).norm()) / t)
    out["converged"] = [r <= tol for r in out["resid"]]
    return out


class Flat:
    """flat float64 vector <-> parameter dict, in the state's key order"""

    def __init__(self, th):
        self.keys = list(th)
        self.shapes = [th[k].shape for k in self.keys]
        self.sizes = [th[k].numel() for k in self.keys]
        body = [torch.zeros(n, dtype=F64) if k in HEADS else torch.ones(n, dtype=F64)
                for k, n in zip(self.keys, self.sizes)]
        self.body = torch.cat(body).to(DEV)

    def flat(self, d):
        return torch.cat([d[k].reshape(-1) for k in self.keys])

    def tree(self, v):
        return {k: x.reshape(s) for k, x, s in zip(self.keys, v.split(self.sizes), self.shapes)}


# ------------------------------------------------------------------------------------------------ the model's internals
def trace(p, x):
    """yardstick_seq.fwd with the inputs of every LayerNorm and every tanh returned (checked against ys.fwd per state)"""
    h = p["emb"][x] + p["pos"]
    lns, tanhs = [], []
    for b in range(ys.NB):
        lns.append(("b%d.LNa" % b, h))
        a = ys.ln(h)
        att = torch.softmax((a @ p["b%d.q" % b].T) @ (a @ p["b%d.k" % b].T).transpose(-1, -2) / math.sqrt(ys.D) + ys.MASK, -1)
        h = h + (att @ (a @ p["b%d.v" % b].T)) @ p["b%d.o" % b].T
        lns.append(("b%d.LNm" % b, h))
        m = ys.ln(h)
        u = m @ p["b%d.w1" % b].T + p["b%d.c1" % b]
        tanhs.append(("b%d" % b, u))
        h = h + torch.tanh(u) @ p["b%d.w2" % b].T + p["b%d.c2" % b]
    lns.append(("LNf", h))
    return lns, tanhs


def ln_scale(h):
    y = h - h.mean(-1, keepdim=True)
    return (y.pow(2).mean(-1) + LN_EPS).sqrt()


def chunks(x, n=128):
    for i in range(0, x.shape[0], n):
        yield x[i:i + n]


@torch.no_grad()
def sources(th, x):
    """per LayerNorm source: s at every position of D; largest |tanh input| per block; the check of trace against ys.fwd"""
    s, tmax, miss = {}, {}, 0.0
    for xc in chunks(x):
        lns, tanhs = trace(th, xc)
        for n, h in lns:
            s.setdefault(n, []).append(ln_scale(h).reshape(-1))
        for n, u in tanhs:
            tmax[n] = max(tmax.get(n, 0.0), float(u.abs().max()))
        z = ys.fwd(th, xc)
        z2 = ys.ln(lns[-1][1]) @ th["head"].T + th["hb"]
        miss = max(miss, float((z - z2).abs().max() / z.abs().max()))
    return {n: torch.cat(v) for n, v in s.items()}, tmax, miss


def last_ln(th, x, v):
    """per position of D along v: |dc|^2, |head dc|^2, |e|^2 = s^2 |dc|^2, s; the largest |c|^2; the check of e = s dc
    against dy~ - c (c . dy~)/D (relative)"""
    out = {"dc2": [], "hdc2": [], "e2": [], "s": []}
    c2max, miss, emax = 0.0, 0.0, 0.0
    for xc in chunks(x):
        def f(q):
            h = trace(q, xc)[0][-1][1]
            return ys.ln(h), h
        (c, h), (dc, dh) = jvp(f, (th,), (v,))
        s = ln_scale(h)
        e = s.unsqueeze(-1) * dc
        dy = dh - dh.mean(-1, keepdim=True)
        e_form = dy - c * (c * dy).sum(-1, keepdim=True) / ys.D
        miss = max(miss, float((e - e_form).abs().max()))
        emax = max(emax, float(e_form.abs().max()))
        c2max = max(c2max, float(c.pow(2).sum(-1).max()))
        out["dc2"].append(dc.pow(2).sum(-1).reshape(-1))
        out["hdc2"].append((dc @ th["head"].T).pow(2).sum(-1).reshape(-1))
        out["e2"].append(e.pow(2).sum(-1).reshape(-1))
        out["s"].append(s.reshape(-1))
    return {k: torch.cat(x_) for k, x_ in out.items()}, c2max, miss / max(emax, 1e-300)


def factors(q):
    """R, K, U, S from the per-position arrays"""
    S = float(np.median(q["s"].cpu().numpy()))
    mdc, mhdc, me = float(q["dc2"].mean()), float(q["hdc2"].mean()), float(q["e2"].mean())
    return {"R": mhdc / mdc, "K": S * S * mdc / me, "U": me / (S * S), "S": S, "mean_dc2": mdc, "mean_hdc2": mhdc,
            "mean_e2": me}


# ------------------------------------------------------------------------------------------------ reading rule
def deltas(fail, fine):
    """(Delta, {X: Delta_X}, carrying set) from two factor dicts"""
    d = {X: math.log(fail[X] / fine[X]) for X in FACTORS}
    tot = sum(d.values())
    return tot, d, "".join(X for X in FACTORS if d[X] >= tot / 2)


def read_call(fine, fail):
    """fine, fail: {"main": factors, "second": factors or None, "unsure": bool}.  "second" is given when the second
    eigenvalue of that run's body block is close; "unsure" when it is close and unconverged"""
    tot, d, C = deltas(fail["main"], fine["main"])
    alt = []
    for a in [fail["main"]] + ([fail["second"]] if fail["second"] else []):
        for b in [fine["main"]] + ([fine["second"]] if fine["second"] else []):
            alt.append(deltas(a, b)[2])
    unique = not (fail["unsure"] or fine["unsure"] or any(x != C for x in alt))
    return {"Delta": tot, "Delta_R": d["R"], "Delta_K": d["K"], "Delta_U": d["U"], "carrying": C,
            "carrying_all_vectors": alt, "unique": unique}


def end_state(per_call):
    """per_call: {k: read_call's dict} for the three matched calls -> the one end state's line"""
    sets = [per_call[k]["carrying"] for k in CALLS]
    bad = [k for k in CALLS if not per_call[k]["unique"]]
    if len(set(sets)) > 1:
        return "P12141142AC END (c): the carrying sets differ between calls: %s" % ", ".join(
            "call %d {%s}" % (k, ",".join(per_call[k]["carrying"])) for k in CALLS)
    if not sets[0]:
        return "P12141142AC END (d): no factor carries at calls 22, 52, 97"
    if bad:
        return "P12141142AC END not unique at call(s) %s: no end state (a) or (b)" % ", ".join(str(k) for k in bad)
    if len(sets[0]) == 1:
        return "P12141142AC END (a): the factor %s carries at calls 22, 52, 97" % sets[0]
    return "P12141142AC END (b): the factors {%s} carry at calls 22, 52, 97" % ",".join(sets[0])


def selftest():
    """Lanczos on a built spectrum, and the reading rule on built factors"""
    ev = torch.cat([torch.linspace(0.0, 1.0, 40, dtype=F64), torch.tensor([30.0, 100.0], dtype=F64)]).to(DEV)
    g = torch.Generator().manual_seed(3)
    r = lanczos(lambda v: ev * v, torch.randn(ev.numel(), dtype=F64, generator=g).to(DEV))
    assert rel(r["theta"][0], 100.0) < 1e-10 and rel(r["theta"][1], 30.0) < 1e-10 and all(r["converged"]), r

    def run(R, K, U, second=None, unsure=False):
        return {"main": {"R": R, "K": K, "U": U}, "second": second, "unsure": unsure}
    fine = run(1.0, 1.0, 1.0)
    u = read_call(fine, run(2.0, 3.0, 1000.0))
    assert u["carrying"] == "U" and u["unique"] and abs(u["Delta"] - math.log(6000.0)) < 1e-12, u
    two = read_call(fine, run(1.0, 100.0, 100.0))
    assert two["carrying"] == "KU", two
    assert read_call(fine, run(10.0, 10.0, 10.0))["carrying"] == ""
    nu = read_call(fine, run(2.0, 3.0, 1000.0, second={"R": 1000.0, "K": 3.0, "U": 2.0}))
    assert nu["carrying"] == "U" and not nu["unique"], nu
    assert not read_call(fine, run(2.0, 3.0, 1000.0, unsure=True))["unique"]
    none = read_call(fine, run(10.0, 10.0, 10.0))
    assert "(a): the factor U" in end_state({k: u for k in CALLS})
    assert "(b)" in end_state({k: two for k in CALLS})
    assert "(c)" in end_state({22: u, 52: two, 97: u})
    assert "(d)" in end_state({k: none for k in CALLS})
    assert "not unique" in end_state({22: u, 52: nu, 97: u})
    log("self-test OK (Lanczos, reading rule, end states)")


# ------------------------------------------------------------------------------------------------ one state
def one_state(rate, k, xD, logged):
    t0 = time.time()
    path = pinned(os.path.join(STATES, "s%d_r%g_k%d.pt" % (SEED, rate, k)), STATE_MD5[(rate, k)])
    st = torch.load(path, map_location=DEV, weights_only=False)
    if st["rate"] != rate or st["k"] != k:
        halt("%s holds rate %s call %s" % (path, st["rate"], st["k"]))
    th = {n: v.detach().to(F64) for n, v in st["th"].items()}
    F = Flat(th)
    where = "rate %g call %d" % (rate, k)
    s_all, tmax, miss = sources(th, xD)
    if not miss <= MODEL_REL:
        halt("trace does not reproduce ys.fwd at %s (rel %.3g)" % (where, miss))

    def whole(v):
        return F.flat(sg.Gv(th, xD, F.tree(v)))

    def body(v):
        return F.body * whole(F.body * v)
    v0 = torch.randn(F.body.numel(), dtype=F64, generator=torch.Generator().manual_seed(START_SEED)).to(DEV)
    rec = {"rate": rate, "k": k}
    eig = {}
    for name, op, start in (("body", body, F.body * v0), ("whole", whole, v0)):
        t1 = time.time()
        eig[name] = lanczos(op, start)
        r = eig[name]
        rec[name] = {"theta": r["theta"], "resid": r["resid"], "converged": r["converged"], "steps": r["steps"],
                     "seconds": time.time() - t1}
        log("%s %s: theta %.8g, %.8g; residuals %.2e, %.2e; %d steps [%.0fs]"
            % (where, name, r["theta"][0], r["theta"][1], r["resid"][0], r["resid"][1], r["steps"], rec[name]["seconds"]))
        if not r["converged"][0]:                                                        # Verification 2
            halt("the top eigenpair of the %s operator has residual %.3g > %g at %s" % (name, r["resid"][0], TOL, where))
    theta_b, theta_max = rec["body"]["theta"][0], rec["whole"]["theta"][0]
    df = [logged[(rate, k)]["solves"][b]["theta_max"] for b in ("P6m", "Pinfm", "gD")]
    rec["theta_max_DF92"] = df
    rec["theta_max_vs_DF92_rel"] = max(rel(theta_max, d) for d in df)
    log("%s: theta_max %.8g, DF92's %.8g (rel %.2e)%s; theta_b/theta_max %.6g"
        % (where, theta_max, df[2], rec["theta_max_vs_DF92_rel"], " [smoke: other D, reported only]" if SMOKE else "",
           theta_b / theta_max))
    if not SMOKE and not rec["theta_max_vs_DF92_rel"] <= THETA_REL:                      # Verification 2
        halt("theta_max differs from DF92's at %s (rel %.3g)" % (where, rec["theta_max_vs_DF92_rel"]))
    rec["theta_b_over_theta_max"] = theta_b / theta_max
    if not (theta_b <= theta_max * (1 + BOUND_REL) and theta_max <= (theta_b + ys.D + 1) * (1 + BOUND_REL)):   # Verif. 3
        halt("theta_b <= theta_max <= theta_b + %d fails at %s (%.12g, %.12g)" % (ys.D + 1, where, theta_b, theta_max))
    sig = float(torch.linalg.matrix_norm(th["head"], ord=2))
    rec["sigma_max_head"] = sig

    close = rec["body"]["theta"][1] / theta_b > CLOSE
    conv2 = rec["body"]["converged"][1]
    unsure = (not conv2) and rec["body"]["theta"][1] * (1 + rec["body"]["resid"][1]) / theta_b > CLOSE
    rec["second_close"], rec["second_unsure"] = close, unsure
    for label, i in [("main", 0)] + ([("second", 1)] if close and not unsure else []):
        v = F.tree(eig["body"]["vec"][i])
        theta = rec["body"]["theta"][i]
        q, c2max, emiss = last_ln(th, xD, v)
        f = factors(q)
        f["theta_b"] = theta
        if not c2max < ys.D:                                                             # Verification 3
            halt("|c|^2 = %.17g >= %d at %s" % (c2max, ys.D, where))
        if not emiss <= QUAD_REL:
            halt("s dc differs from dy - c (c.dy)/D at %s (rel %.3g)" % (where, emiss))
        if not rel(f["mean_hdc2"], theta) <= QUAD_REL:                                   # Verification 3
            halt("v^T G v = mean|head dc|^2 fails at %s, vector %d (%.12g, %.12g)" % (where, i + 1, theta, f["mean_hdc2"]))
        if not rel(f["R"] * f["K"] * f["U"], theta) <= IDENT_REL:                        # Verification 3
            halt("R K U = theta_b fails at %s, vector %d (%.15g, %.15g)" % (where, i + 1, f["R"] * f["K"] * f["U"], theta))
        if not f["R"] <= sig ** 2 * (1 + IDENT_REL):
            halt("R = %.12g exceeds sigma_max(head)^2 = %.12g at %s" % (f["R"], sig ** 2, where))
        f["c2_max"] = c2max
        rec[label] = f
        log("%s vector %d: theta_b %.8g = R %.6g x K %.6g x U %.6g (S %.6g)%s"
            % (where, i + 1, theta, f["R"], f["K"], f["U"], f["S"], "" if i == 0 else " [second eigenvalue close]"))
        if i == 0:                                                                       # records, not decisions
            sl = q["s"]
            n1 = int(math.ceil(0.01 * sl.numel()))
            low = torch.topk(sl, n1, largest=False).indices
            rec["dc2_share_on_smallest_s_1pct"] = float(q["dc2"][low].sum() / q["dc2"].sum())
    rec.setdefault("second", None)
    rec["weight_norm"] = {n: float(v.norm()) for n, v in th.items()}
    rec["v_share"] = {name: {n: float(x.pow(2).sum()) for n, x in F.tree(eig[name]["vec"][0]).items()}
                      for name in ("body", "whole")}
    rec["ln_s"] = {}
    for n, sv in s_all.items():
        a = sv.cpu().numpy()
        rec["ln_s"][n] = {"min": float(a.min()), "q01": float(np.quantile(a, 0.01)), "median": float(np.median(a))}
    rec["tanh_input_abs_max"] = tmax
    rec["seconds"] = time.time() - t0
    RES["states"].append(rec)
    dump()
    log("%s: sigma_max(head) %.6g; last LN s min %.4g 1%% %.4g median %.4g; share of |dc|^2 on the 1%% smallest s %.4g"
        % (where, sig, rec["ln_s"]["LNf"]["min"], rec["ln_s"]["LNf"]["q01"], rec["ln_s"]["LNf"]["median"],
           rec["dc2_share_on_smallest_s_1pct"]))


# ------------------------------------------------------------------------------------------------ main
def main():
    if ys.LOSS != "mse" or SEED != 6:
        sys.exit("p12141142ac_top.py: MSE, seed 6 only")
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
    log("P12141142ac %s: commit %s device %s%s torch %s; %s" % (MODE, RES["provenance"]["commit"], DEV,
        " (%s)" % torch.cuda.get_device_name(0) if DEV == "cuda" else "", torch.__version__, LABEL))
    torch.backends.cuda.matmul.allow_tf32 = False                                        # before the draw, as q1r1u2_cg
    selftest()
    rj = json.load(open(pinned(os.path.join(IN, "results.json"), RESULTS_MD5)))
    logged = {(x["rate"], x["k"]): x for x in rj["states"]}
    if not all(x in logged for x in ORDER):
        halt("DF92's results.json lacks one of the six states")
    xD, _ = ys.draw(N_SET, torch.Generator(device=DEV).manual_seed(43000 + SEED))
    if DEV == "cuda":
        torch.cuda.reset_peak_memory_stats()
    for rate, k in ([(FAIL, 22)] if SMOKE else ORDER):
        one_state(rate, k, xD, logged)
    if DEV == "cuda":
        RES["peak_GPU_MiB"] = torch.cuda.max_memory_allocated() / 2 ** 20
        log("peak GPU memory %.0f MiB (stated limit 2000)" % RES["peak_GPU_MiB"])
    RES["seconds"] = time.time() - T0
    if SMOKE:
        RES["complete"] = True
        dump()
        log("smoke done in %.0f s: no number is read" % RES["seconds"])
        return

    by = {(s["rate"], s["k"]): s for s in RES["states"]}
    per = {}
    for k in CALLS:
        fine, fail = [{"main": by[(r, k)]["main"], "second": by[(r, k)]["second"], "unsure": by[(r, k)]["second_unsure"]}
                      for r in (FINE, FAIL)]
        v = read_call(fine, fail)
        if not v["Delta"] > 0:
            halt("Delta = %.6g is not positive at call %d" % (v["Delta"], k))
        if not abs(v["Delta"] - math.log(by[(FAIL, k)]["body"]["theta"][0] / by[(FINE, k)]["body"]["theta"][0])) <= QUAD_REL:
            halt("Delta_R + Delta_K + Delta_U != ln(theta_b,fail / theta_b,fine) at call %d" % k)
        v["Delta_ln_mean_e2"] = math.log(fail["main"]["mean_e2"] / fine["main"]["mean_e2"])
        v["minus_2_Delta_ln_S"] = -2.0 * math.log(fail["main"]["S"] / fine["main"]["S"])
        per[k] = v
    end = end_state(per)
    RES["reading"] = {"per_call": {str(k): v for k, v in per.items()}, "end": end}
    RES["complete"] = True
    dump()
    print("")
    for k in CALLS:
        v = per[k]
        log("call %d: Delta %.6g; carrying {%s}%s; Delta ln mean|e|^2 %.6g, -2 Delta ln S %.6g"
            % (k, v["Delta"], ",".join(v["carrying"]), "" if v["unique"] else " -- not unique", v["Delta_ln_mean_e2"],
               v["minus_2_Delta_ln_S"]))
    # the contract's keys: column 0, one number each (node/predict_score.py takes the last number after the key)
    for k in CALLS:
        for X in FACTORS:
            print("P12141142AC_D%s_%d = %.6g" % (X, k, per[k]["Delta_" + X]))
    print(end, flush=True)
    log("done in %.0f s; flags %s" % (RES["seconds"], RES["flags"] or "none"))


if __name__ == "__main__":
    main()
