#!/usr/bin/env python
"""a1s3_split.py -- A1 stage 3: SOAP's step split into information and operator at one CE state (contract
active/inbox/2026-11-29_1434_active-admin_P2-stage3-decomposition.md, rev 5.2).  MEASURE-ONLY.

Corners (one state): a (I0,P0) d_SOAP; b (I1,P0) SOAP's P on g_D; c (I0,P1) -G_D^+ m; d (I1,P1) -G_D^+ g_D.
  m: SOAP's first moment used by call YSTATE+1 (its exp_avg after that call's update, projected back); P: that call's
  -step_size Q (./(sqrt v + eps)) Q^T (its basis Q, second moment v after the update).  Rebuilt by a1late_state.py's state loop
  (= a1s1a.py's) and checked bit-exact against the pinned theta / d_SOAP of YIN; P m must reproduce d_SOAP.
  g_D: full-data gradient on D (1024 rows, seed 31001, as F18/F19); G_D^+ by stepgap.cg, YCGIT (250) iterations
  [truncation: CG iteration count], residual |G u + g| / |g| at 64 and 250.
One scaling rule: each u is scaled by stepgap.line on set A (1024 fresh rows, seed 31021) over s in (0, 0.999 rho_hat_32(u)]
(rho_hat on D, a1s1b_red.rho_of); rho re-checked at s_A u (a1s1b_red.into_S if m >= 1); scored on F (2048, seed 31002).
I = (b-a + d-c)/2, O = (c-a + d-b)/2, X = (d-b) - (c-a): per state here; the two-state split (rev 5.2) in `combine`.
YSTATE != 150: Phi_n - L_D (n in YORDERS, default "1 2") at each corner and at d_SOAP (s = 1).  Side by side (YSTATE 150): F18, F19 numbers, read
from their pinned results.json (YF18 YF18MD5 YF19 YF19MD5).  Label: LABEL.  Corners are stand-ins, never d*.
Smoke (YN <= 64): YCGIT 10, one root test timed on 1024 rows, peak memory, projection of the full run.
Env: YOUT YIN YRESMD5 YSTATE (required), YLR YK (0.025, 600), YN YNF YNA YCGIT YORDERS YEVALMAX.
Usage: a1s3_split.py | a1s3_split.py combine <results_150.json> <results_500.json> <out.json>
"""
import copy
import json
import math
import os
import sys
import time

LABEL = "1 seed, 2 states, CE only, preliminary"


def split(pairs):
    """rev 5.2 decision: effort memory : operator = I : max(O, 0), averaged over the two states.  O <= 0 at both -> all to
    memory; I <= 0 at both -> all to the operator; both clauses -> undefined (to the owner).  The 3 is a label only.
    "Averaged" is read two ways, both reported: (nats) mean I : mean max(O,0) [primary]; (shares) the mean of per-state shares."""
    lab = []
    for i, o in pairs:
        op = max(o, 0.0)
        lab.append([t for t, c in (("memory first", i >= 3 * op), ("operator first", o >= i)) if c] or None)
    out = {"per_state": [{"I": i, "O": o, "max(O,0)": max(o, 0.0), "label (descriptive only)": l_} for (i, o), l_ in zip(pairs, lab)]}
    o_neg, i_neg = all(o <= 0 for _, o in pairs), all(i <= 0 for i, _ in pairs)
    if o_neg and i_neg:
        out.update({"memory_share": None, "case": "undefined (both clauses apply: O <= 0 and I <= 0 at both states): to the owner"})
        return out
    if o_neg or i_neg:
        out.update({"memory_share": 1.0 if o_neg else 0.0, "case": "O <= 0 at both: all to memory" if o_neg else "I <= 0 at both: all to the operator"})
        return out
    mi, mo = sum(i for i, _ in pairs) / len(pairs), sum(max(o, 0.0) for _, o in pairs) / len(pairs)
    den = max(mi, 0.0) + mo
    sh = [max(i, 0.0) / (max(i, 0.0) + max(o, 0.0)) if max(i, 0.0) + max(o, 0.0) > 0 else None for i, o in pairs]
    out.update({"case": "proportional split",
                "nats": {"mean_I": mi, "mean_max(O,0)": mo, "memory_share": max(mi, 0.0) / den if den > 0 else None},
                "shares": {"per_state": sh, "memory_share": sum(sh) / len(sh) if None not in sh else None},
                "memory_share": max(mi, 0.0) / den if den > 0 else None,
                "primary": "nats (choice flagged to the active admin; the contract does not say which reading)"})
    return out


def combine(f1, f2, out):
    S = [json.load(open(f))["split"] for f in (f1, f2)]
    res = {"labels": LABEL, "contract": "rev 5.2", "inputs": [f1, f2], "states": [s["state"] for s in S]}
    for tag, ki, ko in (("averaged", "I", "O"), ("fixed I@P0, O@I0", "I_P0", "O_I0"), ("fixed I@P1, O@I1", "I_P1", "O_I1")):
        res[tag] = split([(s[ki], s[ko]) for s in S])
    ref = res["averaged"]["memory_share"]
    res["fixed_orders_vs_averaged"] = {t: (None if ref is None or res[t]["memory_share"] is None else res[t]["memory_share"] - ref)
                                       for t in res if t.startswith("fixed")}
    res["note"] = ("memory share differences (fixed order minus averaged); the averaged split decides; a disagreement is "
                   "stated, not resolved")
    res["X"] = [s["X"] for s in S]
    json.dump(res, open(out, "w"), indent=1)
    print(json.dumps(res, indent=1))


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "combine":
    combine(*sys.argv[2:5])
    sys.exit(0)

HERE = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, HERE)
if "YSTATE" not in os.environ:
    sys.exit("a1s3_split.py: YSTATE must be set")
import torch  # noqa: E402
import a1s1b_red as A  # noqa: E402  (checks YOUT YIN YRESMD5; root test, into_S, losses, flops, dump)
ys, sg, DEV, F64, log = A.ys, A.sg, A.DEV, A.F64, A.log
sys.path.insert(0, os.path.realpath(os.path.join(os.environ["SCRATCH"], "swin_long24/code/optimizer/bench/third_party/soap")))
from soap import SOAP  # noqa: E402
from diag import soap_rot  # noqa: E402

STATE, LR, K = int(os.environ["YSTATE"]), float(A.E("YLR", "0.025")), int(A.E("YK", "600"))
NA = int(A.E("YNA", str(A.N)))
CGIT = int(A.E("YCGIT", "10" if A.SMOKE else "250"))
ORDERS = [int(v) for v in A.E("YORDERS", "1 2").replace(",", " ").split()]   # Phi_n orders at theta_500 [truncation: order n]
SEED_A = 31021
RES = A.RES
RES.update({"labels": LABEL, "stage": "A1 stage 3 split", "contract": "rev 5.2", "corners": {}, "cg": {}})
NAMES = {"a": "(I0,P0) SOAP's step d_SOAP", "b": "(I1,P0) SOAP's P on g_D",
         "c": "(I0,P1) -G_D^+ m: O1's operator on an unfiltered reading (not the GN step)", "d": "(I1,P1) -G_D^+ g_D (not F19's d_(1))"}


def make_phi(n):                       # a1s2_ladder.make_phi, verbatim (a1s2_ladder needs YDLO at import)
    def phi(th, d, x, y):
        zs, _ = A.series.taylor(th, d, x, n)
        A.CNT["extra_fwd"] += x.shape[0] * (n + 1) * (n + 2) / 2 * (3 if torch.is_grad_enabled() else 1)
        return ys.loss_fn(sum(zs), y)
    return phi


def state():
    """a1late_state.py's loop (a1s1a.py lines 199-219), plus a copy of SOAP's state and gradient before call STATE+1"""
    pool = sg.bso.make_pool(K)
    p = {k: v.clone().requires_grad_(True) for k, v in ys.init(ys.SEED).items()}
    names = list(p.keys())
    opt = SOAP(list(p.values()), lr=LR, betas=(0.9, 0.95), weight_decay=0.0, precondition_frequency=10)
    for k in range(1, STATE + 2):
        x, y = pool[0][(k - 1) * ys.B:k * ys.B], pool[1][(k - 1) * ys.B:k * ys.B]
        for g in opt.param_groups:
            g["lr"] = LR * (1 - (k - 1) / K)
        if k == STATE + 1:
            th = {kk: v.detach().clone() for kk, v in p.items()}
            lr_call = opt.param_groups[0]["lr"]
        opt.zero_grad()
        ys.loss_fn(ys.fwd(p, x), y).backward()
        if k == STATE + 1:
            pre = {kk: copy.deepcopy(opt.state[p[kk]]) for kk in names}
            gB = {kk: p[kk].grad.detach().clone() for kk in names}
        opt.step()
    dS = {kk: p[kk].detach() - th[kk] for kk in names}
    return th, dS, pre, gB, lr_call


def soap_parts(pre, gB, lr_call, tf32):
    """call STATE+1: m_rot and sqrt v + eps in soap.py's own arithmetic (float32, the state loop's TF32 flag; betas 0.9/0.95,
    eps 1e-8, bias correction), its step rebuilt from them (checked against d_SOAP); m = Q m_rot Q^T and the operator
    P(g) = -step_size Q ((Q^T g Q) ./ (sqrt v + eps)) Q^T in float64 (1/(sqrt v + eps) spans ~1e5, so TF32 rotations would add
    ~10% rounding to P g; P(m) must reproduce d_SOAP)."""
    def soap_arith(f):
        old = torch.backends.cuda.matmul.allow_tf32
        torch.backends.cuda.matmul.allow_tf32 = tf32
        try:
            return f()
        finally:
            torch.backends.cuda.matmul.allow_tf32 = old
    ea, Q, den, t = {}, {}, {}, None
    for kk, st in pre.items():
        gp = soap_arith(lambda: soap_rot(gB[kk], st["Q"]))
        ea[kk] = st["exp_avg"].clone().mul_(0.9).add_(gp, alpha=0.1)
        den[kk] = st["exp_avg_sq"].clone().mul_(0.95).add_(gp.square(), alpha=0.05).sqrt().add_(1e-8)
        Q[kk] = st["Q"]
        t = st["step"] + 1
    ss = lr_call * (1 - 0.95 ** t) ** 0.5 / (1 - 0.9 ** t)
    step = soap_arith(lambda: {kk: (-ss * sg.soap_back(ea[kk] / den[kk], Q[kk])).to(F64) for kk in ea})
    Q64 = {kk: [q if len(q) == 0 else q.to(F64) for q in Q[kk]] for kk in ea}
    m = {kk: sg.soap_back(ea[kk].to(F64), Q64[kk]) for kk in ea}
    P = lambda g: {kk: -ss * sg.soap_back(soap_rot(g[kk], Q64[kk]) / den[kk].to(F64), Q64[kk]) for kk in g}  # noqa: E731
    return m, P, step, {"soap_step_t": t, "step_size": ss, "lr_of_call": lr_call, "matmul_allow_tf32_in_state_loop": tf32}


def corner(key, th, u, xD, yD, xA, yA, xF, yF, L0, phis):
    r = A.rho_of(th, u, xD, "corner %s" % key)
    if not (math.isfinite(r["rho32"]) and r["rho32"] > 0):    # rho_fix: no line from a NaN (unclassified) or infinite rho_hat_32
        rec = {"name": NAMES[key], "labels": LABEL, "rho_u": r, "norm_u": A.norm(u), "in_S": None, "edge": None,
               "skipped": "rho_hat_32(u) = %r: line not run, corner not scored" % r["rho32"]}
        if r["nonfinite"]:
            rec["class"] = A.UNCLASSIFIED
        RES["flags"].append("corner %s: %s" % (key, rec["skipped"]))
        log("corner %s: %s" % (key, rec["skipped"]))
        return rec
    smax = 0.999 * r["rho32"]
    sA, LA, flag = sg.line(th, u, xA, yA, smax)            # 25 points, 1e-4 smax .. smax, log-spaced
    du = A.scale(u, sA)
    r2 = A.rho_of(th, du, xD, "corner %s at s_A" % key)
    du, r2, nres = A.into_S(th, du, xD, r2, "corner %s" % key)
    p = A.add(th, du)
    rec = {"name": NAMES[key], "labels": LABEL, "rho_u": r, "smax": smax, "s_A": sA, "grid_end": flag or None, "rescales": nres,
           "m": r2["m"], "rho": r2, "edge": None if r2["nonfinite"] else bool(flag == "hi" or r2["m"] >= A.TOL["interior_m"]),
           "in_S": None if r2["nonfinite"] else bool(r2["m"] < 1),
           "dec_A": L0["A"] - A.loss_on(p, xA, yA), "dec_D": L0["D"] - A.loss_on(p, xD, yD), "dec_F": L0["F"] - A.loss_on(p, xF, yF),
           "norm_u": A.norm(u), "file": A.save_t("corner_%s" % key, du)}
    rec["s_final"] = A.norm(du) / rec["norm_u"] if rec["norm_u"] else None
    if r2["nonfinite"]:                                     # rho_fix: unclassified at the final point; never "inside"
        rec["class"] = A.UNCLASSIFIED
        RES["flags"].append("corner %s: %s at the final point (in_S, edge not set)" % (key, A.UNCLASSIFIED))
    for n, ph in phis.items():
        rec["Phi%d_minus_L_D" % n] = A.obj_on(th, du, xD, yD, ph) - (L0["D"] - rec["dec_D"])
    log("corner %s: s_A %.4g (smax %.4g%s) m %.4g edge %s dec_A %.4e dec_F %.4e" % (
        key, sA, smax, " " + flag if flag else "", r2["m"], rec["edge"], rec["dec_A"], rec["dec_F"]))
    return rec


def side_by_side():
    out = {"label": "side by side only, not part of I or O"}
    for v in ("YF18", "YF19"):
        if v not in os.environ:
            return out
        if A.md5(os.environ[v]) != os.environ[v + "MD5"]:
            raise SystemExit("ABORT: %s md5 is not %sMD5" % (v, v))
    f18, f19 = json.load(open(os.environ["YF18"])), json.load(open(os.environ["YF19"]))
    lo = f18["result"]
    am = min(f18["runs"], key=lambda k: f18["runs"][k]["end"]["L_D"])
    if am != lo["lowest_start"]:
        raise SystemExit("ABORT: F18 lowest_start %s is not the argmin of L_D (%s)" % (lo["lowest_start"], am))
    d1 = f19["ladder"]["1"]["starts"][f19["ladder"]["1"]["reported"]]
    out.update({"F18_soap_s1_dec_F": f18["soap"]["dec_F"], "F18_starts_dec_F": {k: r["end"]["dec_F"] for k, r in f18["runs"].items()},
                "F18_lowest_L_D_start": lo["lowest_start"], "F18_lowest_dec_F": lo["dec_F"], "F19_d1_dec_F": d1["dec_F"],
                "order_remainder": lo["dec_F"] - d1["dec_F"],
                "order_remainder_label": "INCONCLUSIVE 1b, stand-ins, order of magnitude only (lowest-L_D start minus d_(1), on F)"})
    return out


def projection(th, u):
    g = torch.Generator(device=DEV).manual_seed(31009)
    xT, yT = ys.draw(1024, g)
    sync = torch.cuda.synchronize if DEV == "cuda" else (lambda: None)
    if DEV == "cuda":
        torch.cuda.reset_peak_memory_stats()
    c0 = dict(A.CNT)
    t = time.time(); r = A.rho_of(th, u, xT, "TIMED root test, 1024 rows"); sync(); t_rt = time.time() - t
    t = time.time(); sg.Gv(th, xT, u); sync(); t_gv = time.time() - t
    t = time.time(); A.loss_on(th, xT, yT); sync(); t_f = time.time() - t
    A.CNT.update(c0)
    peak = torch.cuda.max_memory_allocated() / 2 ** 30 if DEV == "cuda" else None
    full = 2 * 250 * t_gv + 8 * t_rt + 4 * 25 * t_f * NA / 1024 + 60
    RES["projection"] = {"root_test_1024_s": t_rt, "root_test_rho32": r["rho32"], "Gv_1024_s": t_gv, "loss_1024_s": t_f,
                         "peak_GB_full_chunks": peak, "per_state_s": full,
                         "basis": "2 x 250 G products + 8 root tests + 4 x 25 line points + 60 s (state, setup)"}
    log("PROJECTION per state %.0f s (root test on 1024 rows %.2f s -> %s; G product %.3f s; peak %.2f GB at full chunk size) -> GATE "
        "(2 states <= 2700 s): %s" % (full, t_rt, "OK" if t_rt <= 60 else "EXCEEDS 60 s: the run must not start", t_gv,
                                      peak or 0, "OK" if 2 * full <= 2700 and t_rt <= 60 else "EXCEEDS"))


def main():
    import signal
    signal.signal(signal.SIGTERM, A.on_term)
    RES["settings"] = {"YSTATE": STATE, "YLR": LR, "YK": K, "YN": A.N, "YNF": A.NF, "YNA": NA, "YCGIT": CGIT, "seeds": {
        "D": A.SEED_D, "F": A.SEED_F, "A": SEED_A}, "tolerances": A.TOL, "torch": torch.__version__}
    log("A1 stage 3 split: state %d N=%d NA=%d NF=%d CG %d smoke=%s" % (STATE, A.N, NA, A.NF, CGIT, A.SMOKE))
    RES["imports_start"] = A.imported_md5s()
    for f_, h_ in sorted(RES["imports_start"].items()):
        log("import md5 %s  %s" % (h_, f_))
    try:
        rj = os.path.join(A.YIN, "results.json")
        if A.md5(rj) != os.environ["YRESMD5"]:
            sys.exit("ABORT: %s md5 is not YRESMD5" % rj)
        man = json.load(open(rj))["manifest"]
        th, dS = A.load_checked("tensors/theta_%d.pt" % STATE, man), A.load_checked("tensors/d_soap.pt", man)
        A.KEYS = list(th.keys())
        tf32 = torch.backends.cuda.matmul.allow_tf32
        th32, dS32, pre, gB, lr_call = state()                 # torch defaults during the loop (a1late_state.py)
        torch.backends.cuda.matmul.allow_tf32 = False
        for nm_, a_, b_ in (("theta", th32, th), ("d_SOAP", dS32, dS)):
            if not all(torch.equal(a_[k].to(F64), b_[k]) for k in A.KEYS):
                raise SystemExit("ABORT: rebuilt %s differs from the pinned %s" % (nm_, rj))
        m, P, step, RES["soap_call"] = soap_parts(pre, gB, lr_call, tf32)
        rel = A.norm(A.add(step, dS, -1.0)) / A.norm(dS)
        rt = A.norm(A.add(P(m), dS, -1.0)) / A.norm(dS)
        RES["soap_call"].update({"rebuilt_state_bit_exact": True, "step_rebuilt_vs_d_SOAP_rel": rel, "P(m)_vs_d_SOAP_rel": rt})
        log("state %d rebuilt bit-exact (TF32 %s); rebuilt step vs d_SOAP rel %.3g; P(m) (float64) vs d_SOAP rel %.3g" % (
            STATE, tf32, rel, rt))
        if rel > 1e-4 or rt > 1e-3:
            raise SystemExit("ABORT: SOAP's call is not reproduced (step rel %.3g > 1e-4 or P(m) rel %.3g > 1e-3)" % (rel, rt))
        dr = {}
        for nm_, sd_, n_ in (("D", A.SEED_D, A.N), ("F", A.SEED_F, A.NF), ("A", SEED_A, NA)):
            dr[nm_] = ys.draw(n_, torch.Generator(device=DEV).manual_seed(sd_))
        (xD, yD), (xF, yF), (xA, yA) = dr["D"], dr["F"], dr["A"]
        L0 = {k_: A.loss_on(th, *dr[k_]) for k_ in dr}
        gD = A.grad_on(th, xD, yD)
        RES["theta"] = {"L": L0, "grad_norm_D": A.norm(gD), "m_norm": A.norm(m), "cos_m_gD": float(A.flat(m).dot(A.flat(gD))) / (A.norm(m) * A.norm(gD))}
        A.save_t("m", m), A.save_t("g_D", gD)
        dirs = {"a": dS, "b": P(gD)}
        for key, rhs in (("c", m), ("d", gD)):
            t = time.time()
            snaps = A.sg.cg(th, xD, rhs, iters=CGIT, snaps=(64, 250))
            A.CNT["extra_fwd"] += 3 * CGIT * xD.shape[0]
            last = max(snaps)
            dirs[key] = snaps[last][0]
            RES["cg"][key] = {"residual": {str(i): r_ for i, (_, r_) in snaps.items()}, "iterations": last, "seconds": time.time() - t,
                              "label": "[truncation: G_D^+ by CG, iteration count a parameter]; P1 = order-1 GN (DESIGN O1) [truncation: order 1]"}
            if last < CGIT:
                RES["cg"][key]["early_stop"] = "CG stopped at iteration %d < YCGIT %d (q^T G q <= 0)" % (last, CGIT)
                RES["flags"].append("CG %s stopped early at iteration %d" % (key, last))
            log("CG %s: residuals %s [%.0fs]" % (key, RES["cg"][key]["residual"], time.time() - t))
        A.dump()
        phis = {n: make_phi(n) for n in ORDERS} if STATE != 150 else {}
        for key in "abcd":
            RES["corners"][key] = corner(key, th, dirs[key], xD, yD, xA, yA, xF, yF, L0, phis)
            A.dump()
        pS = A.add(th, dS)
        RES["soap_s1"] = {"dec_F": L0["F"] - A.loss_on(pS, xF, yF), "dec_D": L0["D"] - A.loss_on(pS, xD, yD), "label": "side by side only"}
        for n, ph in phis.items():
            RES["soap_s1"]["Phi%d_minus_L_D" % n] = A.obj_on(th, dS, xD, yD, ph) - (L0["D"] - RES["soap_s1"]["dec_D"])
        unc = [k_ for k_ in "abcd" if RES["corners"][k_].get("class") or "dec_F" not in RES["corners"][k_]]
        if unc:                                             # rho_fix: no split from an unclassified or unscored corner
            RES["split"] = {"state": STATE, "labels": LABEL, "refused": "corners %s unclassified or not scored (%s)" % (unc, A.UNCLASSIFIED)}
            RES["flags"].append("split refused: " + RES["split"]["refused"])
            raise SystemExit("ABORT: " + RES["split"]["refused"])
        a, b, c, d = (RES["corners"][k_]["dec_F"] for k_ in "abcd")
        RES["split"] = {"state": STATE, "labels": LABEL, "a": a, "b": b, "c": c, "d": d, "I": ((b - a) + (d - c)) / 2,
                        "O": ((c - a) + (d - b)) / 2, "X": (d - b) - (c - a), "I_P0": b - a, "O_I0": c - a, "I_P1": d - c, "O_I1": d - b,
                        "all_in_S": all(RES["corners"][k_]["in_S"] for k_ in "abcd")}
        if not RES["split"]["all_in_S"]:
            RES["flags"].append("a corner is not in {rho_hat_32 > 1} after the rescales")
        if STATE == 150:
            RES["side_by_side"] = side_by_side()
        log("SPLIT %s" % json.dumps(RES["split"]))
        if A.SMOKE:
            projection(th, dS)
        RES["complete"] = True
    finally:
        RES["imports_end"] = A.imported_md5s()
        if RES["imports_end"] != RES["imports_start"]:
            RES["flags"].append("IMPORTS CHANGED during the run")
        RES["flops_total"] = A.flops()
        A.dump()
        log("DONE %.0fs complete=%s flags=%s" % (time.time() - A.T0, RES["complete"], RES["flags"] or "none"))
    return 7 if "IMPORTS CHANGED during the run" in RES["flags"] else 0


if __name__ == "__main__":
    sys.exit(main())
