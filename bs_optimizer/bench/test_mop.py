#!/usr/bin/env python
"""test_mop.py -- A1 RUN PLAN step 0 unit checks (CPU, seconds): every class's action against a dense build on a small model
(Kronecker with the tr A factor), the G^+-form projection giving 0 on a null vector, CG against a dense solve, the flop counts
against FlopCounterMode, the copied functions against their installed sources, the scale rule's cases, the t quantile and the
outcome rules.  Run:  env CUDA_VISIBLE_DEVICES= YDEV=cpu shifter --image=nersc/pytorch:26.01.01 python -u test_mop.py
Prints 'TEST_MOP OK' or stops at the first failed check."""
import ast
import math
import os
import sys

os.environ.setdefault("YDEV", "cpu")
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, HERE)
import mop  # noqa: E402
import torch  # noqa: E402
from torch.utils.flop_counter import FlopCounterMode  # noqa: E402

F64 = torch.float64
torch.manual_seed(1)


def check(name, ok, detail=""):
    print("%-4s %s %s" % ("ok" if ok else "FAIL", name, detail), flush=True)
    if not ok:
        sys.exit("TEST_MOP FAILED: " + name)


def close(a, b, tol, name):
    d = math.sqrt(sum(float(((a[k] - b[k]) ** 2).sum()) for k in a))
    n = math.sqrt(sum(float((b[k] ** 2).sum()) for k in b))
    check(name, d <= tol * max(n, 1e-300), "rel %.2e" % (d / max(n, 1e-300)))


def rand_orth(n):
    return torch.linalg.qr(torch.randn(n, n, dtype=F64))[0]


# ---------------- operator classes against dense builds: a small "model" of two matrices and one vector, per-sequence V_s
shapes = {"w": (4, 3), "r": (3, 5), "b": (3,)}
NS = 40
V = {k: torch.randn((NS,) + s, dtype=F64) for k, s in shapes.items()}
V["w"][:, 2, :] = 0          # an exactly silent row: zero diagonal entries and a rank-deficient left factor
g = {k: torch.randn(s, dtype=F64) for k, s in shapes.items()}
g["w"][2, :] = 0
D, keep, zeroed = mop.build_diag(V)
kf = mop.build_kron(V)
u = mop.apply_diag(g, D, keep)
dense = {}
for k, s in shapes.items():
    d = torch.stack([V[k][i].reshape(-1) for i in range(NS)])
    dense[k] = torch.linalg.pinv(torch.diag((d ** 2).mean(0))) @ g[k].reshape(-1)
close(u, {k: dense[k].reshape(shapes[k]) for k in shapes}, 1e-12, "diagonal class = dense pseudo-inverse of diag G")
check("diagonal zeroed counts", zeroed == {"w": 3, "r": 0, "b": 0}, str(zeroed))
uk = mop.apply_kron(g, kf, D, keep)
dk = {"b": u["b"]}
for k in ("w", "r"):
    A = (V[k] @ V[k].transpose(1, 2)).mean(0)
    B = (V[k].transpose(1, 2) @ V[k]).mean(0)
    G = torch.kron(A, B) / torch.trace(A)                                   # row-major vec: (A x B) vec(U) = vec(A U B)
    dk[k] = (torch.linalg.pinv(G, rtol=1e-10) @ g[k].reshape(-1)).reshape(shapes[k])
close(uk, dk, 1e-9, "Kronecker class = dense solve with A(x)B/tr A")
check("Kronecker ranks", (kf["w"]["rankA"], kf["w"]["rankB"], kf["r"]["rankA"], kf["r"]["rankB"]) == (3, 3, 3, 5),
      str({k: (f["rankA"], f["rankB"]) for k, f in kf.items()}))
dd = mop.apply_diag_damped(g, D)
close(dd, {k: (g[k].reshape(-1) / (D[k].reshape(-1) + 1e-4 * D[k].mean())).reshape(shapes[k]) for k in shapes}, 1e-12,
      "damped diagonal record arm = dense")
dkd = {"b": dd["b"]}
for k in ("w", "r"):
    A = (V[k] @ V[k].transpose(1, 2)).mean(0)
    B = (V[k].transpose(1, 2) @ V[k]).mean(0)
    Ad = A + 1e-4 * torch.linalg.eigvalsh(A).mean() * torch.eye(A.shape[0], dtype=F64)
    Bd = B + 1e-4 * torch.linalg.eigvalsh(B).mean() * torch.eye(B.shape[0], dtype=F64)
    dkd[k] = (torch.linalg.solve(torch.kron(Ad, Bd) / torch.trace(A), g[k].reshape(-1))).reshape(shapes[k])
close(mop.apply_kron_damped(g, kf, D), dkd, 1e-10, "damped Kronecker record arm = dense")

# ---------------- CG against a dense solve on a small SPD operator; the stop flag at q^T G q <= 0
n = 30
M = torch.randn(n, n, dtype=F64)
G = M @ M.T + n * torch.eye(n, dtype=F64)                              # well conditioned: n steps of CG are exact
b = {"x": torch.randn(n, dtype=F64)}
snaps, stop, true = mop.cg(lambda q: {"x": G @ q["x"]}, b, (4, 16, 30))
x = torch.zeros(n, dtype=F64)
kr = [b["x"]]
for _ in range(3):
    kr.append(G @ kr[-1])
K4 = torch.linalg.qr(torch.stack(kr, 1))[0]
close(snaps[4][0], {"x": K4 @ torch.linalg.solve(K4.T @ G @ K4, K4.T @ b["x"])}, 1e-8, "CG-4 = Galerkin solve on the Krylov space")
close(snaps[30][0], {"x": torch.linalg.solve(G, b["x"])}, 1e-8, "CG-n = dense solve")
check("CG recursive and true residual", stop is None and abs(true - snaps[30][1]) < 1e-8, "true %.2e" % true)
neg = torch.diag(torch.tensor([1.0, -1.0], dtype=F64))
s2, stop2, _ = mop.cg(lambda q: {"x": neg @ q["x"]}, {"x": torch.tensor([0.1, 1.0], dtype=F64)}, (4,))
check("CG stops at q^T G q <= 0 and is labelled", stop2 == 1 and mop.cg_unsolved(s2, stop2)[4], "stop at %s" % stop2)
check("unsolved flag on a rising residual",
      mop.cg_unsolved({4: (None, 0.5), 16: (None, 0.7), 64: (None, 0.6)}, None) == {4: False, 16: True, 64: True})

# ---------------- SOAP classes against a dense build
Q = {"w": [rand_orth(4), rand_orth(3)], "b": []}
st = {k: dict(step=149, exp_avg=torch.randn(shapes[k], dtype=F64), exp_avg_sq=torch.rand(shapes[k], dtype=F64)) for k in Q}
gs = {k: g[k] for k in Q}


def dense_basis(k):
    if not len(Q[k]):
        return torch.eye(shapes[k][0], dtype=F64)
    return torch.kron(Q[k][0], Q[k][1])                                     # columns = the Kronecker eigenvectors


for k in Q:
    P = dense_basis(k)
    check("rotation %s = dense basis" % k, torch.allclose(mop.rot(g[k], Q[k]).reshape(-1), P.T @ g[k].reshape(-1)) and
          torch.allclose(mop.back(g[k], Q[k]).reshape(-1), P @ g[k].reshape(-1)))
op = mop.soap_operator(st, Q, gs)
m, ea1, gp = mop.soap_memory(st, Q, gs)
ex = mop.soap_executed(st, Q, ea1, gp, 0.01)
for k in Q:
    P = dense_basis(k)
    vh = st[k]["exp_avg_sq"].reshape(-1) / (1 - 0.95 ** 149)
    close({k: op[k].reshape(-1)}, {k: P @ torch.diag(1 / (vh.sqrt() + 1e-8)) @ P.T @ g[k].reshape(-1)}, 1e-12,
          "SOAP operator %s = dense" % k)
    mm = 0.9 * st[k]["exp_avg"].reshape(-1) + 0.1 * (P.T @ g[k].reshape(-1))
    v1 = 0.95 * st[k]["exp_avg_sq"].reshape(-1) + 0.05 * (P.T @ g[k].reshape(-1)) ** 2
    close({k: m[k].reshape(-1)}, {k: P @ mm / (1 - 0.9 ** 150)}, 1e-12, "m_b %s = dense" % k)
    close({k: ex[k].reshape(-1)}, {k: 0.01 * (1 - 0.95 ** 150) ** .5 / (1 - 0.9 ** 150) * (P @ (mm / (v1.sqrt() + 1e-8)))},
          1e-12, "SOAP executed step %s = dense" % k)

# ---------------- this code's step arithmetic against the published soap.py on synthetic float64 state
sys.path.insert(0, os.path.join(os.environ["SCRATCH"], "swin_long24/code/optimizer/bench/third_party/soap"))
names = ["w", "b"]
sopt = {k: dict(step=149, exp_avg=st[k]["exp_avg"], exp_avg_sq=st[k]["exp_avg_sq"], Q=Q[k]) for k in names}
pub = mop.soap_published_step(sopt, names, {k: g[k] for k in names}, 0.01)
close(ex, pub, 1e-10, "SOAP executed step = published soap.py step (synthetic state)")

# ---------------- the projector: 0 on null vectors, identity on its own range (the bench model, float64)
th = {k: v.to(F64) for k, v in mop.ys.init(5).items()}
project = mop.make_project(th)
r = {k: torch.randn_like(v) for k, v in th.items()}
pr = project(r)
zero = lambda: {k: torch.zeros_like(v) for k, v in th.items()}  # noqa: E731
shift = zero()
shift["emb"] = torch.randn(th["emb"].shape[0], 1, dtype=F64).expand_as(th["emb"]).clone()      # each row's LayerNorm removes it
rel = mop.norm(project(shift)) / mop.norm(shift)
check("projection of a LayerNorm-shift null vector is 0", rel < 1e-12, "rel %.2e" % rel)
M1 = torch.randn(mop.ys.D, mop.ys.D, dtype=F64)
for a_, b_ in (("q", "k"), ("v", "o")):                     # gauges: q -> (I+M) q, k -> (I-M^T) k ; v -> (I+M) v, o -> o (I-M)
    null = zero()
    null["b0." + a_] = M1 @ th["b0." + a_]
    null["b0." + b_] = -M1.T @ th["b0." + b_] if a_ == "q" else -th["b0." + b_] @ M1
    with torch.no_grad():
        x_ = torch.randint(0, mop.ys.V, (4, mop.ys.T), generator=torch.Generator().manual_seed(2))
        _, dz = mop.jvp(lambda q_: mop.ys.fwd(q_, x_), (th,), (null,))
    check("gauge %s%s is an exact null of the network" % (a_, b_), float((dz - dz.mean(-1, keepdim=True)).norm()) < 1e-10)
    res = [mop.norm(project(null, n_)) / mop.norm(null) for n_ in (1, 6, 20, 60)]
    # the contract fixes 6 rounds [truncation]: the gauge part is removed up to the printed residual, not exactly
    check("gauge %s%s residual falls with rounds; at 6 rounds below 2%%" % (a_, b_),
          res[0] > res[1] > res[2] > res[3] and res[1] < 0.02, "rounds 1/6/20/60: %.2e %.2e %.2e %.2e" % tuple(res))
rel = mop.norm({k: project(pr)[k] - pr[k] for k in pr}) / mop.norm(pr)
check("projecting twice changes a generic vector little", rel < 1e-2, "rel %.2e" % rel)

# ---------------- flop counts against FlopCounterMode (contract: c_R = series_flops(32) on 32 cap sequences in F; R/F)
c_P, c_R, RF = mop.costs()
x32 = torch.randint(0, mop.ys.V, (32, mop.ys.T), generator=torch.Generator().manual_seed(3))
with torch.no_grad(), FlopCounterMode(display=False) as fc:
    mop.ys.fwd(th, x32)
F1 = fc.get_total_flops()
check("forward on one batch = F = %d" % mop.bso.F_FWD, F1 == mop.bso.F_FWD, "%d" % F1)
d = {k: torch.randn_like(v) for k, v in th.items()}
with torch.no_grad(), FlopCounterMode(display=False) as fc:
    mop.series.taylor(th, d, x32, 32)
ratio = fc.get_total_flops() / F1
check("series order 32 on 32 sequences = c_R", abs(ratio - c_R) <= 0.01 * c_R and abs(c_R - 106.33) < 0.01,
      "counted %.3f F, formula %.3f F" % (ratio, c_R))
sh = [v.shape for v in th.values() if v.dim() == 2]
got = 0
for a_, b_ in sh:
    X, Ql, Qr = torch.randn(a_, b_), torch.randn(a_, a_), torch.randn(b_, b_)
    with FlopCounterMode(display=False) as fc:
        Ql @ X @ Qr
    got += fc.get_total_flops()
check("one rotation of all 2-D tensors = R, R/F", abs(got / mop.bso.F_FWD - RF) < 1e-12 and abs(RF - 0.2412) < 5e-5,
      "R/F %.5f" % RF)
want = {"soap": 4.462, "identity": 3, "diag": 6, "kron": 6.48, "cg4": 20, "cg16": 68, "cg64": 260}
check("c_P", all(abs(c_P[k] - v) < 5e-3 for k, v in want.items()), str({k: round(v, 3) for k, v in c_P.items()}))
allin = {"soap": 110.79, "identity": 109.33, "diag": 112.33, "kron": 112.81, "cg4": 126.33, "cg16": 174.33, "cg64": 366.33}
check("all-in C_P", all(abs(c_P[k] + c_R - v) < 6e-3 for k, v in allin.items()),
      str({k: round(v + c_R, 2) for k, v in c_P.items()}))


# ---------------- copied functions against their installed sources (no import: those modules need their own run's env)
def funcs(path, names_):
    src = open(path).read()
    t = ast.parse(src)
    out = {}
    for node in t.body:
        if isinstance(node, ast.FunctionDef) and node.name in names_:
            out[node.name] = node
    return out


bench = mop.BENCH
ns = dict(torch=torch, F64=F64, ys=mop.ys, jvp=mop.jvp, NROUNDS=6, FL={"F": 0.0}, to64=lambda t: {k: v.to(F64) for k, v in t.items()})
for nm, node in funcs(os.path.join(bench, "d1_scale.py"), ("lin_proj", "_sylv", "make_project", "seq_losses")).items():
    exec(compile(ast.Module(body=[node], type_ignores=[]), "d1_scale.py", "exec"), ns)
close(ns["make_project"](th)(r), pr, 1e-12, "make_project = d1_scale.make_project")
x = x32[:4]
y = torch.roll(x, 1, 1)
th_d = {k: 0.01 * v for k, v in d.items()}
check("seq_losses = d1_scale.seq_losses", torch.equal(ns["seq_losses"](th, x, y), mop.seq_losses(th, x, y)))
f = mop.forms(th, x, y, {"a": th_d}, [("a", "a")], ["a"])
eps = 1e-4
lp, lm, l0 = (mop.seq_losses({k: th[k] + s * th_d[k] for k in th}, x, y) for s in (eps, -eps, 0.0))
check("forms: g.u = dL along u", torch.allclose(f[("g", "a")], (lp - lm) / (2 * eps), rtol=1e-6, atol=1e-10))
zs = lambda s: mop.ys.fwd({k: th[k] + s * th_d[k] for k in th}, x)  # noqa: E731
dz = (zs(eps) - zs(-eps)) / (2 * eps)
p = torch.softmax(zs(0.0), -1)
quad = ((p * dz ** 2).sum(-1) - (p * dz).sum(-1) ** 2).sum(-1) / mop.ys.T
check("forms: b(u,u) = dz^T H dz / T", torch.allclose(f[("b", "a", "a")], quad, rtol=1e-6))
Gu = mop.sg.Gv(th, x, th_d)
check("G v (CG operator) is the same form as forms", abs(mop.dot(th_d, Gu) - float(f[("b", "a", "a")].mean())) <= 1e-8 *
      abs(mop.dot(th_d, Gu)), "%.6g %.6g" % (mop.dot(th_d, Gu), float(f[("b", "a", "a")].mean())))

# ---------------- V_s: E V V^T = G_s (check the scaled outer products against G v on many samples of one sequence)
xs = x32[:1].repeat(3000, 1)
Vs = mop.seq_grads(th, xs, torch.Generator().manual_seed(5))
est = sum(float(((Vs[k] * th_d[k]).flatten(1).sum(1) ** 2).sum()) for k in th) if False else float(
    (sum((Vs[k] * th_d[k]).flatten(1).sum(1) for k in th) ** 2).mean())
exact = mop.dot(th_d, mop.sg.Gv(th, x32[:1], th_d))
check("E (V_s . u)^2 = u^T G_s u (3000 samples, one sequence)", abs(est / exact - 1) < 0.15, "ratio %.3f" % (est / exact))

# ---------------- root test wrapper: the radius rescales with the length of u
r32, _ = mop.rho_hat(th, d, x32)
r32b, _ = mop.rho_hat(th, {k: 10 * v for k, v in d.items()}, x32)
check("rho^ in units of u", math.isfinite(r32) and abs(r32 / r32b / 10 - 1) < 1e-8, "%.6g %.6g" % (r32, r32b))


# ---------------- scale rule on analytic decreases: interior, cap plateau, backward, grid end
def quad_dl(peak):
    return lambda j, s: s / peak[j] - 0.5 * (s / peak[j]) ** 2


peak = [1.0, 1.1, 0.9, 1.05]
num, den = [1.0 / p_ for p_ in peak], [1.0 / p_ ** 2 for p_ in peak]        # forms of the same quadratics
sc = mop.scale_rule(num, den, [math.inf] * 4, quad_dl(peak))
best = sum(1 / p_ for p_ in peak) / sum(1 / p_ ** 2 for p_ in peak)
# the contract's parabola is in log s: through s0/2, s0, 2 s0 of an exact quadratic (values 3/8, 1/2, 0) it peaks at 2^-0.3 s0
check("scale: interior = the parabola in log s through the grid best and its neighbours", sc["status"] == "interior" and
      abs(sc["s0"] / best - 1) < 1e-12 and abs(sc["s_P"] / best / 2 ** -0.3 - 1) < 0.02 and 0 < sc["se"] < 0.1 and
      sc["value_at_s_P"] <= sc["value_grid_best"], "s_P %.4f s0 %.4f se %.4f" % (sc["s_P"], sc["s0"], sc["se"]))
sc = mop.scale_rule(num, den, [0.2] * 4, quad_dl(peak))
check("scale: plateau takes the smallest grid point above the cap", sc["status"] == "plateau" and sc["s_P"] >= 0.2 and
      sc["s_P"] / 2 < 0.2, "s_P %.4f" % sc["s_P"])
sc = mop.scale_rule([-x_ for x_ in num], den, [math.inf] * 4, quad_dl(peak))
check("scale: backward", sc["status"] == "backward" and sc["s_P"] == 0.0 and sc["se"] == 0.0)
sc = mop.scale_rule(num, den, [math.inf] * 4, lambda j, s: s)
check("scale: grid end after one extension", sc["status"] == "grid end" and len(sc["grid"]) == 19)
sc = mop.scale_rule(num, den, [math.inf] * 4, quad_dl([1e-4] * 4))
check("scale: extension at the low end", len(sc["grid"]) == 19 and sc["grid"][0] < sc["s0"] / 1000)
sc = mop.scale_rule([1.0], [1.0], [math.inf], quad_dl([1.0]))
check("scale: one batch has no SE", math.isnan(sc["se"]) and mop.band(1.0, sc["se"], 0.5) == (0.5,) * 4)

# ---------------- band, statistics, outcomes
check("band", mop.band(1.0, 0.2, 10.0) == (0.6, 1.0, 1.4, 1.0) and mop.band(1.0, 0.2, 0.5) == (0.5, 0.5, 0.5, 0.5))
pts = mop.band_points(torch.tensor([[1.0]]), torch.tensor([[3.0]]), torch.tensor([[2.0]]))
check("lo/hi points", mop.lo_hi(pts) == ("a", "T_R") and float(pts["T_R"]) == 5.0)
check("t quantiles", abs(mop.t_quantile(0.05, 7) - 2.364624) < 1e-5 and abs(mop.t_quantile(0.01, 7) - 3.499483) < 1e-5,
      "t(0.10/6, 7) = %.4f" % mop.t_quantile(0.10 / 6, 7))
z = torch.randn(8, 64, dtype=F64) * 0.01


def arm(mu):
    a = mu + z
    return {"dec": a, "lo": a - 0.001, "hi": a + 0.001}


t = mop.t_quantile(0.10 / 6, 7)
s = arm(1.0)
v_hi, v_same, v_lo, v_neg = (mop.compare(s, arm(mu), [], 6.0, t, cR=106.33) for mu in (1.3, 1.01, 0.5, -0.5))
check("per step / per flop verdicts", (v_hi["per_step"], v_hi["per_flop"]) == ("above", "above") and
      (v_same["per_step"], v_same["per_flop"]) == ("above", "below") and (v_lo["per_step"], v_lo["per_flop"]) ==
      ("below", "below") and v_neg["per_step"] == "below" and not v_neg["class_resolved_positive"],
      str([(v["per_step"], v["per_flop"]) for v in (v_hi, v_same, v_lo, v_neg)]))
check("flagged comparison is unresolved", mop.compare(s, arm(0.5), ["x"], 6.0, t, cR=106.33)["per_step"] == "unresolved")
check("SOAP not resolved positive: not read", mop.compare(arm(0.0), arm(1.0), [], 6.0, t)["per_step"] == "not read")
V_ = {"identity": v_hi, "diag": v_lo, "kron": v_lo}
check("outcomes", mop.outcome(True, V_, [])[0] == "D" and mop.outcome(True, dict(V_, diag=v_hi), [])[0] == "A" and
      mop.outcome(True, dict(V_, diag=v_same), [])[0] == "B" and
      mop.outcome(True, {"identity": v_lo, "diag": v_lo, "cg4": v_hi}, ["cg4"])[0] == "A" and
      mop.outcome(True, {"identity": v_lo, "diag": v_lo}, [])[0] == "C" and mop.outcome(False, V_, [])[0] == "D")
print("TEST_MOP OK", flush=True)
