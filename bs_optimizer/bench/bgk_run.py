#!/usr/bin/env python
"""bgk_run.py -- BGKSTEP trajectory runner (contract active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md, md5
39000479615a09dc4cf25068d97f3655): the arms A1-A4 from the one shared start theta_0, K = 600 schedule, stop after step 100.

  bgk_run.py --arms A1[,A2,...] --out OUT [--ref DIR,MD5 ...]       env YDEV YLOSS YSEED (5) ; YSMOKE=1 (CPU only)
  bgk_run.py --arms A3 --a3 first --out OUT                             MSE: A3 steps 1-50 with selection (bgkstep_mse_a3a)
  bgk_run.py --arms A3 --a3 second --replay DIR,MD5 --ref DIR,MD5 --out OUT   MSE: replay of 1-50 at the first part's g+, the
                                        t = 50 state check, selection for 51-100 (bgkstep_mse_a3b); smoke: split at 2, stop at 3

Arms (read-only hooks around the installed oh1.py; oh1.py, bestgain_grid.py, bestgain_save.py, bso.py are not edited):
  A1  fixed g = 0.1: OH1 v4 arm 2's ARM dict unchanged (gain=const), from its logged json (md5 pinned below)
  A2  ppool ghat: OH1 v4 arm 1's ARM dict unchanged (gain=ppool)
  A3  "greedy in the design family [0, 1]": arm 1's dict; OH1.ppool_gain returns g+_t, chosen before the step over GRID as the
      smallest loss change on the step's own xsep sequences at the design's own scale and two-sided cap (never F or F1c);
      g = 1 at the first Kalman step (ppool's init)
  A4  free-sign: arm 1's dict and memory; the applied step is c_a a + c_b b (a = -G~+ m-, b = -G~+ nu), fitted at order 1 on
      the step's xsep (signfit.py), capped as a whole; cond(H) > 1e8 takes the design step at ghat (oh1's own), counted
Every quantity computed here beyond oh1's own is a named estimate: nothing is the best step, and no cap says "inside R".
The state "at t" is the state before step t is applied (bestgain_save.py's convention); "held at t" is after step t.
Pass lines: "KSTEP OK <arm>", "REPLAY OK" (A1, A2; A3 in the second A3 part). Stop lines: "INVESTIGATE: ..." (exit 8).
"""
import argparse
import hashlib
import json
import math
import os
import sys
import time

import torch
from torch.func import jvp

import bestgain_grid as bg          # design_cap, e12_crossed, per_seq_loss, TF32Off; its stdout guard (NaN -> exit 8)
import signfit

oh1 = bg.oh1
ys, series, rootR, bso = oh1.ys, oh1.series, oh1.rootR, oh1.bso
DEV, LOSS, B, T, F_FWD = oh1.DEV, oh1.LOSS, oh1.B, oh1.T, oh1.F_FWD
SMOKE = os.environ.get("YSMOKE", "") == "1"
K_RUN = 600
KSTOP = 3 if SMOKE else 100
CADENCE = [2] if SMOKE else list(range(10, 101, 10))
T_LAST = CADENCE[-1]
T_FIRST = CADENCE[0]
T_MID = T_FIRST if SMOKE else 50
A3_SPLIT = 2 if SMOKE else 50            # MSE A3 in two labels: the first part stops after this step
NF = 256 if SMOKE else 2048
SEED_F, SEED_B0 = 31021, 41000
NB = 2 if SMOKE else (8 if LOSS == "ce" else 4)
GRID = [0.0, 0.05, 0.1, 0.2, 0.3, 0.5, 0.6, 0.8, 1.0]
CHUNK = 512
TOL = 1e-6
TOL_REPLAY = 1e-9
CE_POOL_MD5 = "718b0b1ba5c9ac500396aa6699f3d693"      # CE seed 5, K 600, TF32 on (GPU); d1_scale.py's pin
H = os.path.join(os.environ["SCRATCH"], "hn_logs")
REF = {("mse", "arm1"): ("bso_OH1_v4_mse/mse_s5_a1.json", "a0bf2041cd0c170d2de88d482634c52c"),
       ("mse", "arm2"): ("bso_OH1_v4_mse/mse_s5_a2.json", "d9fc47f09453a96ba667dbbb1d802de3"),
       ("ce", "arm1"): ("bso_OH1_v4_ce/ce_s5_a1.json", "9827064c9ab612698a0f51db3d497da9"),
       ("ce", "arm2"): ("bso_OH1_v4_ce/ce_s5_a2.json", "2f8618a891582a1c0181b7f4e6efee4e")}
ARMREF = dict(A1="arm2", A2="arm1", A3="arm1", A4="arm1")
NAMES = list(ys.init(ys.SEED).keys())
DRAW = ys.draw                                         # the unpatched draw
SOPT = oh1.SOAP([torch.zeros(1, device=DEV, requires_grad=True)])      # only for SOAP's project / project_back
FL = dict(jvp=0.0, series=0.0, score=0.0, grad=0.0)
CT = dict(n=0, s=0.0)                                   # design cells and their wall seconds (contract §Cost)


def md5f(path):
    with open(path, "rb") as fh:
        return hashlib.md5(fh.read()).hexdigest()


def stop(msg):
    print("INVESTIGATE: %s" % msg, flush=True)
    sys.exit(8)


def rel(a, b):
    if a == b or (a != a and b != b):
        return 0.0
    if not (math.isfinite(a) and math.isfinite(b)):
        return float("inf")
    return abs(a - b) / max(abs(a), abs(b), 1e-300)


def rel_t(a, b):
    """max |a - b| over max |b| for two tensors (0 when both vanish)"""
    d = float((a - b).abs().max())
    return d / max(float(b.abs().max()), 1e-300) if d > 0 else 0.0


cpu = lambda t: t.detach().to("cpu").clone()


def cpuq(Q):
    return [cpu(q) if torch.is_tensor(q) else q for q in Q]


def devq(Q):
    return [q.to(DEV) if torch.is_tensor(q) else q for q in Q]


def proj(X, Q):
    return SOPT.project(X, {"Q": Q})


def back(X, Q):
    return SOPT.project_back(X, {"Q": Q})


def pinv_of(lam, shape):
    """oh1.py's pseudo-inverse of lambda (tolerance max(dims) eps lambda_max)"""
    tol = max(shape) * torch.finfo(lam.dtype).eps * float(lam.max())
    return torch.where(lam > tol, 1 / lam.clamp_min(1e-300), torch.zeros_like(lam))


class Geo:
    """one step's basis and lambda^: u_of(m) = -G~+ m for per-tensor lists m in SOAP's basis"""
    def __init__(self, Q, lam, shapes):
        self.Q, self.pinv = Q, [pinv_of(l_, s) for l_, s in zip(lam, shapes)]

    def u_of(self, m):
        return {nm: back(-(p * mi), q) for nm, p, mi, q in zip(NAMES, self.pinv, m, self.Q)}


def mix(mm, nu, g):
    """m- + g nu per tensor; g a scalar or a per-tensor list"""
    gl = g if isinstance(g, list) else [g] * len(mm)
    return [m + gi * n for m, gi, n in zip(mm, gl, nu)]


def radius(th, d, xs, XP, a):
    """(rho^_kR2, rho^_kR) along d on the design's point set (oh1.py: xsep rows; capset=pool: the pool with the xsep set).
    A root-test ESTIMATE, never R."""
    p64 = {nm: th[nm].double() for nm in NAMES}
    d64 = {nm: d[nm].double() for nm in NAMES}
    kR, kR2 = a["kR"], a["kR2"]
    with torch.no_grad():
        zR, _ = series.taylor(p64, d64, xs, kR)
        FL["series"] += oh1.series_flops(kR, xs.shape[0] / B)
        if a["capset"] == "pool":
            nx2 = rootR.norms(torch.stack(zR))
            ns2P = oh1.pool_norms(p64, d64, XP[0], kR)
            FL["series"] += oh1.series_flops(kR, XP[0].shape[0] / B)
            nu2 = oh1._nadd(ns2P, nx2)
            r24, r32 = rootR.radius_from_norms(nu2[:kR2 + 1]), rootR.radius_from_norms(nu2)
        else:
            r24, r32 = rootR.radius(torch.stack(zR[:kR2 + 1])), rootR.radius(torch.stack(zR))
    if math.isnan(r32) or r32 <= 0:
        stop("rho^_32 not usable (%r): never a silently uncapped step" % r32)
    return r24, r32


def cell(th, u, xs, ysx, XP, a):
    """the design's own scale and two-sided cap along u (bestgain_grid.py design()'s arithmetic): eta*^ = -a^_1 / u^T G u on
    the xsep sequences, |eta| = min(|eta*^|, 0.999 rho^_32), sign of eta*^ ("cap-set (at 0.999 rho^_32)")"""
    t0 = time.time()
    z_, dz_ = jvp(lambda q_: ys.fwd(q_, xs), (th,), (u,))
    FL["jvp"] += 3 * F_FWD * xs.shape[0] / B
    N_ = z_.shape[0] * z_.shape[1]
    if LOSS == "mse":
        den = float((dz_ ** 2).sum()) / N_
    else:
        pr_ = torch.softmax(z_, -1)
        den = float(((pr_ * dz_ ** 2).sum(-1) - (pr_ * dz_).sum(-1) ** 2).sum()) / N_
    a1h = float((oh1.resid0(z_, ysx) * dz_).sum()) / N_
    if not (math.isfinite(den) and math.isfinite(a1h)):
        stop("non-finite design scale (den %r, a1 %r)" % (den, a1h))
    es = -a1h / den if den > 0 else 0.0
    if not math.isfinite(es):
        stop("non-finite eta*^ (den %r, a1 %r)" % (den, a1h))
    r24, r32 = radius(th, u, xs, XP, a)
    eta, capped, top = bg.design_cap(es, r32)
    CT["n"] += 1
    CT["s"] += time.time() - t0                          # every value above is a host float, so the device work is done
    return dict(es=es, r24=r24, r32=r32, eta=eta, capped=capped)


def cost_lines(tag):
    """per-cell wall time and, on a GPU, the process's peak allocated memory so far"""
    if CT["n"]:
        print("CELL TIME %s: %d design cells, %.3g s per cell" % (tag, CT["n"], CT["s"] / CT["n"]))
    if DEV != "cpu":
        print("GPU PEAK %s: %.0f MiB allocated (process peak so far)" % (tag, torch.cuda.max_memory_allocated() / 2 ** 20))
    CT.update(n=0, s=0.0)


def capped_step(th, d, xs, XP, a):
    """a fitted direction d taken at 1, capped as a whole (two-sided, the design's cap): (step dict, capped, rho^_32)"""
    r32 = radius(th, d, xs, XP, a)[1]
    eta, capped, _ = bg.design_cap(1.0, r32)
    return {nm: eta * d[nm] for nm in NAMES}, capped, r32


def add(th, step):
    return {nm: th[nm] + step[nm] for nm in NAMES}


def scale(e, u):
    return {nm: e * u[nm] for nm in NAMES}


def x_loss(pd, x, y):
    with torch.no_grad():
        v = float(ys.loss_fn(ys.fwd(pd, x), y))
    FL["score"] += F_FWD * x.shape[0] / B
    if not math.isfinite(v):
        stop("non-finite loss on an xsep set")
    return v


def f_loss(pd, XF, YF):
    """per-sequence losses on F (bestgain_grid.per_seq_loss, in chunks)"""
    v = torch.cat([bg.per_seq_loss(pd, XF[i:i + CHUNK], YF[i:i + CHUNK]) for i in range(0, XF.shape[0], CHUNK)]).cpu()
    FL["score"] += F_FWD * XF.shape[0] / B
    if not bool(torch.isfinite(v).all()):
        stop("non-finite loss on F")
    return v


def lin_products(th, ds, x, y):
    """outputs and the JVPs along each direction of ds"""
    z, dzs = None, []
    for d in ds:
        z, dz = jvp(lambda q_: ys.fwd(q_, x), (th,), (d,))
        dzs.append(dz)
        FL["jvp"] += 3 * F_FWD * x.shape[0] / B
    return z, dzs


def draw_F():
    with bg.TF32Off():
        return DRAW(NF, torch.Generator(device=DEV).manual_seed(SEED_F))


def draw_batches():
    out = []
    with bg.TF32Off():
        for j in range(NB):
            g = torch.Generator(device=DEV).manual_seed(SEED_B0 + j)
            xb, yb = DRAW(B, g)
            xs, ysx = DRAW(B, g)                     # jsub = B (checked by the caller against the arm dict)
            out.append((xb, yb, xs, ysx))
    return out


def load_ref(arm):
    p, m = REF[(LOSS, ARMREF[arm])]
    p = os.path.join(H, p)
    if md5f(p) != m:
        sys.exit("bgk_run.py: STOP: %s md5 is not %s" % (p, m))
    return json.load(open(p))["res"][0], p


def load_manifest(spec):
    """--ref DIR,MD5: an earlier label's out directory and its manifest md5 -> {relative path: verified absolute path}"""
    d, m = spec.rsplit(",", 1)
    mf = os.path.join(d, "manifest.json")
    if md5f(mf) != m:
        stop("manifest %s md5 is not %s" % (mf, m))
    out = {}
    for rp, h in json.load(open(mf)).items():
        p = os.path.join(d, rp)
        out[rp] = (p, h)
    return out


def get(files, rp):
    p, h = files[rp]
    if md5f(p) != h:
        stop("%s differs from its manifest md5" % p)
    return torch.load(p, map_location="cpu", weights_only=False)


class Hook:
    """read-only hooks on OH1 for one arm (A3 sets the gain, A4 replaces the applied step; nothing else is changed)"""
    def __init__(self, arm, XF, YF, XP, hF, kstop=KSTOP, replay=None, replay_state=None):
        self.arm, self.XF, self.YF, self.XP, self.hF = arm, XF, YF, XP, hF
        self.kstop, self.replay, self.replay_state, self.state_checked = kstop, replay or {}, replay_state, False
        self.rec, self.snap, self.held = {}, {}, {}
        self.cap, self.force, self.override, self.last = None, None, None, None
        self.fallback, self.overlap_xsep, self.du_max, self.dlam_max = [], 0, 0.0, 0.0

    def __enter__(self):
        C = oh1.OH1
        self.orig = (C.direction, C.update_preconditioner, C.ppool_gain, C.apply)
        od, ou, og, oa = self.orig
        hk = self

        def draw_rec(n, gen):
            out = DRAW(n, gen)
            hk.last = out
            return out

        def up_hook(opt, grad, state, *args, **kw):
            if hk.cap is not None and state.get("lam") is not None:
                hk.cap[id(state)] = state["lam"].clone()
            return ou(opt, grad, state, *args, **kw)

        def gain_hook(opt, i):
            g, f = og(opt, i)
            if hk.force is not None:
                g = hk.force
                f["g"] = g
            return g, f

        def dir_hook(opt, *args):
            return hk.direction(opt, od, args)

        def apply_hook(opt, eta):
            hk.apply(opt, oa, eta)

        C.direction, C.update_preconditioner, C.ppool_gain, C.apply = dir_hook, up_hook, gain_hook, apply_hook
        ys.draw = draw_rec
        return self

    def __exit__(self, *a):
        C = oh1.OH1
        C.direction, C.update_preconditioner, C.ppool_gain, C.apply = self.orig
        ys.draw = DRAW
        return False

    def direction(self, opt, od, args):
        g, ga, gb, s, sa, sb = args[:6]
        opt.a["kstop"] = self.kstop                              # ends run_oh1's loop after step kstop (bestgain_save.py's way)
        k, a = opt.k_now, opt.a
        if any("Q" not in opt.state[p] for p in opt.params):     # SOAP's skipped first step: nothing to read
            return od(opt, *args)
        b1 = opt.param_groups[0]["betas"][0]
        pre = []
        with torch.no_grad():
            for i, p in enumerate(opt.params):                   # copies only: m-, nu, the lambda^ that will form u (L470-496)
                st = opt.state[p]
                Q = [q.clone() if torch.is_tensor(q) else q for q in st["Q"]]
                gp = proj(g[i], Q)
                lam0 = st.get("lam")
                Tr = None
                if a["trans"] == "gnd" and st.get("dprev") is not None and lam0 is not None:
                    Tr = lam0 * proj(st["dprev"], Q)
                t = st["step"] + 1
                ea = st["exp_avg"]
                mh = None
                if a["gain"] == "const":
                    mm = ea / (1.0 - b1 ** (t - 1)) if t > 1 else torch.zeros_like(ea)
                    mm = mm + Tr if Tr is not None else mm
                    # mh, the memory that forms the taken u: oh1.py's own operations in its own order (L498-L503), on a copy of
                    # exp_avg.  m- + w nu is the same number only up to rounding, which TF32 in project_back amplifies.
                    ec = ea.clone()
                    if Tr is not None:
                        ec.add_(Tr, alpha=(1.0 if a["bugT"] else 1.0 - b1 ** (t - 1)))
                    ec.mul_(b1).add_(gp, alpha=(1.0 - b1))
                    mh = ec / (1.0 - b1 ** t)
                else:
                    mm = ea + Tr if Tr is not None else ea.clone()
                lam1 = None if lam0 is None else lam0.clone()
                if s is not None and (a["prec"] == "gn" or a["trans"] == "gnd"):
                    l1, l2 = (B * T // 2) * proj(sa[i], Q) ** 2, (B * T // 2) * proj(sb[i], Q) ** 2
                    lr_, ln_ = 0.5 * (l1 + l2), (l1 - l2) ** 2 / 4
                    if lam0 is None:
                        lam1 = lr_.clone()
                    elif a["lamavg"] == "ema":
                        lam1 = lam0 * a["vema"] + lr_ * (1 - a["vema"])
                    else:
                        lam1 = bso.pi1_update(lam0.clone(), lr_, ln_ / lam0.clamp_min(1e-30) ** 2)[0]
                pre.append(dict(Q=Q, mm=mm.clone(), nu=gp - mm, mh=mh, lam=lam1, theta=p.detach().clone(), t=t))
        if self.last is None or self.last[0].shape[0] != min(a["jsub"], B):
            stop("the step's xsep sequences were not recorded at k=%d" % k)
        xe, ye = self.last
        hx = oh1.seq_hashes(xe)
        self.overlap_xsep += sum(h in self.hF for h in hx)
        th = {nm: r["theta"] for nm, r in zip(NAMES, pre)}
        Q, mm, nu = [r["Q"] for r in pre], [r["mm"] for r in pre], [r["nu"] for r in pre]
        geo = Geo(Q, [r["lam"] for r in pre], [list(p.shape) for p in opt.params])
        t_kal = pre[0]["t"]
        rec = dict(k=k)
        ad = geo.u_of(mm)
        z, (dza,) = lin_products(th, [ad], xe, ye)
        rec["alpha_t"] = -float((oh1.resid0(z, ye) * dza).sum()) / (z.shape[0] * z.shape[1])
        self.force = None
        replayed = self.arm == "A3" and self.replay_state is not None and k <= A3_SPLIT
        if replayed:                                             # the first part's recorded g+: no grid, no F score
            old = self.replay.get(k)
            if old is None:
                stop("REPLAY MISMATCH (A3: the first part has no row at k=%d)" % k)
            gd = self.force = old["gdag"]
            rec.update({kk: old[kk] for kk in ("gdag", "forced", "J_gdag_minus_J01", "selgap")}, replayed=1)
        elif self.arm == "A3":
            L0x = x_loss(th, xe, ye)
            cells = {}
            for gv in GRID:
                u = geo.u_of(mix(mm, nu, gv))
                c = cell(th, u, xe, ye, self.XP, a)
                c["step"] = scale(c["eta"], u)
                c["dx"] = x_loss(add(th, c["step"]), xe, ye) - L0x
                cells[gv] = c
            gd = 1.0 if t_kal == 1 else min(GRID, key=lambda gv: cells[gv]["dx"])
            self.force = gd
            L0F = f_loss(th, self.XF, self.YF)
            dF = float((f_loss(add(th, cells[gd]["step"]), self.XF, self.YF) - L0F).mean())
            dF01 = dF if gd == 0.1 else float((f_loss(add(th, cells[0.1]["step"]), self.XF, self.YF) - L0F).mean())
            rec.update(gdag=gd, forced=int(t_kal == 1), J_gdag_minus_J01=dF - dF01, selgap=dF - cells[gd]["dx"])
        window = None
        if k in CADENCE:
            window = {i: {kk: (list(v) if isinstance(v, list) else v) for kk, v in W.items()} for i, W in opt.win.items()}
        self.cap = {}
        out = od(opt, *args)
        cap, self.cap, self.force = self.cap, None, None
        with torch.no_grad():
            gl = [float(opt.glog[i]["g"]) for i in range(len(opt.params))]
            for i, p in enumerate(opt.params):
                self.dlam_max = max(self.dlam_max, rel_t(pre[i]["lam"], cap[id(opt.state[p])]))
            # u at the gain used (SCALE CHECK): const arm from mh (above); Kalman arms from m- + g nu, which is oh1's own mh
            mhs = [r["mh"] for r in pre] if a["gain"] == "const" else None
            uc = geo.u_of(mhs if mhs is not None else mix(mm, nu, gl))
            taken = {nm: opt.state[p]["u"] for nm, p in zip(NAMES, opt.params)}
            du = max(rel_t(uc[nm], taken[nm]) for nm in NAMES)
            self.du_max = max(self.du_max, du)
        rec.update(g=gl, g_mean=sum(gl) / len(gl))
        if self.arm in ("A1", "A2"):                             # SCALE CHECK: the runner's own eta*^, rho^_32 at every step
            c = cell(th, uc, xe, ye, self.XP, a)
        elif self.arm == "A3":                                   # the step taken is the selection's own cell at g+ (checked)
            if max(rel(x, gd) for x in gl) > TOL:
                stop("SCALE CHECK: the gain used differs from g+ at k=%d" % k)
            c = cell(th, uc, xe, ye, self.XP, a) if replayed else cells[gd]
        else:                                                    # A4: oh1's own record of the design step (fill_design)
            c = None
        if c is not None:
            rec.update(es=c["es"], r32=c["r32"], eta=c["eta"], capped=c["capped"])
        if k in CADENCE:
            self.snap[k] = dict(
                t=k, arm=self.arm, seed=ys.SEED, loss=LOSS, names=NAMES, shapes=[list(p.shape) for p in opt.params],
                theta={nm: cpu(th[nm]) for nm in NAMES}, Q=[cpuq(q) for q in Q], mm=[cpu(x) for x in mm], nu=[cpu(x) for x in nu],
                mh=None if mhs is None else [cpu(x) for x in mhs],
                lam=[cpu(r["lam"]) for r in pre], m_weight={nm: cpu(back(m, q)) for nm, m, q in zip(NAMES, mm, Q)},
                u_taken={nm: cpu(taken[nm]) for nm in NAMES}, g=gl, ghat=gl, window=window, xe=cpu(xe), ye=cpu(ye),
                xsep_hashes=hx)
        if self.replay_state is not None and k == A3_SPLIT:      # before any selected step: the replayed state is the first part's
            self.check_replay_state(k, th, mm)
        self.override = None
        if self.arm == "A4":
            bd = geo.u_of(nu)
            z, dzs = lin_products(th, [ad, bd], xe, ye)
            r, Hm = order1(z, dzs, ye, LOSS)
            f = fits(r, Hm)
            rec.update(cond=f["cond"])
            if f["free"] is None:
                self.fallback.append(k)
                rec["fallback"] = 1
                # (no bare inf on stdout: the gate reads it as a stop word)
                print("A4 FALLBACK k=%d: cond(H) %s > %.0e: the design step at ghat is taken" % (
                    k, "%.3g" % f["cond"] if math.isfinite(f["cond"]) else "unbounded (H singular)", signfit.COND_MAX), flush=True)
            else:
                ca, cb = float(f["free"][0]), float(f["free"][1])
                d = {nm: ca * ad[nm] + cb * bd[nm] for nm in NAMES}
                r32 = radius(th, d, xe, self.XP, a)[1]
                eta, capped, _ = bg.design_cap(1.0, r32)
                rec.update(c_a=ca, c_b=cb, free_eta=eta, free_capped=capped, free_r32=r32)
                self.override = (d, eta)
        self.rec[k] = rec
        return out

    def check_replay_state(self, k, th, mm):
        S = self.replay_state
        if S["t"] != k or S["arm"] != "A3" or S["loss"] != LOSS or S["names"] != NAMES or len(S["mm"]) != len(mm):
            stop("REPLAY MISMATCH (A3: the first part's state file is not the state t=%d)" % k)
        dth = max(rel_t(cpu(th[nm]), S["theta"][nm]) for nm in NAMES)
        dmm = max(rel_t(cpu(m), m0) for m, m0 in zip(mm, S["mm"]))
        print("REPLAY STATE A3 t=%d vs the first part: theta %.3g ; m- %.3g (max relative difference, tol %g)" % (
            k, dth, dmm, TOL_REPLAY), flush=True)
        if not (dth <= TOL_REPLAY and dmm <= TOL_REPLAY):
            stop("REPLAY MISMATCH (A3 t=%d)" % k)
        self.state_checked = True
        print("REPLAY OK (A3)", flush=True)

    def apply(self, opt, oa, eta):
        if self.override is not None:                            # A4: the free-sign step; dprev (the transport) follows it
            d, eta = self.override
            for nm, p in zip(NAMES, opt.params):
                opt.state[p]["u"] = d[nm]
                opt.state[p]["ub"] = None
            self.override = None
        oa(opt, eta)
        if opt.k_now in CADENCE:
            self.held[opt.k_now] = oh1.held_seq({nm: p.detach() for nm, p in zip(NAMES, opt.params)}).double().cpu()


def order1(z, dzs, y, loss):
    """r (n,) and H (n, n) of the order-1 model from outputs z (nseq, T, O), their JVPs dzs (list of n) and targets y:
    r_i = x.d_i, H_ij = d_i^T G d_j, mean over sequences and positions (bestgain_grid.py design()'s arithmetic)"""
    N = z.shape[0] * z.shape[1]
    if loss == "mse":
        res = z - y
        hd = dzs
    else:
        pr = torch.softmax(z, -1)
        res = pr - torch.nn.functional.one_hot(y, z.shape[-1]).to(z.dtype)
        hd = [pr * d - pr * (pr * d).sum(-1, keepdim=True) for d in dzs]      # (diag p - p p^T) d
    r = torch.tensor([float((res.double() * d.double()).sum()) for d in dzs], dtype=torch.float64) / N
    Hm = torch.tensor([[float((di.double() * hj.double()).sum()) for hj in hd] for di in dzs], dtype=torch.float64) / N
    return r, 0.5 * (Hm + Hm.T)


def fits(r, Hm):
    """the installed signfit.py's two-direction fits; above COND_MAX there is no free fit (free=None) and same / family are
    the better of the two boundary lines"""
    H3 = (float(Hm[0, 0]), float(Hm[0, 1]), float(Hm[1, 1]))
    r2 = (float(r[0]), float(r[1]))
    s = signfit.fit_span(H3, r2)
    if s["cond"] <= signfit.COND_MAX:
        return s

    def best(vs):
        return min((signfit._edge(H3, r2, v) for v in vs), key=lambda c: signfit.qval(H3, r2, c))

    return dict(free=None, same=best(((1.0, 0.0), (0.0, 1.0))), family=best(((1.0, 0.0), (1.0, 1.0))), cond=s["cond"])


def replay_check(arm, ref, hl, diag, smoke):
    """held-out and the diag rows (eta, chi, R estimate, capped) at t = 10..100 bitwise (relative <= 1e-9)"""
    if smoke or DEV == "cpu":
        print("REPLAY %s SKIPPED (smoke: a CPU run is not compared with the GPU reference)" % arm)
        return
    hr = {k: h for k, _, h in ref["hl"]}
    mine = {k: h for k, _, h in hl}
    dr = {d["k"]: d for d in ref["diag"]}
    dm = {d["k"]: d for d in diag}
    worst, bad = 0.0, []
    for k in range(10, KSTOP + 1, 10):
        if k not in mine or k not in dm:
            bad.append("k=%d not reached" % k)
            continue
        pairs = [("held", mine[k], hr[k])] + [(f, dm[k][f], dr[k][f]) for f in ("eta", "chi", "rho_hat_rt", "capped")]
        for f, x, y in pairs:
            e = rel(float(x), float(y))
            worst = max(worst, e)
            if e > TOL_REPLAY:
                bad.append("k=%d %s %.12g vs %.12g" % (k, f, x, y))
    print("REPLAY %s: held-out and diag rows at k = 10..%d, max relative difference %.3g ; differences over %g: %d" % (
        arm, KSTOP, worst, TOL_REPLAY, len(bad)))
    for x in bad[:20]:
        print("  DIFF " + x)
    if bad:
        stop("REPLAY MISMATCH (%s)" % arm)
    print("REPLAY OK (%s)" % arm, flush=True)


def fill_design(hk, log):
    """A4: eta*^, rho^_32, eta and the cap flag of the design step are oh1's own record (the applied free-sign step is in
    free_eta, free_capped, free_r32); no extra design cell is computed"""
    for k, r in hk.rec.items():
        L = log.get(k)
        if L is None:
            stop("no logged step at k=%d (A4)" % k)
        r.update(es=L["eta_star"], r32=L["rho32"], eta=L["eta"], capped=L["capped"])


def scale_check(arm, hk, log):
    if arm == "A4":
        ok = hk.du_max <= TOL and hk.dlam_max <= TOL and len(hk.rec) > 0
        print("SCALE CHECK A4: %d steps ; max relative difference u %.3g lambda %.3g (tol %g); eta*^ and rho^_32 of the design step "
              "are oh1's own, not recomputed" % (len(hk.rec), hk.du_max, hk.dlam_max, TOL), flush=True)
        if not ok:
            stop("SCALE CHECK failure (A4)")
        return
    worst = dict(es=0.0, r32=0.0, eta=0.0)
    n = 0
    for k, r in sorted(hk.rec.items()):
        L = log.get(k)
        if L is None:
            stop("SCALE CHECK: no logged step at k=%d (%s)" % (k, arm))
        for mine, theirs, f in ((r["es"], L["eta_star"], "es"), (r["r32"], L["rho32"], "r32"), (r["eta"], L["eta"], "eta")):
            worst[f] = max(worst[f], rel(mine, theirs))
        n += 1
    ok = max(worst.values()) <= TOL and hk.du_max <= TOL and hk.dlam_max <= TOL and n > 0
    print("SCALE CHECK %s: %d steps ; max relative difference u %.3g lambda %.3g eta* %.3g rho^_32 %.3g taken eta %.3g (tol %g)" % (
        arm, n, hk.du_max, hk.dlam_max, worst["es"], worst["r32"], worst["eta"], TOL), flush=True)
    if not ok:
        stop("SCALE CHECK failure (%s)" % arm)


def print_steps(arm, hk):
    for k, r in sorted(hk.rec.items()):
        x = "step %s t=%d: g %.4f ; eta* %.4g (sign %s) eta %.4g cap-set %d ; rho^_32 %.4g ; alpha_t %.4g" % (
            arm, k, r["g_mean"], r["es"], "+" if r["es"] >= 0 else "-", r["eta"], r["capped"], r["r32"], r["alpha_t"])
        if "gdag" in r:
            x += " | g+ %.2f%s J_F(g+)-J_F(0.1) %.4g selgap %.4g" % (r["gdag"], " (forced)" if r["forced"] else "",
                                                                    r["J_gdag_minus_J01"], r["selgap"])
        if "c_a" in r:
            x += " | free c_a %.4g c_b %.4g cond %.3g applied eta %.4g cap-set %d rho^_32 %.4g" % (
                r["c_a"], r["c_b"], r["cond"], r["free_eta"], r["free_capped"], r["free_r32"])
        if "replayed" in r:
            x += " | replayed at the first part's g+ (J_F and selgap are the first part's)"
        if "fallback" in r:
            x += " | free-sign fallback (design step at ghat)"
        print(x)


def cross_arm(run_arms, held, states):
    """the held-out differences arm - A1 (/ floor) with their per-sequence SEs, and the state distances"""
    fl = ys.FLOOR
    mean = lambda v: float(v.mean()) / fl
    se = lambda v: float(v.std(unbiased=True)) / math.sqrt(v.numel()) / fl
    print("CROSS-ARM: held-out %d sequences, floor %.6g ; SE over sequences only (no batch or seed component; 1 seed)" % (
        ys.XH.shape[0], fl))
    for t in CADENCE:
        print("  t=%d " % t + " ; ".join("%s-A1 %.5g (SE %.2g)" % (x, mean(held[x][t] - held["A1"][t]), se(held[x][t] - held["A1"][t]))
                                          for x in ("A2", "A3", "A4") if x in held))
    for x in [v for v in ("A2", "A3", "A4") if v in run_arms]:
        d = {t: held[x][t] - held["A1"][t] for t in CADENCE}
        print("d_%s_A1_t10 = %.6g" % (x, mean(d[T_FIRST])))
        print("d_%s_A1_t100 = %.6g" % (x, mean(d[T_LAST])))
        if x in ("A2", "A3"):
            dd = d[T_LAST] - d[T_MID]
            print("se_d_%s_A1_t100 = %.4g" % (x, se(d[T_LAST])))
            print("dd_%s_A1_t50_t100 = %.6g" % (x, mean(dd)))
            print("se_dd_%s_A1_t50_t100 = %.4g" % (x, se(dd)))
    if "A3" in run_arms and "A2" in held:
        print("d_A3_A2_t100 = %.6g" % mean(held["A3"][T_LAST] - held["A2"][T_LAST]))
    th0 = ys.init(ys.SEED)
    vec = lambda d: torch.cat([d[nm].double().flatten().cpu() for nm in NAMES])
    for x in [v for v in ("A2", "A3", "A4") if v in run_arms]:
        for t in CADENCE:
            s1, sx = states["A1"](t), states[x](t)
            t1, tx, m1, mx = vec(s1["theta"]), vec(sx["theta"]), vec(s1["m_weight"]), vec(sx["m_weight"])
            den_t, den_m = float((t1 - vec(th0)).norm()), float(m1.norm())
            dth = float((tx - t1).norm()) / den_t if den_t > 0 else 0.0
            dm = float((mx - m1).norm()) / den_m if den_m > 0 else 0.0     # 0 also where m-(A1) = 0 (t = 2, the smoke)
            print("  state distance t=%d %s vs A1: theta %.5g ; prior memory (weight space) %.5g" % (t, x, dth, dm))
        if x in ("A2", "A3"):
            print("dth_rel_%s_t100 = %.5g" % (x, dth))
            print("dm_rel_%s_t100 = %.5g" % (x, dm))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--arms", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--ref", action="append", default=[])
    ap.add_argument("--a3", choices=("first", "second"))
    ap.add_argument("--replay")
    args = ap.parse_args()
    arms = args.arms.split(",")
    if any(x not in ARMREF for x in arms):
        sys.exit("bgk_run.py: arms are A1..A4")
    if args.a3 and (arms != ["A3"] or LOSS != "mse"):
        sys.exit("bgk_run.py: STOP: --a3 is for the MSE A3 run alone")
    if (args.a3 == "second") != bool(args.replay):
        sys.exit("bgk_run.py: STOP: --replay goes with --a3 second, and only with it")
    kstop = A3_SPLIT if args.a3 == "first" else KSTOP
    cad = [t for t in CADENCE if t <= kstop]
    if SMOKE and DEV != "cpu":
        sys.exit("bgk_run.py: STOP: YSMOKE=1 is for the CPU smoke only (YDEV=cpu)")
    if ys.SEED != 5:
        sys.exit("bgk_run.py: STOP: seed 5 only (the pinned references)")
    out = args.out
    if os.path.exists(out) and os.listdir(out):
        sys.exit("bgk_run.py: STOP: %s exists and is not empty; never overwritten" % out)
    os.makedirs(out, exist_ok=True)
    t0 = time.time()
    print("PROVENANCE bgk_run.py md5 %s ; oh1.py %s ; bestgain_grid.py %s ; signfit.py %s ; loss %s seed %d smoke %s ; torch %s ; "
          "TF32 flags %s" % (md5f(os.path.abspath(__file__)), md5f(oh1.__file__), md5f(bg.__file__), md5f(signfit.__file__),
                             LOSS, ys.SEED, SMOKE, torch.__version__, bso.tf32_flags()), flush=True)
    refs = {}
    for a_ in ("A1", "A2", "A3", "A4"):
        refs[a_] = load_ref(a_)
    a1 = dict(oh1.ARM0, **refs["A2"][0]["arm"])
    if a1["ashr"] or a1["cap2"] != 1 or a1["c"] != 1.0 or a1["eta"] != "jvp" or not a1["xsep"] or a1["xfit"] != 1 \
            or a1["jsub"] != B or a1["rcap"] != bg.RCAP:
        sys.exit("bgk_run.py: STOP: the arm dict is not the configuration the design scale is reproduced for")

    # the training stream of the logged runs, and the pool check
    XP, XP1k = None, None
    if LOSS == "ce":
        try:
            pool, _ = bso.make_pool_at(K_RUN, True, None if DEV == "cpu" else CE_POOL_MD5)
        except bso.PoolMD5Mismatch:
            stop("POOL MD5 MISMATCH (CE training stream)")
    else:
        pool = bso.make_pool(K_RUN)
        print("POOL training stream md5 %s (tokens; TF32-independent)" % bso.pool_md5(pool))
    train = set(oh1.seq_hashes(pool[0][:K_RUN * B]))
    hH = set(oh1.seq_hashes(ys.XH))
    if LOSS == "mse":
        forbid = dict(train=train, f1c=hH)
        XP, rp, HP = oh1.draw_disjoint(a1["npool"], 6060 + ys.SEED, forbid, "pool%d" % a1["npool"])
        XP1k, r1, H1 = oh1.draw_disjoint(a1["n1k"], 16060 + ys.SEED, forbid, "pool%d" % a1["n1k"])
        if not (rp["ok"] and r1["ok"]):
            stop("OVERLAP (cap pools)")
        for a_ in ("A1", "A2"):
            P = refs[a_][0]["info"]["capset"]["pools"]
            same = P["pool"]["hashlist_md5"] == rp["hashlist_md5"] and P["check"]["hashlist_md5"] == r1["hashlist_md5"]
            print("POOLS %s hash lists %s %s ; logged (%s) %s %s" % (a_, rp["hashlist_md5"], r1["hashlist_md5"], a_,
                                                                  P["pool"]["hashlist_md5"], P["check"]["hashlist_md5"]))
            if not same and DEV != "cpu":
                stop("POOL MD5 MISMATCH (held-out cap pools)")
        hP = HP | H1
    else:
        hP = set()
    XF, YF = draw_F()
    hF = set(oh1.seq_hashes(XF))
    ov = dict(F_train=len(hF & train), F_f1c=len(hF & hH), F_cappool=len(hF & hP), F_dup=NF - len(hF))
    print("SETS F %d sequences (seed %d) ; overlaps %s" % (NF, SEED_F, ov), flush=True)
    if any(ov.values()):
        stop("OVERLAP (F)")

    held, states, files = {}, {}, []
    for spec in args.ref:
        fs = load_manifest(spec)
        for rp_ in fs:
            if rp_.startswith("heldseq_"):
                held[rp_.split("_")[1].split(".")[0]] = get(fs, rp_)
        for x in ("A1", "A2", "A3", "A4"):
            if "states_%s/state_t%d.pt" % (x, T_LAST) in fs:
                states[x] = (lambda t, x=x, fs=fs: get(fs, "states_%s/state_t%d.pt" % (x, t)))

    replay, replay_state = None, None
    if args.replay:                                          # the first A3 part's md5-pinned rows and state
        fs = load_manifest(args.replay)
        p, h = fs["steps_A3.json"]
        if md5f(p) != h:
            stop("%s differs from its manifest md5" % p)
        with open(p) as fh:
            replay = {int(k): r for k, r in json.load(fh)["steps"].items()}
        replay_state = get(fs, "states_A3/state_t%d.pt" % A3_SPLIT)

    def save(obj, rp_):
        p = os.path.join(out, rp_)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        torch.save(obj, p + ".tmp")
        os.replace(p + ".tmp", p)
        files.append(rp_)

    save(sorted(train), "train_hashes.pt")
    if LOSS == "mse":
        save(dict(xp=cpu(XP[0]), yp=cpu(XP[1]), x1k=cpu(XP1k[0]), hash_pool=rp["hashlist_md5"], hash_check=r1["hashlist_md5"]),
             "pools.pt")

    for arm in arms:
        ref, rpath = refs[arm]
        print("ARM %s from %s (md5 %s) %s ; K %d stop after %d" % (arm, rpath, md5f(rpath), json.dumps(ref["arm"]), K_RUN, kstop),
              flush=True)
        FL.update(jvp=0.0, series=0.0, score=0.0, grad=0.0)
        ta = time.time()
        with Hook(arm, XF, YF, XP, hF, kstop, replay, replay_state) as hk:
            hl, diag, mem, info = oh1.run_oh1(dict(ref["arm"]), K_RUN, pool, "bgkstep " + arm)
        wall = time.time() - ta
        if info["nonfinite"] or info["steps"] != kstop:
            stop("non-finite value or early stop in arm %s (%d steps): left R or unclassified, or a code fault" % (
                arm, info["steps"]))
        log = {r["k"]: r for r in info["steps_log"]}
        if arm == "A4":
            fill_design(hk, log)
            print("step A4 lines: g, eta*, eta, cap-set and rho^_32 before '|' are oh1's DESIGN step; the free-sign step applied "
                  "is after '|'")
        print_steps(arm, hk)
        print("WALL %s: %.0fs for %d steps (%.2f s/step)" % (arm, wall, kstop, wall / kstop))
        print("FLOPS %s: oh1's run %.4g ; hooks (selection, fits, checks, F) %.4g [%s]" % (
            arm, log[kstop]["flops"], sum(FL.values()), " ".join("%s %.3g" % kv for kv in FL.items())))
        cost_lines(arm)
        scale_check(arm, hk, log)
        if hk.overlap_xsep:
            stop("OVERLAP (xsep rows of %s found in F: %d)" % (arm, hk.overlap_xsep))
        if arm in ("A1", "A2"):
            replay_check(arm, ref, hl, diag, SMOKE)
        if args.a3 == "second" and not hk.state_checked:
            stop("REPLAY MISMATCH (A3: the t=%d state check did not run)" % A3_SPLIT)
        if arm == "A3" and args.a3 != "first":                  # the first part prints no trajectory key
            sel = [r for r in hk.rec.values() if not r["forced"]]
            print("greedy in the design family [0, 1]: censoring over %d selected steps (the first step is forced to g = 1)" % len(sel))
            print("censor_top_A3 = %.3g" % (100.0 * sum(r["gdag"] == 1.0 for r in sel) / max(len(sel), 1)))
            print("censor_bot_A3 = %.3g" % (100.0 * sum(r["gdag"] == 0.0 for r in sel) / max(len(sel), 1)))
        if arm == "A4":
            print("A4 free-sign fallbacks (cond(H) > %.0e): %d of %d steps %s" % (signfit.COND_MAX, len(hk.fallback),
                                                                               len(hk.rec), hk.fallback))
        if sorted(hk.snap) != cad or sorted(hk.held) != cad:
            stop("arm %s: saved states %s / held-out %s, expected %s" % (arm, sorted(hk.snap), sorted(hk.held), cad))
        for t in [t for t in cad if args.a3 != "second" or t > A3_SPLIT]:
            r = hk.rec[t]
            hk.snap[t]["step"] = {kk: r[kk] for kk in ("es", "r32", "eta", "capped", "alpha_t")}
            save(hk.snap[t], "states_%s/state_t%d.pt" % (arm, t))
        held[arm] = hk.held
        states[arm] = (lambda t, snap=hk.snap: snap[t])
        save(hk.held, "heldseq_%s.pt" % arm)
        with open(os.path.join(out, "steps_%s.json" % arm), "w") as fh:
            json.dump(dict(arm=ref["arm"], steps=hk.rec, hl=hl, diag=diag), fh)
        files.append("steps_%s.json" % arm)
        print("KSTEP OK %s" % arm, flush=True)

    if args.a3 != "first" and any(a_ != "A1" for a_ in arms):
        if "A1" not in held:
            stop("no A1 held-out losses for the cross-arm reading")
        cross_arm(arms, held, states)
    mf = os.path.join(out, "manifest.json")
    with open(mf, "w") as fh:
        json.dump({rp_: md5f(os.path.join(out, rp_)) for rp_ in files}, fh)
    print("MANIFEST %s md5 %s" % (mf, md5f(mf)))
    print("RUN DONE %.0fs ; label: 1 seed (%d), preliminary" % (time.time() - t0, ys.SEED), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
