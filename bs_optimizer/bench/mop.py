#!/usr/bin/env python
"""mop.py -- A1 operator readout (contract bs_optimizer/active/inbox/2026-12-14_A1.md rev 2, md5
d6f66d6b3c855a67262750e2ee13a0d4).  Does a closer Gauss-Newton operator than SOAP's buy one-step decrease, and at what cost?
One step at saved SOAP states, one common gradient estimate g^_b = P_range(m_b), operator classes built from the state and set O
(never from batch b), one scale and cap rule for every class, real loss on fresh sequences F.  CE, 1 seed, preliminary.
No reference or best step is built; nothing is claimed about more than one step or the final loss (THEORY §8).

Modes:  run OUT  (the contract's sizes; refuses any other)  |  smoke OUT  (1 state, 1 scored + 2 calibration batches, 64 F, k <= 4)
env: YDEV (required; cuda for run), YLOSS=ce, YSEED=5.
Stop lines: 'STATE MD5 MISMATCH' (exit 1), 'OVERLAP' (exit 3), 'INVESTIGATE' / 'NONFINITE' (exit 8).
Pass: 'MOP DONE' (the wrapper prints 'MOP OK' / 'MOP SMOKE OK').

Reused code (copied where the source module cannot be imported without its own run's env; test_mop.py compares each copy with the
installed source): lin_proj / _sylv / make_project and forms, seq_losses (bench/d1_scale.py, = a1late.py's projector);
ssq_safe / the per-chunk norm combine (bench/a1s1b_red.py rho_of); e12 two-term SE (bench/d4_onestep.py e12_crossed);
SOAP's projection and step arithmetic (bench/diag.py soap_rot, bench/stepgap.py soap_back; s5c_readout.py candidates, arm S).
"""
import hashlib
import json
import math
import os
import sys
import time

HERE = os.path.dirname(os.path.realpath(__file__))
BENCH = HERE if os.path.exists(os.path.join(HERE, "yardstick_seq.py")) else os.path.expanduser(
    "~/Pushforward_hardness/bs_optimizer/bench")
sys.path.insert(0, BENCH)
if "YDEV" not in os.environ:
    sys.exit("mop.py: YDEV must be set (SWARM_SETUP §2c)")

import torch  # noqa: E402

torch.backends.cuda.matmul.allow_tf32 = False      # KG2: every set draw (the module's own held-out too) and every measurement
torch.backends.cudnn.allow_tf32 = False
from torch.func import jvp  # noqa: E402
import yardstick_seq as ys  # noqa: E402
import series  # noqa: E402
import rootR  # noqa: E402
import stepgap as sg  # noqa: E402
import bso  # noqa: E402
from diag import soap_rot  # noqa: E402

DEV, F64 = ys.DEV, torch.float64
if os.environ["YDEV"] != DEV:
    sys.exit("mop.py: YDEV=%s but the device picked is %s" % (os.environ["YDEV"], DEV))
EPS64 = torch.finfo(F64).eps

# ------------------------------------------------------------------------------------------------ contract constants
CONTRACT_MD5 = "d6f66d6b3c855a67262750e2ee13a0d4"
STATE_DIR = "hn_logs/bso_S5C/s5c_ce_s5/states"
STATE_PINS = {150: "5cdec3c8e22cdb2cd93a933d38d86dd5", 300: "ce8098602bb46a914919a7dd4d81d90f",
              500: "e5fc3049803e01c81a104c6176cd5674", 550: "2458422d398713503f5bdca2caeb74a1"}
SOAP_MD5 = "d90c23e2042f506e7f6919e286a5982f"
LR, K_RUN = 0.025, 600
B1, B2, EPS = 0.9, 0.95, 1e-8
SEED_B, SEED_CAL, SEED_F, SEED_A, SEED_CAPSET, SEED_O = 41000, 41008, 31002, 31021, 31001, 31047
SEED_SV = 4247                        # the sampled-output generator of set O (oh1.py's 4242 + seed): one generator, printed
NDRAW = 1024                          # A and the cap set are the first rows of the 1024-row draws of their seeds (the bench's sets)
FULL = dict(states=[150, 300, 500, 550], nb=8, ncal=8, nf=2048, na=256, ncap=32, no=32, ks=(4, 16, 64), pool_k=K_RUN)
SMOKE_CFG = dict(states=[150], nb=1, ncal=2, nf=64, na=64, ncap=32, no=32, ks=(4,), pool_k=8)
NROUNDS = 6                           # make_project rounds [truncation]
RCAP = 0.999                          # the owner's labelled guard on the cap estimate
DAMP = 1e-4                           # record arms only; no comparison and no outcome reads them
GRID_J = list(range(-6, 7))
SE_RATIO_MAX = 0.32                   # §8(c)1 at p = 0.1 [design constant]
FAMILY_ALPHA, NCLASS = 0.10, 6
REBUILD_TOL = 1e-3
CG_PHI_REL = 1e-8
SOAP_COSTS = (4.462, 4.136)           # both readings of SOAP's step (§5.11b), F
SOURCE_LABEL = ("CE, 1 seed, 4 states, one draw of O and of the calibration batches (their spread is not in the SE; no floor is "
                "added), one-step, preliminary")
CAPSET_LABEL = "cap-set (estimate; may have left R)"
RECORD_ARMS = ["diag_damped", "kron_damped"]
T0 = time.time()


def log(*a):
    print("[%7.1fs]" % (time.time() - T0), *a, flush=True)


def md5f(path):
    h = hashlib.md5()
    with open(path, "rb") as fh:
        for ch in iter(lambda: fh.read(1 << 20), b""):
            h.update(ch)
    return h.hexdigest()


class Stop(Exception):
    def __init__(self, marker, why, rc):
        Exception.__init__(self, "%s: %s" % (marker, why))
        self.rc = rc


def investigate(msg):
    raise Stop("INVESTIGATE", msg, 8)


def nonfinite(msg):
    raise Stop("NONFINITE", msg + " (a step known only by the cap estimate is 'left R or unclassified', never 'inside R')", 8)


def finite_tree(t):
    return all(bool(torch.isfinite(v).all()) for v in t.values())


# ------------------------------------------------------------------------------------------------ vector helpers (dicts)
def dot(a, b):
    return sum(float((a[k] * b[k]).sum()) for k in a)


def norm(a):
    return math.sqrt(dot(a, a))


def axpy(th, u, s):
    """theta - s u"""
    return {k: th[k] - s * u[k] for k in th}


def rot(v, Q):
    return soap_rot(v, Q)


def back(v, Q):
    return sg.soap_back(v, Q)


# ------------------------------------------------------------------------------------------------ exact-null projector
# copied from bench/d1_scale.py L199-258 (a1late.py L323-395; ESTIMATORS E9), full projector (scale_term = True)
def lin_proj(a):
    a = {k: v.clone() for k, v in a.items()}
    for k in a:
        s = k.split(".")[-1]
        if k in ("emb", "pos") or s in ("q", "k", "v", "w1"):
            a[k] -= a[k].mean(1, keepdim=True)
        if s in ("o", "w2"):
            a[k] -= a[k].mean(0, keepdim=True)
        if s == "c2" or k == "hb":
            a[k] -= a[k].mean()
        if k == "head":
            a[k] -= a[k].mean(0, keepdim=True)
            a[k] -= a[k].mean(1, keepdim=True)
    return a


def _sylv(Am, Bm):
    a, Ua = torch.linalg.eigh(Am)
    b, Ub = torch.linalg.eigh(Bm)
    S = b[:, None] + a[None, :]
    tol = torch.finfo(F64).eps * (Am.shape[0] ** 2) * float(S.abs().max())
    inv = torch.where(S.abs() > tol, 1.0 / S, torch.zeros_like(S))
    return lambda C: Ub @ ((Ub.T @ C @ Ua) * inv) @ Ua.T


def make_project(th):
    S = [k for k in th if k in ("emb", "pos") or k.split(".")[-1] in ("o", "w2", "c2")]
    s_den = sum(float((th[k] ** 2).sum()) for k in S)
    sol = {}
    for b in range(ys.NB):
        q, k_, v, o = (th["b%d.%s" % (b, s)] for s in "qkvo")
        sol[b] = (_sylv(q @ q.T, k_ @ k_.T), _sylv(v @ v.T, o.T @ o))

    def nl_null(a):
        z = {k: torch.zeros_like(w) for k, w in a.items()}
        c = sum(float((a[k] * th[k]).sum()) for k in S) / s_den
        for k in S:
            z[k] += c * th[k]
        for b in range(ys.NB):
            q, k_, v, o = (th["b%d.%s" % (b, s)] for s in "qkvo")
            rq, rk, rv, ro = (a["b%d.%s" % (b, s)] for s in "qkvo")
            M = sol[b][0](rq @ q.T - k_ @ rk.T)
            z["b%d.q" % b] += M @ q
            z["b%d.k" % b] += -M.T @ k_
            M2 = sol[b][1](rv @ v.T - o.T @ ro)
            z["b%d.v" % b] += M2 @ v
            z["b%d.o" % b] += -o @ M2
        return z

    def project(a, rounds=NROUNDS):
        r = lin_proj(a)
        for _ in range(rounds):
            r = {k: r[k] - w for k, w in nl_null(r).items()}
            r = lin_proj(r)
        return r
    return project


# ------------------------------------------------------------------------------------------------ forms and per-sequence losses
# copied from bench/d1_scale.py L262-294 (flop counter removed)
def forms(p, x, y, dirs, pairs, gdirs, ch=128):
    """per-sequence (float64, CPU): b_i(u, v) = sum_t dz_u^T H_l dz_v / T and g_i . u = sum_t (softmax - onehot) . dz_u / T"""
    out = {("b",) + pr: [] for pr in pairs}
    out.update({("g", u): [] for u in gdirs})
    need = sorted(set([a for pr in pairs for a in pr] + list(gdirs)))
    for i in range(0, x.shape[0], ch):
        xc, yc = x[i:i + ch], y[i:i + ch]
        f = lambda q: ys.fwd(q, xc)  # noqa: E731
        dz = {}
        for nm in need:
            z, dz[nm] = jvp(f, (p,), ({k_: dirs[nm][k_] for k_ in p},))
        pr_ = torch.softmax(z, -1)
        H = lambda t: pr_ * t - pr_ * (pr_ * t).sum(-1, keepdim=True)  # noqa: E731
        for a, b in pairs:
            out[("b", a, b)].append((dz[a] * H(dz[b])).sum((-1, -2)).to(F64).cpu() / ys.T)
        if gdirs:
            gz = pr_ - torch.nn.functional.one_hot(yc, ys.O).to(pr_.dtype)
            for u in gdirs:
                out[("g", u)].append((gz * dz[u]).sum((-1, -2)).to(F64).cpu() / ys.T)
    return {k: torch.cat(v) for k, v in out.items()}


def seq_losses(p, x, y):
    out = []
    with torch.no_grad():
        for i in range(0, x.shape[0], 128):
            z, yc = ys.fwd(p, x[i:i + 128]), y[i:i + 128]
            out.append(torch.nn.functional.cross_entropy(z.reshape(-1, ys.O), yc.reshape(-1), reduction="none")
                       .reshape(-1, ys.T).mean(1).to(F64))
    return torch.cat(out).cpu()


# ------------------------------------------------------------------------------------------------ the cap (root test)
def rho_hat(th, u, x):
    """rho^_32 (and rho^_24 from the prefix) of the output Taylor series along the step direction -u/|u| on the cap set x,
    rescaled to units of u [truncation: finite K, batch-only; a labelled estimate of the edge of R].  Norms per order as
    a1s1b_red.rho_of (ssq_safe per chunk, chunk norms combined without forming a square that overflows)."""
    nu = norm(u)
    if nu == 0.0:
        return float("inf"), float("inf")
    d = {k: -v / nu for k, v in u.items()}
    chunks = []
    with torch.no_grad():
        for i in range(0, x.shape[0], 256):
            zs, _ = series.taylor(th, d, x[i:i + 256], 32)
            chunks.append(torch.stack([rootR.ssq_safe(z) for z in zs]))
    nk = torch.stack([rootR.ssq_safe(c) for c in torch.stack(chunks).T])
    r32, r24 = rootR.radius_from_norms(nk), rootR.radius_from_norms(nk[:25])
    return r32 / nu, r24 / nu


def cap_of(th, u, x, ctx):
    r32, r24 = rho_hat(th, u, x)
    if math.isnan(r32) or r32 <= 0:
        investigate("%s: rho^_32 = %r (unclassified, never \"inside R\")" % (ctx, r32))
    return (float("inf") if math.isinf(r32) else RCAP * r32), r32, r24


# ------------------------------------------------------------------------------------------------ operator classes
def seq_grads(th, x, gen):
    """V_s = sqrt(T) x the sequence's sampled-output gradient (per-position cotangent p - e_y, y from the model's softmax,
    divided by T), float64; E[V_s V_s^T] = G_s = mean_t J^T H J (Lemma 2.10).  Returns {name: (n, *shape)}."""
    with torch.no_grad():
        z = torch.cat([ys.fwd(th, x[i:i + 128]) for i in range(0, x.shape[0], 128)])
    sv = bso.sampled_vector(z, gen)
    names = list(th.keys())
    out = {k: [] for k in names}
    for s in range(x.shape[0]):
        q = {k: v.detach().clone().requires_grad_(True) for k, v in th.items()}
        g = torch.autograd.grad((ys.fwd(q, x[s:s + 1]) * sv[s:s + 1]).sum() / ys.T, [q[k] for k in names])
        for k, gk in zip(names, g):
            out[k].append(math.sqrt(ys.T) * gk)
    return {k: torch.stack(v) for k, v in out.items()}


def build_diag(V):
    """diag G^_O, the zeroed-entry mask (bench numerical-rank rule, stepgap.py L222, float64 eps) and the counts"""
    D = {k: (v ** 2).mean(0) for k, v in V.items()}
    keep = {k: D[k] > max(D[k].shape) * EPS64 * float(D[k].max()) for k in D}
    zeroed = {k: int((~keep[k]).sum()) for k in D}
    return D, keep, zeroed


def build_kron(V):
    """per 2-D tensor: A = mean V V^T, B = mean V^T V, their eigendecompositions, tr A and ranks"""
    out = {}
    for k, v in V.items():
        if v.dim() != 3:
            continue
        A = (v @ v.transpose(1, 2)).mean(0)
        B = (v.transpose(1, 2) @ v).mean(0)
        a, Ua = torch.linalg.eigh(A)
        b, Ub = torch.linalg.eigh(B)
        ka = a > A.shape[0] * EPS64 * float(a.max())
        kb = b > B.shape[0] * EPS64 * float(b.max())
        out[k] = dict(a=a, Ua=Ua, ka=ka, b=b, Ub=Ub, kb=kb, trA=float(torch.diagonal(A).sum()), rankA=int(ka.sum()),
                      rankB=int(kb.sum()), shape=(A.shape[0], B.shape[0]))
    return out


def apply_diag(g, D, keep):
    return {k: torch.where(keep[k], g[k] / torch.where(keep[k], D[k], torch.ones_like(D[k])), torch.zeros_like(g[k])) for k in g}


def apply_diag_damped(g, D):
    return {k: g[k] / (D[k] + DAMP * D[k].mean()) for k in g}


def apply_kron(g, kf, D, keep):
    """u_mu = tr(A) A^+ g B^+ (the pseudo-inverse of A (x) B / tr A); other tensors: the diagonal class on the same G"""
    u = apply_diag(g, D, keep)
    for k, f in kf.items():
        ia = torch.where(f["ka"], 1.0 / torch.where(f["ka"], f["a"], torch.ones_like(f["a"])), torch.zeros_like(f["a"]))
        ib = torch.where(f["kb"], 1.0 / torch.where(f["kb"], f["b"], torch.ones_like(f["b"])), torch.zeros_like(f["b"]))
        M = f["Ua"].T @ g[k] @ f["Ub"]
        u[k] = f["trA"] * (f["Ua"] @ (ia[:, None] * M * ib[None, :]) @ f["Ub"].T)
    return u


def apply_kron_damped(g, kf, D):
    u = apply_diag_damped(g, D)
    for k, f in kf.items():
        ia = 1.0 / (f["a"] + DAMP * f["a"].mean())
        ib = 1.0 / (f["b"] + DAMP * f["b"].mean())
        M = f["Ua"].T @ g[k] @ f["Ub"]
        u[k] = f["trA"] * (f["Ua"] @ (ia[:, None] * M * ib[None, :]) @ f["Ub"].T)
    return u


def cg(gop, b, ks):
    """CG on G u = b from 0, no damping, no preconditioner; snapshots of one run.  Returns ({k: (u, recursive relres)},
    stop iteration at q^T G q <= 0 or None, true relres of the last iterate)"""
    ks = sorted(ks)
    u = {k: torch.zeros_like(v) for k, v in b.items()}
    r = {k: v.clone() for k, v in b.items()}
    q = {k: v.clone() for k, v in b.items()}
    rr = dot(r, r)
    r0, rel, stop_at, out = rr, 1.0, None, {}
    for it in range(1, ks[-1] + 1):
        Gq = gop(q)
        qGq = dot(q, Gq)
        if not math.isfinite(qGq):
            nonfinite("CG iteration %d: q^T G q = %r" % (it, qGq))
        if qGq <= 0:
            stop_at = it
            break
        al = rr / qGq
        u = {k: u[k] + al * q[k] for k in u}
        r = {k: r[k] - al * Gq[k] for k in r}
        rn = dot(r, r)
        rel = math.sqrt(rn / r0)
        if it in ks:
            out[it] = ({k: v.clone() for k, v in u.items()}, rel)
        q = {k: r[k] + (rn / rr) * q[k] for k in q}
        rr = rn
        if rn == 0.0:
            break
    for k_ in ks:
        out.setdefault(k_, ({k: v.clone() for k, v in u.items()}, rel))
    Gu = gop(out[ks[-1]][0])
    true = norm({k: b[k] - Gu[k] for k in b}) / math.sqrt(r0)
    return out, stop_at, true


def cg_unsolved(snaps, stop_at):
    """{k: True} where the residual at k exceeds that at a smaller k (0 included: 1) or CG stopped at q^T G q <= 0 by k"""
    out, seen = {}, [1.0]
    for k_ in sorted(snaps):
        rel = snaps[k_][1]
        out[k_] = bool(rel > min(seen) or (stop_at is not None and stop_at <= k_))
        seen.append(rel)
    return out


def soap_memory(st, Q, gb):
    """g_rot = Q^T g_b Q; SOAP's first moment after reading batch b, bias-corrected, in parameter space (m_b); the reading"""
    t = {n: st[n]["step"] + 1 for n in gb}
    gp = {n: rot(gb[n], Q[n]) for n in gb}
    ea1 = {n: B1 * st[n]["exp_avg"] + (1 - B1) * gp[n] for n in gb}
    m = {n: back(ea1[n], Q[n]) / (1 - B1 ** t[n]) for n in gb}
    return m, ea1, gp


def soap_operator(st, Q, ghat):
    """[stand-in: predictable SOAP operator, not the executed step] v^ and Q as saved after call k (v^ excludes reading b)"""
    return {n: back(rot(ghat[n], Q[n]) / ((st[n]["exp_avg_sq"] / (1 - B2 ** st[n]["step"])).sqrt() + EPS), Q[n]) for n in ghat}


def soap_executed(st, Q, ea1, gp, lr):
    """SOAP's own step for one batch (v including it), as the direction u of theta - u (s5c_readout.py candidates, arm S)"""
    out = {}
    for n in gp:
        t = st[n]["step"] + 1
        den = (B2 * st[n]["exp_avg_sq"] + (1 - B2) * gp[n] ** 2).sqrt() + EPS
        ss = lr * (1 - B2 ** t) ** .5 / (1 - B1 ** t)
        out[n] = ss * back(ea1[n] / den, Q[n])
    return out


def soap_published_step(sopt, names, g32, lr):
    """the published soap.py step on a copy of the saved state (float32, as saved), parameters at zero so that the parameter
    after the step is the step itself; returns the direction u of theta - u.  GG (not saved; it only feeds the basis update
    after the parameter step) is zero."""
    from soap import SOAP
    ps = [torch.zeros_like(g32[n]).requires_grad_(False) for n in names]
    opt = SOAP(ps, lr=lr, betas=(B1, B2), weight_decay=0.0, precondition_frequency=10)
    for n, p in zip(names, ps):
        s = sopt[n]
        Q = [q.to(DEV).clone() if len(q) else [] for q in s["Q"]]
        GG = [torch.zeros(q.shape[0], q.shape[0], device=DEV, dtype=q.dtype) if len(q) else [] for q in Q]
        opt.state[p] = dict(step=int(s["step"]), exp_avg=s["exp_avg"].to(DEV).clone(),
                            exp_avg_sq=s["exp_avg_sq"].to(DEV).clone(), Q=Q, GG=GG, precondition_frequency=10,
                            shampoo_beta=B2)
        p.grad = g32[n].clone()
    opt.step()
    return {n: -p.detach().to(F64) for n, p in zip(names, ps)}


# ------------------------------------------------------------------------------------------------ the scale rule
def _pick(s0, grid, v, caps):
    """(index of the first maximum, is every calibration step cap-set there)"""
    best = max(range(len(grid)), key=lambda i: (v[i], -i))
    return best, all(grid[best] >= c for c in caps)


def _refine(grid, v, i):
    a, b, c = v[i - 1], v[i], v[i + 1]
    den = a - 2 * b + c
    if not den < 0:
        return grid[i]
    off = max(-1.0, min(1.0, 0.5 * (a - c) / den))
    return math.exp(math.log(grid[i]) + off * math.log(2.0))


def scale_rule(num, den, caps, dl):
    """num[j] = g_A . u_j, den[j] = u_j^T G_A u_j, caps[j] = 0.999 rho^_32(u_j) on the cap set, dl(j, s) = mean decrease on A of
    theta - s u_j.  s_P, status, the jackknife SE over the calibration batches (on the same grid) and the grid record."""
    n = len(num)
    mnum, mden = sum(num) / n, sum(den) / n
    res = {"s0": None, "s_P": 0.0, "status": "backward", "se": 0.0, "jack": [], "grid": [], "value": []}
    if not all(math.isfinite(x) for x in (mnum, mden)):
        nonfinite("calibration forms: g.u %r, u^T G u %r" % (mnum, mden))
    if mnum > 0 and not mden > 0:
        investigate("calibration: g_A.u = %r > 0 with u^T G_A u = %r" % (mnum, mden))
    s0 = mnum / mden if mden > 0 else 0.0
    res["s0"] = s0
    grid, V = [], []
    if s0 > 0:
        def column(s):
            return [dl(j, min(s, caps[j])) for j in range(n)]

        def mean(cols):
            return [sum(c) / len(c) for c in cols]
        grid = [s0 * 2.0 ** j for j in GRID_J]
        V = [column(s) for s in grid]
        best, plateau = _pick(s0, grid, mean(V), caps)
        if best == 0:
            ext = [s0 * 2.0 ** j for j in range(GRID_J[0] - 6, GRID_J[0])]
            grid, V = ext + grid, [column(s) for s in ext] + V
        elif best == len(grid) - 1 and not plateau:
            ext = [s0 * 2.0 ** j for j in range(GRID_J[-1] + 1, GRID_J[-1] + 7)]
            grid, V = grid + ext, V + [column(s) for s in ext]
        v = mean(V)
        best, plateau = _pick(s0, grid, v, caps)
        if best == 0 or (best == len(grid) - 1 and not plateau):
            res["s_P"], res["status"] = grid[best], "grid end"
        elif plateau:
            res["s_P"], res["status"] = grid[best], "plateau"
        else:
            res["s_P"], res["status"] = _refine(grid, v, best), "interior"
        res["grid"], res["value"] = grid, v
        res["value_grid_best"] = v[best]                  # records only: the parabola in log s need not raise the value
        res["value_at_s_P"] = sum(column(res["s_P"])) / n
    if n > 1:
        jack = []
        for o in range(n):
            keep = [j for j in range(n) if j != o]
            a, b = sum(num[j] for j in keep), sum(den[j] for j in keep)
            if not (a > 0 and b > 0):
                jack.append(0.0)
                continue
            if not grid:                                  # full sample backward, a replicate forward: its own grid
                g2 = [a / b * 2.0 ** j for j in GRID_J]
                V2 = [[dl(j, min(s, caps[j])) for j in range(n)] for s in g2]
            else:
                g2, V2 = grid, V
            vv = [sum(col[j] for j in keep) / len(keep) for col in V2]
            best, plateau = _pick(a / b, g2, vv, [caps[j] for j in keep])
            jack.append(g2[best] if (best in (0, len(g2) - 1) or plateau) else _refine(g2, vv, best))
        mj = sum(jack) / n
        res["jack"], res["se"] = jack, math.sqrt((n - 1) / n * sum((x - mj) ** 2 for x in jack))
    else:
        res["se"] = float("nan")
    return res


def band(s_P, se, cap):
    """(a', m, c', b) applied scales for one (state, batch)"""
    b = min(s_P, cap)
    if not math.isfinite(se):
        return b, b, b, b
    a = min(max(s_P - 2 * se, 0.0), cap)
    c = min(s_P + 2 * se, cap)
    return a, 0.5 * (a + c), c, b


def band_points(la, lm, lc):
    """the five §8(c) quantities per (b, s)"""
    return {"a": la, "m": lm, "c": lc, "T_R": 2 * lm - la, "T_L": 2 * lm - lc}


def lo_hi(pts):
    """pts[name] = (B, F) tensors; the point attaining lo (over a, c) and hi (over a, m, c, T_R, T_L) on the (b, s) mean"""
    lo = min(("a", "c"), key=lambda n: float(pts[n].mean()))
    hi = max(("a", "m", "c", "T_R", "T_L"), key=lambda n: float(pts[n].mean()))
    return lo, hi


# ------------------------------------------------------------------------------------------------ statistics and outcomes
def e12(z):
    """two-term SE, §8(b) (d4_onestep.e12_crossed): z (B, F)"""
    z = z.to(F64).cpu()
    B, Fn = z.shape
    mu = float(z.mean())
    if B < 2:
        return {"mean": mu, "se": float("nan")}
    vb, vs = float(z.mean(1).var(unbiased=True)), float(z.mean(0).var(unbiased=True))
    return {"mean": mu, "se": math.sqrt(vb / B + vs / Fn)}


def t_quantile(alpha_two_sided, df):
    """t with P(|T_df| > t) = alpha (Simpson integration of the density, bisection)"""
    c = math.exp(math.lgamma((df + 1) / 2) - math.lgamma(df / 2)) / math.sqrt(df * math.pi)

    def tail(t, n=2000):
        h = t / n
        f = lambda x: c * (1 + x * x / df) ** (-(df + 1) / 2)  # noqa: E731
        s = f(0.0) + f(t) + 4 * sum(f((2 * i - 1) * h) for i in range(1, n // 2 + 1)) \
            + 2 * sum(f(2 * i * h) for i in range(1, n // 2))
        return 1 - 2 * s * h / 3
    lo, hi = 0.0, 100.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if tail(mid) > alpha_two_sided else (lo, mid)
    return 0.5 * (lo + hi)


def above_below(z_above, z_below, t):
    a, b = e12(z_above), e12(z_below)
    if math.isfinite(a["se"]) and a["mean"] > t * a["se"]:
        v = "above"
    elif math.isfinite(b["se"]) and b["mean"] < -t * b["se"]:
        v = "below"
    else:
        v = "unresolved"
    return v, {"above_mean": a["mean"], "above_se": a["se"], "below_mean": b["mean"], "below_se": b["se"]}


def resolved_pos(d):
    e = e12(d)
    return bool(math.isfinite(e["se"]) and e["mean"] > 0 and e["mean"] >= 2 * e["se"])


def resolved_nonpos(d):
    e = e12(d)
    return bool(math.isfinite(e["se"]) and e["mean"] <= 0 and -e["mean"] >= 2 * e["se"])


def compare(soap, cls, flags, cP, t, soap_costs=SOAP_COSTS, cR=0.0):
    """soap, cls = {"dec", "lo", "hi"} (B, F) state-averaged; flags = reasons that make a band comparison unresolved.
    cR is added to both costs (all-in: the root test; cap-free record: 0)."""
    s_pos, p_pos, p_neg = resolved_pos(soap["dec"]), resolved_pos(cls["dec"]), resolved_nonpos(cls["dec"])
    r = {"soap_resolved_positive": s_pos, "class_resolved_positive": p_pos, "class_resolved_nonpositive": p_neg,
         "unresolved_reasons": list(flags)}
    step, st = above_below(cls["lo"] - soap["hi"], cls["hi"] - soap["lo"], t)
    flops, fl = [], []
    for cs in soap_costs:
        CS, CP = cs + cR, cP + cR
        v, rec = above_below(CS * cls["lo"] - CP * soap["hi"], CS * cls["hi"] - CP * soap["lo"], t)
        flops.append(v)
        fl.append(dict(rec, C_soap=CS, C_class=CP, verdict=v))
    flop = flops[0] if len(set(flops)) == 1 else "unresolved"
    if not (s_pos and p_pos):
        flop = "unresolved"
    if flags:
        step, flop = "unresolved", "unresolved"
    elif p_neg:
        step, flop = "below", "below"
    if not s_pos:
        step, flop = "not read", "not read"
    r.update(per_step=step, per_flop=flop, step_rec=st, flop_rec=fl)
    return r


def outcome(soap_pos, verdicts, unsolved):
    """verdicts[class] = compare(...); unsolved = CG classes labelled 'solve not converged' (not counted in (C))"""
    if not soap_pos:
        return "D", []
    a = [n for n, v in verdicts.items() if n != "identity" and v["per_flop"] == "above"]
    if a:
        return "A", a
    b = [n for n, v in verdicts.items() if n != "identity" and v["per_step"] == "above"]
    if b:
        return "B", b
    counted = [n for n in verdicts if n not in unsolved]
    if counted and all(verdicts[n]["per_step"] == "below" for n in counted):
        return "C", counted
    return "D", []


def costs():
    """c_P (F) per class and c_R = series_flops(32) on the 32 cap sequences (FL1; §5.11b)"""
    D, T = ys.D, ys.T
    att = ys.NB * 4 * T * D / bso.F_TOK
    cR = (1 + 2 * 32) * (1 - att) + (32 + 1) * (32 + 2) / 2 * att
    shapes = [v.shape for v in ys.init(ys.SEED).values() if v.dim() == 2]
    R = sum(bso.rot_flops(s) for s in shapes)                           # bso.rot_flops = one rotation, 2mn(m+n) (§5.11b)
    c = {"soap": SOAP_COSTS[0], "identity": 3.0, "diag": 6.0, "kron": 6.0 + 2 * R / bso.F_FWD}
    c.update({"cg%d" % k: 3.0 + 1.0 + 4.0 * k for k in (4, 16, 64)})
    return c, cR, R / bso.F_FWD


# ------------------------------------------------------------------------------------------------ sets
def draw(n, seed):
    return ys.draw(n, torch.Generator(device=DEV).manual_seed(seed))


def seq_hashes(x):
    xn = x.detach().to("cpu", torch.int64).numpy()
    return set(hashlib.md5(r.tobytes()).hexdigest() for r in xn)


def draw_sets(cfg):
    S = {"b": [draw(ys.B, SEED_B + j) for j in range(cfg["nb"])],
         "cal": [draw(ys.B, SEED_CAL + j) for j in range(cfg["ncal"])]}
    S["F"] = draw(cfg["nf"], SEED_F)
    xa, ya = draw(NDRAW, SEED_A)
    S["A"] = (xa[:cfg["na"]], ya[:cfg["na"]])
    xc, yc = draw(NDRAW, SEED_CAPSET)
    S["cap"] = (xc[:cfg["ncap"]], yc[:cfg["ncap"]])
    S["O"] = draw(cfg["no"], SEED_O)
    H = {"scored": set().union(*[seq_hashes(x) for x, _ in S["b"]]),
         "calibration": set().union(*[seq_hashes(x) for x, _ in S["cal"]]),
         "F": seq_hashes(S["F"][0]), "A": seq_hashes(S["A"][0]), "cap": seq_hashes(S["cap"][0]), "O": seq_hashes(S["O"][0])}
    H["train"], H["held"] = set(), set()
    for on in (True, False):                                    # the pool depends on the TF32 flag (KG2): both streams
        with bso.tf32_set(on):
            H["train"] |= seq_hashes(bso.make_pool(cfg["pool_k"])[0])
            H["held"] |= seq_hashes(ys.draw(ys.HO, torch.Generator(device=DEV).manual_seed(77 + ys.SEED))[0])
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.backends.cudnn.allow_tf32 = False
    names = list(H)
    shared = {"%s_%s" % (a, b): len(H[a] & H[b]) for i, a in enumerate(names) for b in names[i + 1:]
              if not {a, b} == {"train", "held"}}
    log("SETS: scored %d x %d (seeds %d..), calibration %d x %d (seeds %d..), F %d (seed %d), A %d (first of %d, seed %d), cap "
        "%d (first of %d, seed %d), O %d (seed %d), training pool K=%d and held-out (both TF32 streams); shared-sequence counts "
        "%s" % (cfg["nb"], ys.B, SEED_B, cfg["ncal"], ys.B, SEED_CAL, cfg["nf"], SEED_F, cfg["na"], NDRAW, SEED_A, cfg["ncap"],
                NDRAW, SEED_CAPSET, cfg["no"], SEED_O, cfg["pool_k"], shared))
    if any(shared.values()):
        raise Stop("OVERLAP", str({k: v for k, v in shared.items() if v}), 3)
    return S, shared


# ------------------------------------------------------------------------------------------------ states
def load_state(k):
    fn = os.path.join(os.environ["SCRATCH"], STATE_DIR, "state_k%d.pt" % k)
    md = md5f(fn)
    if md != STATE_PINS[k]:
        raise Stop("STATE MD5 MISMATCH", "k=%d: %s is %s, contract %s" % (k, fn, md, STATE_PINS[k]), 1)
    S = torch.load(fn, map_location=DEV)
    if (S["k"], S["seed"], S["lr"], S["K"], S["smoke"]) != (k, ys.SEED, LR, K_RUN, False):
        investigate("state k=%d metadata %s" % (k, [S[x] for x in ("k", "seed", "lr", "K", "smoke")]))
    log("STATE k=%d md5 %s match (contract pin)" % (k, md))
    return S


def state_ops(S):
    names = S["names"]
    th32 = {n: S["theta"][n].to(DEV) for n in names}
    th = {n: th32[n].to(F64) for n in names}
    st = {n: dict(step=int(S["sopt"][n]["step"]), exp_avg=S["sopt"][n]["exp_avg"].to(DEV).to(F64),
                  exp_avg_sq=S["sopt"][n]["exp_avg_sq"].to(DEV).to(F64)) for n in names}
    Q = {n: [q.to(DEV).to(F64) if len(q) else [] for q in S["sopt"][n]["Q"]] for n in names}
    return names, th32, th, st, Q


def rebuild_check(k, S, batch):
    """SOAP's own step for one batch by this code's arithmetic against the published soap.py step, both from the float32
    gradient of that batch (TF32 off), lr = LR (1 - k/K) (the lr of the step taken from state k)"""
    names, th32, th, st, Q = state_ops(S)
    x, y = batch
    g32 = sg.grad_on(th32, x, y)
    lr = LR * (1 - k / K_RUN)
    pub = soap_published_step(S["sopt"], names, g32, lr)
    g64 = {n: g32[n].to(F64) for n in names}
    _, ea1, gp = soap_memory(st, Q, g64)
    mine = soap_executed(st, Q, ea1, gp, lr)
    rel = norm({n: mine[n] - pub[n] for n in names}) / norm(pub)
    worst = max(names, key=lambda n: float((mine[n] - pub[n]).norm() / pub[n].norm().clamp_min(1e-300)))
    wr = float((mine[worst] - pub[worst]).norm() / pub[worst].norm().clamp_min(1e-300))
    log("REBUILD k=%d: relative difference %.6g (all tensors); largest single tensor %s %.3g; lr %.8g (state step %d)"
        % (k, rel, worst, wr, lr, st[names[0]]["step"]))
    if not (math.isfinite(rel) and rel <= REBUILD_TOL):
        investigate("k=%d SOAP rebuild relative difference %r > %g" % (k, rel, REBUILD_TOL))
    return rel


# ------------------------------------------------------------------------------------------------ one state
def read_state(k, S, sets, cfg, out):
    names, th32, th, st, Q = state_ops(S)
    ks = cfg["ks"]
    cg_arms = ["cg%d" % x for x in ks]
    arms = ["soap", "identity", "diag", "kron"] + cg_arms + RECORD_ARMS
    xF, yF = sets["F"]
    xA, yA = sets["A"]
    xc = sets["cap"][0]
    xO = sets["O"][0]
    project = make_project(th)
    # ---- set O: the class operators (state and O only)
    t = time.time()
    gen = torch.Generator(device=DEV).manual_seed(SEED_SV)
    V = seq_grads(th, xO, gen)
    D, keep, zeroed = build_diag(V)
    t1 = time.time()
    kf = build_kron(V)
    t2 = time.time()
    log("k=%d set O: per-sequence sampled gradients %.1f s (generator seed %d); Kronecker factorisations %.2f s wall; diagonal "
        "entries zeroed %s; Kronecker ranks (A/size, B/size) %s" % (
            k, t1 - t, SEED_SV, t2 - t1, {n: v for n, v in zeroed.items() if v} or "none",
            {n: "%d/%d %d/%d" % (f["rankA"], f["shape"][0], f["rankB"], f["shape"][1]) for n, f in kf.items()}))
    gop = lambda v: sg.Gv(th, xO, v)  # noqa: E731

    def directions(batch, tag):
        gb = sg.grad_on(th, *batch)
        m, ea1, gp = soap_memory(st, Q, gb)
        ghat = project(m)
        if not finite_tree(ghat):
            nonfinite("%s: common gradient estimate" % tag)
        rec = {"proj_rel": norm({n: ghat[n] - m[n] for n in names}) / norm(m)}
        u = {"soap": soap_operator(st, Q, ghat), "identity": ghat, "diag": apply_diag(ghat, D, keep),
             "kron": apply_kron(ghat, kf, D, keep), "diag_damped": apply_diag_damped(ghat, D),
             "kron_damped": apply_kron_damped(ghat, kf, D)}
        snaps, stop_at, true = cg(gop, ghat, ks)
        flags = cg_unsolved(snaps, stop_at)
        for x in ks:
            u["cg%d" % x] = snaps[x][0]
        rec["cg"] = {"relres": {x: snaps[x][1] for x in ks}, "stop_at": stop_at, "true_relres_last": true, "unsolved": flags}
        log("%s: ||g^ - m||/||m|| %.4g ; CG recursive relres %s ; true relres at k=%d %.4g ; stop at q^T G q <= 0: %s ; "
            "solve not converged at k: %s" % (tag, rec["proj_rel"], {x: "%.4g" % snaps[x][1] for x in ks}, ks[-1], true,
                                               stop_at or "none", [x for x in ks if flags[x]] or "none"))
        for a in arms:
            if not finite_tree(u[a]):
                nonfinite("%s: direction of %s" % (tag, a))
        return ghat, u, ea1, gp, rec

    cal, scored = [], []
    for j, b in enumerate(sets["cal"]):
        cal.append(directions(b, "k=%d calibration batch %d" % (k, j)))
    for j, b in enumerate(sets["b"]):
        scored.append(directions(b, "k=%d scored batch %d" % (k, j)))
    log("k=%d directions: ||g^ - m||/||m|| max %.3g; CG recursive relres max %s, true relres at k=%d max %.3g, stops %d" % (
        k, max(r[4]["proj_rel"] for r in cal + scored),
        {x: "%.3g" % max(r[4]["cg"]["relres"][x] for r in cal + scored) for x in ks}, ks[-1],
        max(r[4]["cg"]["true_relres_last"] for r in cal + scored), sum(r[4]["cg"]["stop_at"] is not None for r in cal + scored)))
    # ---- CG: Phi_1 on G_O at each iterate's line optimum (scored batches)
    phi_viol, phi_rec = 0, []
    for j, (ghat, u, _, _, _) in enumerate(scored):
        phis, terms = [], {}
        for x in ks:
            a = "cg%d" % x
            gu, uGu = dot(ghat, u[a]), dot(u[a], gop(u[a]))
            if not uGu > 0:
                investigate("k=%d batch %d %s: u^T G_O u = %r" % (k, j, a, uGu))
            phis.append(-gu * gu / (2 * uGu))
            terms[x] = {"g_u": gu, "uGu_O": uGu, "phi1_line": phis[-1]}
        log("k=%d scored %d: Phi_1 on G_O at the line optimum (g.u, u^T G_O u, Phi_1): %s" % (
            k, j, {x: "(%.5g, %.5g, %.5g)" % (v["g_u"], v["uGu_O"], v["phi1_line"]) for x, v in terms.items()}))
        phi_viol += int(any(q > p + CG_PHI_REL * abs(p) for p, q in zip(phis, phis[1:])))
        phi_rec.append(terms)
    # ---- losses, caches
    L0A = seq_losses(th, xA, yA)
    L0F = seq_losses(th, xF, yF)
    res, pers, dirs_out = {}, {}, {}
    for a in arms:
        t = time.time()
        uc = [r[1][a] for r in cal]
        caps, rh = [], []
        for j, u in enumerate(uc):
            c, r32, r24 = cap_of(th, u, xc, "k=%d %s calibration %d" % (k, a, j))
            caps.append(c)
            rh.append((r32, r24))
        ubar = {n: sum(u[n] for u in uc) / len(uc) for n in names}
        dd = {"u%d" % j: u for j, u in enumerate(uc)}
        dd["ubar"] = ubar
        fm = forms(th, xA, yA, dd, [(x, x) for x in dd], ["u%d" % j for j in range(len(uc))])
        num = [float(fm[("g", "u%d" % j)].mean()) for j in range(len(uc))]
        den = [float(fm[("b", "u%d" % j, "u%d" % j)].mean()) for j in range(len(uc))]
        cache = {}

        def dl(j, s, uc=uc, cache=cache):
            if (j, s) not in cache:
                v = float((L0A - seq_losses(axpy(th, uc[j], s), xA, yA)).mean())
                if not math.isfinite(v):
                    nonfinite("k=%d %s calibration %d step %.6g on A" % (k, a, j, s))
                cache[(j, s)] = v
            return cache[(j, s)]
        sc = scale_rule(num, den, caps, dl)
        s_P, se = sc["s_P"], sc["se"]
        ratio = (se / s_P) if s_P > 0 else (0.0 if se == 0 else float("inf"))
        mden, mbar = sum(den) / len(den), float(fm[("b", "ubar", "ubar")].mean())
        mnum = sum(num) / len(num)
        sc.update(se_over_s=ratio, caps=caps, rho=rh, num=num, den=den, cal_capset=sum(c < s_P for c in caps),
                  delta_star={"value": (mnum * mnum / (2 * mden)) if mden > 0 else None, "numerator": mnum,
                              "denominator_mean_step": mbar, "denominator_between_batch": mden - mbar,
                              "label": "[batch estimate; ratio]" + (" not Proposition 5.10's value: the iterate is not a linear "
                                                                    "operator on g^" if a.startswith("cg") else "")})
        record_only = a in RECORD_ARMS
        nb, nf = len(scored), xF.shape[0]
        dec = torch.empty(nb, nf, dtype=F64)
        pts = None if record_only else {n: torch.empty(nb, nf, dtype=F64) for n in ("a", "m", "c", "T_R", "T_L")}
        capset, viol, applied, rhos = 0, 0, [], []
        for j, r in enumerate(scored):
            u = r[1][a]
            cap, r32, r24 = cap_of(th, u, xc, "k=%d %s scored %d" % (k, a, j))
            rhos.append((r32, r24))
            ap, m_, cp, b_ = band(s_P, se, cap)
            capset += int(cap < s_P)
            cacheF = {0.0: torch.zeros(nf, dtype=F64)}

            def lf(s, u=u, cacheF=cacheF):
                if s not in cacheF:
                    v = L0F - seq_losses(axpy(th, u, s), xF, yF)
                    if not bool(torch.isfinite(v).all()):
                        nonfinite("k=%d %s scored %d step %.6g on F" % (k, a, j, s))
                    cacheF[s] = v
                return cacheF[s]
            dec[j] = lf(b_)
            applied.append({"a": ap, "m": m_, "c": cp, "b": b_, "cap": cap})
            if not record_only:
                q = band_points(lf(ap), lf(m_), lf(cp))
                for n in pts:
                    pts[n][j] = q[n]
                viol += int(float(q["m"].mean()) < min(float(q["a"].mean()), float(q["c"].mean())))
        r_ = {"scale": sc, "applied": applied, "rho_scored": rhos, "scored_capset": capset, "dec_mean": float(dec.mean()),
              "dec_se": e12(dec)["se"], "shape_viol": viol, "seconds": time.time() - t}
        if not record_only:
            lo, hi = lo_hi(pts)
            r_.update(lo_point=lo, hi_point=hi, lo_mean=float(pts[lo].mean()), hi_mean=float(pts[hi].mean()))
            pers[a] = {"dec": dec, "lo": pts[lo].clone(), "hi": pts[hi].clone(), "points": pts}
        else:
            pers[a] = {"dec": dec}
        ds = sc["delta_star"]
        log("k=%d %-11s Delta* %s %s: mean(g.u) %.6g, denominator mean-step part %.6g + between-batch part %.6g (record)"
            % (k, a, ds["value"], ds["label"], ds["numerator"], ds["denominator_mean_step"], ds["denominator_between_batch"]))
        if a.startswith("cg"):
            x = int(a[2:])
            r_["unsolved_solves"] = sum(int(r[4]["cg"]["unsolved"][x]) for r in cal + scored)
            r_["solve_label"] = "solve not converged" if r_["unsolved_solves"] else "solve residuals monotone"
        res[a] = r_
        dirs_out[a] = {"cal": [{n: v.float().cpu() for n, v in r[1][a].items()} for r in cal],
                       "scored": [{n: v.float().cpu() for n, v in r[1][a].items()} for r in scored]}
        log("k=%d %-11s calibration mean dL_A on the grid best %s, at s_P %s (record)"
            % (k, a, sc.get("value_grid_best"), sc.get("value_at_s_P")))
        log("k=%d %-11s s0 %.5g s_P %.5g (%s; SE_s/s_P %.3g) | dL_F %.6g (SE %.3g)%s | cap-set scored %d/%d [%s], calibration "
            "%d/%d | Delta* %s%s%s [%.0f s]" % (
                k, a, sc["s0"], s_P, sc["status"], ratio, r_["dec_mean"], r_["dec_se"],
                "" if record_only else " lo(%s) %.6g hi(%s) %.6g" % (r_["lo_point"], r_["lo_mean"], r_["hi_point"], r_["hi_mean"]),
                capset, nb, CAPSET_LABEL, sc["cal_capset"], len(uc), sc["delta_star"]["value"],
                " | %s (%d solves)" % (r_["solve_label"], r_["unsolved_solves"]) if a.startswith("cg") else "",
                " | record only (damped)" if record_only else "", r_["seconds"]))
    # ---- record: SOAP as executed (s = 1), each scored batch's own step
    ex = torch.empty(len(scored), xF.shape[0], dtype=F64)
    lr = LR * (1 - k / K_RUN)
    for j, (_, _, ea1, gp, _) in enumerate(scored):
        ex[j] = L0F - seq_losses(axpy(th, soap_executed(st, Q, ea1, gp, lr), 1.0), xF, yF)
    if not bool(torch.isfinite(ex).all()):
        nonfinite("k=%d SOAP as executed" % k)
    e = e12(ex)
    log("k=%d RECORD SOAP as executed (s = 1, v including the batch; uncapped, outside the comparisons): dL_F %.6g (SE %.3g)"
        % (k, e["mean"], e["se"]))
    pf = os.path.join(out, "perseq_k%d.pt" % k)
    torch.save({"L0F": L0F, "arms": pers, "soap_executed": ex}, pf)
    pdir = os.path.join(out, "directions_k%d.pt" % k)
    torch.save(dirs_out, pdir)
    log("k=%d saved %s md5 %s ; %s md5 %s" % (k, pf, md5f(pf), pdir, md5f(pdir)))
    info = {"arms": res, "phi_viol": phi_viol, "cg_phi_terms_O": phi_rec, "zeroed": zeroed,
            "kron_ranks": {n: (f["rankA"], f["rankB"], f["shape"]) for n, f in kf.items()},
            "batches": {"calibration": [r[4] for r in cal], "scored": [r[4] for r in scored]},
            "soap_executed": e}
    return info, pers, [a for a in arms if a not in RECORD_ARMS]


# ------------------------------------------------------------------------------------------------ the run
def run(mode, out):
    cfg = SMOKE_CFG if mode == "smoke" else FULL
    if ys.LOSS != "ce":
        sys.exit("mop.py: CE only")
    if (ys.SEED, ys.T, ys.V, ys.D, ys.NB, ys.B) != (5, 32, 256, 48, 2, 32):
        sys.exit("mop.py: the states need seed 5 and the bench model")
    if mode == "run" and DEV != "cuda":
        sys.exit("mop.py: run mode needs the GPU")
    if os.path.exists(out) and os.listdir(out):
        sys.exit("mop.py: %s exists and is not empty; never overwritten" % out)
    os.makedirs(out, exist_ok=True)
    sys.path.insert(0, os.path.join(os.environ["SCRATCH"], "swin_long24/code/optimizer/bench/third_party/soap"))
    import soap
    if md5f(soap.__file__) != SOAP_MD5:
        investigate("soap.py md5 %s is not %s" % (md5f(soap.__file__), SOAP_MD5))
    log("mop.py md5 %s ; mode %s ; device %s ; torch %s ; TF32 %s ; cfg %s" % (
        md5f(os.path.realpath(__file__)), mode, DEV, torch.__version__, torch.backends.cuda.matmul.allow_tf32, cfg))
    for m in (ys, series, rootR, sg, bso, sys.modules["diag"], soap):
        log("import md5 %s  %s" % (md5f(m.__file__), os.path.realpath(m.__file__)))
    log("LABEL: %s%s" % (SOURCE_LABEL, " [SMOKE: cut sizes, no value is read]" if mode == "smoke" else ""))
    c_P, c_R, RF = costs()
    log("COSTS (F, matrix products): c_R = series_flops(32) on 32 cap sequences = %.2f added to every arm; c_P %s; SOAP's second "
        "reading %.3f; R/F %.4f" % (c_R, {a: round(v, 3) for a, v in c_P.items()}, SOAP_COSTS[1], RF))
    states = {k: load_state(k) for k in cfg["states"]}
    sets, shared = draw_sets(cfg)
    rebuild = {k: rebuild_check(k, states[k], sets["b"][0]) for k in cfg["states"]}
    R = {"script": "mop.py", "self_md5": md5f(os.path.realpath(__file__)), "contract_md5": CONTRACT_MD5, "mode": mode,
         "cfg": cfg, "label": SOURCE_LABEL, "shared": shared, "rebuild": rebuild, "c_P": c_P, "c_R": c_R, "states": {}}
    allp, tested = {}, None
    for k in cfg["states"]:
        R["states"][str(k)], allp[k], tested = read_state(k, states[k], sets, cfg, out)
        with open(os.path.join(out, "results.json"), "w") as fh:
            json.dump(R, fh, indent=1, default=str)
    summarise(R, allp, tested, cfg, c_P, c_R)
    with open(os.path.join(out, "results.json"), "w") as fh:
        json.dump(R, fh, indent=1, default=str)
    log("results %s md5 %s" % (os.path.join(out, "results.json"), md5f(os.path.join(out, "results.json"))))
    print("MOP_SOAP_REBUILD_MAX: %.6g" % max(rebuild.values()), flush=True)
    print("MOP_CG_PHI_VIOL: %d" % R["phi_viol"], flush=True)
    print("MOP_NPASS_PERFLOP: %d" % R["npass_perflop"], flush=True)
    print("MOP_SHAPE_VIOL: %d" % R["shape_viol"], flush=True)
    print("MOP DONE", flush=True)


def summarise(R, allp, tested, cfg, c_P, c_R):
    sk = cfg["states"]
    classes = [a for a in tested if a != "soap"]
    nb = cfg["nb"]
    t = t_quantile(FAMILY_ALPHA / NCLASS, max(nb - 1, 1))
    log("TEST: t = %.4f (two-sided Student-t, level %.2f/%d, %d dof) [convention §8(e)]; two-term SE §8(b)"
        % (t, FAMILY_ALPHA, NCLASS, max(nb - 1, 1)))
    avg = {a: {q: sum(allp[k][a][q] for k in sk) / len(sk) for q in ("dec", "lo", "hi")} for a in tested}

    def flags_of(a):
        f = []
        for n in (a, "soap"):
            for k in sk:
                s = R["states"][str(k)]["arms"][n]
                if not s["scale"]["se_over_s"] <= SE_RATIO_MAX:
                    f.append("SE_s/s_P > %.2f (%s, k=%d)" % (SE_RATIO_MAX, n, k))
                if s["shape_viol"]:
                    f.append("shape hypothesis contradicted (%s, k=%d, %d rays)" % (n, k, s["shape_viol"]))
        return f
    soap_pos = resolved_pos(avg["soap"]["dec"])
    es = e12(avg["soap"]["dec"])
    log("SOAP arm: state-mean dL_F %.6g (SE %.3g) -> %s" % (es["mean"], es["se"],
                                                           "resolved positive" if soap_pos else "NOT resolved positive: (D)"))
    verdicts, capfree, unsolved = {}, {}, []
    for a in classes:
        fl = flags_of(a)
        v = compare(avg["soap"], avg[a], fl, c_P[a], t, cR=c_R)
        v0 = compare(avg["soap"], avg[a], fl, c_P[a], t, cR=0.0)
        verdicts[a], capfree[a] = v, v0
        e = e12(avg[a]["dec"])
        uns = a.startswith("cg") and any(R["states"][str(k)]["arms"][a]["unsolved_solves"] for k in sk)
        if uns:
            unsolved.append(a)
        per_state = {}
        for k in sk:
            p = {"soap": allp[k]["soap"], a: allp[k][a]}
            sv = compare(p["soap"], p[a], [], c_P[a], t, cR=c_R)
            per_state[str(k)] = {"per_step": sv["per_step"], "per_flop": sv["per_flop"],
                                 "lo_minus_soap_hi": sv["step_rec"]["above_mean"],
                                 "hi_minus_soap_lo": sv["step_rec"]["below_mean"],
                                 "cap_set_scored": R["states"][str(k)]["arms"][a]["scored_capset"],
                                 "cap_set_scored_soap": R["states"][str(k)]["arms"]["soap"]["scored_capset"]}
        v["per_state_record"] = per_state
        signs = sorted(set(x["per_step"] for x in per_state.values()))
        ratios = ""
        if soap_pos and v["class_resolved_positive"]:
            r = e["mean"] / es["mean"]
            v["ratio_per_step"], v["ratio_per_flop"] = r, r * (SOAP_COSTS[0] + c_R) / (c_P[a] + c_R)
            v["c_star"] = [(c + c_R) * r for c in SOAP_COSTS]
            ratios = " | ratio per step %.4g, per flop %.4g ; c* = %.4g / %.4g F, c* - c_R = %.4g / %.4g F" % (
                r, v["ratio_per_flop"], v["c_star"][0], v["c_star"][1], v["c_star"][0] - c_R, v["c_star"][1] - c_R)
        print("CLASS %-6s dL_F %.6g (SE %.3g)%s | per step %s | per flop (all-in, C %.2f) %s | cap-free record [stand-in: cost "
              "floor c_R = 0, not a candidate] per flop %s%s%s%s" % (
                  a, e["mean"], e["se"], " resolved non-positive" if v["class_resolved_nonpositive"] else "", v["per_step"],
                  c_P[a] + c_R, v["per_flop"], v0["per_flop"], ratios, " | solve not converged" if uns else "",
                  " | " + "; ".join(v["unresolved_reasons"]) if v["unresolved_reasons"] else ""), flush=True)
        print("  per state (record), per step: %s ; cap-set scored batches (class, SOAP): %s%s" % (
            {k: x["per_step"] for k, x in per_state.items()},
            {k: (x["cap_set_scored"], x["cap_set_scored_soap"]) for k, x in per_state.items()},
            "" if len(signs) == 1 else " ; sign differs across states"), flush=True)
    letter, which = outcome(soap_pos, verdicts, unsolved)
    R["verdicts"], R["capfree"], R["unsolved"], R["outcome"], R["outcome_classes"] = verdicts, capfree, unsolved, letter, which
    R["t"] = t
    R["phi_viol"] = sum(R["states"][str(k)]["phi_viol"] for k in sk)
    R["npass_perflop"] = sum(v["per_flop"] == "above" for v in verdicts.values())
    R["shape_viol"] = sum(R["states"][str(k)]["arms"][a]["shape_viol"] for k in sk for a in tested)
    print("OUTCOME (%s)%s -- %s%s" % (letter, " classes: %s" % ", ".join(which) if which else "", SOURCE_LABEL,
                                      " [SMOKE: not an outcome]" if R["mode"] == "smoke" else ""), flush=True)


def main():
    a = sys.argv[1:]
    if len(a) != 2 or a[0] not in ("run", "smoke"):
        sys.exit(__doc__)
    try:
        run(a[0], a[1])
    except Stop as e:
        print(str(e), flush=True)
        return e.rc
    return 0


if __name__ == "__main__":
    sys.exit(main())
