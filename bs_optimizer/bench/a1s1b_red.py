#!/usr/bin/env python
"""a1s1b_red.py -- A1 stage 1b, reduced (contract active/inbox/2026-11-29_0130_main_A1-stage1b-reduced-contract-v2.md, md5
ec5da57a1851184b592102040dde4463; plus thresholds set by the main agent and endorsed by the theory admin (active/audits/s1b_red_code_theory.md): the NNLS edge check passes at relative residual <= 0.05, fails
at >= 0.2, is inconclusive in between; reported at active windows 1e-3 (the decision) and 1e-5).  MEASURE-ONLY.

Region S = {d : m(d) < 1}, m(d) = max_u 1/|tau_u| over all sources (tanh, softmax denominators, LayerNorm variances) =
1 / srcR.theorem3_inv_m, zeros by srcR's Newton with series seeds (srcR.evaluate(certify=False)): exact as a definition, the
root-finding is NOT certified.  Solve: L-BFGS on L_D (as a1s1a.py: torch LBFGS, strong Wolfe, history 20), one iteration at a
time; an iterate with m >= 1 is replaced by d / (m (1 + 1e-3)) (exact homogeneity r_u(s d) = s r_u(d), Theorem 3.1; no new
evaluation), and the L-BFGS pair is formed with the actual (rescaled) displacement.  Starts: 1a's start_{zero,d_soap,lbmin,
pcg2}, each rescaled into S the same way.  End: interior (m < 0.999) -> gradient test; edge -> NNLS of -grad L_D on the (S)
gradients grad r_u of the active sources.  One argument-principle count on |tau| = 1 at each end point (srcR.circle_count).
Name: see NAME below.  Never "d*".  Every number: 1 seed (5), 1 state, preliminary.
Smoke (YN <= 64, 5 iterations): prints the projection of the full run (time, flops).  Smoke outputs go to no inbox.
Env: YOUT YIN YRESMD5 (required); YN YNF YITERS YTMAX YKG YM YMAXM YACTCAP.  No program in this file was run by its author.
"""
import hashlib
import json
import math
import os
import signal
import sys
import time

import numpy as np
import torch

HERE = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, HERE)
for _v in ("YOUT", "YIN", "YRESMD5"):
    if _v not in os.environ:
        sys.exit("a1s1b_red.py: %s must be set" % _v)
import yardstick_seq as ys  # noqa: E402
import stepgap as sg  # noqa: E402
import srcR  # noqa: E402

E, DEV, T = ys.E, ys.DEV, ys.T
F64, C128 = torch.float64, torch.complex128
OUT, YIN = os.environ["YOUT"], os.environ["YIN"]
N = int(E("YN", "1024"))
SMOKE = N <= 64
NF = int(E("YNF", "128" if SMOKE else "2048"))
ITERS = int(E("YITERS", "5" if SMOKE else "200"))
TMAX = float(E("YTMAX", "6600"))                    # soft deadline (s): stop iterating, still run the end checks; wrapper: timeout 2h
CFG = {"KG": int(E("YKG", "16")), "M": int(E("YM", "256")), "ETA": 0.02, "CAP": 20000}
TOL = {"rescale_margin": 1e-3, "interior_m": 0.999, "active_window": 1e-3, "active_window_report": 1e-5,
       "nnls_pass": 0.05, "nnls_fail": 0.2, "grad_pass": 1e-4, "grad_fail": 1e-2, "starts_agree": 0.10,
       "stall_nats_per_10": 1e-7, "max_reverts": 3, "count_maxM": int(E("YMAXM", "16384")), "active_cap": int(E("YACTCAP", "256"))}
SEED_D, SEED_F = 31001, 31002
STARTS = ("zero", "d_soap", "lbmin", "pcg2")
NAME = ("lowest found in {m<1} (Theorem 3.2 subset of R; zeros by Newton, not certified; stand-in for the best step; "
        "1 seed, 1 state, preliminary)")
LABEL = "1 seed, 1 state, preliminary"
EDGE_POLE = "on the edge of S only; R is larger there"
T0 = time.time()
os.makedirs(os.path.join(OUT, "tensors"), exist_ok=True)
RES = {"labels": LABEL, "smoke": SMOKE, "complete": False, "settings": {}, "flags": [], "timing": {}, "runs": {}}
CNT = {"fb_rows": 0, "f_rows": 0, "c_rows": 0, "cb_rows": 0}     # real fwd+bwd rows, real fwd rows, complex fwd rows, complex bwd rows
KEYS = None


def log(*a):
    print("[%7.1fs]" % (time.time() - T0), *a, flush=True)


def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def imported_md5s():
    out = {}
    for m in list(sys.modules.values()):
        f = getattr(m, "__file__", None)
        if f and os.path.isabs(f) and os.path.isfile(f) and os.path.realpath(f).startswith(HERE + os.sep):
            out[os.path.realpath(f)] = md5(os.path.realpath(f))
    return out


def load_checked(rel, manifest):
    p = os.path.join(YIN, rel)
    if manifest.get(rel) != md5(p):
        raise SystemExit("ABORT: %s md5 %s does not match its manifest %s" % (p, md5(p), manifest.get(rel)))
    return {k: v.to(DEV).to(F64) for k, v in torch.load(p).items()}


def save_t(name, t):
    torch.save({k: v.detach().cpu() for k, v in t.items()}, os.path.join(OUT, "tensors", name + ".pt"))
    return name


def add(a, b, s=1.0):
    return {k: a[k] + s * b[k] for k in a}


def scale(a, s):
    return {k: s * v for k, v in a.items()}


def flat(dct):
    return torch.cat([dct[k].reshape(-1) for k in KEYS])


def norm(a):
    return float(flat(a).norm())


# ---------------------------------------------------------------- flop counting (analytic; matrix products only, as bso.F_TOK)
_cfwd = srcR.cfwd


def _cfwd_counted(th, dd, x, *a, **k):
    CNT["c_rows"] += x.shape[0]
    return _cfwd(th, dd, x, *a, **k)


srcR.cfwd = _cfwd_counted                 # srcR's own calls resolve cfwd in its module namespace


def flops():
    ft = sg.bso.F_TOK * T
    return 3 * ft * CNT["fb_rows"] + ft * CNT["f_rows"] + 4 * ft * CNT["c_rows"] + 12 * ft * CNT["cb_rows"]


def loss_on(p, x, y):
    CNT["f_rows"] += x.shape[0]
    return sg.loss_on(p, x, y)


def grad_on(p, x, y):
    CNT["fb_rows"] += x.shape[0]
    return sg.big_grad(p, x, y)


# ---------------------------------------------------------------- m(d) and the sources
def m_of(th, d, S, prev=None):
    t = time.time()
    ev = srcR.evaluate(th, d, S, CFG, certify=False, prev=prev, log=lambda *a: None)
    im = ev["inv_m"]
    m = 1.0 / im if (math.isfinite(im) and im > 0) else 0.0
    if m == 0.0 and any(float(v.abs().max()) > 0 for v in d.values()):
        ev["flags"].append("no source zero found for a nonzero step (m set to 0)")
    ev["seconds"] = time.time() - t
    return m, ev


def tracked(ev):
    lim = ev["U"] if math.isfinite(ev["U"]) else ev["inv_m"]
    if not math.isfinite(lim):
        return None
    return [(k, ev["zeros"].nearest(k)[0]) for k in ev["zeros"].z if abs(ev["zeros"].nearest(k)[0]) < 1.5 * lim]


def key_name(k):
    return {"kind": ("%s%d" % (srcR.KIND[k[0]], k[2])) if k[0] < 2 else srcR.LN_NAMES[k[2]], "key": list(k)}


def attaining(ev):
    best = None
    for k in ev["zeros"].z:
        a = abs(ev["zeros"].nearest(k)[0])
        if best is None or a < best[1]:
            best = (k, a)
    return best


def grad_r(th, d, S, zeros, k):
    """(S) gradient of r_u = 1/|tau_u| for one source of any kind: Re(conj(tau) d_d f / (|tau|^3 f'(tau))), as
    srcR.grad_weighted (which takes LN sources only), with srcR.pick choosing the source function of the key's kind."""
    tau_c, fp_c, _ = zeros.nearest(k)
    n = torch.tensor([k[1]], device=DEV)
    tau = torch.tensor([tau_c], dtype=C128, device=DEV)
    with torch.no_grad():
        o, ok = srcR.track_to_zero(th, d, S, n, tau)
    src = {"kind": torch.tensor([k[0]], device=DEV), "a": torch.tensor([k[2]], device=DEV),
           "t": torch.tensor([k[3]], device=DEV), "j": torch.tensor([k[4]], device=DEV)}
    c = tau.conj() / (tau.abs() ** 3 * torch.tensor([fp_c], dtype=C128, device=DEV))
    dq = {kk: v.clone().requires_grad_(True) for kk, v in d.items()}
    hv = srcR.pick(srcR.cfwd(th, dq, S.X[n], tau, [M[n] for M in S.M0], o["sq_inside"].detach()), src)
    g = torch.autograd.grad((c * hv).real.sum(), list(dq.values()), allow_unused=True)
    CNT["cb_rows"] += 1
    return {kk: (gi if gi is not None else torch.zeros_like(d[kk])).detach() for kk, gi in zip(dq.keys(), g)}, bool(ok[0]), abs(fp_c)


def nnls(A, b, iters=500):
    """Lawson-Hanson: min |A x - b|, x >= 0 (a1s1b.py's helper, unchanged)"""
    k = A.shape[1]
    x = np.zeros(k)
    P = np.zeros(k, bool)
    w = A.T @ (b - A @ x)
    for _ in range(iters):
        if P.all() or (w[~P] <= 1e-15 * max(1.0, np.abs(w).max())).all():
            break
        j = int(np.argmax(np.where(~P, w, -np.inf)))
        P[j] = True
        while True:
            z = np.zeros(k)
            z[P] = np.linalg.lstsq(A[:, P], b, rcond=None)[0]
            if (z[P] > 0).all():
                x = z
                break
            neg = P & (z <= 0)
            alpha = np.min(x[neg] / (x[neg] - z[neg]))
            x = x + alpha * (z - x)
            P &= x > 1e-15
        w = A.T @ (b - A @ x)
    return x


def verdict(v, lo, hi):
    return "pass" if v <= lo else ("fail" if v >= hi else "inconclusive")


# ---------------------------------------------------------------- the solve from one start
def solve(name, th, d0, SD, xD, yD, xF, yF, LD0, LF0, g0, deadline):
    t_start, f_start = time.time(), flops()
    run = {"labels": LABEL, "iters": 0, "reverts": 0, "rescales": 0, "history": [], "best_L_D": [], "t_eval": []}
    RES["runs"][name] = run
    m, ev = m_of(th, d0, SD)
    prev = tracked(ev)
    run["start"] = {"m": m, "L_D": loss_on(add(th, d0), xD, yD), "rescaled_by": None}
    if m >= 1:
        s = 1.0 / (m * (1 + TOL["rescale_margin"]))
        d0, m = scale(d0, s), m * s
        prev = [(k_, t_ / s) for k_, t_ in prev] if prev else None
        run["start"]["rescaled_by"] = s
        run["start"]["L_D_rescaled"] = loss_on(add(th, d0), xD, yD)
    run["start"]["m_after"] = m
    gs = norm(grad_on(add(th, d0), xD, yD))
    run["start"]["grad_norm_D"] = gs
    log("start %-6s m %.6g (rescaled by %s) L_D %.6f" % (name, run["start"]["m"], run["start"]["rescaled_by"],
                                                        run["start"].get("L_D_rescaled", run["start"]["L_D"])))
    q = {k: (th[k] + d0[k]).clone().requires_grad_(True) for k in KEYS}
    params = [q[k] for k in KEYS]

    def new_opt():
        return torch.optim.LBFGS(params, lr=1, max_iter=1, max_eval=25, history_size=20, line_search_fn="strong_wolfe",
                                 tolerance_grad=0, tolerance_change=0)

    def closure():
        opt.zero_grad()
        tot = 0.0
        for i in range(0, xD.shape[0], 128):
            l_ = ys.loss_fn(ys.fwd(q, xD[i:i + 128]), yD[i:i + 128]) * (min(128, xD.shape[0] - i) / xD.shape[0])
            l_.backward()
            tot += float(l_)
        CNT["fb_rows"] += xD.shape[0]
        return torch.tensor(tot, dtype=F64)

    def cur_d():
        return {k: q[k].detach() - th[k] for k in KEYS}

    opt = new_opt()
    L_prev = run["start"].get("L_D_rescaled", run["start"]["L_D"])
    best = {"L_D": L_prev, "d": {k: v.clone() for k, v in d0.items()}, "m": m, "prev": prev, "iter": 0}
    run["end_reason"] = "iteration cap %d reached" % ITERS
    bad = 0
    for it in range(1, ITERS + 1):
        if time.time() > deadline:
            run["end_reason"] = "soft deadline YTMAX reached at iteration %d" % it
            break
        x_old = flat(cur_d()).clone()
        opt.step(closure)
        d = cur_d()
        moved = bool((flat(d) - x_old).abs().max() > 0)
        m, ev = m_of(th, d, SD, prev)
        run["t_eval"].append(ev["seconds"])
        proj = False
        if m >= 1:
            s = 1.0 / (m * (1 + TOL["rescale_margin"]))
            with torch.no_grad():
                for k in KEYS:
                    q[k].copy_(th[k] + s * d[k])
            d, m, proj = cur_d(), m * s, True
            st = opt.state[opt._params[0]]
            st["d"], st["t"] = flat(d) - x_old, 1.0          # the next secant pair uses the actual displacement
            run["rescales"] += 1
            tr = tracked(ev)
            prev = [(k_, t_ / s) for k_, t_ in tr] if tr else prev
        else:
            prev = tracked(ev) or prev
        LD = loss_on(add(th, d), xD, yD)
        run["iters"] = it
        run["history"].append([it, LD, m, proj, ev["seconds"]])     # iteration, L_D, m, rescaled, seconds of m(d)
        if ev["flags"]:
            run.setdefault("eval_flags", []).append([it, ev["flags"]])
        if LD < best["L_D"]:
            best = {"L_D": LD, "d": {k: v.clone() for k, v in d.items()}, "m": m, "prev": prev, "iter": it}
            bad = 0
        if (not moved) or LD > L_prev:                       # no descent direction, or the rescale raised L_D: revert, new history
            bad += 1
            run["reverts"] += 1
            with torch.no_grad():
                for k in KEYS:
                    q[k].copy_(th[k] + best["d"][k])
            prev, LD = best["prev"], best["L_D"]
            opt = new_opt()
            if bad >= TOL["max_reverts"]:
                run["end_reason"] = "%d reverts in a row at iteration %d (stalled)" % (bad, it)
                break
        L_prev = LD
        run["best_L_D"].append(best["L_D"])
        if it > 10 and run["best_L_D"][-11] - best["L_D"] < TOL["stall_nats_per_10"]:
            run["end_reason"] = "decrease below %g nats over 10 iterations at iteration %d" % (TOL["stall_nats_per_10"], it)
            break
        if it % 10 == 0:
            log("run %-6s it %3d L_D %.6f m %.6f rescales %d reverts %d" % (name, it, best["L_D"], best["m"], run["rescales"], run["reverts"]))
            if best["m"] < TOL["interior_m"] and norm(grad_on(add(th, best["d"]), xD, yD)) / gs <= TOL["grad_pass"]:
                run["end_reason"] = "interior gradient test met at iteration %d" % it
                break
        if it % 20 == 0:
            save_t("best_%s" % name, best["d"])
            dump()
    run["t_solve_s"] = time.time() - t_start
    run["end"] = end_checks(name, th, best["d"], best["prev"], SD, xD, yD, xF, yF, LD0, LF0, g0, gs)
    run["end"]["best_iter"] = best["iter"]
    run["t_eval_mean"] = float(np.mean(run["t_eval"])) if run["t_eval"] else None
    run["seconds"] = time.time() - t_start
    run["flops"] = flops() - f_start
    e = run["end"]
    log("run %-6s END %s: L_D %.6f L_F %.6f m %.6f edge %s check %s attaining %s in_S(count) %s [%.0fs, %.3g flops]" % (
        name, run["end_reason"], e["L_D"], e["L_F"], e["m"], e["edge"], e["check"]["verdict"], e["attaining"],
        e["count"]["in_S"], run["seconds"], run["flops"]))
    return run


def end_checks(name, th, d, prev, SD, xD, yD, xF, yF, LD0, LF0, g0, gs):
    save_t("end_%s" % name, d)
    m, ev = m_of(th, d, SD, prev)
    p = add(th, d)
    gL = grad_on(p, xD, yD)
    gf = flat(gL)
    rec = {"labels": LABEL, "file": "end_%s" % name, "m": m, "m_hat (LN discs, information)": ev["m_hat"],
           "L_D": loss_on(p, xD, yD), "L_F": loss_on(p, xF, yF), "grad_rel_start": float(gf.norm()) / gs,
           "grad_rel_theta": float(gf.norm()) / g0, "edge": m >= TOL["interior_m"], "eval_flags": ev["flags"],
           "run_off": {"head": float(d["head"].norm()), "hb": float(d["hb"].norm()), "all": norm(d)}}
    rec["dec_D"], rec["dec_F"] = LD0 - rec["L_D"], LF0 - rec["L_F"]
    att = attaining(ev)
    rec["attaining"] = key_name(att[0])["kind"] if att else None
    rec["attaining_key"] = list(att[0]) if att else None
    if att and m > 0 and abs(att[1] * m - 1) > 1e-9:
        rec["eval_flags"] = rec["eval_flags"] + ["attaining |tau| %.12g differs from 1/m %.12g" % (att[1], 1 / m)]
    rec["edge_label"] = None
    if rec["edge"] and att:
        rec["edge_label"] = EDGE_POLE if att[0][0] < 2 else "on the edge of S (a LayerNorm source attains m)"
    # optimality check
    if not rec["edge"]:
        v = rec["grad_rel_start"]
        rec["check"] = {"type": "interior: |grad L_D| / its start value", "value": v,
                        "verdict": verdict(v, TOL["grad_pass"], TOL["grad_fail"])}
    else:
        rs = sorted(((k, 1.0 / abs(ev["zeros"].nearest(k)[0])) for k in ev["zeros"].z), key=lambda e_: -e_[1])
        act = [(k, r) for k, r in rs if r >= m * (1 - TOL["active_window"])]
        if len(act) > TOL["active_cap"]:
            RES["flags"].append("run %s: %d active sources, the first %d (largest r_u) used" % (name, len(act), TOL["active_cap"]))
            act = act[:TOL["active_cap"]]
        cols, info = [], []
        for k, r in act:
            g, ok, afp = grad_r(th, d, SD, ev["zeros"], k)
            cols.append(flat(g).cpu().numpy())
            info.append({"source": key_name(k), "r": r, "abs_fp": afp, "track_ok": ok, "simple (|f'| > 0)": afp > 0})
        G = np.stack(cols, 1)
        b = -gf.cpu().numpy()
        out = {"type": "edge: NNLS of -grad L_D on grad r_u of the active sources (condition (S))", "active": info}
        for tag, w in (("window_1e-3", TOL["active_window"]), ("window_1e-5", TOL["active_window_report"])):
            sel = [i for i, (_, r) in enumerate(act) if r >= m * (1 - w)]
            lam = nnls(G[:, sel], b)
            res = float(np.linalg.norm(b - G[:, sel] @ lam) / max(np.linalg.norm(b), 1e-300))
            out[tag] = {"n_active": len(sel), "resid_rel": res, "multipliers": lam.tolist(),
                        "verdict": verdict(res, TOL["nnls_pass"], TOL["nnls_fail"])}
        out["value"] = out["window_1e-3"]["resid_rel"]
        out["verdict"] = out["window_1e-3"]["verdict"]
        rec["check"] = out
    # end-point check against a missed zero: one count on |tau| = 1 (no second circle; not a certification of the region)
    if m == 0.0 and norm(d) == 0:
        rec["count"] = {"in_S": True, "note": "zero step: no source has a zero"}
    else:
        n = torch.arange(SD.N, device=DEV)
        cc = srcR.circle_count(th, d, SD, n, torch.ones(SD.N, dtype=F64, device=DEV), CFG["M"], maxM=TOL["count_maxM"])
        nu = srcR.nu_counts(cc)
        nz = {"tanh": int((cc["cnt_t"] != 0).sum()), "smx": int((cc["cnt_s"] != 0).sum()), "LN": int((nu != 0).sum())}
        nok = int((~cc["ok"]).sum())
        rec["count"] = {"rows_not_accepted": nok, "sources_with_zero_inside": nz, "M_max_used": int(cc["M_used"].max()),
                        "in_S": (nok == 0 and sum(nz.values()) == 0),
                        "note": "argument-principle count on |tau| = 1 at this point only (srcR.circle_count)"}
        if nok:
            rec["count"]["in_S"] = None
    return rec


# ---------------------------------------------------------------- results
def dump():
    RES["timing"]["total_s"] = time.time() - T0
    RES["flops_total"] = flops()
    RES["manifest"] = {os.path.join("tensors", f_): md5(os.path.join(OUT, "tensors", f_))
                       for f_ in sorted(os.listdir(os.path.join(OUT, "tensors")))}
    with open(os.path.join(OUT, "results.json.tmp"), "w") as f:
        json.dump(RES, f, indent=1, default=str)
    os.replace(os.path.join(OUT, "results.json.tmp"), os.path.join(OUT, "results.json"))


def summary(LD0, LF0):
    ends = {nm: r["end"] for nm, r in RES["runs"].items() if "end" in r}
    valid = {nm: e for nm, e in ends.items() if e["count"]["in_S"] is True}
    out = {"name": NAME, "starts_run": list(ends), "starts_in_S_by_count": list(valid)}
    s = RES["soap"]
    out["soap_dec_D"], out["soap_dec_F"] = s["dec_D"], s["dec_F"]
    if valid:
        low = min(valid, key=lambda nm: valid[nm]["L_D"])
        e = valid[low]
        decs = [v["dec_D"] for v in valid.values()]
        spread = (max(decs) - min(decs)) / abs(e["dec_D"]) if e["dec_D"] != 0 else float("inf")
        out.update({"lowest_start": low, "L_D": e["L_D"], "L_F": e["L_F"], "dec_D": e["dec_D"], "dec_F": e["dec_F"],
                    "m": e["m"], "edge": e["edge"], "edge_label": e["edge_label"], "attaining": e["attaining"],
                    "check": e["check"]["verdict"], "dec_D_spread_rel": spread,
                    "soap_dec_F_over_lowest_dec_F": (s["dec_F"] / e["dec_F"]) if e["dec_F"] != 0 else None})
        ok = (len(valid) == len(STARTS) and spread <= TOL["starts_agree"] and e["check"]["verdict"] in ("pass", "fail"))
        out["verdict"] = ("STOP CONDITION MET: starts agree to %.1f%% on D, optimality check %s" % (100 * spread, e["check"]["verdict"])
                          if ok else "INCONCLUSIVE: to the owner with the numbers (starts in S %d/%d, spread %.3g, check %s)"
                          % (len(valid), len(STARTS), spread, e["check"]["verdict"]))
    else:
        out["verdict"] = "INCONCLUSIVE: no end point passed its count on |tau| = 1"
    RES["result"] = out
    log("RESULT %s" % json.dumps(out, default=str))


def projection():
    fN = 1024.0 / N
    fI = 200.0 / max(ITERS, 1)
    tt = sum(r["t_solve_s"] for r in RES["runs"].values()) * fN * fI
    te = sum(r["seconds"] - r["t_solve_s"] for r in RES["runs"].values()) * fN
    t_all = tt + te + RES["timing"]["setup_s"] * fN
    fl = RES["flops_total"] * fN * fI
    RES["projection"] = {"full_run_s": t_all, "full_run_flops": fl, "basis": "smoke times and flops x %.0f (rows) x %.0f "
                         "(iterations: 200 per start, worst case, no early stop); end checks x rows only" % (fN, fI)}
    log("PROJECTION full run: %.0f s (%.2f h), %.3g flops -> GATE (<= 7200 s): %s" % (
        t_all, t_all / 3600, fl, "OK" if t_all <= 7200 else "EXCEEDS: the run must not start; to the owner"))


def on_term(*a):
    raise SystemExit(124)              # timeout: the finally block writes the partial results


def main():
    global KEYS
    torch.backends.cuda.matmul.allow_tf32 = False
    signal.signal(signal.SIGTERM, on_term)
    RES["settings"] = {"YN": N, "YNF": NF, "YITERS": ITERS, "YTMAX": TMAX, "cfg": CFG, "tolerances": TOL, "seeds": {"D": SEED_D, "F": SEED_F},
                       "starts": list(STARTS), "dtype": "float64 / complex128", "torch": torch.__version__,
                       "flops": "analytic, matrix products only (bso.F_TOK): real fwd 1, fwd+bwd 3, complex fwd 4, complex bwd 12 "
                                "per token; series screens and seeds not counted"}
    log("A1s1b reduced: N=%d NF=%d ITERS=%d TMAX=%.0f smoke=%s cfg=%s tol=%s" % (N, NF, ITERS, TMAX, SMOKE, CFG, TOL))
    RES["imports_start"] = imported_md5s()
    for f_, h_ in sorted(RES["imports_start"].items()):
        log("import md5 %s  %s" % (h_, f_))
    rj = os.path.join(YIN, "results.json")
    if md5(rj) != os.environ["YRESMD5"]:
        sys.exit("ABORT: 1a results.json md5 %s is not YRESMD5" % md5(rj))
    man1 = json.load(open(rj))["manifest"]
    th = load_checked("tensors/theta_150.pt", man1)
    KEYS = list(th.keys())
    dS = load_checked("tensors/d_soap.pt", man1)
    starts = {nm: load_checked("tensors/start_%s.pt" % nm, man1) for nm in STARTS}
    gD, gF = torch.Generator(device=DEV).manual_seed(SEED_D), torch.Generator(device=DEV).manual_seed(SEED_F)
    xD, yD = ys.draw(N, gD)
    xF, yF = ys.draw(NF, gF)
    SD = srcR.Set("D", xD, th)
    LD0, LF0 = loss_on(th, xD, yD), loss_on(th, xF, yF)
    g0 = norm(grad_on(th, xD, yD))
    RES["theta"] = {"L_D": LD0, "L_F": LF0, "grad_norm_D": g0}
    mS, evS = m_of(th, dS, SD)
    pS = add(th, dS)
    RES["soap"] = {"m": mS, "L_D": loss_on(pS, xD, yD), "L_F": loss_on(pS, xF, yF), "labels": LABEL,
                   "attaining": (key_name(attaining(evS)[0])["kind"] if attaining(evS) else None)}
    RES["soap"]["dec_D"], RES["soap"]["dec_F"] = LD0 - RES["soap"]["L_D"], LF0 - RES["soap"]["L_F"]
    RES["timing"]["setup_s"] = time.time() - T0
    log("theta: L_D %.6f L_F %.6f |grad| %.4e; SOAP: m %.6g dec_D %.4e dec_F %.4e" % (LD0, LF0, g0, mS, RES["soap"]["dec_D"], RES["soap"]["dec_F"]))
    dump()
    deadline = T0 + TMAX
    try:
        for nm in STARTS:
            if time.time() > deadline:
                RES["flags"].append("soft deadline reached before start %s: not run" % nm)
                break
            solve(nm, th, starts[nm], SD, xD, yD, xF, yF, LD0, LF0, g0, deadline)
            dump()
        summary(LD0, LF0)
        if SMOKE:
            dump()
            projection()
        RES["complete"] = True
    finally:
        RES["imports_end"] = imported_md5s()
        for f_, h_ in sorted(RES["imports_end"].items()):
            log("import md5 %s  %s" % (h_, f_))
        if RES["imports_end"] != RES["imports_start"]:
            RES["flags"].append("IMPORTS CHANGED during the run")
        dump()
        log("DONE %.0fs complete=%s flags=%s" % (time.time() - T0, RES["complete"], RES["flags"] or "none"))
    return 7 if "IMPORTS CHANGED during the run" in RES["flags"] else 0


if __name__ == "__main__":
    sys.exit(main())
