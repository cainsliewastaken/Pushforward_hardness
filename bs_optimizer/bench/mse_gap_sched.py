#!/usr/bin/env python
"""mse_gap_sched.py -- MSEgap rev 5.2 arm A (contract active/inbox/2026-11-30_1445_active-admin_OH1v4-MSE-gain-gap-rev5.2.md, md5
090e6bf1...): the fixed per-tensor gain schedule read by oh1.py gain='sched', built read-only from arm 1's logged per-step gain field g.

Usage: mse_gap_sched.py ARM1_JSON SEED OUT_JSON [--stat hybrid|median|nu2mean]
  ARM1_JSON  bso_OH1_v4_mse/mse_s<SEED>_a1.json (gain=ppool, capset=pool; one arm in res)
  OUT_JSON   bench/mse_gap_sched_s<SEED>.json (refused if it exists: never overwritten)

Source of g: res[0].info.steps_log[k].gain[<tensor>][GF.index("g")] with GF = res[0].info.schema.gain (= oh1.py GF_PP; "g" is
index 9 there), never a hard-coded position (CARRY-TO-RUN-NOTE (c)).  The weight of the nu2-weighted mean is the same entry's "nu2"
(step t's own sum of squared innovations, the S of MEMORY_GAIN Lemma 0(ii): effective weight of a predictable gain w = E[g S]/E S).

Blocks: 50 steps, b = 0..11 covers k = 50b+1 .. 50b+50 (k 1-50, 51-100, ..., 551-600).  The statistic of block 0 uses k = 3..50:
k = 1 has no gain (SOAP's skipped first step) and k = 2 is ppool's disclosed init g = 1 (oh1.py L308-310), which gain='sched' takes
too (the first reading, t = 1), so it is matched exactly and is not part of the level applied to k = 3..50.
Rule written to the file (key "g", the only key oh1.py reads):
  --stat hybrid (default, the files in bench/):
    block 0 (k 1-50):  the nu2-weighted mean over k 3-50 (CARRY-TO-RUN-NOTE (b), theory admin tm: the median sits 0.06-0.12 below
                       Lemma 0(ii)'s effective weight on 13 tensors carrying 77% of that block's sum nu2 at s5)
    blocks 1-11:       the median over the block's 50 steps (contract); the nu2-weighted mean is printed beside it
  --stat median:  the contract's median in every block (then label block 1 "median, below the effective weight")
  --stat nu2mean: the nu2-weighted mean in every block (tm: "or every block")
Printed per tensor and block: median, nu2-weighted mean (k >= 3), median absolute deviation (MAD) of the per-step g about the median,
zero-step count, and the scheduled value; then the residual deviations of the schedule from arm 1's per-step g; then per phase
(k <= 100, 100 < k <= 300, k > 300) the energy-weighted aggregate of the schedule against arm 1's logged g_ew (summary_v4.txt's
"gain used, energy-weighted over tensors": median over the phase's steps of sum_i g_i Snu_bar_i / sum_i Snu_bar_i), with arm 1's own
window weights Snu_bar (step 2: the step's nu2, as oh1.py L1066-1067).  Read-only: inputs are opened for reading only.
"""
import hashlib
import json
import os
import statistics
import sys

NBLK, BL = 12, 50
PH = [("k<=100", 0, 100), ("100<k<=300", 100, 300), ("k>300", 300, 10 ** 9)]


def md5(path):
    with open(path, "rb") as fh:
        return hashlib.md5(fh.read()).hexdigest()


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    b1rule = "hybrid"
    if "--stat" in sys.argv:
        b1rule = sys.argv[sys.argv.index("--stat") + 1]
        args = [a for a in args if a != b1rule]
    if len(args) != 3 or b1rule not in ("hybrid", "median", "nu2mean"):
        sys.exit(__doc__)
    src, seed, out = args[0], int(args[1]), args[2]
    if os.path.exists(out):
        sys.exit("mse_gap_sched.py: %s exists; never overwritten" % out)
    J = json.load(open(src))
    if len(J["res"]) != 1:
        sys.exit("mse_gap_sched.py: expected one arm in %s" % src)
    R = J["res"][0]
    arm = R["arm"]
    if arm.get("gain") != "ppool" or arm.get("capset") != "pool":
        sys.exit("mse_gap_sched.py: %s is not arm 1 of the MSE leg (gain=ppool, capset=pool)" % src)
    GF = R["info"]["schema"]["gain"]
    ig, inu, isb = GF.index("g"), GF.index("nu2"), GF.index("Snu_bar")
    names = R["info"]["schema"]["tensors"]
    sl = R["info"]["steps_log"]
    K = max(s["k"] for s in sl)
    if K != NBLK * BL:
        sys.exit("mse_gap_sched.py: arm 1 has %d steps, expected %d" % (K, NBLK * BL))
    print("SCHED source %s md5 %s ; seed %d ; K %d ; gain schema index g %d nu2 %d Snu_bar %d ; statistic %s"
          % (src, md5(src), seed, K, ig, inu, isb, b1rule))
    gk = {s["k"]: s["gain"] for s in sl if s["gain"]}       # k -> tensor -> fields (k = 1: empty, SOAP's skipped first step)
    if min(gk) != 2 or any(gk[2][t][ig] != 1.0 for t in names):
        sys.exit("mse_gap_sched.py: k = 2 is not ppool's init g = 1 on every tensor")
    out_g, tab = {}, {}
    for t in names:
        out_g[t] = []
        for b in range(NBLK):
            ks = [k for k in range(BL * b + 1, BL * b + BL + 1) if k >= 3 and k in gk]
            g = [gk[k][t][ig] for k in ks]
            w = [gk[k][t][inu] for k in ks]
            med = statistics.median(g)
            wm = sum(a * c for a, c in zip(g, w)) / sum(w) if sum(w) > 0 else float("nan")
            mad = statistics.median([abs(x - med) for x in g])
            ks2 = [k for k in range(BL * b + 1, BL * b + BL + 1) if k in gk]     # with k = 2 (tm's figures include it)
            w2 = [gk[k][t][inu] for k in ks2]
            wm2 = sum(gk[k][t][ig] * c for k, c in zip(ks2, w2)) / sum(w2) if sum(w2) > 0 else float("nan")
            use = wm if (b1rule == "nu2mean" or (b == 0 and b1rule == "hybrid")) else med
            out_g[t].append(use)
            tab[(t, b)] = dict(n=len(g), median=med, nu2mean=wm, nu2mean_k2=wm2, mad=mad, zeros=sum(x == 0 for x in g),
                               mean=sum(g) / len(g), used=use, absdev=sum(abs(x - use) for x in g) / len(g))
    print("\nPER TENSOR AND BLOCK: median | nu2-weighted mean (k>=3) [with k=2] | MAD | zero steps | used ; mean |g_k - used|")
    for t in names:
        print("  %-6s " % t + " ; ".join(
            "b%d %.3f|%.3f[%.3f]|%.3f|%d|%.3f;%.3f" % (b + 1, tab[(t, b)]["median"], tab[(t, b)]["nu2mean"], tab[(t, b)]["nu2mean_k2"],
                                                    tab[(t, b)]["mad"], tab[(t, b)]["zeros"], tab[(t, b)]["used"], tab[(t, b)]["absdev"])
            for b in range(NBLK)))
    print("\nMEDIAN vs NU2-WEIGHTED MEAN (k >= 3), per block: max |median - mean| over tensors; tensors > 0.05; their share of the "
          "block's sum nu2")
    for b in range(NBLK):
        ks = [k for k in range(BL * b + 1, BL * b + BL + 1) if k >= 3 and k in gk]
        en = {t: sum(gk[k][t][inu] for k in ks) for t in names}
        big = [t for t in names if abs(tab[(t, b)]["median"] - tab[(t, b)]["nu2mean"]) > 0.05]
        print("  block %2d (k %3d-%3d): max %.3f ; > 0.05 on %d tensors (%s) carrying %.2f of sum nu2"
              % (b + 1, BL * b + 1, BL * b + BL, max(abs(tab[(t, b)]["median"] - tab[(t, b)]["nu2mean"]) for t in names), len(big),
                 ",".join(big), sum(en[t] for t in big) / sum(en.values())))
    print("\nRESIDUAL DEVIATION of the schedule from arm 1's per-step g (reported, not removed): per block, the nu2-weighted mean "
          "over tensors of the within-block mean |g_k - used| and of the MAD; zero blocks (used = 0 while arm 1 had g > 0 on some steps)")
    for b in range(NBLK):
        ks = [k for k in range(BL * b + 1, BL * b + BL + 1) if k >= 3 and k in gk]
        en = {t: sum(gk[k][t][inu] for k in ks) for t in names}
        E = sum(en.values())
        zb = ["%s (g>0 on %d/%d, mean %.4f)" % (t, tab[(t, b)]["n"] - tab[(t, b)]["zeros"], tab[(t, b)]["n"], tab[(t, b)]["mean"])
              for t in names if tab[(t, b)]["used"] == 0 and tab[(t, b)]["zeros"] < tab[(t, b)]["n"]]
        print("  block %2d: mean |g_k - used| %.4f ; MAD %.4f ; zero blocks: %s" % (
            b + 1, sum(en[t] * tab[(t, b)]["absdev"] for t in names) / E, sum(en[t] * tab[(t, b)]["mad"] for t in names) / E,
            "; ".join(zb) if zb else "none"))
    print("\nPHASE CHECK (energy-weighted over tensors with arm 1's window weights Snu_bar; median over the phase's steps)")
    for nm, lo, hi in PH:
        a1, sc = [], []
        for s in sl:
            if not (lo < s["k"] <= hi) or not s["gain"]:
                continue
            k = s["k"]
            wts = {t: s["gain"][t][isb] for t in names}
            if k == 2 or not any(v == v for v in wts.values()):
                wts = {t: s["gain"][t][inu] for t in names}
            gs = 1.0 if k == 2 else None
            W = sum(v for v in wts.values() if v == v)
            sc.append(sum(wts[t] * (gs if gs is not None else out_g[t][(k - 1) // BL]) for t in names if wts[t] == wts[t]) / W)
            a1.append(s["g_ew"])
        print("  %-11s steps %3d : arm 1 logged g_ew median %.4f ; schedule (same weights) median %.4f"
              % (nm, len(a1), statistics.median(a1), statistics.median(sc)))
    doc = dict(seed=seed, blocks=NBLK, block_len=BL, tensors=names, g=out_g,
               rule=("block 1 (k 1-50): nu2-weighted mean of arm 1's g over k 3-50 (CARRY-TO-RUN-NOTE (b)); blocks 2-12: median of "
                     "arm 1's g over the block's 50 steps (contract)") if b1rule == "hybrid" else
                    ("every block: median of arm 1's g over the block's steps (k >= 3 in block 1) (contract)" if b1rule == "median" else
                     "every block: nu2-weighted mean of arm 1's g over the block's steps (k >= 3 in block 1)"),
               stat=b1rule,
               init="k = 2 (the first reading, t = 1): g = 1, ppool's disclosed init (oh1.py L308-310); oh1.py applies it, not this file",
               stats={t: [dict((kk, tab[(t, b)][kk]) for kk in ("n", "median", "nu2mean", "nu2mean_k2", "mad", "zeros", "mean", "absdev"))
                          for b in range(NBLK)] for t in names},
               source=dict(path=src, md5=md5(src), field='res[0].info.steps_log[k].gain[tensor][schema.gain.index("g")]',
                           g_index=ig, nu2_index=inu),
               script=dict(path=os.path.abspath(__file__), md5=md5(os.path.abspath(__file__))),
               contract="bs_optimizer/active/inbox/2026-11-30_1445_active-admin_OH1v4-MSE-gain-gap-rev5.2.md 090e6bf1b5dbd359a3621ebb8bed9a23",
               label="arm A's level schedule: a disclosed exogenous stand-in level (one scalar per tensor per 50-step block), not chi_k")
    with open(out + ".tmp", "w") as fh:
        json.dump(doc, fh, indent=1)
    os.replace(out + ".tmp", out)
    print("\nWROTE %s md5 %s" % (out, md5(out)))


if __name__ == "__main__":
    main()
