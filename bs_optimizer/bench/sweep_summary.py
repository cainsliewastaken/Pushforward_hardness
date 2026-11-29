#!/usr/bin/env python
"""sweep_summary.py OUTDIR [REFDIR] -- the analysis of a published-SOAP rate sweep (A1 stage 0 / 0b), so that every derived
number has a script and an md5.  Reads OUTDIR/{ce,mse}_s{5,6,7}.json (bso.py output).  Prints, per loss:
  * end/floor per (rate, seed) at 4 decimals; non-finite ends are printed as 'inf' and count as worse than every finite value;
  * the mean over seeds (inf if any seed is non-finite);
  * the tuned rate = the rate with the lowest mean; paired (by seed) differences of every other rate against it, their mean,
    their standard error (sd / sqrt(3)), and how many seeds favour the tuned rate;
  * with REFDIR: for every (loss, rate, seed) present in both, whether the value matches the reference at 4 decimals.
Exit 0; it prints MISMATCH lines if a reference value differs.
"""
import json
import math
import os
import sys

out = sys.argv[1]
ref = sys.argv[2] if len(sys.argv) > 2 else None


def load(d, L, s):
    f = os.path.join(d, "%s_s%d.json" % (L, s))
    if not os.path.exists(f):
        return {}
    r = json.load(open(f))["res"]
    return {a["arm"]["lr0"]: (a["end"] if a["end"] == a["end"] and math.isfinite(a["end"]) else float("inf")) for a in r}


for L in ("ce", "mse"):
    tab = {s: load(out, L, s) for s in (5, 6, 7)}
    rates = sorted(set().union(*[set(t) for t in tab.values()]))
    if not rates:
        continue
    print("== %s" % L)
    means = {}
    for r in rates:
        v = [tab[s].get(r, float("nan")) for s in (5, 6, 7)]
        means[r] = sum(v) / 3 if all(math.isfinite(x) for x in v) else float("inf")
        print("rate %-6g  %s  mean %s" % (r, "  ".join("%.4f" % x for x in v), "%.4f" % means[r]))
    best = min(rates, key=lambda r: means[r])
    print("tuned rate %g (mean %.4f)" % (best, means[best]))
    for r in rates:
        if r == best:
            continue
        d = [tab[s].get(r, float("nan")) - tab[s].get(best, float("nan")) for s in (5, 6, 7)]
        if all(math.isfinite(x) for x in d):
            m = sum(d) / 3
            sd = math.sqrt(sum((x - m) ** 2 for x in d) / 2)
            print("  %-6g minus tuned: mean %+.4f  se %.4f  seeds favouring tuned %d/3" % (r, m, sd / math.sqrt(3), sum(x > 0 for x in d)))
        else:
            print("  %-6g minus tuned: non-finite at some seed" % r)
    if ref:
        nm = nx = 0
        for s in (5, 6, 7):
            rt = load(ref, L, s)
            for r, v in tab[s].items():
                if r in rt:
                    a, b = "%.4f" % v, "%.4f" % rt[r]
                    nm += a == b
                    nx += a != b
                    print(("  match " if a == b else "  MISMATCH ") + "%s seed %d rate %g: %s vs reference %s" % (L, s, r, a, b))
        print("  reproduction against reference: %d match, %d mismatch" % (nm, nx))
