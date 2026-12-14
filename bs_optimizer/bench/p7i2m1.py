#!/usr/bin/env python
"""p7i2m1.py -- P7i2.m1 (contract active/inbox/2026-12-14_P7i2.m1.md, md5 556c4039cadd18c76ffc0069df93ef8f).  MEASURE-ONLY,
CE, seed 5, one state (k = 400, SOAP CE rate 0.025, K 600).

The lag error e-hat(L) with a DIRECT orthogonal projection of gbar off the known null span of G_{k-L}, from the parent's saved
u_6, gbar_6, gbar_200 and d (P7i2 label t6), with no damped solve repeated:
  gbar     item 2's m-K at theta_k, rebuilt from the replay (batches as the parent's results.json records them).
  P        P a = P_l a - Q Q^T P_l a.  P_l = a1late.lin_proj.  Q is orthonormal and spans the P_l-images of the q/k and v/o
           generators of a1late.make_project (SVD per block pair, sigma > 1e-10 sigma_max), of the embedding/position
           translation (emb[t] += c, pos[s] -= c) and of the scaling direction (Gram-Schmidt twice).  Rebuilt per lag at
           theta_{k-L} (theta_k at L = 0).  STAND-IN for range(G_{k-L}): the complement of the KNOWN exact null span only.
  u_a      u_6 + z / delta, z = gbar_6 - gbar_dir, gbar_dir = P gbar.      u_b = P u_6.      THE VALUE READ is e-hat from u_b.
  check    (L = 0, 5, 10)  (G_{k-L} + delta I) e = -res, res = P[(G_{k-L} + delta I) u_b + gbar_dir], by p7i2_cg.cg_damped to
           relative residual 0.1 of |res|, cap 3000; e-hat_c is read from u_b + P e.  A check on u_b, not the value read.
  e-hat    a1late.ehat_of at theta_k with the saved gbar_6 (L = 0) and the saved d: order-1 readout, R dropped, G_k-norm.
Gates before any reading: G1 inputs, G2 replay, G3 reproduction, G4 projector (exit 8, INVESTIGATE); G5 (b, rho) is per lag and
makes that lag unresolved.  Smoke (YN <= 64): G1 and G4 are gated; G2, G3, G5 and the correction solve are printed only.
Env (required): YOUT YPAR (the parent's OUT dir) YIN YRESMD5 YDEV YLOSS=ce YSEED=5.  Env (smoke only): Y7K Y7TAUS.
Exit: 0; 7 imports changed; 8 a gate G1-G4 not met, or a non-finite value.
"""
import hashlib
import json
import math
import os
import sys
import time

HERE = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(1, os.environ.get("YBENCH", HERE))      # staged copy: the bench modules (installed, HERE is the bench)
for _v in ("YOUT", "YPAR", "YIN", "YRESMD5", "YDEV"):
    if _v not in os.environ:
        sys.exit("p7i2m1.py: %s must be set" % _v)
os.environ["YITEM"] = "1"               # a1late.py needs YITEM at import; only its functions are used (its main() never runs)
os.makedirs(os.path.join(os.environ["YOUT"], "tensors"), exist_ok=True)
import torch  # noqa: E402
import a1late as P  # noqa: E402  (Av, replay, soap_call, lin_proj, make_project, ehat_of, draw_sets, check_finite)
import p7i2_cg as C  # noqa: E402
A, ys, log, RES, F64, DEV = P.A, P.ys, P.log, P.RES, P.F64, P.DEV

CON = "P7i2.m1 2026-12-14 556c4039cadd18c76ffc0069df93ef8f"
PCON = "P7i2 2026-12-14 c05bfb437d1fe98536ce62d2a5d1f0bf"
SMOKE = A.SMOKE
E = A.E
K = int(E("Y7K", "400"))
TAU = float(E("Y7TAUS", "1e-6"))
if not SMOKE and (K != 400 or TAU != 1e-6 or A.N != 1024 or "Y7K" in os.environ or "Y7TAUS" in os.environ):
    sys.exit("p7i2m1.py: a full run is K = 400, tau = 1e-6, N = 1024 with no Y7K / Y7TAUS set")
LAGS = [0, 5, 10, 30]
CORR_LAGS = [0, 5, 10]
# the parent's results.json: the contract's pin (full run) and the CPU smoke output smoke_r18/o6 (smoke)
RESMD5_FULL, RESMD5_SMOKE = "37a5580d7759d792eb486e3fa98f4108", "42721ae5dda65b942abd0d030fc9c509"
EHAT6 = {0: -0.0008892719374332595, 5: 0.6875242485123686, 10: 0.8868270630924272, 30: 0.9853693407215518}
EHAT6_TOL = 1e-6                 # G3
GBAR_TOL = 1e-10                 # G3: make_project(gbar) against the loaded gbar_6, relative to |gbar|
LAM_TOL = 1e-6                   # G3
PHI_TOL = 1e-6                   # G3
PROJ_TOL = 1e-10                 # G4
REPLAY_TARGET = 2.6399560149     # G2: item 2's L_D at k = 400
SVD_CUT = 1e-10
NPOW, SEED_POW = 30, 31091       # the parent's start vector
SEED_G4 = 31092                  # random a, c of G4 [disclosed choice]
B_TOL, Z_NEGL = 1e-4, 1e-9       # the parent's guard
RHO_TOL = 2e-4                   # G5: twice the parent's CG tolerance
CORR_TOL, CORR_CAP = 0.1, 3000
EC_TOL = 0.01                    # |e-hat_c - e-hat_b|
AB_TOL = 0.01                    # |e-hat_a - e-hat_b| (recorded)
ADMIT_E0 = 0.05
SPREAD = 0.05
BUDGET = 3000.0                  # s from the start; a correction solve cut here is "timeout" = unresolved [operational]
D_BIAS = (0.01, 0.016)
LAB = ("1 seed (5), CE, one state (k = %d), preliminary; e-hat(L) is an order-1 readout (R dropped, kernel at theta_k) of "
       "u_L = -(G_{k-L} + delta I)^{-1} gbar_dir; stand-ins: G (Gauss-Newton on set D), gbar (m-K), d, the known null span" % K)
T0 = time.time()


def md5f(p):
    h = hashlib.md5()
    with open(p, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def cell(fn, name):
    """a variable of a closure (make_project's nl_null, as e9r_rounds.py reads it)"""
    return fn.__closure__[fn.__code__.co_freevars.index(name)].cell_contents


# ------------------------------------------------------------------------------------------------ the direct projector
def tangent_images(X, Y, pair):
    """P_l-images of the d^2 tangent generators of one (block, pair), M = e_i e_j^T, as columns over (vec X, vec Y):
    q/k: (M q, -M^T k); v/o: (M v, -o M).  P_l (a1late.lin_proj): q, k, v lose each row's mean, o each column's mean."""
    d = X.shape[0]
    I = torch.eye(d, dtype=F64, device=X.device)
    TX = torch.einsum("ia,jb->ijab", I, X)                       # row i of M X is row j of X
    TX = TX - TX.mean(3, keepdim=True)
    if pair == "qk":
        TY = -torch.einsum("ja,ib->ijab", I, Y)                  # row j of -M^T k is -row i of k
        TY = TY - TY.mean(3, keepdim=True)
    else:
        TY = -torch.einsum("ai,jb->ijab", Y, I)                  # column j of -o M is -column i of o
        TY = TY - TY.mean(2, keepdim=True)
    n = d * d
    return torch.cat([TX.reshape(n, n), TY.reshape(n, n)], 1).T.contiguous()


def orth(M):
    U, S, _ = torch.linalg.svd(M, full_matrices=False)
    keep = S > SVD_CUT * S[0]
    st = {"columns": int(M.shape[1]), "rank": int(keep.sum()), "smallest_kept_over_max": float(S[keep].min() / S[0]),
          "largest_dropped_over_max": float(S[~keep].max() / S[0]) if bool((~keep).any()) else None}
    return U[:, keep].clone(), st


class Projector:
    """P a = P_l a - Q Q^T P_l a at theta (float64 dict)"""

    def __init__(self, th):
        th = P.to64(th)
        self.blocks, self.info = [], {}
        nb = len({k.split(".")[0] for k in th if "." in k})
        for b in range(nb):
            for pair in ("qk", "vo"):
                names = ["b%d.%s" % (b, s) for s in pair]
                U, st = orth(tangent_images(th[names[0]], th[names[1]], pair))
                self.blocks.append((names, U))
                self.info["b%d.%s" % (b, pair)] = st
        V, D_ = th["emb"].shape
        Tn = th["pos"].shape[0]
        cols = []
        for j in range(D_):
            c = torch.full((D_,), -1.0 / D_, dtype=F64, device=th["emb"].device)
            c[j] += 1.0                                          # P_l removes each row's mean: c centred
            cols.append(torch.cat([c.repeat(V), -c.repeat(Tn)]))
        U, st = orth(torch.stack(cols, 1))
        self.blocks.append((["emb", "pos"], U))
        self.info["translation"] = st
        self.scale_keys = [k for k in th if k in ("emb", "pos") or k.split(".")[-1] in ("o", "w2", "c2")]
        self.scale_raw = {k: (th[k].clone() if k in self.scale_keys else torch.zeros_like(th[k])) for k in th}
        self.scale_img = P.lin_proj(self.scale_raw)
        s = {k: v.clone() for k, v in self.scale_img.items()}
        n0 = C.nrm(s)
        for _ in range(2):
            s = self._blocks_out(s)
        n1 = C.nrm(s)
        self.scale = {k: v / n1 for k, v in s.items()} if n1 > SVD_CUT * n0 else None
        self.info["scaling"] = {"norm_after_over_before": n1 / n0, "rank": int(self.scale is not None)}
        self.rank = sum(v["rank"] for v in self.info.values())

    def _blocks_out(self, x):
        for names, U in self.blocks:
            v = torch.cat([x[n].reshape(-1) for n in names])
            v = v - U @ (U.T @ v)
            i = 0
            for n in names:
                m = x[n].numel()
                x[n] = v[i:i + m].reshape(x[n].shape).clone()
                i += m
        return x

    def __call__(self, a):
        x = self._blocks_out(P.lin_proj(P.to64(a)))
        if self.scale is not None:
            c = C.dot(self.scale, x)
            x = {k: x[k] - c * self.scale[k] for k in x}
        return x


# ------------------------------------------------------------------------------------------------ the reading rule (pure)
def label_02(v):
    if v >= 0.2:
        return "above 0.2 (label only)"
    if v >= 0.184:
        return "below, within d's bias of 0.2 (label only)"
    return "below 0.2 (label only)"


def g5_rule(b, negligible, rho):
    why = []
    if not (negligible or b <= B_TOL):
        why.append("guard b = %.3g > %g" % (b, B_TOL))
    if not rho <= RHO_TOL:
        why.append("rho = %.3g > %g" % (rho, RHO_TOL))
    return not why, why


def reading_rule(lags):
    """lags: {L: {"e_b", "e_a", "g5": bool, "g5_why": [...], "corr": None | {"stop", "e_c"}, "scaling_quotient"}}.
    Returns {"admitted_L0", "per_L": {L: {"value", "status", "why", ...}}}.  L = 30: unchecked, decides nothing."""
    e0 = (lags.get(0) or {}).get("e_b")
    adm = e0 is not None and e0 <= ADMIT_E0
    out = {"admitted_L0": adm, "e_hat_b_0": e0, "per_L": {}}
    for L in sorted(x for x in lags if x > 0):
        q = lags[L]
        why = []
        if not adm:
            why.append("L = 0: e-hat_b %s is not <= %g, no lag is read" % (e0, ADMIT_E0))
        if q.get("e_b") is None:
            why.append("e-hat_b not computed (u^T G_k u <= 0)")
        if not q["g5"]:
            why.append("the known span is not null for G_{k-L} (%s; scaling direction quotient %.3g)"
                       % ("; ".join(q["g5_why"]), q["scaling_quotient"]))
        if L in CORR_LAGS:
            c = q.get("corr")
            if c is None:
                why.append("correction solve not run")
            else:
                if c["stop"] != "tol":
                    why.append("correction solve stop %s" % c["stop"])
                if c["e_c"] is None or q.get("e_b") is None or not abs(c["e_c"] - q["e_b"]) <= EC_TOL:
                    why.append("|e-hat_c - e-hat_b| not <= %g (e-hat_c %s)" % (EC_TOL, c["e_c"]))
        rec = {"value": None if why else q["e_b"], "why": why}
        rec["status"] = "unresolved" if why else ("unchecked (decides nothing)" if L not in CORR_LAGS else "resolved")
        if not why:
            rec["spread"] = SPREAD
            rec["label_0.2"] = label_02(q["e_b"])
        ea, eb = q.get("e_a"), q.get("e_b")
        rec["abs_ea_minus_eb"] = abs(ea - eb) if (ea is not None and eb is not None) else None
        rec["cg_null_residual_over_delta"] = bool(rec["abs_ea_minus_eb"] is not None and rec["abs_ea_minus_eb"] > AB_TOL)
        out["per_L"][L] = rec
    return out


# ------------------------------------------------------------------------------------------------ the run
def main():
    import signal
    signal.signal(signal.SIGTERM, A.on_term)
    A.KEYS = list(ys.init(ys.SEED).keys())
    RES.update({"script": "p7i2m1.py", "contract": CON, "labels": LAB, "item": "P7i2.m1", "complete": False})
    for k_ in ("errata", "contract_rev3_still_signed"):
        RES.pop(k_, None)
    RES["settings"] = {"smoke": SMOKE, "K": K, "tau": TAU, "lags": LAGS, "corr_lags": CORR_LAGS, "N": A.N, "device": DEV,
                       "torch": torch.__version__, "SVD_CUT": SVD_CUT, "B_TOL": B_TOL, "RHO_TOL": RHO_TOL, "CORR_TOL": CORR_TOL,
                       "CORR_CAP": CORR_CAP, "EC_TOL": EC_TOL, "BUDGET": BUDGET, "SEED_POW": SEED_POW, "SEED_G4": SEED_G4}
    RES["imports_start"] = A.imported_md5s()
    RES["staged_md5"] = {f: md5f(os.path.join(HERE, f)) for f in ("p7i2m1.py",)}
    for f_, h_ in sorted(list(RES["imports_start"].items()) + [(os.path.join(HERE, f), h) for f, h in RES["staged_md5"].items()]):
        log("import md5 %s  %s" % (h_, f_))
    log("p7i2m1 (%s): k=%d tau %g lags %s; correction at %s tol %g cap %d; smoke=%s dev=%s" % (
        CON, K, TAU, LAGS, CORR_LAGS, CORR_TOL, CORR_CAP, SMOKE, DEV))
    rc = 1
    try:
        rc = run()
        bad = P.check_finite({"p7i2m1": RES.get("p7i2m1", {})})
        RES["nonfinite_paths"] = bad
        if bad:
            RES["flags"].append("NON-FINITE values at %d paths (%s)" % (len(bad), P.NONFINITE))
            log("INVESTIGATE: non-finite values at %d paths: %s" % (len(bad), bad[:8]))
            rc = 8
        RES["complete"] = True
    finally:
        RES["imports_end"] = A.imported_md5s()
        if RES["imports_end"] != RES["imports_start"]:
            RES["flags"].append("IMPORTS CHANGED during the run")
            rc = 7
        RES["G_products_rows"] = P.CNTX["gprod_rows"]
        RES["flops_G_products"] = 3 * P.FT * P.CNTX["gprod_rows"]
        RES["wall_s"] = time.time() - T0
        A.dump()
        log("P7I2M1 DONE %.0fs complete=%s rc=%s flags=%s G-product flops %.3g" % (
            time.time() - T0, RES["complete"], rc, RES["flags"] or "none", RES["flops_G_products"]))
    return rc


def run():
    par = os.environ["YPAR"]
    out = {"k": K, "parent": par, "gates": {}, "lags": {}}
    RES["p7i2m1"] = out
    failed = []                                  # G1-G4 not met (exit 8)

    def gate(name, ok, msg, gated=True):
        out["gates"][name] = {"met": bool(ok), "gated": gated, "what": msg}
        log("GATE %s: %s -- %s" % (name, "met" if ok else ("NOT MET" if gated else "not met (smoke: printed only)"), msg))
        if not ok and gated:
            failed.append(name)

    def stop():
        log("INVESTIGATE: gates not met: %s (code or input fault; no reading)" % ", ".join(failed))
        out["gates_not_met"] = failed
        return 8

    # ---- G1 inputs
    rp = os.path.join(par, "out", "results.json")
    got = md5f(rp)
    want = RESMD5_SMOKE if SMOKE else RESMD5_FULL
    gate("G1.results", got == want, "%s md5 %s (want %s)" % (rp, got, want))
    if failed:
        return stop()
    pr = json.load(open(rp))
    p2 = pr["p7i2"]
    gate("G1.parent", pr.get("contract") == PCON and pr.get("settings", {}).get("label") == "t6" and bool(pr.get("complete"))
         and not pr.get("nonfinite_paths") and p2["k"] == K, "contract %s label %s complete %s k %s" % (
             pr.get("contract"), pr.get("settings", {}).get("label"), pr.get("complete"), p2.get("k")))
    legs, files = {}, [("d", p2["d_saved"]["file"], p2["d_saved"]["md5"])]
    for L in LAGS:
        lg = p2["lags"][str(L)]["legs"]
        key = [t for t in lg if t != "reread" and abs(float(t) / TAU - 1) < 1e-9]
        if len(key) != 1:
            gate("G1.leg_L%d" % L, False, "no leg at tau %g" % TAU)
            continue
        legs[L] = lg[key[0]]
        for nm in ("u6", "gbar6", "gbar200"):
            files.append(("%s_L%d" % (nm, L), legs[L]["saved"][nm]["file"], legs[L]["saved"][nm]["md5"]))
    bad = [n for n, f, m in files if not (os.path.isfile(f) and md5f(f) == m)]
    gate("G1.tensors", not bad, "%d tensors against the md5 in results.json; differing: %s" % (len(files), bad or "none"))
    if failed:
        return stop()
    load = lambda f: {k_: v.to(device=DEV, dtype=F64) for k_, v in torch.load(f).items()}  # noqa: E731
    vec = {n: load(f) for n, f, _ in files}
    d, phi_d = vec["d"], p2["d_saved"]["phi_d"]
    if not p2["d_saved"]["converged"]:
        RES["flags"].append("d (L = 0 reference) not converged in the parent")

    # ---- replay (the parent's path)
    snap = {K, K + 1} | {K - L for L in LAGS}
    snaps, pre, _, _, pool = P.replay(snap, {K}, set(), readings=False)
    tf32 = torch.backends.cuda.matmul.allow_tf32
    torch.backends.cuda.matmul.allow_tf32 = False
    S, info = P.draw_sets([("D", P.SEED_D, A.N)])
    RES["sets"] = info
    th, _, _, _, sinfo = P.soap_call(K, pre, snaps, tf32)
    LD = P.loss_on(th, *S["D"])
    out["soap_call"], out["L_D"] = sinfo, LD
    if not SMOKE:
        rel = abs(LD / REPLAY_TARGET - 1)
        gate("G2.replay", rel <= P.REPLAY_TOL, "L_D %.10f target %.10f rel %.3g (tol %g)" % (LD, REPLAY_TARGET, rel, P.REPLAY_TOL))
    else:
        rel = abs(LD / p2["L0"]["D"] - 1)
        gate("G2.replay", rel <= P.REPLAY_TOL, "L_D %.10f parent smoke %.10f rel %.3g" % (LD, p2["L0"]["D"], rel), gated=False)
    if failed:
        return stop()
    batches = [int(j) for j in p2["gbar"]["batches"]]
    Kmk = int(p2["gbar"]["K"])
    IK = {kk: sum(A.grad_on(th, pool[0][j * ys.B:(j + 1) * ys.B], pool[1][j * ys.B:(j + 1) * ys.B])[kk] for j in batches) / Kmk
          for kk in th}
    gbar = P.to64(IK)
    ng = C.nrm(gbar)
    out["gbar"] = {"K": Kmk, "batches": batches, "norm": ng}
    xD = S["D"][0]
    Gk = lambda v: P.Av(th, xD, v, "G")  # noqa: E731
    gb0 = vec["gbar6_L0"]

    def ehat(u):
        return P.ehat_of(Gk, gb0, u, d, phi_d).get("e_hat")

    Gd = Gk(d)
    phi = C.dot(gb0, d) + 0.5 * C.dot(d, Gd)
    rel = abs(phi / phi_d - 1)
    gate("G3.phi_d", rel <= PHI_TOL, "Phi_1(d) %.10g recorded %.10g rel %.3g" % (phi, phi_d, rel), gated=not SMOKE)

    # ---- per lag: G3, the projector and G4, G5 and u_a, u_b
    keep = {}
    gen = torch.Generator().manual_seed(SEED_G4)
    for L in LAGS:
        t_ = time.time()
        thL = th if L == 0 else P.to64(snaps[K - L])
        GL = lambda v, thL=thL: P.Av(thL, xD, v, "G")  # noqa: E731
        lrec = p2["lags"][str(L)]
        u6, g6, g200 = vec["u6_L%d" % L], vec["gbar6_L%d" % L], vec["gbar200_L%d" % L]
        delta = legs[L]["delta"]
        q = {"L": L, "delta": delta, "lambda_max_recorded": lrec["lambda_max"]}
        out["lags"][str(L)] = q
        proj6 = P.make_project(thL)
        g6new = proj6(gbar)
        rel = C.nrm(A.add(g6new, g6, -1.0)) / ng
        gate("G3.gbar6_L%d" % L, rel <= GBAR_TOL, "|make_project(gbar) - gbar_6| / |gbar| = %.3g (tol %g)" % (rel, GBAR_TOL),
             gated=not SMOKE)
        g_ = torch.Generator(device="cpu").manual_seed(SEED_POW)
        v0 = {kk: torch.randn(w.shape, generator=g_, dtype=F64).to(w.device) for kk, w in g6new.items()}
        lam, hist = C.power_lmax(GL, v0, NPOW)
        q["lambda_max"] = lam
        rel = abs(lam / lrec["lambda_max"] - 1)
        gate("G3.lambda_L%d" % L, rel <= LAM_TOL, "lambda_max %.10g recorded %.10g rel %.3g" % (lam, lrec["lambda_max"], rel),
             gated=not SMOKE)
        e6 = ehat(u6)
        q["e_hat_6"] = e6
        ref = EHAT6[L] if not SMOKE else legs[L]["e_hat"].get("e_hat")
        ok = e6 is not None and ref is not None and abs(e6 - ref) <= EHAT6_TOL
        gate("G3.ehat6_L%d" % L, ok, "e-hat from u_6 %s parent %s (tol %g)" % (e6, ref, EHAT6_TOL), gated=not SMOKE)

        Pr = Projector(thL)
        q["Q"] = {"rank": Pr.rank, "blocks": Pr.info}
        log("L=%d Q: rank %d; %s" % (L, Pr.rank, "; ".join("%s rank %d kept>=%s dropped<=%s" % (
            n, s["rank"], "%.3g" % s["smallest_kept_over_max"] if "smallest_kept_over_max" in s else "-",
            "%.3g" % s["largest_dropped_over_max"] if s.get("largest_dropped_over_max") is not None else "-")
            for n, s in Pr.info.items())))
        a = {kk: torch.randn(w.shape, generator=gen, dtype=F64).to(w.device) for kk, w in th.items()}
        c = {kk: torch.randn(w.shape, generator=gen, dtype=F64).to(w.device) for kk, w in th.items()}
        Pa, Pc = Pr(a), Pr(c)
        idem = C.nrm(A.add(Pr(Pa), Pa, -1.0)) / C.nrm(a)
        sym = abs(C.dot(Pa, c) - C.dot(a, Pc)) / (C.nrm(a) * C.nrm(c))
        gdir = Pr(gbar)
        ngd = C.nrm(gdir)
        lp = C.nrm(A.add(P.lin_proj(gdir), gdir, -1.0)) / ng
        nn = C.nrm(cell(proj6, "nl_null")(gdir)) / ng
        ref_dir = gdir if not SMOKE else Pr(g6)         # smoke: CPU replay differs, gbar_200 and gbar_6 are the parent's
        d200, d6 = C.nrm(A.add(g200, ref_dir, -1.0)) / ng, C.nrm(A.add(g6, ref_dir, -1.0)) / ng
        q["G4"] = {"idempotence": idem, "symmetry": sym, "lin_proj_gdir": lp, "nl_null_gdir": nn, "gbar200_dist": d200,
                   "gbar6_dist": d6}
        gate("G4_L%d" % L, idem <= PROJ_TOL and sym <= PROJ_TOL and lp <= PROJ_TOL and nn <= PROJ_TOL and d200 <= d6 + PROJ_TOL,
             "|P(Pa)-Pa|/|a| %.3g, |<Pa,c>-<a,Pc>|/(|a||c|) %.3g, |lin_proj g - g|/|gbar| %.3g, |nl_null g|/|gbar| %.3g, "
             "|gbar_200 - g|/|gbar| %.6g <= |gbar_6 - g|/|gbar| %.6g (+ %g rounding)%s" % (
                 idem, sym, lp, nn, d200, d6, PROJ_TOL, " [g = P gbar_6 for the last two, smoke]" if SMOKE else ""))

        z = A.add(g6, gdir, -1.0)
        nz = C.nrm(z)
        Gz = GL(z)
        b = C.nrm(Gz) / (delta * ngd)
        negl = nz <= Z_NEGL * C.nrm(g6)
        ub = Pr(u6)
        ua = A.add(u6, z, 1.0 / delta)
        Gub = GL(ub)
        res = A.add(A.add(Gub, ub, delta), gdir)
        rho = C.nrm(res) / ngd
        g5, why5 = g5_rule(b, negl, rho)
        quot = {}
        for nm, n_ in (("P_l_image", Pr.scale_img), ("raw", Pr.scale_raw)):
            quot[nm] = C.nrm(GL(n_)) / (lam * C.nrm(n_))
        uGu_L = C.dot(ub, Gub)
        e_a, e_b = ehat(ua), ehat(ub)
        uGk = P.ehat_of(Gk, gb0, ub, d, phi_d).get("uGku")
        eps = rho * ngd / (2 * math.sqrt(delta) * math.sqrt(uGk)) if uGk and uGk > 0 else None
        q.update({"z_over_gbar6": nz / C.nrm(g6), "b": b, "z_negligible": bool(negl), "rho": rho, "e_hat_a": e_a, "e_hat_b": e_b,
                  "g5_met": g5, "g5_why": why5, "scaling_quotient": quot,
                  "ub_range_quotient": uGu_L / (delta * C.dot(ub, ub)),
                  "guide": {"eps": eps, "bound": eps / (1 - eps) if eps is not None and eps < 1 else None}})
        q["saved"] = {}
        for nm, v in (("gbardir", gdir), ("ub", ub)):
            name = "p7i2m1_%s_L%d" % (nm, L)
            A.save_t(name, v)
            fp = os.path.join(os.environ["YOUT"], "tensors", name + ".pt")
            q["saved"][nm] = {"file": fp, "md5": md5f(fp)}
        keep[L] = {"GL": GL, "Pr": Pr, "ub": ub, "res": Pr(res), "delta": delta}
        log("LAG L=%d: rank Q %d |z|/|gbar_6| %.3g b %.3g%s rho %.3g e-hat_6 %s e-hat_a %s e-hat_b %s guide %s; scaling |G n|/(lam|n|) "
            "P_l %.3g raw %.3g; u_b^T G_L u_b/(delta |u_b|^2) %.3g [%.0fs]" % (
                L, Pr.rank, q["z_over_gbar6"], b, " (z negligible)" if negl else "", rho, e6, e_a, e_b, q["guide"]["bound"],
                quot["P_l_image"], quot["raw"], q["ub_range_quotient"], time.time() - t_))
        log("GATE G5_L%d: %s" % (L, "met" if g5 else "not met: %s (the lag is unresolved)" % "; ".join(why5)))
        A.dump()
    if failed:
        return stop()

    # ---- correction check (L = 0, 5, 10)
    for L in CORR_LAGS:
        kp, q = keep[L], out["lags"][str(L)]
        e, inf, _ = C.cg_damped(kp["GL"], kp["res"], kp["delta"], CORR_TOL, CORR_CAP, deadline=T0 + BUDGET, log=log,
                                tag="correction L=%d" % L)
        uc = A.add(kp["ub"], kp["Pr"](e))
        e_c = ehat(uc)
        q["corr"] = {"stop": inf["stop"], "solve": inf, "e_c": e_c}
        log("CORR L=%d: stop %s iterations %d residual %.3g (true %.3g) e-hat_c %s (e-hat_b %s) [%.0fs]" % (
            L, inf["stop"], inf["iterations"], inf["residual_recursive_final"], inf["residual_true_final"], e_c, q["e_hat_b"],
            inf["seconds"]))
        A.dump()

    # ---- reading
    lags = {L: {"e_b": out["lags"][str(L)]["e_hat_b"], "e_a": out["lags"][str(L)]["e_hat_a"], "g5": out["lags"][str(L)]["g5_met"],
                "g5_why": out["lags"][str(L)]["g5_why"], "corr": out["lags"][str(L)].get("corr"),
                "scaling_quotient": out["lags"][str(L)]["scaling_quotient"]["P_l_image"]} for L in LAGS}
    rd = reading_rule(lags)
    out["reading"] = rd
    if SMOKE:
        log("SMOKE: no e-hat is read from the smoke (rule exercised, not reported): statuses %s" % {
            L: r["status"] for L, r in rd["per_L"].items()})
        return 0
    log("READING admission L = 0: e-hat_b %s -> %s" % (rd["e_hat_b_0"], "admitted" if rd["admitted_L0"] else "not admitted"))
    for L, r in rd["per_L"].items():
        if r["value"] is None:
            log("READING L=%d: unresolved because %s" % (L, "; ".join(r["why"])))
        else:
            log("READING L=%d: %s e-hat %.6g spread %g; %s; 1 seed, 1 state, preliminary" % (
                L, r["status"], r["value"], r["spread"], r["label_0.2"]))
        if r["cg_null_residual_over_delta"]:
            log("READING L=%d: |e-hat_a - e-hat_b| = %.4g > %g: the CG null residual over delta; e-hat_b is the value read" % (
                L, r["abs_ea_minus_eb"], AB_TOL))
    fmt = lambda v: "none" if v is None else "%.6g" % v  # noqa: E731
    for L in (5, 10, 30):                                  # the PREDICT keys: the number is the last thing on the line
        log("READING P7I2M1_E%d = %s" % (L, fmt(rd["per_L"][L]["value"])))
    log("READING P7I2M1_DAB10 = %s" % fmt(rd["per_L"][10]["abs_ea_minus_eb"]))
    log("READING d's low bias of e-hat ~%g-%g (d is the L = 0 undamped solve to residual 0.05)" % D_BIAS)
    return 0


if __name__ == "__main__":
    sys.exit(main())
