#!/usr/bin/env python
"""q1r1u2u1_exch.py -- q1.r1.u2.u1 (contract bs_optimizer/theory/inbox/q1.r1.u2.u1.md).  MEASURE-ONLY, per step only.

Seed 6, MSE.  r = fine run (rate 0.025), f = failing run (rate 0.03), matched calls 22 37 52 77 97.  No replay, no CG.
theta_x: run x's weights before the call.  P_y: run y's SOAP preconditioner at that call (q1r1_parts.soap_parts, unchanged).
B_xy: decrease on S of u = P_y g_D(theta_x) at its line optimum on A.  B_rr, B_ff are DF91's b; B_fr, B_rf are new.
  h_P = B_ff - B_rr = H_P + H_th          H_P = [(B_ff - B_fr) + (B_rf - B_rr)]/2   H_th = [(B_fr - B_rr) + (B_ff - B_rf)]/2
  J = (B_ff - B_fr) - (B_rf - B_rr)       ordering 1: P1 = B_ff - B_fr, T1 = B_fr - B_rr;  ordering 2: P2 = B_rf - B_rr,
                                          T2 = B_ff - B_rf                       [identities of the four measured numbers]
The B are stand-ins at SOAP's P, not the best step.  The capped split scores a corner with m = 1/rho >= 1 at 0.999/m of its
step, m from the order-24 root test on A [truncation: finite order; an estimate of R's edge along u, not shown to minimise the
loss on the segment].
Disclosed choices (no verdict on the four parts rests on them): line grid centred at |dS_x| / |u| (q1r1_parts' own grid);
"the other part larger" in a capped split = its point value the more negative (as the contract's ordering test).
smoke: q1.r1's CPU-smoke state (rate 0.025, call 22) taken as both runs, 64 sequences per set; B_fr = B_rr and B_rf = B_ff
must hold exactly, H_P = H_th = 0; no number is kept.
Env: YOUT, YDEV, YLOSS=mse, YSEED=6 (required); YBENCH (bench modules; default this file's directory).  argv[1]: smoke | run.
"""
import hashlib
import json
import math
import os
import sys
import time

MODE = sys.argv[1] if len(sys.argv) > 1 else ""
if MODE not in ("smoke", "run"):
    sys.exit("usage: q1r1u2u1_exch.py smoke|run")
for _v in ("YOUT", "YDEV", "YLOSS", "YSEED"):
    if _v not in os.environ:
        sys.exit("q1r1u2u1_exch.py: %s must be set" % _v)
if os.environ["YLOSS"] != "mse" or os.environ["YSEED"] != "6":
    sys.exit("q1r1u2u1_exch.py: YLOSS=mse YSEED=6 only")

HERE = os.path.dirname(os.path.realpath(__file__))
BENCH = os.path.realpath(os.environ.get("YBENCH", HERE))
sys.path.insert(0, BENCH)
import q1r1_parts as Q  # noqa: E402  (reads argv[1] = smoke|run and the Y* variables; its stop() writes YOUT/results.json)
import torch  # noqa: E402

ys, sg, DEV, F64 = Q.ys, Q.sg, Q.DEV, torch.float64
SMOKE, OUT, N_SET, NBOOT = Q.SMOKE, Q.OUT, Q.N_SET, Q.NBOOT
SCRATCH = os.environ["SCRATCH"]
Q1ROOT = os.path.join(SCRATCH, "hn_logs/bso_q1r1")
U1ROOT = os.path.join(SCRATCH, "hn_logs/bso_q1r1u1")
SEED, RATE = 6, {"r": 0.025, "f": 0.03}
CALLS = [22, 37, 52, 77, 97]
CORNERS = ("rr", "ff", "fr", "rf")                      # (state, preconditioner)
CHECK_REL, L0_REL, ID_TOL = 1e-3, 1e-4, 1e-10
CAP = 0.999
T0 = time.time()
LABEL = ("preliminary, 1 seed, per step only (BS section 8), single problem; B are stand-ins at SOAP's P, not the best step; "
         "line optima are over the real loss and may leave the estimated R; inside/outside: root test at order %d on set A "
         "[truncation: finite K; an estimate of R]%s" % (Q.KRT, "; SMOKE, nothing measured is kept" if SMOKE else ""))
RES = {"task": "q1.r1.u2.u1", "labels": LABEL, "seed": SEED, "mode": MODE, "calls": [], "inputs": {}, "complete": False}


def log(*a):
    print("[%7.1fs]" % (time.time() - T0), *a, flush=True)


def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def dump():
    tmp = os.path.join(OUT, "exch.json.tmp")
    with open(tmp, "w") as f:
        json.dump(RES, f, indent=1, default=str)
    os.replace(tmp, os.path.join(OUT, "exch.json"))


def used(path):
    """log the md5 of an input (read only)"""
    if path not in RES["inputs"]:
        RES["inputs"][path] = md5(path)
        log("input md5 %s %s" % (RES["inputs"][path], path))
    return path


def state_path(run, k):
    d = os.path.join(Q1ROOT, "smoke" if SMOKE else "s%d" % SEED, "states")
    return os.path.join(d, "s%d_r%g_k%d.pt" % (SEED, RATE["r" if SMOKE else run], k))


def saved_corner(run, k):
    """q1.r1's corner file of this state, else q1.r1.u1's (the three states q1.r1 did not score)"""
    name = "s%d_r%g_k%d.pt" % (SEED, RATE[run], k)
    for root in (Q1ROOT, U1ROOT):
        p = os.path.join(root, "s%d" % SEED, "corners", name)
        if os.path.exists(p):
            return p
    Q.stop("no saved corner file for %s" % name)


def load_run(run, k):
    """theta, SOAP's P and step size of one saved state; SOAP's step rebuilt to REBUILD_REL (verification 1)"""
    st = torch.load(used(state_path(run, k)), map_location=DEV, weights_only=False)
    th, dS = Q.to64(st["th"]), st["dS"]
    _, P, step, _, _, _, _ = Q.soap_parts(st["pre"], st["gB"], st["lr_call"], st["tf32"])
    rel = Q.norm(Q.add(step, dS, -1.0)) / Q.norm(dS)
    if not rel <= Q.REBUILD_REL:
        Q.stop("SOAP's step is not rebuilt (run %s call %d, rel %.3g > %g)" % (run, k, rel, Q.REBUILD_REL))
    return {"th": th, "dS": dS, "P": P, "rebuild_rel": rel}


# ------------------------------------------------------------------------------------------------ quantities and reading rule
def quantities(b):
    """linear in the four B: b corner -> per-sequence decreases, means or resample means"""
    rr, ff, fr, rf = b["rr"], b["ff"], b["fr"], b["rf"]
    h = ff - rr
    q = {"hP": h, "P1": ff - fr, "T1": fr - rr, "P2": rf - rr, "T2": ff - rf}
    q["HP"] = 0.5 * (q["P1"] + q["P2"])
    q["Ht"] = 0.5 * (q["T1"] + q["T2"])
    q["J"] = q["P1"] - q["P2"]
    q["ZP"] = q["HP"] - h / 2
    q["Zt"] = q["Ht"] - h / 2
    return q


def stats(seq, idx):
    """name -> [mean on S, SE over the paired resamples (rows of idx)]"""
    mean = quantities({c: float(seq[c].mean()) for c in CORNERS})
    bs = quantities({c: seq[c][idx].mean(1) for c in CORNERS})
    return {n: [mean[n], float(bs[n].std())] for n in mean}


def below(v):
    """clears -2 SE"""
    return bool(math.isfinite(v[0]) and v[0] < -2 * v[1])


def free_of_order(q, part):
    """not ordering-dependent: in neither ordering is the other part's point value the more negative"""
    mine, other = ("P", "T") if part == "HP" else ("T", "P")
    return not (q[other + "1"][0] < q[mine + "1"][0] or q[other + "2"][0] < q[mine + "2"][0])


def read_rule(calls):
    """calls: list of (k, stats) -> the contract's reading rule"""
    count = [(k, q) for k, q in calls if below(q["hP"])]
    n = len(count)
    need = max(3, math.ceil(3 * n / 4))
    out = {"n": n, "need": need, "counting": [k for k, _ in count], "parts": {}}
    for part, z in (("HP", "ZP"), ("Ht", "Zt")):
        passed = [(k, q) for k, q in count if below(q[z])]
        free = [k for k, q in passed if free_of_order(q, part)]
        out["parts"][part] = {"passed": [k for k, _ in passed], "free_of_order": free,
                              "accounts": bool(n >= 3 and len(passed) >= need)}
    p, t = out["parts"]["HP"], out["parts"]["Ht"]
    if p["accounts"] and len(p["free_of_order"]) >= 3:
        out["end"] = "P"
    elif t["accounts"] and len(t["free_of_order"]) >= 3:
        out["end"] = "S"
    elif p["accounts"] or t["accounts"]:
        out["end"] = "E"
    else:
        out["end"] = "N"
    out["njpos"] = sum(q["J"][0] > 0 for _, q in calls)
    return out


def capped_limit(end, counting, capped):
    """contract 'Outside R': the named part is limited to the real-loss line optimum if the capped split has the other part
    larger (point value more negative) at 2 or more counting calls.  capped: k -> stats or None."""
    mine, other = ("HP", "Ht") if end == "P" else ("Ht", "HP")
    printed = [k for k in counting if capped.get(k) is not None]
    larger = [k for k in printed if capped[k][other][0] < capped[k][mine][0]]
    return {"other_larger_at": larger, "unprinted_counting_calls": [k for k in counting if k not in printed],
            "limited": len(larger) >= 2}


def reading_selftest():
    """verification 4: built inputs give (P), (S), (E) and (N); dyadic values, so an exact tie stays an exact tie"""
    g = torch.Generator().manual_seed(7)
    n = 256
    idx = torch.randint(0, n, (200, n), generator=g)
    base = torch.randint(48, 80, (n,), generator=g).to(F64) / 64

    def call(rr, ff, fr, rf):
        return stats({"rr": rr * base, "ff": ff * base, "fr": fr * base, "rf": rf * base}, idx)

    def run(q, m=5):
        return read_rule([(k, q) for k in CALLS[:m]])
    P, S = call(2.0, 1.0, 2.0, 1.0), call(2.0, 1.0, 1.0, 2.0)
    E, N = call(2.0, 1.0, 1.25, 0.75), call(2.0, 1.0, 1.5, 1.5)
    for want, q in (("P", P), ("S", S), ("E", E), ("N", N)):
        got = run(q)
        assert got["end"] == want, (want, got)
        assert abs(q["hP"][0] - q["HP"][0] - q["Ht"][0]) < 1e-12
    assert run(E)["njpos"] == 5 and run(P)["njpos"] == 0                         # J = P1 - P2: +1 in E, 0 in P
    assert run(P, 2)["end"] == "N" and run(P, 3)["end"] == "P"                    # fewer than 3 counting calls: nothing accounts
    z = call(1.0, 1.0, 1.0, 1.0)
    assert read_rule([(k, z) for k in CALLS])["n"] == 0
    assert read_rule([(22, P), (37, z), (52, P), (77, P), (97, S)])["end"] == "P"     # 3 of 4 counting calls
    assert read_rule([(22, P), (37, z), (52, P), (77, S), (97, S)])["end"] == "N"
    assert capped_limit("P", [22, 52, 77], {22: S, 52: S, 77: P})["limited"]
    assert not capped_limit("P", [22, 52, 77], {22: S, 52: P, 77: None})["limited"]
    log("reading-rule self-test OK (P, S, E, N)")


# ------------------------------------------------------------------------------------------------ one call
def one_call(k, sets, idx):
    t = time.time()
    (xD, yD), (xA, yA), (xS, yS) = sets
    run = {x: load_run(x, k) for x in ("r", "f")}
    gD = {x: sg.big_grad(run[x]["th"], xD, yD) for x in run}
    L0 = {x: Q.seq_losses(run[x]["th"], xS, yS) for x in run}
    u = {x + y: run[y]["P"](gD[x]) for x in run for y in run}                          # key: (state x, preconditioner y)

    seq, cap, info, steps = {}, {}, {}, {}
    for c in CORNERS:
        x = c[0]
        th, tag = run[x]["th"], "B_%s call %d" % (c, k)
        s, _, flag = Q.line_opt(th, u[c], xA, yA, Q.norm(run[x]["dS"]) / Q.norm(u[c]), True, tag)
        d = Q.scale(u[c], s)
        rt = Q.root_test(th, d, xA)

        def score(step, what):
            dec = L0[x] - Q.seq_losses(Q.add(th, step), xS, yS)
            if not bool(torch.isfinite(dec).all()):
                band = Q.root_test(th, step, xA)["band"]
                Q.stop("non-finite decrease on S (%s%s; root test %s): %s" % (tag, what, band,
                       "a step inside R's estimate: a bug" if band == "inside" else "no reading; left R or unclassified"))
            return dec.cpu()
        seq[c] = score(d, "")
        m = rt["m"]
        if m is None:
            cap[c] = None
        elif m >= 1:
            cap[c] = score(Q.scale(d, CAP / m), " capped")
        else:
            cap[c] = seq[c]
        steps[c] = {n: v.cpu() for n, v in d.items()}
        info[c] = {"dec": float(seq[c].mean()), "s": s, "grid_flag": flag or None, "root_test": rt,
                   "capped_dec": None if cap[c] is None else float(cap[c].mean()), "cap_set": bool(m is not None and m >= 1)}

    rec = {"k": k, "corners": info, "L_S": {x: float(L0[x].mean()) for x in L0},
           "rebuild_rel": {x: run[x]["rebuild_rel"] for x in run},
           "theta_dist": Q.norm(Q.add(run["f"]["th"], run["r"]["th"], -1.0)) / Q.norm(run["r"]["th"]),
           "cos_Pg": {x: float(sum((u[x + "r"][n] * u[x + "f"][n]).sum() for n in u[x + "r"]))
                      / (Q.norm(u[x + "r"]) * Q.norm(u[x + "f"])) for x in run}}

    if not SMOKE:                                                                       # verification 2
        rec["check_saved"] = {}
        for x in ("r", "f"):
            old = torch.load(used(saved_corner(x, k)), map_location="cpu", weights_only=False)
            L0c = old["loss_per_sequence_S_at_theta"]
            rel0 = float((L0[x].cpu() - L0c).abs().max() / L0c.abs().max())
            if not rel0 <= L0_REL:
                Q.stop("run %s call %d: the loss at theta on S differs from the saved file (rel %.3g)" % (x, k, rel0))
            new, ref = float(seq[x + x].mean()), float(old["decrease_per_sequence_S"]["b"].mean())
            rel = abs(new - ref) / abs(ref)
            rec["check_saved"][x] = {"B": new, "saved_b": ref, "rel": rel, "loss_rel": rel0}
            log("CHECK call %d run %s: B_%s%s %.10e, saved b %.10e, rel %.3e" % (k, x, x, x, new, ref, rel))
            if not rel <= CHECK_REL:
                Q.stop("B_%s%s at call %d does not match the saved b (rel %.3e > %g)" % (x, x, k, rel, CHECK_REL))

    q = stats(seq, idx)                                                                 # verification 3
    for a, b in (("HP", "Ht"), ("P1", "T1"), ("P2", "T2")):
        if not abs(q["hP"][0] - q[a][0] - q[b][0]) <= ID_TOL:
            Q.stop("identity h_P = %s + %s fails at call %d" % (a, b, k))
    qc = None if any(cap[c] is None for c in CORNERS) else stats(cap, idx)
    rec["q"], rec["q_capped"], rec["seconds"] = q, qc, time.time() - t

    os.makedirs(os.path.join(OUT, "corners"), exist_ok=True)
    torch.save({"steps_scaled": steps, "decrease_per_sequence_S": seq, "decrease_per_sequence_S_capped": cap,
                "loss_per_sequence_S_at_theta": {x: L0[x].cpu() for x in L0}, "info": info},
               os.path.join(OUT, "corners", "s%d_k%d.pt" % (SEED, k)))

    log("CALL %d: B_rr %.6e B_ff %.6e B_fr %.6e B_rf %.6e | L on S theta_r %.6f theta_f %.6f | |th_f - th_r|/|th_r| %.4e | "
        "cos(P_r g, P_f g) at theta_r %.4f at theta_f %.4f" % ((k,) + tuple(info[c]["dec"] for c in CORNERS)
        + (rec["L_S"]["r"], rec["L_S"]["f"], rec["theta_dist"], rec["cos_Pg"]["r"], rec["cos_Pg"]["f"])))
    for c in CORNERS:
        i = info[c]
        log("  B_%s: line s %.6g grid flag %s | root test %s (m %s)%s" % (c, i["s"], i["grid_flag"] or "-",
            i["root_test"]["band"], "-" if i["root_test"]["m"] is None else "%.4g" % i["root_test"]["m"],
            " | capped dec %.6e" % i["capped_dec"] if i["cap_set"] else ""))
    return rec, seq


def pair(q, names):
    return " ".join("%s %+.4e(%.2g)" % ((n,) + tuple(q[m])) for n, m in names)


NAMES = (("h_P", "hP"), ("H_P", "HP"), ("H_th", "Ht"), ("J", "J"), ("P1", "P1"), ("T1", "T1"), ("P2", "P2"), ("T2", "T2"))
END = {"P": "(P) SOAP's preconditioner carries h_P",
       "S": "(S) the state carries h_P",
       "E": "(E) the split depends on the exchange ordering; nothing named",
       "N": "(N) no part accounts (shared, or unresolved); nothing named"}


def main():
    for f in (__file__, Q.__file__, ys.__file__, Q.bso.__file__, Q.series.__file__, Q.rootR.__file__, sg.__file__):
        RES.setdefault("imports", {})[os.path.realpath(f)] = md5(f)
        log("import md5 %s  %s" % (md5(f), os.path.realpath(f)))
    log("q1.r1.u2.u1 %s: seed %d device %s%s torch %s; %s" % (MODE, SEED, DEV, (" (%s)" % torch.cuda.get_device_name(0))
                                                             if DEV == "cuda" else "", torch.__version__, LABEL))
    torch.backends.cuda.matmul.allow_tf32 = False             # the readings are float64 (q1r1_parts.main)
    reading_selftest()
    if DEV == "cuda":
        torch.cuda.reset_peak_memory_stats()
    sets = [ys.draw(N_SET, torch.Generator(device=DEV).manual_seed(base + SEED)) for base in (43000, 44000, 45000)]
    idx = torch.randint(0, N_SET, (NBOOT, N_SET), generator=torch.Generator().manual_seed(46000 + SEED))
    seqs = {}
    for k in ([22] if SMOKE else CALLS):
        rec, seqs[k] = one_call(k, sets, idx)
        RES["calls"].append(rec)
        dump()

    if SMOKE:
        rec, s = RES["calls"][0], seqs[22]
        ok = torch.equal(s["fr"], s["rr"]) and torch.equal(s["rf"], s["ff"])
        ok = ok and all(q[n][0] == 0.0 for q in (rec["q"], rec["q_capped"]) if q is not None for n in ("HP", "Ht"))
        if not ok:
            Q.stop("smoke: the same state taken as both runs does not give B_fr = B_rr, B_rf = B_ff, H_P = H_th = 0")
        log("SMOKE CHECK OK: B_fr = B_rr and B_rf = B_ff exactly, H_P = H_th = 0")
    else:
        log("TABLE per call, value(paired SE):")
        for rec in RES["calls"]:
            log("  call %d: %s" % (rec["k"], pair(rec["q"], NAMES)))
        for rec in RES["calls"]:
            log("  call %d capped [truncation: order-%d root test; secondary, no verdict]: %s" % (rec["k"], Q.KRT,
                "unprinted (a corner has no estimate)" if rec["q_capped"] is None else pair(rec["q_capped"], NAMES[:3])))
        out = read_rule([(rec["k"], rec["q"]) for rec in RES["calls"]])
        RES["reading"] = out
        log("counting calls (h_P < -2 SE): %s (n = %d; a part accounts if it passes at least %d of them and n >= 3)"
            % (out["counting"], out["n"], out["need"]))
        for part, name in (("HP", "H_P"), ("Ht", "H_th")):
            p = out["parts"][part]
            log("  %s passes %s, of these free of the ordering dependence %s: %s" % (name, p["passed"], p["free_of_order"],
                "accounts" if p["accounts"] else "does not account"))
        log("END STATE: %s [line optima; points outside the estimated R are measured stand-ins outside the target]"
            % END[out["end"]])
        if out["end"] in ("P", "S"):
            lim = capped_limit(out["end"], out["counting"], {rec["k"]: rec["q_capped"] for rec in RES["calls"]})
            RES["capped_limit"] = lim
            log("  capped split beside it: the other part is larger at counting calls %s; unprinted counting calls %s -> %s"
                % (lim["other_larger_at"], lim["unprinted_counting_calls"],
                   "the statement is LIMITED to the real-loss line optimum" if lim["limited"] else "no limitation from it"))
        print("nstate_s6 = %d" % len(out["parts"]["Ht"]["passed"]), flush=True)
        print("npre_s6 = %d" % len(out["parts"]["HP"]["passed"]), flush=True)
        print("njpos_s6 = %d" % out["njpos"], flush=True)
    if DEV == "cuda":
        RES["peak_GPU_MiB"] = torch.cuda.max_memory_allocated() / 2 ** 20
        log("peak GPU memory %.0f MiB (stated limit 12000)" % RES["peak_GPU_MiB"])
    RES["complete"] = True
    RES["seconds"] = time.time() - T0
    dump()
    log("done in %.0f s" % RES["seconds"])


if __name__ == "__main__":
    main()
