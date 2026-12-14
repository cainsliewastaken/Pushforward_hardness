#!/usr/bin/env python
"""sweepB2_pool.py -- BENCH2 deliverable 2 (tuned references per problem) as code rules over a shared pool of cells.

Contract rev 2 (L29, L33-L34), spec (57a2c52c) section 4, rulings rev 2 (c86f462b) #6, #7.  Every decision is a function of the
finished cells only (no value is set by hand between steps, CHARTER L404).  A cell = one bench2.py line (problem, optimizer,
rate(s), seed, K = 1000).  Its end metric = bench2's END held-out value at K (lower is better).

Rules (SEEDS 5, 6, 7; mean over the three seeds; paired differences by seed; se = sd / sqrt 3):
  SOAP {3e-3, 6e-3, 1.2e-2, 2.4e-2, 4.8e-2}, Adam {2e-3, 4e-3, 8e-3, 1.6e-2, 3.2e-2} (rulings #6), each at 3 seeds.
    Edge rule (spec section 4; sweepM_summary.py _edge_decide): best = lowest mean (a tie goes to the lower rate); INSIDE iff
    both neighbours have a higher mean; else one more rate on the side of the best (x2 above the highest rate run, x1/2 below
    the lowest) at 3 seeds, at most 2 per side; then  B2 TUNED <opt> rate=<r>  or  B2 EDGE-LIMIT <opt> <side> (labelled "not
    tuned", rev 2 L29).  The TUNED line also states rev 2 L6's precision check: each neighbour worse at >= 2 of 3 seeds, paired
    ("precision MET" or "precision NOT MET"; a label, not a further rule).
  Muon (P6 rev 7.1's steps, sweepM.sh auxgrid -> lrgrid -> settle; rulings #7): step A: lr_M fixed 0.02, aux grid
    {1.6e-2, 3.2e-2, 6.4e-2, 1.28e-1, 2.56e-1}, edge rule over aux (x2 / x1/2, at most 3 per side); step B: lr_M grid
    {0.005, 0.01, 0.02, 0.04, 0.08} at step A's best aux, edge rule over lr_M (at most 3 per side); step C: at the pair
    (lr_M_B, aux_A), aux x0.5 and x2 against the pair, settled iff neither is lower by more than 2 paired SE (sweepM_summary.py
    auxcheck).  Not settled in round 1: A-C repeated once from the new pair (step A at lr_M = lr_M_B with the same aux grid).
    Cells run by an earlier step are reused, never rerun; cited values join the step's first grid (sweepM.sh: GRID = cited +
    new).  Outcomes: B2 TUNED muon lr_M=<a> aux=<b>, or the Muon line ends with sweepM's strings (BEST AUX RATE NOT LOCATED,
    BEST LR_M NOT LOCATED, RATES INTERACT; PAIR NOT SETTLED (round 2 ...)), labelled "not tuned".
  Stop markers halt the whole problem (every lane): a non-finite cell (NONFINITE 1), a crashed or timed-out cell, a cell whose
    record does not check, a claimer that died, the whole-sweep timeout (each prints a line with FAIL).  OUT/STOP holds the reason.
Lanes (rev 2 L33-L34): every lane runs the same rules on the same pool; it takes the first needed, unclaimed cell in its own
  order of optimizers (lane 1: SOAP, Adam, Muon; 2: Adam, SOAP, Muon; 3: Muon, SOAP, Adam; 4: Muon, Adam, SOAP), so edge
  rounds and Muon's later steps go to whichever lane is free first.  A claim is an atomic mkdir of OUT/cells/<cell>.claim.
Modes:
  lane PROB LANE OUT      run one lane (sweepB2.sh calls it inside the image); exit 0 when every optimizer has its outcome.
  summary PROB OUT        the tables and outcomes from the finished cells (also written to OUT/summary.txt by the last lane).
  selftest                the rules on synthetic end metrics (no training); prints SELFTEST OK or exits 1.
Env: B2_TMAX (minutes per cell, 15), B2_TALL (minutes per lane, 110), B2_DEBUG (smoke: passes YK, YEVAL, YB, YHO, YT to the
  cells and accepts NONSTANDARD cells), YDEV (passed to the cells).
"""
import glob
import hashlib
import json
import math
import os
import socket
import subprocess
import sys
import time

SEEDS = (5, 6, 7)
GRID = {"soap": [3e-3, 6e-3, 1.2e-2, 2.4e-2, 4.8e-2], "adam": [2e-3, 4e-3, 8e-3, 1.6e-2, 3.2e-2]}   # rulings #6
MAXEXT_SA = 2                                                                                     # spec section 4
MUON_A_LRM = 0.02                                                                                 # rulings #7
AUX_GRID = [1.6e-2, 3.2e-2, 6.4e-2, 1.28e-1, 2.56e-1]                                             # rulings #7: 8 x Adam grid
LRM_GRID = [0.005, 0.01, 0.02, 0.04, 0.08]                                                        # sweepM.sh step B grid
MAXEXT_M = 3                                                                                      # sweepM.sh M_MAXEXT
K_STD = 1000
ORDER = {1: ("soap", "adam", "muon"), 2: ("adam", "soap", "muon"), 3: ("muon", "soap", "adam"), 4: ("muon", "adam", "soap")}
HERE = os.path.dirname(os.path.abspath(__file__))


def nz(x):
    return float("%g" % x)            # one spelling per rate: grid arithmetic (x2, x1/2) and file names agree


def cell_id(opt, lr, aux, seed):
    return "%s_lr%g_aux%s_s%d" % (opt, lr, ("%g" % aux) if aux is not None else "-", seed)


def fin(x):
    return x is not None and x == x and math.isfinite(x)


def mean(v):
    return sum(v) / len(v) if all(fin(x) for x in v) else float("inf")


def paired(a, b):
    """a - b per seed -> (mean, se, seeds with a > b), or None if any is non-finite"""
    d = [x - y for x, y in zip(a, b)]
    if not all(fin(x) for x in d):
        return None
    m = sum(d) / len(d)
    sd = math.sqrt(sum((x - m) ** 2 for x in d) / (len(d) - 1))
    return m, sd / math.sqrt(len(d)), sum(x > 0 for x in d)


# ---------------------------------------------------------------- the rules (pure functions of res = {cell key: end})
class Need(Exception):
    """raised inside a rule when it needs cells that are not finished: carries their keys"""
    def __init__(self, keys):
        Exception.__init__(self)
        self.keys = keys


def ends(res, keys):
    miss = [k for k in keys if k not in res]
    if miss:
        raise Need(miss)
    return [res[k] for k in keys]


def edge_decide(rows, grid, maxext):
    """sweepM_summary.py _edge_decide on complete rows {rate: [end per seed]}: ('INSIDE', best) | ('EXTEND', side, rate) |
    ('NOT_LOCATED', side)"""
    rates = sorted(rows)
    means = {r: mean(rows[r]) for r in rates}
    best = min(rates, key=lambda r: (means[r], r))
    i = rates.index(best)
    if 0 < i < len(rates) - 1 and means[rates[i - 1]] > means[best] and means[rates[i + 1]] > means[best]:
        return ("INSIDE", best)
    if all(not fin(means[r]) for r in rates):
        return ("NOT_LOCATED", "all-nonfinite")
    side = "low" if i == 0 else "high"
    if 0 < i < len(rates) - 1:          # interior but a neighbour ties the best: treat as at the end on the tied side
        side = "low" if means[rates[i - 1]] <= means[best] else "high"
    n = sum(r < min(grid) for r in rates) if side == "low" else sum(r > max(grid) for r in rates)
    if n >= maxext:
        return ("NOT_LOCATED", side)
    return ("EXTEND", side, nz(rates[0] / 2 if side == "low" else rates[-1] * 2))


def axis_search(res, key_of, first_grid, maxext, known):
    """the edge rule along one axis: key_of(rate, seed) -> cell key; first_grid = the step's grid plus cited values;
    known = keys already requested by earlier steps (cited).  Returns (decision, rows, keys requested by this step)."""
    mine, rates = [], sorted(set(nz(r) for r in first_grid))
    while True:
        for r in rates:
            for s in SEEDS:
                if key_of(r, s) not in known and key_of(r, s) not in mine:
                    mine.append(key_of(r, s))
        rows = {r: ends(res, [key_of(r, s) for s in SEEDS]) for r in rates}
        dec = edge_decide(rows, first_grid, maxext)
        if dec[0] != "EXTEND":
            return dec, rows, mine
        rates = sorted(set(rates) | {dec[2]})


def neighbour_check(rows, best):
    rates = sorted(rows)
    i = rates.index(best)
    out = []
    for j in (i - 1, i + 1):
        pr = paired(rows[rates[j]], rows[best])
        out.append((rates[j], pr))
    met = all(pr is not None and pr[2] >= 2 for _, pr in out)
    return met, out


def rule_sa(opt, res):
    """-> dict(final=bool, line=outcome line, tuned=rate or None, rows, log=[...])"""
    key = lambda r, s: (opt, nz(r), None, s)
    dec, rows, mine = axis_search(res, key, GRID[opt], MAXEXT_SA, set())
    out = dict(final=True, rows=rows, cells=mine, tuned=None, log=["%s grid %s; decision %s" % (opt, GRID[opt], dec)])
    if dec[0] == "INSIDE":
        met, nb = neighbour_check(rows, dec[1])
        out["tuned"] = dec[1]
        out["line"] = "B2 TUNED %s rate=%g (precision %s: %s)" % (opt, dec[1], "MET" if met else "NOT MET", "; ".join(
            "rate %g worse at %d/3 seeds, mean %+.4g se %.2g" % (r, pr[2], pr[0], pr[1]) if pr else "rate %g non-finite" % r for r, pr in nb))
    else:
        out["line"] = "B2 EDGE-LIMIT %s %s (best rate at the %s edge after %d extensions; not tuned)" % (opt, dec[1], dec[1], MAXEXT_SA)
    return out


def rule_muon(res):
    key = lambda l, a, s: ("muon", nz(l), nz(a), s)
    known, log, lrA = [], [], MUON_A_LRM
    for rnd in (1, 2):
        # step A: aux at the fixed lr_M
        cited_a = sorted({k[2] for k in known if k[1] == nz(lrA)})
        decA, rowsA, mine = axis_search(res, lambda a, s: key(lrA, a, s), sorted(set(AUX_GRID) | set(cited_a)), MAXEXT_M, set(known))
        known += mine
        log.append("round %d step A (lr_M %g fixed; first grid %s): %s" % (rnd, lrA, sorted(set(AUX_GRID) | set(cited_a)), decA))
        if decA[0] != "INSIDE":
            return dict(final=True, tuned=None, log=log, cells=known,
                        line="B2 MUON NOT TUNED: BEST AUX RATE NOT LOCATED (%s; lr_M %g; round %d)" % (decA[1], lrA, rnd))
        aA = decA[1]
        # step B: lr_M at step A's aux
        cited_l = sorted({k[1] for k in known if k[2] == nz(aA)})
        decB, rowsB, mine = axis_search(res, lambda l, s: key(l, aA, s), sorted(set(LRM_GRID) | set(cited_l)), MAXEXT_M, set(known))
        known += mine
        log.append("round %d step B (aux %g fixed; first grid %s): %s" % (rnd, aA, sorted(set(LRM_GRID) | set(cited_l)), decB))
        if decB[0] != "INSIDE":
            return dict(final=True, tuned=None, log=log, cells=known,
                        line="B2 MUON NOT TUNED: BEST LR_M NOT LOCATED (%s; aux %g; round %d)" % (decB[1], aA, rnd))
        lB = decB[1]
        # step C: aux x0.5 and x2 at the pair
        cks = [key(lB, nz(aA * f), s) for f in (0.5, 2.0) for s in SEEDS]
        known += [k for k in cks if k not in known]
        ends(res, cks)                   # both settle cells at once (they are independent)
        base = ends(res, [key(lB, aA, s) for s in SEEDS])
        moves, notes = [], []
        for f in (0.5, 2.0):
            a2 = nz(aA * f)
            v = ends(res, [key(lB, a2, s) for s in SEEDS])
            pr = paired(v, base)
            notes.append("aux %g (x%g) minus aux %g: %s" % (a2, f, aA, "mean %+.4g se %.2g" % pr[:2] if pr else "non-finite"))
            if pr and pr[0] < 0 and abs(pr[0]) > 2 * pr[1]:
                moves.append((mean(v), a2))
        log.append("round %d step C at (lr_M %g, aux %g): %s -> %s" % (rnd, lB, aA, "; ".join(notes),
                                                                     ("AUX_MOVE %g" % min(moves)[1]) if moves else "AUX_KEEP"))
        if not moves:
            return dict(final=True, tuned=(lB, aA), log=log, cells=known,
                        line="B2 TUNED muon lr_M=%g aux=%g (pair settled, round %d)" % (lB, aA, rnd))
        if rnd == 2:
            return dict(final=True, tuned=None, log=log, cells=known,
                        line="B2 MUON NOT TUNED: RATES INTERACT; PAIR NOT SETTLED (round 2; aux %g is lower by more than 2 paired SE at lr_M %g)" % (min(moves)[1], lB))
        lrA = lB                         # round 2: repeat A-C once from the new pair (step A at the new pair's lr_M)


def evaluate(res):
    """{opt: outcome dict} or {opt: dict(final=False, need=[keys])}"""
    out = {}
    for opt in ("soap", "adam", "muon"):
        try:
            out[opt] = rule_muon(res) if opt == "muon" else rule_sa(opt, res)
        except Need as n:
            out[opt] = dict(final=False, need=n.keys)
    return out


# ---------------------------------------------------------------- the pool on disk
def key_of_json(r):
    return (r["opt"], nz(r["lr"]), nz(r["aux"]) if r["opt"] == "muon" else None, int(r["seed"]))


def md5f(p):
    return hashlib.md5(open(p, "rb").read()).hexdigest()


def load(prob, out, debug):
    """-> (res {key: end}, records {key: json}, problems [str])"""
    res, rec, bad = {}, {}, []
    code = md5f(os.path.join(HERE, "bench2.py"))
    for f in sorted(glob.glob(os.path.join(out, "cells", "*.json"))):
        try:
            r = json.load(open(f))
        except (OSError, ValueError) as ex:
            bad.append("cell record %s does not read (%s)" % (f, ex))
            continue
        k = key_of_json(r)
        if os.path.basename(f) != cell_id(*k) + ".json":
            bad.append("cell record %s holds %s" % (f, cell_id(*k)))
        if r["problem"] != prob or (r["K"] != K_STD and not debug) or (r["nonstandard"] and not debug) or r["code_md5"] != code:
            bad.append("cell record %s: problem %s K %s nonstandard %s bench2 md5 %s (this lane's bench2.py %s)"
                       % (f, r["problem"], r["K"], r["nonstandard"], r["code_md5"], code))
        if r.get("nonfinite") or not fin(r["end"]):
            bad.append("NONFINITE 1 cell %s: %s" % (cell_id(*k), r.get("nonfinite")))
        res[k], rec[k] = r["end"], r
    return res, rec, bad


def alive(pid):
    try:
        os.kill(pid, 0)
        return True
    except ProcessLookupError:
        return False
    except PermissionError:
        return True


def stop(out, why):
    """the first stop reason wins: OUT/STOP, and completion.txt 'FAILED: <reason>' (spec section 1: never ALLDONE then)"""
    for name, text in (("STOP", why), ("completion.txt", "FAILED: " + why)):
        try:
            with open(os.path.join(out, name), "x") as f:
                f.write("%s %s\n" % (time.strftime("%Y-%m-%dT%H:%M:%S"), text))
        except FileExistsError:
            pass


def run_cell(prob, out, k, lane, tmax, debug):
    opt, lr, aux, seed = k
    cid = cell_id(*k)
    env = {n: v for n, v in os.environ.items() if not (n.startswith("Y") or n.startswith("M_"))}
    env.update(YPROB=prob, YOPT=opt, YLR="%g" % lr, YSEED=str(seed), YDEV=os.environ["YDEV"],
               YOUT=os.path.join(out, "cells", cid + ".json"))
    if aux is not None:
        env["M_AUX"] = "%g" % aux
    if debug:
        for n in ("YK", "YEVAL", "YB", "YHO", "YT"):
            if os.environ.get(n):
                env[n] = os.environ[n]
    print("%s lane %d CELL START %s" % (time.strftime("%H:%M:%S"), lane, cid), flush=True)
    t0 = time.time()
    with open(os.path.join(out, "cells", cid + ".log"), "w") as lg:
        try:
            rc = subprocess.run([sys.executable, "-u", os.path.join(HERE, "bench2.py")], env=env, stdout=lg,
                                stderr=subprocess.STDOUT, timeout=tmax, cwd=HERE).returncode
        except subprocess.TimeoutExpired:
            rc = "timeout %ds" % tmax
    if rc == 3:
        return "NONFINITE 1 cell %s (see cells/%s.log)" % (cid, cid)
    if rc != 0:
        return "FAIL cell %s rc=%s (see cells/%s.log)" % (cid, rc, cid)
    r = json.load(open(os.path.join(out, "cells", cid + ".json")))
    print("%s lane %d CELL END %s end=%.6f F/step=%.4f%s s/step=%.4f wall=%.0fs" % (time.strftime("%H:%M:%S"), lane, cid, r["end"],
          r["F_per_step"], (" (SOAP factor update not counted, as bso.py: +%.4f F/step)" % (r["settings"]["factor_update_flops_not_counted"] / r["F"]))
          if opt == "soap" else "", r["s_per_step"], time.time() - t0), flush=True)
    return None


def lane(prob, ln, out):
    debug = bool(os.environ.get("B2_DEBUG"))
    if not debug:
        extra = [n for n in ("YK", "YEVAL", "YB", "YHO", "YT", "YSAVE") if os.environ.get(n)]
        if extra:
            print("ABORT: %s set outside B2_DEBUG (the sweep runs the standard settings only)" % ",".join(extra), flush=True)
            return 2
    tmax, deadline = 60 * float(os.environ.get("B2_TMAX", "15")), time.time() + 60 * float(os.environ.get("B2_TALL", "110"))
    os.makedirs(os.path.join(out, "cells"), exist_ok=True)
    me = socket.gethostname()
    print("%s lane %d START problem %s pool %s order %s" % (time.strftime("%H:%M:%S"), ln, prob, out, ",".join(ORDER[ln])), flush=True)
    while True:
        if os.path.exists(os.path.join(out, "STOP")):
            print("B2 STOP (lane %d): %s" % (ln, open(os.path.join(out, "STOP")).read().strip()), flush=True)
            return 4
        if time.time() > deadline:
            stop(out, "FAIL whole-lane timeout (B2_TALL)")
            continue
        res, rec, bad = load(prob, out, debug)
        if bad:
            stop(out, bad[0] if bad[0].startswith("NONFINITE") else "FAIL " + bad[0])
            continue
        ev = evaluate(res)
        claimed = [c for c in glob.glob(os.path.join(out, "cells", "*.claim"))]
        running = [c for c in claimed if not os.path.exists(c[:-len(".claim")] + ".json")]
        if all(e["final"] for e in ev.values()) and not running:
            return finish(prob, out, ln, ev, rec)
        took = False
        for opt in ORDER[ln]:
            for k in ev[opt].get("need", []):
                c = os.path.join(out, "cells", cell_id(*k) + ".claim")
                try:
                    os.mkdir(c)
                except FileExistsError:
                    continue
                with open(os.path.join(c, "owner"), "w") as f:
                    f.write("%s %d lane %d %s\n" % (me, os.getpid(), ln, time.strftime("%Y-%m-%dT%H:%M:%S")))
                why = run_cell(prob, out, k, ln, max(1, min(tmax, deadline - time.time())), debug)
                if why:
                    stop(out, why)
                took = True
                break
            if took:
                break
        if took:
            continue
        for c in running:                # nothing to claim: every claimed cell must still have a live owner
            try:
                h, pid = open(os.path.join(c, "owner")).read().split()[:2]
            except (OSError, ValueError):
                continue                  # owner line not written yet (claimed this instant)
            if h == me and not alive(int(pid)):
                stop(out, "FAIL claimer of %s (pid %s on %s) died without a record" % (os.path.basename(c), pid, h))
        time.sleep(float(os.environ.get("B2_POLL", "15")))


def summary(prob, out, ev, rec):
    L = ["B2 SUMMARY problem %s pool %s (%d cells)" % (prob, out, len(rec))]
    for opt in ("soap", "adam", "muon"):
        e = ev[opt]
        L.append("== %s" % opt)
        L += ["   %s" % x for x in e.get("log", [])]
        if opt != "muon":
            rows = e["rows"]
            best = e["tuned"] if e["tuned"] is not None else min(rows, key=lambda r: (mean(rows[r]), r))
            L.append("   rate      " + "  ".join("seed %d   " % s for s in SEEDS) + "  mean      minus best: mean (se) seeds worse")
            for r in sorted(rows):
                pr = paired(rows[r], rows[best]) if r != best else None
                L.append("   %-9g %s  %.6f  %s" % (r, "  ".join("%.6f" % v for v in rows[r]), mean(rows[r]),
                                                    "best" if r == best else ("%+.6f (%.6f) %d/3" % pr if pr else "-")))
        else:
            cells = sorted({(k[1], k[2]) for k in rec if k[0] == "muon"})
            L.append("   lr_M      aux       " + "  ".join("seed %d   " % s for s in SEEDS) + "  mean")
            for l, a in cells:
                v = [rec[("muon", l, a, s)]["end"] if ("muon", l, a, s) in rec else None for s in SEEDS]
                L.append("   %-9g %-9g %s  %s" % (l, a, "  ".join(("%.6f" % x) if fin(x) else "-" for x in v),
                                                  ("%.6f" % mean(v)) if all(fin(x) for x in v) else "-"))
        flk = [r["F_per_step"] for k, r in rec.items() if k[0] == opt]
        sps = [r["s_per_step"] for k, r in rec.items() if k[0] == opt]
        if flk:
            fu = [r["settings"]["factor_update_flops_not_counted"] / r["F"] for k, r in rec.items() if k[0] == opt and opt == "soap"]
            L.append("   F/step %.4f (mean over %d cells; bso.py convention%s) ; s/step %.4f (mean)" % (
                sum(flk) / len(flk), len(flk), ("; SOAP factor update not counted, as bso.py: +%.4f F/step; first step counted as a full step"
                                                % (sum(fu) / len(fu))) if fu else "", sum(sps) / len(sps)))
        t = e.get("tuned")
        if t is not None:
            ks = [k for k in rec if (k[0] == opt and ((opt != "muon" and k[1] == t) or (opt == "muon" and (k[1], k[2]) == t)))]
            early = [(cell_id(*k), rec[k]["k_min"]) for k in ks if rec[k]["k_min"] < rec[k]["K"]]
            if early and prob == "cls":
                L.append("   B2 NOTE held-out minimum before K on the tuned %s line (rulings #3 overfitting signature, for a re-ruling): %s"
                         % (opt, ", ".join("%s k_min=%d" % x for x in early)))
            if prob == "dyn":
                L.append("   held-out SE over the 512 pairs on the tuned line: %s" % ", ".join(
                    "%s %s" % (cell_id(*k), ("%.4g" % rec[k]["end_extra"]["se"]) if fin(rec[k]["end_extra"].get("se")) else "-") for k in sorted(ks, key=str)))
        L.append(e["line"])
    return L


def finish(prob, out, ln, ev, rec):
    L = summary(prob, out, ev, rec)
    try:
        os.mkdir(os.path.join(out, "final.lock"))
        with open(os.path.join(out, "summary.txt"), "w") as f:
            f.write("\n".join(L) + "\n")
        with open(os.path.join(out, "completion.txt"), "w") as f:
            f.write("ALLDONE %d cells\n" % len(rec) + "\n".join(ev[o]["line"] for o in ("soap", "adam", "muon")) + "\n")
        print("\n".join(L), flush=True)
    except FileExistsError:
        print("\n".join(ev[o]["line"] for o in ("soap", "adam", "muon")), flush=True)
    print("B2 POOL FINAL %s L%d (the wrapper prints the pass marker after its provenance check)" % (prob, ln), flush=True)
    return 0


# ---------------------------------------------------------------- selftest: the rules on synthetic metrics
def selftest():
    def run(fn):
        res, n = {}, 0
        while True:
            ev = evaluate(res)
            need = [k for e in ev.values() for k in e.get("need", [])]
            if not need:
                return ev, res
            for k in need:
                res[k] = fn(*k)
            n += 1
            assert n < 100, "rules did not terminate"
    noise = lambda s: 0.001 * (s - 6)
    q = lambda x, x0: math.log(x / x0) ** 2
    ok = True

    def check(name, got, want):
        nonlocal ok
        print("%-58s %s" % (name, "ok" if got == want else "MISMATCH: got %r want %r" % (got, want)))
        ok &= got == want
    # A: SOAP optimum 0.012 (interior); Adam optimum 0.05 (one high extension, then inside); Muon separable (aux 0.064, lr_M 0.04)
    fA = lambda o, l, a, s: 1 + (q(l, 0.012) if o == "soap" else q(l, 0.05) if o == "adam" else q(l, 0.04) + q(a, 0.064)) + noise(s)
    ev, res = run(fA)
    check("A soap interior", ev["soap"]["line"].split(" (")[0], "B2 TUNED soap rate=0.012")
    check("A adam one extension then inside", ev["adam"]["line"].split(" (")[0], "B2 TUNED adam rate=0.064")
    check("A adam cells (5 grid + 0.064 + 0.128)", len([k for k in res if k[0] == "adam"]), 21)
    check("A muon separable", ev["muon"]["line"].split(" (")[0], "B2 TUNED muon lr_M=0.04 aux=0.064")
    check("A muon cells (A 15 + B 12 + C 6)", len([k for k in res if k[0] == "muon"]), 33)
    check("A precision met", "precision MET" in ev["soap"]["line"], True)
    # B: Adam optimum far above (edge limit after 2 extensions); SOAP optimum far below; Muon aux not located (optimum aux 10)
    fB = lambda o, l, a, s: 1 + (q(l, 1e-5) if o == "soap" else q(l, 3.0) if o == "adam" else q(l, 0.02) + q(a, 10.0)) + noise(s)
    ev, res = run(fB)
    check("B soap edge low", ev["soap"]["line"].split(" (")[0], "B2 EDGE-LIMIT soap low")
    check("B soap lowest rate run", min(k[1] for k in res if k[0] == "soap"), 7.5e-4)
    check("B adam edge high", ev["adam"]["line"].split(" (")[0], "B2 EDGE-LIMIT adam high")
    check("B adam highest rate run", max(k[1] for k in res if k[0] == "adam"), 0.128)
    check("B muon aux not located", ev["muon"]["line"], "B2 MUON NOT TUNED: BEST AUX RATE NOT LOCATED (high; lr_M 0.02; round 1)")
    check("B muon highest aux run", max(k[2] for k in res if k[0] == "muon"), 2.048)
    # C: Muon rates interact: best aux = 0.064 * lr_M / 0.02 at each lr_M; step B moves lr_M to 0.04, step C moves the aux
    fC = lambda o, l, a, s: 1 + (q(l, 0.012) if o != "muon" else 3 * q(l, 0.04) + q(a, 0.064 * l / 0.02)) + 0.0001 * (s - 6) ** 2
    ev, res = run(fC)
    check("C muon reaches round 2", any("round 2 step A" in x for x in ev["muon"]["log"]), True)
    check("C muon outcome", ev["muon"]["line"], "B2 TUNED muon lr_M=0.04 aux=0.128 (pair settled, round 2)")
    for x in ev["muon"]["log"]:
        print("      %s" % x)
    # D: noisy neighbour -> precision NOT MET label (still TUNED by the mean rule)
    fD = lambda o, l, a, s: 1 + 0.01 * q(l, 0.012) + ((0.1 if s == 5 else -0.01) if abs(l - 0.006) < 1e-9 else 0) + (0.3 if o == "muon" else 0)
    ev, res = run(fD)
    check("D soap tuned, precision label", (ev["soap"]["line"].split(" (")[0], "NOT MET" in ev["soap"]["line"]), ("B2 TUNED soap rate=0.012", True))
    # E: no cell is requested twice (reuse) and every requested cell is distinct
    ev, res = run(fA)
    allk = [k for e in ev.values() for k in e.get("cells", [])]
    check("E no duplicate requests", len(allk), len(set(allk)))
    print("SELFTEST OK" if ok else "SELFTEST MISMATCH")
    return 0 if ok else 1


def main():
    a = sys.argv[1:]
    if a[:1] == ["selftest"]:
        return selftest()
    if a[:1] == ["lane"] and len(a) == 4 and a[1] in ("cls", "lm", "dyn") and a[2] in ("1", "2", "3", "4"):
        if not os.environ.get("YDEV"):
            print("ABORT: YDEV is required", flush=True)
            return 2
        return lane(a[1], int(a[2]), os.path.abspath(a[3]))
    if a[:1] == ["summary"] and len(a) == 3:
        res, rec, bad = load(a[1], a[2], True)
        for b in bad:
            print("# record problem: %s" % b)
        ev = evaluate(res)
        if not all(e["final"] for e in ev.values()):
            print("# not finished: %s" % ", ".join(o for o, e in ev.items() if not e["final"]))
            for o, e in ev.items():
                if e["final"]:
                    print(e["line"])
            return 1
        print("\n".join(summary(a[1], a[2], ev, rec)))
        return 0
    print("usage: sweepB2_pool.py lane cls|lm|dyn 1-4 OUT | summary PROB OUT | selftest")
    return 2


if __name__ == "__main__":
    sys.exit(main())
