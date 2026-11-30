#!/usr/bin/env python
"""oh1v4_summary.py -- OH1 v4's after-run tables (contract active/inbox/2026-11-30_OH1-v4-rev3.1.md, md5 8a2fa97a...).
Usage: oh1v4_summary.py <loss>_s<seed>_a<arm>.json ...   (oh1.py outputs with plog=1; one arm per file, as run_oh1.sh ARMSET=v4)

Prints, per arm, seed and phase (k <= 100, 100 < k <= 300, k > 300):
  - end/floor at step K and at published SOAP's flops (run_soap's count, the same series_flops convention, as a stand-in), F/step
    and its parts, the stored state (weight-sized vectors; diagnostic state separately);
  - the bind frequency at both orders (cap-set at 0.999 rho^_32) and the classification table (E10 item 5; nothing is "inside R");
  - ppool: the energy-weighted g_t, T*, |gdot| and the bound eps/|gdot| - 1 (reported, not used), the eps-bounds check, N^_eff,
    v^_pool, the 4th-order cross-moment ratio, kappa^_u, the pi1 shadow's regime, the chi^ shadow quantiles; block-bootstrap SEs
    over steps for gdot, v_pool and N_eff (block BLK steps, NBOOT resamples; disclosed settings); every one an ESTIMATE;
  - the late-phase readout: the ratio to the one-direction line optimum inside 0.999 rho^ at both orders (a stand-in denominator,
    not the room in R, not the best step), its bootstrap SE over F1c's held-out sequences, the cap-set fraction;
  - the paired arm-1 - arm-2 end/floor difference over seeds with its SE (n - 1 dof) and the 2-SE reading (fact-based; interim and
    conditional; never read against MEMORY_GAIN);
  - the pre-run check lines (contract): late g_t against arm 9's 0.033-0.270 and F5's 0.046-0.224 (CE) with the bounded offset and
    sd sqrt(v_pool/T); g_t >= 0.4 flagged; the pi1-shadow chi^ against 0.41-0.58 (dev 0.45-0.52); arm 3's per-step gain against
    ppool's at the same steps with the clip-floor bounds (ERRATA T1: no coupling term).
"""
import json
import math
import os
import re
import sys

import numpy as np

BLK, NBOOT, RNG = 25, 200, np.random.default_rng(12345)   # disclosed bootstrap settings
PH = [("k<=100", 0, 100), ("100<k<=300", 100, 300), ("k>300", 300, 10 ** 9)]


def f4(x):
    return "nan" if x is None or not np.isfinite(x) else ("%.4g" % x)


def q(xs, p):
    xs = [x for x in xs if x is not None and np.isfinite(x)]
    return float(np.quantile(xs, p)) if xs else float("nan")


def soap_flops(K, shapes, F):
    """run_soap's count (bso.py), in units of F_FWD: 3 F + 4 rotations per step, eigenbases at k = 1 and every 10 steps"""
    rot = lambda s: (2 * s[0] * s[0] * s[1] + 2 * s[0] * s[1] * s[1]) if len(s) == 2 else 0
    tot = 0.0
    for k in range(1, K + 1):
        tot += 3 * F + sum(4 * rot(s) for s in shapes)
        if k == 1 or k % 10 == 0:
            tot += sum((10 if k == 1 else 4) * (s[0] ** 3 + s[1] ** 3) for s in shapes if len(s) == 2)
    return tot


def interp(hl, Fx):
    for (k0, f0, h0), (k1, f1, h1) in zip(hl, hl[1:]):
        if f0 <= Fx <= f1:
            return h0 + (h1 - h0) * (Fx - f0) / (f1 - f0)
    return float("nan")


def blocks(n):
    nb = max(1, n // BLK)
    return [list(range(i * BLK, min((i + 1) * BLK, n))) for i in range(nb)]


def boot_se(fn, n):
    """moving-block bootstrap over steps (non-overlapping blocks of BLK, resampled with replacement)"""
    bl = blocks(n)
    if n < 2 * BLK:
        return float("nan")
    vals = []
    for _ in range(NBOOT):
        idx = [j for b in RNG.integers(0, len(bl), len(bl)) for j in bl[b]]
        v = fn(idx)
        if np.isfinite(v):
            vals.append(v)
    return float(np.std(vals, ddof=1)) if len(vals) > 2 else float("nan")


def slope(y):
    y = np.asarray(y, float)
    ok = np.isfinite(y)
    if ok.sum() < 2:
        return float("nan")
    x = np.arange(len(y))[ok]
    return float(np.polyfit(x, y[ok], 1)[0])


def main(files):
    runs = []
    for f in files:
        m = re.search(r"_s(\d+)_a(\d+)\.json$", os.path.basename(f))
        J = json.load(open(f))
        for r in J["res"]:
            if "steps_log" not in r["info"]:
                continue
            runs.append(dict(f=f, seed=int(m.group(1)) if m else -1, arm=int(m.group(2)) if m else -1, J=J, r=r))
    if not runs:
        print("no v4 runs (plog=1) in the files")
        return
    J0 = runs[0]["J"]
    F = J0["F"]
    print("files: %d ; floor %.4f ; F_FWD %.4g ; bootstrap: blocks of %d steps, %d resamples ; phases %s" % (
        len(runs), J0["floor"], F, BLK, NBOOT, ", ".join(p[0] for p in PH)))
    endp = {}
    gain_by = {}
    for R in sorted(runs, key=lambda x: (x["arm"], x["seed"])):
        r, info = R["r"], R["r"]["info"]
        sl, sch = info["steps_log"], info["schema"]
        K = sl[-1]["k"] if sl else 0
        fs = (sl[-1]["flops"] / F / max(len(sl), 1)) if sl else float("nan")
        endp[(R["arm"], R["seed"])] = r["end"]
        Fs = soap_flops(K, sch["shapes"], F)                # published SOAP's total over K steps, run_soap's count (not rerun)
        es = interp([(0, 0.0, info["h_init"])] + [tuple(h) for h in r["hl"]], Fs) / R["J"]["floor"]   # linear in flops between evals
        print("\n== arm %d seed %d gain=%s ; end/floor %.4f at step %d ; at SOAP's flops (%.3g = %.2f F/step x %d; stand-in) %s ; "
              "F/step %.1f (series_flops convention) ; state %dP + %dP diagnostic" % (
                  R["arm"], R["seed"], r["arm"].get("gain"), r["end"], K, Fs, Fs / F / K, K,
                  f4(es), fs, r["mem"], info["mem_diag"]))
        print("   F/step parts: " + " ".join("%s %.1f" % (k, v / F / max(len(sl), 1)) for k, v in info["flops_parts"].items()))
        if info["nonfinite"]:
            print("   NONFINITE: %s ; first %s ; class %s" % (info["nonfinite"]["where"], info["nonfinite"]["first"],
                                                            info["nonfinite"]["cls"]))
        for rr in info["rises"]:
            print("   RISE %d->%d held %.4f -> %.4f : %s" % (rr["k0"], rr["k1"], rr["h0"], rr["h1"], rr["label"]))
        gf = sch["gain"]
        for nm, lo, hi in PH:
            ss = [s for s in sl if lo < s["k"] <= hi and s["k"] > 1]
            if not ss:
                continue
            n = len(ss)
            b32, b24 = sum(s["bind32"] for s in ss), sum(s["bind24"] for s in ss)
            nl, nu = sum(s["cls"] == "L" for s in ss), sum(s["cls"] == "U" for s in ss)
            pl = [s for s in ss if "rho24_p" in s]
            print("   [%s] %d steps ; bind32 %.3f bind24 %.3f (cap-set at 0.999 rho^_32) ; class: left the estimate %d, "
                  "unclassified (inside the root-test estimates at K=24/32) %d ; pool checks %d: left pool estimate %d, "
                  "rho32_p/rho32 median %s" % (nm, n, b32 / n, b24 / n, nl, nu, len(pl),
                                                sum(s.get("left24_p", 0) or s.get("left32_p", 0) for s in pl),
                                                f4(q([s["rho32_p"] / s["rho32"] for s in pl], 0.5))))
            lt = [s for s in pl if "ratio32" in s]
            for Kc in (24, 32):
                rs = [s for s in lt if np.isfinite(s["ratio%d" % Kc])]
                if rs:
                    def ratio_boot(Kc=Kc, rs=rs):
                        out = []
                        for _ in range(NBOOT):
                            vv = []
                            for s in rs:
                                a_, b_ = np.asarray(s["seq_dh_taken"]), np.asarray(s["seq_dh_opt%d" % Kc])
                                ii = RNG.integers(0, len(a_), len(a_))
                                d_ = b_[ii].mean()
                                vv.append(a_[ii].mean() / d_ if d_ != 0 else np.nan)
                            out.append(np.nanmean(vv))
                        return float(np.nanstd(out, ddof=1))
                    print("      late readout K=%d: ratio to the line optimum (stand-in denominator) mean %s median %s "
                          "(bootstrap SE over held-out sequences %s; %d checks) ; cap-set (edge) %d of %d" % (
                              Kc, f4(np.mean([s["ratio%d" % Kc] for s in rs])), f4(q([s["ratio%d" % Kc] for s in rs], 0.5)),
                              f4(ratio_boot()), len(rs), sum(s["edge%d" % Kc] == 1 for s in rs), len(rs)))
            gew = [s["g_ew"] for s in ss]
            print("      gain used, energy-weighted over tensors: median %s (5-95%%: %s-%s)" % (
                f4(q(gew, .5)), f4(q(gew, .05)), f4(q(gew, .95))))
            gain_by.setdefault((R["arm"], R["seed"]), {})[nm] = {s["k"]: s["g_ew"] for s in ss}
            if r["arm"].get("gain") != "ppool":
                continue
            per = {}
            for tn in sch["tensors"]:
                rows = [dict(zip(gf, s["gain"][tn])) for s in ss if tn in s.get("gain", {})]
                if len(rows) < 2:
                    continue
                gh = [d["ghat"] for d in rows]
                gwv = [d["gw"] for d in rows]
                vh = np.nanmedian([d["vhat"] for d in rows])
                ix = np.arange(len(rows))
                se_gd = boot_se(lambda i: slope([gwv[j] for j in sorted(i)]), len(rows))
                se_vp = boot_se(lambda i: float(np.nanvar([gh[j] for j in i], ddof=1)), len(rows))
                se_ne = boot_se(lambda i: vh / float(np.nanvar([gh[j] for j in i], ddof=1)), len(rows))
                lw = 1 - sum(d["sig2"] for d in rows) / sum(d["nu2"] for d in rows)   # long-window reference over the phase
                per[tn] = dict(Tstar=q([d["Tstar"] for d in rows], .5), gdot=q([abs(d["gdot"]) for d in rows], .5),
                               Thi=q([d["Thi"] for d in rows], .5), Tlo=q([d["Tlo"] for d in rows], .5),
                               eps=np.nanmean([d["epsmet"] for d in rows]), Neff=q([d["Neff"] for d in rows], .5),
                               vpool=q([d["vpool"] for d in rows], .5), xm4=q([d["xm4"] for d in rows], .5),
                               kap=q([d["kap_u"] for d in rows], .5), g=q([d["g"] for d in rows], .5),
                               w_g=q([d["w"] - d["g"] for d in rows], .5),
                               pi1reg=np.mean([(d["pi1_kap_n"] in (0.0, 1.0)) for d in rows]), pi1chi=q([d["pi1_chi"] for d in rows], .5),
                               chi50=q([d["chi_q50"] for d in rows], .5), chi05=q([d["chi_q05"] for d in rows], .5),
                               chi95=q([d["chi_q95"] for d in rows], .5), f0=np.mean([d["chi_f0"] for d in rows]),
                               f1=np.mean([d["chi_f1"] for d in rows]), clipb=q([d["clipb"] for d in rows], .5),
                               bias_lw=float(np.nanmean([d["gw"] for d in rows])) - lw,
                               se_gd=se_gd, se_vp=se_vp, se_ne=se_ne)
            if not per:
                continue
            print("      ppool per tensor (medians over the phase; ESTIMATES, plug-in):")
            print("      %-8s %7s %8s %8s %8s %5s %7s %8s %6s %6s %6s %7s %6s %6s %16s %6s %6s %8s %8s %8s %8s" % (
                "tensor", "g", "T*", "|gdot|", "eps/|gd|-1", "epsOK", "Neff", "vpool", "xm4", "kap_u", "w-g", "clipb", "pi1{0,1}",
                "pi1chi", "chi^ 5/50/95", "f0", "f1", "bias_lw", "SEgdot", "SEvpool", "SENeff"))
            for tn, d in per.items():
                print("      %-8s %7s %8s %8s %8s %5.2f %7s %8s %6s %6s %6s %7s %6.2f %6s %16s %6.2f %6.2f %8s %8s %8s %8s" % (
                    tn, f4(d["g"]), f4(d["Tstar"]), f4(d["gdot"]), f4(d["Thi"]), d["eps"], f4(d["Neff"]), f4(d["vpool"]),
                    f4(d["xm4"]), f4(d["kap"]), f4(d["w_g"]), f4(d["clipb"]), d["pi1reg"], f4(d["pi1chi"]),
                    "%s/%s/%s" % (f4(d["chi05"]), f4(d["chi50"]), f4(d["chi95"])), d["f0"], d["f1"], f4(d["bias_lw"]),
                    f4(d["se_gd"]), f4(d["se_vp"]), f4(d["se_ne"])))
            vps = [d["vpool"] for d in per.values()]
            Ts = [d["Tstar"] for d in per.values()]
            print("      PRE-RUN CHECK [%s]: energy-weighted g_t median %s against arm 9's 0.033-0.270 and F5's 0.046-0.224 (CE), "
                  "shifted down by up to 1/2 sqrt(v_pool) (1-T^-1/2) (ERRATA T1: clip floors only; here median 1/2 sqrt(v_pool) "
                  "%s), sd sqrt(v_pool/T) median %s ; g_t >= 0.4 on %d steps %s" % (
                      nm, f4(q(gew, .5)), f4(0.5 * math.sqrt(q(vps, .5))) if np.isfinite(q(vps, .5)) else "nan",
                      f4(q([math.sqrt(v / t) for v, t in zip(vps, Ts) if np.isfinite(v) and np.isfinite(t) and t > 0], .5)),
                      sum(g >= 0.4 for g in gew if np.isfinite(g)), "(INVESTIGATE before the runs)" if any(
                          np.isfinite(g) and g >= 0.4 for g in gew) else ""))
            print("      PRE-RUN CHECK [%s]: pi1-shadow chi^ median %s against pi1's 0.41-0.58 (dev runs 0.45-0.52, FLAG-4); "
                  "pi1 kappa in {0,1} on %.2f of tensor-steps (Proposition 2's regimes, [checked, not proved])" % (
                      nm, f4(q([d["pi1chi"] for d in per.values()], .5)), np.mean([d["pi1reg"] for d in per.values()])))
            print("      THEORY CHECKS (plug-in, numbers): clip bias bound 1/2 sqrt(v_pool/T*) median %s (prediction "
                  "0.002-0.04) ; corrected-estimator bias against the phase's long-window reference median %s (prediction "
                  "< 1e-3 under its plug-in sd)" % (f4(q([d["clipb"] for d in per.values()], .5)),
                                                    f4(q([d["bias_lw"] for d in per.values()], .5))))
    # arm 3 against arm 1, per-step gain at the same steps (seed 5)
    for nm, _, _ in PH:
        a1, a3 = gain_by.get((1, 5), {}).get(nm), gain_by.get((3, 5), {}).get(nm)
        if a1 and a3:
            d = [a3[k] - a1[k] for k in a1 if k in a3 and np.isfinite(a1[k]) and np.isfinite(a3[k])]
            print("\nARM 3 - ARM 1 per-step energy-weighted gain [%s], seed 5: median %s (5-95%%: %s-%s), %d steps; bounded only "
                  "by the clip floors (ppool <= 1/2 sqrt(v_pool/T), per-step pool <= 1/2 sqrt(v_pool), Proposition 6; ERRATA T1). "
                  "Confound: arm 3 two-halves noise reading, arm 1 the 31-dof xsep reading" % (
                      nm, f4(q(d, .5)), f4(q(d, .05)), f4(q(d, .95)), len(d)))
    # paired arm 1 - arm 2 over seeds
    seeds = sorted({s for (a_, s) in endp if a_ == 1} & {s for (a_, s) in endp if a_ == 2})
    if seeds:
        d = np.array([endp[(1, s)] - endp[(2, s)] for s in seeds])
        se = float(np.std(d, ddof=1) / math.sqrt(len(d))) if len(d) > 1 else float("nan")
        rd = "not resolved (fewer than 2 seeds)" if not np.isfinite(se) else (
            "(a) arm 1 below arm 2 by more than 2 paired SE" if d.mean() < -2 * se else
            "(c) arm 1 above arm 2 by more than 2 paired SE: a finding to explain (R-H2b order)" if d.mean() > 2 * se else
            "(b) within 2 paired SE: the end loss does not resolve the gain choice at this design")
        print("\nPAIRED arm 1 - arm 2 end/floor over seeds %s: %s ; mean %s, SE %s (%d dof) -> %s.  Fact-based; interim and "
              "conditional on SOAP's constants, lamavg = pi1, gne 2, jsub 32, the 0.999 guard, the root-test estimate and "
              "beta1 = 0.9 as the control; never read against MEMORY_GAIN (BEST_STEP §8 L191)" % (
                  seeds, " ".join("%+.4f" % x for x in d), f4(d.mean()), f4(se), len(d) - 1, rd))


if __name__ == "__main__":
    main(sys.argv[1:])
