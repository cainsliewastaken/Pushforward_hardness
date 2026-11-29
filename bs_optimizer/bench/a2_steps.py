#!/usr/bin/env python
"""a2_steps.py -- A2 (contract active/inbox/2026-11-29_1700_worker_A2-contract-v2.md, section 4).  MEASURE-ONLY.

Published SOAP on MSE, one seed per process (yardstick_seq fixes the teacher and the held-out set from YSEED at import), the
rates in YRATES, steps 1..YSTEPS of the K = 600 schedule.  Pool and loop as bso.make_pool / bso.run_soap, line for line.
Per step t, d_t = theta_{t+1} - theta_t (SOAP's actual step, float64 difference of the float32 states):
  m_B  = Theorem 3's max_u r_u on the step's own 32-sequence batch: 1 / srcR.theorem3_inv_m via srcR.evaluate(certify=False)
         [exact as a definition; the root-finding is NOT certified]; with the attaining source and a pole-type flag
         (tanh / softmax: removable in this model, H1 Corollary, so they bound S and not R).  m_B / eta_t is reported.
  m_P  = the same on a fixed probe set P (YNP fresh sequences, seed 42000 + YSEED), every YPEVERY steps.
  dL_P = L_P(theta_{t+1}) - L_P(theta_t), float64 on the exact cast of the float32 state.
  held = held-out loss every 10 steps (float32, as bso.py): the reproduction gate against the F1c json (relative 1e-4).
Never computed: m_hat, the root test, edge_lin.  A step with m >= 1 is "outside S (membership in R undecided)", never "outside R".
Checks (section 4 item 6): (a) at the first non-zero step (step 2: published SOAP skips its update at step 1), the two runs of a
pair take proportional steps, d_fail / eta_fail = d_fine / eta_fine to relative 1e-5 (float32 rounding of the states), and
m_B(d_fail) / m_B(d_fine) equals the rate ratio to relative 1e-4; (b) srcR homogeneity, exact: m(rho d) = rho m(d) to 1e-6.
YMSTUB=1 replaces m by ||d|| (homogeneous of degree 1, NOT m): debug of the loop only; every output is then labelled STUB.
Env: YOUT (required), YLOSS=mse (required), YSEED, YRATES, YSTEPS (150), YK (600), YNP (256), YPEVERY (5), YEVALMAX (120 s),
     YTMAX (soft deadline, 3300 s), YREF (F1c json; default by seed), YNOGATE (debug only), YMSTUB, YKG, YM, YCAP.
Labels: 1 seed per process; each pair is one seed; preliminary.
"""
import hashlib
import json
import math
import os
import signal
import sys
import time

if os.environ.get("YLOSS") != "mse":
    sys.exit("a2_steps.py: YLOSS=mse must be set (before yardstick_seq is imported)")
for _v in ("YOUT",):
    if _v not in os.environ:
        sys.exit("a2_steps.py: %s must be set" % _v)

import torch  # noqa: E402

HERE = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, HERE)
import yardstick_seq as ys  # noqa: E402
import bso  # noqa: E402
import srcR  # noqa: E402

SOAP_DIR = os.path.join(os.environ["SCRATCH"], "swin_long24/code/optimizer/bench/third_party/soap")
sys.path.insert(0, SOAP_DIR)
from soap import SOAP  # noqa: E402

E, DEV, B = ys.E, ys.DEV, ys.B
F64 = torch.float64
T0 = time.time()
OUT = os.environ["YOUT"]
SEED = ys.SEED
RATES = [float(r) for r in E("YRATES", "0.025,0.03").split(",") if r]
STEPS, K = int(E("YSTEPS", "150")), int(E("YK", "600"))
NP_, PEVERY = int(E("YNP", "256")), int(E("YPEVERY", "5"))
EVALMAX, TMAX = int(float(E("YEVALMAX", "120"))), float(E("YTMAX", "3300"))
STUB, NOGATE = E("YMSTUB", "0") == "1", E("YNOGATE", "0") == "1"
CFG = {"KG": int(E("YKG", "16")), "M": int(E("YM", "256")), "ETA": 0.02, "CAP": int(E("YCAP", "2048"))}
REF_MD5 = {5: "a9c0fb6cf1e25e3021ed3687fa3335ba", 6: "f255250964aaf4cf1ff6ee0b38ca76f1", 7: "70bcfd390e445f7d4005707c4acf4dac"}
REF = E("YREF", os.path.join(os.environ["SCRATCH"], "hn_logs/bso_A1_sweep0b/mse_s%d.json" % SEED))
PAIRS = {5: [(0.04, 0.05), (0.02, 0.025)], 6: [(0.025, 0.03)], 7: [(0.02, 0.025)]}     # (fine, failing), contract section 4
GATE_REL, PROP_REL, MRATIO_REL, HOMOG_REL = 1e-4, 1e-5, 1e-4, 1e-6
LABEL = ("STUB m = ||d|| (not m; debug only)" if STUB else
         "m = Theorem 3 max_u r_u, zeros by srcR Newton, not certified; S = {m<1} subset of R; 1 seed, preliminary")
SMOKE = STEPS <= 5
RES = {"labels": LABEL, "seed": SEED, "rates": RATES, "steps": STEPS, "K": K, "stub": STUB, "nogate": NOGATE, "smoke": SMOKE,
       "complete": False, "cfg": CFG, "flags": [], "runs": {}, "checks": {}, "timing": {}}
os.makedirs(OUT, exist_ok=True)
RESF = os.path.join(OUT, "results_s%d.json" % SEED)


def log(*a):
    print("[%8.1fs]" % (time.time() - T0), *a, flush=True)


def md5(path):
    with open(path, "rb") as f:
        return hashlib.md5(f.read()).hexdigest()


def dump():
    tmp = RESF + ".tmp"
    with open(tmp, "w") as f:
        json.dump(RES, f, indent=1, default=str)
    os.replace(tmp, RESF)


class EvalTimeout(Exception):
    pass


def _alarm(signum, frame):
    raise EvalTimeout()


signal.signal(signal.SIGALRM, _alarm)


def norm(d):
    return math.sqrt(sum(float((v * v).sum()) for v in d.values()))


def scale(d, s):
    return {k: s * v for k, v in d.items()}


def src_name(key):
    kd, a = key[0], key[2]
    return ("%s%d" % (srcR.KIND[kd], a)) if kd < 2 else srcR.LN_NAMES[a]


def m_of(th, d, X, setname):
    """m(d) on the set X (tokens) at th; dict with m, ok, the attaining source, its pole-type flag, seconds."""
    t = time.time()
    if STUB:
        return {"m": norm(d), "ok": True, "src": "STUB", "pole": None, "seq": None, "pos": None, "s": time.time() - t}
    if norm(d) == 0.0:
        return {"m": 0.0, "ok": True, "src": None, "pole": None, "seq": None, "pos": None, "s": 0.0, "note": "zero step"}
    S = srcR.Set(setname, X, th)
    signal.alarm(max(EVALMAX, 1))
    try:
        ev = srcR.evaluate(th, d, S, CFG, certify=False, log=lambda *a: None)
    except EvalTimeout:
        return {"m": None, "ok": False, "src": None, "pole": None, "seq": None, "pos": None, "s": time.time() - t,
                "note": "unresolved: over YEVALMAX %d s" % EVALMAX}
    finally:
        signal.alarm(0)
    im = ev["inv_m"]
    m = 1.0 / im if (math.isfinite(im) and im > 0) else None
    best = None
    for k in ev["zeros"].z:
        z = ev["zeros"].nearest(k)
        if z is not None and (best is None or abs(z[0]) < best[1]):
            best = (k, abs(z[0]))
    out = {"m": m, "ok": bool(ev["ok"]) and m is not None, "src": None, "pole": None, "seq": None, "pos": None,
           "s": time.time() - t, "flags": ev.get("flags", []), "n_candidates": ev.get("n_candidates")}
    if best is not None:
        k = best[0]
        out.update({"src": src_name(k), "pole": k[0] < 2, "seq": int(k[1]), "pos": int(k[3])})
        if m is not None and abs(best[1] * m - 1) > 1e-9:
            out["flags"] = out["flags"] + ["attaining zero %.12g does not give 1/m %.12g" % (best[1], 1 / m)]
    if m is None:
        out["note"] = "unresolved: no finite 1/m for a non-zero step"
    return out


@torch.no_grad()
def loss64(p32, x, y):
    p = {k: v.detach().to(F64) for k, v in p32.items()}
    return float(ys.loss_fn(ys.fwd(p, x), y.to(F64)))


def ref_held():
    if md5(REF) != REF_MD5.get(SEED):
        sys.exit("ABORT: %s md5 %s is not the F1c json md5 %s" % (REF, md5(REF), REF_MD5.get(SEED)))
    r = json.load(open(REF))["res"]
    return {float(a["arm"]["lr0"]): {int(s): h for s, _, h in a["hl"]} for a in r if a["arm"].get("opt") == "soap"}


def run(lr0, pool, xP, yP, refh, deadline):
    """bso.run_soap's loop, steps 1..STEPS of the K schedule, with the per-step measurements."""
    p = {k: v.clone().requires_grad_(True) for k, v in ys.init(SEED).items()}
    opt = SOAP(list(p.values()), lr=lr0, betas=(0.9, 0.95), weight_decay=0.0, precondition_frequency=10)
    shapes = [v.shape for v in p.values()]
    flops, rows, held, gate = 0.0, [], [], {"checked": 0, "max_rel": 0.0, "pass": True}
    first = None
    LP = loss64(p, xP, yP)
    R = {"lr0": lr0, "rows": rows, "held": held, "gate": gate, "complete": False}
    RES["runs"][str(lr0)] = R
    for k in range(1, STEPS + 1):
        if time.time() > deadline:
            RES["flags"].append("soft deadline reached at rate %g step %d" % (lr0, k))
            break
        x, y = pool[0][(k - 1) * B:k * B], pool[1][(k - 1) * B:k * B]
        eta = lr0 * (1 - (k - 1) / K)
        for g in opt.param_groups:
            g["lr"] = eta
        opt.zero_grad()
        ys.loss_fn(ys.fwd(p, x), y).backward()
        old = {n: v.detach().clone() for n, v in p.items()}
        opt.step()
        flops += 3 * bso.F_FWD + sum(4 * bso.rot_flops(s) for s in shapes)
        if k == 1 or k % 10 == 0:
            flops += sum((10 if k == 1 else 4) * (s[0] ** 3 + s[1] ** 3) for s in shapes if len(s) == 2)
        th = {n: v.to(F64) for n, v in old.items()}
        d = {n: p[n].detach().to(F64) - th[n] for n in p}
        dn = norm(d)
        LPn = loss64(p, xP, yP)
        row = {"k": k, "eta": eta, "dnorm": dn, "L_P": LPn, "dL_P": LPn - LP}
        LP = LPn
        mb = m_of(th, d, x, "B")
        row.update({"mB": mb["m"], "mB_over_eta": (mb["m"] / eta if mb["m"] is not None else None), "mB_ok": mb["ok"],
                    "mB_src": mb["src"], "mB_pole": mb["pole"], "mB_seq": mb["seq"], "mB_pos": mb["pos"], "mB_s": mb["s"],
                    "mB_flags": mb.get("flags", []), "mB_note": mb.get("note")})
        if k % PEVERY == 0:
            mp = m_of(th, d, xP, "P")
            row.update({"mP": mp["m"], "mP_ok": mp["ok"], "mP_src": mp["src"], "mP_pole": mp["pole"], "mP_s": mp["s"],
                        "mP_note": mp.get("note")})
        if first is None and dn > 0:
            first = {"k": k, "eta": eta, "d": {n: v.cpu() for n, v in d.items()}, "th": {n: v.cpu() for n, v in th.items()},
                     "x": x.cpu(), "mB": mb["m"]}
        if k % ys.EVAL == 0:
            with torch.no_grad():
                h = ys.held({kk: v.detach() for kk, v in p.items()})
            ref = refh.get(lr0, {}).get(k)
            rel = abs(h - ref) / abs(ref) if ref is not None else None
            held.append({"k": k, "flops": flops, "held": h, "ref": ref, "rel": rel})
            gate["checked"] += 1
            if rel is None or rel > GATE_REL:
                gate["pass"] = False
            if rel is not None:
                gate["max_rel"] = max(gate["max_rel"], rel)
            log("rate %g step %d held %.6f ref %s rel %s" % (lr0, k, h, ref, rel))
            if not gate["pass"] and not NOGATE:
                RES["flags"].append("REPRO MISMATCH at rate %g step %d (held %.6f, ref %s): stopped" % (lr0, k, h, ref))
                dump()
                return R, first
        mstr = ("%.4g" % mb["m"]) if mb["m"] is not None else "unresolved"
        log("rate %g step %3d eta %.5f |d| %.4e m_B %s (%s%s, %.2fs) dL_P %+.4e%s" % (
            lr0, k, eta, dn, mstr, mb["src"], " pole" if mb["pole"] else "", mb["s"], row["dL_P"],
            (" m_P %s" % (("%.4g" % row["mP"]) if row.get("mP") is not None else "unresolved")) if "mP" in row else ""))
        rows.append(row)
        if k % 10 == 0 or k == STEPS:
            dump()
    R["complete"] = len(rows) == STEPS
    R["flops_train"] = flops
    dump()
    return R, first


def checks(firsts):
    """section 4 item 6: proportional first steps and the m ratio per pair; srcR homogeneity m(rho d) = rho m(d)."""
    out = []
    for fine, fail in PAIRS.get(SEED, []):
        if fine not in firsts or fail not in firsts or firsts[fine] is None or firsts[fail] is None:
            continue
        a, b = firsts[fine], firsts[fail]
        rho = fail / fine
        c = {"pair": [fine, fail], "rate_ratio": rho, "k_fine": a["k"], "k_fail": b["k"]}
        ua = {n: v / a["eta"] for n, v in a["d"].items()}
        ub = {n: v / b["eta"] for n, v in b["d"].items()}
        c["prop_rel"] = norm({n: ub[n] - ua[n] for n in ua}) / norm(ua)
        c["prop_pass"] = a["k"] == b["k"] and c["prop_rel"] <= PROP_REL
        if a["mB"] and b["mB"]:
            c["m_ratio"] = b["mB"] / a["mB"]
            c["m_ratio_rel"] = abs(c["m_ratio"] / rho - 1)
            c["m_ratio_pass"] = c["m_ratio_rel"] <= MRATIO_REL
        else:
            c["m_ratio_pass"] = False
            c["note"] = "m unresolved at the first non-zero step"
        th = {n: v.to(DEV) for n, v in a["th"].items()}
        da = {n: v.to(DEV) for n, v in a["d"].items()}
        ms = m_of(th, scale(da, rho), a["x"].to(DEV), "B")
        if ms["m"] is not None and a["mB"]:
            c["homog_rel"] = abs(ms["m"] / (rho * a["mB"]) - 1)
            c["homog_pass"] = c["homog_rel"] <= HOMOG_REL
        else:
            c["homog_pass"] = False
        c["pass"] = bool(c["prop_pass"] and c["m_ratio_pass"] and c["homog_pass"])
        log("CHECK pair %s: first steps %d/%d, proportional rel %.3e (%s); m ratio %s vs rate ratio %.4g (%s); "
            "srcR homogeneity rel %s (%s)" % (c["pair"], a["k"], b["k"], c["prop_rel"], c["prop_pass"], c.get("m_ratio"), rho,
                                              c["m_ratio_pass"], c.get("homog_rel"), c["homog_pass"]))
        out.append(c)
    return out


def main():
    imports = {}
    for mod in (ys, bso, srcR, sys.modules["series"], sys.modules["soap"]):
        imports[os.path.realpath(mod.__file__)] = md5(mod.__file__)
    imports[os.path.realpath(__file__)] = md5(__file__)
    RES["imports"] = imports
    for f_, h_ in sorted(imports.items()):
        log("import md5 %s  %s" % (h_, f_))
    log("A2 steps: seed %d rates %s steps %d of K %d; probe %d every %d; stub %s; nogate %s; device %s%s; %s" % (
        SEED, RATES, STEPS, K, NP_, PEVERY, STUB, NOGATE, DEV,
        (" (%s)" % torch.cuda.get_device_name(0)) if DEV == "cuda" else "", LABEL))
    refh = ref_held()
    for r in RATES:
        if r not in refh:
            sys.exit("ABORT: rate %g not in the F1c json %s" % (r, REF))
    pool = bso.make_pool(K)                                        # as bso.main: drawn first, from ys.gs
    gP = torch.Generator(device=DEV).manual_seed(42000 + SEED)
    xP, yP = ys.draw(NP_, gP)
    deadline = T0 + TMAX
    firsts = {}
    for r in RATES:
        R, first = run(r, pool, xP, yP, refh, deadline)
        firsts[r] = first
        if R["gate"]["pass"] is False and not NOGATE:
            break
    RES["checks"]["pairs"] = checks(firsts)
    mb = [row["mB_s"] for R in RES["runs"].values() for row in R["rows"] if row.get("mB") is not None]
    mp = [row["mP_s"] for R in RES["runs"].values() for row in R["rows"] if row.get("mP") is not None]
    tr = (time.time() - T0) - sum(mb) - sum(mp)
    nsteps = sum(len(R["rows"]) for R in RES["runs"].values()) or 1
    RES["timing"] = {"total_s": time.time() - T0, "mB_mean_s": (sum(mb) / len(mb)) if mb else None,
                     "mP_mean_s": (sum(mp) / len(mp)) if mp else None, "other_per_step_s": tr / nsteps}
    if mb:                                               # projection of the full run: 8 runs x 150 steps, m_P every 5
        RES["timing"]["full_run_s"] = (8 * 150 * RES["timing"]["mB_mean_s"] + 8 * 30 * (RES["timing"]["mP_mean_s"] or 0.0)
                                       + 8 * 150 * RES["timing"]["other_per_step_s"])
    unres = sum(1 for R in RES["runs"].values() for row in R["rows"] if not row["mB_ok"] and row["dnorm"] > 0)
    RES["unresolved_mB"] = unres
    RES["complete"] = all(R["complete"] for R in RES["runs"].values()) and len(RES["runs"]) == len(RATES)
    ok = RES["complete"] and all(c["pass"] for c in RES["checks"]["pairs"]) and \
        (NOGATE or all(R["gate"]["pass"] for R in RES["runs"].values()))
    RES["ok"] = ok
    dump()
    log("timing %s; unresolved m_B %d; complete %s" % (RES["timing"], unres, RES["complete"]))
    log("A2STEPS SEED %d %s%s" % (SEED, "OK" if ok else "NOT OK", " (STUB)" if STUB else ""))
    sys.exit(0 if ok else 7)


if __name__ == "__main__":
    main()
