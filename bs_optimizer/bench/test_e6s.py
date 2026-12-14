#!/usr/bin/env python
"""test_e6s.py -- unit checks of e6s.py (E6S RUN PLAN step 0), CPU, seconds.
Usage: env CUDA_VISIBLE_DEVICES= YDEV=cpu python test_e6s.py [path to e6s.py]     (bench on PYTHONPATH when run from staging)
Prints one line per check and 'E6S TESTS OK' (exit 0) or 'E6S TESTS BAD' (exit 1).
  1 the forms M = P~GP~, P~, I of collect() against dense matrices on a small network (ce and mse), with G built from the full
    Jacobian; per-tensor P~ forms add up to the total
  2 the split-half estimators on synthetic x, eta with known r, rm and s' (stats() on collect()'s terms)
  3 P~ against the step's u (published SOAP's project / project_back, as bestgain_grid.py u_of), and proj / back against SOAP's
  4 the reading rules on fixed inputs
"""
import importlib.util
import math
import os
import sys

import torch
from torch.func import jacrev

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.realpath(__file__)), "e6s.py")
spec = importlib.util.spec_from_file_location("e6s", path)
e6 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(e6)
F64 = torch.float64
torch.manual_seed(0)
bad = []


def check(name, got, tol):
    ok = got <= tol
    print("%-60s %.3g (tol %.3g) %s" % (name, got, tol, "ok" if ok else "BAD"))
    if not ok:
        bad.append(name)


def rel(a, b):
    return float((a - b).abs().max()) / max(float(b.abs().max()), 1e-300)


def orth(n):
    return torch.linalg.qr(torch.randn(n, n, dtype=F64))[0]


# ---- 1: forms against dense matrices ----
T, O, D, V = 3, 5, 4, 7
names = ["emb", "w", "c"]
th = {"emb": torch.randn(V, D, dtype=F64), "w": torch.randn(D, O, dtype=F64) / 2, "c": torch.randn(O, dtype=F64) / 3}
Q = {"emb": [orth(V), orth(D)], "w": [orth(D), orth(O)], "c": [[]]}
pinv = {n: torch.rand(th[n].shape, dtype=F64) + 0.1 for n in names}
pinv["w"][0, 0] = 0.0
op = e6.Op(names, Q, pinv)
fwd = lambda p, x: torch.tanh(p["emb"][x]) @ p["w"] + p["c"]
sizes = [th[n].numel() for n in names]
P = sum(sizes)
# dense Q (flat index order) and P~
blocks = []
for n in names:
    k = th[n].numel()
    E = torch.eye(k, dtype=F64).reshape(k, *th[n].shape)
    blocks.append(e6.back(E, Q[n]).reshape(k, -1).T)
Qd = torch.block_diag(*blocks)
Pd = Qd @ torch.diag(torch.cat([pinv[n].reshape(-1) for n in names])) @ Qd.T
x = torch.randint(0, V, (6, T))


def unflat(v):
    out, o = {}, 0
    for n, k in zip(names, sizes):
        out[n] = v[..., o:o + k].reshape(*v.shape[:-1], *th[n].shape)
        o += k
    return out


for loss in ("ce", "mse"):
    J = jacrev(lambda p: fwd(p, x))(th)
    J = torch.cat([J[n].reshape(x.shape[0], T, O, -1) for n in names], -1)
    z = fwd(th, x)
    pr = torch.softmax(z, -1)
    G = torch.zeros(P, P, dtype=F64)
    for s in range(x.shape[0]):
        for t in range(T):
            H = torch.diag(pr[s, t]) - torch.outer(pr[s, t], pr[s, t]) if loss == "ce" else torch.eye(O, dtype=F64)
            G += J[s, t].T @ H @ J[s, t]
    G /= x.shape[0] * T
    M = Pd @ G @ Pd
    gA, gB, m = torch.randn(8, P, dtype=F64), torch.randn(8, P, dtype=F64), torch.randn(1, P, dtype=F64)
    gs = torch.randn(3, 4, P, dtype=F64)
    t = e6.collect(op, fwd, th, x, loss, T, unflat(gA), unflat(gB), unflat(m), e6.PerSeq(3, lambda b: unflat(gs[b])))
    d = gs - gs.mean(1, keepdim=True)
    gh = gs.mean(1)
    for W, Wd in (("M", M), ("P", Pd), ("I", torch.eye(P, dtype=F64))):
        check("%s %s cross gA W gB" % (loss, W), rel(t["cross"][W], gA @ Wd @ gB.T), 1e-9)
        check("%s %s am, bm, mm" % (loss, W), max(rel(t["am"][W], gA @ Wd @ m[0]), rel(t["bm"][W], gB @ Wd @ m[0]),
                                                  abs(t["mm"][W] - float(m[0] @ Wd @ m[0])) / float(m[0] @ Wd @ m[0])), 1e-9)
        check("%s %s noise" % (loss, W), rel(t["noise"][W], torch.stack([((d[b] @ Wd) * d[b]).sum() / 12 for b in range(3)])), 1e-9)
        check("%s %s innov" % (loss, W), rel(t["innov"][W], (((gh - m) @ Wd) * (gh - m)).sum(1)), 1e-9)
    sp = torch.stack([torch.stack([torch.stack([((d[b] @ Pd @ gA[a]) * (d[b] @ Pd @ gB[c])).sum() / 12 for b in range(3)])
                                   for c in range(8)]) for a in range(8)])
    check("%s s' numerator terms" % loss, rel(t["sp"], sp), 1e-9)
    check("%s per-tensor P~ cross adds up" % loss, rel(t["t_cross"].sum(0), t["cross"]["P"]), 1e-12)
    check("%s per-tensor P~ noise adds up" % loss, rel(t["t_noise"].sum(1), t["noise"]["P"]), 1e-12)
    n2 = x.shape[0] // 2
    Gh = torch.zeros(P, P, dtype=F64)
    for s in range(n2):
        for t_ in range(T):
            H = torch.diag(pr[s, t_]) - torch.outer(pr[s, t_], pr[s, t_]) if loss == "ce" else torch.eye(O, dtype=F64)
            Gh += J[s, t_].T @ H @ J[s, t_]
    check("%s M on half the G set" % loss, rel(t["cross"]["M128"], gA @ Pd @ (Gh / (n2 * T)) @ Pd @ gB.T), 1e-9)

# ---- 2: split-half estimators on synthetic x, eta ----
names2 = ["a"]
n = 40
op2 = e6.Op(names2, {"a": [[]]}, {"a": torch.linspace(0.2, 2.0, n, dtype=F64)})
pv = op2.pinv["a"]
xv = torch.randn(n, dtype=F64)
mv = 0.5 * xv
sd = torch.linspace(0.5, 3.0, n, dtype=F64)                     # per-sequence noise sd per coordinate
B = 32
# metrics: I and P = P~ exact here; the toy net makes M some other fixed metric
toy = lambda p, x_: x_ @ p["a"].reshape(n, 1)
xG = torch.randn(64, 1, n, dtype=F64)
th2 = {"a": torch.zeros(n, dtype=F64)}
acc = {}
reps_n = 40
for it in range(reps_n):
    chunk = lambda: {"a": xv + sd * torch.randn(8, n, dtype=F64) / math.sqrt(64)}
    per = [xv + sd * torch.randn(B, n, dtype=F64) for _ in range(8)]
    t = e6.collect(op2, toy, th2, xG, "mse", 1, chunk(), chunk(), {"a": mv[None]}, e6.PerSeq(8, lambda b: {"a": per[b]}))
    res = e6.stats(t)
    for W in ("I", "P"):
        for k_, v in (("r0", res[W]["r0"]["r"]), ("rm", res[W]["rm"]["r"]), ("R", res[W]["R"]), ("N", res[W]["r0"]["N"])):
            acc.setdefault((W, k_), []).append(v)
    acc.setdefault("sp", []).append(res["sprime"]["v"])
    acc.setdefault("se", []).append(res["P"]["r0"]["se_r"])
mean = lambda k_: sum(acc[k_]) / len(acc[k_])
Sig = sd ** 2 / B
for W, w in (("I", torch.ones(n, dtype=F64)), ("P", pv)):
    N = float((w * Sig).sum())
    r0 = N / float((w * xv * xv).sum())
    rm = N / float((w * (xv - mv) ** 2).sum())
    check("synthetic %s noise N = tr(W Sigma)" % W, abs(mean((W, "N")) - N) / N, 0.03)
    check("synthetic %s r0 = %.4g" % (W, r0), abs(mean((W, "r0")) - r0) / r0, 0.05)
    check("synthetic %s rm = %.4g" % (W, rm), abs(mean((W, "rm")) - rm) / rm, 0.08)
    check("synthetic %s R_W = rm/(1+rm)" % W, abs(mean((W, "R")) - rm / (1 + rm)), 0.04)
spx = float((pv ** 2 * xv ** 2 * Sig).sum()) / float((pv * xv * xv).sum()) ** 2       # x^T P~ Sigma P~ x / (x^T P~ x)^2
check("synthetic s' = %.4g" % spx, abs(mean("sp") - spx) / spx, 0.10)
rs = torch.tensor(acc[("P", "r0")], dtype=F64)
ratio = mean("se") / float(rs.std())
check("synthetic jackknife SE of r0 against its spread (ratio - 1)", abs(ratio - 1), 0.5)

# ---- 3: P~ against the step's u ----
os.environ.setdefault("YDEV", "cpu")
import oh1  # noqa: E402

sopt = oh1.SOAP([torch.zeros(1, requires_grad=True)])
for shp in ((48, 48), (192, 48), (48,)):
    q = [torch.linalg.qr(torch.randn(s, s))[0] for s in shp] if len(shp) == 2 else [[]]
    X = torch.randn(shp)
    check("proj equals SOAP project %s" % (shp,), rel(e6.proj(X, q), sopt.project(X, {"Q": q})), 1e-5)
    check("back equals SOAP project_back %s" % (shp,), rel(e6.back(X, q), sopt.project_back(X, {"Q": q})), 1e-5)
    lam = torch.rand(shp) * 3 + 0.01
    lam.view(-1)[0] = 0.0
    mm, nu, g = torch.randn(shp), torch.randn(shp), 0.3
    pi = e6.pinv_of(lam, shp).float()
    u = sopt.project_back(-(pi * (mm + g * nu)), {"Q": q})
    o3 = e6.Op(["t"], {"t": q}, {"t": e6.pinv_of(lam, shp)})
    w = e6.back((mm + g * nu).double(), o3.Q["t"])[None]
    check("P~ (m- + g nu) = -u %s" % (shp,), rel(-o3.apply({"t": w})["t"][0], u.double()), 1e-4)
    pr_ = o3.prep({"t": w})
    check("prep: |prep v|^2 = v^T P~ v %s" % (shp,),
          abs(float((pr_ ** 2).sum()) - float((w * o3.apply({"t": w})["t"]).sum())) / float((pr_ ** 2).sum()), 1e-4)

# ---- 4: reading rules ----
R = e6.rule_ratio
for name, got, want in (
        ("agree", R([("a", 1.1, 0.05), ("b", 0.9, 0.05)], "A", "D"), "A"),
        ("differ", R([("a", 1.1, 0.05), ("b", 2.5, 0.1)], "A", "D"), "D"),
        ("unresolved", R([("a", 1.1, 0.05), ("b", 2.1, 0.2)], "A", "D"), "unresolved"),
        ("one state", R([("a", 1.1, 0.05)], "A", "D")[:8], "not read"),
        ("s' small", e6.rule_sprime([("a", 0.02, 0.01), ("b", 0.05, 0.01)])[:4], "cite"),
        ("s' large", e6.rule_sprime([("a", 0.02, 0.01), ("b", 0.5, 0.01)])[:11], "DERIV keeps"),
        ("s' open", e6.rule_sprime([("a", 0.09, 0.02), ("b", 0.05, 0.01)]), "unresolved")):
    check("rule: %s" % name, 0.0 if got == want else 1.0, 0.0)

print("E6S TESTS OK" if not bad else "E6S TESTS BAD: %s" % ", ".join(bad))
sys.exit(1 if bad else 0)
