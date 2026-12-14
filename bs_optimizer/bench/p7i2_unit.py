#!/usr/bin/env python
"""p7i2_unit.py -- the known-spectrum test of P7i2 rev 1.4's solver (contract Code-audit items: "Test on a matrix with a
known spectrum: f_delta and u(delta) exact to 1e-8; iterations and residual logged per (L, tau); a cap-set value flagged
unresolved").  CPU, float64, seconds.  Prints P7I2 UNIT OK or P7I2 UNIT FAIL.

The operator is G = Q diag(lam) Q^T on a dict of two tensors (the bench's layout), with lam spanning [1e-9, 1] plus an exact
null block (the symmetry-null part) and a near-null block; b has components on all of them.  Checked against the direct
solve (G + delta I)^{-1} in float64:
  1. u(delta) to 1e-8 relative and f_delta to 1e-8 absolute at tau in {1e-4, 1e-6} (tol 1e-12, generous cap);
  2. the resume path (tol 1e-4 then tol 1e-5 from the saved state) reproduces a fresh tol 1e-5 solve to 1e-12;
  3. a cap below the needed count returns stop "cap" (the caller reads it unresolved), and a past deadline returns "timeout";
  4. the null-shift identity for f_delta at more projection rounds (b6 - b50 in null(G)) to 1e-8;
  5. power_lmax returns lambda_max to 1e-6 relative in 30 iterations on a spectrum with a gap at the top.
  8. p7i2.ladder_u: u_6 + z / delta equals the direct damped solve on the converged right-hand side (z in the known null
     space), and its residual equals u_6's (tol 1e-4); p7i2.guard passes that z and fails a z outside null(G).
  9. p7i2.reading_rule on synthetic legs: a failed guard and a failed |e-hat_200 - e-hat_50| leave L unresolved, the
     other admission rules, the tau-spread, and the printed lines.
"""
import math
import os
import sys

import torch

sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
import p7i2_cg as C  # noqa: E402

torch.manual_seed(0)
F = torch.float64
n1, n2 = 40, 24
n = n1 + n2
Q, _ = torch.linalg.qr(torch.randn(n, n, dtype=F))
lam = torch.cat([torch.zeros(6, dtype=F),                        # exact null (symmetry-null stand-in)
                 torch.logspace(-9, -7, 8, dtype=F),             # near-null
                 torch.logspace(-5, -0.3, n - 15, dtype=F),
                 torch.tensor([1.0], dtype=F)])                  # top eigenvalue, gap to the next (~0.5)
lam_max = 1.0
Gm = Q @ torch.diag(lam) @ Q.T


def split(x):
    return {"a": x[:n1].reshape(8, 5).clone(), "b": x[n1:].reshape(4, 6).clone()}


def cat(d):
    return torch.cat([d["a"].reshape(-1), d["b"].reshape(-1)])


def Gop(v):
    return split(Gm @ cat(v))


b = split(torch.randn(n, dtype=F))
ok, out = True, []


def chk(name, val, lim):
    global ok
    good = val <= lim and math.isfinite(val)
    ok &= good
    out.append("%-58s %.3e  (limit %.0e)  %s" % (name, val, lim, "ok" if good else "FAIL"))


for tau in (1e-4, 1e-6):
    delta = tau * lam_max
    u, info, _ = C.cg_damped(Gop, b, delta, tol=1e-12, cap=20000, log_every=0)
    ue = -torch.linalg.solve(Gm + delta * torch.eye(n, dtype=F), cat(b))
    chk("tau %g: |u - u_exact| / |u_exact|" % tau, float((cat(u) - ue).norm() / ue.norm()), 1e-8)
    fe = float((delta * ue).norm() / cat(b).norm())
    chk("tau %g: |f_delta - exact| (f = %.6f)" % (tau, fe), abs(C.f_delta(u, delta, b) - fe), 1e-8)
    chk("tau %g: true residual at stop (iterations %d)" % (tau, info["iterations"]), info["residual_true_final"], 1e-10)
    out.append("    tau %g: stop %s, iterations %d, recursive %.3g, true %.3g" % (
        tau, info["stop"], info["iterations"], info["residual_recursive_final"], info["residual_true_final"]))

delta = 1e-6
u5, i5, _ = C.cg_damped(Gop, b, delta, tol=1e-5, cap=20000, log_every=0)
u4, i4, st = C.cg_damped(Gop, b, delta, tol=1e-4, cap=20000, log_every=0)
u45, i45, _ = C.cg_damped(Gop, b, delta, tol=1e-5, cap=20000, state=st, log_every=0)
chk("resume tol 1e-4 -> 1e-5 vs fresh tol 1e-5 (|du|/|u|)", float((cat(u45) - cat(u5)).norm() / cat(u5).norm()), 1e-12)
chk("resume iteration count equals fresh (|diff|)", abs(i45["iterations"] - i5["iterations"]), 0)

_, ic, _ = C.cg_damped(Gop, b, delta, tol=1e-12, cap=5, log_every=0)
chk("cap 5: stop is 'cap' (0 = yes)", 0 if ic["stop"] == "cap" and ic["iterations"] == 5 else 1, 0)
_, it_, _ = C.cg_damped(Gop, b, delta, tol=1e-12, cap=100, deadline=0.0, log_every=0)
chk("past deadline: stop is 'timeout' (0 = yes)", 0 if it_["stop"] == "timeout" else 1, 0)

# null-shift identity: b6 = b50 + z, z in null(G)
zn = Q[:, :6] @ torch.randn(6, dtype=F)
b50 = split(cat(b) - Q[:, :6] @ (Q[:, :6].T @ cat(b)))            # b with its exact-null part removed
b6 = split(cat(b50) + 0.3 * zn)
u6, _, _ = C.cg_damped(Gop, b6, delta, tol=1e-12, cap=20000, log_every=0)
ue50 = -torch.linalg.solve(Gm + delta * torch.eye(n, dtype=F), cat(b50))
fe50 = float((delta * ue50).norm() / cat(b50).norm())
chk("null-shift f_delta(50) vs direct (abs)", abs(C.f_delta_null_shift(u6, delta, b6, b50) - fe50), 1e-8)
dz = split(cat(b6) - cat(b50))
chk("null check ||G(b6-b50)|| / (lam_max ||b6-b50||)", float(cat(Gop(dz)).norm() / (lam_max * cat(dz).norm())), 1e-12)

lm, h = C.power_lmax(Gop, split(torch.randn(n, dtype=F)), nit=30)
chk("power_lmax 30 its: |lam - lam_max| / lam_max (%.8f)" % lm, abs(lm - lam_max) / lam_max, 1e-6)

# 6. C-T1 (tm5 ruling (1), W13): the three solver-class branches on q = f(tau_lo)/f(tau_hi), exact spectral f_delta
def f_spec(lams, w, d):                                           # f_delta^2 = sum (d/(l+d))^2 w_i / sum w_i, lambda_max = 1
    return float(torch.sqrt(((d / (lams + d)) ** 2 * w).sum() / w.sum()))
for name, lams, want in (("well-conditioned range", torch.logspace(-2, 0, 50, dtype=F), "range-dominated"),
                         ("exact null part", torch.cat([torch.zeros(20, dtype=F), torch.logspace(-2, 0, 30, dtype=F)]), "b"),
                         ("near-null tail", torch.logspace(-7, -5, 50, dtype=F), "near-null")):
    wts = torch.ones_like(lams)
    q = f_spec(lams, wts, 1e-6) / f_spec(lams, wts, 1e-4)
    got, thr = C.classify_q(q, 1e-6, 1e-4)
    chk("class %s: q %.4f -> %s (want %s; 0 = match)" % (name, q, got, want), 0 if got == want else 1, 0)
# 7. C-T2 (tm5 ruling (2)): the printed bound (nc/tau)|z|/|b_r| covers the null-shift error when z is only near-null
for eps in (1e-8, 1e-6):
    zr = Q[:, 6:14] @ torch.randn(8, dtype=F) * 1e-3              # z in the near-null block (lam 1e-9..1e-7)
    b6n = cat(b) + zr; b6n_d, bn_d = split(b6n), b
    tau_ = eps; dd = tau_ * lam_max
    u6n, _, _ = C.cg_damped(Gop, b6n_d, dd, tol=1e-12, cap=20000, log_every=0)
    ue_r = -torch.linalg.solve(Gm + dd * torch.eye(n, dtype=F), cat(bn_d))
    f_true = dd * float(ue_r.norm()) / float(cat(bn_d).norm())
    f_sh = C.f_delta_null_shift(u6n, dd, b6n_d, bn_d)
    nc = float(cat(Gop(split(zr))).norm() / (lam_max * zr.norm()))
    bound = (nc / tau_) * float(zr.norm()) / float(cat(bn_d).norm())
    chk("C-T2 tau %g: |f_shift - f_true| %.3g <= bound %.3g (excess, 0 = covered)" % (tau_, abs(f_sh - f_true), bound),
        max(0.0, abs(f_sh - f_true) - bound - 1e-10), 0)
# 8, 9: the bench's own ladder, guard and reading rule (p7i2.py imported with a dummy env; no model run)
import tempfile  # noqa: E402

os.environ.update({"YOUT": tempfile.mkdtemp(prefix="p7i2_unit_"), "YIN": "x", "YRESMD5": "x", "YDEV": "cpu", "YLOSS": "ce",
                   "YSEED": "5", "Y7I2JSON": "x", "Y7LABEL": "t6"})
import p7i2 as M  # noqa: E402

delta = 1e-6
zn = 0.3 * (Q[:, :6] @ torch.randn(6, dtype=F))
g_c = split(cat(b) - Q[:, :6] @ (Q[:, :6].T @ cat(b)))            # converged right-hand side (exact-null part removed)
g_6 = split(cat(g_c) + zn)
u_ex = -torch.linalg.solve(Gm + delta * torch.eye(n, dtype=F), cat(g_c))
u6, _, _ = C.cg_damped(Gop, g_6, delta, tol=1e-12, cap=20000, log_every=0)
ur = M.ladder_u(u6, g_6, g_c, delta)
chk("ladder_u vs direct solve on converged rhs (|du|/|u|)", float((cat(ur) - u_ex).norm() / u_ex.norm()), 1e-8)
u6t, i6t, _ = C.cg_damped(Gop, g_6, delta, tol=1e-4, cap=20000, log_every=0)
urt = M.ladder_u(u6t, g_6, g_c, delta)
res6 = (Gm @ cat(u6t) + delta * cat(u6t) + cat(g_6))
resr = (Gm @ cat(urt) + delta * cat(urt) + cat(g_c))
chk("tol 1e-4: residual of u_r = residual of u_6 (|dr|/|g|)", float((resr - res6).norm() / cat(g_c).norm()), 1e-8)
chk("tol 1e-4: relative residual of u_r on the converged rhs", float(resr.norm() / cat(g_c).norm()), 1.2e-4)
dz = M.A.add(g_6, g_c, -1.0)
gd = M.guard(C.nrm(Gop(dz)), C.nrm(dz), C.nrm(g_c), C.nrm(g_6), delta)
chk("guard passes z in null(G) (0 = valid), b %.3g" % gd["b"], 0 if gd["valid"] else 1, 0)
dz = split(Q[:, -1] * 1e-3)                                       # not in null(G): top eigenvector
gd = M.guard(C.nrm(Gop(dz)), C.nrm(dz), C.nrm(g_c), C.nrm(g_6), delta)
chk("guard fails z outside null(G) (0 = not valid), b %.3g" % gd["b"], 1 if gd["valid"] else 0, 0)


def truth(name, cond):
    chk(name + " (0 = yes)", 0 if cond else 1, 0)


def leg(e, stop="tol", f=0.5, e50=None, e6=None, v200=True, v50=True):
    lad = {r: {"e_hat": x, "valid": v, "b": 0.0 if v else 1.0, "f_delta": f} for r, x, v in
           (("6", e if e6 is None else e6, True), ("20", e, True), ("50", e if e50 is None else e50, v50), ("200", e, v200))}
    okp, why = M.proj_admit(lad)
    return {"ladder": lad, "projection_admitted": okp, "projection_why_not": why, "resolved_solve": stop == "tol",
            "solve": {"stop": stop}, "f_delta": f}


def rr(okd):
    return {"detector_pass": okd, "solve": {"stop": "tol"}}


def lag(tau, lg, det=None, dg=1e-8, flat=False):
    d = {"legs": {tau: lg}}
    if det is not None:
        d["legs"]["reread"] = rr(det)
    d.update({"projection_depth": {"sym_null_6_minus_50_rel": dg}} if flat
             else {"rec": {"projection_depth": {"sym_null_6_minus_50_rel": dg}}})
    return d


def t6(**over):
    per = {0: lag(1e-6, leg(0.01), True), 10: lag(1e-6, leg(0.19, e6=0.22), True), 5: lag(1e-6, leg(0.30, e6=0.29)),
           30: lag(1e-6, leg(0.9, "cap"))}
    per.update({int(k[1:]): v for k, v in over.items()})
    M.LABEL, M.TAUS, M.REREAD = "t6", [1e-6], [0, 10]
    return M.reading_rule(per, True, None)


r = t6()
p = r["per_L"]
truth("t6 admitted", r["admitted"]["1e-06"]["admitted"])
truth("t6 L=10 resolved at e-hat_200, spread floor", p["10"]["resolved"] and p["10"]["e_hat"] == 0.19
      and p["10"]["tau_spread_not_an_error_bound"] == 0.05)
truth("t6 0.19 reads within d's bias", p["10"]["label_0.2"].startswith("below, within d's bias"))
truth("t6 L=30 cap-set unresolved", not p["30"]["resolved"])
truth("t6 printed E5, DPROJ10", r["printed"]["5"]["E"] == 0.30 and abs(r["printed"]["10"]["DPROJ"] - 0.03) < 1e-12)
for name_, kw in (("failed guard b_200", {"v200": False}), ("failed guard b_50", {"v50": False}),
                  ("failed |e200 - e50|", {"e50": 0.33})):
    r = t6(L5=lag(1e-6, leg(0.30, **kw)))
    truth("t6 %s -> L=5 unresolved, E5 none, L=10 resolved" % name_,
          not r["per_L"]["5"]["resolved"] and r["printed"]["5"]["E"] is None and r["per_L"]["10"]["resolved"])
truth("b_200 invalid -> DPROJ5 none", t6(L5=lag(1e-6, leg(0.30, v200=False)))["printed"]["5"]["DPROJ"] is None)
truth("detector not passed at L=10 -> unresolved", not t6(L10=lag(1e-6, leg(0.19), False))["per_L"]["10"]["resolved"])
for name_, l0 in (("L=0 detector not passed", lag(1e-6, leg(0.01), False)), ("e-hat(0) 0.06", lag(1e-6, leg(0.06), True)),
                  ("6->50 change 1e-5 at L=0", lag(1e-6, leg(0.01), True, dg=1e-5))):
    truth("t6 %s -> not admitted" % name_, not t6(L0=l0)["admitted"]["1e-06"]["admitted"])

t6r = {"settings": {"TAUS": [1e-6], "REREAD": [0, 10]},
       "p7i2": {"lags": {"0": lag("1e-06", leg(0.01), True, flat=True), "10": lag("1e-06", leg(0.40, f=0.6), True, flat=True),
                         "5": lag("1e-06", leg(0.12, f=0.4), flat=True)}}}


def t3(**over):
    per = {0: lag(3e-7, leg(0.02)), 10: lag(3e-7, leg(0.49, f=0.3)), 5: lag(3e-7, leg(0.13, f=0.2))}
    per.update({int(k[1:]): v for k, v in over.items()})
    M.LABEL, M.TAUS, M.REREAD = "t3", [3e-7], []
    return M.reading_rule(per, True, t6r)


r = t3()
p = r["per_L"]
truth("t3 L=10 spread |0.49 - 0.40|", p["10"]["resolved"] and abs(p["10"]["tau_spread_not_an_error_bound"] - 0.09) < 1e-12)
truth("t3 L=5 spread floor", abs(p["5"]["tau_spread_not_an_error_bound"] - 0.05) < 1e-12)
truth("t3 raw q at 6 and 200", abs(p["10"]["raw_q_6_rounds"] - 0.5) < 1e-12 and abs(p["10"]["raw_q_200_rounds"] - 0.5) < 1e-12)
truth("t3 outcome both", r["outcome"].startswith("resolved at L = 5 and L = 10"))
truth("t3 3e-7 leg not projection-admitted -> spread floor",
      abs(t3(L10=lag(3e-7, leg(0.49, e50=0.6)))["per_L"]["10"]["tau_spread_not_an_error_bound"] - 0.05) < 1e-12)
t6r["p7i2"]["lags"]["10"] = lag("1e-06", leg(0.4, "cap"), True, flat=True)
truth("t3 outcome L=5 only", t3()["outcome"].startswith("resolved at L = 5 only"))
t6r["p7i2"]["lags"]["5"] = lag("1e-06", leg(0.1, "timeout"), flat=True)
truth("t3 outcome none", t3()["outcome"].startswith("unresolved at both"))

print("\n".join(out))
print("P7I2 UNIT OK" if ok else "P7I2 UNIT FAIL")
sys.exit(0 if ok else 1)
