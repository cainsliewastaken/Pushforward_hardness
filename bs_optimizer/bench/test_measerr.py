"""test_measerr.py -- unit test of measerr.py (E12), CPU, seconds.  Staged as held/D3/code_r33/bench_test_measerr.py.
Usage: python test_measerr.py [path to measerr.py]   Prints one line per check and "MEASERR TESTS OK" (exit 0) or "MEASERR TESTS FAIL".
Checks (rev 3.6 CARRY item 5: "its unit test reproduces the tent check on reduced draws and checks per-quantity SEs"):
  1 tent check (E12 verifier tent.py b5e6e706, reduced 200000 -> 20000 draws): concave quadratics on a symmetric band, the
    five-point bound never under-reads the band maximum; s_A clause under-reads it (the reason it was dropped)
  2 general spacing (E12 C3, tm5 e12_check (c)): random concave, convex and monotone functions on clipped bands, 0 violations;
    an interior bump violates it (the bound's stated limit)
  3 per-quantity SEs (C2): band()'s SE of each of Z(a), Z(b), Z(c), T_R, T_L equals the direct sd/sqrt(n) of that per-unit
    vector, and T_R's SE at h_R = h_L, rho = 0.9 is about sqrt(5 - 4 rho) = 1.18 x SE(Z(b)) (not a re-used SE(Z(b)))
  4 se() unbiased (a)4: Monte Carlo mean of se^2 vs Var(mean)
  5 crossed (b): E[two-term SE^2] - Var(z bar) = sigma_e^2/(B|F|); unbiased form matches Var(z bar)
  6 rule edge cases: resolve (resolvable / resolved negative / unresolved / floor), point, not_resolved_negative, band reasons
    (eta <= 0, r_eta > r_max at the caller's r_max, cap kink, spacing -> 0, clipped t2 n/a, above, below, indeterminate)
"""
import importlib.util
import math
import os
import sys

import numpy as np
import torch

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.realpath(__file__)), "measerr.py")
spec = importlib.util.spec_from_file_location("measerr", path)
me = importlib.util.module_from_spec(spec)
spec.loader.exec_module(me)
torch.manual_seed(0)
rng = np.random.default_rng(0)
bad = []


def check(name, ok, detail=""):
    print("%-4s %-58s %s" % ("ok" if ok else "BAD", name, detail))
    if not ok:
        bad.append(name)


# 1 tent check, reduced draws (tent.py's construction)
n = 20000
viol = viol_sA = 0
loose = []
xs = np.linspace(-1.0, 1.0, 401)
for _ in range(n):
    c = rng.uniform(0.1, 5); x0 = rng.uniform(-2, 2); d = rng.normal()
    f = lambda x: -c * (x - x0) ** 2 + d                                   # noqa: E731
    fmax = f(xs).max()
    U = me.five_point_max(f(-1.0), f(0.0), f(1.0), 1.0, 1.0)
    viol += U < fmax - 1e-12
    loose.append(U - fmax)
    sA = x0 + rng.normal(0, 0.5)
    m = max(f(-1.0), f(0.0), f(1.0), f(sA)) if -1 <= sA <= 1 else max(f(-1.0), f(0.0), f(1.0))
    viol_sA += m < fmax - 1e-9
check("1 tent: concave five-point violations", viol == 0, "%d of %d; median looseness %.3g" % (viol, n, float(np.median(loose))))
check("1 tent: s_A clause under-reads (expected > 0)", viol_sA > 0, "%d of %d" % (viol_sA, n))

# 2 general spacing: concave, convex, monotone on clipped bands; interior bump breaks it
v2 = 0
for _ in range(20000):
    a, b = 0.0, rng.uniform(0.05, 1.0)
    cc = b + rng.uniform(0.01, 1.0) * b                                   # hR != hL (a clipped band)
    kind = rng.integers(3)
    p = rng.normal(size=3)
    if kind == 0:
        g = lambda x, p=p: -abs(p[0]) * (x - p[1]) ** 2 + p[2]              # noqa: E731  concave
    elif kind == 1:
        g = lambda x, p=p: abs(p[0]) * (x - p[1]) ** 2 + p[2]               # noqa: E731  convex
    else:
        g = lambda x, p=p: p[0] * np.tanh(3 * x + p[1]) + p[2]              # noqa: E731  monotone
    grid = np.linspace(a, cc, 501)
    v2 += me.five_point_max(g(a), g(b), g(cc), b - a, cc - b) < g(grid).max() - 1e-10
check("2 general spacing: concave/convex/monotone violations", v2 == 0, "%d of 20000" % v2)
bump = lambda x: math.exp(-((x - 0.25) / 0.02) ** 2)                       # noqa: E731
fp = me.five_point_max(bump(0.0), bump(0.5), bump(1.0), 0.5, 0.5)
check("2 interior bump breaks the bound (stated limit)", fp < 1.0 - 1e-6, "five-point %.3g vs true max 1" % fp)

# 3 per-quantity SEs through band()
nF = 4096
rho = 0.9
za0 = torch.randn(nF, dtype=torch.float64)
zb0 = rho * za0 + math.sqrt(1 - rho ** 2) * torch.randn(nF, dtype=torch.float64)
zc0 = rho * zb0 + math.sqrt(1 - rho ** 2) * torch.randn(nF, dtype=torch.float64)
eta, se_eta = 1.0, 0.1
pts = {}


def Zf(s):
    key = round(s, 12)
    if key not in pts:
        pts[key] = {round(eta - 2 * se_eta, 12): za0 - 3.0, round(eta, 12): zb0 - 3.0, round(eta + 2 * se_eta, 12): zc0 - 3.0}[key]
    return pts[key]


out = me.band(Zf, eta, se_eta, math.inf, math.sqrt(0.1))
Za, Zb, Zc = Zf(eta - 2 * se_eta), Zf(eta), Zf(eta + 2 * se_eta)
direct = {"Z(a)": Za, "Z(b)": Zb, "Z(c)": Zc, "T_R": 2 * Zb - Za, "T_L": 2 * Zb - Zc}
okse = all(abs(out["five"][k][1] - float(v.std(unbiased=True)) / math.sqrt(nF)) <= 1e-12 for k, v in direct.items())
check("3 per-quantity SE = direct sd/sqrt(n) for all five", okse, str({k: "%.4g" % v[1] for k, v in out["five"].items()}))
ratio = out["five"]["T_R"][1] / out["five"]["Z(b)"][1]
check("3 SE(T_R)/SE(Z(b)) ~ sqrt(5-4 rho) = 1.18 (C2)", abs(ratio - math.sqrt(5 - 4 * rho)) < 0.06, "%.3f" % ratio)
check("3 symmetric band, side below (all five <= -2 SE)", out["side"] == "<0.5", out["side"])
t2_direct = (Zc + Za - 2 * Zb) / 8
check("3 t2 = 1/8 second difference, SE direct", abs(out["t2"][0] - float(t2_direct.mean())) < 1e-15
      and abs(out["t2"][1] - float(t2_direct.std(unbiased=True)) / math.sqrt(nF)) < 1e-15, "%.3g +- %.2g" % tuple(out["t2"][:2]))

# 4 se() unbiased for Var(mean), iid units
reps, m_ = 4000, 16
x = torch.randn(reps, m_, dtype=torch.float64) * 2.0
s2 = np.mean([me.se(x[i]) ** 2 for i in range(reps)])
check("4 E[se^2] vs Var(mean) = 4/16", abs(s2 - 0.25) < 0.02, "%.4f" % s2)

# 5 crossed identity
Bn, Fn, sa, sb, sg = 4, 10, 0.3, 0.5, 1.0
reps = 20000
zbar, two, unb = [], [], []
for _ in range(reps):
    z = (sa * torch.randn(Bn, 1, dtype=torch.float64) + sb * torch.randn(1, Fn, dtype=torch.float64)
         + sg * torch.randn(Bn, Fn, dtype=torch.float64))
    r = me.crossed(z)
    zbar.append(r["mean"]); two.append(r["se2_two_term"]); unb.append(r["se2_unbiased"])
var_true = sa ** 2 / Bn + sb ** 2 / Fn + sg ** 2 / (Bn * Fn)
check("5 Var(z bar) Monte Carlo vs identity", abs(np.var(zbar) - var_true) / var_true < 0.04, "%.4g vs %.4g" % (np.var(zbar), var_true))
check("5 E two-term = Var + sigma_e^2/(B|F|)", abs(np.mean(two) - (var_true + sg ** 2 / (Bn * Fn))) / var_true < 0.03,
      "%.4g vs %.4g" % (np.mean(two), var_true + sg ** 2 / (Bn * Fn)))
check("5 E unbiased = Var", abs(np.mean(unb) - var_true) / var_true < 0.03, "%.4g vs %.4g" % (np.mean(unb), var_true))

# 6 rule edge cases
T = lambda mu, s=1.0, n=400: torch.full((n,), float(mu), dtype=torch.float64) + s * torch.linspace(-1.7, 1.7, n, dtype=torch.float64)  # noqa: E731
sd400 = float(T(0).std(unbiased=True)) / 20.0
check("6 resolve resolvable", me.resolve(T(10 * sd400 + 1e-3))["status"] == "resolvable")
check("6 resolve floor (mean > 2 SE but < floor) unresolved", me.resolve(T(1e-5, s=1e-6))["status"] == "unresolved")
check("6 resolve resolved negative", me.resolve(T(-10 * sd400))["status"] == "resolved negative")
check("6 resolve unresolved", me.resolve(T(1 * sd400))["status"] == "unresolved")
check("6 point above / below / indeterminate", me.point(T(3 * sd400))["side"] == ">0.5" and me.point(T(-3 * sd400))["side"] == "<0.5"
      and me.point(T(sd400))["side"].startswith("indeterminate"))
check("6 not_resolved_negative at -1 SE passes, at -3 SE fails",
      me.not_resolved_negative(T(-1 * sd400))["pass"] and not me.not_resolved_negative(T(-3 * sd400))["pass"])
Zc0 = lambda s: T(5 * sd400)                                                  # noqa: E731
check("6 band eta <= 0", me.band(Zc0, -0.5, 0.01, 2.0, 0.316)["reason"] == "eta")
check("6 band r_eta > r_max (caller's r_max)", me.band(Zc0, 1.0, 0.2, 2.0, 0.1)["reason"] == "r_eta"
      and me.band(Zc0, 1.0, 0.2, 2.0, 0.316)["side"] == ">0.5")
check("6 band centre at the cap -> cap kink", me.band(Zc0, 2.0, 0.1, 2.0, 0.316)["reason"] == "cap kink")
check("6 band spacing -> 0 at a clip", me.band(Zc0, 2.0 - 1e-14, 0.1, 2.0, 0.316)["reason"] == "spacing")
o = me.band(Zc0, 1.95, 0.1, 2.0, 0.316)
check("6 band clipped at cap: flags, t2 n/a, above", o["clipped_at_cap"] and o["c_cap_set"] and o["t2"] == "n/a (clipped)"
      and o["side"] == ">0.5" and abs(o["band"][2] - 2.0) < 1e-15)
o = me.band(lambda s: T(-5 * sd400 if s > 0.05 else 5 * sd400), 0.1, 0.06, 2.0, 1.0)
check("6 band clipped low, mixed signs -> indeterminate", o["clipped_low"] and o["side"].startswith("indeterminate"), o["side"])
print("MEASERR TESTS %s (%d failed: %s)" % ("OK" if not bad else "FAIL", len(bad), bad))
sys.exit(1 if bad else 0)
