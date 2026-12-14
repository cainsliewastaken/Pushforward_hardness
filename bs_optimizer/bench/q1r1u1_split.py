#!/usr/bin/env python
"""q1r1u1_split.py -- q1.r1.u1 (contract bs_optimizer/theory/inbox/q1.r1.u1.md).  MEASURE-ONLY, per step only.

One seed per process (YSEED), MSE.  No replay, no CG.  Reads q1.r1's saved states, corner files and results.json (read only);
computes a1, a, b, a_v only for states q1.r1 did not score, with q1r1_parts' own functions (imported unchanged).
  a1 = b - I_P - C, I_P = b - a, C = a - a1.  delta = failing - fine on S: da1 = h_P + h_info + h_scale,
  h_P = db, h_info = d(a - b), h_scale = d(a1 - a).  A part passes a step with a shortfall (da1 < -2 SE) if h - da1/2 < -2 SE.
b is a stand-in at SOAP's P, not the best step; d (q1.r1's order-1 Gauss-Newton, CG 250) is a stand-in [truncation: order 1].
Disclosed choices (no reading is made from their values):
  smoke        : reads q1.r1's CPU-smoke state (rate 0.025 call 22), because a GPU (TF32) state need not rebuild on a CPU; 64
                 sequences per set; no check of item 8; no corner file of q1.r1 is used.
  reused states: the corner file's per-sequence loss at theta must equal the one computed here to 1e-4 relative (same state,
                 same set S); root tests are taken from q1.r1's results.json, or computed from the saved steps if it has none.
  seed reading : the unpaired SE is sqrt(se_s^2 + se_6^2) of each seed's own bootstrap.
Env: YOUT, YDEV, YLOSS=mse, YSEED (required); YBENCH (bench modules; default this file's directory).
argv[1]: smoke | run | gate (gate: standard library only, checks that the seed's q1.r1 run may be read; exit 3 if not).
"""
import hashlib
import json
import math
import os
import sys
import time

MODE = sys.argv[1] if len(sys.argv) > 1 else ""
if MODE not in ("smoke", "run", "gate"):
    sys.exit("usage: q1r1u1_split.py smoke|run|gate")
for _v in ("YSEED",) if MODE == "gate" else ("YOUT", "YDEV", "YLOSS", "YSEED"):
    if _v not in os.environ:
        sys.exit("q1r1u1_split.py: %s must be set" % _v)

HERE = os.path.dirname(os.path.realpath(__file__))
BENCH = os.path.realpath(os.environ.get("YBENCH", HERE))
Q1ROOT = os.path.join(os.environ["SCRATCH"], "hn_logs/bso_q1r1")
NODE = os.path.join(os.environ["SCRATCH"], "hn_logs/node")
Q1_MD5 = "08d00e330905c9ba1e2d3db11f290a84"
RATES = {5: [0.02, 0.025, 0.04, 0.05], 6: [0.025, 0.03], 7: [0.02, 0.025]}
READ = [22, 37, 52, 77, 97]
PARTS = ("P", "info", "scale")
NAME = {"P": "h_P", "info": "h_info", "scale": "h_scale"}


def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def state_name(seed, rate, k):
    return "s%d_r%g_k%d.pt" % (seed, rate, k)


def seed_gate(seed):
    """contract Protocol 3: the seed's q1.r1 run has ended, every replay gate passed, no flag, states present.
    Returns (results, problems)."""
    d = os.path.join(Q1ROOT, "s%d" % seed)
    done = os.path.join(NODE, "q1r1_s%d_gpu.done" % seed)
    probs = []
    if md5(os.path.join(BENCH, "q1r1_parts.py")) != Q1_MD5:
        probs.append("bench q1r1_parts.py md5 is not %s" % Q1_MD5)
    if not os.path.exists(done):
        probs.append("q1.r1 seed %d run has not ended (no %s)" % (seed, done))
    try:
        with open(os.path.join(d, "results.json")) as f:
            r = json.load(f)
    except (OSError, ValueError) as e:
        return None, probs + ["q1.r1 seed %d results.json not readable (%s)" % (seed, e)]
    if r.get("seed") != seed or r.get("mode") != "run":
        probs.append("q1.r1 seed %d results.json is seed %s mode %s" % (seed, r.get("seed"), r.get("mode")))
    if r.get("flags") != []:
        probs.append("q1.r1 seed %d results.json has flags %s" % (seed, r.get("flags")))
    if [h for p, h in r.get("imports", {}).items() if os.path.basename(p) == "q1r1_parts.py"] != [Q1_MD5]:
        probs.append("q1.r1 seed %d was not run with q1r1_parts.py %s" % (seed, Q1_MD5))
    rep = dict((float(k), v) for k, v in r.get("replay", {}).items())
    for rate in RATES[seed]:
        v = rep.get(rate, {})
        g = v.get("gate", {})
        if not (g.get("checked") == 10 and g.get("gpu_only") is False and g.get("max_rel", 1.0) <= 1e-4
                and v.get("vcheck_rel", 1.0) <= 1e-2):
            probs.append("q1.r1 seed %d rate %g: replay gate not passed (%s)" % (seed, rate, v))
        for k in READ:
            if not os.path.exists(os.path.join(d, "states", state_name(seed, rate, k))):
                probs.append("q1.r1 state %s missing" % state_name(seed, rate, k))
    return r, probs


SEED = int(os.environ["YSEED"])
if SEED not in RATES:
    sys.exit("q1r1u1_split.py: seeds 5 6 7 only")
if MODE == "gate":
    bad = []
    for s in sorted({6, SEED}):                       # the check of item 8 reads seed 6 in every run
        bad += seed_gate(s)[1]
    for b in bad:
        print("ABORT: " + b)
    if not bad:
        print("SEED GATE OK (q1.r1 seeds %s)" % sorted({6, SEED}))
    sys.exit(3 if bad else 0)
if os.environ["YLOSS"] != "mse":
    sys.exit("q1r1u1_split.py: YLOSS=mse only")

sys.path.insert(0, BENCH)
import q1r1_parts as Q  # noqa: E402  (reads argv[1] = smoke|run and the Y* variables; its stop() writes YOUT/results.json)
import torch  # noqa: E402

ys, sg, DEV, F64 = Q.ys, Q.sg, Q.DEV, torch.float64
SMOKE, OUT, N_SET, NBOOT = Q.SMOKE, Q.OUT, Q.N_SET, Q.NBOOT
PAIRS = Q.PAIRS
CHECK_REL, L0_REL = 1e-3, 1e-4
T0 = time.time()
LABEL = ("preliminary, per step only (BS section 8), single problem, 1 seed per pair; b is a stand-in at SOAP's P, not the best "
         "step; line optima are over the real loss and may leave the estimated R; inside/outside: root test at order %d on set A "
         "[truncation: finite K; an estimate of R]%s" % (Q.KRT, "; SMOKE, nothing measured is kept" if SMOKE else ""))
RES = {"task": "q1.r1.u1", "labels": LABEL, "seed": SEED, "mode": MODE, "states": [], "pairs": [], "inputs": {},
       "complete": False}


def log(*a):
    print("[%7.1fs]" % (time.time() - T0), *a, flush=True)


def dump():
    tmp = os.path.join(OUT, "split.json.tmp")
    with open(tmp, "w") as f:
        json.dump(RES, f, indent=1, default=str)
    os.replace(tmp, os.path.join(OUT, "split.json"))


def used(path):
    """log the md5 of an input of q1.r1 (read only)"""
    if path not in RES["inputs"]:
        RES["inputs"][path] = md5(path)
        log("input md5 %s %s" % (RES["inputs"][path], path))
    return path


def sets_for(seed):
    """q1.r1's D, A, S for a seed: that seed's teacher and generator seeds, drawn as q1r1_parts.main draws them"""
    old = ys.TEACH
    ys.TEACH = old if seed == SEED else ys.init(1000 + seed)
    try:
        return [ys.draw(N_SET, torch.Generator(device=DEV).manual_seed(base + seed)) for base in (43000, 44000, 45000)]
    finally:
        ys.TEACH = old


def score_state(path, sets, tag):
    """a1, a, b, a_v of one saved state, with q1r1_parts' functions, as q1r1_parts.analyse computes them"""
    st = torch.load(path, map_location=DEV, weights_only=False)
    (xD, yD), (xA, yA), (xS, yS) = sets
    th, dS = Q.to64(st["th"]), st["dS"]
    m, P, step, ea64, Q64, ss, _ = Q.soap_parts(st["pre"], st["gB"], st["lr_call"], st["tf32"])
    rel = Q.norm(Q.add(step, dS, -1.0)) / Q.norm(dS)
    if not rel <= Q.REBUILD_REL:
        Q.stop("SOAP's step is not rebuilt (%s, rel %.3g > %g)" % (tag, rel, Q.REBUILD_REL))
    u = {"a": dS, "b": P(sg.big_grad(th, xD, yD)),
         "a_v": {n: -ss * sg.soap_back(ea64[n] / st["v_ex"][n].sqrt().add(Q.EPS), Q64[n]) for n in ea64}}
    L0 = Q.seq_losses(th, xS, yS)
    seq, steps, band, s_line = {}, {}, {}, {"a1": 1.0}

    def score(name, d):
        dec = L0 - Q.seq_losses(Q.add(th, d), xS, yS)
        if not bool(torch.isfinite(dec).all()):
            rt = Q.root_test(th, d, xA)
            Q.stop("non-finite decrease on S (%s, %s; root test %s): %s" % (name, tag, rt["band"],
                   "a step inside R's estimate: a bug" if rt["band"] == "inside" else "no reading; left R or unclassified"))
        seq[name], steps[name] = dec.cpu(), {n: v.cpu() for n, v in d.items()}
        band[name] = Q.root_test(th, d, xA)

    score("a1", dS)
    for name in ("a", "b", "a_v"):
        s, _, flag = Q.line_opt(th, u[name], xA, yA, Q.norm(dS) / Q.norm(u[name]), True, "%s %s" % (name, tag))
        if flag:
            log("  line grid flag %s %s: %s" % (name, tag, flag))
        s_line[name] = s
        score(name, Q.scale(u[name], s))
    return {"seq": seq, "steps": steps, "L0": L0.cpu(), "band": band, "s": s_line}


# ------------------------------------------------------------------------------------------------ quantities and reading rule
def quantities(x):
    """linear in (a1, a, b): x name -> per-sequence decreases, means or resample means"""
    a1, a, b = x["a1"], x["a"], x["b"]
    return {"a1": a1, "P": b, "info": a - b, "scale": a1 - a, "ZP": b - a1 / 2, "Zinfo": a - b - a1 / 2, "Zscale": a1 / 2 - a}


def boot(seq, idx):
    """name -> (mean on S, resample means over the rows of idx)"""
    mean = quantities({n: float(seq[n].mean()) for n in ("a1", "a", "b")})
    bs = quantities({n: seq[n][idx].mean(1) for n in ("a1", "a", "b")})
    return {n: (mean[n], bs[n]) for n in mean}


def below(v):
    """clears -2 SE"""
    return bool(math.isfinite(v[0]) and v[0] < -2 * v[1])


def judged(delta):
    """delta: name -> [value, SE]"""
    short = below(delta["a1"])
    return {"delta": delta, "shortfall": short, "passes": {p: short and below(delta["Z" + p]) for p in PARTS}}


def pair_step(seq_fine, seq_fail, idx):
    """delta = failing - fine on S, paired bootstrap (the same resamples for both runs)"""
    f, g = boot(seq_fine, idx), boot(seq_fail, idx)
    return judged({n: [g[n][0] - f[n][0], float((g[n][1] - f[n][1]).std())] for n in f})


def verdicts(steps):
    nshort = sum(s["shortfall"] for s in steps)
    out = {}
    for p in PARTS:
        n = sum(s["passes"][p] for s in steps)
        out[p] = {"passed": n, "verdict": "accounts" if n >= 4 else ("indeterminate" if nshort < 4 else "does not account")}
    return out


def combine(pairs):
    """contract: the combination over the unread pairs (seeds 7 and 5)"""
    out = {"pairs": len(pairs)}
    live = [pr for pr in pairs if sum(s["shortfall"] for s in pr["steps"]) >= 4]
    qual = []
    for p in ("info", "scale"):
        acc = sum(pr["verdict"][p]["verdict"] == "accounts" for pr in pairs)
        if acc >= 2 and all(pr["verdict"][p]["verdict"] == "accounts" for pr in live):
            qual.append(p)
    num = {p: sum(s["delta"][p][0] for pr in live for s in pr["steps"] if s["shortfall"]) for p in PARTS}
    den = sum(s["delta"]["a1"][0] for pr in live for s in pr["steps"] if s["shortfall"])
    out["ratio"] = {p: (num[p] / den if den != 0 else None) for p in PARTS}
    out["qualify"] = qual
    out["named"] = max(qual, key=lambda p: out["ratio"][p]) if qual else None
    return out


def seed_reading(results):
    """rate 0.025: seed s (5, 7; failing) minus seed 6 (fine), unpaired SE"""
    at = {s: {x["k"]: x for x in results[s]["states"] if abs(x["rate"] - 0.025) < 1e-12} for s in (5, 6, 7)}
    out = {}
    for s in (5, 7):
        steps = []
        for k in READ:
            x, y = at[s][k]["q"], at[6][k]["q"]
            steps.append(dict(judged({n: [x[n][0] - y[n][0], math.hypot(x[n][1], y[n][1])] for n in x}), k=k))
        out[str(s)] = {"steps": steps, "verdict": verdicts(steps)}
    return out


def reading_selftest():
    """the rule on built inputs: a shortfall put in one part only is read as that part; no shortfall is indeterminate"""
    g = torch.Generator().manual_seed(7)
    n = 256
    idx = torch.randint(0, n, (200, n), generator=g)
    base = 1.0 + 0.05 * torch.randn(n, generator=g, dtype=F64)

    def seq(a1, a, b):
        return {"a1": a1 * base, "a": a * base, "b": b * base}
    fine = seq(1.0, 1.1, 1.2)
    for fail, part in ((seq(0.3, 1.1, 1.2), "scale"), (seq(0.3, 0.4, 1.2), "info"), (seq(0.3, 0.4, 0.5), "P")):
        s = pair_step(fine, fail, idx)
        v = verdicts([s] * 5)
        assert s["shortfall"] and [p for p in PARTS if v[p]["verdict"] == "accounts"] == [part], (part, v)
        d = s["delta"]
        assert abs(d["a1"][0] - d["P"][0] - d["info"][0] - d["scale"][0]) < 1e-12
    s, z = pair_step(fine, seq(0.3, 1.1, 1.2), idx), pair_step(fine, fine, idx)
    v = verdicts([s] * 3 + [z] * 2)
    assert all(v[p]["verdict"] == "indeterminate" for p in PARTS), v
    acc = {"steps": [s] * 5, "verdict": verdicts([s] * 5)}
    ind = {"steps": [z] * 5, "verdict": verdicts([z] * 5)}
    assert combine([acc, acc, ind])["named"] == "scale" and combine([acc, ind, ind])["named"] is None
    log("reading-rule self-test OK")


# ------------------------------------------------------------------------------------------------ main
def check_item8(q6):
    """contract item 8: seed 6, rate 0.025, call 22, recomputed from its saved state"""
    path = used(os.path.join(Q1ROOT, "s6", "states", state_name(6, 0.025, 22)))
    ref = [x for x in q6["states"] if abs(x["rate"] - 0.025) < 1e-12 and x["k"] == 22]
    if len(ref) != 1:
        Q.stop("check of item 8: q1.r1 seed 6 has no reading of rate 0.025 call 22")
    got = score_state(path, sets_for(6), "check s6 r0.025 k22")
    worst = 0.0
    for n in ("a", "b", "a_v"):
        x, y = float(got["seq"][n].mean()), ref[0]["points"][n]["dec_S"]
        rel = abs(x - y) / abs(y)
        worst = max(worst, rel)
        log("CHECK item 8: %-3s decrease %.10e, q1.r1 %.10e, rel %.3e" % (n, x, y, rel))
    RES["check_item8_max_rel"] = worst
    if not worst <= CHECK_REL:
        Q.stop("check of item 8 failed: rel %.3e > %g" % (worst, CHECK_REL))
    log("CHECK item 8 OK (max rel %.3e)" % worst)


def one_state(rate, k, q1, sets, idx):
    name = state_name(SEED, rate, k)
    d = os.path.join(Q1ROOT, "smoke" if SMOKE else "s%d" % SEED)
    path = used(os.path.join(d, "states", name))
    corner = os.path.join(Q1ROOT, "s%d" % SEED, "corners", name)
    old = [x for x in q1["states"] if abs(x["rate"] - rate) < 1e-12 and x["k"] == k]
    tag = "s%d r%g k%d" % (SEED, rate, k)
    t = time.time()
    dsq = None
    if not SMOKE and os.path.exists(corner):
        c = torch.load(used(corner), map_location="cpu", weights_only=False)
        st = torch.load(path, map_location=DEV, weights_only=False)
        th = Q.to64(st["th"])
        L0, L0c = Q.seq_losses(th, *sets[2]).cpu(), c["loss_per_sequence_S_at_theta"]
        rel = float((L0 - L0c).abs().max() / L0c.abs().max())
        if not rel <= L0_REL:
            Q.stop("%s: the loss at theta on S differs from q1.r1's corner file (rel %.3g)" % (tag, rel))
        seq = {n: c["decrease_per_sequence_S"][n] for n in ("a1", "a", "b", "a_v")}
        dsq = c["decrease_per_sequence_S"].get("d")
        band = {n: (old[0]["points"][n]["root_test"] if old else
                    Q.root_test(th, {m: v.to(DEV) for m, v in c["steps_scaled"][n].items()}, sets[1][0]))
                for n in ("a1", "a", "b")}
        source = "q1.r1 corner file"
    else:
        got = score_state(path, sets, tag)
        seq, band, L0, source = got["seq"], got["band"], got["L0"], "computed"
        torch.save({"steps_scaled": got["steps"], "decrease_per_sequence_S": seq, "loss_per_sequence_S_at_theta": L0,
                    "line_s": got["s"]}, os.path.join(OUT, "corners", name))
    bm = boot(seq, idx)
    dec = {n: float(seq[n].mean()) for n in ("a1", "a", "b", "a_v")}
    av = seq["a_v"] - seq["a"]
    rec = {"rate": rate, "k": k, "source": source, "L_S": float(L0.mean()), "dec": dec,
           "q": {n: [bm[n][0], float(bm[n][1].std())] for n in bm}, "av_minus_a": [float(av.mean()), float(av[idx].mean(1).std())],
           "band": {n: band[n] for n in ("a1", "a", "b")}, "d_solved": bool(dsq is not None and old and old[0]["established"]["d_solved"]),
           "ln": None, "seconds": time.time() - t}
    if min(dec["a1"], dec["a"], dec["b"]) > 0:
        rec["ln"] = {"a1": math.log(dec["a1"]), "b": math.log(dec["b"]), "a_over_b": math.log(dec["a"] / dec["b"]),
                     "a1_over_a": math.log(dec["a1"] / dec["a"])}
    log("STATE seed %d rate %g call %d [%s]: a1 %.6e a %.6e b %.6e a_v %.6e | a_v - a %+.3e(%.2g) | L at theta on S %.6f | root test %s"
        % (SEED, rate, k, source, dec["a1"], dec["a"], dec["b"], dec["a_v"], rec["av_minus_a"][0], rec["av_minus_a"][1], rec["L_S"],
           ", ".join("%s %s (m %s)" % (n, rec["band"][n]["band"], "-" if rec["band"][n]["m"] is None else "%.3g" % rec["band"][n]["m"])
                     for n in ("a", "b", "a1"))))
    if rec["ln"]:
        log("  ln a1 = ln b + ln(a/b) + ln(a1/a): %+.4f = %+.4f %+.4f %+.4f" % (rec["ln"]["a1"], rec["ln"]["b"],
            rec["ln"]["a_over_b"], rec["ln"]["a1_over_a"]))
    return rec, seq, dsq


def vals(d):
    return "da1 %+.4e(%.2g) " % tuple(d["a1"]) + " ".join("%s %+.4e(%.2g)" % ((NAME[p],) + tuple(d[p])) for p in PARTS)


def main():
    if SMOKE and SEED != 6:
        sys.exit("q1r1u1_split.py: the smoke is seed 6")
    if ys.LOSS != "mse" or (not SMOKE and DEV != "cuda"):
        sys.exit("q1r1u1_split.py: MSE; run mode needs the GPU")
    os.makedirs(os.path.join(OUT, "corners"), exist_ok=True)
    for f in (__file__, Q.__file__, ys.__file__, Q.bso.__file__, Q.series.__file__, Q.rootR.__file__, sg.__file__):
        RES.setdefault("imports", {})[os.path.realpath(f)] = md5(f)
        log("import md5 %s  %s" % (md5(f), os.path.realpath(f)))
    log("q1.r1.u1 %s: seed %d device %s%s torch %s; %s" % (MODE, SEED, DEV, (" (%s)" % torch.cuda.get_device_name(0))
                                                           if DEV == "cuda" else "", torch.__version__, LABEL))
    torch.backends.cuda.matmul.allow_tf32 = False             # the readings are float64 (q1r1_parts.main)
    reading_selftest()
    q1 = {}
    for s in sorted({6, SEED}):
        q1[s], probs = seed_gate(s)
        if probs:
            sys.exit("ABORT: " + "; ".join(probs))
        used(os.path.join(Q1ROOT, "s%d" % s, "results.json"))
    if DEV == "cuda":
        torch.cuda.reset_peak_memory_stats()
    if not SMOKE:
        check_item8(q1[6])
    sets = sets_for(SEED)
    idx = torch.randint(0, N_SET, (NBOOT, N_SET), generator=torch.Generator().manual_seed(46000 + SEED))
    seqs, dsqs = {}, {}
    for rate in ([0.025] if SMOKE else RATES[SEED]):
        for k in ([22] if SMOKE else READ):
            rec, seqs[(rate, k)], dsqs[(rate, k)] = one_state(rate, k, q1[SEED], sets, idx)
            RES["states"].append(rec)
            dump()
    by = {(x["rate"], x["k"]): x for x in RES["states"]}

    for fine, fail in ([] if SMOKE else PAIRS[SEED]):
        steps = []
        for k in READ:
            s = dict(pair_step(seqs[(fine, k)], seqs[(fail, k)], idx), k=k)
            fr, gr = by[(fine, k)], by[(fail, k)]
            s["band"] = {"fine": fr["band"], "failing": gr["band"]}
            log("PAIR seed %d %g/%g call %d: %s | shortfall %s | passes %s" % (SEED, fine, fail, k, vals(s["delta"]),
                "yes" if s["shortfall"] else "no", ", ".join(NAME[p] for p in PARTS if s["passes"][p]) or "none"))
            if fr["ln"] and gr["ln"]:
                s["delta_ln"] = {n: gr["ln"][n] - fr["ln"][n] for n in fr["ln"]}
                log("  delta ln a1 = delta ln b + delta ln(a/b) + delta ln(a1/a): %+.4f = %+.4f %+.4f %+.4f" % tuple(
                    s["delta_ln"][n] for n in ("a1", "b", "a_over_b", "a1_over_a")))
            if fr["d_solved"] and gr["d_solved"]:                  # item 6, secondary, no verdict
                dd = dsqs[(fail, k)] - dsqs[(fine, k)]
                db = dd - (seqs[(fail, k)]["b"] - seqs[(fine, k)]["b"])
                s["delta_d"] = [float(dd.mean()), float(dd[idx].mean(1).std())]
                s["delta_d_minus_b"] = [float(db.mean()), float(db[idx].mean(1).std())]
                log("  secondary (d solved in both, order-1 CG stand-in): dd %+.4e(%.2g), d(d - b) %+.4e(%.2g)" %
                    tuple(s["delta_d"] + s["delta_d_minus_b"]))
            steps.append(s)
        v = verdicts(steps)
        RES["pairs"].append({"seed": SEED, "fine": fine, "failing": fail, "steps": steps, "verdict": v})
        log("VERDICT seed %d pair %g/%g (%d of 5 steps have a shortfall): %s" % (SEED, fine, fail,
            sum(s["shortfall"] for s in steps), "; ".join("%s %s (passes %d)" % (NAME[p], v[p]["verdict"], v[p]["passed"])
                                                          for p in PARTS)))
        suffix = "_r%g" % fail if SEED == 5 else ""
        for p, key in (("P", "nP"), ("info", "ninfo"), ("scale", "nscale")):
            print("%s_s%d%s = %d" % (key, SEED, suffix, v[p]["passed"]), flush=True)

    if not SMOKE:
        results = {SEED: RES}
        for s in (5, 6, 7):
            f = os.path.join(OUT, "..", "s%d" % s, "split.json")
            if s != SEED and os.path.exists(f):
                with open(f) as fh:
                    r = json.load(fh)
                if r.get("complete") and r["imports"].get(os.path.realpath(__file__)) == md5(__file__):
                    results[s] = r
                    used(f)
        if len(results) == 3:
            unread = results[5]["pairs"] + results[7]["pairs"]
            c = combine(unread)
            RES["combination"] = c
            log("COMBINATION over the unread pairs (seed 7: 1, seed 5: 2): qualify %s; sum h / sum da1 over the shortfall steps of "
                "the determinate pairs: %s" % ([NAME[p] for p in c["qualify"]] or "none", "; ".join(
                    "%s %s" % (NAME[p], "-" if c["ratio"][p] is None else "%.3f" % c["ratio"][p]) for p in PARTS)))
            if c["named"] is None:
                log("NAMED: none.  No part is named first by this task; state against P stays open (item 6 where d is solved).")
            else:
                v6 = results[6]["pairs"][0]["verdict"][c["named"]]["verdict"]
                outside = sum(1 for pr in unread if sum(s["shortfall"] for s in pr["steps"]) >= 4 for s in pr["steps"]
                              if s["shortfall"] and any(s["band"][r][n]["band"] != "inside" for r in s["band"] for n in s["band"][r]))
                log("NAMED: %s (%s).  Seed 6 (not counted): %s %s there, so it is not what carries the seed 6 difference.  "
                    "Conditional at the %d counted steps with a point not estimated inside R." % (NAME[c["named"]],
                    "the gradient memory is the first part to replace" if c["named"] == "info" else "the step's scale",
                    NAME[c["named"]], v6, outside) if v6 != "accounts" else
                    "NAMED: %s.  Seed 6: it ACCOUNTS there, against the prediction fixed before the run: report." % NAME[c["named"]])
            sr = seed_reading(results)
            RES["seed_reading"] = sr
            for s in ("5", "7"):
                for x in sr[s]["steps"]:
                    log("SEED reading rate 0.025 call %d, seed %s - seed 6: %s | shortfall %s" % (x["k"], s, vals(x["delta"]),
                        "yes" if x["shortfall"] else "no"))
                log("SEED reading seed %s: %s (three seeds give no cause)" % (s, "; ".join("%s %s (passes %d)" %
                    (NAME[p], sr[s]["verdict"][p]["verdict"], sr[s]["verdict"][p]["passed"]) for p in PARTS)))
        else:
            log("combination and seed reading: wait for the other seeds (complete results present for %s)" % sorted(results))
    if DEV == "cuda":
        RES["peak_GPU_MiB"] = torch.cuda.max_memory_allocated() / 2 ** 20
        log("peak GPU memory %.0f MiB (stated limit 12000)" % RES["peak_GPU_MiB"])
    RES["complete"] = True
    RES["seconds"] = time.time() - T0
    dump()
    log("done in %.0f s" % RES["seconds"])


if __name__ == "__main__":
    main()
