#!/usr/bin/env python
"""q1r1_vh.py -- q1.r1 v4 (contract bs_optimizer/active/inbox/2026-12-13_q1.r1.md, Protocol 3-4 and Reading rule).
READS ONLY, per step only: saved per-sequence decreases on the scoring set S.  No replay, no model evaluation.

v handling at a state: O_v = a_v - a (a = P m, a_v = Q m / sqrt(v_ex), each at its line optimum on A; a sub-reading
between two line optima, not a term of a1's identity).  delta x = x_failing - x_fine at the same call; h_v = -delta O_v.
A step has a shortfall if delta a1 < -2 SE; v handling passes it if also h_v - delta a1 / 2 < -2 SE of that quantity.
Paired bootstrap over S: 1000 resamples, generator seed 46000 + seed, the same resamples for both runs.

A seed is read only if `q1r1u1_split.py gate` passes for it (run ended, replay gates passed, no flag, states present).
Per state the decreases are q1.r1's corner file where the harness scored it, else q1.r1.u1's corner file if u1 made one,
else the step is not counted.  Each file's means are checked against the record of the run that wrote it.
Disclosed choices (no reading is made from their values):
  "scored by the harness": listed in q1.r1's results.json, or listed in u1's split.json as taken from q1.r1's corner file.
  u1's corner files are used only if u1 stopped on no check (no results.json in its folder) and it ran the pinned harness.
  npairs_v is printed only if it is above 0 or all three pairs have at least 4 counted steps (a count of 0 over pairs that
  could not be judged is not a reading of the prediction).
  A pair of a seed that was not read has no counted step, so the rule's own wording makes it indeterminate in the
  combination over the three pairs; the combination line prints how many pairs were read.
  smoke: reads seed 6 and checks delta a1 and h_v at calls 22, 52, 97 against the values written in the contract, to
  1e-3 (they are printed there to 3 decimals; the values read from the files differ by up to 8e-4).

Env: YDEV=cpu, YOUT (required).  argv[1]: smoke | run.
"""
import hashlib
import json
import math
import os
import subprocess
import sys
import time

MODE = sys.argv[1] if len(sys.argv) > 1 else ""
if MODE not in ("smoke", "run"):
    sys.exit("usage: q1r1_vh.py smoke|run")
for _v in ("YDEV", "YOUT"):
    if _v not in os.environ:
        sys.exit("q1r1_vh.py: %s must be set" % _v)
if os.environ["YDEV"] != "cpu":
    sys.exit("q1r1_vh.py: YDEV=cpu only (saved tables, no model)")

import torch  # noqa: E402

F64 = torch.float64
HERE = os.path.dirname(os.path.realpath(__file__))
SMOKE = MODE == "smoke"
OUT = os.environ["YOUT"]
Q1ROOT = os.path.join(os.environ["SCRATCH"], "hn_logs/bso_q1r1")
U1ROOT = os.path.join(os.environ["SCRATCH"], "hn_logs/bso_q1r1u1")
Q1_MD5 = "08d00e330905c9ba1e2d3db11f290a84"
SEEDS = [6] if SMOKE else [7, 5]
PAIRS = {5: [(0.04, 0.05), (0.02, 0.025)], 6: [(0.025, 0.03)], 7: [(0.02, 0.025)]}     # (fine, failing), q1r1_parts.PAIRS
READ = [22, 37, 52, 77, 97]
N_SET, NBOOT = 1024, 1000
NAMES = ("a1", "a", "a_v")
REC_REL = 1e-9                                     # corner file means against the writing run's record (same float64 values)
# contract "Predictions": seed 6, pair 0.025/0.03, {call: (h_v, delta a1)}, printed there to 3 decimals
SEED6 = {22: (-0.374, -0.453), 52: (-0.191, -0.869), 97: (-0.050, -0.146)}
SEED6_TOL = 1e-3
T0 = time.time()
LABEL = ("preliminary, per step only (BS section 8), single problem; a and a_v are stand-ins at line optima over the real "
         "loss and may leave the estimated R%s" % ("; SMOKE, seed 6 values already seen" if SMOKE else ""))
RES = {"task": "q1.r1", "part": "v_handling", "mode": MODE, "labels": LABEL, "inputs": {}, "seeds": {}, "pairs": [],
       "complete": False}


def log(*a):
    print("[%7.1fs]" % (time.time() - T0), *a, flush=True)


def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def dump():
    tmp = os.path.join(OUT, "vh.json.tmp")
    with open(tmp, "w") as f:
        json.dump(RES, f, indent=1)
    os.replace(tmp, os.path.join(OUT, "vh.json"))


def stop(why):
    """a failed check is a bug: fix, do not read"""
    RES["investigate"] = why
    dump()
    print("INVESTIGATE: " + why, flush=True)
    sys.exit(7)


def used(path):
    """log the md5 of an input (read only)"""
    if path not in RES["inputs"]:
        RES["inputs"][path] = md5(path)
        log("input md5 %s %s" % (RES["inputs"][path], path))
    return path


def load_json(path):
    with open(used(path)) as f:
        return json.load(f)


# ------------------------------------------------------------------------------------------------ inputs
def seed_gate(seed):
    """u1's gate, run as u1 runs it (it also reads seed 6).  Returns (passed, lines)."""
    r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "q1r1u1_split.py"), "gate"],
                       env=dict(os.environ, YSEED=str(seed)), stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    lines = [x for x in r.stdout.decode(errors="replace").split("\n") if x.strip()]
    if r.returncode not in (0, 3):
        stop("q1r1u1_split.py gate ended with %d for seed %d: %s" % (r.returncode, seed, " / ".join(lines)[-400:]))
    return r.returncode == 0, lines


def listed(states, rate, k):
    hit = [x for x in states if abs(x["rate"] - rate) < 1e-12 and x["k"] == k]
    return hit[0] if hit else None


def u1_record(seed):
    """u1's split.json states for this seed, or [] (with the reason) if u1's files may not be used"""
    d = os.path.join(U1ROOT, "s%d" % seed)
    f = os.path.join(d, "split.json")
    if not os.path.exists(f):
        return [], "u1 has no split.json for seed %d" % seed
    if os.path.exists(os.path.join(d, "results.json")):
        return [], "u1 stopped on a check for seed %d (%s/results.json exists): its files are not used" % (seed, d)
    r = load_json(f)
    if r.get("seed") != seed or r.get("mode") != "run":
        return [], "u1's split.json of seed %d is seed %s mode %s: not used" % (seed, r.get("seed"), r.get("mode"))
    if [h for p, h in r.get("imports", {}).items() if os.path.basename(p) == "q1r1_parts.py"] != [Q1_MD5]:
        return [], "u1 seed %d did not run q1r1_parts.py %s: not used" % (seed, Q1_MD5)
    return r.get("states", []), ""


def decreases(path, want, what):
    """per-sequence decreases of a1, a, a_v from a corner file, checked against the writing run's means"""
    c = torch.load(used(path), map_location="cpu", weights_only=False)
    seq = {}
    for n in NAMES:
        x = c["decrease_per_sequence_S"][n].to(F64)
        if x.shape != (N_SET,) or not bool(torch.isfinite(x).all()):
            stop("%s: %s is not %d finite values (%s)" % (what, n, N_SET, path))
        rel = abs(float(x.mean()) - want[n]) / max(abs(want[n]), 1e-12)
        if not rel <= REC_REL:
            stop("%s: the mean of %s in the corner file differs from the run's record (rel %.3g)" % (what, n, rel))
        seq[n] = x
    return seq


def seed_states(seed):
    """(rate, k) -> {seq, source, band} for every state whose decreases exist"""
    q1 = load_json(os.path.join(Q1ROOT, "s%d" % seed, "results.json"))
    u1, why = u1_record(seed)
    if why:
        log(why)
    out = {}
    for rate in sorted({r for p in PAIRS[seed] for r in p}):
        for k in READ:
            name = "s%d_r%g_k%d.pt" % (seed, rate, k)
            what = "seed %d rate %g call %d" % (seed, rate, k)
            cq = os.path.join(Q1ROOT, "s%d" % seed, "corners", name)
            cu = os.path.join(U1ROOT, "s%d" % seed, "corners", name)
            rq, ru = listed(q1["states"], rate, k), listed(u1, rate, k)
            if rq is not None:
                seq = decreases(cq, {n: rq["points"][n]["dec_S"] for n in NAMES}, what)
                src, band = "q1.r1", {n: rq["points"][n]["root_test"]["band"] for n in NAMES}
            elif ru is not None and ru["source"] == "q1.r1 corner file":
                seq = decreases(cq, ru["dec"], what)
                src, band = "q1.r1 (listed by u1)", {n: ru["band"].get(n, {}).get("band") for n in NAMES}
            elif ru is not None and ru["source"] == "computed" and os.path.exists(cu):
                seq = decreases(cu, ru["dec"], what)
                src, band = "u1", {n: ru["band"].get(n, {}).get("band") for n in NAMES}
            else:
                log("%s: not scored by q1.r1 and no u1 corner file: not counted" % what)
                continue
            out[(rate, k)] = {"seq": seq, "source": src, "band": band}
            log("%s [%s]: a1 %.6e a %.6e a_v %.6e | a_v - a %+.6e | root test a1 %s, a %s, a_v %s" %
                ((what, src) + tuple(float(seq[n].mean()) for n in NAMES) +
                 (float((seq["a_v"] - seq["a"]).mean()),) + tuple(band[n] or "not recorded" for n in NAMES)))
    return out


# ------------------------------------------------------------------------------------------------ reading rule
def resamples(seed, n=N_SET, nboot=NBOOT):
    return torch.randint(0, n, (nboot, n), generator=torch.Generator().manual_seed(46000 + seed))


def value_se(x, idx):
    return [float(x.mean()), float(x[idx].mean(1).std())]


def below(v):
    """clears -2 SE"""
    return bool(math.isfinite(v[0]) and v[0] < -2 * v[1])


def pair_step(fine, fail, idx):
    """delta = failing - fine per sequence of S; the SE is of the paired difference under the same resamples"""
    da1 = fail["a1"] - fine["a1"]
    hv = -((fail["a_v"] - fail["a"]) - (fine["a_v"] - fine["a"]))
    out = {"da1": value_se(da1, idx), "h_v": value_se(hv, idx), "Z": value_se(hv - da1 / 2, idx)}
    out["shortfall"] = below(out["da1"])
    out["passes"] = out["shortfall"] and below(out["Z"])
    return out


def pair_verdict(steps):
    """steps: the counted steps of one pair"""
    nshort = sum(s["shortfall"] for s in steps)
    n = sum(s["passes"] for s in steps)
    return {"counted": len(steps), "shortfall": nshort, "passed": n,
            "verdict": "accounts" if n >= 4 else ("indeterminate" if nshort < 4 else "does not account")}


def combine(verdicts):
    """over the three pairs of seeds 7 and 5"""
    acc = sum(v["verdict"] == "accounts" for v in verdicts)
    live = [v for v in verdicts if v["verdict"] != "indeterminate"]
    if not live:
        return "nothing decided: the three pairs are indeterminate; recorded open"
    if acc >= 2 and all(v["verdict"] == "accounts" for v in live):
        return "v handling bears on the stall: a part to replace, and A4's v switches bear on the stall"
    return "v handling is not named by this task"


def reading_selftest():
    """the rule on built inputs"""
    g = torch.Generator().manual_seed(7)
    n = 256
    idx = resamples(0, n, 400)
    base = 1.0 + 0.05 * torch.randn(n, generator=g, dtype=F64)

    def st(a1, a, a_v):
        return {"a1": a1 * base, "a": a * base, "a_v": a_v * base}
    fine = st(1.0, 1.1, 1.1)
    v_part = pair_step(fine, st(0.3, 0.4, 1.0), idx)     # delta a1 -0.7, v_ex gives the failing run 0.6 more: h_v -0.6
    other = pair_step(fine, st(0.3, 0.4, 0.4), idx)      # same a1 gap, no v-handling difference
    none = pair_step(fine, fine, idx)
    assert v_part["shortfall"] and v_part["passes"] and abs(v_part["h_v"][0] / v_part["da1"][0] - 0.6 / 0.7) < 1e-9, v_part
    assert other["shortfall"] and not other["passes"] and abs(other["h_v"][0]) < 1e-12, other
    assert not none["shortfall"] and not none["passes"], none
    wrong = pair_step(fine, st(0.3, 1.0, 1.0), idx)      # v_ex helps the fine run less than the failing run: h_v = 0
    assert not wrong["passes"], wrong
    against = pair_step(st(1.0, 0.5, 1.1), st(0.3, 0.4, 0.4), idx)    # v_ex helps the fine run: h_v above 0
    assert against["h_v"][0] > 0 and not against["passes"], against
    A = pair_verdict([v_part] * 4 + [none])
    N = pair_verdict([v_part] * 3 + [other] * 2)
    I = pair_verdict([v_part] * 3 + [none] * 2)
    assert (A["verdict"], N["verdict"], I["verdict"]) == ("accounts", "does not account", "indeterminate"), (A, N, I)
    assert pair_verdict([v_part] * 3)["verdict"] == "indeterminate" and pair_verdict([])["verdict"] == "indeterminate"
    assert combine([A, A, I]).startswith("v handling bears") and combine([A, A, A]).startswith("v handling bears")
    assert combine([A, A, N]).endswith("not named by this task") and combine([A, I, I]).endswith("not named by this task")
    assert combine([I, I, I]).startswith("nothing decided")
    log("reading-rule self-test OK")


# ------------------------------------------------------------------------------------------------ main
def read_seed(seed):
    ok, lines = seed_gate(seed)
    for x in lines:
        log("gate seed %d: %s" % (seed, x))
    RES["seeds"][str(seed)] = {"gate_passed": ok, "gate": lines}
    if not ok:
        log("seed %d is NOT READ (u1's gate): recorded, no reading of its pairs" % seed)
        return None
    states = seed_states(seed)
    RES["seeds"][str(seed)]["states"] = {"r%g_k%d" % k: {"source": v["source"], "band": v["band"]} for k, v in states.items()}
    idx = resamples(seed)
    pairs = []
    for fine, fail in PAIRS[seed]:
        steps = []
        for k in READ:
            if (fine, k) not in states or (fail, k) not in states:
                log("seed %d pair %g/%g call %d: not counted (a state has no decreases)" % (seed, fine, fail, k))
                continue
            s = dict(pair_step(states[(fine, k)]["seq"], states[(fail, k)]["seq"], idx), k=k)
            s["band"] = {"fine": states[(fine, k)]["band"], "failing": states[(fail, k)]["band"]}
            log("PAIR seed %d %g/%g call %d: da1 %+.4e(%.2g) h_v %+.4e(%.2g) h_v - da1/2 %+.4e(%.2g) | shortfall %s | passes %s" %
                ((seed, fine, fail, k) + tuple(s["da1"]) + tuple(s["h_v"]) + tuple(s["Z"]) +
                 ("yes" if s["shortfall"] else "no", "yes" if s["passes"] else "no")))
            steps.append(s)
        v = pair_verdict(steps)
        pairs.append({"seed": seed, "fine": fine, "failing": fail, "steps": steps, "verdict": v})
    return pairs


def main():
    os.makedirs(OUT, exist_ok=True)
    for f in (__file__, os.path.join(HERE, "q1r1u1_split.py"), os.path.join(HERE, "q1r1_parts.py")):
        log("code md5 %s  %s" % (md5(f), os.path.realpath(f)))
    log("q1.r1 v handling %s: torch %s; %s" % (MODE, torch.__version__, LABEL))
    reading_selftest()
    unread = []
    for seed in SEEDS:
        pairs = read_seed(seed)
        if pairs is None:
            unread.append(seed)
            continue
        RES["pairs"] += pairs
        for p in pairs:
            v = p["verdict"]
            log("VERDICT seed %d pair %g/%g: v handling %s (counted %d, shortfall %d, passes %d) | h_v by call: %s" %
                (seed, p["fine"], p["failing"], v["verdict"], v["counted"], v["shortfall"], v["passed"],
                 ", ".join("%d %+.3e(%.2g)" % ((s["k"],) + tuple(s["h_v"])) for s in p["steps"]) or "none"))
            log("  consistency (not a prediction): the failing run's a1 is below the fine run's at %d of %d counted steps" %
                (sum(s["da1"][0] < 0 for s in p["steps"]), v["counted"]))
            suffix = "_r%g" % p["failing"] if seed == 5 else ""
            print("nv_s%d%s = %d" % (seed, suffix, v["passed"]), flush=True)
        dump()
    if len(unread) == len(SEEDS):
        dump()
        print("NOTHING READ: u1's gate failed for every seed of this run", flush=True)
        sys.exit(4)

    if SMOKE:
        got = {s["k"]: s for s in RES["pairs"][0]["steps"]}
        for k, (hv, da1) in SEED6.items():
            if k not in got:
                stop("smoke: seed 6 call %d is not counted" % k)
            d = max(abs(got[k]["h_v"][0] - hv), abs(got[k]["da1"][0] - da1))
            log("CHECK seed 6 call %d: h_v %+.4f (contract %+.3f), da1 %+.4f (contract %+.3f)" %
                (k, got[k]["h_v"][0], hv, got[k]["da1"][0], da1))
            if not d <= SEED6_TOL:
                stop("smoke: seed 6 call %d does not reproduce the contract's values (off by %.3g)" % (k, d))
        log("CHECK seed 6 OK")
    else:
        # a pair of a seed that was not read has no counted step: fewer than 4 with a shortfall, so indeterminate
        have = {(p["seed"], p["failing"]): p["verdict"] for p in RES["pairs"]}
        three = [have.get((s, fail), pair_verdict([])) for s in SEEDS for _, fail in PAIRS[s]]
        RES["combination"] = combine(three)
        RES["pairs_read"] = len(have)
        n = sum(v["verdict"] == "accounts" for v in three)
        log("OVER THE THREE PAIRS (%d read, %d with at least 4 counted steps): %s" %
            (len(have), sum(v["counted"] >= 4 for v in three), RES["combination"]))
        for s in SEEDS:
            log("SEED %d: %s (two seeds give a description, no cause)" % (s, "; ".join(
                "pair failing %g: %s, passes %d" % (p["failing"], p["verdict"]["verdict"], p["verdict"]["passed"])
                for p in RES["pairs"] if p["seed"] == s) or "not read"))
        if n > 0 or all(v["counted"] >= 4 for v in three):
            print("npairs_v = %d" % n, flush=True)
        else:
            log("the pair count is not printed: not every pair could be judged (see the lines above)")
    RES["complete"] = True
    RES["seconds"] = time.time() - T0
    dump()
    log("done in %.0f s" % RES["seconds"])


if __name__ == "__main__":
    main()
