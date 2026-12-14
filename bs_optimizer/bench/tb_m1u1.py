#!/usr/bin/env python
"""tb_m1u1.py -- Tb.m1.u1 (contract bs_optimizer/theory/inbox/Tb.m1.u1.md md5 6345020dc0b1449579a67a897125df6c): the aux group at
MSE seed 5 state 500.  Its information gh (the step's averaged gradient m_hat, the exact x = D-set gradient, the step's batch g_B,
three weighted averages m_f of fresh batches at theta_500) under two operators: diag, z = -Pt gh with Pt the step's own diagonal
held fixed; block, z = CG iterate of (G_D)_aa z = -Pi gh [truncation: CG 250].  K(z) = dec_F(z at its line optimum) /
dec_F(r_a at its line optimum) (tb_split.line_dir, imported).  MEASURE-ONLY.  No training step.  Muon is a reference point.
Projector, mask and dot: tb_m1.py, imported unchanged.

Gates before any reading (a gate not met: column-0 INVESTIGATE line, exit 8): 1 state params = Tb's theta_500.pt bitwise;
2 -Pt m_hat = aux part of Tb.m1's d_lin.pt to 1e-8; 3 lines of r_a, u_a, v_a, d_a reproduce Tb.m1's K00, K10, K01 to 1e-3
(relative; not gated in a smoke); 4 the weighted mean returns a constant input to 1e-12; 5 every new block iterate descends for
its own right-hand side.
Env: YOUT (new dir) YDEV YLOSS=mse YSEED=5.  Smoke only: YTBM1U1_SMOKE=1 (needs GATE unset, YN <= 64), YTBM1U1_NB (fresh
batches per draw, 48), YN YNA YNF YCGIT YSNAPS YNBOOT.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, HERE)

CONTRACT = "theory/inbox/Tb.m1.u1.md 6345020dc0b1449579a67a897125df6c"
STATE = 500
SEEDS = (31131, 31132, 31133)                    # contract: fresh draws
NB_FRESH, BATCH, BETA1 = 48, 32, 0.8             # contract: batches per draw, sequences per batch, bso.AUX_BETAS[0]
TOL2, TOL3, TOL4 = 1e-8, 1e-3, 1e-12             # contract gates 2, 3, 4
TBM1_RES_MD5 = "b9f7722066e77194a5b74566f17e74e0"
TBM1_PINS = {"g_B": "a59d36d8137b912d40c3e7bd9134bd98", "u_a": "840c890bd9d43a03082a53f179be8627",
             "v_a": "138ee6b6ce165ba4a58c26c9da1e1f5f", "d_lin": "efc173984151e6f469f912c00a34a133"}

SMOKE = os.environ.get("YTBM1U1_SMOKE", "") == "1"
if SMOKE and (os.environ.get("GATE") or int(os.environ.get("YN", "1024")) > 64):
    sys.exit("tb_m1u1.py: smoke switches need GATE unset and YN <= 64")
if "YTBM1U1_NB" in os.environ and not SMOKE:
    sys.exit("tb_m1u1.py: YTBM1U1_NB needs YTBM1U1_SMOKE=1")
NB = int(os.environ.get("YTBM1U1_NB", str(NB_FRESH)))
for _v in ("YTB_STATE", "YTBM1_SMOKE", "YTBM1_FORCE"):
    if _v in os.environ:
        sys.exit("tb_m1u1.py: %s must be unset" % _v)
os.environ["YTB_STATE"] = str(STATE)             # tb_m1 reads it at import

import torch  # noqa: E402
import tb_m1 as M  # noqa: E402  (checks YOUT YDEV YLOSS, imports tb_split and a1s1b_red)

TB, A = M.TB, M.A
ys, DEV, F64, log = TB.ys, TB.DEV, TB.F64, TB.log
bso, sg = TB.sg.bso, TB.sg
mask, dot, rel = M.mask, M.dot, M.rel
RES = A.RES
TBM1DIR = os.path.join(M.SCR, "hn_logs/bso_Tbm1/mse_r1/s%d" % STATE)


class GateStop(Exception):
    pass


def stop(n, msg):
    print("INVESTIGATE: Tb.m1.u1 gate %s not met: %s" % (n, msg), flush=True)
    RES["gates"][str(n)] = {"met": False, "note": msg}
    raise GateStop(n)


def gate(n, ok, msg, gated=True):
    RES["gates"][str(n)] = {"met": bool(ok), "gated": gated, "note": msg}
    if not gated:
        log("GATE %s printed, not gated in a smoke: %s (%s)" % (n, msg, "within" if ok else "outside"))
    elif ok:
        log("GATE %s OK: %s" % (n, msg))
    else:
        stop(n, msg)


def wmean(items, w):
    """sum_j w_j items[j], w renormalised to sum 1"""
    s = sum(w)
    return {k: sum((wj / s) * it[k] for wj, it in zip(w, items)) for k in items[0]}


def cosine(a, b):
    return dot(a, b) / max(A.norm(a) * A.norm(b), 1e-300)


def interval(num, den):
    """ratio mean(num)/mean(den) with its 90% paired bootstrap interval on F (tb_split's resampled rows)"""
    ix = TB.boot_idx(den.numel())
    r = num[ix].mean(1) / den[ix].mean(1)
    return {"value": float(num.mean() / den.mean()), "boot_q05_q95": [float(r.quantile(0.05)), float(r.quantile(0.95))]}


def body():
    torch.backends.cuda.matmul.allow_tf32 = False
    RES.update({"mode": "tb_m1u1", "contract": CONTRACT, "smoke": SMOKE, "gates": {}, "dirs": {}, "corners": {}, "rows": {},
                "labels": "1 seed (5), MSE, state %d, aux group only, preliminary; block-restricted order-1 stand-ins, never d*; "
                          "rho_hat_32 a root-test estimate of R [truncation: K = 32]" % STATE})
    if SMOKE:
        RES["status"] = "SMOKE: not usable"
        log("SMOKE: not usable")
    RES["imports_start"] = A.imported_md5s()
    for f_, h_ in sorted(RES["imports_start"].items()):
        log("import md5 %s  %s" % (h_, f_))
    pin = M.PINS[STATE]
    if TB.md5(os.path.join(os.environ["YIN"], "results.json")) != M.REPLAY_MD5:
        sys.exit("ABORT: Tb replay results.json md5")
    rp = json.load(open(os.path.join(os.environ["YIN"], "results.json")))

    def loader(sdir, res_md5, pins):
        if TB.md5(os.path.join(sdir, "results.json")) != res_md5:
            sys.exit("ABORT: %s/results.json md5" % sdir)
        res = json.load(open(os.path.join(sdir, "results.json")))

        def ten(name):
            rel_ = "tensors/%s.pt" % name
            f = os.path.join(sdir, rel_)
            h = TB.md5(f)
            if h != res["manifest"][rel_] or h != pins.get(name, h):
                sys.exit("ABORT: %s md5 %s" % (f, h))
            t = torch.load(f)
            if set(t) != set(A.KEYS):
                sys.exit("ABORT: %s does not hold theta's tensors" % f)
            return {k: t[k].to(DEV).to(F64) for k in A.KEYS}    # theta's key order (Gv's jvp needs it)
        return res, ten

    _, tbten = loader(os.path.join(M.TBDIR, "s%d" % STATE), pin["results"], pin)
    m1r, m1ten = loader(TBM1DIR, TBM1_RES_MD5, TBM1_PINS)

    # ---------------- gate 1: the state file holds Tb's theta_500
    sf = os.path.join(M.STDIR, "state_%05d.pt" % STATE)
    if TB.md5(sf) != pin["state"]:
        sys.exit("ABORT: %s md5" % sf)
    st = torch.load(sf, map_location="cpu", weights_only=False)
    if (st["k"], st["K"], st["loss"], st["seed"]) != (STATE, M.K_RUN, "mse", 5):
        sys.exit("ABORT: state file is k=%s K=%s loss=%s seed=%s" % (st["k"], st["K"], st["loss"], st["seed"]))
    tf = os.path.join(os.environ["YIN"], "tensors", "theta_%d.pt" % STATE)
    if TB.md5(tf) != rp["manifest"]["tensors/theta_%d.pt" % STATE]:
        sys.exit("ABORT: %s md5" % tf)
    th32 = torch.load(tf, map_location="cpu")
    gate(1, set(th32) == set(st["params"]) and all(torch.equal(st["params"][k], th32[k]) for k in th32),
         "state file params equal Tb's theta_%d.pt bitwise" % STATE)
    th = A.load_checked("tensors/theta_%d.pt" % STATE, rp["manifest"])
    A.KEYS = list(th.keys())
    mk, ak = bso.muon_split(th)
    if [mk, ak] != [rp["names"]["muon_group"], rp["names"]["aux_group"]]:
        sys.exit("ABORT: group mask differs from Tb's")
    G = set(ak)
    lra = st["arm"]["lr_aux"] * (1 - STATE / M.K_RUN)     # bso.muon_set_lr at call k+1
    if lra != rp["captured"][str(STATE)]["lr_aux_call"]:
        sys.exit("ABORT: call %d aux rate %r is not Tb's" % (STATE + 1, lra))

    # ---------------- gate 2: the step's operator and information, rebuilt
    g_B = mask(m1ten("g_B"), G)
    zero = {n: torch.zeros_like(th[n]) for n in A.KEYS}
    pt, mh = {}, dict(zero)
    for n in ak:
        t = st["adam_step"][n] + 1
        if t != STATE + 1:
            sys.exit("ABORT: %s adam step %d, not %d" % (n, t, STATE + 1))
        m = BETA1 * st["exp_avg"][n].to(DEV).to(F64) + 0.2 * g_B[n]
        v = 0.95 * st["exp_avg_sq"][n].to(DEV).to(F64) + 0.05 * g_B[n] ** 2
        pt[n] = lra / ((v / (1 - 0.95 ** t)).sqrt() + bso.AUX_EPS)
        mh[n] = m / (1 - BETA1 ** t)
    if (bso.AUX_BETAS, bso.AUX_EPS) != ((0.8, 0.95), 1e-10):
        sys.exit("ABORT: bso.AUX_BETAS / AUX_EPS changed")

    def diag(gh):                                         # z = -Pt gh on the aux group
        return {n: -pt[n] * gh[n] if n in G else zero[n] for n in A.KEYS}

    d_lin = mask(m1ten("d_lin"), G)
    g2 = rel(diag(mh), d_lin)
    gate(2, g2 <= TOL2, "-Pt m_hat against the aux part of Tb.m1's d_lin.pt: relative %.3g (<= %g)" % (g2, TOL2))

    # ---------------- sets (Tb's seeds, TF32 off), x = Tb's saved g_D, gate 4
    dr = {}
    for nm_, sd_, n_ in (("D", TB.SEED_D, A.N), ("F", TB.SEED_F, A.NF), ("A", TB.SEED_A, TB.NA)):
        dr[nm_] = ys.draw(n_, torch.Generator(device=DEV).manual_seed(sd_))
    (xD, yD), (xF, yF), (xA, yA) = dr["D"], dr["F"], dr["A"]
    TB.XD = xD
    LF = TB.seq_losses(th, xF, yF)
    x = mask(tbten("g_D"), G)
    w = [BETA1 ** j for j in range(NB)]
    g4 = rel(wmean([x] * NB, w), x)
    gate(4, g4 <= TOL4, "weighted mean of %d copies of x against x: relative %.3g (<= %g)" % (NB, g4, TOL4))

    # ---------------- fresh batches at theta_500
    mf, total = {}, dict(zero)
    for i, sd_ in enumerate(SEEDS, 1):
        gen = torch.Generator(device=DEV).manual_seed(sd_)
        gs = []
        for _ in range(NB):
            xb, yb = ys.draw(BATCH, gen)
            gs.append(mask(A.grad_on(th, xb, yb), G))
        mf[i] = wmean(gs, w)
        total = A.add(total, wmean(gs, [1.0] * NB), 1.0 / len(SEEDS))
        A.save_t("m_f%d" % i, mf[i])
    check = {"mean_of_%d_fresh" % (NB * len(SEEDS)): cosine(total, x)}
    for i in mf:
        check["m_f%d" % i] = cosine(mf[i], x)
    check.update({"m_hat": cosine(mh, x), "g_B": cosine(g_B, x)})
    RES["draw_check_cos_x"] = check
    log("DRAWCHECK Euclidean cos with x: %s (%d batches of %d per draw, seeds %s)"
        % (" ".join("%s %.4f" % kv for kv in check.items()), NB, BATCH, SEEDS))

    # ---------------- gate 3: Tb.m1's saved rays
    lfl = {}

    def line(key, u):
        RES["dirs"][key], lfl[key] = TB.line_dir(key, u, th, xD, xA, yA, xF, yF, LF)
        A.dump()

    r_a, u_a, v_a = tbten("r_a"), m1ten("u_a"), m1ten("v_a")
    d_a = mask(tbten("d"), G)
    log("PAIR -Pt x (x = Tb's g_D.pt) against Tb.m1's u_a.pt: relative %.3g" % rel(diag(x), u_a))
    for key, u in (("r_a", r_a), ("d_a", d_a), ("u_a", u_a), ("v_a", v_a)):
        line(key, u)
    g3 = {}
    for nm_, key in (("K00", "d_a"), ("K10", "u_a"), ("K01", "v_a")):
        saved = m1r["groups"]["a"]["kept"][nm_]["ratio"]
        if lfl[key] is None or lfl["r_a"] is None:
            g3[nm_] = None
            continue
        new = float((LF - lfl[key]).mean() / (LF - lfl["r_a"]).mean())
        g3[nm_] = abs(new - saved) / abs(saved)
    gate(3, all(v is not None and v <= TOL3 for v in g3.values()),
         "K of the reproduced lines against Tb.m1's, relative: %s (<= %g)"
         % (" ".join("%s %s" % (k, "not run" if v is None else "%.2g" % v) for k, v in g3.items()), TOL3), gated=not SMOKE)

    # ---------------- block solves and gate 5
    proj = M.make_project(th, G)

    def Gaa(u):
        return mask(TB.Gfull(th, xD, mask(u, G)), G)

    inputs = {"m_hat": mh, "x": x, "g_B": g_B}
    inputs.update({"f%d" % i: mf[i] for i in mf})
    pg = {k: proj(v) for k, v in inputs.items()}
    RES["projection_removed"] = {k: rel(pg[k], inputs[k]) for k in inputs}
    log("PI removed share: %s (%d rounds)" % (" ".join("%s %.3g" % kv for kv in RES["projection_removed"].items()), M.ROUNDS))
    block = {"m_hat": v_a, "x": r_a}
    RES["solves"] = {}
    for k in ["g_B"] + ["f%d" % i for i in mf]:
        with TB.restricted(G):
            snaps = sg.cg(th, xD, pg[k], iters=TB.CGIT, snaps=TB.SNAPS)     # G z = -Pi gh
        last = max(snaps)
        block[k] = snaps[last][0]
        RES["solves"][k] = {"iterations": last, "residual_cg": {str(i): v[1] for i, v in sorted(snaps.items())},
                            "residual_true": rel(Gaa(block[k]), A.scale(pg[k], -1.0)),
                            "descent_value": dot(pg[k], block[k]) + 0.5 * dot(block[k], Gaa(block[k]))}
        A.save_t("v_%s" % k, block[k])
        s_ = RES["solves"][k]
        log("SOLVE block %s: it %d residual %.3g (true %.3g); (Pi gh).z + z.Gz/2 = %.4e"
            % (k, last, s_["residual_cg"][str(last)], s_["residual_true"], s_["descent_value"]))
    for k, key in (("m_hat", "v_a"), ("x", "r_a")):       # Tb.m1's / Tb's iterates: residual on this D, record only
        RES["solves"][k] = {"residual_true": rel(Gaa(block[k]), A.scale(pg[k], -1.0)), "saved": key}
        log("SOLVE block %s: saved %s, true residual on this D %.3g" % (k, key, RES["solves"][k]["residual_true"]))
    gate(5, all(RES["solves"][k]["descent_value"] < 0 for k in RES["solves"] if "descent_value" in RES["solves"][k]),
         "each block iterate descends for its own right-hand side")

    # ---------------- lines of the new corners
    keys = {"diag": {"K00": "d_a", "K10": "u_a", "KgB": "z_gB"}, "block": {"K01": "v_a", "K11": "r_a", "KgB": "v_gB"}}
    vecs = {"d_a": d_a, "u_a": u_a, "v_a": v_a, "r_a": r_a, "z_gB": diag(g_B), "v_gB": block["g_B"]}
    for i in mf:
        keys["diag"]["Kf%d" % i], keys["block"]["Kf%d" % i] = "z_f%d" % i, "v_f%d" % i
        vecs["z_f%d" % i], vecs["v_f%d" % i] = diag(mf[i]), block["f%d" % i]
    for key in vecs:
        if key not in lfl:
            if key.startswith("z_"):
                A.save_t(key, vecs[key])
            line(key, vecs[key])

    # ---------------- corners
    def good(key):
        return lfl.get(key) is not None and RES["dirs"][key].get("cap_set") is False and RES["dirs"][key].get("in_S") is True

    dec = {key: LF - lfl[key] for key in vecs if lfl.get(key) is not None}
    Gr = Gaa(r_a)
    rGr = dot(r_a, Gr)
    for op in ("diag", "block"):
        C = {}
        for nm_, key in keys[op].items():
            z = vecs[key]
            Gz = Gaa(z)
            zz = dot(z, Gz)
            c2 = dot(z, Gr) ** 2 / (zz * rGr) if zz > 0 and rGr > 0 else None
            rec = {"dir": key, "readable": good(key) and good("r_a"), "cos2_to_r": c2,
                   "sign": 1 if dot(z, Gr) > 0 else -1}
            if key in dec and "r_a" in dec:
                rec["K"] = interval(dec[key], dec["r_a"])
            if op == "block":
                rec["R_err"] = 1.0 / c2 - 1.0 if c2 else None
                src = {"K01": "m_hat", "K11": "x", "KgB": "g_B"}.get(nm_, "f" + nm_[-1])
                rec["residual_true"] = RES["solves"][src]["residual_true"]
            C[nm_] = rec
        RES["corners"][op] = C
    bad = TB.check_finite({k: RES[k] for k in ("dirs", "solves", "corners", "draw_check_cos_x")})
    if bad:
        stop("finite", "non-finite values at %s" % bad[:5])
    for op, C in RES["corners"].items():
        for nm_, c in C.items():
            k_ = c.get("K")
            log("CORNER %s %s: K %s; cos2_G to r_a %.4f (sign %+d)%s%s" % (op, nm_,
                "not run" if k_ is None else "%.4f [%.4f, %.4f]" % (k_["value"], *k_["boot_q05_q95"]), c["cos2_to_r"], c["sign"],
                "" if op == "diag" else "; R %.4g; CG residual %.3g [truncation: order 1, CG]" % (c["R_err"], c["residual_true"]),
                "" if c["readable"] else " (cap-set or not run: not read)"))

    # ---------------- the reading rule
    draws = ["Kf%d" % i for i in mf]
    for op, lo_nm, hi_nm, key_lo, key_hi in (("diag", "K00", "K10", "d_a", "u_a"), ("block", "K01", "K11", "v_a", "r_a")):
        C = RES["corners"][op]
        row, T, NL = "undetermined", {}, {}
        unread = [n for n in [lo_nm, hi_nm] + draws if not C[n]["readable"]]
        if unread:
            log("NOTE %s: unreadable corners %s" % (op, " ".join(unread)))
        if not any(n in unread for n in (lo_nm, hi_nm)):
            S = C[hi_nm]["K"]["value"] - C[lo_nm]["K"]["value"]
            for n in draws:
                if n in unread:
                    continue
                key = keys[op][n]
                T[n] = interval(dec[key] - 0.5 * (dec[key_lo] + dec[key_hi]), dec["r_a"])
                NL[n] = {"N": C[hi_nm]["K"]["value"] - C[n]["K"]["value"], "L": C[n]["K"]["value"] - C[lo_nm]["K"]["value"]}
                log("NL %s %s: T = Kf - midpoint %.4f [%.4f, %.4f]; N %.4f L %.4f (S = %s - %s = %.4f)"
                    % (op, n, T[n]["value"], *T[n]["boot_q05_q95"], NL[n]["N"], NL[n]["L"], hi_nm, lo_nm, S))
            if len(T) == len(draws):
                if all(t["boot_q05_q95"][1] < 0 for t in T.values()):
                    row = "noise"
                elif all(t["boot_q05_q95"][0] > 0 for t in T.values()):
                    row = "memory"
        kbar = None
        if C[hi_nm]["readable"] and all(C[n]["readable"] for n in draws):
            kbar = sum(C[n]["K"]["value"] for n in draws) / len(draws)
            log("NL %s mean over draws: Kf_bar %.4f" % (op, kbar))
        RES["rows"][op] = {"row": row, "T": T, "NL": NL, "Kf_bar": kbar, "unreadable": unread,
                           "decides": "the design's first piece" if op == "diag" else "reported beside, decides nothing"}
        print("ROW a %s %s | state %d%s" % (op, row, STATE, " | SMOKE: not usable" if SMOKE else ""), flush=True)
    # keys read by node/predict_score.py
    if not SMOKE:
        for op in ("diag", "block"):
            kbar = RES["rows"][op]["Kf_bar"]
            if kbar is None:
                print("PRED-UNREADABLE mean fresh corner, %s operator" % op, flush=True)
            else:
                print("PRED Kf_%s_a_500 = %.6f" % (op, kbar), flush=True)
        c = RES["corners"]["diag"]["KgB"]
        if c["readable"]:
            print("PRED KgB_diag_a_500 = %.6f" % c["K"]["value"], flush=True)
        else:
            print("PRED-UNREADABLE step batch corner, diag operator", flush=True)
    RES["ops"] = dict(TB.OPS)


def main():
    import signal
    signal.signal(signal.SIGTERM, A.on_term)
    os.makedirs(os.path.join(A.OUT, "tensors"), exist_ok=True)
    rc = 0
    try:
        body()
        RES["complete"] = True
    except GateStop:
        rc = 8
    finally:
        RES["imports_end"] = A.imported_md5s()
        if RES["imports_end"] != RES.get("imports_start"):
            RES.setdefault("flags", []).append("IMPORTS CHANGED during the run")
        A.dump()
        log("DONE complete=%s flags=%s%s" % (RES.get("complete"), RES.get("flags") or "none", " SMOKE: not usable" if SMOKE else ""))
    if rc == 0 and "IMPORTS CHANGED during the run" in RES["flags"]:
        rc = 7
    if rc == 0:
        print("TBM1U1 STATE DONE %d" % STATE, flush=True)
    return rc


if __name__ == "__main__":
    sys.exit(main())
