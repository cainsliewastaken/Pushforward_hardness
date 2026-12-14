#!/usr/bin/env python
"""tb_u2_ritz.py -- Tb.u2 (contract theory/inbox/Tb.u2.md, md5 5167eedba1f5c472b1bfee54f79e819d): why Tb's block-restricted
order-1 rays converge on MSE and not on CE.  MEASURE-ONLY.  Everything is Phi_1 (order 1, R dropped, kernel at theta) at one
saved state (150) per loss: a stand-in.  Nothing here is a statement about the best step, R or training.

solve  env YLOSS YN YCGIT YIN YRESMD5 YOUT YDEV.  theta_150 from the Tb smoke replay (manifest md5 checked), D = ys.draw(YN, seed
       31001) with TF32 off, float64, groups by bso.muon_split.  For x in {mu, a}: the recursion of stepgap.cg (stepgap.py:94-124,
       no preconditioner) on (G_D)_xx u = -g_{D,x} with tb_split.py's block mask (input and output masked), saving alpha_j, beta_j,
       |r_j| and Delta_k = 1/2 sum_{j<=k} alpha_j |r_{j-1}|^2.  Arm H: stepgap.Gv (stepgap.py:73).  Arm Hc (CE only, a diagnostic
       operator, never a step): the same product with H = diag(p) - p p^T replaced by the centring matrix I - 11^T/V.
       Ritz values: T_k = B^T B with B upper bidiagonal, B[j,j] = 1/sqrt(alpha_j), B[j,j+1] = sqrt(beta_j/alpha_j) (that product
       has diagonal 1/alpha_j + beta_{j-1}/alpha_{j-1} and off-diagonal sqrt(beta_j)/alpha_j).  theta = sigma(B)^2, weights =
       squared first components of the right singular vectors; Delta_k (quadrature) = 1/2 |g|^2 sum w_j / theta_j.
       [truncation: Krylov degree k; without reorthogonalisation a quadrature approximation]
       Check (i): quadrature Delta_k = alpha-sum Delta_k to 1e-6 relative, at every saved k.
       Check (ii), N = 64: arm H's Delta_64, Delta_250 = the Tb smoke's dec1 (YSMOKE_RES, md5 YSMOKE_MD5) to 1e-3 relative.
read   tb_u2_ritz.py read <dir with ce64 mse64 ce1024 mse1024> : the checks, then q, h, chg, over_loss, B and C1, C2, C3.
Exit: 0; 8 a check failed or a non-finite value (INVESTIGATE: code or arithmetic fault, nothing is read).
YTBU2_SMOKE=1 (CPU code smoke only): YN and YCGIT small, check (ii) skipped, outputs marked "SMOKE: not usable".
"""
import hashlib
import json
import math
import os
import sys
import time

import numpy as np

CONTRACT = "theory/inbox/Tb.u2.md 5167eedba1f5c472b1bfee54f79e819d"
LABEL = "1 seed, one state per loss (150), preliminary; block-restricted order-1 stand-ins"
STATE, SEED_D = 150, 31001
SNAPS = (32, 64, 128, 250, 500, 1000)
TOL_QUAD, TOL_SMOKE, TOL_CONV = 1e-6, 1e-3, 0.2
XS = ("mu", "a")


def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def dump(res, out):
    with open(os.path.join(out, "results.json.tmp"), "w") as f:
        json.dump(res, f, indent=1)
    os.replace(os.path.join(out, "results.json.tmp"), os.path.join(out, "results.json"))


def quadrature(alpha, beta, g2, k):
    """Ritz values, weights and the decrease of T_k (module docstring)"""
    a, b = np.array(alpha[:k]), np.array(beta[:k - 1])
    Bm = np.diag(1.0 / np.sqrt(a))
    if k > 1:
        Bm[np.arange(k - 1), np.arange(1, k)] = np.sqrt(b / a[:k - 1])
    _, sig, vt = np.linalg.svd(Bm)                              # sig descending
    theta, w = sig ** 2, vt[:, 0] ** 2
    c = 0.5 * g2 * w / theta                                    # contribution of each Ritz value to Delta_k
    cum = np.cumsum(c)                                          # from theta_max downward
    total = float(cum[-1])
    j = min(int(np.searchsorted(cum, 0.5 * total)), k - 1)
    return {"delta_quad": total, "theta_max": float(theta[0]), "theta_min": float(theta[-1]), "theta50": float(theta[j]),
            "rho50": float(theta[j] / theta[0])}


# ================================================================================================================ solve
def solve():
    for v in ("YLOSS", "YN", "YCGIT", "YIN", "YRESMD5", "YOUT", "YDEV"):
        if v not in os.environ:
            sys.exit("tb_u2_ritz.py: %s must be set" % v)
    here = os.path.dirname(os.path.realpath(__file__))
    sys.path.insert(0, here)
    sys.path.insert(1, os.environ.get("YBENCH", here))           # staged copy: the bench modules
    import torch
    from torch.func import jvp, vjp
    import yardstick_seq as ys
    import stepgap as sg
    import bso

    if os.environ["YDEV"] != ys.DEV:
        sys.exit("tb_u2_ritz.py: YDEV=%s but the device picked is %s" % (os.environ["YDEV"], ys.DEV))
    torch.backends.cuda.matmul.allow_tf32 = False               # as tb_split.py (analysis and draws TF32 off)
    smoke = os.environ.get("YTBU2_SMOKE") == "1"
    T0 = time.time()
    log = lambda s: print("[%7.1fs] %s" % (time.time() - T0, s), flush=True)  # noqa: E731
    N, CGIT, out, yin = int(os.environ["YN"]), int(os.environ["YCGIT"]), os.environ["YOUT"], os.environ["YIN"]
    os.makedirs(out, exist_ok=True)
    if os.path.exists(os.path.join(out, "results.json")):
        sys.exit("tb_u2_ritz.py: %s/results.json exists (never overwritten)" % out)

    rj = os.path.join(yin, "results.json")
    if md5(rj) != os.environ["YRESMD5"]:
        sys.exit("ABORT: %s md5 is not YRESMD5" % rj)
    rp = json.load(open(rj))
    if rp.get("mode") != "replay" or not (rp.get("complete") and rp.get("usable")):
        sys.exit("ABORT: %s is not a complete, usable tb_split.py replay" % rj)
    if (rp["settings"]["loss"], rp["settings"]["seed"]) != (ys.LOSS, ys.SEED):
        sys.exit("ABORT: replay is loss=%s seed=%s, this process loss=%s seed=%s"
                 % (rp["settings"]["loss"], rp["settings"]["seed"], ys.LOSS, ys.SEED))
    rel = "tensors/theta_%d.pt" % STATE
    if md5(os.path.join(yin, rel)) != rp["manifest"][rel]:
        sys.exit("ABORT: %s md5 differs from the replay manifest" % rel)
    th = {k: v.to(ys.DEV).to(torch.float64) for k, v in torch.load(os.path.join(yin, rel), map_location="cpu").items()}
    mk, ak = bso.muon_split(th)
    if [mk, ak] != [rp["names"]["muon_group"], rp["names"]["aux_group"]] or set(mk) | set(ak) != set(th):
        sys.exit("ABORT: group mask differs from the replay's optimizer groups")
    G = {"mu": set(mk), "a": set(ak)}

    smoke_res = None
    if N == 64 and not smoke:
        sp = os.environ["YSMOKE_RES"]
        if md5(sp) != os.environ["YSMOKE_MD5"]:
            sys.exit("ABORT: %s md5 is not YSMOKE_MD5" % sp)
        smoke_res = json.load(open(sp))
        st = smoke_res["settings"]
        if (st["loss"], st["state"], st["YN"]) != (ys.LOSS, STATE, N):
            sys.exit("ABORT: %s is not the smoke of this loss, state and N" % sp)

    xD, yD = ys.draw(N, torch.Generator(device=ys.DEV).manual_seed(SEED_D))
    LD = sg.loss_on(th, xD, yD)
    gD = sg.big_grad(th, xD, yD)

    B = None
    if ys.LOSS == "ce":                                         # B = 1/2 mean over positions of (1/p_y - 1)
        tot = 0.0
        with torch.no_grad():
            for i in range(0, N, 128):
                lp = torch.log_softmax(ys.fwd(th, xD[i:i + 128]).double(), -1)
                tot += float(torch.expm1(-lp.gather(-1, yD[i:i + 128].unsqueeze(-1))).sum())
        B = 0.5 * tot / (N * ys.T)

    def Gv_centred(p, x, v):
        """stepgap.Gv (stepgap.py:73-87) with H replaced by the centring matrix over the outputs"""
        acc, M = None, x.shape[0] * ys.T
        for xc, _ in sg.chunks(x, x):
            f = lambda q: ys.fwd(q, xc)
            _, dz = jvp(f, (p,), (v,))
            hz = dz - dz.mean(-1, keepdim=True)
            _, pull = vjp(f, p)
            g = pull(hz)[0]
            acc = g if acc is None else {k: acc[k] + g[k] for k in g}
        return {k: v_ / M for k, v_ in acc.items()}

    mask = lambda t, names: {k: (v if k in names else torch.zeros_like(v)) for k, v in t.items()}
    dot = sg.dot
    res = {"contract": CONTRACT, "labels": LABEL, "smoke": smoke, "complete": False, "flags": [], "checks_failed": [],
           "settings": {"loss": ys.LOSS, "state": STATE, "seed": ys.SEED, "N": N, "CGIT": CGIT, "seed_D": SEED_D, "replay_dir": yin,
                        "replay_md5": os.environ["YRESMD5"], "device": ys.DEV, "torch": torch.__version__},
           "md5": {"tb_u2_ritz": md5(os.path.realpath(__file__)), "stepgap": md5(sg.__file__), "bso": md5(bso.__file__),
                   "yardstick_seq": md5(ys.__file__)},
           "loss_D": LD, "B": B, "groups": {"mu": mk, "a": ak}, "solves": {}}
    dump(res, out)
    log("TBU2 solve loss %s N %d CGIT %d loss_D %.6g B %s device %s%s"
        % (ys.LOSS, N, CGIT, LD, "%.6g" % B if B is not None else "(MSE: the bound is loss_D)", ys.DEV,
           " SMOKE: not usable" if smoke else ""))
    nonfinite = False
    arms = [("H", sg.Gv)] + ([("Hc", Gv_centred)] if ys.LOSS == "ce" else [])
    for arm, op in arms:
        for x in XS:
            names = G[x]
            A = lambda v: mask(op(th, xD, mask(v, names)), names)  # noqa: E731
            gx = mask(gD, names)
            t = time.time()
            # ---- the recursion of stepgap.cg (stepgap.py:97-123) with M = identity
            d = {k: torch.zeros_like(v) for k, v in gx.items()}
            r = {k: -v for k, v in gx.items()}
            q = {k: v.clone() for k, v in r.items()}
            rz = r0 = dot(r, r)
            alpha, beta, rnorm, delta, snaps = [], [], [math.sqrt(r0)], [], {}
            total, stop = 0.0, None
            for it in range(1, CGIT + 1):
                Gq = A(q)
                qGq = dot(q, Gq)
                if not math.isfinite(qGq):
                    stop, nonfinite = "non-finite q^T G q at iteration %d" % it, True
                    break
                if qGq <= 0:
                    stop = "q^T G q <= 0 at iteration %d" % it
                    break
                al = rz / qGq
                d = sg.axpy(al, q, d)
                r = sg.axpy(-al, Gq, r)
                rn = dot(r, r)
                if not math.isfinite(rn):
                    stop, nonfinite = "|r|^2 = %r at iteration %d" % (rn, it), True
                    break
                total += 0.5 * al * rz
                alpha.append(al)
                beta.append(rn / rz)
                rnorm.append(math.sqrt(rn))
                delta.append(total)
                if rn <= 0:                                             # exact solve: the step counts, then stop
                    stop = "|r|^2 = 0 at iteration %d" % it
                    break
                q = sg.axpy(rn / rz, q, r)
                rz = rn
                if it in SNAPS or it == CGIT:
                    Gd = A(d)
                    tr = math.sqrt(sum(float(((Gd[k] + gx[k]) ** 2).sum()) for k in gx) / r0)
                    snaps[it] = {"delta": total, "residual_cg": math.sqrt(rn / r0), "residual_true": tr,
                                 "dec1_explicit": -(dot(gx, d) + 0.5 * dot(d, Gd)), "norm": math.sqrt(dot(d, d))}
            if stop:
                res["flags"].append("%s %s: CG stopped: %s" % (arm, x, stop))
                k = len(alpha)                                          # last completed iterate, as stepgap.cg keeps it
                if k == 0:
                    res["checks_failed"].append("%s %s: CG made no iteration" % (arm, x))
                elif k not in snaps:
                    Gd = A(d)
                    tr = math.sqrt(sum(float(((Gd[n] + gx[n]) ** 2).sum()) for n in gx) / r0)
                    snaps[k] = {"delta": total, "residual_cg": rnorm[-1] / math.sqrt(r0), "residual_true": tr,
                                "dec1_explicit": -(dot(gx, d) + 0.5 * dot(d, Gd)), "norm": math.sqrt(dot(d, d))}
            for k, s in snaps.items():
                s.update(quadrature(alpha, beta, r0, k))
                rel_i = abs(s["delta_quad"] - s["delta"]) / abs(s["delta"])
                s["check_i_rel"] = rel_i
                if not rel_i <= TOL_QUAD:
                    res["checks_failed"].append("(i) %s %s k=%d: quadrature vs alpha sum rel %.3g" % (arm, x, k, rel_i))
                if B is not None:
                    s["delta_over_B"] = s["delta"] / B
            if arm == "H" and smoke_res is not None:
                for k in (64, 250):
                    if k not in snaps:
                        res["checks_failed"].append("(ii) H %s: no snapshot at k=%d" % (x, k))
                        continue
                    ref = smoke_res["rays"][x]["snapshots"][str(k)]["order1_decrease"]
                    rel_ii = abs(snaps[k]["delta"] - ref) / abs(ref)
                    snaps[k].update({"smoke_dec1": ref, "check_ii_rel": rel_ii})
                    if not rel_ii <= TOL_SMOKE:
                        res["checks_failed"].append("(ii) H %s k=%d: Delta %.6g vs smoke dec1 %.6g" % (x, k, snaps[k]["delta"], ref))
            res["solves"]["%s_%s" % (arm, x)] = {"iterations": len(alpha), "norm_g": math.sqrt(r0), "seconds": time.time() - t,
                                                 "alpha": alpha, "beta": beta, "r_norm": rnorm, "delta": delta,
                                                 "snapshots": {str(k): s for k, s in snaps.items()}}
            for k, s in snaps.items():
                log("RITZ %-2s %-2s k=%4d delta %.6e res %.3g (true %.3g) theta_max %.3e theta_min %.3e rho50 %.3e check_i %.1e%s"
                    % (arm, x, k, s["delta"], s["residual_cg"], s["residual_true"], s["theta_max"], s["theta_min"], s["rho50"],
                       s["check_i_rel"], " check_ii %.1e" % s["check_ii_rel"] if "check_ii_rel" in s else ""))
            log("SOLVE %s %s: %d iterations %.0fs" % (arm, x, len(alpha), time.time() - t))
            dump(res, out)
    res["nonfinite"], res["complete"], res["seconds"] = nonfinite, True, time.time() - T0
    dump(res, out)
    for f in res["flags"]:
        log("FLAG %s" % f)
    for f in res["checks_failed"]:
        log("INVESTIGATE: CHECK FAILED %s" % f)
    if nonfinite:
        log("INVESTIGATE: NON-FINITE value in a CG solve")
    log("SOLVE DONE checks_failed %d nonfinite %s %.0fs" % (len(res["checks_failed"]), nonfinite, time.time() - T0))
    return 8 if nonfinite or res["checks_failed"] else 0


# ================================================================================================================ read
def read(root):
    R = {}
    for loss in ("ce", "mse"):
        for N in (64, 1024):
            p = os.path.join(root, "%s%d" % (loss, N), "results.json")
            r = json.load(open(p))
            st = r["settings"]
            if not r.get("complete") or r.get("smoke") or (st["loss"], st["N"]) != (loss, N) or r["contract"] != CONTRACT:
                sys.exit("read: %s is not a complete, non-smoke solve of loss %s N %d under this contract" % (p, loss, N))
            R[loss, N] = r
            print("input %s md5 %s" % (p, md5(p)))
    bad = ["%s%d: %s" % (l, n, c) for (l, n), r in R.items() for c in r["checks_failed"]]
    bad += ["%s%d: non-finite" % (l, n) for (l, n), r in R.items() if r["nonfinite"]]
    for (loss, N), r in R.items():
        ss = [s for v in r["solves"].values() for s in v["snapshots"].values()]
        ii = [s["check_ii_rel"] for s in ss if "check_ii_rel" in s]
        print("CHECK %s%d (i) max rel %.3g over %d snapshots%s" % (loss, N, max(s["check_i_rel"] for s in ss), len(ss),
              "; (ii) max rel %.3g over %d" % (max(ii), len(ii)) if ii else ""))
        if N == 64 and len(ii) != 4:
            bad.append("%s64: check (ii) has %d of 4 values" % (loss, len(ii)))
    if bad:
        for b in bad:
            print("INVESTIGATE: CHECK FAILED %s" % b)
        return 8
    print("CHECKS PASS")
    print("LABELS %s" % LABEL)

    def snap(loss, N, arm, x, k):
        """snapshot k, or the last one before it if CG stopped (printed)"""
        s = R[loss, N]["solves"]["%s_%s" % (arm, x)]["snapshots"]
        if str(k) not in s:
            last = max(int(i) for i in s)
            print("NOTE %s%d %s %s: no k=%d, k=%d used (CG stopped)" % (loss, N, arm, x, k, last))
            return s[str(last)]
        return s[str(k)]

    def change(loss, N, arm, x, k0, k1):
        a, b = snap(loss, N, arm, x, k0)["delta"], snap(loss, N, arm, x, k1)["delta"]
        return abs(b - a) / abs(b)

    c1, c2 = {}, {}
    for N in (64, 1024):
        for x in XS:
            q = snap("ce", N, "H", x, 250)["rho50"] / snap("mse", N, "H", x, 250)["rho50"]
            h = snap("ce", N, "Hc", x, 250)["rho50"] / snap("ce", N, "H", x, 250)["rho50"]
            conv = change("ce", N, "Hc", x, 64, 250) <= TOL_CONV
            c1[x, N] = "tail supported" if q <= 0.1 else ("tail rejected" if q >= 1 / 3 else "undecided")
            c2[x, N] = "H is the cause" if h >= 10 and conv else ("not H (the CE state's Psi)" if h <= 3 and not conv else "mixed")
            print("q_%s_%d %.6g" % (x, N, q))
            print("h_%s_%d %.6g" % (x, N, h))
            print("hc_change64to250_%s_%d %.6g" % (x, N, change("ce", N, "Hc", x, 64, 250)))
            if N == 64:                                             # no number unless both k were reached
                has = "1000" in R["ce", N]["solves"]["H_%s" % x]["snapshots"]
                print("chg_%s_%d %s" % (x, N, "%.6g" % change("ce", N, "H", x, 500, 1000) if has else "not read: CG stopped early"))
            print("chg64to250_ce_%s_%d %.6g" % (x, N, change("ce", N, "H", x, 64, 250)))
            print("chg64to250_mse_%s_%d %.6g" % (x, N, change("mse", N, "H", x, 64, 250)))
            print("over_loss_%s_%d %d" % (x, N, snap("ce", N, "H", x, 250)["delta"] > R["ce", N]["loss_D"]))
            print("over_loss_mse_%s_%d %d" % (x, N, snap("mse", N, "H", x, 250)["delta"] > R["mse", N]["loss_D"]))
    for (loss, N), r in R.items():
        for key, v in r["solves"].items():
            last = v["snapshots"][str(max(int(i) for i in v["snapshots"]))]
            print("LAST %s%d %s k=%d delta %.6g rho50 %.6g theta_max %.6g theta_min %.6g%s" % (loss, N, key, v["iterations"],
                  last["delta"], last["rho50"], last["theta_max"], last["theta_min"],
                  " delta/B %.6g" % last["delta_over_B"] if "delta_over_B" in last else ""))
        print("loss_D %s%d %.6g%s" % (loss, N, r["loss_D"], "  B %.6g" % r["B"] if r["B"] is not None else ""))
    for name, c in (("C1", c1), ("C2", c2)):
        for N in (64, 1024):
            v = [c[x, N] for x in XS]
            print("%s N=%d: %s (mu: %s; a: %s)" % (name, N, v[0] if v[0] == v[1] else "mixed", v[0], v[1]))
    dec = {}
    for x in XS:
        s = R["ce", 64]["solves"]["H_%s" % x]["snapshots"]
        if "1000" not in s:
            dec[x] = "not read: CG stopped before 1000 iterations"
            print("C3 group %s: %s" % (x, dec[x]))
            continue
        d1000, chg = s["1000"]["delta"], change("ce", 64, "H", x, 500, 1000)
        if chg <= TOL_CONV:
            k = min(int(i) for i in s if abs(d1000 - s[i]["delta"]) / abs(d1000) <= TOL_CONV)
            dec[x] = "(i) raise the CG count; smallest saved k within 20%% of Delta_1000: %d" % k
        else:
            dec[x] = "(ii) remove the restricted-ray fraction"
        print("C3 group %s: %s" % (x, dec[x]))
    kind = {x: dec[x].split()[0] for x in XS}                   # (i), (ii) or "not"
    if kind["mu"] != kind["a"]:
        both = "mixed: each group's fraction follows its own row"
    elif dec["mu"] == dec["a"]:
        both = dec["mu"]
    else:
        both = "%s in both groups (smallest k per group above)" % ("(i) raise the CG count" if kind["mu"] == "(i)" else dec["mu"])
    print("C3: %s" % both)
    return 0


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "read":
        sys.exit(read(sys.argv[2]))
    if len(sys.argv) != 1:
        sys.exit("usage: tb_u2_ritz.py | tb_u2_ritz.py read <root>")
    sys.exit(solve())
