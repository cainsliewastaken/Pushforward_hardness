#!/usr/bin/env python
"""a3_summary.py MODE OUTDIR [REFDIR] -- the analysis of A3 stage 1 (published Adam), so every derived number has a script and an md5.

MODE sweep  : OUTDIR holds the 600-step Adam sweep ({ce,mse}_s{5,6,7}.json, bso.py output).
MODE eqflop : OUTDIR holds the equal-flop Adam runs (K_A steps; the tuned rate and both neighbours).
REFDIR      : F1c, published SOAP at 600 steps (default $SCRATCH/hn_logs/bso_A1_sweep0b). Its files are pinned by md5 below;
              any difference prints "REFERENCE MD5 MISMATCH" (sweepA3.sh then exits 6).
Prints, per loss:
  * end/floor per (rate, seed) at 4 decimals, the mean over seeds (non-finite counts as worse than every finite value);
  * the best rate (lowest mean), paired (by seed) differences of every other rate against it: mean, standard error
    (sd / sqrt(3)), seeds favouring the best; and whether the best rate is INSIDE the range (both neighbours present and worse
    in mean) or AT AN END (the extension rule of the contract applies);
  * Adam (best rate here) minus SOAP (F1c's best rate, 600 steps), paired by seed: mean, standard error, seeds favouring Adam,
    and the reading at 2 standard errors. In sweep mode this is the comparison per step (600 against 600); in eqflop mode it
    is the comparison at equal flops, with both arms' total flops printed (the convention of bso.py: matrix products only).
"""
import hashlib
import json
import math
import os
import sys

MODE, OUT = sys.argv[1], sys.argv[2]
REF = sys.argv[3] if len(sys.argv) > 3 else os.path.join(os.environ["SCRATCH"], "hn_logs/bso_A1_sweep0b")
SEEDS = (5, 6, 7)
PIN = {"ce_s5.json": "a9cde7cfa7983fead9a44a5b06d18384", "ce_s6.json": "e07255da5ab96a35ee7846944206eaa9",
       "ce_s7.json": "f386912d603a3d50fc9717c09266bdf1", "mse_s5.json": "a9c0fb6cf1e25e3021ed3687fa3335ba",
       "mse_s6.json": "f255250964aaf4cf1ff6ee0b38ca76f1", "mse_s7.json": "70bcfd390e445f7d4005707c4acf4dac",
       "summary.txt": "751026234d4eb47ac8ec3769ff786a44"}
assert MODE in ("sweep", "eqflop"), "MODE must be sweep or eqflop"


def fin(x):
    return x == x and math.isfinite(x)


def load(d, L, s):
    """rate -> (end/floor, total flops, steps); non-finite ends become inf."""
    f = os.path.join(d, "%s_s%d.json" % (L, s))
    if not os.path.exists(f):
        return {}
    r = json.load(open(f))["res"]
    return {a["arm"]["lr0"]: (a["end"] if fin(a["end"]) else float("inf"),
                              a["hl"][-1][1] if a["hl"] else float("nan"), a["hl"][-1][0] if a["hl"] else 0) for a in r}


def paired(a, b):
    """a - b per seed -> (mean, se, n favouring b being larger i.e. a smaller)."""
    d = [x - y for x, y in zip(a, b)]
    if not all(fin(x) for x in d):
        return None
    m = sum(d) / len(d)
    sd = math.sqrt(sum((x - m) ** 2 for x in d) / (len(d) - 1))
    return m, sd / math.sqrt(len(d)), sum(x < 0 for x in d)


bad = 0
for f, h in PIN.items():
    got = hashlib.md5(open(os.path.join(REF, f), "rb").read()).hexdigest()
    ok = got == h
    bad += not ok
    print("%s %s %s" % ("reference md5 ok" if ok else "REFERENCE MD5 MISMATCH", f, got))

for L in ("ce", "mse"):
    tab = {s: load(OUT, L, s) for s in SEEDS}
    rates = sorted(set().union(*[set(t) for t in tab.values()]))
    if not rates:
        continue
    print("== %s (%s)" % (L, MODE))
    means = {}
    for r in rates:
        v = [tab[s].get(r, (float("nan"),))[0] for s in SEEDS]
        means[r] = sum(v) / 3 if all(fin(x) for x in v) else float("inf")
        print("rate %-7g  %s  mean %.4f" % (r, "  ".join("%.4f" % x for x in v), means[r]))
    best = min(rates, key=lambda r: means[r])
    i = rates.index(best)
    print("best rate %g (mean %.4f)" % (best, means[best]))
    for r in rates:
        if r == best:
            continue
        pr = paired([tab[s][r][0] for s in SEEDS], [tab[s][best][0] for s in SEEDS])
        print("  %-7g minus best: " % r + ("mean %+.4f  se %.4f  seeds favouring best %d/3" % (pr[0], pr[1], 3 - pr[2])
                                            if pr else "non-finite at some seed"))
    inside = 0 < i < len(rates) - 1 and means[rates[i - 1]] > means[best] and means[rates[i + 1]] > means[best]
    print("best rate %s" % ("INSIDE the range" if inside else "AT AN END of the range: extend the grid (contract rule)"))
    ref = {s: load(REF, L, s) for s in SEEDS}
    rr = sorted(ref[5])
    rmeans = {r: sum(ref[s][r][0] for s in SEEDS) / 3 for r in rr}
    sbest = min(rr, key=lambda r: rmeans[r])
    a = [tab[s][best][0] for s in SEEDS]
    b = [ref[s][sbest][0] for s in SEEDS]
    fa = [tab[s][best][1] for s in SEEDS]
    fb = [ref[s][sbest][1] for s in SEEDS]
    print("Adam rate %g (%d steps, flops %.4g) against F1c SOAP rate %g (%d steps, flops %.4g): %s"
          % (best, tab[5][best][2], fa[0], sbest, ref[5][sbest][2], fb[0],
             "per step" if MODE == "sweep" else "equal flops (Adam/SOAP flops %.4f)" % (fa[0] / fb[0])))
    pr = paired(a, b)
    if pr:
        m, se, nA = pr
        read = "not decided at 2 SE" if abs(m) <= 2 * se else ("Adam better" if m < 0 else "SOAP better") + " at 2 SE"
        print("  Adam minus SOAP: mean %+.4f  se %.4f  seeds favouring Adam %d/3  -> %s" % (m, se, nA, read))
    else:
        print("  Adam minus SOAP: non-finite at some seed")
print("REFERENCE MD5 MISMATCH: %d file(s)" % bad if bad else "reference pinned: all %d files match" % len(PIN))
