#!/usr/bin/env python
"""sweepM_summary.py -- the decisions and the analysis of P6 (published Muon; contract active/inbox/2026-11-30_P6-muon-rev6.1.md),
so every derived number and every protocol decision has a script and an md5.  Copied from a3_summary.py (A3) and extended.

Result files: OUT/{ce,mse}_s{5,6,7}_<tag>.json (bso.py output, Muon arms {"opt":"muon","lr0":lr_M,"lr_aux":a}).  An arm is
identified by (lr_M, lr_aux); end/floor is bso.py's (mean of the last 3 held-out evaluations / floor); non-finite counts as worse
than every finite value.

Modes
  edge OUT L AUX GRID MAXEXT   the edge rule (A1 stage 0b's, extended; contract "Swept"): among the arms of loss L at lr_aux = AUX,
                               best = lowest mean over seeds 5, 6, 7.  Prints one line:
                                 INSIDE <best>               both neighbours present and worse in mean;
                                 EXTEND low|high <rate>      best at an end: one more rate (x1/2 or x2) on that side, all 3 seeds;
                                 NOT_LOCATED low|high        best still at an end after MAXEXT extensions on that side ("best
                                                             rate not located": the run stops and reports).
                               GRID: the first grid (space-separated, one argument); extensions = rates outside it.
  aux OUT L LRM AUX            the auxiliary-rate check at lr_M = LRM: AUX x0.5 and AUX x2 against AUX, paired by seed.
                                 AUX_KEEP                    neither is lower by more than 2 paired SE;
                                 AUX_MOVE <rate>             the lower of those that are (the contract moves the aux rate there).
  has OUT[:BASE] L LRM AUX      exit 0 if the arm (LRM, AUX) exists at all 3 seeds (auxcheck skips arms already run).
  check FILE N                 completion: FILE holds N arms, all opt=muon, each with the P6 fields; exit 1 otherwise.
  diverged OUT                 one line per diverged arm: RUN_JSON STATE_DIR K_DIV RUNNAME (input of the replay phase).
  report sweep|eqflop OUT [F1C_DIR] [AF4_DIR]
                               per loss and aux rate: end/floor per (lr_M, seed) at 4 decimals and the mean; the best lr_M,
                               paired differences of every other rate against it (mean, se = sd/sqrt 3, seeds favouring the best);
                               INSIDE / AT AN END; divergences and their replay class (read from M_REPLAY_DIR/<run>.json;
                               sweepM.sh writes the report after the replay phase).  Then the side-by-side numbers, per flop:
                               Muon (best rate here) minus F1c's SOAP (best rate, 600 steps) and, in eqflop mode, minus AF4's
                               Adam (best rate, K_A = 828 steps), paired by seed: mean, se, seeds with Muon lower, both arms'
                               logged training flops and their ratio.  A difference beyond 2 paired SE is printed as
                               "RESOLVED DIFFERENCE (beyond 2 paired SE): to knowledge/ 'Unexplained differences' with an open
                               active/ task" -- a number, not a ranking (charter §1, line 392; contract Decision).  Reference
                               files are pinned by md5 (F1c: 7 files as a3_summary.py; AF4: summary.txt and 6 jsons); any
                               difference prints "REFERENCE MD5 MISMATCH" (sweepM.sh then exits 6).
"""
import glob
import hashlib
import json
import math
import os
import re
import sys

SEEDS = (5, 6, 7)
SC = os.environ.get("SCRATCH", "")
PIN_F1C = {"ce_s5.json": "a9cde7cfa7983fead9a44a5b06d18384", "ce_s6.json": "e07255da5ab96a35ee7846944206eaa9",
           "ce_s7.json": "f386912d603a3d50fc9717c09266bdf1", "mse_s5.json": "a9c0fb6cf1e25e3021ed3687fa3335ba",
           "mse_s6.json": "f255250964aaf4cf1ff6ee0b38ca76f1", "mse_s7.json": "70bcfd390e445f7d4005707c4acf4dac",
           "summary.txt": "751026234d4eb47ac8ec3769ff786a44"}
PIN_AF4 = {"ce_s5.json": "4a7ad1f3a83faed46e4205b52576a0cb", "ce_s6.json": "a4bafeaae23152d373e0694b06321430",
           "ce_s7.json": "3019cea3d184384d42dc1fa46b0a6030", "mse_s5.json": "94997453b99ab8287251f79c11657a1f",
           "mse_s6.json": "bcd149e28692e7f5375b3a19e6758f1b", "mse_s7.json": "52a9d45ed235827adfac9e527746b7ec",
           "summary.txt": "153acdb620fa3e9bdf5d304ba0394391"}
P6_FIELDS = ("loss", "seed", "K", "muon_md5", "split", "settings", "flops_per_step", "ns_flops_per_step", "diverged", "states")


def fin(x):
    return x is not None and x == x and math.isfinite(x)


def mean(v):
    return sum(v) / len(v) if all(fin(x) for x in v) else float("inf")


def paired(a, b):
    """a - b per seed -> (mean, se, number of seeds with a < b), or None if any is non-finite."""
    d = [x - y for x, y in zip(a, b)]
    if not all(fin(x) for x in d):
        return None
    m = sum(d) / len(d)
    sd = math.sqrt(sum((x - m) ** 2 for x in d) / (len(d) - 1))
    return m, sd / math.sqrt(len(d)), sum(x < 0 for x in d)


def muon_arms(out, L):
    """{(lr_M, lr_aux): {seed: arm dict}} over every OUT/L_s*_*.json"""
    tab = {}
    files = sorted(f for d in out.split(":") for f in glob.glob(os.path.join(d, "%s_s*_*.json" % L)))   # OUT or OUT:BASE
    for f in files:
        m = re.match(r"%s_s(\d+)_" % L, os.path.basename(f))
        s = int(m.group(1))
        for a in json.load(open(f))["res"]:
            if a["arm"].get("opt") != "muon":
                continue
            a["_file"] = f
            tab.setdefault((a["arm"]["lr0"], a["arm"]["lr_aux"]), {})[s] = a
    return tab


def endv(a):
    return a["end"] if a is not None and fin(a["end"]) else float("inf")


def table(tab, aux):
    """rate -> [end per seed] at this aux rate (missing seed -> nan)"""
    return {r: [endv(t.get(s)) if s in t else float("nan") for s in SEEDS] for (r, x), t in tab.items() if x == aux}


def best_of(rows):
    rates = sorted(rows)
    means = {r: mean(rows[r]) for r in rates}
    best = min(rates, key=lambda r: (means[r], r))
    i = rates.index(best)
    inside = 0 < i < len(rates) - 1 and means[rates[i - 1]] > means[best] and means[rates[i + 1]] > means[best]
    return rates, means, best, i, inside


def edge(out, L, aux, grid, maxext):
    rows = table(muon_arms(out, L), aux)
    grid = sorted(float(v) for v in grid.split())
    missing = [r for r in grid if r not in rows or any(x != x for x in rows[r])]
    if missing:
        print("INCOMPLETE %s" % " ".join("%g" % r for r in missing))
        return 1
    rates, means, best, i, inside = best_of(rows)
    if inside:
        print("INSIDE %g" % best)
        return 0
    if all(not fin(means[r]) for r in rates):
        print("NOT_LOCATED all-nonfinite")
        return 0
    side = "low" if i == 0 else "high"
    if 0 < i < len(rates) - 1:          # interior but a neighbour ties the best: treat as at the end on the tied side
        side = "low" if means[rates[i - 1]] <= means[best] else "high"
    n = sum(r < grid[0] for r in rates) if side == "low" else sum(r > grid[-1] for r in rates)
    if n >= maxext:
        print("NOT_LOCATED %s" % side)
        return 0
    print("EXTEND %s %g" % (side, rates[0] / 2 if side == "low" else rates[-1] * 2))
    return 0


def auxcheck(out, L, lrm, aux):
    tab = muon_arms(out, L)
    base = tab.get((lrm, aux), {})
    if any(s not in base for s in SEEDS):
        print("INCOMPLETE base (%g, %g)" % (lrm, aux))
        return 1
    b = [endv(base[s]) for s in SEEDS]
    moves = []
    for f in (0.5, 2.0):
        a2 = aux * f
        key = min(tab, key=lambda k: abs(k[0] - lrm) + abs(k[1] - a2)) if tab else None
        if key is None or abs(key[0] - lrm) > 1e-12 or abs(key[1] - a2) > 1e-12 * max(1, a2) or any(s not in tab[key] for s in SEEDS):
            print("INCOMPLETE aux x%g" % f)
            return 1
        v = [endv(tab[key][s]) for s in SEEDS]
        pr = paired(v, b)
        if pr and pr[0] < 0 and abs(pr[0]) > 2 * pr[1]:
            moves.append((mean(v), key[1]))
        print("# aux %g (x%g) minus aux %g at lr_M %g: %s" % (key[1], f, aux, lrm,
              "mean %+.4f se %.4f seeds lower %d/3" % pr if pr else "non-finite at some seed"), file=sys.stderr)
    print("AUX_MOVE %g" % min(moves)[1] if moves else "AUX_KEEP")
    return 0


def has(out, L, lrm, aux):
    """exit 0 if (lr_M, aux) has all 3 seeds in OUT[:BASE]"""
    t = [v for (r, x), v in muon_arms(out, L).items() if abs(r - lrm) <= 1e-12 * max(1, lrm) and abs(x - aux) <= 1e-12 * max(1, aux)]
    return 0 if t and all(s in t[0] for s in SEEDS) else 1


def check(f, n):
    try:
        r = json.load(open(f))["res"]
    except Exception as e:  # noqa: BLE001
        print("FAILED %s: %s" % (f, e))
        return 1
    bad = []
    if len(r) != n:
        bad.append("%d of %d arms" % (len(r), n))
    for a in r:
        if a["arm"].get("opt") != "muon":
            bad.append("an arm is not muon")
        miss = [k for k in P6_FIELDS if k not in a]
        if miss:
            bad.append("arm %s lacks %s" % (a["arm"], miss))
        elif a["muon_md5"] != "94073fa1508c12445c0ffe369281d84b":
            bad.append("muon md5 %s" % a["muon_md5"])
    print(("FAILED %s: " % f + "; ".join(bad)) if bad else "OK %s" % f)
    return 1 if bad else 0


def diverged(out):
    for f in sorted(glob.glob(os.path.join(out, "*_s*_*.json"))):
        for a in json.load(open(f))["res"]:
            d = a.get("diverged")
            if a["arm"].get("opt") == "muon" and d:
                name = "%s_%s_s%d_lr%g_aux%g" % (os.path.basename(os.path.normpath(out)), a["loss"], a["seed"], a["arm"]["lr0"], a["arm"]["lr_aux"])
                print("%s %s %d %s" % (f, a["state_dir"], d["k_div"], name))
    return 0


def pins(d, pin, name):
    bad = 0
    for f, h in pin.items():
        p = os.path.join(d, f)
        got = hashlib.md5(open(p, "rb").read()).hexdigest() if os.path.exists(p) else "missing"
        bad += got != h
        print("%s %s %s %s" % ("reference md5 ok" if got == h else "REFERENCE MD5 MISMATCH", name, f, got))
    return bad


def load_ref(d, L, s):
    """rate -> (end, flops at the last evaluation, its step) of a bso.py reference json"""
    r = json.load(open(os.path.join(d, "%s_s%d.json" % (L, s))))["res"]
    return {a["arm"]["lr0"]: (endv(a), a["hl"][-1][1], a["hl"][-1][0]) for a in r}


def side(name, mrows, mflops, msteps, d, L):
    ref = {s: load_ref(d, L, s) for s in SEEDS}
    rr = sorted(ref[5])
    rbest = min(rr, key=lambda r: mean([ref[s][r][0] for s in SEEDS]))
    b = [ref[s][rbest][0] for s in SEEDS]
    fb = ref[5][rbest][1]
    print("  %s rate %g (%d steps, logged flops %.4g), mean %.4f; Muon flops / %s flops %.4f"
          % (name, rbest, ref[5][rbest][2], fb, mean(b), name, mflops / fb))
    pr = paired(mrows, b)
    if pr:
        m, se, n = pr
        read = ("RESOLVED DIFFERENCE (beyond 2 paired SE): to knowledge/ 'Unexplained differences' with an open active/ task"
                if abs(m) > 2 * se else "within 2 paired SE")
        print("  Muon minus %s: mean %+.4f  se %.4f  seeds with Muon lower %d/3  -> %s" % (name, m, se, n, read))
    else:
        print("  Muon minus %s: non-finite at some seed" % name)


def report(mode, out, f1c, af4):
    bad = pins(f1c, PIN_F1C, "F1c") + (pins(af4, PIN_AF4, "AF4") if mode == "eqflop" else 0)
    for L in ("ce", "mse"):
        tab = muon_arms(out, L)
        if not tab:
            continue
        for aux in sorted({x for _, x in tab}):
            rows = table(tab, aux)
            print("== %s (%s), aux Adam rate %g (aux Adam rate as stated)" % (L, mode, aux))
            for r in sorted(rows):
                print("lr_M %-8g %s  mean %.4f" % (r, "  ".join("%.4f" % x for x in rows[r]), mean(rows[r])))
            rates, means, best, i, inside = best_of(rows)
            print("best lr_M %g (mean %.4f)" % (best, means[best]))
            for r in rates:
                if r != best:
                    pr = paired(rows[r], rows[best])
                    print("  %-8g minus best: " % r + ("mean %+.4f  se %.4f  seeds favouring best %d/3" % (pr[0], pr[1], 3 - pr[2])
                                                       if pr else "non-finite at some seed"))
            print("best lr_M %s" % ("INSIDE the range" if inside else "AT AN END of the range (edge rule)"))
            for (r, x), t in sorted(tab.items()):
                for s, a in sorted(t.items()):
                    if x == aux and a.get("diverged"):
                        name = "%s_%s_s%d_lr%g_aux%g" % (os.path.basename(os.path.normpath(out)), L, s, r, x)
                        rj = os.path.join(os.environ.get("M_REPLAY_DIR", os.path.join(SC, "hn_logs/bso_P6_muon/replay")), name + ".json")
                        cls = json.load(open(rj))["cls"] if os.path.exists(rj) else "replay not found (%s)" % rj
                        print("  DIVERGED lr_M %g seed %d: %s (k_div %d); replay: %s" % (r, s, a["diverged"]["reason"], a["diverged"]["k_div"], cls))
            a5 = tab[(best, aux)][5]
            mfl, mst = a5["hl"][-1][1], a5["hl"][-1][0]
            print("Muon lr_M %g, aux %g: %d steps, K %d, logged training flops %.4g (Muon step %.4g, Newton-Schulz %.4g per step)"
                  % (best, aux, mst, a5["K"], mfl, a5["flops_per_step"], a5["ns_flops_per_step"]))
            print("Side by side, %s (numbers per flop, not a ranking):" % ("equal training flops" if mode == "eqflop" else "per step (Muon %d steps; F1c 600)" % mst))
            side("SOAP(F1c)", rows[best], mfl, mst, f1c, L)
            if mode == "eqflop":
                side("Adam(AF4)", rows[best], mfl, mst, af4, L)
    print("REFERENCE MD5 MISMATCH: %d file(s)" % bad if bad else "reference pinned: all files match")
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "edge":
        sys.exit(edge(a[1], a[2], float(a[3]), a[4], int(a[5])))
    if a[0] == "aux":
        sys.exit(auxcheck(a[1], a[2], float(a[3]), float(a[4])))
    if a[0] == "has":
        sys.exit(has(a[1], a[2], float(a[3]), float(a[4])))
    if a[0] == "check":
        sys.exit(check(a[1], int(a[2])))
    if a[0] == "diverged":
        sys.exit(diverged(a[1]))
    if a[0] == "report":
        sys.exit(report(a[1], a[2], a[3] if len(a) > 3 else os.path.join(SC, "hn_logs/bso_A1_sweep0b"),
                        a[4] if len(a) > 4 else os.path.join(SC, "hn_logs/bso_A3_eqflop_r2")))
    print(__doc__)
    sys.exit(2)
