#!/usr/bin/env python
"""a1s1b.py -- A1 stage 1b (contract active/inbox/2026-11-28_2430_worker_A1-stage1b-contract-v3.md, md5 75be2b1b...;
predictions -v3 md5 c24a8928...; theory/H1_removable_sources.md md5 f2788f61...).  MEASURE-ONLY.

YPHASE=A  Phase A (contract sections 4, 5): exact m_hat (certified counts) at the 1a points, Theorem 3's m, G' tests at the
          attaining sources, the Darboux prediction of the 1a root test, the rescaled starts and check-1 points.
YPHASE=B  Phase B (section 6): barrier solves on {m_hat < 1} from the starts, end checks E1-E3, names (section 1).
YPHASE=AB smoke test only (YN <= 128): Phase A on d_SOAP (D) and Phase B from 0 and d_SOAP, then the projection (section 9).
Inputs: the 1a run YIN (results.json pinned by YRESMD5, tensors checked against its manifest); Phase B also YINA (Phase A run,
results.json pinned by YAMD5 in the wrapper, tensors checked against its manifest).
Names: never "d*" (theory B3).  Every number: 1 seed (5), 1 state, preliminary.  Smoke outputs go to no inbox.
YM = complex passes per circle (YM/2 samples, each with its forward-difference pass, theory note n2); YMD likewise for the
Darboux circles; YKG = seed/screen order; YMU = barrier stages; YITERS = iteration cap per start; YTMAX = wall-clock cap (s).
No program in this file was run by its author.
"""
import hashlib
import json
import math
import os
import sys
import time

import numpy as np
import torch

HERE = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, HERE)
for _v in ("YOUT", "YPHASE", "YIN", "YRESMD5"):
    if _v not in os.environ:
        sys.exit("a1s1b.py: %s must be set" % _v)
import yardstick_seq as ys  # noqa: E402
import series  # noqa: E402
import stepgap as sg  # noqa: E402
import rootR  # noqa: E402
import srcR  # noqa: E402

E, DEV = ys.E, ys.DEV
F64, C128 = torch.float64, torch.complex128
PHASE = os.environ["YPHASE"]
OUT, YIN, YINA = os.environ["YOUT"], os.environ["YIN"], E("YINA", "")
N, NF = int(E("YN", "1024")), int(E("YNF", "2048"))
SMOKE = N <= 128
KG, YM, YMD = int(E("YKG", "16")), int(E("YM", "512")), int(E("YMD", "256"))
NMU, ITERS = int(E("YMU", "7")), int(E("YITERS", "700"))
TMAX = float(E("YTMAX", "2400" if PHASE == "A" else "18000"))
T_START = 3600.0                                            # 1 h per start (section 6)
SEED_D, SEED_F = 31001, 31002
CFG = {"KG": KG, "M": max(8, YM // 2), "MD": max(8, YMD // 2), "ETA": 0.02, "CAP": 20000}
TOL = {"interior_margin": 1e-3, "interior_grad": 1e-4, "active": 1e-5, "E3_resid": 1e-3, "nu": 1e-3,
       "S_annulus_try": [1e-4, 3e-4, 1e-3, 3e-3], "data_ratio": [0.9, 1.1], "data_gap": 0.1}
T0 = time.time()
for sub in ("tensors", "src", "coeffs"):
    os.makedirs(os.path.join(OUT, sub), exist_ok=True)
RES = {"labels": "1 seed (5), 1 state, preliminary", "phase": PHASE, "smoke": SMOKE, "settings": {}, "flags": [],
       "timing": {}, "points": {}, "starts": {}, "runs": {}}


def log(*a):
    print("[%8.1fs]" % (time.time() - T0), *a, flush=True)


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
        if not f or not os.path.isabs(f) or not os.path.isfile(f):
            continue
        rp = os.path.realpath(f)
        if rp.startswith(HERE + os.sep):
            out[rp] = md5(rp)
    return out


def save_t(name, t):
    path = os.path.join(OUT, "tensors", name + ".pt")
    torch.save({k: v.detach().cpu() for k, v in t.items()}, path)
    return name


def load_checked(run_dir, rel, manifest):
    p = os.path.join(run_dir, rel)
    if manifest.get(rel) != md5(p):
        raise SystemExit("ABORT: %s md5 %s does not match its manifest %s" % (p, md5(p), manifest.get(rel)))
    return {k: v.to(DEV).to(F64) for k, v in torch.load(p).items()}


def add(a, b, s=1.0):
    return {k: a[k] + s * b[k] for k in a}


def scale(a, s):
    return {k: s * v for k, v in a.items()}


KEYS = None


def flat(dct):
    return torch.cat([dct[k].reshape(-1) for k in KEYS])


def unflat(v, like):
    out, i = {}, 0
    for k in KEYS:
        n_ = like[k].numel()
        out[k] = v[i:i + n_].view_as(like[k])
        i += n_
    return out


def norm(a):
    return math.sqrt(sum(float((v ** 2).sum()) for v in a.values()))


def root_norms(th, d, X, K):
    """per-order norms of the output coefficients (series.taylor, chunks of 256), as 1a's series_norms [truncation: K]"""
    sq = torch.zeros(K + 1, dtype=F64, device=DEV)
    rates = None
    with torch.no_grad():
        for i in range(0, X.shape[0], 256):
            zs, _ = series.taylor(th, d, X[i:i + 256], K)
            sq += torch.stack([z.to(F64).pow(2).sum() for z in zs])
            rr = series.LAST["rates"]
            rates = rr if rates is None else [max(a_, b_) for a_, b_ in zip(rates, rr)]
    return sq.sqrt(), rates


def root_test(name, th, d, X):
    nk, rates = root_norms(th, d, X, 32)
    np.save(os.path.join(OUT, "coeffs", name + "_K32_norms.npy"), nk.cpu().numpy())
    return {"rho32": rootR.radius_from_norms(nk), "rho24": rootR.radius_from_norms(nk[:25]),
            "linearised_rates (estimate)": rates}


def zeros_dump(ev, fac=1.3):
    U = ev["U"]
    out = []
    if not math.isfinite(U):
        return out
    for k, lst in ev["zeros"].z.items():
        for tau, fp, res in lst:
            if abs(tau) < fac * U:
                out.append({"key": list(k), "kind": srcR.KIND[k[0]] if k[0] < 2 else srcR.LN_NAMES[k[2]],
                            "tau": [tau.real, tau.imag], "abs": abs(tau), "fp": [fp.real, fp.imag], "resid": res})
    out.sort(key=lambda e: e["abs"])
    return out


def key_name(k):
    return None if k is None else {"kind": srcR.KIND[k[0]] if k[0] < 2 else srcR.LN_NAMES[k[2]], "key": list(k)}


def theorem3_attaining(ev):
    """the pole-type source attaining Theorem 3's 1/m, if 1/m is set by a pole"""
    best = None
    for k in ev["zeros"].keys(0) + ev["zeros"].keys(1):
        a = abs(ev["zeros"].nearest(k)[0])
        if best is None or a < best[1]:
            best = (k, a)
    if best and abs(best[1] - ev["inv_m"]) <= 1e-12 * best[1]:
        return best[0]
    return None


# ------------------------------------------------------------------------------------------------- Phase A
def point_record(name, th, d, S, ev, saved_norms):
    rec = {"set": S.name, "U (1/m_hat)": ev["U"], "m_hat": ev["m_hat"], "inv_m (Theorem 3)": ev["inv_m"],
           "ratio U / inv_m": (ev["U"] / ev["inv_m"] if math.isfinite(ev["U"]) and ev["inv_m"] > 0 else None),
           "attaining (m_hat)": key_name(ev["attaining"]), "certified": ev["certified"], "ok": ev["ok"],
           "count": ev.get("count"), "n_candidates": ev.get("n_candidates"), "flags": ev["flags"]}
    att = ev["attaining"]
    if att is not None:
        z = ev["zeros"].nearest(att)
        rec["attaining_tau"], rec["attaining_resid"] = [z[0].real, z[0].imag], z[2]
        g = srcR.grad_weighted(th, d, S, ev["zeros"], [(att, 1.0)])
        save_t("grad_%s_%s" % (name, S.name), g)
        rec["euler (grad r . d / r)"] = sum(float((g[k] * d[k]).sum()) for k in g) / ev["m_hat"]
        rec["gprime"] = [srcR.gprime(th, d, S, k, ev["zeros"].nearest(k)[0]) for k in srcR.active_set(ev, TOL["active"])]
        pk = theorem3_attaining(ev)
        if pk is not None:
            rec["gprime_theorem3_pole"] = srcR.gprime(th, d, S, pk, ev["zeros"].nearest(pk)[0])
        rec["darboux"] = srcR.darboux(th, d, S, ev, CFG, saved_norms=saved_norms, log=log)
    with open(os.path.join(OUT, "src", "%s_%s.json" % (name, S.name)), "w") as f:
        json.dump({"zeros_within_1.3U": zeros_dump(ev), "record": rec}, f, indent=1, default=str)
    return rec


def exact_ok(rec):
    reasons = []
    if not rec["ok"]:
        reasons.append("evaluation failed")
    if not rec["certified"]:
        reasons.append("count not certified")
    if rec.get("attaining_resid", 0.0) > 1e-10:
        reasons.append("Newton residual")
    if any("E1 violated" in f_ for f_ in rec["flags"]):
        reasons.append("E1")
    for gp in rec.get("gprime", []):
        if not all(e["track_ok"] for e in gp["eps"].values()):
            reasons.append("G' tracking failed")
    return reasons


def phase_A(th, dS, starts1a, chk1, SD, SF, xD, yD, xF, yF, LD0, LF0, recs1a):
    pts = [("d_soap", dS, SD)]
    if not SMOKE:
        pts += [("d_soap", dS, SF), ("start_lbmin", starts1a["lbmin"], SD), ("start_pcg2", starts1a["pcg2"], SD)]
        pts += [(nm, dd, SD) for nm, dd in chk1.items()]
    reasons = {}
    for name, d, S in pts:
        t = time.time()
        ev = srcR.evaluate(th, d, S, CFG, certify=True, log=log)
        saved = None
        rr = [r for r in recs1a if r["point"] == name and r["set"] == S.name and r["order"] == 32]
        if rr and not SMOKE:
            saved = np.load(os.path.join(YIN, "coeffs", rr[0]["norms_file"])).tolist()
        rec = point_record(name, th, d, S, ev, saved)
        rec["root_test_1a (estimate, read from the pinned results.json)"] = rr[0]["rho"] if rr else None
        rec["seconds"] = time.time() - t
        RES["points"]["%s_%s" % (name, S.name)] = rec
        reasons["%s_%s" % (name, S.name)] = exact_ok(rec)
        log("point %s on %s: 1/m_hat %.8g, 1/m %.8g, attaining %s, certified %s [%.0fs]"
            % (name, S.name, ev["U"], ev["inv_m"], key_name(ev["attaining"]), ev["certified"], rec["seconds"]))
        if time.time() - T0 > TMAX:
            RES["verdict"] = "ABORTED: Phase A time cap %.0f s (partial results)" % TMAX
            return finish(8)
    # rescaled starts (homogeneity, Theorem 3.1 / H1 3.2) and check-1 points
    resc = {}
    if not SMOKE:
        for nm in ("lbmin", "pcg2"):
            r = RES["points"]["start_%s_D" % nm]
            mh = r["m_hat"]
            s = 0.95 / mh if mh >= 0.95 else 1.0
            d = scale(starts1a[nm], s)
            resc[nm] = {"scale": s, "m_hat": mh * s, "L_D": sg.loss_on(add(th, d), xD, yD), "L_F": sg.loss_on(add(th, d), xF, yF),
                        "file": save_t("start_%s_rescaled" % nm, d)}
        best = None
        for nm, dd in chk1.items():
            mh = RES["points"]["%s_D" % nm]["m_hat"]
            s = 0.95 / mh
            d = scale(dd, s)
            rec = {"scale": s, "m_hat": 0.95, "L_D": sg.loss_on(add(th, d), xD, yD), "L_F": sg.loss_on(add(th, d), xF, yF),
                   "root_test (cross-check only; gates nothing)": root_test(nm + "_rescaled", th, d, xD),
                   "file": save_t("%s_rescaled" % nm, d)}
            resc[nm] = rec
            if best is None or rec["L_D"] < best[1]:
                best = (nm, rec["L_D"], d)
        others = [LD0, sg.loss_on(add(th, dS), xD, yD), resc["lbmin"]["L_D"], resc["pcg2"]["L_D"]]
        if best is not None and best[1] < min(others):
            resc["start5"] = {"from": best[0], "L_D": best[1], "file": save_t("start5", best[2])}
    RES["rescaled"] = resc
    bad = {k: v for k, v in reasons.items() if v}
    RES["verdict"] = "EXACT CHECKS PASSED" if not bad else "EXACT CHECKS FAILED: %s" % bad
    log("Phase A verdict: %s" % RES["verdict"])
    return 0


# ------------------------------------------------------------------------------------------------- Phase B
class Barrier:
    def __init__(self, th, S, xD, yD, mu, kappa, state):
        self.th, self.S, self.xD, self.yD, self.mu, self.kappa, self.state = th, S, xD, yD, mu, kappa, state

    def __call__(self, xf):
        d = unflat(xf, self.th)
        st = self.state
        st["n_eval"] += 1
        t = time.time()
        ev = srcR.evaluate(self.th, d, self.S, CFG, certify=False, prev=st["prev"], kappa=self.kappa, log=lambda *a: None)
        st["t_eval"].append(time.time() - t)
        st["last_ev"] = ev
        if not ev["ok"]:
            return float("inf"), None
        mk, items = srcR.smooth_set(ev, self.kappa)
        if mk >= 1:
            return float("inf"), None
        p = add(self.th, d)
        L = sg.loss_on(p, self.xD, self.yD)
        gL = flat(sg.big_grad(p, self.xD, self.yD))
        if items:
            gm = flat(srcR.grad_weighted(self.th, d, self.S, ev["zeros"], items))
            g = gL + self.mu / (1 - mk) * gm
        else:
            g = gL
        st["last_mk"] = mk
        return L - self.mu * math.log1p(-mk), g


def tracked(ev):
    U = ev["U"] if math.isfinite(ev["U"]) else float("inf")
    return [(k, ev["zeros"].nearest(k)[0]) for k in ev["zeros"].z if abs(ev["zeros"].nearest(k)[0]) < 1.5 * U]


def lbfgs(phi, x, f, g, g0n, maxit, t_end, state, hist):
    S_, Y_ = hist
    fh = [f]
    for it in range(maxit):
        if float(g.norm()) <= 1e-6 * g0n:
            return x, f, g, "gradient", it
        q = g.clone()
        al = []
        for s, y in reversed(list(zip(S_, Y_))):
            rho = 1.0 / float(y.dot(s))
            a = rho * float(s.dot(q))
            al.append((a, rho, s, y))
            q -= a * y
        if S_:
            q *= float(S_[-1].dot(Y_[-1])) / float(Y_[-1].dot(Y_[-1]))
        else:
            q *= min(1.0, 1e-2 / max(float(g.norm()), 1e-300))
        for a, rho, s, y in reversed(al):
            b = rho * float(y.dot(q))
            q += (a - b) * s
        p = -q
        if float(p.dot(g)) >= 0:
            p = -g * min(1.0, 1e-2 / max(float(g.norm()), 1e-300))
            S_.clear()
            Y_.clear()
        t = 1.0
        for ls in range(40):
            xn = x + t * p
            fn, gn = phi(xn)
            if math.isfinite(fn) and gn is not None and fn <= f + 1e-4 * t * float(p.dot(g)):
                break
            t *= 0.5                                               # rejected (infeasible, failed or no decrease): halve
        else:
            return x, f, g, "line search failed", it
        state["prev"] = tracked(state["last_ev"])
        s, y = xn - x, gn - g
        if float(s.dot(y)) > 1e-12 * float(s.norm()) * float(y.norm()):    # (s, y) pair kept
            S_.append(s)
            Y_.append(y)
            if len(S_) > 20:
                S_.pop(0)
                Y_.pop(0)
        x, f, g = xn, fn, gn
        state["iters"] += 1
        fh.append(f)
        if len(fh) > 5 and fh[-6] - f < 1e-13:
            return x, f, g, "stall", it + 1
        if time.time() > t_end:
            return x, f, g, "time", it + 1
    return x, f, g, "iterations", maxit


def certify_point(th, d, S, prev, full):
    """full: the two-circle certified count (end points); otherwise one circle at |tau| = 1 (feasibility certificate)"""
    ev = srcR.evaluate(th, d, S, CFG, certify=full, prev=prev, log=log)
    if full:
        return ev, ev["certified"] and ev["m_hat"] < 1
    f0 = ev.get("f0")
    if f0 is None:
        f0 = srcR.screen_all(th, d, S, KG)[1]
    cert = srcR.certify_counts(th, d, S, ev["zeros"], f0, dict(CFG, radii=[1.0]), log)
    ev["count_unit"] = cert
    info = srcR.radius_info(ev["zeros"], S.N, S.X.device)
    ev.update({k: info[k] for k in ("U", "m_hat", "inv_m", "attaining")})
    ev["eff"], ev["disc"] = info["eff"], info["disc"]
    return ev, cert["certified"] and ev["m_hat"] < 1


def nnls(A, b, iters=500):
    """Lawson-Hanson: min |A x - b|, x >= 0"""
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


def end_checks(name, th, d, SD, SF, xD, yD, xF, yF, LD0, LF0, g0n, ev):
    p = add(th, d)
    gL = sg.big_grad(p, xD, yD)
    gLf = flat(gL)
    rec = {"m_hat": ev["m_hat"], "U": ev["U"], "inv_m": ev["inv_m"], "certified_end": ev["certified"],
           "L_D": sg.loss_on(p, xD, yD), "L_F": sg.loss_on(p, xF, yF), "grad_rel": float(gLf.norm()) / g0n,
           "attaining": key_name(ev["attaining"]), "flags": ev["flags"]}
    if ev["attaining"] is not None:
        z = ev["zeros"].nearest(ev["attaining"])
        rec["attaining_tau"], rec["attaining_resid"] = [z[0].real, z[0].imag], z[2]
    rec["dec_D"], rec["dec_F"] = LD0 - rec["L_D"], LF0 - rec["L_F"]
    rec["F_over_D"] = rec["dec_F"] / rec["dec_D"] if rec["dec_D"] != 0 else None
    rec["D_stands_for_data"] = bool(rec["F_over_D"] is not None and TOL["data_ratio"][0] <= rec["F_over_D"] <= TOL["data_ratio"][1]
                                    and abs(rec["L_D"] - rec["L_F"]) <= TOL["data_gap"] * abs(rec["dec_D"]))
    rec["E2_interior"] = bool(ev["m_hat"] <= 1 - TOL["interior_margin"] and rec["grad_rel"] <= TOL["interior_grad"])
    act = srcR.active_set(ev, TOL["active"])
    rec["active"] = [key_name(k) for k in act]
    if act:
        G = np.stack([flat(srcR.grad_weighted(th, d, SD, ev["zeros"], [(k, 1.0)])).cpu().numpy() for k in act], 1)
        gnp = gLf.cpu().numpy()
        lam = nnls(-G, gnp)
        resid = np.linalg.norm(gnp + G @ lam) / max(np.linalg.norm(gnp), 1e-300)
        nu_ = float(lam.sum())
        dnu = -float(gLf.dot(flat(d)))
        rec["E3"] = {"lambda": lam.tolist(), "resid_rel": float(resid), "nu": nu_, "minus_gradJ_dot_d": dnu,
                     "nu_rel_err": abs(nu_ - dnu) / max(abs(dnu), 1e-300),
                     "barrier_lambda_estimate": None}
        Sres = []
        for k in act:                                            # (S): simple zero; only the conjugate pair at its modulus
            tau, fp, _ = ev["zeros"].nearest(k)
            nn = torch.tensor([k[1]], device=DEV)
            got = None
            for eta in TOL["S_annulus_try"]:
                if float(ev["disc"][k[1], k[2], k[3]]) <= (1 + eta) * abs(tau):
                    break
                cc_in = srcR.circle_count(th, d, SD, nn, torch.tensor([(1 - eta) * abs(tau)], dtype=F64, device=DEV), CFG["M"], maxM=16384)
                cc_out = srcR.circle_count(th, d, SD, nn, torch.tensor([(1 + eta) * abs(tau)], dtype=F64, device=DEV), CFG["M"], maxM=16384)
                if bool(cc_in["ok"][0]) and bool(cc_out["ok"][0]):
                    di = int(srcR.nu_counts(cc_out)[0, k[2], k[3]] - srcR.nu_counts(cc_in)[0, k[2], k[3]])
                    got = {"eta_S": eta, "count_in_annulus": di, "pair_only": di == 2}
                    break
            Sres.append({"key": list(k), "abs_fp": abs(fp), "annulus": got or "not certified within M <= 16384"})
        rec["S_checks"] = Sres
        rec["E3_pass"] = bool(resid <= TOL["E3_resid"] and rec["E3"]["nu_rel_err"] <= TOL["nu"]
                              and all(isinstance(s_["annulus"], dict) and s_["annulus"]["pair_only"] and s_["abs_fp"] > 0 for s_ in Sres))
        rec["gprime"] = [srcR.gprime(th, d, SD, k, ev["zeros"].nearest(k)[0]) for k in act]
    else:
        rec["E3_pass"] = False
        rec["gprime"] = []
    gh = sum(float((gL[k] ** 2).sum()) for k in ("head", "hb")) ** 0.5
    rec["grad_head_hb_rel"] = gh / g0n
    rec["run_off"] = {"head": float(d["head"].norm()), "hb": float(d["hb"].norm()), "all": norm(d)}
    evF = srcR.evaluate(th, d, SF, CFG, certify=False, log=lambda *a: None)
    rec["m_hat_on_F (information)"] = evF["m_hat"]
    rec["root_test (estimate)"] = root_test("end_" + name, th, d, xD)
    if ev["attaining"] is not None:
        rec["darboux"] = srcR.darboux(th, d, SD, ev, CFG, saved_norms=np.load(os.path.join(OUT, "coeffs", "end_%s_K32_norms.npy" % name)).tolist(), log=log)
    rec["gprime_ok"] = bool(rec["gprime"]) and all(not g_["verdict"].startswith("inconclusive") for g_ in rec["gprime"])
    return rec


def solve(name, th, d0, SD, SF, xD, yD, xF, yF, LD0, LF0, g0n, t_global):
    t_start = time.time()
    t_end = min(t_start + T_START, t_global)
    state = {"prev": None, "n_eval": 0, "t_eval": [], "iters": 0, "last_ev": None, "log": []}
    ev0, ok0 = certify_point(th, d0, SD, None, full=False)
    run = {"start_m_hat": ev0["m_hat"], "start_certified": ok0, "stages": [], "reverts": 0, "counts": 1}
    if not ok0:
        run["error"] = "start not certified feasible"
        return run
    state["prev"] = tracked(ev0) if math.isfinite(ev0["U"]) else None
    x = flat(d0)
    x_cert, prev_cert = x.clone(), state["prev"]
    mus = [10.0 ** (-2 - j) for j in range(NMU)]
    for j, mu in enumerate(mus):
        phi = Barrier(th, SD, xD, yD, mu, 10.0 / mu, state)
        f, g = phi(x)
        if not math.isfinite(f):
            run["stages"].append({"mu": mu, "error": "barrier infinite at stage start"})
            break
        hist = ([], [])
        reverts = 0
        while True:
            budget = max(0, min(100, ITERS - state["iters"]))
            x, f, g, why, its = lbfgs(phi, x, f, g, g0n, budget, t_end, state, hist)
            last = (j == len(mus) - 1) or why == "time" or state["iters"] >= ITERS
            evc, okc = certify_point(th, unflat(x, th), SD, state["prev"], full=last)
            run["counts"] += 1
            if okc:
                x_cert, prev_cert = x.clone(), tracked(evc) if math.isfinite(evc["U"]) else None
                state["prev"] = prev_cert
                break
            reverts += 1
            run["reverts"] += 1
            state["log"].append("stage %d: count found an untracked zero or failed; reverted to the last certified point" % j)
            x = x_cert.clone()
            state["prev"] = (prev_cert or []) + tracked(evc) if math.isfinite(evc.get("U", float("inf"))) else prev_cert
            f, g = phi(x)
            hist = ([], [])
            if reverts > 3 or not math.isfinite(f):
                run["stages"].append({"mu": mu, "error": "more than 3 reverts or infinite barrier"})
                break
        run["stages"].append({"mu": mu, "kappa": 10.0 / mu, "stop": why, "iters": its, "Phi": f,
                              "m_kappa": state.get("last_mk"), "seconds": time.time() - t_start})
        log("start %s stage %d mu %.0e: %s after %d iterations, Phi %.10g" % (name, j, mu, why, its, f))
        if why == "time" or state["iters"] >= ITERS:
            break
    d = unflat(x_cert, th)
    evE, okE = certify_point(th, d, SD, prev_cert, full=True)
    run["end_certified"] = okE
    run["n_eval"], run["iters"] = state["n_eval"], state["iters"]
    run["t_eval_mean"] = float(np.mean(state["t_eval"])) if state["t_eval"] else None
    run["log"] = state["log"]
    run["file"] = save_t("end_%s" % name, d)
    run["end"] = end_checks(name, th, d, SD, SF, xD, yD, xF, yF, LD0, LF0, g0n, evE) if okE else {"error": "end point failed its certified count: no name"}
    run["seconds"] = time.time() - t_start
    return run


def names(runs):
    cands = [(nm, r) for nm, r in runs.items() if r.get("end_certified") and "L_D" in r.get("end", {})]
    out = {}
    if not cands:
        return {"note": "no certified end point"}
    nm, r = min(cands, key=lambda c: c[1]["end"]["L_D"])
    e = r["end"]
    kkt = e["E2_interior"] or e["E3_pass"]
    if kkt and e["gprime_ok"] and e["D_stands_for_data"]:
        label = "lowest KKT point found (candidate for d*; %d starts; 1 seed, 1 state)" % len(runs)
    elif kkt and e["gprime_ok"]:
        label = "candidate for d* on D (stand-in)"
    elif kkt and not e["gprime_ok"]:
        label = "lowest found in {m_hat < 1} (stand-in; a subset of R)"
    else:
        label = "lowest found (stand-in)"
    edge = None
    if not e["E2_interior"] and e["active"]:
        a0 = e["active"][0]["kind"]
        if a0 == "LNf":
            ss = e.get("S_checks", [{}])[0]
            simple = ss.get("abs_fp", 0) > 0
            edge = "edge point in R (H1 E3)" if simple else "edge point not in R; limit of R (H1 E3)"
        else:
            edge = "membership undecided (BEST_STEP section 8)"
    out.update({"lowest": nm, "L_D": e["L_D"], "name": label, "edge_label": edge})
    return out


# ------------------------------------------------------------------------------------------------- main
def finish(rc):
    RES["imports_end"] = imported_md5s()
    RES["timing"]["total_s"] = time.time() - T0
    RES["manifest"] = {os.path.join(sub, f_): md5(os.path.join(OUT, sub, f_))
                       for sub in ("tensors", "src", "coeffs") for f_ in sorted(os.listdir(os.path.join(OUT, sub)))}
    json.dump(RES, open(os.path.join(OUT, "results.json"), "w"), indent=1, default=str)
    for f_, h_ in sorted(RES["imports_end"].items()):
        log("import md5 %s  %s" % (h_, f_))
    log("DONE %.0fs (verdict: %s)" % (time.time() - T0, RES.get("verdict")))
    return rc


def main():
    global KEYS
    torch.backends.cuda.matmul.allow_tf32 = False
    RES["settings"] = {"YPHASE": PHASE, "YN": N, "YNF": NF, "YKG": KG, "YM": YM, "YMD": YMD, "YMU": NMU, "YITERS": ITERS,
                       "YTMAX": TMAX, "cfg": CFG, "tolerances": TOL, "derivatives": "Newton: central difference; count "
                       "acceptance: forward difference along the tangent (theory note n2)", "dtype": "float64 / complex128",
                       "torch": torch.__version__, "seeds": {"D": SEED_D, "F": SEED_F}}
    log("A1s1b phase=%s N=%d NF=%d KG=%d YM=%d YMD=%d YMU=%d YITERS=%d YTMAX=%.0f smoke=%s"
        % (PHASE, N, NF, KG, YM, YMD, NMU, ITERS, TMAX, SMOKE))
    RES["imports_start"] = imported_md5s()
    for f_, h_ in sorted(RES["imports_start"].items()):
        log("import md5 %s  %s" % (h_, f_))
    if PHASE == "AB" and not SMOKE:
        sys.exit("a1s1b.py: YPHASE=AB is the smoke test only (YN <= 128)")
    # 1a inputs, pinned
    rj = os.path.join(YIN, "results.json")
    if md5(rj) != os.environ["YRESMD5"]:
        sys.exit("ABORT: 1a results.json md5 %s is not YRESMD5" % md5(rj))
    R1 = json.load(open(rj))
    man1 = R1["manifest"]
    th = load_checked(YIN, "tensors/theta_150.pt", man1)
    KEYS = list(th.keys())
    dS = load_checked(YIN, "tensors/d_soap.pt", man1)
    starts1a = {"lbmin": load_checked(YIN, "tensors/start_lbmin.pt", man1), "pcg2": load_checked(YIN, "tensors/start_pcg2.pt", man1)}
    chk1 = {nm: load_checked(YIN, "tensors/%s.pt" % nm, man1) for nm in ("run_zero_chk1", "run_d_soap_chk1", "run_lbmin_chk1")}
    for rec in R1["records"]:
        f_ = os.path.join("coeffs", rec["norms_file"])
        if man1.get(f_) != md5(os.path.join(YIN, f_)):
            sys.exit("ABORT: 1a %s does not match its manifest" % f_)
    # data, as in 1a
    gD, gF = torch.Generator(device=DEV).manual_seed(SEED_D), torch.Generator(device=DEV).manual_seed(SEED_F)
    xD, yD = ys.draw(N, gD)
    xF, yF = ys.draw(NF, gF)
    SD, SF = srcR.Set("D", xD, th), srcR.Set("F", xF, th)
    LD0, LF0 = sg.loss_on(th, xD, yD), sg.loss_on(th, xF, yF)
    g0n = float(flat(sg.big_grad(th, xD, yD)).norm())
    RES["theta"] = {"L_D": LD0, "L_F": LF0, "grad_norm_D": g0n}
    log("theta: L_D %.6f L_F %.6f |grad L_D| %.4e" % (LD0, LF0, g0n))
    rc = 0
    if PHASE in ("A", "AB"):
        t = time.time()
        rc = phase_A(th, dS, starts1a, chk1, SD, SF, xD, yD, xF, yF, LD0, LF0, R1["records"])
        RES["timing"]["phase_A_s"] = time.time() - t
        if rc:
            return rc
    if PHASE in ("B", "AB"):
        t = time.time()
        if PHASE == "B":
            if not YINA:
                sys.exit("ABORT: YINA must be set for Phase B")
            RA = json.load(open(os.path.join(YINA, "results.json")))
            if RA.get("verdict") != "EXACT CHECKS PASSED":
                sys.exit("ABORT: Phase A verdict is %r" % RA.get("verdict"))
            manA = RA["manifest"]
            starts = {"zero": {k: torch.zeros_like(v) for k, v in th.items()}, "d_soap": dS,
                      "lbmin": load_checked(YINA, "tensors/start_lbmin_rescaled.pt", manA),
                      "pcg2": load_checked(YINA, "tensors/start_pcg2_rescaled.pt", manA)}
            if "start5" in RA.get("rescaled", {}):
                starts["start5"] = load_checked(YINA, "tensors/start5.pt", manA)
            RES["phase_A_input"] = {"dir": YINA, "results_md5": md5(os.path.join(YINA, "results.json"))}
        else:
            starts = {"zero": {k: torch.zeros_like(v) for k, v in th.items()}, "d_soap": dS}
        t_global = T0 + TMAX
        for nm, d0 in starts.items():
            RES["runs"][nm] = solve(nm, th, d0, SD, SF, xD, yD, xF, yF, LD0, LF0, g0n, t_global)
            if time.time() > t_global:
                RES["flags"].append("Phase B wall-clock cap reached after start %s" % nm)
                break
        RES["names"] = names(RES["runs"])
        RES["timing"]["phase_B_s"] = time.time() - t
        if PHASE == "B":
            RES["verdict"] = "PHASE B DONE"
    if PHASE == "AB":
        projection()
    return finish(rc)


def projection():
    """contract section 9: smoke times scaled to N = 1024 (rows scale linearly) and to the full circle sizes"""
    fN = 1024.0 / N
    fM = int(E("YMFULL", "512")) / float(YM)
    pA = RES["points"].get("d_soap_D", {}).get("seconds", float("nan"))
    tA = pA * fN * fM * (6 + 2)                       # 6 points on D, 1 on F (twice the rows)
    tev = [r.get("t_eval_mean") for r in RES["runs"].values() if r.get("t_eval_mean")]
    te = float(np.mean(tev)) if tev else float("nan")
    tB = 4 * (280 * 1.3 * te * fN) + 4 * 8 * (pA * fN * fM / 3.0)
    RES["projection"] = {"phaseA_s": tA, "phaseB_s": tB, "basis": "smoke d_soap point x %.1f (rows) x %.2f (circle size) x 8; "
                         "Phase B: 4 starts x 280 x 1.3 evaluations at the smoke evaluation time x %.1f, plus 32 counts" % (fN, fM, fN)}
    log("PROJECTION phaseA_s=%.0f phaseB_s=%.0f" % (tA, tB))


if __name__ == "__main__":
    sys.exit(main())
