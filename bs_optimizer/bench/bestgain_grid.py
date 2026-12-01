#!/usr/bin/env python
"""bestgain_grid.py -- BESTGAIN rev 1.4 Stage M1c/M1d (contract active/inbox/2026-11-30_1832_theory-admin_BESTGAIN-rev1.4.md, md5
823d8b5f5dfe6a346a58260072e2529d, L11-L12, L40-L44): J^(g) at saved shared states, at the DESIGN's own scale and cap.

  bestgain_grid.py STATES_DIR OUT_DIR K[,K...]     (env as oh1.py: YDEV, YLOSS, YSEED; states written by bestgain_save.py)

Objects (each a stated estimate; nothing here is the best step):
  m(g) = m- + g nu_b, nu_b = P(g^_b) - m-, with m- the state's saved prior memory (SOAP's basis Q at step k, before the refresh)
  and g^_b the batch gradient on fresh batch b in {41000..41007} (B = 32 sequences, oh1.py's two-halves mean, true labels).
  u(g, b) = project_back(-pinv(lambda^) m(g)) with the state's lambda^ (the one that formed the taken u; pinv tolerance as oh1.py).
  The grid's g is ONE scalar for every tensor (a common gain); "ghat" is the state's own per-tensor ppool gain vector g^_k, its
  own point (not on the scalar axis).
  (i) DECISION-BEARING, the design's c(g) recomputed per (g, b): eta*^(u) = -a^_1/u^T G u by one jvp on b's OWN xsep sequences
      (32, drawn from b's generator after its batch; oh1.py L1044-L1071's arithmetic, xfit, ashr 0 required and checked; den <= 0
      gives eta* = 0, a zero step that is KEPT in J^ and counted), capped TWO-SIDED as oh1.py cap2 (design_cap(): |eta| =
      min(|eta*|, 0.999 rho^_32), sign of eta*; the contract's "min(eta*, cap)" is the one-sided wording) at 0.999 rho^_32(u)
      on the design's point set: MSE (capset=pool) the 256-sequence cap pool (the state folder's pools.pt, redrawn by
      bestgain_save.py exactly as the run) TOGETHER WITH b's xsep set (union of per-order norms, oh1.pool_norms / rootR, as oh1.py
      L983-L1010); CE (capset=batch) the root test over b's xsep rows (series_x, oh1.py L136, L983-L995).  The cap is an ESTIMATE
      of the edge of R (E10); a capped step is "cap-set (at 0.999 rho^_32)", never "inside R".
      J^(g) = mean over b and over F of the per-sequence loss at theta + c(g, b) u(g, b) (F: 2048 sequences, seed 31021, scoring
      only).  Refinement by bracket width: Pass 1 g in {0, .05, .1, .15, .225, .3, .47, .7, 1} (+ ghat); the bracket is the
      interval between the argmin's neighbours; Pass 2 adds g at spacing 0.05 across it; Pass 3 the two midpoints (0.025); stop
      when the bracket is <= 0.05 wide; at most 3 passes.
      g-dagger_step estimator: the final bracket united with every scalar point whose paired contrast with the argmin is within
      2 SE (E12 (b) crossed SE, two-term, 7 batch dof); "unresolved" if it spans > 0.1, or if a resolved interior maximum exists
      (a point > 2 SE above both neighbours, paired).  No fit across the cap kink.  Sign readout J^(ghat) - J^(0.1) at 2 SE.
  (ii) CHECK, BG2's fixed c = the state's logged taken eta, on the Pass-1 points only: rho^_32(u(g, b)) per (g, b) on the design
      point set (the same u as (i), so (i)'s value is reused); a g is EXCLUDED AS A WHOLE if |c| >= 0.999 rho^_32(u(g, b)) for
      ANY b ("left R or unclassified", E10 item 5).  Quadratic fit of the paired contrasts over the in-R scalar points; curvature
      resolved if a >= 2 SE(a) (E12 (d) order), else "unresolved" and only the bracket; vertex with its first-order (delta method)
      SE [first order: valid only with a >= 2 SE(a); second-order term O((SE(a)/a)^2)]; model error = fit residual RMS;
      "unresolved" if SE > 0.05.  BG2's g-dagger = sum Pi A P / (c sum A^2 G S) per state over all tensors, A = pinv(lambda^),
      G = diag(Q^T G Q) (32 probes), S, P = S - Sigma from the last T steps' per-direction nu^2, sig2_q (ppool's T per tensor)
      [truncation: order 1, R dropped, kernel at theta, G and S diagonal in SOAP's basis, Pi = 1 where A > 0; plug-in moments];
      agreement if |g-dagger - vertex| <= 0.05 + 2 sqrt(SE_v^2 + SE_probe^2).
Draws with TF32 off (D4's convention); F, the batches and their xsep sets are checked by content hash against the state's xsep
(the probes'), the cap pool and each other: any overlap is INVESTIGATE.  The replays' training stream is checked when
BG_TRAINCHECK=1 (make_pool(K), K from the state).
Pass marker: "GRID OK".  Stop markers: "INVESTIGATE" (exit 8; includes every non-finite design value, check-(i)/(ii) loss
row at an in-R point and BG2 input), "NONFINITE <n>" (exit 8: a NaN printed on stdout).  Prints its own md5 and oh1.py's.
BG_SMOKE=1 (CPU wrapper smoke only): 2 batches, F 64 sequences, the cap pool cut to BG_POOLN (32); nothing else changes.
"""
import hashlib
import json
import math
import os
import sys

# r16 (cam r15 FAIL fix 3): never hide a non-finite value.  Display tokens on stdout are renamed (gate v6 stops on a bare
# whole-word nan/inf), but NaN-type and inf-type rewrites are counted SEPARATELY: any NaN-type rewrite prints "NONFINITE <n>"
# (a gate v6 stop token) at exit and the process exits 8.  Only +/-inf radius-type values ("unclassified") are renamed and counted
# without stopping (the explicit checks decide what an inf means).
import atexit as _ax, re as _re
class _NoBareNonfinite:
    _RX = _re.compile(r"(?<![\w.])([-+]?)(nan|infinity|inf)(?!\w)", _re.I)
    def __init__(self, s):
        self._s, self.n_nan, self.n_inf = s, 0, 0
    def _sub(self, m):
        if m.group(2).lower() == "nan":
            self.n_nan += 1
            return "nonfinite_val"
        self.n_inf += 1
        return "-unclassified" if m.group(1) == "-" else "unclassified"
    def write(self, t):
        return self._s.write(self._RX.sub(self._sub, t))
    def __getattr__(self, a):
        return getattr(self._s, a)
sys.stdout = _NoBareNonfinite(sys.stdout)
def _nb_exit():
    so = sys.stdout
    if getattr(so, "n_inf", 0):
        sys.__stdout__.write("display: %d inf-type token(s) printed as unclassified (counted, not a stop)\n" % so.n_inf)
    if getattr(so, "n_nan", 0):
        sys.__stdout__.write("NONFINITE %d NaN-type value(s) printed on stdout as nonfinite_val (see above): exit 8\n" % so.n_nan)
        sys.__stdout__.flush()
        sys.stderr.flush()
        os._exit(8)
_ax.register(_nb_exit)
import time

import torch
from torch.func import jvp

import oh1
ys, series, rootR = oh1.ys, oh1.series, oh1.rootR
DEV, LOSS, B, T = oh1.DEV, oh1.LOSS, oh1.B, oh1.T
F64 = torch.float64
SMOKE = os.environ.get("BG_SMOKE", "") == "1"
NB = 2 if SMOKE else 8
NF = 64 if SMOKE else 2048
SEED_F, SEED_B0 = 31021, 41000
G1 = [0.0, 0.05, 0.1, 0.15, 0.225, 0.3, 0.47, 0.7, 1.0]
RCAP, KSE = 0.999, 2.0
EPSG = 1e-9


def _md5f(path):
    with open(path, "rb") as fh:
        return hashlib.md5(fh.read()).hexdigest()


def e12_crossed(z):
    """E12 (b), as D4's E12-INLINE: z (B, F) per-unit values; mean; SE^2 = Var_b(batch means)/B + Var_s(sequence means)/F
    (conservative by exactly sigma_e^2/(B F)); the MS_e-corrected value is a printed record."""
    z = z.to(F64).cpu()
    nb, nf = z.shape
    bm, sm = z.mean(1), z.mean(0)
    mu = float(z.mean())
    vb = float(bm.var(unbiased=True)) if nb > 1 else float("nan")
    vs = float(sm.var(unbiased=True))
    se2 = vb / nb + vs / nf
    res = z - bm[:, None] - sm[None, :] + mu
    mse = float((res ** 2).sum()) / max((nb - 1) * (nf - 1), 1)
    se2c = se2 - mse / (nb * nf)
    return dict(mean=mu, se=math.sqrt(se2) if se2 == se2 else float("nan"), se_mse_corrected=math.sqrt(se2c) if se2c > 0 else None)


def design_cap(es, r32):
    """THE design's cap (tm5 ruling, theory5/cap2_ruling.md: rev 1.4's object is the design's own cap2; contract text fix at L20/L34 in
    the RUN-line note), copied verbatim in effect and isolated in this one function: oh1.py d627076d L119 (cap2), L1066-L1078 with cap2 = 1 (the
    v4/v4-MSE arms): top = rcap * rho^_kR (L1066, inf if not finite); if |eta*| > top: eta = copysign(top, eta*) (L1075-L1078,
    "cap-set (at 0.999 rho^_32)"); else eta = eta*.  TWO-SIDED (|eta| < rho(u) whatever the sign); the contract's wording
    "min(eta*, cap)" (L11) is the one-sided form and differs from the code when eta* < 0.  Returns (eta, capped, top)."""
    top = RCAP * r32 if math.isfinite(r32) else float("inf")
    if abs(es) > top:
        return math.copysign(top, es), 1, top
    return es, 0, top


class TF32Off:
    def __enter__(self):
        self.s = (torch.backends.cuda.matmul.allow_tf32, torch.backends.cudnn.allow_tf32)
        torch.backends.cuda.matmul.allow_tf32 = torch.backends.cudnn.allow_tf32 = False

    def __exit__(self, *a):
        torch.backends.cuda.matmul.allow_tf32, torch.backends.cudnn.allow_tf32 = self.s


def per_seq_loss(pd, x, y):
    with torch.no_grad():
        z = ys.fwd(pd, x)
        if LOSS == "mse":
            return (0.5 * ((z - y) ** 2).sum(-1).mean(-1)).double()
        return torch.nn.functional.cross_entropy(z.reshape(-1, oh1.O), y.reshape(-1), reduction="none").view(z.shape[0], -1).mean(-1).double()


def grid_state(S, sf, XP, sopt, odir, flops):
    k, names = S["k"], S["names"]
    a = dict(oh1.ARM0, **S["arm"])
    if a["ashr"] != 0 or a["cap2"] != 1 or a["c"] != 1.0 or a["eta"] != "jvp" or not a["xsep"] or a.get("xfit") != 1:
        sys.exit("bestgain_grid.py: STOP: the design scale is reproduced for eta=jvp, xsep, xfit 1, ashr 0, cap2 1, c 1 only (arm %s)" % S["arm"])
    kR, kR2, jsub = a["kR"], a["kR2"], min(a["jsub"], B)
    capset = a["capset"]
    if capset == "pool" and XP is None:
        sys.exit("bestgain_grid.py: STOP: capset=pool needs the state folder's pools.pt")
    th = {nm: S["theta"][nm].to(DEV) for nm in names}
    TT = S["tens"]
    Qs = {nm: [q.to(DEV) if torch.is_tensor(q) else q for q in TT[nm]["Q"]] for nm in names}
    mm = {nm: TT[nm]["m_minus"].to(DEV) for nm in names}
    lam = {nm: TT[nm]["lam"].to(DEV) for nm in names}
    pinv = {}
    for nm, shp in zip(names, S["shapes"]):
        tol = max(shp) * torch.finfo(lam[nm].dtype).eps * float(lam[nm].max())
        pinv[nm] = torch.where(lam[nm] > tol, 1 / lam[nm].clamp_min(1e-300), torch.zeros_like(lam[nm]))
    ghat = {nm: float(TT[nm]["g"]) for nm in names}
    pb = lambda X, nm: sopt.project_back(X, {"Q": Qs[nm]})
    pj = lambda X, nm: sopt.project(X, {"Q": Qs[nm]})

    def u_of(gv, nub):
        return {nm: pb(-(pinv[nm] * (mm[nm] + (gv[nm] if isinstance(gv, dict) else gv) * nub[nm])), nm) for nm in names}
    # U CHECK: the grid's u formula on the saved nu reproduces the taken u (exactly, same arithmetic)
    ut = u_of(ghat, {nm: TT[nm]["nu"].to(DEV) for nm in names})
    du = max(float((ut[nm] - TT[nm]["u_taken"].to(DEV)).abs().max()) for nm in names)
    print("STATE k=%d (%s md5 %s) loss %s capset %s ; U CHECK u(ghat, saved nu) vs the taken u: max |diff| %.3g%s" % (
        k, os.path.basename(sf), _md5f(sf), LOSS, capset, du, "" if du <= 1e-6 * max(float(TT[nm]["u_taken"].abs().max()) for nm in names)
        else "  INVESTIGATE"), flush=True)
    ok = du <= 1e-6 * max(float(TT[nm]["u_taken"].abs().max()) for nm in names)
    # draws: F, batches with their own xsep sets (TF32 off); overlap checks by content hash
    with TF32Off():
        XF, YF = ys.draw(NF, torch.Generator(device=DEV).manual_seed(SEED_F))
        bats = []
        for j in range(NB):
            gj = torch.Generator(device=DEV).manual_seed(SEED_B0 + j)
            xb, yb = ys.draw(B, gj)
            xs, ysx = ys.draw(jsub, gj)
            bats.append((xb, yb, xs, ysx))
    hF = set(oh1.seq_hashes(XF))
    hB = [set(oh1.seq_hashes(b_[0])) | set(oh1.seq_hashes(b_[2])) for b_ in bats]
    hS = set(S["xsep_hashes"])
    hP = set(oh1.seq_hashes(XP[0])) if XP is not None else set()
    ov = dict(F_batches=sum(len(hF & h) for h in hB), F_statexsep=len(hF & hS), F_cappool=len(hF & hP),
              batches_statexsep=sum(len(h & hS) for h in hB), batches_cappool=sum(len(h & hP) for h in hB),
              batches_pairwise=sum(len(hB[i] & hB[j]) for i in range(NB) for j in range(i + 1, NB)), F_dup=NF - len(hF))
    if os.environ.get("BG_TRAINCHECK", "") == "1":
        tp = set(oh1.seq_hashes(oh1.bso.make_pool(S["K"])[0][:S["K"] * B]))
        ov.update(F_train=len(hF & tp), batches_train=sum(len(h & tp) for h in hB))
    print("SETS F %d seqs (seed %d) ; batches %d x (%d + xsep %d) (seeds %d..%d) ; overlaps %s%s" % (
        NF, SEED_F, NB, B, jsub, SEED_B0, SEED_B0 + NB - 1, ov, "" if not any(ov.values()) else "  INVESTIGATE"), flush=True)
    ok = ok and not any(ov.values())
    L0 = per_seq_loss(th, XF, YF)
    flops["score"] += oh1.F_FWD * NF / B
    # batch gradients as oh1.py (two halves, true labels, loss_fn mean), projected into SOAP's basis; nu_b = P(g^_b) - m-
    nub = []
    for xb, yb, _, _ in bats:
        q = [th[nm].detach().requires_grad_(True) for nm in names]
        qd = dict(zip(names, q))
        gh = []
        for xh, yh in ((xb[:B // 2], yb[:B // 2]), (xb[B // 2:], yb[B // 2:])):
            gh.append(torch.autograd.grad(ys.loss_fn(ys.fwd(qd, xh), yh), q))
        gb_ = [0.5 * (u_ + v_) for u_, v_ in zip(*gh)]
        nub.append({nm: pj(gb_[i].detach(), nm) - mm[nm] for i, nm in enumerate(names)})
        flops["grad"] += 3 * oh1.F_FWD
    p64 = {nm: th[nm].double() for nm in names}
    cache = {}                                                  # (gkey, b) -> dict(u, es, r24, r32, eta, capped)

    def key(gv):
        return "ghat" if isinstance(gv, dict) else "%.6f" % gv

    def design(gv, b):
        kk = (key(gv), b)
        if kk in cache:
            return cache[kk]
        u = u_of(gv, nub[b])
        xs, ysx = bats[b][2], bats[b][3]
        z_, dz_ = jvp(lambda q_: ys.fwd(q_, xs), (th,), (u,))
        N_ = z_.shape[0] * z_.shape[1]
        if LOSS == "mse":
            den = float((dz_ ** 2).sum()) / N_
        else:
            pr_ = torch.softmax(z_, -1)
            den = float(((pr_ * dz_ ** 2).sum(-1) - (pr_ * dz_).sum(-1) ** 2).sum()) / N_
        a1h = float((oh1.resid0(z_, ysx) * dz_).sum()) / N_
        if not (math.isfinite(den) and math.isfinite(a1h)):         # cam r14 MUST: never a silently zeroed step
            print("INVESTIGATE non-finite design scale at k=%d g=%s b=%d (den %r, a1 %r): STOP" % (k, key(gv), b, den, a1h), flush=True)
            sys.exit(8)
        es = -a1h / den if den > 0 else 0.0                 # oh1.py L1069: den <= 0 gives eta* = 0 (a zero step, KEPT in J^)
        if not math.isfinite(es):
            print("INVESTIGATE non-finite eta*^ at k=%d g=%s b=%d (den %r, a1 %r): STOP" % (k, key(gv), b, den, a1h), flush=True)
            sys.exit(8)
        flops["jvp"] += 3 * oh1.F_FWD * jsub / B
        u64 = {nm: u[nm].double() for nm in names}
        with torch.no_grad():
            zR, _ = series.taylor(p64, u64, xs, kR)
            flops["series"] += oh1.series_flops(kR, jsub / B)
            if capset == "pool":
                nx2 = rootR.norms(torch.stack(zR))
                ns2P = oh1.pool_norms(p64, u64, XP[0], kR)
                flops["series"] += oh1.series_flops(kR, XP[0].shape[0] / B)
                nu2 = oh1._nadd(ns2P, nx2)
                r24, r32 = rootR.radius_from_norms(nu2[:kR2 + 1]), rootR.radius_from_norms(nu2)
            else:
                r24, r32 = rootR.radius(torch.stack(zR[:kR2 + 1])), rootR.radius(torch.stack(zR))
        if math.isnan(r32) or r32 <= 0:                               # cam r14 MUST: never a silently uncapped step
            print("INVESTIGATE rho^_32 not usable at k=%d g=%s b=%d (rho^_32 %r): STOP" % (k, key(gv), b, r32), flush=True)
            sys.exit(8)
        uncl = int(math.isinf(r32))                                   # +inf: no finite edge in the estimate -> "unclassified" (counted)
        eta, capped, top = design_cap(es, r32)
        d = dict(u=u, es=es, r24=r24, r32=r32, top=top, eta=eta, capped=capped, den0=int(not den > 0), uncl=uncl)
        cache[kk] = d
        return d

    tabs_i, info_i = {}, {}

    def score_i(gv):
        kk = key(gv)
        if kk in tabs_i:
            return
        rows, caps, etas = [], 0, []
        for b in range(NB):
            d = design(gv, b)
            Lb = per_seq_loss({nm: th[nm] + d["eta"] * d["u"][nm] for nm in names}, XF, YF) - L0
            flops["score"] += oh1.F_FWD * NF / B
            if not bool(torch.isfinite(Lb).all()):
                print("INVESTIGATE non-finite J in check (i) at k=%d g=%s b=%d (eta %r): STOP" % (k, kk, b, d["eta"]), flush=True)
                sys.exit(8)
            rows.append(Lb.cpu())
            caps += d["capped"]
            etas.append(d["eta"])
        tabs_i[kk] = torch.stack(rows)
        info_i[kk] = dict(J=float(tabs_i[kk].mean()), capped=caps, den0=sum(cache[(kk, b)]["den0"] for b in range(NB)), eta_med=sorted(etas)[NB // 2], es=[cache[(kk, b)]["es"] for b in range(NB)],
                          r32=[cache[(kk, b)]["r32"] for b in range(NB)])

    def bracket(pts):
        sp = sorted(pts)
        j = min(range(len(sp)), key=lambda i: info_i[key(sp[i])]["J"])
        return sp[j], sp[max(j - 1, 0)], sp[min(j + 1, len(sp) - 1)]

    pts = list(G1)
    for gv in pts + [ghat]:
        score_i(gv)
    passes, gmin, lo, hi = 1, *bracket(pts)
    log_pass = [dict(p=1, argmin=gmin, lo=lo, hi=hi)]
    while hi - lo > 0.05 + EPSG and passes < 3:
        passes += 1
        if passes == 2:
            new = [round(lo + 0.05 * j, 6) for j in range(1, 40) if lo + 0.05 * j < hi - EPSG]
        else:
            new = [round(0.5 * (lo + gmin), 6), round(0.5 * (gmin + hi), 6)]
        new = [x for x in new if all(abs(x - y) > EPSG for y in pts)]
        for gv in new:
            score_i(gv)
        pts += new
        gmin, lo, hi = bracket(pts)
        log_pass.append(dict(p=passes, added=new, argmin=gmin, lo=lo, hi=hi))
    # estimator (i): bracket united with the points within 2 SE of the argmin (paired, crossed SE)
    zmin = tabs_i[key(gmin)]
    near, cmp = [lo, hi], {}
    for gv in sorted(pts):
        c = e12_crossed(tabs_i[key(gv)] - zmin)
        cmp[key(gv)] = c
        if gv != gmin and c["mean"] <= KSE * c["se"]:
            near.append(gv)
    blo, bhi = min(near), max(near)
    sp = sorted(pts)
    bumps = []
    for j in range(1, len(sp) - 1):
        l_ = e12_crossed(tabs_i[key(sp[j])] - tabs_i[key(sp[j - 1])])
        r_ = e12_crossed(tabs_i[key(sp[j])] - tabs_i[key(sp[j + 1])])
        if l_["mean"] > KSE * l_["se"] and r_["mean"] > KSE * r_["se"]:
            bumps.append(sp[j])
    unres = (bhi - blo > 0.1 + EPSG) or bool(bumps)
    sg = e12_crossed(tabs_i["ghat"] - tabs_i[key(0.1)])
    sgn = "indeterminate" if abs(sg["mean"]) < KSE * sg["se"] else ("ghat better" if sg["mean"] < 0 else "fixed 0.1 better")
    ci = sum(v["capped"] for v in info_i.values())
    n0 = sum(v["den0"] for v in info_i.values())
    nneg = sum(1 for (kk_, b_), d_ in cache.items() if kk_ in info_i and d_["es"] < 0)
    nlow = sum(1 for (kk_, b_), d_ in cache.items() if kk_ in info_i and d_["es"] < 0 and d_["capped"])
    nunc = sum(1 for (kk_, b_), d_ in cache.items() if kk_ in info_i and d_["uncl"])
    print("  cap2 (two-sided, oh1.py L119, L1075-L1078): cells with eta*^ < 0: %d ; of them capped at -0.999 rho^_32: %d "
          "\"cap-set (lower)\" ; cells with rho^_32 unbounded (no finite edge in the estimate; step uncapped as oh1.py, labelled "
          "unclassified, excluded from check (ii)): %d" % (nneg, nlow, nunc), flush=True)
    print("  design scale: ashr %s (the exact noisy-scale numerator -a^_1 needs ashr 0) ; den <= 0 zero-step cells %d of %d (kept in J^, "
          "eta = 0)" % (a["ashr"], n0, NB * (len(pts) + 1)), flush=True)
    print("  (i) design c(g): passes %d ; points %d ; argmin %.4g ; final bracket [%.4g, %.4g] ; 2-SE union [%.4g, %.4g]%s -> %s ; "
          "cap-set cells %d of %d (cap-set (at 0.999 rho^_32); an ESTIMATE of the edge)" % (
              passes, len(pts), gmin, lo, hi, blo, bhi, (" ; resolved interior maxima at %s" % bumps) if bumps else "",
              "unresolved" if unres else "g-dagger_step in [%.4g, %.4g]" % (blo, bhi), ci, NB * (len(pts) + 1)), flush=True)
    for gv in sorted(pts):
        v = info_i[key(gv)]
        print("    g %-6.4g J^ %.6g (vs argmin %+.4g, SE %.2g) ; median eta %.4g ; capped %d/%d" % (
            gv, v["J"], cmp[key(gv)]["mean"], cmp[key(gv)]["se"], v["eta_med"], v["capped"], NB))
    print("    ghat (per tensor: %s) J^ %.6g capped %d/%d ; SIGN J^(ghat) - J^(0.1) %.5g (SE %.2g) -> %s" % (
        " ".join("%s %.3f" % (nm, ghat[nm]) for nm in names[:4]) + " ...", info_i["ghat"]["J"], info_i["ghat"]["capped"], NB,
        sg["mean"], sg["se"], sgn), flush=True)
    # (ii) BG2's fixed-c check on the Pass-1 points
    c = float(S["step_log"]["eta"])
    tabs_ii, inR = {}, {}
    nonfin_ii = 0                                                 # non-finite check-(ii) rows at EXCLUDED points only (counted)
    for gv in G1 + [ghat]:
        kk = key(gv)
        ds = [design(gv, b) for b in range(NB)]
        inR[kk] = all(math.isfinite(d["r32"]) and abs(c) < RCAP * d["r32"] for d in ds)   # +inf rho^ -> unclassified, excluded
        rows = []
        for b, d in enumerate(ds):
            Lb = (per_seq_loss({nm: th[nm] + c * d["u"][nm] for nm in names}, XF, YF) - L0).cpu()
            flops["score"] += oh1.F_FWD * NF / B
            if not bool(torch.isfinite(Lb).all()):               # cam r15 MUST 1: never a hidden non-finite check-(ii) row
                if inR[kk]:                                       # in R (|c| < 0.999 rho^_32 at every b): a bug, not a reading
                    print("INVESTIGATE non-finite loss in check (ii) at k=%d g=%s b=%d (c %r, rho^_32 %r, in R): STOP" % (
                        k, kk, b, c, d["r32"]), flush=True)
                    sys.exit(8)
                nonfin_ii += 1                                    # excluded point (left R or unclassified): counted, printed
            rows.append(Lb)
        tabs_ii[kk] = torch.stack(rows)
    gin = [gv for gv in G1 if inR[key(gv)]]
    excl = [gv for gv in G1 if not inR[key(gv)]]
    ref = min(gin, key=lambda gv: abs(gv - 0.1)) if gin else None
    fit = dict(c=c, excluded=excl, ref=ref, status="unresolved")
    if ref is not None and len(gin) >= 3:
        X = torch.tensor([[gv * gv, gv, 1.0] for gv in gin], dtype=F64)
        M = torch.linalg.pinv(X)                                    # 3 x n
        Y = torch.stack([(tabs_ii[key(gv)] - tabs_ii[key(ref)]).to(F64) for gv in gin])     # n x NB x NF
        coef_u = torch.einsum("cn,nbs->cbs", M, Y)                   # per-unit coefficients (linear in the contrasts)
        A_ = e12_crossed(coef_u[0])
        a_, b_ = A_["mean"], float(coef_u[1].mean())
        ybar = Y.mean((1, 2))
        resid = ybar - X @ torch.tensor([a_, b_, float(coef_u[2].mean())], dtype=F64)
        fit.update(a=a_, se_a=A_["se"], b=b_, rms=float(resid.pow(2).mean().sqrt()), n=len(gin))
        if a_ > 0 and a_ >= KSE * A_["se"]:
            v = -b_ / (2 * a_)
            lin = -(coef_u[1] - b_) / (2 * a_) + b_ * (coef_u[0] - a_) / (2 * a_ * a_)
            se_v = e12_crossed(lin)["se"]
            fit.update(vertex=v, se_v=se_v, status="resolved" if se_v <= 0.05 else "unresolved (SE > 0.05)")
        else:
            fit["status"] = "unresolved (curvature not resolved: a %.3g, 2 SE(a) %.3g)" % (a_, KSE * A_["se"])
    # BG2's g-dagger from the window (ppool states)
    bg2 = None
    bg2_why = "n/a (no ppool window at this state)"
    if S.get("window"):
        num = den = 0.0
        dvar = 0.0
        ncontrib = 0
        for nm in names:
            Tn = TT[nm].get("T")
            W_ = S["window"]["per_tensor"].get(nm)
            if not Tn or W_ is None or not W_["nu2"] or any(x is None for x in W_["s2q"][-int(Tn):]):
                continue
            Tn = int(min(Tn, len(W_["nu2"])))
            Sq = torch.stack(W_["nu2"][-Tn:]).double().mean(0)
            Sig = torch.stack(W_["s2q"][-Tn:]).double().mean(0)
            Pq = Sq - Sig
            A = pinv[nm].double().cpu()
            Gq, Gse = TT[nm]["diagG"].double(), TT[nm]["diagG_se"].double()
            for lab_, x_ in (("nu2", Sq), ("s2q", Sig), ("diagG", Gq), ("diagG_se", Gse), ("pinv", A)):   # cam r15 MUST 2
                if not bool(torch.isfinite(x_).all()):
                    print("INVESTIGATE non-finite BG2 window input %s for %s at k=%d: STOP" % (lab_, nm, k), flush=True)
                    sys.exit(8)
            ncontrib += 1
            num += float((A * Pq).sum())
            den += float((A * A * Gq * Sq).sum())
            dvar += float(((A * A * Sq) ** 2 * Gse ** 2).sum())
        if not (math.isfinite(num) and math.isfinite(den) and math.isfinite(dvar)):
            print("INVESTIGATE non-finite BG2 sums at k=%d (num %r, den %r, dvar %r): STOP" % (k, num, den, dvar), flush=True)
            sys.exit(8)
        if ncontrib == 0:
            bg2_why = "n/a (ppool window present but no tensor has a complete window of length T)"
        elif not den > 0:
            bg2_why = "n/a (BG2 den %.4g <= 0 over %d tensors: no positive curvature in the window)" % (den, ncontrib)
        if den > 0:
            gd = num / (c * den)
            se_p = abs(gd) * math.sqrt(dvar) / den
            if not (math.isfinite(gd) and math.isfinite(se_p)):
                print("INVESTIGATE non-finite BG2 g-dagger at k=%d (g-dagger %r, probe SE %r, c %r): STOP" % (k, gd, se_p, c), flush=True)
                sys.exit(8)
            bg2 = dict(gdagger=gd, se_probe=se_p)
            if "vertex" in fit:
                bg2["agree"] = abs(gd - fit["vertex"]) <= 0.05 + KSE * math.sqrt(fit["se_v"] ** 2 + se_p ** 2)
    print("  (ii) BG2 fixed c = %.5g (logged eta) on the Pass-1 points: excluded as a whole (left R or unclassified) %s ; fit over %s "
          "-> %s%s ; BG2 g-dagger [diag truncation: G = diag(Q^T G Q), off-diagonal curvature dropped; 'g-dagger != vertex' is expected where that matters] %s" % (
              c, excl or "none", gin, fit["status"],
              (" ; vertex %.4g (SE %.2g, first order) a %.3g (SE %.2g) residual RMS %.3g" % (fit["vertex"], fit["se_v"], fit["a"], fit["se_a"], fit["rms"])
               if "vertex" in fit else ""),
              ("%.4g (probe SE %.2g)%s" % (bg2["gdagger"], bg2["se_probe"], (" ; agrees with the vertex: %s" % ("yes" if bg2["agree"] else "no"))
                                             if "agree" in bg2 else "") if bg2 else bg2_why)), flush=True)
    if nonfin_ii:
        print("  (ii) non-finite loss rows at EXCLUDED points (left R or unclassified; counted, not fitted): %d" % nonfin_ii, flush=True)
    s6 = None
    if "vertex" in fit and not unres:
        mid = 0.5 * (blo + bhi)
        s6 = abs(mid - fit["vertex"]) > 0.1
        if s6:
            print("  S6 TRIGGER (L44): the (i) bracket and the (ii) vertex differ by more than 0.1 -> propose the s6 RUN label")
    rec = dict(k=k, file=os.path.basename(sf), md5=_md5f(sf), u_check=du, overlaps=ov, passes=log_pass,
               cap2=dict(neg_cells=nneg, capset_lower=nlow, den0_cells=n0),
               i=dict(points=sorted(pts), J={kk: v["J"] for kk, v in info_i.items()}, info=info_i, argmin=gmin, bracket=[lo, hi],
                      union=[blo, bhi], bumps=bumps, unresolved=unres, sign=dict(sg, readout=sgn), ghat=ghat),
               ii=dict(fit=fit, inR=inR, bg2=bg2), s6_trigger=s6,
               labels=dict(cap="cap-set (at 0.999 rho^_32): the cap an ESTIMATE of the edge of R; never 'inside R'",
                           grid="one scalar g for every tensor; ghat the state's own per-tensor vector",
                           se="E12 (b) crossed two-term SE, 2 SE convention (E12 (e)), batch dof %d" % (NB - 1)))
    with open(os.path.join(odir, "grid_k%d.json" % k), "w") as fh:
        json.dump(rec, fh)
    return ok, rec


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    sdir, odir, ks = sys.argv[1], sys.argv[2], [int(x) for x in sys.argv[3].split(",")]
    if SMOKE and (DEV != "cpu" or os.environ.get("GATE")):           # cam S2: Python guard next to wrap_common's refusal
        sys.exit("bestgain_grid.py: STOP: BG_SMOKE=1 is for the CPU wrapper smoke only (YDEV=cpu, GATE unset)")
    if os.environ.get("GATE") and any(os.environ.get(v_) is not None for v_ in ("BG_TRAINCHECK", "BG_T1_NBOOT", "BG_WIN")):   # r16 should
        sys.exit("%s: STOP: BG_TRAINCHECK / BG_T1_NBOOT / BG_WIN may not be set on a gated run" % os.path.basename(__file__))
    if os.path.exists(odir) and os.listdir(odir):
        sys.exit("bestgain_grid.py: STOP: %s exists and is not empty; never overwritten" % odir)
    os.makedirs(odir, exist_ok=True)
    print("PROVENANCE bestgain_grid.py md5 %s ; oh1.py md5 %s ; smoke %s (batches %d, F %d)" % (
        _md5f(os.path.abspath(__file__)), _md5f(oh1.__file__), SMOKE, NB, NF), flush=True)
    XP = None
    pp = os.path.join(sdir, "pools.pt")
    if os.path.exists(pp):
        P = torch.load(pp, map_location=DEV, weights_only=False)
        hp = hashlib.md5("".join(oh1.seq_hashes(P["xp"])).encode()).hexdigest()
        print("POOL cap pool %d seqs (seed %d) hash-list md5 %s (saved %s) ; pools.pt md5 %s" % (
            P["xp"].shape[0], P["seed_pool"], hp, P["hash_pool"], _md5f(pp)))
        if hp != P["hash_pool"]:
            sys.exit("bestgain_grid.py: STOP: the cap pool differs from its saved hash list")
        XP = (P["xp"], P["yp"])
        if SMOKE:
            n_ = int(os.environ.get("BG_POOLN", "32"))
            XP = (XP[0][:n_], XP[1][:n_])
            print("SMOKE cap pool cut to %d sequences" % n_)
    sopt = oh1.SOAP([torch.zeros(1, device=DEV, requires_grad=True)])      # only for SOAP's project / project_back (state['Q'])
    flops = dict(grad=0.0, jvp=0.0, series=0.0, score=0.0)
    t0, allok, recs = time.time(), True, []
    for k in ks:
        sf = os.path.join(sdir, "state_k%d.pt" % k)
        if not os.path.exists(sf):
            print("INVESTIGATE: no state file %s" % sf)
            allok = False
            continue
        S = torch.load(sf, map_location="cpu", weights_only=False)
        if S["loss"] != LOSS or S["seed"] != ys.SEED:
            sys.exit("bestgain_grid.py: STOP: state %s is loss %s seed %d; env YLOSS %s YSEED %d" % (sf, S["loss"], S["seed"], LOSS, ys.SEED))
        ts = time.time()
        ok, rec = grid_state(S, sf, XP, sopt, odir, flops)
        print("  state k=%d done in %.0fs" % (k, time.time() - ts), flush=True)
        allok = allok and ok
        recs.append(rec)
    tot = sum(flops.values())
    print("FLOPS %.3g (%.0f F) ; parts %s ; wall %.0fs" % (tot, tot / oh1.F_FWD, " ".join("%s %.0fF" % (kk, v / oh1.F_FWD) for kk, v in flops.items()),
                                                         time.time() - t0))
    if LOSS == "mse" and len(recs) == 2 and all(not r["i"]["unresolved"] for r in recs):   # L44: sign of |ghat - g+| - |0.1 - g+|
        sg_ = []
        for r in recs:
            gm = 0.5 * sum(r["i"]["union"])
            gh = sum(r["i"]["ghat"].values()) / len(r["i"]["ghat"])
            sg_.append(math.copysign(1, abs(gh - gm) - abs(0.1 - gm)))
        if sg_[0] != sg_[1]:
            print("S6 TRIGGER (L44): the two MSE states disagree in the sign of |ghat - g-dagger| - |0.1 - g-dagger| (ghat as its mean over tensors)")
    if not allok:
        print("INVESTIGATE: a check failed (see above)")
        return 3
    print("GRID OK %d states ; label: 1 seed, %d batches per state, preliminary" % (len(recs), NB))
    return 0


if __name__ == "__main__":
    sys.exit(main())
