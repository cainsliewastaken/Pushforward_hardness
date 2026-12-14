"""signfit.py -- the order-1 fits on span{a, b} with free, same-sign and design-family coefficients, and BGPRIOR's per-state rules.

Shared by bgprior_align.py and (by import) BGKSTEP.  Plain python floats, no torch: every function is unit-testable.

Model (order 1, [truncation: order 1, remainder dropped, kernel at theta]):  q(c) = c^T r + c^T H c / 2,  step = c_a a + c_b b.
  free    c = -H^+ r, signs free.
  same    c_a c_b >= 0 (g = c_b/c_a in [0, inf), either overall sign): the free optimum if it satisfies it, else the lower-q of the
          boundary fits along a and along b.
  family  0 <= c_b/c_a <= 1: the free optimum if it satisfies it, else the lower-q of the boundary fits along a and along a + b.
cond = largest / smallest eigenvalue of H (inf if H is not positive definite); cond > COND_MAX makes the sign of c_a
indeterminate for that batch.
"""
import math

COND_MAX = 1e8        # disclosed convention (contract): a batch above it is indeterminate for the sign of c_a
PINV_REL = 1e-12      # below this eigenvalue ratio the free solve is the minimal-norm (rank-1) solution (numerics only)
NCA_MIN = 6           # batches of 8 with c_a < 0 opposite to c_b needed for (b)
DELTA_REL = 0.1       # disclosed convention: delta_s = 0.1 |mean J(same-sign)|
FLOOR_ALT = 1e-4      # the second margin whose disagreement makes a state floor-sensitive
KSE = 2.0


def qval(H, r, c):
    haa, hab, hbb = H
    ca, cb = c
    return ca * r[0] + cb * r[1] + 0.5 * (haa * ca * ca + 2 * hab * ca * cb + hbb * cb * cb)


def eig2(H):
    haa, hab, hbb = H
    tr = haa + hbb
    d = math.sqrt((haa - hbb) ** 2 + 4 * hab * hab)
    return 0.5 * (tr + d), 0.5 * (tr - d)


def cond(H):
    l1, l2 = eig2(H)
    return l1 / l2 if l2 > 0 and l1 > 0 else float("inf")


def free_fit(H, r):
    haa, hab, hbb = H
    ra, rb = r
    l1, l2 = eig2(H)
    if not l1 > 0:
        return (0.0, 0.0)
    det = haa * hbb - hab * hab
    if l2 > PINV_REL * l1 and det > 0:
        return (-(hbb * ra - hab * rb) / det, -(haa * rb - hab * ra) / det)
    # rank one: project r on the leading eigenvector
    vx, vy = (hab, l1 - haa) if abs(l1 - haa) >= abs(l1 - hbb) else (l1 - hbb, hab)
    n = math.hypot(vx, vy)
    if n == 0:
        vx, vy, n = 1.0, 0.0, 1.0
    vx, vy = vx / n, vy / n
    t = -(vx * ra + vy * rb) / l1
    return (t * vx, t * vy)


def _edge(H, r, e):
    """the minimiser of q along c = t e, t of either sign"""
    haa, hab, hbb = H
    h = haa * e[0] * e[0] + 2 * hab * e[0] * e[1] + hbb * e[1] * e[1]
    if not h > 0:
        return (0.0, 0.0)
    t = -(r[0] * e[0] + r[1] * e[1]) / h
    return (t * e[0], t * e[1])


def same_fit(H, r, free):
    if free[0] * free[1] >= 0:
        return free
    return min((_edge(H, r, (1.0, 0.0)), _edge(H, r, (0.0, 1.0))), key=lambda c: qval(H, r, c))


def family_fit(H, r, free):
    ca, cb = free
    if (ca == 0 and cb == 0) or (ca != 0 and 0.0 <= cb / ca <= 1.0):
        return free
    return min((_edge(H, r, (1.0, 0.0)), _edge(H, r, (1.0, 1.0))), key=lambda c: qval(H, r, c))


def fit_span(H, r):
    """H = (a^T G a, a^T G b, b^T G b), r = (x.a, x.b) -> dict(free, same, family: (c_a, c_b); cond)"""
    f = free_fit(H, r)
    return dict(free=f, same=same_fit(H, r, f), family=family_fit(H, r, f), cond=cond(H))


# ---- per-state rules (contract "Rule for the decision, per state s") ----
def ca_count(fits):
    """(batches with c_a < 0 opposite in sign to c_b among the usable ones, batches indeterminate by cond)"""
    n = sum(1 for f in fits if f["cond"] <= COND_MAX and f["free"][0] < 0 and f["free"][1] > 0)
    return n, sum(1 for f in fits if f["cond"] > COND_MAX)


def state_rules(alpha, alpha_se, n_opp, free_same_mean, free_same_se, J_same_mean):
    resolved = abs(alpha) > KSE * alpha_se
    b = bool(resolved and alpha < 0 and n_opp >= NCA_MIN and free_same_mean < -KSE * free_same_se)
    delta = DELTA_REL * abs(J_same_mean)
    lo = free_same_mean - KSE * free_same_se
    a1 = bool(lo > -delta)
    a2 = bool(lo > -max(FLOOR_ALT, delta))
    sens = a1 != a2
    out = dict(alpha_resolved=bool(resolved), delta=delta, a_primary=a1, a_floor=a2, floor_sensitive=sens,
               a=bool(a1 and not sens), b=bool(b and not sens))
    out["verdict"] = ("indeterminate (floor-sensitive)" if sens else
                      "+".join([n for n in ("a", "b") if out[n]]) or "indeterminate")
    return out


def loss_outcome(states):
    """states: list of dicts with keys alpha, alpha_resolved, a, b (one loss)"""
    res = [s for s in states if s["alpha_resolved"]]
    if any(s["b"] for s in states):
        return "(b) at >= 1 state"
    if res and all(s["a"] for s in res):
        return "(a) at every resolved state"
    return "indeterminate"


def task_decision(states):
    res = [s for s in states if s["alpha_resolved"]]
    if any(s["b"] for s in states) and not any(s["a"] and s["alpha"] < 0 for s in res):
        return "b"
    if res and all(s["a"] for s in res):
        return "a"
    return "indeterminate"


def part3_wanted(ce_states, mse_states):
    """(b) at >= 1 CE or MSE state, or (a) at every resolved MSE state (at least one resolved)"""
    res = [s for s in mse_states if s["alpha_resolved"]]
    return any(s["b"] for s in ce_states + mse_states) or bool(res and all(s["a"] for s in res))
