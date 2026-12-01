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
print("\n".join(out))
print("P7I2 UNIT OK" if ok else "P7I2 UNIT FAIL")
sys.exit(0 if ok else 1)
