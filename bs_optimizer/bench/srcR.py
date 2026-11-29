"""srcR.py -- exact source zeros of the bench transformer (A1 stage 1b; contract
active/inbox/2026-11-28_2430_worker_A1-stage1b-contract-v3.md section 3; theory/H1_removable_sources.md, md5 f2788f61...).

Objects (H1 sections 3-4):
  pole-type sources: tanh units (input z, function cosh z) and softmax denominators sigma (shift m0 fixed at theta);
  LayerNorm sources (LNa0, LNm0, LNa1, LNm1, LNf at each position): h_u = mean(cbar^2) + eps, zeros of the pole-cleared variance.
  tau_hat_u: nearest zero of h_u in the disc bounded by the upstream LayerNorm zeros only (pole-type sources never bound a disc);
  m_hat = max_u 1/|tau_hat_u|; Theorem 3's m (all sources bound discs) is computed for the report.
Computation: complex128 network at theta + tau d (rows carry their own tau); the LN square root is continued from the real axis
(branch rule: arc from |tau| on the real axis, phase steps of every h_u below pi/2); Newton with a CENTRAL difference for
h_u' (as l2bar.py lines 61-62); certified argument-principle counts on circles with the acceptance
|Delta arg f| < pi/2 and |f'/f| * Delta_l < pi/2, f' by a FORWARD difference along the tangent (theory note n2: forward
difference is the one used in the acceptance).  Gradients by condition (S) (BEST_STEP line 131) through one complex backward.
Seeds [truncation: order-K_g Taylor series of each source input; seeds and screen only]; certification is the count.
No program in this file was run by its author (code audit and smoke test are separate).
"""
import math

import numpy as np
import torch

import yardstick_seq as ys
import series

C128, F64 = torch.complex128, torch.float64
DEV = ys.DEV
D, T, NB, H4 = ys.D, ys.T, ys.NB, 4 * ys.D
EPS = 1e-6
KEEP = torch.isfinite(ys.MASK)                         # (T, T): allowed attention entries
LN_NAMES = ["LNa0", "LNm0", "LNa1", "LNm1", "LNf"]
KIND = {0: "tanh", 1: "smx", 2: "LN"}
# pole-type sources upstream of each LayerNorm AT THE SAME POSITION: (kind, block)
UP_POLES = {0: [], 1: [(1, 0)], 2: [(1, 0), (0, 0)], 3: [(1, 0), (0, 0), (1, 1)], 4: [(1, 0), (0, 0), (1, 1), (0, 1)]}
# downstream LayerNorms (same position) of a pole-type source (kind, block)
DOWN_LN = {(1, 0): [1, 2, 3, 4], (0, 0): [2, 3, 4], (1, 1): [3, 4], (0, 1): [4]}
HALF_PI = math.pi / 2


class Set:
    """A data set: tokens X (N, T) and the softmax shifts M0 (list over blocks of (N, T)) at theta."""
    def __init__(self, name, X, th):
        self.name, self.X, self.N = name, X, X.shape[0]
        self.M0 = shifts(th, X)


def shifts(th, X, chunk=256):
    out = [[] for _ in range(NB)]
    with torch.no_grad():
        for i in range(0, X.shape[0], chunk):
            x = X[i:i + chunk]
            h = th["emb"][x] + th["pos"]
            for b in range(NB):
                a = ys.ln(h)
                S = (a @ th["b%d.q" % b].T) @ (a @ th["b%d.k" % b].T).transpose(-1, -2) / math.sqrt(D)
                out[b].append(torch.where(KEEP, S, torch.full_like(S, -float("inf"))).max(-1).values)
                att = torch.softmax(S + ys.MASK, -1)
                h = h + (att @ (a @ th["b%d.v" % b].T)) @ th["b%d.o" % b].T
                m = ys.ln(h)
                h = h + torch.tanh(m @ th["b%d.w1" % b].T + th["b%d.c1" % b]) @ th["b%d.w2" % b].T + th["b%d.c2" % b]
    return [torch.cat(o) for o in out]


# ----------------------------------------------------------------------------------------------- complex forward
def cfwd(th, dd, x, tau, m0, ref=None, extra=False):
    """x (R, T) tokens; tau (R,) complex; m0 list of (R, T) shifts; ref (R, 5, T) continued square roots at a nearby point
    (None: principal branch, valid on the real axis).  Returns v (R,5,T), sq (R,5,T), sig (R,2,T), z (R,2,T,4D); with
    extra also c (R,5,T,D) centred LN inputs and Y (R,T,O)."""
    tc = tau.to(C128)
    t3 = tc[:, None, None]

    def W(name, a):
        return a @ th[name].T.to(C128) + t3 * (a @ dd[name].T.to(C128))

    def bias(name):
        return th[name].to(C128) + t3 * dd[name].to(C128)

    h = (th["emb"][x] + th["pos"]).to(C128) + t3 * (dd["emb"][x] + dd["pos"]).to(C128)
    vs, sqs, sig, zz, cs = [], [], [], [], []

    def lnorm(hh, i):
        c = hh - hh.mean(-1, keepdim=True)
        v = (c * c).mean(-1) + EPS
        sp = torch.sqrt(v)
        if ref is not None:
            r = ref[:, i]
            sp = torch.where((sp - r).abs() <= (sp + r).abs(), sp, -sp)
        vs.append(v)
        sqs.append(sp)
        if extra:
            cs.append(c)
        return c / sp[..., None]

    for b in range(NB):
        a = lnorm(h, 2 * b)
        q, k, vv = W("b%d.q" % b, a), W("b%d.k" % b, a), W("b%d.v" % b, a)
        S = q @ k.transpose(-1, -2) / math.sqrt(D)
        S = torch.where(KEEP, S, torch.zeros_like(S))                       # masked entries never reach exp (no inf/nan)
        e = torch.where(KEEP, torch.exp(S - m0[b][..., None].to(C128)), torch.zeros_like(S))
        s = e.sum(-1)
        sig.append(s)
        h = h + W("b%d.o" % b, (e / s[..., None]) @ vv)
        m = lnorm(h, 2 * b + 1)
        z = W("b%d.w1" % b, m) + bias("b%d.c1" % b)
        zz.append(z)
        h = h + W("b%d.w2" % b, torch.tanh(z)) + bias("b%d.c2" % b)
    f = lnorm(h, 4)
    out = {"v": torch.stack(vs, 1), "sq": torch.stack(sqs, 1), "sig": torch.stack(sig, 1), "z": torch.stack(zz, 1)}
    if extra:
        out["c"] = torch.stack(cs, 1)
        out["Y"] = W("head", f) + bias("hb")
    return out


def fvals(o):
    """the three source functions: cosh z (R,2,T,4D), sigma (R,2,T), h_u (R,5,T)"""
    return torch.cosh(o["z"]), o["sig"], o["v"]


def pick(o, src):
    """per row r, the source function of source src[r] (kind, a, t, j) at that row's point"""
    kind, a, t, j = src["kind"], src["a"], src["t"], src["j"]
    R = kind.shape[0]
    ar = torch.arange(R, device=kind.device)
    f = torch.zeros(R, dtype=C128, device=kind.device)
    for kd in (0, 1, 2):
        mk = kind == kd
        if not bool(mk.any()):
            continue
        if kd == 0:
            f[mk] = torch.cosh(o["z"][ar[mk], a[mk], t[mk], j[mk]])
        elif kd == 1:
            f[mk] = o["sig"][ar[mk], a[mk], t[mk]]
        else:
            f[mk] = o["v"][ar[mk], a[mk], t[mk]]
    return f


def _finite_rows(o):
    ok = None
    for k in ("v", "sq", "sig", "z"):
        g = torch.isfinite(o[k]).flatten(1).all(1)
        ok = g if ok is None else ok & g
    return ok


# ----------------------------------------------------------------------------------------------- branch rule (arc tracking)
@torch.no_grad()
def _arc(th, dd, x, m0, tau, ns, extra):
    r, ph = tau.abs().to(F64), torch.angle(tau)
    ref, vprev = None, None
    good = torch.ones(tau.shape[0], dtype=torch.bool, device=tau.device)
    o = None
    for j in range(ns + 1):
        tj = r * torch.exp(1j * ph * (j / ns))
        o = cfwd(th, dd, x, tj, m0, ref, extra=(extra and j == ns))
        good &= _finite_rows(o)
        if vprev is not None:
            good &= (torch.angle(o["v"] / vprev).abs() < HALF_PI).flatten(1).all(1)
        vprev, ref = o["v"], o["sq"]
    return o, good


@torch.no_grad()
def track(th, dd, S, n, tau, nsteps=16, extra=False, maxsteps=2048, chunk=1024):
    """continue every LN square root from the real point |tau| along the arc to tau (contract section 3.3).
    Returns (outputs at tau, ok).  Rows whose phase steps fail are recomputed with twice the steps, up to maxsteps."""
    R = n.shape[0]
    final, ok = None, torch.zeros(R, dtype=torch.bool, device=n.device)
    for i0 in range(0, R, chunk):
        cur = torch.arange(i0, min(R, i0 + chunk), device=n.device)
        ns = nsteps
        while cur.numel() and ns <= maxsteps:
            o, good = _arc(th, dd, S.X[n[cur]], [M[n[cur]] for M in S.M0], tau[cur], ns, extra)
            if final is None:
                final = {k: torch.zeros((R,) + v.shape[1:], dtype=v.dtype, device=v.device) for k, v in o.items()}
            g = cur[good]
            for k in final:
                final[k][g] = o[k][good]
            ok[g] = True
            cur = cur[~good]
            ns *= 2
    return final, ok


# ----------------------------------------------------------------------------------------------- Newton on the network
@torch.no_grad()
def newton(th, dd, S, src, tau0, f0abs, known=None, iters=40, restarts=2, chunk=1024):
    """Newton for the zero of each row's source function (contract section 3.2): central difference
    delta = 1e-7 max(1, |tau|); stop at |Delta tau| < 1e-13 max(1,|tau|) and |f| <= 1e-12 |f(0)|; at most `iters` iterations;
    sign continuity between iterates, re-tracking when a phase step reaches pi/2; final branch rule (fresh arc tracking)
    with up to `restarts` restarts.  known: (R, Kn) complex roots to deflate (nan = none).
    Returns tau, ok, fp (derivative of the undeflated f at tau), resid (|f(tau)| / |f(0)|)."""
    R = tau0.shape[0]
    out_tau = tau0.clone()
    out_ok = torch.zeros(R, dtype=torch.bool, device=tau0.device)
    out_fp = torch.zeros(R, dtype=C128, device=tau0.device)
    out_res = torch.full((R,), float("inf"), dtype=F64, device=tau0.device)
    for i0 in range(0, R, chunk):
        sl = slice(i0, min(R, i0 + chunk))
        sub = {k: v[sl] for k, v in src.items()}
        kn = None if known is None else known[sl]
        tau, ok, fp, res = _newton_chunk(th, dd, S, sub, tau0[sl].clone(), f0abs[sl], kn, iters, restarts)
        out_tau[sl], out_ok[sl], out_fp[sl], out_res[sl] = tau, ok, fp, res
    return out_tau, out_ok, out_fp, out_res


def _deflate(f, tt, kn):
    if kn is None:
        return f
    for c in range(kn.shape[1]):
        kr = kn[:, c]
        use = ~torch.isnan(kr.real)
        f = torch.where(use, f / torch.where(use, tt - kr, torch.ones_like(tt)), f)
    return f


def _newton_chunk(th, dd, S, src, tau, f0abs, kn, iters, restarts):
    n = src["n"]
    x, m0 = S.X[n], [M[n] for M in S.M0]
    R = tau.shape[0]
    fp_last = torch.zeros(R, dtype=C128, device=tau.device)
    conv = torch.zeros(R, dtype=torch.bool, device=tau.device)
    alive = torch.ones(R, dtype=torch.bool, device=tau.device)
    for rs in range(restarts + 1):
        o, okt = track(th, dd, S, n, tau)
        alive &= okt
        ref = o["sq"]
        conv = torch.zeros_like(conv)
        for it in range(iters):
            oc = cfwd(th, dd, x, tau, m0, ref)
            f = pick(oc, src)
            dl = 1e-7 * torch.clamp(tau.abs(), min=1.0)
            fpl = pick(cfwd(th, dd, x, tau + dl, m0, oc["sq"]), src)
            fmi = pick(cfwd(th, dd, x, tau - dl, m0, oc["sq"]), src)
            fp = (fpl - fmi) / (2 * dl)
            fd, fpd = _deflate(f, tau, kn), None
            if kn is not None:
                fdl, fdm = _deflate(fpl, tau + dl, kn), _deflate(fmi, tau - dl, kn)
                fpd = (fdl - fdm) / (2 * dl)
            else:
                fpd = fp
            step = fd / fpd
            fin = torch.isfinite(step) & alive
            alive &= torch.isfinite(f)
            done = conv | ~alive
            step = torch.where(fin & ~done, step, torch.zeros_like(step))
            fp_last = torch.where(done, fp_last, fp)
            newly = (step.abs() < 1e-13 * torch.clamp(tau.abs(), min=1.0)) & (f.abs() <= 1e-12 * f0abs) & alive
            conv |= newly
            tau_new = tau - step
            o2 = cfwd(th, dd, x, tau_new, m0, oc["sq"])
            jump = (torch.angle(o2["v"] / oc["v"]).abs() >= HALF_PI).flatten(1).any(1) & ~conv & alive
            ref = o2["sq"].clone()
            if bool(jump.any()):
                o3, ok3 = track(th, dd, S, n[jump], tau_new[jump])
                ref[jump] = o3["sq"]
                alive[jump] &= ok3
            tau = tau_new
            if bool((conv | ~alive).all()):
                break
        # branch rule at the converged point: fresh continuation from the real axis (to just inside the zero, then one step)
        o, okt = track_to_zero(th, dd, S, n, tau)
        f_fresh = pick(o, src)
        good = conv & alive & okt & (f_fresh.abs() <= 1e-10 * f0abs)
        if bool((good | ~alive).all()) or rs == restarts:
            res = (f_fresh.abs() / f0abs).to(F64)
            return tau, good, fp_last, res
        # rows whose sign set changed: the next pass restarts Newton from the fresh continuation at the current tau
    return tau, conv & alive, fp_last, torch.full((R,), float("inf"), dtype=F64, device=tau.device)


@torch.no_grad()
def track_to_zero(th, dd, S, n, tau, extra=False):
    """branch rule at a zero (or pole) of a source: downstream quantities blow up AT the point, so the phase-step and
    finiteness checks are made on the arc to tau (1 - 1e-6), and the last step to tau uses sign continuity only."""
    o1, ok = track(th, dd, S, n, tau * (1 - 1e-6))
    o = cfwd(th, dd, S.X[n], tau, [M[n] for M in S.M0], o1["sq"], extra=extra)
    o["sq_inside"] = o1["sq"]
    return o, ok


# ----------------------------------------------------------------------------------------------- series seeds and screen
@torch.no_grad()
def src_series(th, dd, x, K):
    """Taylor coefficients (orders 0..K) of every source input along dd (series.py's Cauchy-product pass, lines 54-121,
    recording the sources).  Returns v (K+1,R,5,T), sig (K+1,R,2,T), z (K+1,R,2,T,4D)  [truncation: order K]."""
    h = [th["emb"][x] + th["pos"], dd["emb"][x] + dd["pos"]] + [torch.zeros_like(th["pos"].expand(x.shape + (D,)))] * (K - 1)
    h = h[:K + 1]
    vs, sg_, zs = [], [], []
    masked = ~KEEP

    def sln(hh):
        c = [hj - hj.mean(-1, keepdim=True) for hj in hh]
        var = [v.mean(-1, keepdim=True) for v in series.cmul(c, c)]
        var[0] = var[0] + EPS
        vs.append(torch.stack([v[..., 0] for v in var]))
        return series.cmul(c, series.spow(var, -0.5))

    for b in range(NB):
        W = lambda nm: (th["b%d.%s" % (b, nm)], dd["b%d.%s" % (b, nm)])  # noqa: E731
        a = sln(h)
        q, kk, v = series.lin(a, *W("q")), series.lin(a, *W("k")), series.lin(a, *W("v"))
        Sx = [s / math.sqrt(D) for s in series.cmm(q, [t.transpose(-1, -2) for t in kk])]
        S0 = Sx[0] + ys.MASK
        m0 = S0.max(-1, keepdim=True).values                               # the shift at theta (series.ssoftmax line 80)
        Ss = [torch.where(masked, torch.zeros_like(S0), S0 - m0)] + [torch.where(masked, torch.zeros_like(Sj), Sj) for Sj in Sx[1:]]
        e = [torch.where(masked, torch.zeros_like(ej), ej) for ej in series.sexp(Ss)]
        s = [ej.sum(-1, keepdim=True) for ej in e]
        sg_.append(torch.stack([sj[..., 0] for sj in s]))
        att = series.cmul(e, series.spow(s, -1.0))
        h = [hj + mj for hj, mj in zip(h, series.lin(series.cmm(att, v), *W("o")))]
        m = sln(h)
        z = series.lin(m, *W("w1"), *W("c1"))
        zs.append(torch.stack(z))
        h = [hj + oj for hj, oj in zip(h, series.lin(series.stanh(z), *W("w2"), *W("c2")))]
    sln(h)
    return torch.stack(vs, 2), torch.stack(sg_, 2), torch.stack(zs, 2)


def screen(coef, delta):
    """s_lb: the smallest s > 0 with sum_{k>=1} |a_k| s^k = delta, a lower bound on the modulus of any zero
    [exact for the full series; truncation: orders above K dropped; used for candidate selection only]."""
    A = coef[1:].abs()
    K = A.shape[0]
    ks = torch.arange(1, K + 1, dtype=F64, device=A.device).view(-1, *([1] * (A.dim() - 1)))
    lo, hi = torch.full_like(delta, -15.0), torch.full_like(delta, 15.0)

    def g(ls):
        return (A * torch.exp(ks * ls)).sum(0) - delta

    never = g(hi) < 0
    for _ in range(60):
        mid = (lo + hi) / 2
        pos = g(mid) >= 0
        hi, lo = torch.where(pos, mid, hi), torch.where(pos, lo, mid)
    return torch.where(never, torch.full_like(delta, float("inf")), torch.exp(hi))


@torch.no_grad()
def screen_all(th, dd, S, K, chunk=64):
    """s_lb and |f(0)| for every source of the set"""
    sl = {0: [], 1: [], 2: []}
    f0 = {0: [], 1: [], 2: []}
    for i in range(0, S.N, chunk):
        v, sg, z = src_series(th, dd, S.X[i:i + chunk], K)
        sl[2].append(screen(v, v[0]))
        f0[2].append(v[0].abs())
        sl[1].append(screen(sg, sg[0]))
        f0[1].append(sg[0].abs())
        sl[0].append(screen(z, torch.sqrt(z[0] ** 2 + math.pi ** 2 / 4)))
        f0[0].append(torch.cosh(z[0]).abs())
        del v, sg, z
    return {k: torch.cat(sl[k]) for k in sl}, {k: torch.cat(f0[k]) for k in f0}


@torch.no_grad()
def series_seeds(th, dd, S, keys, K, cap, chunk=64):
    """Newton seeds from the roots of each key's order-K polynomial (up to 3 smallest, modulus <= cap)
    [truncation: order K; seeds only].  keys: list of (kind, n, a, t, j)."""
    seeds = []
    by_n = {}
    for i, k in enumerate(keys):
        by_n.setdefault(k[1], []).append(i)
    ns = sorted(by_n)
    for c0 in range(0, len(ns), chunk):
        nn = ns[c0:c0 + chunk]
        v, sg, z = src_series(th, dd, S.X[torch.tensor(nn, device=S.X.device)], K)
        v, sg, z = v.cpu().numpy(), sg.cpu().numpy(), z.cpu().numpy()
        for r, n in enumerate(nn):
            for i in by_n[n]:
                kd, _, a, t, j = keys[i]
                if kd == 2:
                    polys = [v[:, r, a, t].astype(complex)]
                elif kd == 1:
                    polys = [sg[:, r, a, t].astype(complex)]
                else:
                    base = z[:, r, a, t, j].astype(complex)
                    polys = []
                    for c in (1j * math.pi / 2, 3j * math.pi / 2):
                        pc = base.copy()
                        pc[0] -= c
                        polys.append(pc)
                roots = []
                for pc in polys:
                    nz = np.nonzero(np.abs(pc) > 0)[0]
                    if len(nz) == 0 or nz.max() == 0:
                        continue
                    rr = np.roots(pc[:nz.max() + 1][::-1])
                    roots.extend([complex(x_) for x_ in rr if np.isfinite(x_) and abs(x_) > 0 and abs(x_) <= cap])
                roots.sort(key=abs)
                for rt in roots[:3]:
                    seeds.append((i, rt if rt.imag >= 0 else rt.conjugate()))
    return seeds


# ----------------------------------------------------------------------------------------------- resolved zeros
class Zeros:
    """resolved zeros per source key (kind, n, a, t, j); one representative per conjugate pair (Im >= 0)"""
    def __init__(self):
        self.z = {}

    def add(self, key, tau, fp, res):
        if tau.imag < 0:                       # f(conj tau) = conj f(tau): the conjugate zero, with f' conjugated
            tau, fp = tau.conjugate(), fp.conjugate()
        lst = self.z.setdefault(key, [])
        for e in lst:
            if abs(e[0] - tau) <= 1e-9 * max(1.0, abs(tau)):
                return False
        lst.append((tau, fp, res))
        lst.sort(key=lambda e: abs(e[0]))
        return True

    def nearest(self, key):
        lst = self.z.get(key)
        return lst[0] if lst else None

    def keys(self, kind=None):
        return [k for k in self.z if kind is None or k[0] == kind]


def run_newton(th, dd, S, zeros, f0, items, known_from=None):
    """items: list of (key, seed).  Newton on all rows; every converged zero is added.  Returns number added."""
    if not items:
        return 0
    dev = S.X.device
    kind = torch.tensor([k[0] for k, _ in items], device=dev)
    src = {"kind": kind, "n": torch.tensor([k[1] for k, _ in items], device=dev),
           "a": torch.tensor([k[2] for k, _ in items], device=dev), "t": torch.tensor([k[3] for k, _ in items], device=dev),
           "j": torch.tensor([k[4] for k, _ in items], device=dev)}
    tau0 = torch.tensor([complex(s) for _, s in items], dtype=C128, device=dev)
    f0abs = torch.stack([f0[k[0]][k[1], k[2], k[3], k[4]] if k[0] == 0 else f0[k[0]][k[1], k[2], k[3]] for k, _ in items]).to(F64)
    known = None
    if known_from is not None:
        kl = [[e[0] for e in zeros.z.get(k, [])] for k, _ in items]
        kmax = max([len(x_) for x_ in kl] + [0])
        if kmax:
            known = torch.full((len(items), 2 * kmax), complex("nan"), dtype=C128, device=dev)
            for i, x_ in enumerate(kl):
                for c, tz in enumerate(x_):
                    known[i, 2 * c], known[i, 2 * c + 1] = tz, tz.conjugate()
    tau, ok, fp, res = newton(th, dd, S, src, tau0, f0abs, known)
    added = 0
    for i, (k, _) in enumerate(items):
        if bool(ok[i]):
            added += zeros.add(k, complex(tau[i]), complex(fp[i]), float(res[i]))
    return added


# ----------------------------------------------------------------------------------------------- discs and the radius
def ln_moduli(zeros, N, dev):
    tl = torch.full((N, 5, T), float("inf"), dtype=F64, device=dev)
    for k in zeros.keys(2):
        tl[k[1], k[2], k[3]] = abs(zeros.nearest(k)[0])
    return tl


def discs(tl):
    """H1 section 3.1: disc of every LN source from the upstream LN zeros (pole-type sources never bound a disc).
    Returns disc (N,5,T) and eff (N,5,T) = modulus of the zero if inside its disc, else inf."""
    N = tl.shape[0]
    inf = torch.full((N, T), float("inf"), dtype=F64, device=tl.device)
    disc, eff = torch.empty_like(tl), torch.empty_like(tl)
    rh = inf.clone()
    for li in range(5):
        disc[:, li] = rh
        eff[:, li] = torch.where(tl[:, li] < disc[:, li], tl[:, li], inf)
        if li in (0, 2):              # attention reads the LN outputs at positions s <= t (prefix minimum)
            rh = torch.minimum(rh, torch.cummin(torch.minimum(rh, eff[:, li]), dim=1).values)
        elif li in (1, 3):            # MLP at the same position
            rh = torch.minimum(rh, eff[:, li])
    return disc, eff


def theorem3_inv_m(zeros, N, dev, tl):
    """1/m of BEST_STEP Theorem 3 (all sources bound discs): layer-order running minimum, exact for the minimum given that
    every zero below it is resolved (certified count)."""
    pt = torch.full((N, NB, T), float("inf"), dtype=F64, device=dev)
    ps = torch.full((N, NB, T), float("inf"), dtype=F64, device=dev)
    for k in zeros.keys(0):
        pt[k[1], k[2], k[3]] = min(float(pt[k[1], k[2], k[3]]), abs(zeros.nearest(k)[0]))
    for k in zeros.keys(1):
        ps[k[1], k[2], k[3]] = abs(zeros.nearest(k)[0])
    r = float("inf")
    for layer in (("LN", 0), ("smx", 0), ("LN", 1), ("tanh", 0), ("LN", 2), ("smx", 1), ("LN", 3), ("tanh", 1), ("LN", 4)):
        kd, a = layer
        vals = tl[:, a] if kd == "LN" else (ps[:, a] if kd == "smx" else pt[:, a])
        r = min(r, float(vals.min()))
    return r


def radius_info(zeros, N, dev):
    tl = ln_moduli(zeros, N, dev)
    disc, eff = discs(tl)
    U = float(eff.min())
    att = None
    if math.isfinite(U):
        i = int(torch.argmin(eff))
        n, rem = divmod(i, 5 * T)
        li, t = divmod(rem, T)
        att = (2, n, li, t, 0)
    return {"U": U, "m_hat": (1.0 / U if math.isfinite(U) else 0.0), "attaining": att, "disc": disc, "eff": eff,
            "inv_m": theorem3_inv_m(zeros, N, dev, tl)}


# ----------------------------------------------------------------------------------------------- created-zero seeds
@torch.no_grad()
def created_seeds(th, dd, S, poles, npts=32):
    """seeds tau* + 1/w for the LN zeros created next to each pole (H1 section 4) [truncation: first order in delta].
    poles: list of (key, tau*).  Returns list of (LN key, seed)."""
    out = []
    if not poles:
        return out
    dev = S.X.device
    n = torch.tensor([k[1] for k, _ in poles], device=dev)
    ts = torch.tensor([complex(t_) for _, t_ in poles], dtype=C128, device=dev)
    rho = 1e-3 * ts.abs()
    o, ok = track(th, dd, S, n, ts + rho)
    ref = o["sq"]
    x, m0 = S.X[n], [M[n] for M in S.M0]
    P = None
    Q = None
    for k in range(npts):
        dz = rho * torch.exp(torch.tensor(2j * math.pi * k / npts, dtype=C128, device=dev))
        oc = cfwd(th, dd, x, ts + dz, m0, ref, extra=True)
        ref = oc["sq"]
        P = oc["c"] * dz[:, None, None, None] if P is None else P + oc["c"] * dz[:, None, None, None]
        Q = oc["c"] if Q is None else Q + oc["c"]
    P, Q = P / npts, Q / npts
    for i, (key, tstar) in enumerate(poles):
        if not bool(ok[i]):
            continue
        kd, nn, a, t, _ = key
        for li in DOWN_LN[(kd, a)]:
            p, q = P[i, li, t], Q[i, li, t]
            A_, B_, C_ = (p * p).mean(), 2 * (p * q).mean(), (q * q).mean() + EPS
            if abs(complex(A_)) == 0:
                continue
            for w in np.roots([complex(A_), complex(B_), complex(C_)]):
                if w != 0 and np.isfinite(w):
                    s = complex(tstar) + 1 / complex(w)
                    out.append(((2, nn, li, t, 0), s if s.imag >= 0 else s.conjugate()))
    return out


# ----------------------------------------------------------------------------------------------- certified counts
@torch.no_grad()
def _circle(th, dd, x, m0, radius, center, M):
    """one pass around |tau - center| = radius (per row; center 0 for the counts), starting on the real point center+radius
    when center is real (principal branch there) -- otherwise the caller tracks to the start first (see gprime)."""
    R = x.shape[0]
    dev = x.device
    acc = None
    good = torch.ones(R, dtype=torch.bool, device=dev)
    dl = (2 * math.pi * radius.abs() / M).to(F64)
    prev, ref, sq0 = None, None, None
    minabs, argang = None, None
    for j in range(M + 1):
        ang = 2 * math.pi * j / M
        tj = center + radius * complex(math.cos(ang), math.sin(ang))
        o = cfwd(th, dd, x, tj, m0, ref)
        good &= _finite_rows(o)
        f = fvals(o)
        if j < M:
            dt = (tj - center) * 1j * 1e-7                                   # forward difference along the tangent (note n2)
            f2 = fvals(cfwd(th, dd, x, tj + dt, m0, o["sq"]))
            for a_, b_ in zip(f, f2):
                rate = ((b_ - a_) / (dt.view(-1, *([1] * (a_.dim() - 1))) * a_)).abs() * dl.view(-1, *([1] * (a_.dim() - 1)))
                good &= (rate < HALF_PI).flatten(1).all(1)
            ab = [fi.abs() for fi in f]
            if minabs is None:
                minabs = ab
                argang = [torch.zeros_like(a_) for a_ in ab]
            else:
                for c in range(3):
                    better = ab[c] < minabs[c]
                    minabs[c] = torch.where(better, ab[c], minabs[c])
                    argang[c] = torch.where(better, torch.full_like(argang[c], ang), argang[c])
        if prev is not None:
            dph = [torch.angle(a_ / p_) for a_, p_ in zip(f, prev)]
            for c in range(3):
                good &= (dph[c].abs() < HALF_PI).flatten(1).all(1)
            acc = dph if acc is None else [acc[c] + dph[c] for c in range(3)]
        prev, ref = f, o["sq"]
        if j == 0:
            sq0 = o["sq"]
    mono = ((ref - sq0).abs() <= 1e-6 * sq0.abs()).flatten(1).all(1)
    cnt = [torch.round(a_ / (2 * math.pi)).to(torch.int64) for a_ in acc]
    return cnt, good, mono, argang


@torch.no_grad()
def circle_count(th, dd, S, n, radius, M, maxM=4096, chunk=256):
    """argument-principle counts on |tau| = radius[r] for every source of sequence n[r] (contract 3.4, H1 section 4):
    zeros of cosh z (R,2,T,4D) and sigma (R,2,T), winding of h_u (R,5,T); acceptance doubles M up to maxM.
    Returns dict with cnt_t, cnt_s, wind_v, ok, mono, ang (angles of the smallest |f| on the circle), M_used."""
    R = n.shape[0]
    dev = n.device
    out = {"cnt_t": torch.zeros((R, NB, T, H4), dtype=torch.int64, device=dev),
           "cnt_s": torch.zeros((R, NB, T), dtype=torch.int64, device=dev),
           "wind_v": torch.zeros((R, 5, T), dtype=torch.int64, device=dev),
           "ang_t": torch.zeros((R, NB, T, H4), dtype=F64, device=dev), "ang_s": torch.zeros((R, NB, T), dtype=F64, device=dev),
           "ang_v": torch.zeros((R, 5, T), dtype=F64, device=dev),
           "ok": torch.zeros(R, dtype=torch.bool, device=dev), "mono": torch.zeros(R, dtype=torch.bool, device=dev),
           "M_used": torch.zeros(R, dtype=torch.int64, device=dev)}
    for i0 in range(0, R, chunk):
        cur = torch.arange(i0, min(R, i0 + chunk), device=dev)
        m = M
        while cur.numel() and m <= maxM:
            cnt, good, mono, ang = _circle(th, dd, S.X[n[cur]], [Mx[n[cur]] for Mx in S.M0], radius[cur].to(C128), 0.0, m)
            g = cur[good]
            for c, nm in enumerate(("t", "s", "v")):
                key = "cnt_" + nm if nm != "v" else "wind_v"
                out[key][g] = cnt[c][good]
                out["ang_" + nm][g] = ang[c][good]
            out["ok"][g] = True
            out["mono"][g] = mono[good]
            out["M_used"][g] = m
            cur = cur[~good]
            m *= 2
    return out


def nu_counts(cc):
    """zeros of the pole-cleared variance N_u inside the circle: winding of h_u + 2 x (pole-type zeros upstream at t)"""
    pole_t = cc["cnt_t"].sum(-1)                      # (R, NB, T): tanh zeros per block and position
    pole_s = cc["cnt_s"]
    nu = cc["wind_v"].clone()
    for li, ups in UP_POLES.items():
        for kd, b in ups:
            nu[:, li] += 2 * (pole_s[:, b] if kd == 1 else pole_t[:, b])
    return nu


def expected_counts(zeros, n_rows, radius, dev):
    """twice the number of resolved zeros (pairs) inside the circle, per source of each row's sequence"""
    R = n_rows.shape[0]
    et = torch.zeros((R, NB, T, H4), dtype=torch.int64, device=dev)
    es = torch.zeros((R, NB, T), dtype=torch.int64, device=dev)
    ev = torch.zeros((R, 5, T), dtype=torch.int64, device=dev)
    rown = {}
    for r in range(R):
        rown.setdefault(int(n_rows[r]), []).append(r)
    for key, lst in zeros.z.items():
        kd, n, a, t, j = key
        for r in rown.get(n, []):
            c = 2 * sum(1 for e in lst if abs(e[0]) < float(radius[r]))
            if kd == 0:
                et[r, a, t, j] = c
            elif kd == 1:
                es[r, a, t] = c
            else:
                ev[r, a, t] = c
    return et, es, ev


# ----------------------------------------------------------------------------------------------- one evaluation of m_hat
def _top_keys(sl, kinds, thr, cap):
    """keys of the sources with s_lb < thr (or the `cap` smallest if thr is None)"""
    out = []
    for kd in kinds:
        a = sl[kd]
        flat = a.flatten()
        if thr is None:
            k = min(cap, flat.numel())
            idx = torch.topk(-flat, k).indices
        else:
            idx = torch.nonzero(flat < thr).flatten()
            if idx.numel() > cap:
                idx = idx[torch.topk(-flat[idx], cap).indices]
        for i in idx.tolist():
            if kd == 0:
                n, rem = divmod(i, NB * T * H4)
                b, rem = divmod(rem, T * H4)
                t, j = divmod(rem, H4)
                out.append((0, n, b, t, j))
            else:
                L = NB if kd == 1 else 5
                n, rem = divmod(i, L * T)
                a, t = divmod(rem, T)
                if kd == 1 and t == 0:         # softmax row 0: a single exponential, no zero [exact]
                    continue
                out.append((kd, n, a, t, 0))
    return out


def evaluate(th, dd, S, cfg, certify=False, prev=None, kappa=None, log=print):
    """m_hat(d) on set S (contract section 3).  certify: mandatory certified counts (3.4).  prev: list of (key, tau) seeds
    from the previous iterate (tracked mode, section 6).  kappa: include the smoothing set A = {r_hat >= m_hat - 40/kappa}.
    Returns a dict (see the end); 'ok' False means an unresolved candidate below the minimum (the point fails)."""
    KG, ETA, CAP = cfg["KG"], cfg.get("ETA", 0.02), cfg.get("CAP", 20000)
    dev = S.X.device
    ev = {"flags": [], "certified": False, "ok": True}
    if all(float(v.abs().max()) == 0 for v in dd.values()):
        ev.update({"U": float("inf"), "m_hat": 0.0, "inv_m": float("inf"), "attaining": None, "zeros": Zeros(), "f0": None,
                   "ok": True, "certified": True, "note": "zero step: no source has a zero (inputs constant in tau)"})
        return ev
    sl, f0 = screen_all(th, dd, S, KG)
    ev["f0"] = f0
    zeros = Zeros()

    def resolve(keys, cap_mod):
        items = [(k, s) for (i, s) in series_seeds(th, dd, S, keys, KG, cap_mod) for k in [keys[i]]]
        return run_newton(th, dd, S, zeros, f0, items)

    def add_created(limit):
        poles = [(k, zeros.nearest(k)[0]) for k in zeros.keys(0) + zeros.keys(1) if abs(zeros.nearest(k)[0]) < limit]
        done = ev.setdefault("_created", set())
        poles = [p for p in poles if p[0] not in done]
        done.update(p[0] for p in poles)
        return run_newton(th, dd, S, zeros, f0, created_seeds(th, dd, S, poles))

    # round 0: the smallest screens, the previous zeros
    keys0 = _top_keys(sl, (0, 1), None, 64) + _top_keys(sl, (2,), None, 64)
    resolve(keys0, float("inf"))
    if prev:
        run_newton(th, dd, S, zeros, f0, [(k, t_) for k, t_ in prev])
    info = radius_info(zeros, S.N, dev)
    U = info["U"]
    if not math.isfinite(U):
        pmin = min([abs(zeros.nearest(k)[0]) for k in zeros.keys(0) + zeros.keys(1)] + [float("inf")])
        U = 1.2 * pmin if math.isfinite(pmin) else 2.0 * float(sl[2].min())
    add_created(1.15 * U)
    # rounds 1-2: every source whose screen allows a zero near U
    for rnd in range(2):
        info = radius_info(zeros, S.N, dev)
        U = info["U"] if math.isfinite(info["U"]) else U
        thr_ln = (1 + ETA) * U
        if kappa is not None and info["m_hat"] > 40.0 / kappa:
            thr_ln = max(thr_ln, 1.0 / (info["m_hat"] - 40.0 / kappa))
        kp = [k for k in _top_keys(sl, (0, 1), 1.15 * (1 + ETA) * U, CAP) if k not in zeros.z]
        kl = [k for k in _top_keys(sl, (2,), thr_ln, CAP) if k not in zeros.z]
        if len(kp) >= CAP or len(kl) >= CAP:
            ev["flags"].append("candidate cap %d reached in round %d" % (CAP, rnd))
        resolve(kp, 1.5 * U)
        add_created(1.15 * (1 + ETA) * U)
        resolve(kl, 1.5 * U)
        U_new = radius_info(zeros, S.N, dev)["U"]
        if math.isfinite(U_new) and U_new >= U * (1 - ETA):
            U = U_new
            break
        U = U_new if math.isfinite(U_new) else U
    info = radius_info(zeros, S.N, dev)
    ev["n_candidates"] = {KIND[k]: len(zeros.keys(k)) for k in (0, 1, 2)}
    if certify:
        cert = certify_counts(th, dd, S, zeros, f0, cfg, log)
        ev["count"] = cert
        ev["certified"] = cert["certified"]
        info = radius_info(zeros, S.N, dev)
    ev.update({k: info[k] for k in ("U", "m_hat", "inv_m", "attaining")})
    ev["zeros"], ev["disc"], ev["eff"] = zeros, info["disc"], info["eff"]
    if math.isfinite(ev["U"]) and ev["inv_m"] > ev["U"] * (1 + 1e-12):
        ev["flags"].append("E1 violated: 1/m %.12g > 1/m_hat %.12g (a bug)" % (ev["inv_m"], ev["U"]))
        ev["ok"] = False
    ev.pop("_created", None)
    return ev


def certify_counts(th, dd, S, zeros, f0, cfg, log, rounds=3):
    """contract 3.4: on |tau| = (1 -/+ eta) U, every pole-type count equals the resolved zeros (one to one), every N_u count is
    0 inside and equals the resolved LN zeros in the annulus; sources with a disc below (1+eta) U are counted on their own
    sequence at (1 - 1e-3) x the smallest disc of that sequence.  Unresolved zeros found by a count are searched from the
    circle point of smallest |f| with deflation, and the count is repeated (at most `rounds`)."""
    ETA, M = cfg.get("ETA", 0.02), cfg["M"]
    radii = cfg.get("radii")                 # absolute radii (Phase B feasibility certificate at |tau| = 1), else (1 -/+ eta) U
    dev = S.X.device
    rec = {"rounds": [], "certified": False}
    for rnd in range(rounds):
        info = radius_info(zeros, S.N, dev)
        U = info["U"]
        if radii is None and not math.isfinite(U):
            rec["rounds"].append({"note": "no LN zero resolved; nothing to certify against"})
            return rec
        allN = torch.arange(S.N, device=dev)
        bad_items, summary = [], {}
        disc_min = info["disc"].amin(dim=(1, 2))                     # smallest LN disc per sequence
        tags = (("in", (1 - ETA) * U), ("out", (1 + ETA) * U)) if radii is None else tuple(("abs%g" % r_, r_) for r_ in radii)
        for tag, rad in tags:
            rows = allN
            radius = torch.full((S.N,), rad, dtype=F64, device=dev)
            if tag != "in":
                small = disc_min <= rad
                radius = torch.where(small, (1 - 1e-3) * disc_min, radius)
            cc = circle_count(th, dd, S, rows, radius, M)
            nu = nu_counts(cc)
            et, es, evv = expected_counts(zeros, rows, radius, dev)
            okr = cc["ok"]
            mism_t = (cc["cnt_t"] != et) & okr[:, None, None, None]
            mism_s = (cc["cnt_s"] != es) & okr[:, None, None]
            mism_v = (nu != evv) & okr[:, None, None]
            summary[tag] = {"radius": rad, "radius_U_factor": (rad / U if math.isfinite(U) else 0.0), "rows_not_accepted": int((~okr).sum()),
                            "rows_monodromy": int((~cc["mono"]).sum()), "M_max": int(cc["M_used"].max()),
                            "mismatch_tanh": int(mism_t.sum()), "mismatch_smx": int(mism_s.sum()), "mismatch_LN": int(mism_v.sum()),
                            "seq_with_small_disc": int((radius < rad).sum())}
            for kd, mm, angk in ((0, mism_t, "ang_t"), (1, mism_s, "ang_s"), (2, mism_v, "ang_v")):
                for idx in torch.nonzero(mm).tolist():
                    r = idx[0]
                    key = (kd, int(rows[r]), idx[1], idx[2], idx[3] if kd == 0 else 0)
                    ang = float(cc[angk][tuple(idx)])
                    rr = float(radius[r]) * (1 - ETA / 2)
                    bad_items.append((key, complex(rr * math.cos(ang), abs(rr * math.sin(ang)))))
            if int((~okr).sum()) or int((~cc["mono"]).sum()):
                summary[tag]["not_certified"] = True
        rec["rounds"].append({"U": U, "summary": summary, "unresolved": len(bad_items)})
        log("count round %d: U %.8g; %s" % (rnd, U, summary))
        if not bad_items and not any(s.get("not_certified") for s in summary.values()):
            rec["certified"] = True
            rec["U"] = U
            return rec
        if not bad_items:
            return rec
        run_newton(th, dd, S, zeros, f0, bad_items, known_from=True)
    return rec


# ----------------------------------------------------------------------------------------------- gradients (condition (S))
def grad_weighted(th, dd, S, zeros, items):
    """sum_u w_u grad r_hat_u for LN items [(key, w)] (contract 3.5): one backward of Re sum_u c_u h_u(d; tau_u fixed),
    c_u = w_u conj(tau_u) / (|tau_u|^3 h_u'(tau_u)), with the square-root signs fixed from the branch rule."""
    if not items:
        return {k: torch.zeros_like(v) for k, v in dd.items()}
    dev = S.X.device
    keys = [k for k, _ in items]
    n = torch.tensor([k[1] for k in keys], device=dev)
    tau = torch.tensor([zeros.nearest(k)[0] for k in keys], dtype=C128, device=dev)
    fp = torch.tensor([zeros.nearest(k)[1] for k in keys], dtype=C128, device=dev)
    w = torch.tensor([float(w_) for _, w_ in items], dtype=F64, device=dev)
    with torch.no_grad():
        o, ok = track_to_zero(th, dd, S, n, tau)
    src = {"kind": torch.full_like(n, 2), "a": torch.tensor([k[2] for k in keys], device=dev),
           "t": torch.tensor([k[3] for k in keys], device=dev), "j": torch.zeros_like(n)}
    c = w * tau.conj() / (tau.abs() ** 3 * fp)
    dq = {k: v.clone().requires_grad_(True) for k, v in dd.items()}
    x, m0 = S.X[n], [M[n] for M in S.M0]
    hv = pick(cfwd(th, dq, x, tau, m0, o["sq_inside"].detach()), src)   # only layers up to the source enter the backward
    obj = (c * hv).real.sum()
    g = torch.autograd.grad(obj, list(dq.values()), allow_unused=True)
    return {k: (gi if gi is not None else torch.zeros_like(dd[k])).detach() for k, gi in zip(dq.keys(), g)}


def smooth_set(ev, kappa):
    """A = {r_hat >= m_hat - 40/kappa} [truncation: terms below e^-40], weights w_u = exp(kappa (r_u - m_hat)) / sum, and
    m_kappa = m_hat + log(sum) / kappa >= m_hat (contract section 6)"""
    eff = ev["eff"]
    if not math.isfinite(ev["U"]):
        return 0.0, []
    r = torch.where(torch.isfinite(eff), 1.0 / eff, torch.zeros_like(eff))
    mh = float(r.max())
    sel = torch.nonzero(r >= mh - 40.0 / kappa).tolist()
    rv = torch.tensor([float(r[n, li, t]) for n, li, t in sel], dtype=F64)
    e = torch.exp(kappa * (rv - mh))
    Z = float(e.sum())
    items = [((2, n, li, t, 0), float(e[i]) / Z) for i, (n, li, t) in enumerate(sel)]
    return mh + math.log(Z) / kappa, items


def active_set(ev, rel=1e-5):
    if not math.isfinite(ev["U"]):
        return []
    eff = ev["eff"]
    r = torch.where(torch.isfinite(eff), 1.0 / eff, torch.zeros_like(eff))
    mh = float(r.max())
    return [(2, n, li, t, 0) for n, li, t in torch.nonzero(r >= mh * (1 - rel)).tolist()] if mh > 0 else []


# ----------------------------------------------------------------------------------------------- G' tests (contract section 5)
@torch.no_grad()
def gprime(th, dd, S, key, tau, eps_list=(1e-2, 1e-3, 1e-4), Mg=64):
    """residue (pole type), head . hbar (LNf, E2) and monodromy (every LN) of the outputs at position t around tau.
    A non-trivial monodromy proves a genuine singularity INSIDE the circle (radius <= (1+eps)|tau|; theory note N-b1)."""
    kd, n, a, t, _ = key
    dev = S.X.device
    nn = torch.tensor([n], device=dev)
    x, m0 = S.X[nn], [M[nn] for M in S.M0]
    tau = complex(tau)
    out = {"key": list(key), "kind": KIND[kd] if kd < 2 else LN_NAMES[a], "tau": [tau.real, tau.imag], "eps": {}}
    for eps in eps_list:
        rho = eps * abs(tau)
        start = torch.tensor([tau + rho], dtype=C128, device=dev)
        o, ok = track(th, dd, S, nn, start, extra=True)
        ref = o["sq"]
        Ys, pts = [], []
        for k in range(Mg + 1):
            p = tau + rho * complex(math.cos(2 * math.pi * k / Mg), math.sin(2 * math.pi * k / Mg))
            oc = cfwd(th, dd, x, torch.tensor([p], dtype=C128, device=dev), m0, ref, extra=True)
            ref = oc["sq"]
            Ys.append(oc["Y"][0, t])
            pts.append(p)
        Yst = torch.stack(Ys)
        mx = float(Yst.abs().max())
        res = sum(Ys[k] * (pts[k] - tau) for k in range(Mg)) / Mg
        rec = {"track_ok": bool(ok[0]), "max_abs_Y": mx, "residue_ratio": float(res.abs().max()) / max(mx * rho, 1e-300),
               "monodromy": float((Ys[Mg] - Ys[0]).abs().max()) / max(mx, 1e-300)}
        out["eps"][str(eps)] = rec
    e = out["eps"]
    mxs = [e[k]["max_abs_Y"] for k in e]
    if kd < 2:
        removable = all(e[k]["residue_ratio"] <= 1e-8 for k in e) and max(mxs) < 2 * min(mxs)
        out["verdict"] = "removable" if removable else ("genuine pole" if min(e[k]["residue_ratio"] for k in e) > 1e-8 else "inconclusive")
    else:
        mono = any(e[k]["monodromy"] >= 1e-6 for k in e)
        if a == 4:
            o, _ = track_to_zero(th, dd, S, nn, torch.tensor([tau], dtype=C128, device=dev), extra=True)
            hb = o["c"][0, 4, t]
            head = th["head"].to(C128) + tau * dd["head"].to(C128)
            val = float((head @ hb).abs().norm()) / max(float(hb.abs().norm() * head.abs().norm()), 1e-300)
            out["head_hbar_rel"] = val
            out["verdict"] = "genuine (E2)" if val > 1e-12 else ("genuine singularity within (1+eps)|tau|" if mono else "inconclusive")
        else:
            out["verdict"] = "genuine singularity within (1+eps)|tau| (monodromy)" if mono else "inconclusive (trivial monodromy)"
    return out


# ----------------------------------------------------------------------------------------------- Darboux prediction (H1 section 4)
def darboux(th, dd, S, ev, cfg, saved_norms=None, log=print):
    """predicted root test from the LNf zeros with |zeta| <= 1.3 U (one per conjugate pair; C exponent 1/2; Lemma E0 for
    reading, a4: n_k predicted for every k >= K/2 - 7, measured low orders compared index by index, never spliced).
    [truncation: leading Darboux term; zeros beyond 1.3 U dropped, bounded by (M_far/M_near) 1.3^(-2k)]."""
    import rootR
    dev = S.X.device
    zeros, U = ev["zeros"], ev["U"]
    out = {"flags": []}
    if not math.isfinite(U):
        out["flags"].append("no LN zero")
        return out
    att = ev["attaining"]
    if att is None or att[2] != 4:
        out["flags"].append("attaining zero is not LNf: no prediction (type not proved)")
    # resolve LNf zeros up to 1.3 U and count them
    sl, f0 = screen_all(th, dd, S, cfg["KG"])
    keys = [k for k in _top_keys(sl, (2,), 1.3 * 1.02 * U, cfg.get("CAP", 20000)) if k[2] == 4 and k not in zeros.z]
    items = [(keys[i], s) for i, s in series_seeds(th, dd, S, keys, cfg["KG"], 1.5 * U)]
    run_newton(th, dd, S, zeros, f0, items)
    poles = [(k, zeros.nearest(k)[0]) for k in zeros.keys(0) + zeros.keys(1) if abs(zeros.nearest(k)[0]) < 1.5 * U]
    run_newton(th, dd, S, zeros, f0, [(k, s) for k, s in created_seeds(th, dd, S, poles) if k[2] == 4])
    info = radius_info(zeros, S.N, dev)
    allN = torch.arange(S.N, device=dev)
    cnt = {}
    for tag, fac in (("near", 1.3), ("far", 2.0)):
        rad = torch.full((S.N,), fac * U, dtype=F64, device=dev)
        cc = circle_count(th, dd, S, allN, rad, cfg.get("MD", 128))
        nu = nu_counts(cc)[:, 4]                                   # LNf, (N, T)
        countable = (info["disc"][:, 4] > fac * U) & cc["ok"][:, None]
        cnt[tag] = (nu, countable)
    kept = []
    for k in zeros.keys(2):
        if k[2] != 4:
            continue
        for e in zeros.z[k]:
            if abs(e[0]) < 1.3 * U and abs(e[0]) < float(info["disc"][k[1], 4, k[3]]):
                kept.append((k, e))
    nu_near, cn_near = cnt["near"]
    nu_far, cn_far = cnt["far"]
    exp_near = torch.zeros_like(nu_near)
    for k, e in kept:
        exp_near[k[1], k[3]] += 2
    out["kept_pairs"] = len(kept)
    out["near_count_mismatch"] = int(((nu_near != exp_near) & cn_near).sum())
    out["uncountable_positions_near"] = int((~cn_near).sum())
    M_near = int((nu_near * cn_near).sum())
    M_far = int(((nu_far - nu_near) * (cn_far & cn_near)).sum())
    out["M_near_zeros"], out["M_far_zeros"] = M_near, M_far
    out["uncountable_positions_far"] = int((~cn_far).sum())
    # C_q for each kept pair
    Cq = []
    for k, (zeta, g, _) in kept:
        nn = torch.tensor([k[1]], device=dev)
        o, ok = track_to_zero(th, dd, S, nn, torch.tensor([zeta], dtype=C128, device=dev), extra=True)
        o1 = {"sq": o["sq_inside"]}                                # continued sqrt at zeta (1 - 1e-6)
        if not bool(ok[0]):
            out["flags"].append("C_q tracking failed for %s" % (k,))
            continue
        if abs(g) <= 1e-8 * float(f0[2][k[1], 4, k[3]]) / max(abs(zeta), 1e-300):
            out["flags"].append("zero of higher order at %s: skipped" % (k,))
            continue
        s0 = complex(o1["sq"][0, 4, k[3]]) / 1e-3                   # (-zeta g)^(1/2), the continued sign
        head = th["head"].to(C128) + zeta * dd["head"].to(C128)
        C = (o["c"][0, 4, k[3]] @ head.T) / s0                     # (O,)
        Cq.append((k, zeta, C))
    Kmax = 32
    nk = torch.zeros(Kmax + 1, dtype=F64)
    groups = {}
    for k, zeta, C in Cq:
        groups.setdefault((k[1], k[3]), []).append((zeta, C))
    for kk in range(1, Kmax + 1):
        tot = 0.0
        for g_ in groups.values():
            vec = sum(2 * (C * zeta ** (-kk)).real for zeta, C in g_) * kk ** -0.5 / math.sqrt(math.pi)
            tot += float((vec ** 2).sum())
        nk[kk] = tot ** 0.5
    out["pred_norms"] = nk.tolist()
    for Krt in (24, 32):
        lo = (Krt + 1) // 2 - 7
        v = nk[:Krt + 1].clone()
        v[:lo] = 0.0
        out["rho_pred_%d" % Krt] = rootR.radius_from_norms(v)
        ks = list(range((Krt + 1) // 2, Krt + 1))
        out["envelope_index_%d" % Krt] = [max(range(max(0, k_ - 7), k_ + 1), key=lambda i_: float(v[i_])) for k_ in ks]
        bound = [(M_far / max(M_near, 1)) * 1.3 ** (-2 * k_) for k_ in range(lo, Krt + 1)]
        out["dropped_bound_%d" % Krt] = bound
        out["meaningful_%d" % Krt] = bool(max(bound) < 0.1)
    if saved_norms is not None:
        sv = np.asarray(saved_norms, dtype=float)
        out["measured_vs_pred"] = [[k_, float(sv[k_]), float(nk[k_])] for k_ in range(min(len(sv), Kmax + 1))]
        for Krt in (24, 32):
            if len(sv) >= Krt + 1:
                out["rho_saved_%d" % Krt] = rootR.radius_from_norms(torch.tensor(sv[:Krt + 1]))
    return out
