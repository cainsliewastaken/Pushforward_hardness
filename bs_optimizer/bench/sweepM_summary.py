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

AUXGRID modes (P6 rev 7.1, contract active/inbox/2026-11-30_P6-muon-rev7.1.md, md5 d4ff631f...; the modes above are unchanged)
  A cell is (loss L, lr_M, aux, seed, K); cited cells come from earlier P6 directories and are never rerun.
  reuse L LRM K DIR@MD5 [DIR@MD5 ...]
                               verify each cited directory: md5(DIR/summary.txt) = MD5, and every DIR/L_s*_*.json has the md5
                               that DIR/provenance.txt's "== RESULTS md5" block recorded for it (a json without a record, or
                               with another md5, fails).  Then list every cited cell at lr_M = LRM: loss L, seed = the file's,
                               K = K, opt muon, muon md5 94073fa1...; a cell found twice fails.  Prints "CITED ..." lines (aux,
                               seed, end/floor at 4 decimals and in full, file, its md5), "CITED_AUX <rates with all 3 seeds>"
                               and "REUSE OK <n> cells"; exit 1 on any failure ("REUSE FAILED ...").
  auxedge OUT[:DIR...] L LRM GRID MAXEXT
                               the edge rule over the aux rate at lr_M = LRM (same rule as edge, on the other axis): best =
                               lowest mean over seeds 5, 6, 7 among the aux rates at LRM; INSIDE <aux> | EXTEND low|high <aux>
                               (x1/2 or x2) | NOT_LOCATED low|high.  GRID: the first grid (cited + new aux rates); extensions
                               = rates outside it.  A cell found twice is an error (exit 1).
  repro NEW_JSON DIR[:DIR...] L LRM AUX SEED PIN
                               the reproduction check: the rerun cell in NEW_JSON against the cited cell (L, LRM, AUX, SEED,
                               K) in the cited directories and the contract's value PIN.  "REPRODUCTION PASS" iff the three
                               agree at 4 decimals (end/floor); else "REPRODUCTION FAILED" (exit 1).  Also prints, for
                               information only, the full-precision difference and the largest held-out curve difference.
  agreport OUT[:DIR...] NEWDIR L LRM [F1C_DIR]
                               per loss at lr_M = LRM: end/floor per (aux, seed) at 4 decimals and the mean, each row marked
                               "new" (NEWDIR) or "cited <dir>"; the best aux rate; paired differences of every other rate
                               against it (mean, se, seeds favouring the best); INSIDE / AT AN END; "PRELIMINARY" when a
                               neighbour of the best is within 1 paired SE (contract "Best"); divergences of the new cells
                               with their replay class; F1c's pin check and the side-by-side per step as report sweep.

Steps B and C (P6 rev 7.1, same contract; sweepM.sh modes lrgrid and settle; every mode above is unchanged)
  reuseaux L AUX K DIR@MD5 [DIR@MD5 ...]
                               as reuse, on the other axis: the same verification of every cited directory, then every cited
                               cell at lr_aux = AUX (loss L, seed = the file's, K = K, opt muon, muon md5 94073fa1...); a cell
                               found twice fails, and so does a partly cited lr_M (1 or 2 of the 3 seeds).  Prints "CITED ...",
                               "CITED_LR <lr_M rates with all 3 seeds>" and "REUSE OK <n> cells"; exit 1 on any failure.
  nseeds DIR[:DIR...] L LRM AUX
                               the number of seeds (0-3, of 5, 6, 7) at which the cell (LRM, AUX) is present; a cell found
                               twice prints "ERROR ..." and exits 1.
  lredge OUT[:DIR...] L AUX GRID MAXEXT
                               the edge rule over lr_M at lr_aux = AUX: the decision of auxedge (same lines, in _edge_decide),
                               on the rows of cells_aux.  INSIDE <lr_M> | EXTEND low|high <lr_M> | NOT_LOCATED low|high.
  lrreport OUT[:DIR...] NEWDIR L AUX [F1C_DIR]
                               agreport on the other axis: end/floor per (lr_M, seed) at aux = AUX, each row "new" or "cited";
                               best lr_M; paired differences; INSIDE / AT AN END; PRELIMINARY (a neighbour within 1 paired SE);
                               divergences with their replay class; F1c's pin check and the side-by-side per step.
  setreport OUT[:DIR...] NEWDIR L LRM AUX [F1C_DIR]
                               step C's report at the pair (LRM, AUX): the three cells aux x0.5, x1, x2 at lr_M = LRM ("new" /
                               "cited"); each neighbour minus the pair (paired mean, se, seeds with the neighbour lower) and
                               whether it is lower by more than 2 paired SE (the decision itself is sweepM_summary.py aux);
                               PRELIMINARY if a neighbour on either axis (aux x0.5 / x2; the adjacent lr_M of the grid at AUX)
                               is within 1 paired SE of the pair; a note when a neighbour's mean is lower than the pair's;
                               divergences; F1c's pin check and the side-by-side; then fullgrid.
  fullgrid OUT[:DIR...] L      every (lr_M, aux) cell of loss L in the directories: seed-mean end/floor and the seed count,
                               as an lr_M x aux table (the contract's "full grids"); a cell found twice is printed as such.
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


# ---------------------------------------------------------------- AUXGRID (P6 rev 7.1)
MUON_PIN = "94073fa1508c12445c0ffe369281d84b"


def near(a, b):
    return abs(a - b) <= 1e-12 * max(1.0, abs(b))


def md5f(p):
    return hashlib.md5(open(p, "rb").read()).hexdigest()


def cells_at(dirs, L, lrm):
    """{aux: {seed: arm}} for every muon arm at lr_M = lrm in the L_s*_*.json of dirs (colon-separated); a cell found twice raises"""
    tab = {}
    for d in dirs.split(":"):
        for f in sorted(glob.glob(os.path.join(d, "%s_s*_*.json" % L))):
            s = int(re.match(r"%s_s(\d+)_" % L, os.path.basename(f)).group(1))
            for a in json.load(open(f))["res"]:
                if a["arm"].get("opt") != "muon" or not near(a["arm"]["lr0"], lrm):
                    continue
                a["_file"] = f
                x = a["arm"]["lr_aux"]
                key = next((k for k in tab if near(k, x)), x)
                if s in tab.setdefault(key, {}):
                    raise RuntimeError("cell (%s, lr_M %g, aux %g, seed %d) found twice: %s and %s" % (L, lrm, x, s, tab[key][s]["_file"], f))
                tab[key][s] = a
    return tab


def recorded(d):
    """{abs path: md5} from DIR/provenance.txt's '== RESULTS md5' block"""
    rec, on = {}, False
    for line in open(os.path.join(d, "provenance.txt")):
        if line.startswith("== RESULTS md5"):
            on = True
            continue
        if on:
            m = re.match(r"^([0-9a-f]{32})  (\S+)$", line.strip())
            if m:
                rec[os.path.abspath(m.group(2))] = m.group(1)
    return rec


def reuse(L, lrm, K, entries):
    bad, dirs = [], []
    for e in entries:
        d, _, h = e.rpartition("@")
        if not d or not re.match(r"^[0-9a-f]{32}$", h):
            bad.append("entry %r is not DIR@MD5" % e)
            continue
        d = os.path.abspath(d)
        dirs.append(d)
        sm = os.path.join(d, "summary.txt")
        got = md5f(sm) if os.path.exists(sm) else "missing"
        print("REUSE DIR %s summary.txt md5 %s (stated %s) %s" % (d, got, h, "ok" if got == h else "MISMATCH"))
        if got != h:
            bad.append("%s/summary.txt md5 %s != stated %s" % (d, got, h))
        rec = recorded(d) if os.path.exists(os.path.join(d, "provenance.txt")) else {}
        if not rec:
            bad.append("%s/provenance.txt has no RESULTS md5 block" % d)
        if rec.get(sm) not in (None, h):
            bad.append("%s/summary.txt md5 %s != the one its provenance recorded %s" % (d, h, rec[sm]))
        for f in sorted(glob.glob(os.path.join(d, "%s_s*_*.json" % L))):
            g, r = md5f(f), rec.get(os.path.abspath(f))
            if g != r:
                bad.append("%s md5 %s != recorded %s" % (f, g, r))
    try:
        tab = cells_at(":".join(dirs), L, lrm)
    except RuntimeError as ex:
        bad.append(str(ex))
        tab = {}
    n = 0
    for x in sorted(tab):
        for s, a in sorted(tab[x].items()):
            why = [w for w, ok in (("loss %s" % a.get("loss"), a.get("loss") == L), ("seed %s" % a.get("seed"), a.get("seed") == s),
                                   ("K %s" % a.get("K"), a.get("K") == K), ("muon md5 %s" % a.get("muon_md5"), a.get("muon_md5") == MUON_PIN),
                                   ("seed not in 5, 6, 7", s in SEEDS)) if not ok]
            if why:
                bad.append("cell aux %g seed %d (%s): %s" % (x, s, a["_file"], ", ".join(why)))
            n += 1
            print("CITED %s lr_M %g aux %g seed %d K %s end/floor %.4f (%r)%s file %s md5 %s"
                  % (L, lrm, x, s, a.get("K"), endv(a), a["end"], " DIVERGED" if a.get("diverged") else "", a["_file"], md5f(a["_file"])))
    full = sorted(x for x in tab if all(s in tab[x] for s in SEEDS))
    print("CITED_AUX %s" % " ".join("%g" % x for x in full))
    if bad:
        print("REUSE FAILED: " + "; ".join(bad))
        return 1
    print("REUSE OK %d cells (%d aux rates with all 3 seeds) at lr_M %g, K %d" % (n, len(full), lrm, K))
    return 0


def aux_rows(out, L, lrm):
    tab = cells_at(out, L, lrm)
    return tab, {x: [endv(t.get(s)) if s in t else float("nan") for s in SEEDS] for x, t in tab.items()}


def auxedge(out, L, lrm, grid, maxext):
    try:
        _, rows = aux_rows(out, L, lrm)
    except RuntimeError as ex:
        print("ERROR %s" % ex)
        return 1
    grid = sorted(float(v) for v in grid.split())
    missing = [r for r in grid if not any(near(x, r) and all(v == v for v in rows[x]) for x in rows)]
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


def repro(new, dirs, L, lrm, aux, seed, pin):
    r = [a for a in json.load(open(new))["res"] if a["arm"].get("opt") == "muon"]
    try:
        old = cells_at(dirs, L, lrm)
    except RuntimeError as ex:
        print("REPRODUCTION FAILED: %s" % ex)
        return 1
    key = next((k for k in old if near(k, aux)), None)
    if len(r) != 1 or not near(r[0]["arm"]["lr0"], lrm) or not near(r[0]["arm"]["lr_aux"], aux) or r[0].get("seed") != seed:
        print("REPRODUCTION FAILED: %s does not hold exactly the cell (lr_M %g, aux %g, seed %d)" % (new, lrm, aux, seed))
        return 1
    if key is None or seed not in old[key]:
        print("REPRODUCTION FAILED: no cited cell (lr_M %g, aux %g, seed %d) in %s" % (lrm, aux, seed, dirs))
        return 1
    n, c = r[0], old[key][seed]
    fn, fc = "%.4f" % endv(n), "%.4f" % endv(c)
    ok = fn == fc == pin and n.get("K") == c.get("K")
    print("REPRODUCTION %s: %s lr_M %g aux %g seed %d K %s: rerun %s, cited %s (%s), contract %s (pass = equal at 4 decimals)"
          % ("PASS" if ok else "FAILED", L, lrm, aux, seed, n.get("K"), fn, fc, c["_file"], pin))
    print("# for information: rerun end/floor %r, cited %r, difference %.3g; K rerun %s cited %s"
          % (n["end"], c["end"], (n["end"] - c["end"]) if fin(n["end"]) and fin(c["end"]) else float("nan"), n.get("K"), c.get("K")))
    hn, hc = n["hl"], c["hl"]
    if [h[0] for h in hn] == [h[0] for h in hc]:
        d = [abs(a[2] - b[2]) for a, b in zip(hn, hc)]
        print("# for information: held-out curve, %d evaluations, largest |difference| %.3g (at step %d); logged flops rerun %.6g cited %.6g"
              % (len(d), max(d), hn[d.index(max(d))][0], hn[-1][1], hc[-1][1]))
    else:
        print("# for information: the held-out evaluation steps differ (%d vs %d evaluations)" % (len(hn), len(hc)))
    return 0 if ok else 1


def agreport(out, newdir, L, lrm, f1c):
    bad = pins(f1c, PIN_F1C, "F1c")
    tab, rows = aux_rows(out, L, lrm)
    newdir = os.path.abspath(newdir)
    print("== %s (auxgrid), lr_M fixed at %g: published Muon (composite: Muon group + auxiliary Adam group), unmodified" % (L, lrm))
    for x in sorted(rows):
        src = sorted({os.path.dirname(os.path.abspath(a["_file"])) for a in tab[x].values()})
        print("aux %-8g %s  mean %.4f  [%s]" % (x, "  ".join("%.4f" % v for v in rows[x]), mean(rows[x]),
                                               ", ".join("new" if d == newdir else "cited %s" % d for d in src)))
    rates, means, best, i, inside = best_of(rows)
    print("best aux %g (mean %.4f)" % (best, means[best]))
    for x in rates:
        if x != best:
            pr = paired(rows[x], rows[best])
            print("  %-8g minus best: " % x + ("mean %+.4f  se %.4f  seeds favouring best %d/3" % (pr[0], pr[1], 3 - pr[2])
                                               if pr else "non-finite at some seed"))
    print("best aux %s" % ("INSIDE the range" if inside else "AT AN END of the range (edge rule)"))
    nb = [rates[j] for j in (i - 1, i + 1) if 0 <= j < len(rates)]
    close = [x for x in nb if paired(rows[x], rows[best]) is not None and paired(rows[x], rows[best])[0] <= paired(rows[x], rows[best])[1]]
    print("best aux %s" % ("PRELIMINARY (neighbour %s within 1 paired SE)" % ", ".join("%g" % x for x in close) if close
                            else "not preliminary (no neighbour within 1 paired SE)"))
    for x in sorted(tab):
        for s, a in sorted(tab[x].items()):
            if a.get("diverged"):
                name = "%s_%s_s%d_lr%g_aux%g" % (os.path.basename(os.path.normpath(os.path.dirname(a["_file"]))), L, s, lrm, x)
                rj = os.path.join(os.environ.get("M_REPLAY_DIR", os.path.join(SC, "hn_logs/bso_P6_muon/replay")), name + ".json")
                cls = json.load(open(rj))["cls"] if os.path.exists(rj) else "replay not found (%s)" % rj
                print("  DIVERGED aux %g seed %d: %s (k_div %d); replay: %s" % (x, s, a["diverged"]["reason"], a["diverged"]["k_div"], cls))
    a5 = tab[best][5]
    mfl, mst = a5["hl"][-1][1], a5["hl"][-1][0]
    print("Muon lr_M %g, aux %g: %d steps, K %d, logged training flops %.4g (Muon step %.4g, Newton-Schulz %.4g per step)"
          % (lrm, best, mst, a5["K"], mfl, a5["flops_per_step"], a5["ns_flops_per_step"]))
    print("Side by side, per step (Muon %d steps; F1c 600) (numbers per flop, not a ranking):" % mst)
    side("SOAP(F1c)", rows[best], mfl, mst, f1c, L)
    print("REFERENCE MD5 MISMATCH: %d file(s)" % bad if bad else "reference pinned: all files match")
    return 0


# ---------------------------------------------------------------- steps B and C (P6 rev 7.1): lrgrid and settle
def cells_aux(dirs, L, aux):
    """{lr_M: {seed: arm}} for every muon arm at lr_aux = aux in the L_s*_*.json of dirs (colon-separated); a cell found twice raises
    (cells_at on the other axis)"""
    tab = {}
    for d in dirs.split(":"):
        for f in sorted(glob.glob(os.path.join(d, "%s_s*_*.json" % L))):
            s = int(re.match(r"%s_s(\d+)_" % L, os.path.basename(f)).group(1))
            for a in json.load(open(f))["res"]:
                if a["arm"].get("opt") != "muon" or not near(a["arm"]["lr_aux"], aux):
                    continue
                a["_file"] = f
                r = a["arm"]["lr0"]
                key = next((k for k in tab if near(k, r)), r)
                if s in tab.setdefault(key, {}):
                    raise RuntimeError("cell (%s, lr_M %g, aux %g, seed %d) found twice: %s and %s" % (L, r, aux, s, tab[key][s]["_file"], f))
                tab[key][s] = a
    return tab


def nseeds(dirs, L, lrm, aux):
    try:
        tab = cells_at(dirs, L, lrm)
    except RuntimeError as ex:
        print("ERROR %s" % ex)
        return 1
    key = next((k for k in tab if near(k, aux)), None)
    print(sum(s in tab[key] for s in SEEDS) if key is not None else 0)
    return 0


def reuse_aux(L, aux, K, entries):
    bad, dirs = [], []
    for e in entries:                   # the verification of reuse(), unchanged
        d, _, h = e.rpartition("@")
        if not d or not re.match(r"^[0-9a-f]{32}$", h):
            bad.append("entry %r is not DIR@MD5" % e)
            continue
        d = os.path.abspath(d)
        dirs.append(d)
        sm = os.path.join(d, "summary.txt")
        got = md5f(sm) if os.path.exists(sm) else "missing"
        print("REUSE DIR %s summary.txt md5 %s (stated %s) %s" % (d, got, h, "ok" if got == h else "MISMATCH"))
        if got != h:
            bad.append("%s/summary.txt md5 %s != stated %s" % (d, got, h))
        rec = recorded(d) if os.path.exists(os.path.join(d, "provenance.txt")) else {}
        if not rec:
            bad.append("%s/provenance.txt has no RESULTS md5 block" % d)
        if rec.get(sm) not in (None, h):
            bad.append("%s/summary.txt md5 %s != the one its provenance recorded %s" % (d, h, rec[sm]))
        for f in sorted(glob.glob(os.path.join(d, "%s_s*_*.json" % L))):
            g, r = md5f(f), rec.get(os.path.abspath(f))
            if g != r:
                bad.append("%s md5 %s != recorded %s" % (f, g, r))
    try:
        tab = cells_aux(":".join(dirs), L, aux)
    except RuntimeError as ex:
        bad.append(str(ex))
        tab = {}
    n = 0
    for x in sorted(tab):
        for s, a in sorted(tab[x].items()):
            why = [w for w, ok in (("loss %s" % a.get("loss"), a.get("loss") == L), ("seed %s" % a.get("seed"), a.get("seed") == s),
                                   ("K %s" % a.get("K"), a.get("K") == K), ("muon md5 %s" % a.get("muon_md5"), a.get("muon_md5") == MUON_PIN),
                                   ("seed not in 5, 6, 7", s in SEEDS)) if not ok]
            if why:
                bad.append("cell lr_M %g seed %d (%s): %s" % (x, s, a["_file"], ", ".join(why)))
            n += 1
            print("CITED %s lr_M %g aux %g seed %d K %s end/floor %.4f (%r)%s file %s md5 %s"
                  % (L, x, aux, s, a.get("K"), endv(a), a["end"], " DIVERGED" if a.get("diverged") else "", a["_file"], md5f(a["_file"])))
    full = sorted(x for x in tab if all(s in tab[x] for s in SEEDS))
    part = sorted(x for x in tab if x not in full)
    if part:
        bad.append("partly cited lr_M at aux %g: %s (neither reused nor rerun)" % (aux, ", ".join("%g" % x for x in part)))
    print("CITED_LR %s" % " ".join("%g" % x for x in full))
    if bad:
        print("REUSE FAILED: " + "; ".join(bad))
        return 1
    print("REUSE OK %d cells (%d lr_M rates with all 3 seeds) at aux %g, K %d" % (n, len(full), aux, K))
    return 0


def _edge_decide(rows, grid, maxext):
    """auxedge's decision (its lines after the rows are built), on any axis: rows {rate: [end per seed]}"""
    grid = sorted(float(v) for v in grid.split())
    missing = [r for r in grid if not any(near(x, r) and all(v == v for v in rows[x]) for x in rows)]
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


def lr_rows(out, L, aux):
    tab = cells_aux(out, L, aux)
    return tab, {x: [endv(t.get(s)) if s in t else float("nan") for s in SEEDS] for x, t in tab.items()}


def lredge(out, L, aux, grid, maxext):
    try:
        _, rows = lr_rows(out, L, aux)
    except RuntimeError as ex:
        print("ERROR %s" % ex)
        return 1
    return _edge_decide(rows, grid, maxext)


def _src(cells, newdir):
    return ", ".join("new" if d == newdir else "cited %s" % d for d in sorted({os.path.dirname(os.path.abspath(a["_file"])) for a in cells.values()}))


def _divergences(tab, L, key_lr):
    """key_lr(x) -> (lr_M, aux) of the row key x; the replay name as diverged() writes it, from the result file's directory"""
    for x in sorted(tab):
        for s, a in sorted(tab[x].items()):
            if a.get("diverged"):
                r, ax = key_lr(x)
                name = "%s_%s_s%d_lr%g_aux%g" % (os.path.basename(os.path.normpath(os.path.dirname(a["_file"]))), L, s, r, ax)
                rj = os.path.join(os.environ.get("M_REPLAY_DIR", os.path.join(SC, "hn_logs/bso_P6_muon/replay")), name + ".json")
                cls = json.load(open(rj))["cls"] if os.path.exists(rj) else "replay not found (%s)" % rj
                print("  DIVERGED lr_M %g aux %g seed %d: %s (k_div %d); replay: %s" % (r, ax, s, a["diverged"]["reason"], a["diverged"]["k_div"], cls))


def _muon_line(a5, lrm, aux):
    mfl, mst = a5["hl"][-1][1], a5["hl"][-1][0]
    print("Muon lr_M %g, aux %g: %d steps, K %d, logged training flops %.4g (Muon step %.4g, Newton-Schulz %.4g per step)"
          % (lrm, aux, mst, a5["K"], mfl, a5["flops_per_step"], a5["ns_flops_per_step"]))
    return mfl, mst


def lrreport(out, newdir, L, aux, f1c):
    bad = pins(f1c, PIN_F1C, "F1c")
    tab, rows = lr_rows(out, L, aux)
    newdir = os.path.abspath(newdir)
    print("== %s (lrgrid, step B), aux fixed at %g: published Muon (composite: Muon group + auxiliary Adam group), unmodified" % (L, aux))
    for x in sorted(rows):
        print("lr_M %-8g %s  mean %.4f  [%s]" % (x, "  ".join("%.4f" % v for v in rows[x]), mean(rows[x]), _src(tab[x], newdir)))
    rates, means, best, i, inside = best_of(rows)
    print("best lr_M %g (mean %.4f)" % (best, means[best]))
    for x in rates:
        if x != best:
            pr = paired(rows[x], rows[best])
            print("  %-8g minus best: " % x + ("mean %+.4f  se %.4f  seeds favouring best %d/3" % (pr[0], pr[1], 3 - pr[2])
                                               if pr else "non-finite at some seed"))
    print("best lr_M %s" % ("INSIDE the range" if inside else "AT AN END of the range (edge rule)"))
    nb = [rates[j] for j in (i - 1, i + 1) if 0 <= j < len(rates)]
    close = [x for x in nb if paired(rows[x], rows[best]) is not None and paired(rows[x], rows[best])[0] <= paired(rows[x], rows[best])[1]]
    print("best lr_M %s" % ("PRELIMINARY (neighbour %s within 1 paired SE)" % ", ".join("%g" % x for x in close) if close
                            else "not preliminary (no neighbour within 1 paired SE)"))
    _divergences(tab, L, lambda x: (x, aux))
    mfl, mst = _muon_line(tab[best][5], best, aux)
    print("Side by side, per step (Muon %d steps; F1c 600) (numbers per flop, not a ranking):" % mst)
    side("SOAP(F1c)", rows[best], mfl, mst, f1c, L)
    print("REFERENCE MD5 MISMATCH: %d file(s)" % bad if bad else "reference pinned: all files match")
    return 0


def fullgrid(out, L):
    cells, dup = {}, []
    for d in out.split(":"):
        for f in sorted(glob.glob(os.path.join(d, "%s_s*_*.json" % L))):
            s = int(re.match(r"%s_s(\d+)_" % L, os.path.basename(f)).group(1))
            for a in json.load(open(f))["res"]:
                if a["arm"].get("opt") != "muon":
                    continue
                r, x = a["arm"]["lr0"], a["arm"]["lr_aux"]
                key = next((k for k in cells if near(k[0], r) and near(k[1], x)), (r, x))
                if s in cells.setdefault(key, {}):
                    dup.append("(lr_M %g, aux %g, seed %d): %s and %s" % (r, x, s, cells[key][s][1], f))
                cells[key][s] = (endv(a), f)
    lrs = sorted({k[0] for k in cells})
    auxs = sorted({k[1] for k in cells})
    print("== full grid, %s: seed-mean end/floor (seeds present) per lr_M (rows) and aux (columns), over %d directories" % (L, len(out.split(":"))))
    print("%-9s" % "lr_M/aux" + "".join("%16g" % x for x in auxs))
    for r in lrs:
        row = ""
        for x in auxs:
            c = cells.get((r, x))
            if c is None:
                row += "%16s" % "-"
            else:
                v = [c[s][0] for s in SEEDS if s in c]
                row += "%16s" % ("%.4f (%d)" % (sum(v) / len(v) if all(fin(y) for y in v) else float("inf"), len(v)))
        print("%-9g" % r + row)
    for d in dup:
        print("CELL FOUND TWICE %s" % d)
    return 1 if dup else 0


def setreport(out, newdir, L, lrm, aux, f1c):
    bad = pins(f1c, PIN_F1C, "F1c")
    tab = cells_at(out, L, lrm)
    newdir = os.path.abspath(newdir)
    keys = {}
    for f in (0.5, 1.0, 2.0):
        keys[f] = next((k for k in tab if near(k, aux * f)), None)
    print("== %s (settle, step C) at the pair (lr_M %g, aux %g): published Muon (composite: Muon group + auxiliary Adam group), unmodified" % (L, lrm, aux))
    for f in (0.5, 1.0, 2.0):
        k = keys[f]
        v = [endv(tab[k].get(s)) if s in tab[k] else float("nan") for s in SEEDS] if k is not None else [float("nan")] * 3
        print("aux %-8g (x%g) %s  mean %.4f  [%s]" % (aux * f, f, "  ".join("%.4f" % x for x in v), mean(v), _src(tab[k], newdir) if k is not None else "missing"))
    pair = [endv(tab[keys[1.0]].get(s)) for s in SEEDS]
    close, lower = [], []
    for f in (0.5, 2.0):
        v = [endv(tab[keys[f]].get(s)) for s in SEEDS]
        pr = paired(v, pair)
        if pr:
            m, se, n = pr
            print("  aux x%g minus the pair: mean %+.4f  se %.4f  seeds with x%g lower %d/3  -> %s" % (f, m, se, f, n,
                  "LOWER BY MORE THAN 2 PAIRED SE" if m < 0 and abs(m) > 2 * se else "not lower by more than 2 paired SE"))
            if abs(m) <= se:
                close.append("aux %g" % (aux * f))
            if m < 0 and abs(m) <= 2 * se:
                lower.append("aux %g (by %.4f, %.2f paired SE)" % (aux * f, -m, (-m / se) if se > 0 else float("inf")))
        else:
            print("  aux x%g minus the pair: non-finite at some seed" % f)
    ltab, lrows = lr_rows(out, L, aux)          # the lr_M neighbours of the pair at aux = AUX (step B's grid)
    lrates = sorted(lrows)
    j = next((q for q, x in enumerate(lrates) if near(x, lrm)), None)
    for q in ((j - 1, j + 1) if j is not None else ()):
        if 0 <= q < len(lrates):
            pr = paired(lrows[lrates[q]], lrows[lrates[j]])
            print("  lr_M %g minus the pair (aux %g): %s" % (lrates[q], aux, "mean %+.4f  se %.4f" % pr[:2] if pr else "non-finite at some seed"))
            if pr and abs(pr[0]) <= pr[1]:
                close.append("lr_M %g" % lrates[q])
    print("the pair %s" % ("PRELIMINARY (neighbour %s within 1 paired SE)" % ", ".join(close) if close
                           else "not preliminary (no neighbour within 1 paired SE)"))
    if lower:
        print("NOTE: a neighbour's seed mean is lower than the pair's, within 2 paired SE: %s; it does not move the pair (contract step C);"
              " which point is named the tuned pair is the coordinator's (not decided by this script)" % "; ".join(lower))
    _divergences(tab, L, lambda x: (lrm, x))
    mfl, mst = _muon_line(tab[keys[1.0]][5], lrm, aux)
    print("Side by side, per step (Muon %d steps; F1c 600) (numbers per flop, not a ranking):" % mst)
    side("SOAP(F1c)", pair, mfl, mst, f1c, L)
    print("REFERENCE MD5 MISMATCH: %d file(s)" % bad if bad else "reference pinned: all files match")
    fullgrid(out, L)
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
    if a[0] == "reuse":
        sys.exit(reuse(a[1], float(a[2]), int(a[3]), a[4:]))
    if a[0] == "auxedge":
        sys.exit(auxedge(a[1], a[2], float(a[3]), a[4], int(a[5])))
    if a[0] == "repro":
        sys.exit(repro(a[1], a[2], a[3], float(a[4]), float(a[5]), int(a[6]), a[7]))
    if a[0] == "agreport":
        sys.exit(agreport(a[1], a[2], a[3], float(a[4]), a[5] if len(a) > 5 else os.path.join(SC, "hn_logs/bso_A1_sweep0b")))
    if a[0] == "reuseaux":
        sys.exit(reuse_aux(a[1], float(a[2]), int(a[3]), a[4:]))
    if a[0] == "nseeds":
        sys.exit(nseeds(a[1], a[2], float(a[3]), float(a[4])))
    if a[0] == "lredge":
        sys.exit(lredge(a[1], a[2], float(a[3]), a[4], int(a[5])))
    if a[0] == "lrreport":
        sys.exit(lrreport(a[1], a[2], a[3], float(a[4]), a[5] if len(a) > 5 else os.path.join(SC, "hn_logs/bso_A1_sweep0b")))
    if a[0] == "setreport":
        sys.exit(setreport(a[1], a[2], a[3], float(a[4]), float(a[5]), a[6] if len(a) > 6 else os.path.join(SC, "hn_logs/bso_A1_sweep0b")))
    if a[0] == "fullgrid":
        sys.exit(fullgrid(a[1], a[2]))
    print(__doc__)
    sys.exit(2)
