#!/usr/bin/env python
"""mse_gap_onestep.py -- MSEgap rev 5.2 (contract active/inbox/2026-11-30_1445_active-admin_OH1v4-MSE-gain-gap-rev5.2.md, md5
090e6bf1...): the post-run steps of arms A and B.  Three subcommands; every output goes to a NEW path (refused if it exists).

  replay  B_JSON REF_JSON [KMAX]     B's read-only proof (contract "Pre-run"): every held-out point (k, h) of the replay equals the
                                     reference arm-1 run (bso_OH1_v4_mse/mse_s<seed>_a1.json, md5 pinned by the wrapper) to <= 1e-6
                                     relative, for every k <= KMAX (default: the replay's last k); also the per-step eta, eta*, rho^ and
                                     the gain fields' g, and the flops at each held-out point.  Exit 0 = REPLAY OK, 1 = REPLAY DIFFERS
                                     (B stops: no one-step test is run), 2 = refused.  Light: JSON only, no torch.
  sched   A_JSON SCHED_JSON          A's code-trace item: the logged per-step g of every tensor equals the schedule exactly (k = 2:
                                     g = 1, ppool's init; k >= 3: the file's value for the step's 50-step block); exit 0/1.  JSON only.
  onestep STATES_DIR OUT_DIR [K,...] B's one-step tests at the saved shared states (needs YDEV, YSEED, YLOSS=mse as oh1.py; device as
                                     the run).  Per state k and direction u in {u1 (arm 1's, taken), u_c (the shadow const memory's)}:
      rho^(u)   the cap's estimate as arm 1 computes it (oh1.py, capset=pool): one order-kR series along u on step k's xsep set and
                on the fixed 256 pool, per-order squared 2-norms added (the union), rho^_kR2 and rho^_kR by the root test (rootR.py).
                A root-test ESTIMATE, never R.  For u1 it must reproduce the logged rho^ (printed; a difference > 1e-6 relative is
                flagged NOTSAME)
      eta*(u)   O4's scale -a_1/u^T G u by one jvp on step k's xsep sequences (oh1.py's eta=jvp, xfit, xsep; ashr 0), the run's own
                estimate.  For u1 it must reproduce the logged eta* (flagged as above).  E11 (ESTIMATORS, [exact for Phi_1; truncation:
                order 1, R dropped]) gives the order-1 decrease at eta* as 1/2 d'Gd cos^2_G(u, d): CITED, not measured here
      (i)       eta_i = sign(eta*) min(|eta*|, rcap rho^_kR(u)): O4's scale with the run's two-sided cap (cap-set when it binds, at
                0.999 rho^_32, a labelled guard on the estimate); for u1 this is the step arm 1 took
      (ii)      eta_ii = the line optimum of the REAL loss along u on [0, rcap rho^_kR(u)], searched on the 256 pool (seed 6060 + seed,
                disjoint from the 1024 scoring pool, checked by the hash lists): 25 evenly spaced points (0 and the end included),
                then 25 golden-section steps on the bracket around the best point; the best evaluated point is taken; "cap-set" when
                the best grid point is the end.  A one-direction stand-in (ESTIMATORS E7): not the best step, not the room in R
      score     held-out one-step change L(theta + eta u) - L(theta) on the 1024 pool (seed 16060 + seed), per sequence, mean and SE
                (sd / sqrt(1024)); paired difference u_c - u1 at (i) and at (ii) with its SE.  Negative = decrease
      g*_W      MEMORY_GAIN §10 Theorem 5W (merged f7ce376), §5 plug-in per tensor: sum_q (nu_q^2 - sig2_q) / lam_q over
                sum_q nu_q^2 / lam_q on lam_q > tol (the code's pinv tolerance), against Theorem 5's S-weighted plug-in
                1 - sum sig2 / sum nu^2 (= ppool's g^hat at that step), arm 1's g and the shadow's 0.1.  [plug-in; truncation:
                order 1, R dropped, kernel at theta, W = G~+ diagonal in SOAP's basis (lambda^ for G); one scalar gain per tensor;
                the bench claims of §10.4(b) are hypotheses]
"""
import hashlib
import json
import math
import os
import sys

REL = 1e-6


def _md5(path):
    with open(path, "rb") as fh:
        return hashlib.md5(fh.read()).hexdigest()


def _rel(a, b):
    if a == b or (a != a and b != b):                 # equal, or both nan (e.g. k = 1, SOAP's skipped first step)
        return 0.0
    if not (a == a and b == b):
        return float("inf")
    return abs(a - b) / max(abs(a), abs(b), 1e-300)


def _new(path):
    if os.path.exists(path):
        sys.exit("mse_gap_onestep.py: %s exists; never overwritten" % path)


def replay(bj, rj, kmax=None):
    B, R = json.load(open(bj))["res"], json.load(open(rj))["res"]
    if len(B) != 1 or len(R) != 1:
        print("REPLAY refused: one arm per file expected")
        return 2
    b, r = B[0], R[0]
    ka = {kk: vv for kk, vv in b["arm"].items() if kk not in ("shadowc", "save", "kstop")}
    if ka != r["arm"]:
        print("REPLAY refused: the replay's arm without shadowc/save/kstop is not the reference arm\n  %s\n  %s" % (ka, r["arm"]))
        return 2
    kmax = kmax or max(k for k, _, _ in b["hl"])
    hb, hr = {k: (f, h) for k, f, h in b["hl"]}, {k: (f, h) for k, f, h in r["hl"]}
    ks = sorted(k for k in hb if k <= kmax)
    worst, bad = 0.0, []
    for k in ks:
        if k not in hr:
            bad.append("k=%d missing in the reference" % k)
            continue
        e = _rel(hb[k][1], hr[k][1])
        worst = max(worst, e)
        if e > REL:
            bad.append("held k=%d %.10g vs %.10g (rel %.3g)" % (k, hb[k][1], hr[k][1], e))
        if _rel(hb[k][0], hr[k][0]) > REL:
            bad.append("flops k=%d %.10g vs %.10g" % (k, hb[k][0], hr[k][0]))
    sb = {s["k"]: s for s in b["info"]["steps_log"]}
    sr = {s["k"]: s for s in r["info"]["steps_log"]}
    gi = r["info"]["schema"]["gain"].index("g")
    ws = 0.0
    for k in sorted(kk for kk in sb if kk <= kmax):
        for f in ("eta", "eta_star", "rho24", "rho32"):
            if f in sb[k] and f in sr.get(k, {}):
                e = _rel(sb[k][f], sr[k][f])
                ws = max(ws, e if math.isfinite(e) else 0.0)
                if e > REL:
                    bad.append("step k=%d %s %.10g vs %.10g" % (k, f, sb[k][f], sr[k][f]))
        for t, v in sb[k].get("gain", {}).items():
            e = _rel(v[gi], sr[k]["gain"][t][gi])
            if e > REL:
                bad.append("step k=%d gain %s g %.10g vs %.10g" % (k, t, v[gi], sr[k]["gain"][t][gi]))
    print("REPLAY %s vs %s (md5 %s): %d held-out points k <= %d ; worst relative difference held %.3g, per-step eta/eta*/rho %.3g ; "
          "differences > %g: %d" % (bj, rj, _md5(rj), len(ks), kmax, worst, ws, REL, len(bad)))
    for x in bad[:20]:
        print("  DIFF " + x)
    print("REPLAY OK" if not bad and ks else "REPLAY DIFFERS")
    return 0 if (not bad and ks) else 1


def sched(aj, sj):
    A = json.load(open(aj))["res"]
    S = json.load(open(sj))
    a = A[0]
    names = a["info"]["schema"]["tensors"]
    GF = a["info"]["schema"]["gain"]
    gi = GF.index("g")
    BL = S["block_len"]
    n, bad = 0, []
    for s in a["info"]["steps_log"]:
        k = s["k"]
        for t in names:
            if t not in s["gain"]:
                if k > 1:
                    bad.append("k=%d %s: no gain logged" % (k, t))
                continue
            want = 1.0 if k == 2 else S["g"][t][(k - 1) // BL]
            n += 1
            if s["gain"][t][gi] != want:
                bad.append("k=%d %s: logged g %r, schedule %r" % (k, t, s["gain"][t][gi], want))
    print("SCHED CHECK %s against %s (md5 %s): %d tensor-steps ; logged g == schedule exactly (k = 2: 1): %s"
          % (aj, sj, _md5(sj), n, "yes" if not bad else "NO (%d)" % len(bad)))
    for x in bad[:20]:
        print("  DIFF " + x)
    return 0 if not bad else 1


def onestep(sdir, odir, ks=None):
    import torch
    from torch.func import jvp
    import oh1                                        # the run's own helpers (device pin, pool_norms, series_flops, resid0)
    ys, series, rootR = oh1.ys, oh1.series, oh1.rootR
    torch.set_num_threads(int(os.environ.get("OMP_NUM_THREADS", "2")))
    if oh1.LOSS != "mse":
        sys.exit("mse_gap_onestep.py: YLOSS must be mse")
    _new(odir)
    DEV = oh1.DEV
    P = torch.load(os.path.join(sdir, "pools.pt"))
    if P["seed"] != ys.SEED:
        sys.exit("mse_gap_onestep.py: pools.pt seed %d, YSEED %d" % (P["seed"], ys.SEED))
    hp = hashlib.md5("".join(oh1.seq_hashes(P["xp"])).encode()).hexdigest()
    hc = hashlib.md5("".join(oh1.seq_hashes(P["x1k"])).encode()).hexdigest()
    ov = len(set(oh1.seq_hashes(P["xp"])) & set(oh1.seq_hashes(P["x1k"])))
    print("POOLS line-search pool %d seqs (seed %d) hash-list md5 %s (saved %s) ; scoring pool %d seqs (seed %d) %s (saved %s) ; "
          "overlap %d" % (P["xp"].shape[0], P["seed_pool"], hp, P["hash_pool"], P["x1k"].shape[0], P["seed_check"], hc, P["hash_check"], ov))
    if hp != P["hash_pool"] or hc != P["hash_check"] or ov:
        sys.exit("mse_gap_onestep.py: STOP: pools differ from the run's hash lists or overlap")
    XP = (P["xp"].to(DEV), P["yp"].to(DEV))
    XS = (P["x1k"].to(DEV), P["y1k"].to(DEV))
    files = sorted((f for f in os.listdir(sdir) if f.startswith("state_k") and f.endswith(".pt")), key=lambda f: int(f[7:-3]))
    if ks:
        files = [f for f in files if int(f[7:-3]) in ks]
    F = oh1.F_FWD
    fl = dict(series=0.0, jvp=0.0, line=0.0, score=0.0)
    os.makedirs(odir)
    out = dict(states_dir=sdir, pools=dict(hash_pool=hp, hash_check=hc, overlap=ov), states=[],
               labels=dict(rho="root-test ESTIMATE on the 256 pool + step k's xsep set (union), never R",
                           i="O4's eta* (jvp on the xsep set) with the run's two-sided cap at rcap rho^_kR(u); E11 gives its order-1 "
                             "decrease (cited, not measured)",
                           ii="line optimum of the real loss on [0, rcap rho^_kR(u)] searched on the 256 pool; a one-direction "
                              "stand-in (E7), not the best step",
                           score="held-out change on the 1024 pool, per-sequence mean and SE; negative = decrease",
                           gstarW="MEMORY_GAIN §10 Theorem 5W §5 plug-in, [plug-in; order 1, R dropped, kernel at theta, W = G~+ diag "
                                  "in SOAP's basis]; bench claims hypotheses (§10.4(b))"))

    def held_seq(pd, X):
        with torch.no_grad():
            z = ys.fwd(pd, X[0])
            return 0.5 * ((z - X[1]) ** 2).sum(-1).mean(-1)

    for f in files:
        S = torch.load(os.path.join(sdir, f))
        k, names = S["k"], S["names"]
        th = {nm: S["theta"][nm].to(DEV) for nm in names}
        at = lambda u, e: {nm: (th[nm] + e * u[nm]).detach() for nm in names}
        xe, ye = S["xe"].to(DEV), S["ye"].to(DEV)
        h0 = held_seq(th, XS)
        fl["score"] += F * XS[0].shape[0] / ys.B          # h0 on the scoring pool (one forward)
        rec = dict(k=k, file=f, md5=_md5(os.path.join(sdir, f)), h0=float(h0.mean()), dirs={})
        for dn in ("u1", "uc"):
            u = {nm: S[dn][nm].to(DEV) for nm in names}
            p64 = {nm: th[nm].double() for nm in names}
            u64 = {nm: u[nm].double() for nm in names}
            with torch.no_grad():                         # the cap's estimate, as oh1.py (capset=pool)
                zR, _ = series.taylor(p64, u64, xe, S["kR"])
                Rx = rootR.radius(torch.stack(zR))
                nx2 = rootR.norms(torch.stack(zR))            # rho_fix: per-order norms, not squared (oh1.pool_norms likewise)
                ns2P = oh1.pool_norms(p64, u64, XP[0], S["kR"])
                nu2 = oh1._nadd(ns2P, nx2)                    # the union's per-order norms, overflow-safe
                k2 = S["kR2"] + 1
                r24, r32 = rootR.radius_from_norms(nu2[:k2]), rootR.radius_from_norms(nu2)
            fl["series"] += oh1.series_flops(S["kR"], xe.shape[0] / ys.B) + oh1.series_flops(S["kR"], XP[0].shape[0] / ys.B)
            nj = min(S["jsub"], xe.shape[0])               # O4's eta* on the xsep sequences, as oh1.py (eta=jvp, xfit, xsep)
            xj, yj = xe[:nj], ye[:nj]
            z_, dz_ = jvp(lambda q_: ys.fwd(q_, xj), (th,), (u,))
            N_ = z_.shape[0] * z_.shape[1]
            den = float((dz_ ** 2).sum()) / N_
            a1h = float((oh1.resid0(z_, yj) * dz_).sum()) / N_
            es = -a1h / den if den > 0 else 0.0
            fl["jvp"] += 3 * F * nj / ys.B
            top = S["rcap"] * r32 if math.isfinite(r32) else float("inf")
            eta_i = math.copysign(min(abs(es), top), es)
            cap_i = int(abs(es) > top)
            Lp = lambda e: float(ys.loss_fn(ys.fwd(at(u, e), XP[0]), XP[1]))    # the real loss on the 256 pool
            ne = [0]

            def ev(e):
                ne[0] += 1
                with torch.no_grad():
                    v = Lp(e)
                return v if math.isfinite(v) else float("inf")
            if math.isfinite(top):
                grid = [top * j / 24 for j in range(25)]
                vals = [ev(e) for e in grid]
                j = min(range(25), key=lambda i: vals[i])
                pts = list(zip(grid, vals))
                lo, hi = grid[max(j - 1, 0)], grid[min(j + 1, 24)]
                for _ in range(25):
                    m1, m2 = lo + 0.382 * (hi - lo), lo + 0.618 * (hi - lo)
                    f1, f2 = ev(m1), ev(m2)
                    pts += [(m1, f1), (m2, f2)]
                    if f1 < f2:
                        hi = m2
                    else:
                        lo = m1
                eta_ii, Lii = min(pts, key=lambda q: q[1])
                edge = int(j == 24)
            else:
                eta_ii, Lii, edge = float("nan"), float("nan"), -1
            fl["line"] += ne[0] * F * XP[0].shape[0] / ys.B
            di = held_seq(at(u, eta_i), XS) - h0
            dii = held_seq(at(u, eta_ii), XS) - h0 if eta_ii == eta_ii else torch.full_like(h0, float("nan"))
            fl["score"] += 2 * F * XS[0].shape[0] / ys.B
            n_ = h0.numel()
            se = lambda d: float(d.std(unbiased=True)) / math.sqrt(n_)
            rec["dirs"][dn] = dict(rho24=r24, rho32=r32, rho32_xsep=Rx, eta_star=es, eta_i=eta_i, cap_i=cap_i, eta_ii=eta_ii,
                                   edge_ii=edge, Lpool_ii=Lii, line_evals=ne[0], dh_i=float(di.mean()), se_i=se(di),
                                   dh_ii=float(dii.mean()), se_ii=se(dii), seq_dh_i=[float(x) for x in di],
                                   seq_dh_ii=[float(x) for x in dii])
        d1, dc = rec["dirs"]["u1"], rec["dirs"]["uc"]
        chk = dict(rho24=_rel(d1["rho24"], S["rho24"]), rho32=_rel(d1["rho32"], S["rho32"]), eta_star=_rel(d1["eta_star"], S["eta_star"]),
                   eta_i_vs_taken=_rel(d1["eta_i"], S["eta"]))
        rec["u1_reproduces_logged"] = chk
        for which in ("i", "ii"):
            dd = torch.tensor(dc["seq_dh_" + which]) - torch.tensor(d1["seq_dh_" + which])
            rec["paired_" + which] = dict(mean=float(dd.mean()), se=float(dd.std(unbiased=True)) / math.sqrt(dd.numel()))
        gw = {}                                            # Theorem 5W §5 plug-in per tensor
        for nm, shp in zip(names, S["shapes"]):
            bq = S["basis"][nm]
            if not all(kk in bq for kk in ("nu", "sig2q", "lam")):
                gw[nm] = None
                continue
            nu2q, s2q, lam = bq["nu"].double() ** 2, bq["sig2q"].double(), bq["lam"].double()
            tol = max(shp) * torch.finfo(bq["lam"].dtype).eps * float(lam.max())
            msk = lam > tol
            wq = torch.where(msk, 1 / lam.clamp_min(1e-300), torch.zeros_like(lam))
            num, den_ = float(((nu2q - s2q) * wq).sum()), float((nu2q * wq).sum())
            gw[nm] = dict(gstarW=num / den_ if den_ > 0 else float("nan"),
                          ghatS=1 - float(s2q.sum()) / float(nu2q.sum()) if float(nu2q.sum()) > 0 else float("nan"),
                          g_arm1=S["chi"][nm], g_shadow=S["g_shadow"], frac_null=float((~msk).double().mean()),
                          Snu=float(nu2q.sum()))
        rec["gstarW"] = gw
        out["states"].append(rec)
        print("STATE k=%d (%s md5 %s) h0 %.6g ; u1 reproduces the logged rho^24 %.2g rho^32 %.2g eta* %.2g (rel) and the taken eta %.2g%s"
              % (k, f, rec["md5"], rec["h0"], chk["rho24"], chk["rho32"], chk["eta_star"], chk["eta_i_vs_taken"],
                 "" if max(chk.values()) <= REL else "  NOTSAME"))
        for dn in ("u1", "uc"):
            d = rec["dirs"][dn]
            print("  %-2s rho^24 %.4g rho^32 %.4g (xsep alone %.4g) ; eta* %.4g ; (i) eta %.4g%s dh %.5g (SE %.2g) ; (ii) eta %.4g%s dh %.5g "
                  "(SE %.2g) ; 256-pool line evals %d" % (dn, d["rho24"], d["rho32"], d["rho32_xsep"], d["eta_star"], d["eta_i"],
                                                         " cap-set" if d["cap_i"] else "", d["dh_i"], d["se_i"], d["eta_ii"],
                                                         " cap-set" if d["edge_ii"] == 1 else "", d["dh_ii"], d["se_ii"], d["line_evals"]))
        print("  paired u_c - u1 (1024 pool): (i) %.5g (SE %.2g) ; (ii) %.5g (SE %.2g) ; negative = u_c decreases more"
              % (rec["paired_i"]["mean"], rec["paired_i"]["se"], rec["paired_ii"]["mean"], rec["paired_ii"]["se"]))
        print("  g*_W plug-in (Theorem 5W §5) | g^_S (Theorem 5 plug-in) | arm 1 g | shadow : " + " ; ".join(
            "%s %.3f|%.3f|%.3f|%.2f" % (nm, v["gstarW"], v["ghatS"], v["g_arm1"], v["g_shadow"]) for nm, v in gw.items() if v))
    tot = sum(fl.values())
    out["flops"] = dict(parts=fl, total=tot, F_FWD=F, note="series_flops convention (oh1.py); forwards on n sequences = n/B F")
    print("FLOPS one-step tests: %.3g (%.0f F) ; parts %s" % (tot, tot / F, " ".join("%s %.0fF" % (kk, v / F) for kk, v in fl.items())))
    with open(os.path.join(odir, "onestep.json.tmp"), "w") as fh:
        json.dump(out, fh)
    os.replace(os.path.join(odir, "onestep.json.tmp"), os.path.join(odir, "onestep.json"))
    bad = [r["k"] for r in out["states"] if max(r["u1_reproduces_logged"].values()) > REL]
    print("ONESTEP DONE %s ; states %d ; u1 reproduces the logged values at every state: %s"
          % (os.path.join(odir, "onestep.json"), len(out["states"]), "yes" if not bad else "NO (k %s)" % bad))
    return 0 if not bad else 1


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    cmd, args = sys.argv[1], sys.argv[2:]
    if cmd == "replay" and len(args) in (2, 3):
        sys.exit(replay(args[0], args[1], int(args[2]) if len(args) == 3 else None))
    if cmd == "sched" and len(args) == 2:
        sys.exit(sched(args[0], args[1]))
    if cmd == "onestep" and len(args) in (2, 3):
        sys.exit(onestep(args[0], args[1], [int(x) for x in args[2].split(",")] if len(args) == 3 else None))
    sys.exit(__doc__)


if __name__ == "__main__":
    main()
