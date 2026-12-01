"""p7i2_cg.py -- P7i2 rev 1.4 (contract active/inbox/2026-11-30_1845_active-admin_P7i2-lag-convergence-why-rev1.4.md,
md5 76185804e19107e0f14aac2bcd3a6da7): the one new code path, CG on the SPD operator G + delta I (Method 2(i)-(ii)).

Pure functions on dicts of tensors (the bench's parameter layout); no model, no env, so the known-spectrum unit test
(p7i2_unit.py) runs the exact code the bench run uses.  The arithmetic is a1late.py cg_r5's (stepgap.cg without a
preconditioner: dot, axpy), with the product G v replaced by G v + delta v.

  cg_damped(Gop, b, delta, tol, cap, ...)  solves (G + delta I) u = -b from u = 0.
    stop "tol":  recursive relative residual sqrt(r.r / b.b) <= tol (contract: <= tol = 1e-4);
    stop "cap":  `cap` iterations reached first  -> the value is cap-set, read as unresolved by the caller;
    stop "timeout": the lane deadline was reached inside the solve -> unresolved ("timeout, unresolved", contract Cost);
    stop "breakdown": q^T (G + delta I) q <= 0 (cannot happen for SPD; logged as a bug signal).
  The state (d, r, q, rz, r0, it) can be returned and resumed with a smaller tol and a larger cap: the convergence detector's
  tol/10 re-read continues the same iteration sequence, which is the arithmetic of a fresh solve from u = 0 to tol/10
  (CG is deterministic from u = 0), without repeating the first iterations.
  The final true relative residual ||(G + delta I) u + b|| / ||b|| costs one more product (recorded; the recursive one stops).
"""
import math
import time

dot = lambda a, b: sum(float((a[k] * b[k]).sum()) for k in a)          # noqa: E731  (stepgap.dot)
axpy = lambda al, a, b: {k: al * a[k] + b[k] for k in a}              # noqa: E731  (stepgap.axpy)
nrm = lambda a: math.sqrt(dot(a, a))                                  # noqa: E731


def cg_damped(Gop, b, delta, tol, cap, deadline=None, state=None, log=None, log_every=100, tag=""):
    """CG on (G + delta I) u = -b.  Gop(v) -> G v (dict).  Returns (u, info, state).  `state` resumes an earlier call."""
    t0 = time.time()
    if state is None:
        d = {k: v.mul(0) for k, v in b.items()}
        r = {k: -v for k, v in b.items()}
        q = {k: v.clone() for k, v in r.items()}
        rz = r0 = dot(r, r)
        it, nprod = 0, 0
    else:
        d, r, q, rz, r0, it, nprod = (state[x] for x in ("d", "r", "q", "rz", "r0", "it", "nprod"))
    rel = math.sqrt(rz / r0) if r0 > 0 else 0.0
    stop, hist = None, []
    if rel <= tol:
        stop = "tol"
    while stop is None:
        if it >= cap:
            stop = "cap"
            break
        if deadline is not None and time.time() > deadline:
            stop = "timeout"
            break
        Gq = Gop(q)
        nprod += 1
        Aq = axpy(delta, q, Gq)                       # (G + delta I) q
        qAq = dot(q, Aq)
        if qAq <= 0:
            stop = "breakdown (q^T (G + delta I) q = %.3g <= 0 at iteration %d)" % (qAq, it + 1)
            break
        al = rz / qAq
        d = axpy(al, q, d)
        r = axpy(-al, Aq, r)
        rn = dot(r, r)
        it += 1
        rel = math.sqrt(rn / r0)
        if log_every and it % log_every == 0:
            hist.append([it, rel])
            if log:
                log("    %s CG it %d residual %.4g" % (tag, it, rel))
        if rel <= tol:
            stop = "tol"
            q = axpy(rn / rz, q, r)                   # keep the state consistent for a resume
            rz = rn
            break
        q = axpy(rn / rz, q, r)
        rz = rn
    Au = axpy(delta, d, Gop(d))
    nprod += 1
    true_rel = nrm(axpy(1.0, Au, b)) / nrm(b)
    info = {"iterations": it, "stop": stop, "tol": tol, "cap": cap, "delta": delta,
            "residual_recursive_final": rel, "residual_true_final": true_rel, "G_products": nprod,
            "seconds": time.time() - t0, "residual_every_%d" % log_every: hist}
    st = {"d": d, "r": r, "q": q, "rz": rz, "r0": r0, "it": it, "nprod": nprod}
    return d, info, st


def power_lmax(Gop, v0, nit=30):
    """lambda_max(G) by `nit` power iterations from v0 (contract W4: 30 iterations on Av(..,"G")); returns the last
    Rayleigh quotient (a lower bound on lambda_max that converges to it) and the history."""
    v = {k: x / nrm(v0) for k, x in v0.items()}
    hist, lam = [], 0.0
    for _ in range(nit):
        w = Gop(v)
        lam = dot(v, w)
        hist.append(lam)
        n = nrm(w)
        if n == 0:
            break
        v = {k: x / n for k, x in w.items()}
    return lam, hist


def f_delta(u, delta, b):
    """filtered fraction f_delta = ||delta (G + delta I)^{-1} b|| / ||b|| = ||delta u|| / ||b||  (u = -(G + delta I)^{-1} b)."""
    return abs(delta) * nrm(u) / nrm(b)


def f_delta_null_shift(u6, delta, b6, b_r):
    """f_delta for the right-hand side b_r (b projected with more rounds) from the solve on b6, when b6 - b_r lies in
    null(G):  u_r = -(G + delta I)^{-1} b_r = u6 + (b6 - b_r) / delta  exactly, so delta u_r = delta u6 + (b6 - b_r).
    The hypothesis is checked by the caller (||G (b6 - b_r)|| / (lambda_max ||b6 - b_r||) is logged).  Contract Method 2(iv)
    and the solver-class rule (6 -> 50 rounds) need f_delta at 50 rounds; this gives it without a second solve."""
    w = {k: delta * u6[k] + (b6[k] - b_r[k]) for k in u6}
    return nrm(w) / nrm(b_r)


def classify_q(q, tau_lo, tau_hi, cls_b=1.25, kappa=3.0):
    """Solver-class rule on q = f_delta(tau_lo) / f_delta(tau_hi) (C-T1; tm5 R-H1b ruling (1); contract W13 wording).
    f_delta is non-decreasing in delta, so q <= 1.  (b) outside range(G) if q >= 1/cls_b (plateau); near-null if
    kappa*rho_tau <= q < 1/cls_b (falls sub-proportionally); range-dominated if q < kappa*rho_tau; rho_tau = tau_lo/tau_hi.
    kappa = 3 is a disclosed design constant.  Returns (label, threshold)."""
    thr = kappa * tau_lo / tau_hi
    if q >= 1.0 / cls_b:
        return "b", thr
    if q >= thr:
        return "near-null", thr
    return "range-dominated", thr
