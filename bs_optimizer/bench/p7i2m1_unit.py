#!/usr/bin/env python
"""p7i2m1_unit.py -- P7i2.m1 unit test (CPU, float64, tiny shapes).  Prints P7I2M1 UNIT OK or P7I2M1 UNIT FAIL.
  1. p7i2m1.Projector against a dense SVD projector of all generators (linear, translation, scaling, q/k, v/o) to 1e-10.
  2. a1late.make_project(th)(a, rounds=R) approaching P' a as R grows (P' = the same dense projector without translations).
  3. the translation leaves fwd unchanged.
  4. p7i2m1.reading_rule and g5_rule on synthetic lags.
The script and a1late.py are imported with a dummy env (tiny YT, YV, YD); no replay, no run.
"""
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(1, os.environ.get("YBENCH", HERE))
for k_ in ("Y7K", "Y7TAUS"):
    os.environ.pop(k_, None)
os.environ.update({"YOUT": tempfile.mkdtemp(prefix="p7i2m1_unit_"), "YPAR": "x", "YIN": "x", "YRESMD5": "x", "YDEV": "cpu",
                   "YLOSS": "ce", "YSEED": "5", "YN": "32", "YT": "5", "YV": "6", "YD": "4", "YNB": "2", "YHO": "4"})
import torch  # noqa: E402
import p7i2m1 as M  # noqa: E402

P, ys, F64 = M.P, M.ys, M.F64
torch.manual_seed(0)
ok, out = True, []


def chk(name, val, lim):
    global ok
    good = val <= lim
    ok &= good
    out.append("%-62s %.3e  (limit %.0e)  %s" % (name, val, lim, "ok" if good else "FAIL"))


def truth(name, cond):
    chk(name + " (0 = yes)", 0 if cond else 1, 0)


th = P.to64(ys.init(3))
keys = list(th.keys())
M.A.KEYS = keys
flat = lambda a: torch.cat([a[k].reshape(-1) for k in keys])  # noqa: E731


def unflat(v):
    o, i = {}, 0
    for k in keys:
        n = th[k].numel()
        o[k] = v[i:i + n].reshape(th[k].shape).clone()
        i += n
    return o


n = flat(th).numel()
zero = lambda: {k: torch.zeros_like(v) for k, v in th.items()}  # noqa: E731
lin, tra, rest = [], [], []
I = torch.eye(n, dtype=F64)
for i in range(n):                                               # ker P_l: (1 - P_l) e_i
    lin.append(I[i] - flat(P.lin_proj(unflat(I[i]))))
D_ = th["emb"].shape[1]
for j in range(D_):                                              # translation, uncentred
    t = zero()
    t["emb"][:, j] = 1.0
    t["pos"][:, j] = -1.0
    tra.append(flat(t))
s = zero()                                                       # scaling
for k in keys:
    if k in ("emb", "pos") or k.split(".")[-1] in ("o", "w2", "c2"):
        s[k] = th[k].clone()
rest.append(flat(s))
for b in range(ys.NB):
    q, k_, v, o = (th["b%d.%s" % (b, x)] for x in "qkvo")
    d = q.shape[0]
    for i in range(d):
        for j in range(d):
            Mm = torch.zeros(d, d, dtype=F64)
            Mm[i, j] = 1.0
            t = zero()
            t["b%d.q" % b], t["b%d.k" % b] = Mm @ q, -Mm.T @ k_
            rest.append(flat(t))
            t = zero()
            t["b%d.v" % b], t["b%d.o" % b] = Mm @ v, -o @ Mm
            rest.append(flat(t))


def dense(cols):
    U, S, _ = torch.linalg.svd(torch.stack(cols, 1), full_matrices=False)
    U = U[:, S > 1e-10 * S[0]]
    return U, (lambda x: x - U @ (U.T @ x))


U, Pd = dense(lin + tra + rest)
U1, Pd1 = dense(lin + rest)
Pr = M.Projector(th)
out.append("    tiny model: %d weights; dense null rank %d (without translations %d); direct Q rank %d" % (n, U.shape[1], U1.shape[1], Pr.rank))
rank_lin = dense(lin)[0].shape[1]
truth("direct Q rank = dense null rank - dense rank of ker P_l", Pr.rank == U.shape[1] - rank_lin)
truth("translation adds to the null span", U.shape[1] > U1.shape[1])
for i in range(5):
    a = torch.randn(n, dtype=F64)
    chk("direct P vs dense projector, random a %d (|diff|/|a|)" % i, float((flat(Pr(unflat(a))) - Pd(a)).norm() / a.norm()), 1e-10)
proj = P.make_project(th)
a = torch.randn(n, dtype=F64)
errs = []
for R in (6, 60, 600, 3000):
    errs.append(float((flat(proj(unflat(a), rounds=R)) - Pd1(a)).norm() / a.norm()))
out.append("    project(a, rounds 6/60/600/3000) - P'a: %s" % ["%.3g" % e for e in errs])
truth("rounds approach P'a (non-increasing)", all(errs[i + 1] <= errs[i] + 1e-10 for i in range(3)))
chk("project at 3000 rounds vs P'a", errs[-1], max(1e-8, errs[0] * 1e-3))
x = torch.randint(0, ys.V, (3, ys.T))
c = torch.randn(D_, dtype=F64)
th2 = dict(th, emb=th["emb"] + c, pos=th["pos"] - c)
chk("translation leaves fwd unchanged (max |dz|)", float((ys.fwd(th2, x) - ys.fwd(th, x)).abs().max()), 1e-10)


def lag(e_b, e_a=None, g5=True, stop="tol", e_c="same", corr=True):
    return {"e_b": e_b, "e_a": e_b if e_a is None else e_a, "g5": g5, "g5_why": [] if g5 else ["rho = 1 > 2e-4"],
            "scaling_quotient": 0.5, "corr": {"stop": stop, "e_c": e_b if e_c == "same" else e_c} if corr else None}


base = {0: lag(0.0), 5: lag(0.1, e_a=0.2), 10: lag(0.19), 30: lag(0.8, corr=False)}
r = M.reading_rule(base)
p = r["per_L"]
truth("admitted; L=5, 10 resolved; L=30 unchecked", r["admitted_L0"] and p[5]["status"] == p[10]["status"] == "resolved"
      and p[30]["status"].startswith("unchecked") and p[30]["value"] == 0.8)
truth("|e_a - e_b| > 0.01 is recorded, e_b still read", p[5]["cg_null_residual_over_delta"] and p[5]["value"] == 0.1)
truth("0.19 reads within d's bias", p[10]["label_0.2"].startswith("below, within"))
for name, kw in (("G5 not met", {"g5": False}), ("correction at cap", {"stop": "cap"}), ("e_c off by 0.02", {"e_c": 0.12}),
                 ("correction timeout", {"stop": "timeout"})):
    r = M.reading_rule(dict(base, **{}) | {5: lag(0.1, **kw)})
    truth("%s -> L=5 unresolved, L=10 resolved" % name, r["per_L"][5]["value"] is None and r["per_L"][10]["value"] == 0.19)
r = M.reading_rule(base | {0: lag(0.06)})
truth("e_b(0) = 0.06 -> no lag read", not r["admitted_L0"] and all(v["value"] is None for v in r["per_L"].values()))
truth("g5: b large but z negligible is met", M.g5_rule(1.0, True, 1e-4)[0])
truth("g5: b large, z not negligible is not met", not M.g5_rule(1e-3, False, 1e-4)[0])
truth("g5: rho 3e-4 is not met", not M.g5_rule(0.0, False, 3e-4)[0])

print("\n".join(out))
print("P7I2M1 UNIT OK" if ok else "P7I2M1 UNIT FAIL")
sys.exit(0 if ok else 1)
