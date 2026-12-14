#!/usr/bin/env python
"""bgk_read.py -- BGKSTEP within-state readouts at the read arms' own saved states (contract
active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md, md5 39000479615a09dc4cf25068d97f3655, §"Per-step causes").

  bgk_read.py OUT ARM=SRC,MANIFEST_MD5 [ARM=SRC,MANIFEST_MD5 ...]     ARM in A1 A2 A3 ; SRC = a bgk_run.py out folder
  env YDEV YLOSS YSEED (5) ; YSMOKE=1 (CPU only)
  An arm may be given more than one source (MSE A3: t = 10..50 from the first part, t = 60..100 from the second); their manifests
  are joined, and a state file held by two of them stops the run.

At each state t and each readout batch b (xsep drawn with the batch): steps along span{a = -G~+ m-, b = -G~+ nu_b} are fitted
on the xsep sequences only (free, same-sign, design family: signfit.py) or taken at the design's scale (g = 0.1, 0.5, 1.0, the
xsep-selected g+, and at A2's states ghat), each with the two-sided cap, and scored on F (hash-disjoint from every other set).
The design arithmetic is bgk_run.cell (bestgain_grid.py design()'s, which is a closure there; the readout check compares it with
grid_k<t>.json). A contrast is a (batches, F) array of per-sequence loss changes; "resolved" is |mean| >= 2 SE (3.18 SE for
_t3, MSE only) with the E12 (b) crossed SE and no floor; measerr.resolve / e12_resolve are not called. alpha = g_F . G~+ m-
is resolved below 0 when alpha + 2 SE_seq < 0 (per-sequence SE over F). Loss change = after minus before.
"""
import json
import math
import os
import sys
import time

import torch

import bgk_run as R
import signfit

bg, oh1, ys = R.bg, R.oh1, R.ys
DEV, LOSS, B, NB, NF, SMOKE, CADENCE, GRID = R.DEV, R.LOSS, R.B, R.NB, R.NF, R.SMOKE, R.CADENCE, R.GRID
NAMES = R.NAMES
stop = R.stop
BGD = os.path.join(R.H, "bso_BESTGAIN")
CHECK_T = [] if SMOKE else ([60, 100] if LOSS == "ce" else [100])
CHECK = {("ce", 60): (("states_ce/a1/state_k60.pt", "68035a056ae92f34cad4a7cdae2b02a1"),
                      ("grid_ce/grid_k60.json", "80b971fb058bc016db3c00d5131c4c11")),
         ("ce", 100): (("states_ce/a1/state_k100.pt", "d6130093471b1bd96ba3f732da5674d7"),
                       ("grid_ce/grid_k100.json", "0c6d45145900aa451227e904d372a978")),
         ("mse", 100): (("states_mse/state_k100.pt", "95b5fd92066f2b96dbb299c59090e35a"),
                        ("grid_mse/grid_k100.json", "2bae1e85cc71fa482bb162b95b3ca28a"))}


def pinned(rp, m):
    p = os.path.join(BGD, rp)
    if R.md5f(p) != m:
        stop("READOUT MISMATCH (%s md5 is not %s)" % (p, m))
    return p


def readout_check(t, th, mm, rows):
    """A2's state t against the saved BESTGAIN arm-1 state and its grid json"""
    (sp, sm), (gp, gm) = CHECK[(LOSS, t)]
    S = torch.load(pinned(sp, sm), map_location="cpu", weights_only=False)
    info = json.load(open(pinned(gp, gm)))["i"]["info"]
    dth = max(R.rel_t(th[nm].cpu(), S["theta"][nm]) for nm in NAMES)
    dmm = max(R.rel_t(m.cpu(), S["tens"][nm]["m_minus"]) for nm, m in zip(NAMES, mm))
    des, dr, dJ = 0.0, 0.0, 0.0
    for key, name in (("0.100000", "g01"), ("ghat", "ghat"), ("1.000000", "g10")):
        for b in range(NB):
            des = max(des, R.rel(rows["es"][name][b], info[key]["es"][b]))
            dr = max(dr, R.rel(rows["r32"][name][b], info[key]["r32"][b]))
        if LOSS == "ce":
            dJ = max(dJ, abs(float(rows["z"][name].mean()) - info[key]["J"]))
    print("READOUT CHECK t=%d vs %s and %s: theta %.3g ; m- %.3g ; eta*^ %.3g ; rho^_32 %.3g (relative, tol %g)%s" % (
        t, sp, gp, dth, dmm, des, dr, R.TOL, " ; J^ at g = 0.1, ghat, 1.0: %.3g nat (tol 1e-5)" % dJ if LOSS == "ce" else ""),
        flush=True)
    if not (max(dth, dmm, des, dr) <= R.TOL and dJ <= 1e-5):
        stop("READOUT MISMATCH (t=%d)" % t)


def state_readout(arm, t, S, XF, YF, XP, bats, a, sets):
    hF, hB, hP, train = sets
    th = {nm: S["theta"][nm].to(DEV) for nm in NAMES}
    Q = [R.devq(q) for q in S["Q"]]
    mm = [x.to(DEV) for x in S["mm"]]
    geo = R.Geo(Q, [x.to(DEV) for x in S["lam"]], S["shapes"])
    hS = set(S["xsep_hashes"])
    ov = dict(F_statexsep=len(hF & hS), batches_statexsep=sum(len(h & hS) for h in hB))
    if any(ov.values()):
        stop("OVERLAP (state t=%d of %s: %s)" % (t, arm, ov))
    # U CHECK: u from the saved memory and lambda^ reproduces the taken u.  A1 (const gain): the saved mh, which formed the taken u
    # (m- + w nu differs by rounding); A2, A3: m- + g nu, oh1's own arithmetic.  The readout designs below use m- + g nu.
    used = [x.to(DEV) for x in S["mh"]] if arm == "A1" else R.mix(mm, [x.to(DEV) for x in S["nu"]], S["g"])
    ut = geo.u_of(used)
    du = max(R.rel_t(ut[nm].cpu(), S["u_taken"][nm]) for nm in NAMES)
    if not du <= R.TOL:
        stop("U CHECK failed at t=%d of %s (%.3g)" % (t, arm, du))
    ad = geo.u_of(mm)
    L0 = R.f_loss(th, XF, YF)
    al = []
    for i in range(0, NF, R.CHUNK):
        z, (dz,) = R.lin_products(th, [ad], XF[i:i + R.CHUNK], YF[i:i + R.CHUNK])
        al.append((-(oh1.resid0(z, YF[i:i + R.CHUNK]).double() * dz.double()).sum(-1).mean(-1)).cpu())
    al = torch.cat(al)
    alpha, alpha_se = float(al.mean()), float(al.std(unbiased=True)) / math.sqrt(NF)
    if not (math.isfinite(alpha) and math.isfinite(alpha_se)):
        stop("non-finite alpha at t=%d of %s" % (t, arm))

    names = ["free", "same", "family", "g01", "g05", "g10", "gdag"] + (["ghat"] if arm == "A2" else [])
    z = {n: [] for n in names}
    es, r32, capped = {n: [] for n in names}, {n: [] for n in names}, {n: 0 for n in names}
    gdag, dx_sel, coef, fallback = [], [], [], 0
    for b, (xb, yb, xs, ysx) in enumerate(bats):
        q = [th[nm].detach().requires_grad_(True) for nm in NAMES]
        qd = dict(zip(NAMES, q))
        gh = [torch.autograd.grad(ys.loss_fn(ys.fwd(qd, xh), yh), q) for xh, yh in ((xb[:B // 2], yb[:B // 2]), (xb[B // 2:], yb[B // 2:]))]
        R.FL["grad"] += 3 * R.F_FWD
        nu = [R.proj(0.5 * (u_ + v_), Qi).detach() - m for u_, v_, Qi, m in zip(gh[0], gh[1], Q, mm)]

        # fits on the xsep sequences only
        bd = geo.u_of(nu)
        zz, dzs = R.lin_products(th, [ad, bd], xs, ysx)
        r, Hm = R.order1(zz, dzs, ysx, LOSS)
        if not (bool(torch.isfinite(r).all()) and bool(torch.isfinite(Hm).all())):
            stop("non-finite order-1 model at t=%d b=%d of %s" % (t, b, arm))
        f = R.fits(r, Hm)
        if f["free"] is None:
            fallback += 1
        cs = dict(free=f["free"] if f["free"] is not None else f["same"], same=f["same"], family=f["family"])
        coef.append(dict({k: [float(c[0]), float(c[1])] for k, c in cs.items()}, cond=f["cond"]))
        done = {}
        for n in ("free", "same", "family"):
            ca, cb = float(cs[n][0]), float(cs[n][1])
            if (ca, cb) not in done:
                d = {nm: ca * ad[nm] + cb * bd[nm] for nm in NAMES}
                step, cp, r_ = R.capped_step(th, d, xs, XP, a)
                done[(ca, cb)] = (R.f_loss(R.add(th, step), XF, YF) - L0, cp, r_)
            z[n].append(done[(ca, cb)][0])
            capped[n] += done[(ca, cb)][1]
            r32[n].append(done[(ca, cb)][2])

        # the design's own steps; g+ selected on xsep over GRID
        L0x = R.x_loss(th, xs, ysx)
        cells = {}

        def design(gv):
            u = geo.u_of(R.mix(mm, nu, gv))
            c = R.cell(th, u, xs, ysx, XP, a)
            c["step"] = R.scale(c["eta"], u)
            return c

        for gv in GRID:
            cells[gv] = design(gv)
            cells[gv]["dx"] = R.x_loss(R.add(th, cells[gv]["step"]), xs, ysx) - L0x
        gd = min(GRID, key=lambda gv: cells[gv]["dx"])
        gdag.append(gd)
        dx_sel.append(cells[gd]["dx"])
        scored = {}
        todo = [("g01", 0.1), ("g05", 0.5), ("g10", 1.0), ("gdag", gd)] + ([("ghat", None)] if arm == "A2" else [])
        for n, gv in todo:
            if gv is None:
                c = design(S["ghat"])
                zv = R.f_loss(R.add(th, c["step"]), XF, YF) - L0
            else:
                c = cells[gv]
                if gv not in scored:
                    scored[gv] = R.f_loss(R.add(th, c["step"]), XF, YF) - L0
                zv = scored[gv]
            z[n].append(zv)
            es[n].append(c["es"])
            r32[n].append(c["r32"])
            capped[n] += c["capped"]
    z = {n: torch.stack(v) for n, v in z.items()}
    return dict(t=t, arm=arm, z=z, es=es, r32=r32, capped=capped, gdag=gdag, dx_sel=torch.tensor(dx_sel, dtype=torch.float64),
                coef=coef, fallback=fallback, alpha=alpha, alpha_se=alpha_se, th=th, mm=mm, u_check=du)


def contrasts(rows, arm):
    z = rows["z"]
    out = [("free_vs_same", z["free"] - z["same"]), ("same_vs_fam", z["same"] - z["family"]), ("gdag", z["gdag"] - z["g01"]),
           ("d01_05", z["g01"] - z["g05"]), ("d01_10", z["g01"] - z["g10"]), ("free_vs_gdag", z["free"] - z["gdag"]),
           ("selgap", z["gdag"] - rows["dx_sel"][:, None])]
    if arm == "A2":
        out += [("ghat", z["ghat"] - z["g01"]), ("free_vs_ghat", z["free"] - z["ghat"])]
    return out


def main():
    if len(sys.argv) < 3:
        sys.exit("bgk_read.py: OUT ARM=SRC,MANIFEST_MD5 ...")
    out = sys.argv[1]
    srcs = [x.split("=", 1) for x in sys.argv[2:]]
    if any(x not in ("A1", "A2", "A3") for x, _ in srcs):
        sys.exit("bgk_read.py: read arms are A1, A2, A3 (A4's states are not read)")
    if SMOKE and DEV != "cpu":
        sys.exit("bgk_read.py: STOP: YSMOKE=1 is for the CPU smoke only (YDEV=cpu)")
    if ys.SEED != 5:
        sys.exit("bgk_read.py: STOP: seed 5 only")
    if os.path.exists(out) and os.listdir(out):
        sys.exit("bgk_read.py: STOP: %s exists and is not empty; never overwritten" % out)
    os.makedirs(out, exist_ok=True)
    t0 = time.time()
    print("PROVENANCE bgk_read.py md5 %s ; bgk_run.py %s ; signfit.py %s ; oh1.py %s ; bestgain_grid.py %s ; loss %s smoke %s ; "
          "torch %s ; TF32 flags %s" % (R.md5f(os.path.abspath(__file__)), R.md5f(R.__file__), R.md5f(signfit.__file__),
                                        R.md5f(oh1.__file__), R.md5f(bg.__file__), LOSS, SMOKE, torch.__version__,
                                        R.bso.tf32_flags()), flush=True)
    XF, YF = R.draw_F()
    bats = R.draw_batches()
    hF = set(oh1.seq_hashes(XF))
    hB = [set(oh1.seq_hashes(b_[0])) | set(oh1.seq_hashes(b_[2])) for b_ in bats]
    keys = []

    def key(k, v):
        line = "%s = %s" % (k, v)
        keys.append(line)
        print(line, flush=True)

    ses = [("", 2.0)] + ([("_t3", 3.18)] if LOSS == "mse" else [])
    rec = {}
    by_arm = {}
    for arm, spec in srcs:
        by_arm.setdefault(arm, []).append(spec)
    for arm, specs in by_arm.items():
        files = {}
        for spec in specs:
            fs = R.load_manifest(spec)
            twice = sorted(x for x in fs if x in files and x.startswith("states_%s/" % arm))
            if twice:
                stop("two sources of %s hold %s" % (arm, twice[0]))
            files.update(fs)
        ta = time.time()
        R.CT.update(n=0, s=0.0)
        R.FL.update(jvp=0.0, series=0.0, score=0.0, grad=0.0)
        a = dict(oh1.ARM0, **R.load_ref(arm)[0]["arm"])
        if min(a["jsub"], B) != B:
            stop("jsub is not B: the readout xsep draw is not the design's")
        XP, hP = None, set()
        if LOSS == "mse":
            P = R.get(files, "pools.pt")
            XP = (P["xp"].to(DEV), P["yp"].to(DEV))
            hP = set(oh1.seq_hashes(XP[0])) | set(oh1.seq_hashes(P["x1k"].to(DEV)))
        train = set(R.get(files, "train_hashes.pt"))
        ov = dict(F_batches=sum(len(hF & h) for h in hB), F_train=len(hF & train), F_cappool=len(hF & hP),
                  batches_train=sum(len(h & train) for h in hB), batches_cappool=sum(len(h & hP) for h in hB),
                  batches_pairwise=sum(len(hB[i] & hB[j]) for i in range(NB) for j in range(i + 1, NB)), F_dup=NF - len(hF))
        print("SETS %s: F %d (seed %d) ; %d batches x (%d + xsep %d) seeds %d.. ; overlaps %s" % (
            arm, NF, R.SEED_F, NB, B, B, R.SEED_B0, ov), flush=True)
        if any(ov.values()):
            stop("OVERLAP (%s)" % arm)
        rec[arm] = []
        counts, negpt, fallbacks = {}, 0, 0
        for t in CADENCE:
            S = R.get(files, "states_%s/state_t%d.pt" % (arm, t))
            if S["t"] != t or S["arm"] != arm or S["loss"] != LOSS or S["names"] != NAMES:
                stop("state file of %s t=%d is not that state" % (arm, t))
            rows = state_readout(arm, t, S, XF, YF, XP, bats, a, (hF, hB, hP, train))
            if arm == "A2" and t in CHECK_T:
                readout_check(t, rows["th"], rows["mm"], rows)
            row = dict(t=t, alpha=rows["alpha"], alpha_se=rows["alpha_se"], gdag=rows["gdag"], coef=rows["coef"],
                       capped=rows["capped"], fallback=rows["fallback"], u_check=rows["u_check"], contrasts={},
                       J={n: float(v.mean()) for n, v in rows["z"].items()})
            fallbacks += rows["fallback"]
            print("STATE %s t=%d: alpha %.5g (SE_seq %.2g) ; g+ per batch %s ; J^ %s ; cap-set %s ; free-fit fallbacks %d" % (
                arm, t, rows["alpha"], rows["alpha_se"], rows["gdag"], " ".join("%s %.5g" % kv for kv in row["J"].items()),
                rows["capped"], rows["fallback"]))
            for name, zc in contrasts(rows, arm):
                e = bg.e12_crossed(zc)
                if not (math.isfinite(e["mean"]) and math.isfinite(e["se"])):
                    stop("non-finite contrast %s at t=%d of %s" % (name, t, arm))
                row["contrasts"][name] = e
                for suf, kse in ses:
                    c = counts.setdefault((name, suf), [0, 0])
                    c[0] += int(e["mean"] < 0 and -e["mean"] >= kse * e["se"])
                    c[1] += int(e["mean"] > 0 and e["mean"] >= kse * e["se"])
                print("  %-13s mean %+.5g SE %.3g" % (name, e["mean"], e["se"]))
            c = counts.setdefault(("alpha", ""), [0, 0])
            c[0] += int(rows["alpha"] + 2 * rows["alpha_se"] < 0)
            c[1] += int(rows["alpha"] - 2 * rows["alpha_se"] > 0)
            negpt += int(rows["alpha"] < 0)
            rec[arm].append(row)
        print("COUNTS %s over %d readouts (loss change contrasts: negative = the first-named lowers more; d01_05, d01_10 positive = "
              "the larger gain lowers more); free-fit fallbacks (cond > %.0e: free := same-sign) %d of %d batch cells" % (
                  arm, len(CADENCE), signfit.COND_MAX, fallbacks, NB * len(CADENCE)))
        for (name, suf), (neg, pos) in counts.items():
            key("n_%s_neg_%s%s" % (name, arm, suf), neg)
            key("n_%s_pos_%s%s" % (name, arm, suf), pos)
        key("n_alpha_negpt_%s" % arm, negpt)
        print("WALL %s %.0fs ; FLOPS %.4g [%s]" % (arm, time.time() - ta, sum(R.FL.values()),
                                                  " ".join("%s %.3g" % kv for kv in R.FL.items())))
        with open(os.path.join(out, "readout_%s.json" % arm), "w") as fh:
            json.dump(rec[arm], fh)
        R.cost_lines("readout " + arm)
        print("READOUT OK %s" % arm, flush=True)
    kp = os.path.join(out, "keys.txt")
    with open(kp, "w") as fh:
        fh.write("\n".join(keys) + "\n")
    print("KEYS %s md5 %s" % (kp, R.md5f(kp)))
    print("RUN DONE %.0fs ; label: 1 seed (5), preliminary" % (time.time() - t0), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
