#!/usr/bin/env python
"""tb_m1.py -- Tb.m1 (contract active/inbox/2026-12-14_Tb.m1.md md5 f5efcc2fcdc291a213f52ce98cf5a8a6): at Tb's saved MSE states,
the operator / information split of each group (mu: the 12 Muon matrices; a: the rest, auxiliary Adam) of published Muon's step.
MEASURE-ONLY.  Muon is a reference point, not a bar; no rankings.  One process per state (YTB_STATE).  No training step.

One step = call k+1 of Tb.  x_x = P_x g_D, r_x = Tb's saved CG iterate for -(G_D)_xx^+ x_x, d_x = P_x d, d = Tb's saved step.
The step's linear form d_x = -Pt_x gh_x:
  a:       gh = Adam's bias-corrected first moment after call k+1, Pt = diag(lr_aux / (sqrt(vh) + 1e-10)).
  matrix:  M = 0.05 g_B + 0.95 m' (m' = 0.95 m + 0.05 g_B), gh = M / w, w = 0.05 + 0.95 (1 - 0.95^(k+1)),
           Pt Y = lr_M max(1, rows/cols)^(1/2) w / (|M| + 1e-7) * (Q Y, or Y Q when rows > cols), Q = U diag(h(s)) U^T from
           X = M / (|M| + 1e-7) (muon.py L18-L29; the 1e-7 is the published file's), h(s) = p^o5(s)/s.
Vectors: u_x = -Pt_x x_x; v_x = CG iterate (YCGIT 250 from 0) of (G_D)_xx v = -Pi_x gh_x [truncation: CG 250; stand-in];
w_mu = published Newton-Schulz (bfloat16) of the D gradient of each matrix with its scale factor and rate.
K(z) = dec_F(z at its line optimum) / dec_F(r_x at its line optimum) (tb_split.line_dir, imported unchanged).
Gates 1-7 of the contract before any reading; a gate that is not met prints a column-0 stop line and exits 8.
Env: YOUT (this state's new dir) YDEV YLOSS=mse YSEED=5 YTB_STATE (150|500).  Smoke only: YTBM1_SMOKE=1 (needs YN <= 64),
YN YNA YNF YCGIT YSNAPS YNBOOT, YTBM1_FORCE=7 (flips v before gate 7, to exercise the stop).
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, HERE)

CONTRACT = "active/inbox/2026-12-14_Tb.m1.md f5efcc2fcdc291a213f52ce98cf5a8a6"
SCR = os.environ["SCRATCH"]
TBDIR = os.path.join(SCR, "hn_logs/bso_Tb/mse")
STDIR = os.path.join(SCR, "hn_logs/bso_P6_muon/lrgrid_mse/states/mse_s5_l0.04/lr0.04_aux0.08")
REPLAY_MD5 = "f842534cd40c98fcb4e133fbdb47e79f"
PINS = {150: {"state": "c176aa2a0187f2fdb846b7d02418cf15", "results": "cf36d2d8591c4de33fec3d091db4732d",
              "r_mu": "ca245025700a0bcfbdd50de24155da9b", "r_a": "3c1ad98b174bf073fa43890c68714c2c",
              "g_D": "f2218ef907a6532f22c0df143635bde8"},
        500: {"state": "476acf40dad8c10126ba8e717d38bc61", "results": "824d741b1a8a8d187f7a39bcbf56c8df",
              "r_mu": "8b4af942e325f213153da5fd0ac31463", "r_a": "750d8e79a6a645ec287529a6cad35f19",
              "g_D": "7c920aa65345b91097c7e641c2f8e377"}}
K_RUN, NB_B = 600, 32
NS = (3.4445, -4.7750, 2.0315)                    # muon.py L16
TOL2, TOL3, TOL4, TOL5, TOL6 = 1e-3, 0.99, 1e-6, 1e-3, 1e-6          # contract Method, gates 2-6
TOL_H, TOL_ID, RES_LABEL = 1e-10, 1e-8, 0.1       # contract smoke checks; the residual label threshold
TOL_PUB = 1e-6                                    # smoke only: pub against the published class's step [disclosed choice]
ROUNDS = 6                                        # projection rounds [truncation]
SEED_HCHECK = 31071                               # random matrix of the h(s) check [disclosed choice]

SMOKE = os.environ.get("YTBM1_SMOKE", "") == "1"
FORCE = os.environ.get("YTBM1_FORCE", "")
if os.environ.get("YLOSS") != "mse":
    sys.exit("tb_m1.py: YLOSS must be mse")
for _v in ("YOUT", "YDEV", "YTB_STATE"):
    if _v not in os.environ:
        sys.exit("tb_m1.py: %s must be set" % _v)
if (SMOKE or FORCE) and (os.environ.get("GATE") or int(os.environ.get("YN", "1024")) > 64):
    sys.exit("tb_m1.py: smoke switches need GATE unset and YN <= 64")
if FORCE and not SMOKE:
    sys.exit("tb_m1.py: YTBM1_FORCE needs YTBM1_SMOKE=1")
STATE = int(os.environ["YTB_STATE"])
if STATE not in PINS:
    sys.exit("tb_m1.py: YTB_STATE must be 150 or 500")
if os.path.exists(os.path.join(os.environ["YOUT"], "results.json")):
    sys.exit("tb_m1.py: %s holds a results.json (never overwritten)" % os.environ["YOUT"])
os.environ["YIN"] = os.path.join(TBDIR, "replay")          # read by a1s1b_red at import (theta_k)
os.environ["YRESMD5"] = REPLAY_MD5

import torch  # noqa: E402
import tb_split as TB  # noqa: E402  (analysis mode at import: restricted, mask, line_dir, boot_ratio, check_finite)

A, ys, sg, DEV, F64, log = TB.A, TB.ys, TB.sg, TB.DEV, TB.F64, TB.log
bso = sg.bso
mask, dot = TB.mask, TB.dot
RES = A.RES
if os.environ["YDEV"] != DEV:
    sys.exit("tb_m1.py: YDEV=%s but the device picked is %s" % (os.environ["YDEV"], DEV))
if ys.LOSS != "mse" or ys.SEED != 5:
    sys.exit("tb_m1.py: needs YLOSS=mse and YSEED=5")


class GateStop(Exception):
    pass


def stop(n, msg):
    print("INVESTIGATE: Tb.m1 gate %s not met at state %d: %s" % (n, STATE, msg), flush=True)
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


def rel(a, b):
    return A.norm(A.add(a, b, -1.0)) / max(A.norm(b), 1e-300)


def sub(a, b):
    return A.add(a, b, -1.0)


# ------------------------------------------------------------------------------------------------ the range projection
# bench/d1_scale.py make_project(th, scale_term=False, keep=x) (L182-L258), copied; lin_proj's `hb` and `head` removals dropped
# (null for cross-entropy only)
def lin_proj(a):
    a = {k: v.clone() for k, v in a.items()}
    for k in a:
        s = k.split(".")[-1]
        if k in ("emb", "pos") or s in ("q", "k", "v", "w1"):
            a[k] -= a[k].mean(1, keepdim=True)
        if s in ("o", "w2"):
            a[k] -= a[k].mean(0, keepdim=True)
        if s == "c2":
            a[k] -= a[k].mean()
    return a


def _sylv(Am, Bm):
    a, Ua = torch.linalg.eigh(Am)
    b, Ub = torch.linalg.eigh(Bm)
    S = b[:, None] + a[None, :]
    tol = torch.finfo(F64).eps * (Am.shape[0] ** 2) * float(S.abs().max())
    inv = torch.where(S.abs() > tol, 1.0 / S, torch.zeros_like(S))
    return lambda C: Ub @ ((Ub.T @ C @ Ua) * inv) @ Ua.T


def make_project(th, keep):
    sol = {}
    for b in range(ys.NB):
        q, k_, v, o = (th["b%d.%s" % (b, s)] for s in "qkvo")
        sol[b] = (_sylv(q @ q.T, k_ @ k_.T), _sylv(v @ v.T, o.T @ o))

    def nl_null(a):
        z = {k: torch.zeros_like(w) for k, w in a.items()}
        for b in range(ys.NB):
            q, k_, v, o = (th["b%d.%s" % (b, s)] for s in "qkvo")
            rq, rk, rv, ro = (a["b%d.%s" % (b, s)] for s in "qkvo")
            M = sol[b][0](rq @ q.T - k_ @ rk.T)
            z["b%d.q" % b] += M @ q
            z["b%d.k" % b] += -M.T @ k_
            M2 = sol[b][1](rv @ v.T - o.T @ ro)
            z["b%d.v" % b] += M2 @ v
            z["b%d.o" % b] += -o @ M2
        return z

    def project(a, rounds=ROUNDS):
        r = mask(lin_proj(mask(a, keep)), keep)
        for _ in range(rounds):
            r = mask({k: r[k] - w for k, w in nl_null(r).items()}, keep)
            r = mask(lin_proj(r), keep)
        return r
    return project


# ------------------------------------------------------------------------------------------------ Muon's polar operator
def h_of(s):
    """h(s) = p^o5(s)/s without a division: the product of p(x)/x along the five iterates of s"""
    h, x = torch.ones_like(s), s.clone()
    for _ in range(5):
        x2 = x * x
        f = NS[0] + NS[1] * x2 + NS[2] * x2 * x2
        h, x = h * f, x * f
    return h


def q_of(M):
    """(Q, left, |M| + 1e-7): the five steps on X = M/(|M| + 1e-7) equal Q X (left) or X Q (rows > cols)"""
    nm = float(M.norm()) + 1e-7
    X = M / nm
    left = X.shape[0] <= X.shape[1]
    lam, V = torch.linalg.eigh(X @ X.T if left else X.T @ X)
    h = h_of(lam.clamp_min(0).sqrt())
    return (V * h) @ V.T, left, nm, h


def h_check():
    """h(s)X against the five-step recursion of muon.py L22-L26 in float64, both shapes"""
    g = torch.Generator().manual_seed(SEED_HCHECK)
    out = {}
    for shape in ((48, 192), (192, 48)):
        M = torch.randn(shape, generator=g, dtype=F64).to(DEV)
        Q, left, nm, _ = q_of(M)
        X0 = M / nm
        X = X0 if shape[0] <= shape[1] else X0.T
        for _ in range(5):
            Am = X @ X.T
            Bm = NS[1] * Am + NS[2] * Am @ Am
            X = NS[0] * X + Bm @ X
        X = X if shape[0] <= shape[1] else X.T
        Y = Q @ X0 if left else X0 @ Q
        out["%dx%d" % shape] = float((Y - X).norm() / X.norm())
    return out


def place(q):
    lo, hi = q["boot_q05_q95"]
    return "above" if lo > 0.5 else ("below" if hi < 0.5 else "straddles")


def read_row(x, K, ok):
    """the contract's Reading rule; ok: which of d, r, u, v, w are line-searched and not cap-set.  Returns (row, notes)."""
    if not (ok["d"] and ok["r"]):
        return "undetermined", ["(iv) Tb's ray or d_x line is cap-set or not run: nothing is read here"]
    notes = []
    p10 = place(K["K10"]) if ok["u"] else None
    p01 = place(K["K01"]) if ok["v"] else None
    if not ok["u"]:
        notes.append("(ii) K10 unreadable: u_%s line cap-set or not run" % x)
    if not ok["v"]:
        notes.append("(i) K01 unreadable: v_%s line cap-set or not run" % x)
    if x == "mu":
        if not ok["w"]:
            notes.append("(iii) not checkable: w_mu line cap-set or not run")
        elif p10 in ("above", "below") and place(K["K10r"]) == {"above": "below", "below": "above"}[p10]:
            return "not-separable", notes + ["(iii) K10r is on the other side of 0.5 from K10: no operator verdict"]
    if p01 is None:
        return ({"below": "operator-must-change", "above": "operator-need-not-change"}.get(p10, "undetermined"), notes)
    table = {("below", "above"): "operator", ("above", "below"): "information", ("below", "below"): "both",
             ("above", "above"): "either"}
    return table.get((p10, p01), "undetermined"), notes


def body():
    torch.backends.cuda.matmul.allow_tf32 = False
    RES.update({"mode": "tb_m1", "contract": CONTRACT, "smoke": SMOKE, "gates": {}, "dirs": {}, "groups": {}, "rows": {},
                "labels": "1 seed (5), MSE, state %d%s, preliminary; block-restricted order-1 stand-ins, never d*; rho_hat_32 a "
                          "root-test estimate of R [truncation: K = 32]" % (STATE, " (record only, decides nothing)" if STATE == 150 else "")})
    if SMOKE:
        RES["status"] = "SMOKE: not usable"
        log("SMOKE: not usable")
    RES["imports_start"] = A.imported_md5s()
    for f_, h_ in sorted(RES["imports_start"].items()):
        log("import md5 %s  %s" % (h_, f_))
    pin = PINS[STATE]
    if TB.md5(os.path.join(os.environ["YIN"], "results.json")) != REPLAY_MD5:
        sys.exit("ABORT: Tb replay results.json md5")
    rp = json.load(open(os.path.join(os.environ["YIN"], "results.json")))
    sdir = os.path.join(TBDIR, "s%d" % STATE)
    if TB.md5(os.path.join(sdir, "results.json")) != pin["results"]:
        sys.exit("ABORT: Tb state results.json md5")
    tbr = json.load(open(os.path.join(sdir, "results.json")))

    def tbten(name):
        rel_ = "tensors/%s.pt" % name
        f = os.path.join(sdir, rel_)
        h = TB.md5(f)
        if h != tbr["manifest"][rel_] or h != pin.get(name, h):
            sys.exit("ABORT: %s md5 %s" % (f, h))
        return {k: v.to(DEV).to(F64) for k, v in torch.load(f).items()}

    hc = h_check()
    RES["h_check"] = hc
    log("H CHECK h(s)X against the five-step recursion (float64), relative: %s" % " ".join("%s %.2g" % kv for kv in hc.items()))
    if SMOKE and not max(hc.values()) <= TOL_H:
        stop("h(s)", "h(s)X differs from the recursion by %.3g" % max(hc.values()))

    # ---------------- gate 1: the state file holds Tb's theta_k
    sf = os.path.join(STDIR, "state_%05d.pt" % STATE)
    if TB.md5(sf) != pin["state"]:
        sys.exit("ABORT: %s md5" % sf)
    st = torch.load(sf, map_location="cpu", weights_only=False)
    if (st["k"], st["K"], st["loss"], st["seed"]) != (STATE, K_RUN, "mse", 5):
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
    G = {"mu": set(mk), "a": set(ak)}
    d = tbten("d")
    dx = {x: mask(d, G[x]) for x in G}
    k = STATE
    dec = 1 - k / K_RUN                                   # bso.muon_set_lr at call k+1
    lrM, lra = st["arm"]["lr0"] * dec, st["arm"]["lr_aux"] * dec
    cap = rp["captured"][str(k)]
    if (lrM, lra) != (cap["lr_M_call"], cap["lr_aux_call"]):
        sys.exit("ABORT: call %d rates %r %r are not Tb's %r %r" % (k + 1, lrM, lra, cap["lr_M_call"], cap["lr_aux_call"]))

    # ---------------- batch k+1 and its gradient, float32, TF32 on (Tb's replay)
    mu = bso.import_muon()
    with bso.tf32_set(True):
        flags = bso.tf32_flags()
        pool = bso.make_pool(K_RUN)
        xb, yb = pool[0][k * NB_B:(k + 1) * NB_B], pool[1][k * NB_B:(k + 1) * NB_B]
        p = {n: st["params"][n].to(DEV).clone().requires_grad_(True) for n in st["params"]}
        ys.loss_fn(ys.fwd(p, xb), yb).backward()
        gB = {n: p[n].grad.detach().clone() for n in p}
        md = bso.pool_md5(pool)
        del pool, p
        # the published functions on clones of the saved buffers (muon_update and adam_update write into their arguments)
        pub = {}

        def applied(n, upd, lr):
            """theta_{k+1} - theta_k as the published class makes it: p.add_(update, alpha=-lr) on the float32 weight, so the
            product is formed in float32 (muon_update's output is bfloat16; -lr * update would be rounded to bfloat16)"""
            p0 = st["params"][n].to(DEV)
            q = p0.clone()
            q.add_(upd.reshape(q.shape), alpha=-lr)
            return q.to(F64) - p0.to(F64)

        for n in mk:
            upd = mu.muon_update(gB[n].clone(), st["momentum_buffer"][n].to(DEV).clone(), beta=bso.MUON_MOMENTUM)
            pub[n] = applied(n, upd, lrM)
        for n in ak:
            upd = mu.adam_update(gB[n].clone(), st["exp_avg"][n].to(DEV).clone(), st["exp_avg_sq"][n].to(DEV).clone(),
                                 st["adam_step"][n] + 1, bso.AUX_BETAS, bso.AUX_EPS)
            pub[n] = applied(n, upd, lra)
        if SMOKE:       # gate 2 is not gated in a smoke: pub against the published class's own step() on the same batch
            ps = {n: torch.nn.Parameter(st["params"][n].to(DEV).clone()) for n in mk + ak}
            opt = mu.SingleDeviceMuonWithAuxAdam([
                dict(params=[ps[n] for n in mk], lr=lrM, momentum=bso.MUON_MOMENTUM, weight_decay=0, use_muon=True),
                dict(params=[ps[n] for n in ak], lr=lra, betas=bso.AUX_BETAS, eps=bso.AUX_EPS, weight_decay=0, use_muon=False)])
            for n in mk + ak:
                ps[n].grad = gB[n].clone()
            for n in mk:
                opt.state[ps[n]]["momentum_buffer"] = st["momentum_buffer"][n].to(DEV).clone()
            for n in ak:
                opt.state[ps[n]].update(exp_avg=st["exp_avg"][n].to(DEV).clone(),
                                        exp_avg_sq=st["exp_avg_sq"][n].to(DEV).clone(), step=st["adam_step"][n])
            opt.step()
            cls = {n: ps[n].detach().to(F64) - st["params"][n].to(DEV).to(F64) for n in ps}
            gc = {x: rel({n: pub[n] if n in G[x] else torch.zeros_like(pub[n]) for n in A.KEYS},
                         {n: cls[n] if n in G[x] else torch.zeros_like(pub[n]) for n in A.KEYS}) for x in G}
            RES["pub_against_class"] = gc
            log("PUB CHECK pub against SingleDeviceMuonWithAuxAdam.step: %s (<= %g)"
                % (" ".join("%s %.3g" % kv for kv in gc.items()), TOL_PUB))
            if not max(gc.values()) <= TOL_PUB:
                stop("pub", "pub differs from the published class's step by %.3g" % max(gc.values()))
    torch.backends.cuda.matmul.allow_tf32 = False
    RES["batch"] = {"rows": [k * NB_B, (k + 1) * NB_B], "pool_tokens_md5": md, "tf32_at_draw": flags,
                    "note": "MF3's state files carry no pool_md5 or tf32_flags: TF32 on as Tb's replay recorded; gate 2 checks the batch"}
    log("BATCH rows %d:%d of pool K=%d, pool tokens md5 %s, TF32 flags %s" % (k * NB_B, (k + 1) * NB_B, K_RUN, md, flags))
    pub = {n: pub[n].to(F64) for n in A.KEYS}
    A.save_t("g_B", gB)
    g2 = {x: rel(mask(pub, G[x]), dx[x]) for x in G}
    gate(2, all(v <= TOL2 for v in g2.values()),
         "published muon_update/adam_update against -d: |delta|/|d| %s (<= %g)" % (" ".join("%s %.3g" % kv for kv in g2.items()), TOL2),
         gated=not SMOKE)

    # ---------------- the linear form
    g64 = {n: gB[n].to(F64) for n in A.KEYS}
    w = 0.05 + 0.95 * (1 - 0.95 ** (k + 1))
    ops, gh = {}, {}
    for n in mk:
        m1 = 0.95 * st["momentum_buffer"][n].to(DEV).to(F64) + 0.05 * g64[n]
        M = 0.05 * g64[n] + 0.95 * m1
        Q, left, nm, h = q_of(M)
        c = lrM * max(1.0, M.shape[0] / M.shape[1]) ** 0.5 * w / nm
        ops[n] = ("q", c, Q, left, float(h.min()), float(h.max()))
        gh[n] = M / w
    for n in ak:
        t = st["adam_step"][n] + 1
        m = 0.8 * st["exp_avg"][n].to(DEV).to(F64) + 0.2 * g64[n]
        v = 0.95 * st["exp_avg_sq"][n].to(DEV).to(F64) + 0.05 * g64[n] ** 2
        ops[n] = ("diag", lra / ((v / (1 - 0.95 ** t)).sqrt() + bso.AUX_EPS))
        gh[n] = m / (1 - 0.8 ** t)
    gh = {n: gh[n] for n in A.KEYS}
    RES["h_range"] = {n: [ops[n][4], ops[n][5]] for n in mk}

    def papply(y, names):
        out = {}
        for n in A.KEYS:
            if n not in names:
                out[n] = torch.zeros_like(y[n])
            elif ops[n][0] == "diag":
                out[n] = ops[n][1] * y[n]
            else:
                _, c, Q, left = ops[n][:4]
                out[n] = c * (Q @ y[n] if left else y[n] @ Q)
        return out

    dlin = {x: A.scale(papply(gh, G[x]), -1.0) for x in G}

    # ---------------- sets (Tb's seeds, TF32 off), g_D
    dr = {}
    for nm_, sd_, n_ in (("D", TB.SEED_D, A.N), ("F", TB.SEED_F, A.NF), ("A", TB.SEED_A, TB.NA)):
        dr[nm_] = ys.draw(n_, torch.Generator(device=DEV).manual_seed(sd_))
    (xD, yD), (xF, yF), (xA, yA) = dr["D"], dr["F"], dr["A"]
    TB.XD = xD
    LF = TB.seq_losses(th, xF, yF)
    gD = A.grad_on(th, xD, yD)
    g4 = rel(gD, tbten("g_D"))
    gate(4, g4 <= TOL4, "g_D recomputed against Tb's g_D.pt: relative %.3g (<= %g)" % (g4, TOL4), gated=not SMOKE)
    xx = {x: mask(gD, G[x]) for x in G}

    def Gxx(u, x):
        return mask(TB.Gfull(th, xD, mask(u, G[x])), G[x])

    def cos2(a, b, x):
        Ga, Gb = Gxx(a, x), Gxx(b, x)
        ab, aa, bb = dot(a, Gb), dot(a, Ga), dot(b, Gb)
        return {"cos2": ab * ab / (aa * bb) if aa > 0 and bb > 0 else None, "sign": 1 if ab > 0 else -1}

    # ---------------- gate 6, then gate 3
    proj = {x: make_project(th, G[x]) for x in G}
    pgh, removed = {}, {}
    for x in G:
        pgh[x] = proj[x](mask(gh, G[x]))
        removed[x] = {"ghat": rel(pgh[x], mask(gh, G[x])), "x_D": rel(proj[x](xx[x]), xx[x])}
    RES["projection_removed"] = removed
    for x in G:
        log("PI %s: removed share of ghat %.3g, of x_x %.3g (%d rounds)" % (x, removed[x]["ghat"], removed[x]["x_D"], ROUNDS))
    gate(6, all(removed[x]["x_D"] <= TOL6 for x in G),
         "Pi removes of x_x: %s (<= %g)" % (" ".join("%s %.3g" % (x, removed[x]["x_D"]) for x in G), TOL6))
    g3, nrm = {}, {}
    for x in G:
        ref = mask(pub, G[x]) if SMOKE else dx[x]          # smoke: the CPU batch is not the GPU's, so against the functions above
        g3[x] = cos2(dlin[x], ref, x)
        nrm[x] = {"norm_lin": A.norm(dlin[x]), "norm_ref": A.norm(ref), "rel_diff": rel(dlin[x], ref)}
    RES["linear_form"] = {"cos2": g3, "norms": nrm, "against": "published functions on this batch" if SMOKE else "Tb's d_x"}
    gate(3, all(g3[x]["cos2"] is not None and g3[x]["cos2"] >= TOL3 and g3[x]["sign"] > 0 for x in G),
         "linear form -Pt ghat against %s: %s (cos2_G >= %g)"
         % (RES["linear_form"]["against"], " ".join("%s cos2 %.6f norm diff %.3g" % (x, g3[x]["cos2"], nrm[x]["rel_diff"]) for x in G), TOL3))

    # ---------------- lines of d and r (gate 5)
    r = {x: tbten("r_%s" % x) for x in G}
    lfl = {}

    def line(key, u):
        RES["dirs"][key], lfl[key] = TB.line_dir(key, u, th, xD, xA, yA, xF, yF, LF)
        A.dump()

    for x in G:
        line("d_%s" % x, dx[x])
        line("r_%s" % x, r[x])
    g5 = {}
    for key in ("d_mu", "d_a", "r_mu", "r_a"):
        a_, b_ = RES["dirs"][key], tbr["dirs"][key]
        if lfl[key] is None:
            g5[key] = None
            continue
        g5[key] = [abs(a_["s_line"] - b_["s_line"]) / abs(b_["s_line"]),
                   abs(a_["dec_F"]["value"] - b_["dec_F"]["value"]) / abs(b_["dec_F"]["value"])]
    gate(5, all(v is not None and max(v) <= TOL5 for v in g5.values()),
         "lines against Tb's (rel s_line, dec_F): %s (<= %g)"
         % (" ".join("%s %s" % (kk, "not run" if v is None else "%.2g,%.2g" % tuple(v)) for kk, v in g5.items()), TOL5), gated=not SMOKE)

    # ---------------- v_x (gate 7)
    vx, solves = {}, {}
    for x in G:
        with TB.restricted(G[x]):
            snaps = sg.cg(th, xD, pgh[x], iters=TB.CGIT, snaps=TB.SNAPS)     # G v = -Pi ghat: the iterate is the descent step
        last = max(snaps)
        s_ = {}
        for it_, (u, rr) in sorted(snaps.items()):
            s_[str(it_)] = {"residual_cg": rr, "residual_true": rel(Gxx(u, x), A.scale(pgh[x], -1.0))}
        vx[x] = snaps[last][0]
        if FORCE == "7":
            vx[x] = A.scale(vx[x], -1.0)
        res_last = s_[str(last)]["residual_true"]
        solves[x] = {"iterations": last, "snapshots": s_, "label": "G+" if res_last <= RES_LABEL else "truncated solve",
                     "descent_value": dot(pgh[x], vx[x]) + 0.5 * dot(vx[x], Gxx(vx[x], x))}
        A.save_t("v_%s" % x, vx[x])
        log("SOLVE v_%s: %s label %s; (Pi ghat).v + v.Gv/2 = %.4e" % (x, " ".join("it%s res %.3g (true %.3g)"
            % (i_, q_["residual_cg"], q_["residual_true"]) for i_, q_ in s_.items()), solves[x]["label"], solves[x]["descent_value"]))
    RES["solves"] = solves
    gate(7, all(solves[x]["descent_value"] < 0 for x in G),
         "v_x descends for its own right-hand side: %s" % " ".join("%s %.3e" % (x, solves[x]["descent_value"]) for x in G))

    # ---------------- readings
    ux = {x: A.scale(papply(xx[x], G[x]), -1.0) for x in G}
    wmu = {n: torch.zeros_like(th[n]) for n in A.KEYS}
    for n in mk:
        z = mu.zeropower_via_newtonschulz5(xx["mu"][n].float(), 5)          # muon_update's polar step and scale factor, no momentum
        wmu[n] = -lrM * max(1.0, z.shape[0] / z.shape[1]) ** 0.5 * z.to(F64)
    A.save_t("u_mu", ux["mu"])
    A.save_t("u_a", ux["a"])
    A.save_t("w_mu", wmu)
    A.save_t("d_lin", A.add(dlin["mu"], dlin["a"]))
    for x in G:
        line("u_%s" % x, ux[x])
        line("v_%s" % x, vx[x])
    line("w_mu", wmu)

    def good(key):
        return lfl.get(key) is not None and RES["dirs"][key].get("cap_set") is False

    for x in ("mu", "a"):
        zs = {"K00": "d_%s" % x, "K10": "u_%s" % x, "K01": "v_%s" % x}
        vec = {"K00": dx[x], "K10": ux[x], "K01": vx[x]}
        if x == "mu":
            zs["K10r"], vec["K10r"] = "w_mu", wmu
        K, co = {}, {}
        for nm_, key in zs.items():
            co[nm_] = cos2(vec[nm_], r[x], x)
            if lfl.get(key) is not None and lfl.get("r_%s" % x) is not None:
                K[nm_] = TB.boot_ratio(LF - lfl[key], LF - lfl["r_%s" % x])
        ok = {"d": good("d_%s" % x), "r": good("r_%s" % x), "u": good("u_%s" % x), "v": good("v_%s" % x), "w": x == "mu" and good("w_mu")}
        for nm_ in zs:
            q = K.get(nm_)
            log("KEPT %s %s: %s; cos2_G to r_x %.4f (sign %+d) [truncation: order 1, R dropped]%s"
                % (x, nm_, "not run" if q is None else "%.4f [%.4f, %.4f]" % (q["ratio"], *q["boot_q05_q95"]),
                   co[nm_]["cos2"], co[nm_]["sign"], "" if good(zs[nm_]) else " (cap-set or not run: not read)"))
        row, notes = read_row(x, K, ok)
        # Proposition 5.3 record at the step's own order-1 best scale, d_x in its linear form
        dl, u, rr = dlin[x], ux[x], r[x]
        Gdl, Gu, Gr = Gxx(dl, x), Gxx(u, x), Gxx(rr, x)
        s = -dot(xx[x], dl) / dot(dl, Gdl)
        a1, a2 = A.scale(sub(dl, u), s), sub(A.scale(u, s), rr)
        Ga1, Ga2 = A.scale(sub(Gdl, Gu), s), sub(A.scale(Gu, s), Gr)
        I, O, X = 0.5 * dot(a1, Ga1), 0.5 * dot(a2, Ga2), dot(a1, Ga2)
        err = dot(A.add(xx[x], Gr), sub(A.scale(dl, s), rr))
        phi_d = s * dot(xx[x], dl) + 0.5 * s * s * dot(dl, Gdl)
        phi_r = dot(xx[x], rr) + 0.5 * dot(rr, Gr)
        idres = abs((phi_d - phi_r) - (I + O + X + err)) / max(abs(phi_d - phi_r), I + O + abs(X) + abs(err), 1e-300)
        p53 = {"s_star": s, "I": I, "O": O, "X": X, "solve_error_term": err, "D1": -phi_r, "identity_rel": idres}
        log("P53 %s: s* %.4e I %.6e O %.6e X %.6e solve-error %.6e D1 %.6e identity closes to %.2g relative" % (x, s, I, O, X, err, -phi_r, idres))
        if SMOKE and not idres <= TOL_ID:
            stop("P53", "Proposition 5.3 identity closes only to %.3g" % idres)
        RES["groups"][x] = {"kept": K, "cos2_to_r": co, "readable": ok, "p53": p53, "placement": {n_: place(q) for n_, q in K.items()}}
        RES["rows"][x] = {"row": row, "solve_label": solves[x]["label"], "notes": notes, "state": STATE}
        for n_ in notes:
            log("NOTE %s: %s" % (x, n_))
        print("ROW %s %s %s | state %d%s%s" % (x, row, solves[x]["label"], STATE,
              " (record only, decides nothing)" if STATE == 150 else "", " | SMOKE: not usable" if SMOKE else ""), flush=True)
        # keys read by node/predict_score.py (state 500 only)
        if STATE == 500 and not SMOKE:
            for nm_, zk in (("K10", "u"), ("K01", "v")):
                if ok["d"] and ok["r"] and ok[zk] and nm_ in K:
                    print("PRED %s_%s_%d = %.6f" % (nm_, x, STATE, K[nm_]["ratio"]), flush=True)
                else:
                    print("PRED-UNREADABLE %s group %s state %d" % (nm_, x, STATE), flush=True)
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
        RES["nonfinite_paths"] = TB.check_finite({kk: RES.get(kk) for kk in ("dirs", "groups", "solves", "linear_form")})
        A.dump()
        log("DONE complete=%s flags=%s%s" % (RES.get("complete"), RES.get("flags") or "none", " SMOKE: not usable" if SMOKE else ""))
    if rc == 0 and RES["nonfinite_paths"]:
        print("INVESTIGATE: Tb.m1 non-finite value at state %d: %s" % (STATE, RES["nonfinite_paths"][:5]), flush=True)
        rc = 8
    if rc == 0 and "IMPORTS CHANGED during the run" in RES["flags"]:
        rc = 7
    if rc == 0:
        print("TBM1 STATE DONE %d" % STATE, flush=True)
    return rc


if __name__ == "__main__":
    sys.exit(main())
