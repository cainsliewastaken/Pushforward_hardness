#!/usr/bin/env python
"""p1_rough.py -- P1 rev 12.2 (contract bs_optimizer/active/inbox/2026-11-30_P1-cheap-R-rev12.2.md, md5 294b7e53...):
cheap estimates of rho(u) against the order-32 pool-and-batch root test, at SOAP states.  MEASURE-ONLY: no training run, no step
is taken, no end-loss reading (BEST_STEP L191).

Every number here is an ESTIMATE.  rho(u) is the radius of eta -> Yhat(theta + eta u) (BEST_STEP Theorems 1, 3; ESTIMATORS E10
item 2).  Nothing computed here is R or rho(u); every ratio is relative to the reference estimate rho_ref.

States: published SOAP (soap.py, unmodified), F1c settings (YLR: CE 0.025, MSE 0.015; seed YSEED 5; K 600; betas 0.9/0.95; wd 0;
  pf 10; linear decay), replayed by a1s3_split.py's state loop (a1s3_split.py:84-103) from the start, with torch defaults.
  theta_j = the weights after j bench steps (before call j+1); its batch B_j = pool rows [j B, (j+1) B) (the batch of call j+1).
  Points: j = k, k+1, ..., k+YNPTS-1 for k in YSTATES ("4 replay batches each": the 4 consecutive replay steps from k).
  Reproduction: held-out loss at theta_k equal to F1c's logged value (exact float equality, as a1late_state.py); and, where a
  pinned tensor exists (CE theta_150, theta_500 and their d_SOAP), torch.equal against it (a1s3_split.py:262-265).
Directions u at each point:
  soap  SOAP's step d_SOAP = theta_{j+1} - theta_j (call j+1), float64.
  gn    u = -G_B^+ g_B by CG from 0 (stepgap.cg), YCGIT (64) iterations [truncation: iteration count], G_B and g_B on B_j at theta_j
        (g_B in range(G_B): CG from 0 stays in range(G_B), least norm; ESTIMATORS E9).  Recurrence and true residuals logged.
        It is the order-1 batch Gauss-Newton line direction [truncation: order 1, kernel at theta_j]: a stand-in, never "the step".
Candidates (cost per step by series_flops, matrix products only, FLOP_RULING 2026-11-30):
  1 rlin   1 / r_lin, r_lin = series.taylor(.., 1)'s max linearised source rate on B_j (F2's edge_lin object)
           [truncation: source inputs linearised in eta; batch-only].  REPORTED, EXCLUDED FROM THE CHOICE (closed/SUMMARY:24).
  2 k12    root test (rootR.radius_from_norms) on the order-12 series on B_j [truncation: K = 12; batch-only]
  3 k24    the same at order 24 [K = 24; batch-only]
  4 carry  order-32 batch root test at the source state s = k - YCLAG0 along that state's direction u_s on B_s, carried to j as
           rho_32(s) |z_1(u_s) on B_s| / |z_1(u_j) on B_j| (oh1.py:419-420, 457-458) [truncation: carry order 1; carried over
           lag j - s = YCLAG0 .. YCLAG0 + YNPTS - 1 steps; batch-only]
  5 k32    the same root test at order 32 on B_j [K = 32; batch-only] (OH1 v4's current cap)
Reference: root test at order 32 on YNPOOL (256) held-out sequences (own generator, seed YPOOLSEED) plus B_j, per-order norms
  summed over both sets (a1s1b_red.rho_of:169-176).  An estimate with no error bound against R (ACCOUNTS (7)); its order-24
  prefix is logged and the 24->32 change is a self-consistency spread, never an error.
Divergence classes (ESTIMATORS E10 item 5): any non-finite coefficient, radius, ratio or loss is flagged NONFINITE, labelled
  "(i) left R or unclassified", and every result of the run is withheld until it is checked as a software or arithmetic bug
  (H1 §3.2).  No step is "known inside R" with these tools.
No step is taken here, so no result is read at the 0.999 guard (no "cap-set" reading arises).
Usage: p1_rough.py               (one loss per process: YLOSS; writes YOUT/results.json, YOUT/points.jsonl)
       p1_rough.py summarize <results.json>... <summary.json>     (the ratio table and the choice)
Env: YOUT and YDEV (required; YDEV must equal the device yardstick_seq picks) YLOSS YSEED YLR YK YSTATES YNPTS YDIRS YNPOOL YPOOLSEED YCGIT YCLAG0 YTMAX.
Labels: 1 seed, preliminary; estimate-relative.
"""
import hashlib
import json
import math
import os
import signal
import sys
import time

LABEL = "1 seed (5), SOAP F1c settings, 5 states; every number an estimate, relative to the order-32 pool-and-batch root test; preliminary"
CANDS = ["rlin", "k12", "k24", "carry", "k32"]
CHOOSABLE = ["k12", "k24", "carry", "k32"]           # candidate 1 (rlin) excluded: closed/SUMMARY:24
CONTRACT_ORDER = ["k12", "k24", "carry", "k32"]      # the contract's list order (candidates 2-5)
BAND = (0.5, 2.0)                                     # the decision's precision: a factor 2 on rho (contract R-H00)
CAND_LABEL = {
    "rlin": "1/r_lin, linearised source rate on the batch [truncation: linearised; batch-only]; reported, excluded from the choice (closed/SUMMARY:24)",
    "k12": "root test, order 12, batch [truncation: K=12; batch-only]",
    "k24": "root test, order 24, batch [truncation: K=24; batch-only]",
    "carry": "order-32 batch root test carried from s = k - YCLAG0 by |z_1| ratio [truncation: carry order 1; batch-only]",
    "k32": "root test, order 32, batch [truncation: K=32; batch-only]",
}


# ================================================================ summarize (no torch needed)
def _stats(v):
    v = sorted(v)
    n = len(v)
    if not n:
        return None
    med = v[n // 2] if n % 2 else 0.5 * (v[n // 2 - 1] + v[n // 2])
    return {"n": n, "min": v[0], "median": med, "max": v[-1]}


def _cand_stats(rows, c):
    r = [x["ratio"][c] for x in rows if x["ratio"].get(c) is not None]
    s = _stats(r)
    if s is None:
        return None
    s["n_outside_[1/2,2]"] = sum(1 for x in r if not (BAND[0] <= x <= BAND[1]))
    s["n_above_2"] = sum(1 for x in r if x > BAND[1])
    s["n_below_1/2"] = sum(1 for x in r if x < BAND[0])
    s["worst_abs_log2"] = max(abs(math.log2(x)) for x in r) if all(x > 0 for x in r) else None
    s["missing"] = sum(1 for x in rows if x["ratio"].get(c) is None)
    return s


def summarize(paths, out):
    runs = [json.load(open(p)) for p in paths]
    rows, flags, nonfinite, cost = [], [], [], {}
    for r in runs:
        rows += r["points"]
        flags += ["%s: %s" % (r["settings"]["loss"], f) for f in r["flags"]]
        nonfinite += r["nonfinite"]
        cost = r["design_cost_F_per_step"]
    S = {"labels": LABEL, "inputs": {p: _md5(p) for p in paths}, "band": list(BAND),
         "note": "ratio = rho_hat_candidate / rho_hat_ref (order-32 root test on the pool plus the batch); estimate-relative, "
                 "no bound against R. Batch-only candidates are labelled so.",
         "candidates": CAND_LABEL, "design_cost_F_per_step": cost, "n_points": len(rows), "flags": flags,
         "nonfinite": nonfinite, "tables": {}}
    groups = {"all": rows}
    for x in rows:
        groups.setdefault("loss=%s" % x["loss"], []).append(x)
        groups.setdefault("loss=%s state=%d" % (x["loss"], x["state"]), []).append(x)
        groups.setdefault("loss=%s dir=%s" % (x["loss"], x["dir"]), []).append(x)
    for g, rs in sorted(groups.items()):
        S["tables"][g] = {c: _cand_stats(rs, c) for c in CANDS}
        sp = [x["ref"]["spread_24_32"] for x in rs if x["ref"].get("spread_24_32") is not None]
        S["tables"][g]["ref_spread_24_32 (self-consistency spread, not an error)"] = _stats(sp)
    losses = sorted({x["loss"] for x in rows})
    expected = 80
    complete = len(rows) == expected and losses == ["ce", "mse"] and not any(r["settings"]["smoke"] for r in runs)
    allst = S["tables"]["all"]
    passing = [c for c in CHOOSABLE if allst.get(c) and allst[c]["n_outside_[1/2,2]"] == 0 and allst[c]["missing"] == 0]
    by_cost = sorted(CHOOSABLE, key=lambda c: cost[c])
    if nonfinite:
        choice = "WITHHELD: %d non-finite values; each is checked as a software or arithmetic bug (H1 §3.2) before any result is used; label (i) left R or unclassified" % len(nonfinite)
    else:
        pc = [c for c in by_cost if c in passing]
        choice = pc[0] if pc else "none passes: candidate 5 (k32) stays"
    po = [c for c in CONTRACT_ORDER if c in passing]
    S["choice"] = {
        "rule": "among candidates 2-5, the cheapest (series_flops per step) with rho_m/rho_ref in [1/2, 2] at every point; none -> 5 stays",
        "cost_order": by_cost, "passing_all_points": passing, "chosen": choice,
        "chosen_if_ordered_by_the_contract_list (2,3,4,5)": (po[0] if po else "none passes: candidate 5 (k32) stays"),
        "rlin": "reported, excluded from the choice (closed/SUMMARY:24); adopting it would need a reopening under closed/",
        "complete_run": complete,
        "status": "final" if complete and not flags else ("PARTIAL or SMOKE: not a result" if not complete else "flags present: read them first"),
        "per_loss (information only; the rule is over every point)": {
            L: ([c for c in by_cost if S["tables"]["loss=%s" % L][c] and S["tables"]["loss=%s" % L][c]["n_outside_[1/2,2]"] == 0
                 and S["tables"]["loss=%s" % L][c]["missing"] == 0] or ["none"])[0] for L in losses}}
    json.dump(S, open(out, "w"), indent=1)
    print("P1 ratio table (rho_hat_m / rho_hat_ref; estimate-relative; %s)" % LABEL)
    print("%-26s %-6s %4s %9s %9s %9s %5s %5s %5s" % ("group", "cand", "n", "min", "median", "max", "out", ">2", "<1/2"))
    for g in sorted(S["tables"]):
        if g.count("=") == 2 and "dir=" in g:
            continue
        for c in CANDS:
            s = S["tables"][g][c]
            if s:
                print("%-26s %-6s %4d %9.4g %9.4g %9.4g %5d %5d %5d" % (g, c, s["n"], s["min"], s["median"], s["max"],
                                                                      s["n_outside_[1/2,2]"], s["n_above_2"], s["n_below_1/2"]))
    for g in sorted(S["tables"]):
        if "dir=" in g:
            for c in CANDS:
                s = S["tables"][g][c]
                if s:
                    print("%-26s %-6s %4d %9.4g %9.4g %9.4g %5d %5d %5d" % (g, c, s["n"], s["min"], s["median"], s["max"],
                                                                          s["n_outside_[1/2,2]"], s["n_above_2"], s["n_below_1/2"]))
    print("design cost per step (F, series_flops): %s" % json.dumps(cost))
    print("CHOICE [%s]: %s | passing at every point: %s | by contract list order: %s | complete %s | flags %d | nonfinite %d" % (
        S["choice"]["status"], S["choice"]["chosen"], passing, S["choice"]["chosen_if_ordered_by_the_contract_list (2,3,4,5)"], complete, len(flags), len(nonfinite)))
    print("r_lin: reported, excluded from the choice (closed/SUMMARY:24)")
    return 0


def _md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "summarize":
    sys.exit(summarize(sys.argv[2:-1], sys.argv[-1]))

# ================================================================ the measurement
HERE = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, HERE)
if "YOUT" not in os.environ:
    sys.exit("p1_rough.py: YOUT must be set")
import torch  # noqa: E402
import yardstick_seq as ys  # noqa: E402
if os.environ.get("YDEV") not in ("cpu", "cuda") or os.environ["YDEV"] != ys.DEV:   # required; yardstick_seq picks cuda if visible
    sys.exit("ABORT: YDEV must be set to cpu or cuda and equal the device yardstick_seq picked (YDEV=%s, picked %s)"
             % (os.environ.get("YDEV"), ys.DEV))
import series  # noqa: E402
import rootR  # noqa: E402
import bso  # noqa: E402
import stepgap as sg  # noqa: E402
SOAP_DIR = os.path.realpath(os.path.join(os.environ["SCRATCH"], "swin_long24/code/optimizer/bench/third_party/soap"))
sys.path.insert(0, SOAP_DIR)
from soap import SOAP  # noqa: E402

BENCH = os.path.dirname(os.path.realpath(ys.__file__))
E, DEV, B, T, LOSS = ys.E, ys.DEV, ys.B, ys.T, ys.LOSS
F64 = torch.float64
OUT = os.environ["YOUT"]
LR = float(E("YLR", "0.025" if LOSS == "ce" else "0.015"))          # F1c tuned rates, seed 5
K = int(E("YK", "600"))
STATES = [int(v) for v in E("YSTATES", "10 50 150 300 500").replace(",", " ").split()]
NPTS = int(E("YNPTS", "4"))
DIRS = E("YDIRS", "soap gn").replace(",", " ").split()
NPOOL = int(E("YNPOOL", "256"))
POOLSEED = int(E("YPOOLSEED", "31041"))
CGIT = int(E("YCGIT", "64"))
CLAG0 = int(E("YCLAG0", "6"))
TMAX = float(E("YTMAX", "780"))                                      # soft deadline (s); the wrapper's hard timeout is above it
KS = (1, 12, 24, 32)
CHUNK = B                                                            # series passes in chunks of B sequences (9 x 106F reference)
SMOKE = K != 600 or NPOOL < 256 or CGIT < 64 or NPTS < 4 or set(STATES) != {10, 50, 150, 300, 500} or set(DIRS) != {"soap", "gn"}
PINNED = {  # CE, lr 0.025, seed 5, K 600 only: (results.json, its md5, theta file, d_SOAP file)
    150: ("bso_A1s1a_pilot", "b4d0304246309797baa13dc571fe59bc", "tensors/theta_150.pt", "tensors/d_soap.pt"),
    500: ("bso_A1s3_r1/state500", "670007d835713db7895c88fbb8c8e6e5", "tensors/theta_500.pt", "tensors/d_soap.pt"),
}
F1C = os.path.join(os.environ["SCRATCH"], "hn_logs/bso_A1_sweep0b/%s_s%d.json" % (LOSS, ys.SEED))
T0 = time.time()
RES = {"labels": LABEL, "complete": False, "flags": [], "nonfinite": [], "points": [], "sources": {}, "replay": {}, "flops": {}}


def log(*a):
    print("[%7.1fs]" % (time.time() - T0), *a, flush=True)


md5 = _md5


def imported_md5s():
    out = {}
    for m in list(sys.modules.values()):
        f = getattr(m, "__file__", None)
        if f and os.path.isabs(f) and os.path.isfile(f):
            rf = os.path.realpath(f)
            if rf.startswith(HERE + os.sep) or rf.startswith(BENCH + os.sep) or rf.startswith(SOAP_DIR + os.sep):
                out[rf] = md5(rf)
    return out


def dump():
    RES["timing_s"] = time.time() - T0
    tmp = os.path.join(OUT, "results.json.tmp")
    with open(tmp, "w") as f:
        json.dump(RES, f, indent=1, default=str)
    os.replace(tmp, os.path.join(OUT, "results.json"))


# ---------------------------------------------------------------- flops: series_flops only (FLOP_RULING 2026-11-30)
ATT = ys.NB * 4 * T * ys.D / bso.F_TOK                              # oh1.py:56 (attention share of a forward pass)
F_FWD = bso.F_FWD                                                    # one forward pass on a batch of B sequences (bso.py:50)


def series_flops(k, nseq=B):
    """oh1.py:103-105 / bso.py:356-357: one order-k Taylor-mode pass on nseq sequences, matrix products only"""
    return ((1 + 2 * k) * F_FWD * (1 - ATT) + (k + 1) * (k + 2) / 2 * F_FWD * ATT) * nseq / B


FL = {"taylor": 0.0, "cg_Gv": 0.0, "grad": 0.0, "loss": 0.0, "replay": 0.0}


def in_F(x):
    return x / F_FWD


DESIGN_COST = {"rlin": in_F(series_flops(1)), "k12": in_F(series_flops(12)), "k24": in_F(series_flops(24)),
               "carry": in_F(series_flops(32)) / 10, "k32": in_F(series_flops(32))}
COST_NOTE = ("F = one forward pass on 32 sequences (bso.F_FWD). carry: series_flops(32)/10 amortised over the 10-step schedule; "
             "|z_1(u)| at the current step is shared with the step's own order-1 pass (oh1.py:436) and not counted here "
             "(+%.3g F if it is not)" % in_F(series_flops(1)))


# ---------------------------------------------------------------- per-order norms and the root test
def sq_norms(th, u, x, k):
    """squared per-order 2-norms of the output Taylor coefficients of orders 0..k along u on x (float64, chunks of CHUNK), and the
    per-source linearised rates (max over chunks); a1s1b_red.rho_of:164-176 with chunk CHUNK"""
    sq = torch.zeros(k + 1, dtype=F64, device=DEV)
    per = None
    with torch.no_grad():
        for i in range(0, x.shape[0], CHUNK):
            zs, _ = series.taylor(th, u, x[i:i + CHUNK], k)
            sq += torch.stack([z.to(F64).pow(2).sum() for z in zs])
            rr = series.LAST["rates"]
            per = rr if per is None else [max(a_, b_) for a_, b_ in zip(per, rr)]
    FL["taylor"] += series_flops(k, x.shape[0])
    return sq, per


def rho(sq, k):
    """root test (rootR.radius_from_norms) on the prefix of orders 0..k: K = k + 1 entries (rootR docstring)"""
    return rootR.radius_from_norms(sq[:k + 1].sqrt())


def finite(v):
    return v is not None and isinstance(v, float) and math.isfinite(v) and v > 0


def nonfinite(where, what, val):
    rec = {"where": where, "what": what, "value": str(val), "label": "(i) left R or unclassified",
           "action": "check as a software or arithmetic bug (H1 §3.2) before any result of this run is used"}
    RES["nonfinite"].append(rec)
    log("NONFINITE %s %s = %s -> results withheld until checked (E10 item 5)" % (where, what, val))


# ---------------------------------------------------------------- the replay (a1s3_split.py:84-103, extended to many states)
def replay(need):
    """published SOAP at (LR, K), torch defaults; returns {j: (theta_j, d_SOAP_j)} (float32 on DEV) and held at each state k"""
    pool = bso.make_pool(K)
    p = {k: v.clone().requires_grad_(True) for k, v in ys.init(ys.SEED).items()}
    names = list(p.keys())
    opt = SOAP(list(p.values()), lr=LR, betas=(0.9, 0.95), weight_decay=0.0, precondition_frequency=10)
    keep, held, info = {}, {}, {}
    last = max(need) + 1
    if last > K:
        raise SystemExit("ABORT: state %d needs call %d > K %d" % (max(need), last, K))
    for k in range(1, last + 1):
        x, y = pool[0][(k - 1) * B:k * B], pool[1][(k - 1) * B:k * B]
        for g in opt.param_groups:
            g["lr"] = LR * (1 - (k - 1) / K)
        j = k - 1                                       # the state before call k
        if j in need:
            th = {kk: v.detach().clone() for kk, v in p.items()}
            info[j] = {"lr_of_call": opt.param_groups[0]["lr"], "soap_step_before": int(opt.state.get(p[names[0]], {}).get("step", 0))}
        if j in STATES:
            held[j] = ys.held({kk: v.detach() for kk, v in p.items()})
        opt.zero_grad()
        ys.loss_fn(ys.fwd(p, x), y).backward()
        opt.step()
        FL["replay"] += 3 * F_FWD
        if j in need:
            keep[j] = (th, {kk: p[kk].detach() - th[kk] for kk in names})
    return pool, keep, held, info


def checks(keep, held):
    out = {"F1c": {}, "pinned": {}}
    try:
        ref = [a for a in json.load(open(F1C))["res"] if abs(float(a["arm"]["lr0"]) - LR) < 1e-12][0]["hl"]
        out["F1c_file"], out["F1c_md5"] = F1C, md5(F1C)
        for k in STATES:
            r = [h for kk, _, h in ref if kk == k]
            if not r:
                out["F1c"][k] = "no F1c value at this step"
                continue
            eq = held[k] == r[0]
            out["F1c"][k] = {"held_here": held[k], "F1c": r[0], "rel_diff": abs(held[k] / r[0] - 1), "equal": eq}
            log("F1c cross-check k=%d: held %.9g, F1c %.9g, rel diff %.2e %s" % (k, held[k], r[0], abs(held[k] / r[0] - 1), "EQUAL" if eq else "DIFFERS"))
            if not eq:
                RES["flags"].append("replay differs from F1c at k=%d (rel %.2e)%s" % (k, abs(held[k] / r[0] - 1), " [smoke: expected]" if SMOKE else ""))
    except Exception as e_:
        out["F1c"] = "not done: %s" % e_
        RES["flags"].append("F1c cross-check not done: %s" % e_)
    if LOSS == "ce" and ys.SEED == 5 and abs(LR - 0.025) < 1e-12 and K == 600:
        for k, (d_, rmd5, tf, df) in PINNED.items():
            if k not in STATES or k not in keep:
                continue
            base = os.path.join(os.environ["SCRATCH"], "hn_logs", d_)
            rj = os.path.join(base, "results.json")
            if md5(rj) != rmd5:
                raise SystemExit("ABORT: %s md5 %s is not %s" % (rj, md5(rj), rmd5))
            man = json.load(open(rj))["manifest"]
            rec = {"results_json": rj, "results_md5": rmd5}
            for nm, rel, mine in (("theta", tf, keep[k][0]), ("d_SOAP", df, keep[k][1])):
                fp = os.path.join(base, rel)
                if man.get(rel) != md5(fp):
                    raise SystemExit("ABORT: %s md5 does not match its manifest" % fp)
                pin = torch.load(fp)
                eq = all(torch.equal(mine[kk].to(F64).cpu(), pin[kk].cpu()) for kk in pin)
                rec[nm] = {"file": fp, "md5": man[rel], "bit_exact": eq}
                log("pinned %s_%d: %s" % (nm, k, "BIT-EXACT" if eq else "DIFFERS"))
                if not eq:
                    raise SystemExit("ABORT: replayed %s at k=%d differs from the pinned %s" % (nm, k, fp))
            out["pinned"][k] = rec
    return out


# ---------------------------------------------------------------- directions
def direction(kind, th, dS, x, y, where):
    """returns (u float64, record); u None if unavailable"""
    if kind == "soap":
        u = {kk: v.to(F64) for kk, v in dS.items()}
        return u, {"what": "SOAP's step d_SOAP (call j+1)", "norm": _norm(u)}
    g = sg.grad_on(th, x, y)
    FL["grad"] += 3 * F_FWD * x.shape[0] / B
    gn = _norm(g)
    try:
        snaps = sg.cg(th, x, g, iters=CGIT, snaps=(CGIT,))
    except Exception as e_:                                       # e.g. q^T G q <= 0 at iteration 1
        RES["flags"].append("%s: CG failed (%s)" % (where, e_))
        return None, {"what": "gn", "error": str(e_)}
    it = max(snaps)
    u, rrec = snaps[it]
    FL["cg_Gv"] += 3 * F_FWD * it * x.shape[0] / B
    Gu = sg.Gv(th, x, u)
    FL["cg_Gv"] += 3 * F_FWD * x.shape[0] / B
    tres = _norm({kk: Gu[kk] + g[kk] for kk in g}) / gn if gn > 0 else float("nan")
    rec = {"what": "-G_B^+ g_B by CG from 0 [truncation: %d iterations; order 1; kernel at theta_j] (stand-in)" % CGIT,
           "iterations": it, "residual_recurrence": rrec, "residual_true |G u + g|/|g|": tres, "norm": _norm(u), "grad_norm": gn}
    if it < CGIT:
        RES["flags"].append("%s: CG stopped at iteration %d < %d (q^T G q <= 0)" % (where, it, CGIT))
    return u, rec


def _norm(d):
    return float(torch.sqrt(sum((v.to(F64) ** 2).sum() for v in d.values())))


# ---------------------------------------------------------------- one point
def point(k, j, kind, th, u, x, y, xP, src):
    where = "loss=%s k=%d j=%d dir=%s" % (LOSS, k, j, kind)
    rec = {"loss": LOSS, "state": k, "j": j, "dir": kind, "labels": LABEL, "est": {}, "ratio": {}, "ref": {}}
    L0 = sg.loss_on(th, x, y)
    FL["loss"] += F_FWD * x.shape[0] / B
    rec["batch_loss_theta"] = L0
    if not math.isfinite(L0):
        nonfinite(where, "batch loss at theta_j", L0)
    # candidate 1: r_lin from an order-1 pass (F2's edge_lin: max linearised source rate on the batch)
    sq1, per1 = sq_norms(th, u, x, 1)
    rlin = max(per1) if per1 else float("nan")
    rec["r_lin"] = rlin
    rec["r_lin_sources"] = per1
    rec["est"]["rlin"] = (1.0 / rlin) if (math.isfinite(rlin) and rlin > 0) else float("nan")
    z1_j = float(sq1[1].sqrt())                                   # |z_1(u_j)| on B_j (carry denominator)
    rec["z1_norm"] = z1_j
    # candidates 2, 3, 5: separate passes at orders 12, 24, 32 (the design's cost); prefixes of the order-32 pass logged
    sq = {}
    for kk in (12, 24, 32):
        sq[kk], _ = sq_norms(th, u, x, kk)
        rec["est"]["k%d" % kk] = rho(sq[kk], kk)
    rec["prefix_check_max_rel"] = max(float(((sq[32][:kk + 1] - sq[kk]).abs() / sq[kk].abs().clamp_min(1e-300)).max()) for kk in (12, 24))
    rec["prefix_check_z1_order1_vs_32_rel"] = abs(float(sq[32][1]) / max(float(sq1[1]), 1e-300) - 1)
    # candidate 4: carry from the source state s
    if src is not None and finite(src["rho32"]) and src["z1_norm"] > 0 and z1_j > 0:
        rec["est"]["carry"] = src["rho32"] * src["z1_norm"] / z1_j
        rec["carry_lag"] = j - src["s"]
    else:
        rec["est"]["carry"] = None
        RES["flags"].append("%s: carry not available (source %s)" % (where, "missing" if src is None else "degenerate"))
    # reference: order 32 on the pool plus B_j (B_j's order-32 norms reused from candidate 5: the same numbers)
    sqP, _ = sq_norms(th, u, xP, 32)
    sqR = sqP + sq[32]
    r32, r24 = rho(sqR, 32), rho(sqR, 24)
    rec["ref"] = {"rho32": r32, "rho24": r24, "spread_24_32": (r24 / r32 - 1) if (finite(r32) and finite(r24)) else None,
                  "pool_only_rho32": rho(sqP, 32), "set": "pool (%d held-out, seed %d) + B_j" % (xP.shape[0], POOLSEED),
                  "label": "order-32 root test on pool + batch: an ESTIMATE with no error bound against R; 24->32 is a spread"}
    for nm, v in (("coefficients batch", sq[32]), ("coefficients pool", sqP), ("coefficients order 1", sq1)):
        if not bool(torch.isfinite(v).all()):
            nonfinite(where, nm, "non-finite entries")
    if not finite(r32):
        nonfinite(where, "rho_ref32", r32)
    for c in CANDS:
        v = rec["est"].get(c)
        if v is None:
            rec["ratio"][c] = None
            continue
        if not finite(v):
            nonfinite(where, "estimate %s" % c, v)
            rec["ratio"][c] = None
            continue
        rec["ratio"][c] = v / r32 if finite(r32) else None
    return rec


def source(k, kind, keep, pool):
    s = k - CLAG0
    where = "loss=%s k=%d source s=%d dir=%s" % (LOSS, k, s, kind)
    if s < 1 or s not in keep:
        RES["flags"].append("%s: no source state" % where)
        return None
    th = {kk: v.to(F64) for kk, v in keep[s][0].items()}
    x, y = pool[0][s * B:(s + 1) * B], pool[1][s * B:(s + 1) * B]
    u, drec = direction(kind, th, keep[s][1], x, y, where)
    if u is None or drec["norm"] == 0:
        RES["flags"].append("%s: source direction unavailable or zero" % where)
        return None
    sq32, _ = sq_norms(th, u, x, 32)
    out = {"s": s, "dir": drec, "rho32": rho(sq32, 32), "rho24": rho(sq32, 24), "z1_norm": float(sq32[1].sqrt()),
           "label": "fresh order-32 batch root test at the source state (the carry's last fresh test) [batch-only]"}
    if not finite(out["rho32"]):
        nonfinite(where, "source rho32", out["rho32"])
    return out


def on_term(*a):
    raise SystemExit(124)


def main():
    signal.signal(signal.SIGTERM, on_term)
    if os.path.exists(os.path.join(OUT, "results.json")):
        sys.exit("ABORT: %s already holds a results.json; use a new YOUT" % OUT)
    os.makedirs(OUT, exist_ok=True)
    RES["settings"] = {"loss": LOSS, "seed": ys.SEED, "lr": LR, "K": K, "states": STATES, "npts": NPTS, "dirs": DIRS,
                       "npool": NPOOL, "poolseed": POOLSEED, "cgit": CGIT, "carry_lag0": CLAG0, "orders": list(KS), "chunk": CHUNK,
                       "band": list(BAND), "smoke": SMOKE, "device": DEV, "YDEV": os.environ.get("YDEV"), "torch": torch.__version__, "dtype": "float64 (measurement)",
                       "rootR": {"WIN": rootR.WIN, "ENV_ZERO": rootR.ENV_ZERO, "FLOOR": rootR.FLOOR},
                       "T": T, "D": ys.D, "NB": ys.NB, "B": B, "O": ys.O, "F_FWD": F_FWD, "ATT": ATT}
    RES["design_cost_F_per_step"] = DESIGN_COST
    RES["design_cost_note"] = COST_NOTE
    RES["reference_cost_F_per_point"] = in_F(series_flops(32, NPOOL + B))
    log("P1 rough R: loss=%s seed=%d lr=%g K=%d states=%s npts=%d dirs=%s pool=%d cg=%d carry lag0=%d smoke=%s dev=%s" % (
        LOSS, ys.SEED, LR, K, STATES, NPTS, DIRS, NPOOL, CGIT, CLAG0, SMOKE, DEV))
    log("design cost per step (F): %s; reference %.4g F per point" % (
        " ".join("%s %.4g" % kv for kv in DESIGN_COST.items()), RES["reference_cost_F_per_point"]))
    RES["imports_start"] = imported_md5s()
    for f_, h_ in sorted(RES["imports_start"].items()):
        log("import md5 %s  %s" % (h_, f_))
    deadline = T0 + TMAX
    try:
        need = {j for k in STATES for j in range(k, k + NPTS)} | {k - CLAG0 for k in STATES if k - CLAG0 >= 1}
        t = time.time()
        pool, keep, held, info = replay(need)       # torch defaults (a1s3_split.py:245 comment), then float64 below
        torch.backends.cuda.matmul.allow_tf32 = False
        RES["replay"] = {"seconds": time.time() - t, "held_at_states": held, "calls": {str(j): v for j, v in info.items()}}
        log("replay to call %d: %.1fs" % (max(need) + 1, time.time() - t))
        RES["checks"] = checks(keep, held)
        xP, _ = ys.draw(NPOOL, torch.Generator(device=DEV).manual_seed(POOLSEED))
        RES["pool_md5_of_tokens"] = hashlib.md5(xP.cpu().numpy().tobytes()).hexdigest()
        dump()
        for k in STATES:
            for kind in DIRS:
                if time.time() > deadline:
                    RES["flags"].append("soft deadline YTMAX reached before k=%d dir=%s" % (k, kind))
                    raise SystemExit(124)
                t = time.time()
                src = source(k, kind, keep, pool)
                RES["sources"]["%d/%s" % (k, kind)] = src
                for j in range(k, k + NPTS):
                    th = {kk: v.to(F64) for kk, v in keep[j][0].items()}
                    x, y = pool[0][j * B:(j + 1) * B], pool[1][j * B:(j + 1) * B]
                    u, drec = direction(kind, th, keep[j][1], x, y, "loss=%s k=%d j=%d dir=%s" % (LOSS, k, j, kind))
                    if u is None or drec["norm"] == 0:
                        RES["flags"].append("loss=%s k=%d j=%d dir=%s: direction unavailable or zero: point skipped" % (LOSS, k, j, kind))
                        continue
                    rec = point(k, j, kind, th, u, x, y, xP, src)
                    rec["direction"] = drec
                    RES["points"].append(rec)
                    with open(os.path.join(OUT, "points.jsonl"), "a") as f:
                        f.write(json.dumps(rec, default=str) + "\n")
                    e, r = rec["est"], rec["ratio"]
                    log("POINT %s k=%d j=%d %-4s ref32 %.4g (ref24 %.4g, pool-only %.4g) | " % (
                        LOSS, k, j, kind, rec["ref"]["rho32"], rec["ref"]["rho24"], rec["ref"]["pool_only_rho32"])
                        + " ".join("%s %.4g (x%.3g)" % (c, e[c], r[c]) if r.get(c) is not None else "%s n/a" % c for c in CANDS)
                        + (" | cg res %.2g" % drec["residual_true |G u + g|/|g|"] if kind == "gn" else ""))
                RES["timing_per_state_dir_s"] = RES.get("timing_per_state_dir_s", []) + [[k, kind, time.time() - t]]
                dump()
        RES["complete"] = True
    finally:
        RES["imports_end"] = imported_md5s()
        if RES["imports_end"] != RES["imports_start"]:
            RES["flags"].append("IMPORTS CHANGED during the run")
        RES["flops"] = {kk: {"flops": v, "F": in_F(v)} for kk, v in FL.items()}
        RES["flops"]["total_excl_replay_F"] = in_F(sum(v for kk, v in FL.items() if kk != "replay"))
        RES["flops"]["convention"] = "series_flops (oh1.py:103-105), matrix products only; Gv/CG 3F per product; grad 3F; loss 1F; F = bso.F_FWD"
        dump()
        log("FLOPS (F units) %s" % " ".join("%s %.4g" % (kk, v["F"]) for kk, v in RES["flops"].items() if isinstance(v, dict)))
        log("DONE %.0fs complete=%s points=%d nonfinite=%d flags=%s" % (time.time() - T0, RES["complete"], len(RES["points"]),
                                                                        len(RES["nonfinite"]), RES["flags"] or "none"))
    return 7 if "IMPORTS CHANGED during the run" in RES["flags"] else 0


if __name__ == "__main__":
    sys.exit(main())
