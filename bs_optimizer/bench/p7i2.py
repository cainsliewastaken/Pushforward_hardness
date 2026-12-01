#!/usr/bin/env python
"""p7i2.py -- P7i2 rev 1.4, Method step 2 (contract active/inbox/2026-11-30_1845_active-admin_P7i2-lag-convergence-why-rev1.4.md,
md5 76185804e19107e0f14aac2bcd3a6da7; CONSOLIDATED ALL_FOUR_PASS, gates/notes/P7i2_active.md).  MEASURE-ONLY, CE, seed 5.

At k = 500 (SOAP CE rate 0.025, seed 5, K 600: the F20 / P7 replay), with gbar = item 2's chosen memory direction (m-K;
results.json item2/<k>/gbar and dirs/m-K: K, batches), for L in {0, 5, 10, 30} on theta_{k-L}:
  (i)   delta = tau * lambda_max(G_{k-L}) (30 power iterations on Av(.., "G"), the CE GN G = Psi^T H_l Psi / n on set D);
        u_L(delta) = -(G_{k-L} + delta I)^{-1} gbar_L by CG (p7i2_cg.cg_damped), gbar_L = gbar projected for theta_{k-L} (E9:
        a1late.make_project, 6 rounds).
  (ii)  stop: relative residual <= tol = 1e-4; cap 5000 at tau in {1e-4, 1e-6}; a cap-set leg is unresolved.  Convergence
        detector at tau = 1e-6, L = 0 and 10: the same CG continued to tol/10 (cap 6500), |delta e-hat| <= 0.01, else the tol
        readings are unresolved and the tol/10 values are read.  Per (L, tau): iterations, final relative residual (recursive
        and true), stop, f_delta = ||delta u|| / ||gbar_L||, and tm5's guide bound |delta e-hat| <= eps/(1 - eps),
        eps = r ||gbar_L|| / (2 sqrt(delta) ||u||_{G_k}) (a record; decides nothing).
  (iii) e-hat(L, tau) of u_L(delta) by E11 in the G_k-norm (a1late.ehat_of), d = the L = 0 solve to 0.05 residual (a1late.cg_r5,
        cap 2000, undamped: rev 5.1's reference arithmetic), so e-hat <= the true value (E11 item 4); e-hat(0, tau) printed as the
        tau baseline; r(L, tau) on F (a1late.corner, paired per sequence, L = 0 at the same tau as control).
  (iv)  projection depth: the symmetry-null part of gbar after 6, 20, 50 lin_proj / nl_null rounds; f_delta at 20 and 50 rounds
        from the 6-round solve by the null-shift identity (p7i2_cg.f_delta_null_shift), with null(G_{k-L}) checked.
Reading (contract Method 3): the side of 0.2 for e-hat(L) is decided on tau in {1e-4, 1e-6} only, both legs resolved and on the
same side, else unresolved; W12 (P7i2_active.md CARRY-TO-RUN-NOTE, judged by the theory row): if e-hat(0, tau) > 0.05 the side
is unresolved at that tau.  Solver class: (a) if 6 -> 50 rounds lower f_delta(1e-6) by >= 2x; else (b) if f_delta(1e-6) /
f_delta(1e-4) is within 1.25x; near-null if it rises by more; constants 2x, 1.25x, 6/20/50 are disclosed design constants, the
class is conditional on them.  Order (Cost): L = 0, then L = 10, 5 at tau 1e-6, their tau 1e-4 legs, the two re-reads, L = 30
last; at the 60-min lane limit the remaining legs stop, recorded "timeout, unresolved".
Labels: 1 seed (5), CE, one state (k = 500), preliminary; u_L(delta) is a stand-in (CHARTER L393: never the theory's kernel);
delta and tol are truncation parameters; conditional on the fixed gbar (set D) and k = 500.
Env (required): YOUT YIN YRESMD5 YDEV YLOSS=ce YSEED=5 Y7I2JSON (item 2's rev-5.1 results.json, md5 31fc66ff...).
Env (smoke only, YN <= 64): Y7K Y7LAGS Y7TAUS Y7TOL Y7CAP Y7RECAP Y7REREAD Y7POWER Y7BUDGET Y7DREF_TOL Y7DREF_CAP.
"""
import hashlib
import json
import math
import os
import sys
import time

HERE = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, HERE)                 # r16 (cam fix 1): installed, HERE is the bench; no YBENCH, no second path line
for _v in ("YOUT", "YIN", "YRESMD5", "YDEV", "Y7I2JSON"):
    if _v not in os.environ:
        sys.exit("p7i2.py: %s must be set" % _v)
os.environ["YITEM"] = "1"            # a1late.py needs YITEM at import; only its functions are used here (its main() never runs)
os.environ["YCGTOL"], os.environ["YCGMAX"] = os.environ.get("Y7DREF_TOL", "0.05"), os.environ.get("Y7DREF_CAP", "2000")
os.makedirs(os.path.join(os.environ["YOUT"], "tensors"), exist_ok=True)
import torch  # noqa: E402
import a1late as P  # noqa: E402  (operator Av, replay, soap_call, make_project, cg_r5, ehat_of, corner, r_of, draw_sets)
import p7i2_cg as C  # noqa: E402
A, ys, log, RES, F64 = P.A, P.ys, P.log, P.RES, P.F64

CON = "P7i2 rev 1.4 76185804e19107e0f14aac2bcd3a6da7"
I2MD5 = "31fc66ff91b8599772bb9f80f53b77d4"
E = A.E
ints = lambda s: [int(v) for v in s.replace(",", " ").split()]  # noqa: E731
flts = lambda s: [float(v) for v in s.replace(",", " ").split()]  # noqa: E731
SMOKE = A.SMOKE
K = int(E("Y7K", "500"))
LAGS = ints(E("Y7LAGS", "0 5 10 30"))
TAUS = flts(E("Y7TAUS", "1e-6 1e-4"))                  # tau = 1e-6 primary (contract 2(ii))
TOL = float(E("Y7TOL", "1e-4"))
CAP = int(E("Y7CAP", "5000"))
RECAP = int(E("Y7RECAP", "6500"))
REREAD = ints(E("Y7REREAD", "0 10"))                   # convergence detector at tau = 1e-6 (contract: L = 0 and 10; W11 below)
NPOW = int(E("Y7POWER", "30"))
BUDGET = float(E("Y7BUDGET", "3600"))                  # the 60-min lane limit, from the script's start
ROUNDS = (6, 20, 50)                                   # projection depths [disclosed design constants]
DET_TOL = 0.01                                         # convergence detector |delta e-hat| <= 0.01 (contract)
SIDE = 0.2                                             # P7 rev 5.1's interim threshold, disclosed, not derived (contract)
W12_E0 = 0.05                                          # W12: e-hat(0, tau) > 0.05 -> side unresolved at that tau
CLS_A, CLS_B = 2.0, 1.25                               # class constants [disclosed design constants]
CLS_KAPPA = 3.0                                        # C-T1 (tm5 ruling (1), W13): near-null iff kappa*rho_tau <= q < 1/CLS_B,
                                                       # q = f_delta(tau_lo)/f_delta(tau_hi), rho_tau = tau_lo/tau_hi [disclosed design constant]
NS_READ = 0.1                                          # C-T2 (tm5 ruling (2)): f_delta at 20/50 rounds is read only if the
                                                       # null-shift error bound (nc/tau) ||z||/||gbar_r|| <= 0.1 f_delta [disclosed]
NULL_TOL = 1e-6                                        # (logged only since C-T2) null-shift hypothesis check: ||G z|| / (lam_max ||z||) <= 1e-6 [disclosed
                                                       # numerical tolerance; above it f_delta at 20/50 rounds is not read] ...
Z_NEGL = 1e-9                                          # ... unless ||z|| <= 1e-9 ||gbar_L|| (z negligible: the ratio is rounding
                                                       # noise and f_delta is unchanged to 1e-9) [disclosed numerical tolerance]
SEED_POW = 31091                                       # power-iteration start vector [disclosed choice]
WANT = {"K": 500, "LAGS": [0, 5, 10, 30], "TAUS": [1e-6, 1e-4], "TOL": 1e-4, "CAP": 5000, "RECAP": 6500, "REREAD": [0, 10],
        "NPOW": 30, "BUDGET": 3600.0, "DREF": (0.05, 2000), "N": 1024, "NA": 1024, "NF": 2048}
HAVE = {"K": K, "LAGS": LAGS, "TAUS": TAUS, "TOL": TOL, "CAP": CAP, "RECAP": RECAP, "REREAD": REREAD, "NPOW": NPOW,
        "BUDGET": BUDGET, "DREF": (P.CG_TOL, P.CG_MAX), "N": A.N, "NA": P.NA, "NF": A.NF}
if not SMOKE and HAVE != WANT:
    sys.exit("p7i2.py: the full run needs the contract's constants: %s, got %s" % (WANT, HAVE))
if LAGS[0] != 0:
    sys.exit("p7i2.py: Y7LAGS must start with 0 (the control and d)")
LAB = ("1 seed (5), CE, one state (k = %d), preliminary; u_L(delta) = -(G_{k-L} + delta I)^{-1} gbar_L is a stand-in (CHARTER L393: "
       "never the theory's kernel); delta = tau lambda_max and tol are truncation parameters; conditional on the fixed gbar "
       "(m-K on set D) and on k = %d" % (K, K))
LAB_EHAT = ("e-hat(L, tau) = E11 in the G_k-norm against d = the L = 0 undamped CG solve to relative residual 0.05 (cap 2000), so "
            "e-hat <= the true value (E11 item 4); a1late.ehat_of")
LAB_GUIDE = "tm5's guide bound |delta e-hat| <= eps/(1 - eps), eps = r ||gbar_L|| / (2 sqrt(delta) ||u||_{G_k}): a record, decides nothing"
LAB_DET = ("convergence detector (W8): the tol/10 re-read is ~0.9x the error at tol under geometric convergence in the "
           "(G_L + delta I)-norm, not a bound in the G_k-norm")
LAB_W11 = "W11: L = 5 counts as resolved on its tol stop alone (round 4: tol 1e-4 moved e-hat by <= 1e-4 in the toy)"
LAB_W10 = ("W10: cap 5000 is above the toy counts (1872-3406); the worst-case CG bound in the residual norm is ~8.4e3 (energy "
           "norm ~5.0e3), so a cap-set leg is possible and is read as unresolved")
T0 = time.time()
DEADLINE = T0 + BUDGET
CON_FLAGS = []


def md5f(p):
    h = hashlib.md5()
    with open(p, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def gnorm(g):
    return A.norm(g)


def main():
    import signal
    signal.signal(signal.SIGTERM, A.on_term)
    A.KEYS = list(ys.init(ys.SEED).keys())
    RES.update({"script": "p7i2.py", "contract": CON, "labels": LAB, "item": "P7i2 step 2", "complete": False})
    for k_ in ("errata", "contract_rev3_still_signed"):
        RES.pop(k_, None)
    RES["settings"] = dict(HAVE, DREF=list(HAVE["DREF"]), smoke=SMOKE, device=P.DEV, torch=torch.__version__,
                           ROUNDS=list(ROUNDS), DET_TOL=DET_TOL, SIDE=SIDE, W12_E0=W12_E0, CLS_A=CLS_A, CLS_B=CLS_B,
                           NULL_TOL=NULL_TOL, CLS_KAPPA=CLS_KAPPA, NS_READ=NS_READ, Z_NEGL=Z_NEGL, SEED_POW=SEED_POW, seeds={"D": P.SEED_D, "F": P.SEED_F, "A": P.SEED_A})
    RES["labels_p7i2"] = {"run": LAB, "e_hat": LAB_EHAT, "guide": LAB_GUIDE, "detector": LAB_DET, "W11": LAB_W11, "W10": LAB_W10}
    RES["imports_start"] = A.imported_md5s()
    RES["staged_md5"] = {f: md5f(os.path.join(HERE, f)) for f in ("p7i2.py", "p7i2_cg.py")}
    for f_, h_ in sorted(list(RES["imports_start"].items()) + [(os.path.join(HERE, f), h) for f, h in RES["staged_md5"].items()]):
        log("import md5 %s  %s" % (h_, f_))
    log("p7i2 (%s): k=%d lags %s taus %s tol %g cap %d re-read %s cap %d at tau 1e-6; d tol %g cap %d; budget %.0fs; smoke=%s dev=%s"
        % (CON, K, LAGS, TAUS, TOL, CAP, REREAD, RECAP, P.CG_TOL, P.CG_MAX, BUDGET, SMOKE, P.DEV))
    try:
        run()
        bad = P.check_finite({k: RES[k] for k in ("p7i2",) if k in RES})
        RES["nonfinite_paths"] = bad
        if bad:
            RES["flags"].append("NON-FINITE values at %d paths (%s)" % (len(bad), P.NONFINITE))
            log("INVESTIGATE: non-finite values at %d paths: %s" % (len(bad), bad[:8]))
        RES["complete"] = True
    finally:
        RES["imports_end"] = A.imported_md5s()
        if RES["imports_end"] != RES["imports_start"]:
            RES["flags"].append("IMPORTS CHANGED during the run")
        RES["G_products_rows"] = P.CNTX["gprod_rows"]
        RES["flops_G_products"] = 3 * P.FT * P.CNTX["gprod_rows"]
        RES["wall_s"] = time.time() - T0
        A.dump()
        log("P7I2 DONE %.0fs complete=%s flags=%s G-product flops %.3g" % (time.time() - T0, RES["complete"],
                                                                             RES["flags"] or "none", RES["flops_G_products"]))
    return 7 if "IMPORTS CHANGED during the run" in RES["flags"] else 0


def run():
    i2 = None
    if os.path.isfile(os.environ["Y7I2JSON"]):
        got = md5f(os.environ["Y7I2JSON"])
        if not SMOKE and got != I2MD5:
            raise SystemExit("ABORT: Y7I2JSON md5 %s is not %s" % (got, I2MD5))
        i2 = json.load(open(os.environ["Y7I2JSON"]))["item2"]
    elif not SMOKE:
        raise SystemExit("ABORT: Y7I2JSON missing")
    r2 = (i2 or {}).get(str(K))
    if r2 is not None:
        if r2["gbar"]["chosen"] != "m-K":
            raise SystemExit("ABORT: item 2's gbar at k=%d is %s, the contract fixes m-K" % (K, r2["gbar"]["chosen"]))
        Kmk, batches = int(r2["dirs"]["m-K"]["K"]), [int(j) for j in r2["dirs"]["m-K"]["batches"]]
    else:
        Kmk, batches = 1, [K]
        RES["flags"].append("k=%d not in item 2's results: gbar = m-K with K = 1 at batch k (smoke only)" % K)
    snap = {K, K + 1} | {K - L for L in LAGS}
    t_r = time.time()
    snaps, pre, _, _, pool = P.replay(snap, {K}, set(), readings=False)
    tf32 = torch.backends.cuda.matmul.allow_tf32
    torch.backends.cuda.matmul.allow_tf32 = False                     # as item2r5 (a1late.py L1411-1412)
    S, info = P.draw_sets([("D", P.SEED_D, A.N), ("F", P.SEED_F, A.NF), ("A", P.SEED_A, P.NA)])
    RES["sets"] = info
    th, dS, m, Pc, sinfo = P.soap_call(K, pre, snaps, tf32)
    L0 = {nm: P.loss_on(th, *S[nm]) for nm in ("D", "A", "F")}
    F0 = P.seq_losses(th, *S["F"])
    out = {"k": K, "soap_call": sinfo, "L0": L0, "replay_s": time.time() - t_r}
    RES["p7i2"] = out
    full = (A.N == 1024 and P.NA == 1024 and A.NF == 2048)
    if r2 is not None and full:
        rel = abs(L0["D"] / r2["L0"]["D"] - 1)
        out["replay_check"] = {"item2_L0_D": r2["L0"]["D"], "rel": rel, "tol": P.REPLAY_TOL}
        if rel > P.REPLAY_TOL:
            A.dump()
            raise SystemExit("REPLAY MISMATCH k=%d: L_D %.10f item 2 %.10f rel %.3g > %g" % (K, L0["D"], r2["L0"]["D"], rel, P.REPLAY_TOL))
        log("REPLAY OK k=%d: L_D %.10f item 2 %.10f rel %.3g (tol %g)" % (K, L0["D"], r2["L0"]["D"], rel, P.REPLAY_TOL))
    else:
        out["replay_check"] = "not applied (smoke sizes or k not in item 2's results)"
        log("REPLAY CHECK not applied (smoke)")
    # gbar = m-K: the mean of the batch gradients of SOAP's batches `batches` at theta_k (a1late.py L1450-1451)
    IK = {kk: sum(A.grad_on(th, pool[0][j * ys.B:(j + 1) * ys.B], pool[1][j * ys.B:(j + 1) * ys.B])[kk] for j in batches) / Kmk
          for kk in th}
    gbar = P.to64(IK)
    nPIK = gnorm(Pc(IK))
    out["gbar"] = {"chosen": "m-K", "K": Kmk, "batches": batches, "norm": gnorm(gbar), "norm_P_IK": nPIK}
    if r2 is not None and full:
        want = r2["dirs"]["m-K"]["norm_u"]
        relg = abs(nPIK / want - 1)
        out["gbar"]["check"] = {"item2_norm_P_IK": want, "rel": relg, "tol": P.REPLAY_TOL}
        if relg > P.REPLAY_TOL:
            A.dump()
            raise SystemExit("GBAR MISMATCH k=%d: |P(IK)| %.12g item 2 %.12g rel %.3g" % (K, nPIK, want, relg))
        log("GBAR OK k=%d: m-K K=%d batches %s |P(IK)| %.12g item 2 %.12g rel %.3g" % (K, Kmk, batches, nPIK, want, relg))
    else:
        log("GBAR CHECK not applied (smoke): m-K K=%d batches %s |gbar| %.6g" % (Kmk, batches, gnorm(gbar)))
    xD = S["D"][0]
    Gk = lambda v: P.Av(th, xD, v, "G")  # noqa: E731
    # reference d: the L = 0 undamped solve to 0.05 (rev 5.1's arithmetic; E11 item 4)
    proj_k = P.make_project(th)
    gb0 = proj_k(gbar)
    t_d = time.time()
    sol_d, keep_d = P.cg_r5(th, xD, gb0, "k=%d d (L=0, undamped, tol %g)" % (K, P.CG_TOL))
    d = keep_d[sol_d["iterations"]]
    phi_d = sol_d["kept"][str(sol_d["iterations"])]["Phi1_own"]
    out["d"] = {k_: v for k_, v in sol_d.items()}
    out["d"]["seconds"] = time.time() - t_d
    log("d: %d iterations, stop %s, converged %s, true residual %.4g, Phi_1(d) %.6e [%.0fs]" % (
        sol_d["iterations"], sol_d["stop"], sol_d["converged"], sol_d["kept"][str(sol_d["iterations"])]["true_residual"], phi_d,
        time.time() - t_d))
    if not sol_d["converged"]:
        RES["flags"].append("d (L = 0 reference) not converged: every e-hat is unresolved")
    # per-L operator data (lazy)
    per = {}

    def ldata(L):
        if L in per:
            return per[L]
        thL = th if L == 0 else P.to64(snaps[K - L])
        prj = proj_k if L == 0 else P.make_project(thL)
        gp = gb0 if L == 0 else prj(gbar)
        GL = lambda v: P.Av(thL, xD, v, "G")  # noqa: E731
        g = torch.Generator(device="cpu").manual_seed(SEED_POW)
        v0 = {kk: torch.randn(w.shape, generator=g, dtype=F64).to(w.device) for kk, w in gp.items()}
        t_ = time.time()
        lam, hist = C.power_lmax(GL, v0, NPOW)
        rec = {"L": L, "theta": "k-L = %d" % (K - L), "lambda_max": lam, "power_hist_last3": hist[-3:], "power_iterations": NPOW,
               "E9_P_null_gbar_rel": gnorm(A.add(gbar, gp, -1.0)) / gnorm(gbar), "norm_gbar_L": gnorm(gp),
               "power_s": time.time() - t_}
        # (iv) projection depth: 6 (= gp), 20, 50 rounds; what one more round still removes at 50
        gr = {6: gp, 20: prj(gbar, rounds=20), 50: prj(gbar, rounds=50)}
        g51 = prj(gr[50], rounds=1)
        rec["projection_depth"] = {
            "sym_null_6_minus_50_rel": gnorm(A.add(gr[6], gr[50], -1.0)) / gnorm(gbar),
            "sym_null_20_minus_50_rel": gnorm(A.add(gr[20], gr[50], -1.0)) / gnorm(gbar),
            "one_more_round_at_50_rel": gnorm(A.add(gr[50], g51, -1.0)) / gnorm(gbar),
            "label": "symmetry-null part of gbar left after r rounds, read as its distance to the 50-round projection "
                     "(and what a 51st round still removes), relative to |gbar|"}
        nc = {}
        for r_ in (20, 50):
            z = A.add(gr[6], gr[r_], -1.0)
            nz = gnorm(z)
            nc[r_] = gnorm(GL(z)) / (lam * nz) if nz > 0 else 0.0
            nc["z%d_rel" % r_] = nz / gnorm(gp)
        rec["null_check_G_z_rel"] = nc
        log("L=%d: lambda_max %.6e (power %d, last %s) E9 %.4g |gbar_L| %.6e; depth 6-50 %.3g 20-50 %.3g 50-51 %.3g; null check "
            "20 %.3g 50 %.3g [%.0fs]" % (L, lam, NPOW, ["%.6e" % x for x in hist[-3:]], rec["E9_P_null_gbar_rel"], rec["norm_gbar_L"],
                                         rec["projection_depth"]["sym_null_6_minus_50_rel"],
                                         rec["projection_depth"]["sym_null_20_minus_50_rel"],
                                         rec["projection_depth"]["one_more_round_at_50_rel"], nc[20], nc[50], time.time() - t_))
        per[L] = {"thL": thL, "gp": gp, "gr": gr, "GL": GL, "lam": lam, "rec": rec, "legs": {}, "states": {}, "seqs": {}}
        return per[L]

    def ehat(u):
        return P.ehat_of(Gk, gb0, u, d, phi_d)

    def leg(L, tau):
        pdL = ldata(L)
        delta = tau * pdL["lam"]
        tag = "L=%d tau=%g" % (L, tau)
        tl = time.time()
        u, inf, st = C.cg_damped(pdL["GL"], pdL["gp"], delta, TOL, CAP, deadline=DEADLINE, log=log, tag=tag)
        if tau == min(TAUS) and L in REREAD:
            pdL["states"][tau] = st                                    # resumed by the convergence detector
        rec = {"L": L, "tau": tau, "delta": delta, "solve": inf, "f_delta": C.f_delta(u, delta, pdL["gp"])}
        rec["resolved_solve"] = inf["stop"] == "tol"
        if inf["stop"] == "timeout":
            rec["note"] = "timeout, unresolved (60-min lane limit)"
        if inf["stop"] == "tol" and inf["residual_true_final"] > TOL:
            RES["flags"].append("%s: true residual %.3g > tol %g at the recursive stop (logged)" % (tag, inf["residual_true_final"], TOL))
        eh = ehat(u)
        rec["e_hat"] = eh
        uG = eh.get("uGku", float("nan"))
        eps = inf["residual_true_final"] * pdL["rec"]["norm_gbar_L"] / (2 * math.sqrt(delta) * math.sqrt(uG)) if uG > 0 else None
        rec["guide"] = {"eps": eps, "bound": eps / (1 - eps) if (eps is not None and eps < 1) else None,
                        "label": LAB_GUIDE + " (None: eps >= 1 or u^T G_k u <= 0, no bound)"}
        if tau == min(TAUS):                                          # (iv) f_delta at 20 and 50 rounds, null-shift identity
            fr, fb = {}, {}
            for r_ in (20, 50):
                ncr = pdL["rec"]["null_check_G_z_rel"]
                fval = C.f_delta_null_shift(u, delta, pdL["gp"], pdL["gr"][r_])
                # C-T2: |delta f| <= ||G z||/(delta ||gbar_r||) = (nc/tau) ||z||/||gbar_r||  (tm5 ruling (2))
                zr = ncr["z%d_rel" % r_] * C.nrm(pdL["gp"]) / C.nrm(pdL["gr"][r_])
                bnd = (ncr[r_] / tau) * zr
                fb[r_] = {"f_shift": fval, "bound": bnd, "nc": ncr[r_], "z_over_gbar_r": zr}
                ok = ncr["z%d_rel" % r_] <= Z_NEGL or (fval is not None and bnd <= NS_READ * fval)
                fr[r_] = fval if ok else None
                log("NULLSHIFT %s r=%d: f %.6g bound (nc/tau)|z|/|gbar_r| %.3g (nc %.3g, |z|/|gbar_r| %.3g) -> %s" % (
                    tag, r_, fval, bnd, ncr[r_], zr, "read" if ok else "not read (bound > %g f)" % NS_READ))
            rec["f_delta_rounds"] = {"6": rec["f_delta"], "20": fr[20], "50": fr[50], "bounds": fb,
                                     "rule": "null-shift identity from the 6-round solve (C-T2): read only where the bound "
                                             "(nc/tau)||z||/||gbar_r|| <= %g f_delta, or ||z|| <= %g ||gbar_L||; else None"
                                             % (NS_READ, Z_NEGL)}
        # r(L, tau) on F: corner as rev 5.1 (caps 32, 24; refine), paired against L = 0 at the same tau
        if time.time() < DEADLINE and inf["stop"] != "timeout":
            c, sq = P.corner("p7i2 %s" % tag, th, u, S, L0, F0, refine=True, extra={"label": LAB, "L": L, "tau": tau})
            rec["scored"] = c
            pdL["seqs"][tau] = sq
            for cap, v in sq.items():
                A.save_t("p7i2_dseqF_L%d_tau%g_c%d" % (L, tau, cap), {"dseq": v})
            s0 = per[0]["seqs"].get(tau) if 0 in per else None
            if L > 0 and s0:
                for cap in (32, 24):
                    if cap in sq and cap in s0:
                        rec["r_c%d" % cap] = P.r_of(sq[cap], s0[cap])
        else:
            rec["scored"] = "not scored (timeout)"
        rec["seconds"] = time.time() - tl
        pdL["legs"][tau] = rec
        rc = rec.get("r_c32")
        log("LEG %s: stop %s it %d r_rec %.3g r_true %.3g f_delta %.4g e-hat %s (e %s) guide %s r(F,c32) %s resolved_solve %s [%.0fs]" % (
            tag, inf["stop"], inf["iterations"], inf["residual_recursive_final"], inf["residual_true_final"], rec["f_delta"],
            eh.get("e_hat"), eh.get("e"), rec["guide"]["bound"], ("%.4g q05 %.4g q95 %.4g" % (rc["r"], rc["r_q05"], rc["r_q95"])) if rc else None,
            rec["resolved_solve"], rec["seconds"]))
        return rec

    def reread(L):
        tau = min(TAUS)
        pdL = per.get(L)
        if pdL is None or tau not in pdL["states"]:
            return None
        delta = tau * pdL["lam"]
        tag = "L=%d tau=%g re-read tol/10" % (L, tau)
        tl = time.time()
        u, inf, _ = C.cg_damped(pdL["GL"], pdL["gp"], delta, TOL / 10, RECAP, deadline=DEADLINE, state=pdL["states"][tau],
                                log=log, tag=tag)
        rec = {"L": L, "tau": tau, "delta": delta, "solve": inf, "f_delta": C.f_delta(u, delta, pdL["gp"]), "e_hat": ehat(u),
               "label": LAB_DET}
        e1, e0 = rec["e_hat"].get("e_hat"), pdL["legs"][tau]["e_hat"].get("e_hat")
        rec["delta_e_hat"] = abs(e1 - e0) if (e1 is not None and e0 is not None) else None
        rec["resolved_solve"] = inf["stop"] == "tol"
        rec["detector_pass"] = bool(rec["resolved_solve"] and pdL["legs"][tau]["resolved_solve"] and rec["delta_e_hat"] is not None
                                    and rec["delta_e_hat"] <= DET_TOL)
        rec["seconds"] = time.time() - tl
        pdL["legs"]["reread"] = rec
        log("REREAD %s: stop %s it %d r_true %.3g e-hat %s (tol: %s) |delta| %s detector %s [%.0fs]" % (
            tag, inf["stop"], inf["iterations"], inf["residual_true_final"], e1, e0, rec["delta_e_hat"],
            "PASS" if rec["detector_pass"] else "FAIL", rec["seconds"]))
        return rec

    # the contract's order: L = 0, L = 10, L = 5 at tau 1e-6; their tau 1e-4 legs; the re-reads; L = 30 last
    lo, hi = min(TAUS), max(TAUS)
    dec = [L for L in (10, 5) if L in LAGS] + [L for L in LAGS if L not in (0, 5, 10, 30)]
    last = [L for L in LAGS if L == 30]
    plan = [("leg", 0, lo)] + [("leg", L, lo) for L in dec] + [("leg", 0, hi)] + [("leg", L, hi) for L in dec] + \
           [("reread", L, lo) for L in REREAD if L in LAGS] + [("leg", L, t) for L in last for t in (lo, hi)]
    out["plan"] = ["%s L=%d tau=%g" % p_ for p_ in plan]
    log("plan: %s" % out["plan"])
    cut = []
    for kind, L, tau in plan:
        if time.time() > DEADLINE:
            cut.append("%s L=%d tau=%g" % (kind, L, tau))
            continue
        if kind == "leg":
            leg(L, tau)
        else:
            reread(L)
        out["lags"] = {str(L_): dict(v["rec"], legs={str(t): {kk: vv for kk, vv in r.items()} for t, r in v["legs"].items()})
                       for L_, v in per.items()}
        A.dump()
    out["cut_at_lane_limit"] = cut
    if cut:
        RES["flags"].append("lane limit (%.0fs) reached: %s recorded 'timeout, unresolved'" % (BUDGET, cut))
        log("TIMEOUT at the lane limit: %s (timeout, unresolved)" % cut)
    # reading (contract Method 3)
    reading = {}
    e0 = {t: per[0]["legs"].get(t, {}).get("e_hat", {}).get("e_hat") if 0 in per else None for t in (lo, hi)}
    det0 = per[0]["legs"].get("reread", {}).get("detector_pass") if 0 in per else None
    for L in [L_ for L_ in LAGS if L_ > 0]:
        rr = {"tau": {}}
        pdL = per.get(L)
        for t in (lo, hi):
            lg = pdL["legs"].get(t) if pdL else None
            why = []
            val = None
            if lg is None:
                why.append("not run (timeout, unresolved)")
            else:
                val = lg["e_hat"].get("e_hat")
                if not lg["resolved_solve"]:
                    why.append("u_L solve %s (unresolved)" % lg["solve"]["stop"])
                if t == lo and L in REREAD:
                    rd = pdL["legs"].get("reread")
                    if rd is None:
                        why.append("convergence detector not run")
                    elif not rd["detector_pass"]:
                        if rd["resolved_solve"]:
                            val = rd["e_hat"].get("e_hat")
                            why = [w for w in why if not w.startswith("u_L solve")]
                            rr["read_tol10"] = True
                        else:
                            why.append("detector failed and the tol/10 leg is %s" % rd["solve"]["stop"])
            if not sol_d["converged"]:
                why.append("d not converged")
            if t == lo and 0 in REREAD and det0 is False:
                why.append("L = 0 detector failed")
            if e0.get(t) is None:
                why.append("e-hat(0, tau) not available")
            elif e0[t] > W12_E0:
                why.append("W12: e-hat(0, tau) = %.3g > %g" % (e0[t], W12_E0))
            if val is None:
                why.append("e-hat not computed (H3 failed or not run)")
            rr["tau"][str(t)] = {"e_hat": val, "e_hat_0": e0.get(t), "side": None if (why or val is None) else
                                 ("above" if val >= SIDE else "below"), "not_resolved_because": why}
        sides = [rr["tau"][str(t)]["side"] for t in (lo, hi)]
        rr["side_of_0.2"] = sides[0] if (sides[0] is not None and sides[0] == sides[1]) else "unresolved"
        if rr["side_of_0.2"] == "unresolved" and None not in sides:
            rr["note"] = "the two tau legs disagree"
        # solver class
        cls, cwhy = None, []
        lgl, lgh = (pdL["legs"].get(lo), pdL["legs"].get(hi)) if pdL else (None, None)
        if lgl is None or lgh is None or not (lgl["resolved_solve"] and lgh["resolved_solve"]):
            cwhy.append("a tau leg is unresolved or not run")
        else:
            f6, f50 = lgl["f_delta_rounds"]["6"], lgl["f_delta_rounds"]["50"]
            fl, fh = lgl["f_delta"], lgh["f_delta"]
            rr["f"] = {"f_lo_6": f6, "f_lo_50": f50, "f_hi_6": fh, "ratio_6_over_50": (f6 / f50) if f50 else None,
                       "ratio_lo_over_hi": fl / fh if fh > 0 else None}
            if f50 is not None and f50 > 0 and f6 / f50 >= CLS_A:
                cls = "(a) symmetry-null parts after the E9 projection"
            elif f50 is None:
                cwhy.append("f_delta at 50 rounds not read (null-shift bound > %g f_delta, C-T2)" % NS_READ)
            if cls is None and fh > 0:
                q = fl / fh                                     # C-T1 / W13: q = f_delta(tau_lo) / f_delta(tau_hi) <= 1
                rho = lo / hi
                kq, thr = C.classify_q(q, lo, hi, CLS_B, CLS_KAPPA)
                rr["f"]["q"], rr["f"]["kappa_rho_tau"] = q, thr
                cls = {"b": "(b) components outside range(G_{k-L}) (q %.4g >= %.3g)" % (q, 1 / CLS_B),
                       "near-null": "near-null spectrum (%.3g <= q %.4g < %.3g; kappa = %g x rho_tau %.3g, disclosed)"
                                    % (thr, q, 1 / CLS_B, CLS_KAPPA, rho),
                       "range-dominated": "range-dominated (q %.4g < kappa rho_tau = %.3g)" % (q, thr)}[kq]
        rr["solver_class"] = cls or "unresolved"
        rr["solver_class_why"] = cwhy
        rr["solver_class_label"] = "two tau: coarser than three; nothing decision-bearing reads it; conditional on 2x, 1.25x (0.8), kappa 3, 6/20/50 (C-T1, W13)"
        reading[str(L)] = rr
        log("SIDE L=%d: %s (tau %g: e-hat %s side %s %s; tau %g: e-hat %s side %s %s) | CLASS %s %s" % (
            L, rr["side_of_0.2"], lo, rr["tau"][str(lo)]["e_hat"], rr["tau"][str(lo)]["side"], rr["tau"][str(lo)]["not_resolved_because"],
            hi, rr["tau"][str(hi)]["e_hat"], rr["tau"][str(hi)]["side"], rr["tau"][str(hi)]["not_resolved_because"],
            rr["solver_class"], cwhy))
    out["reading"] = reading
    out["e_hat_0"] = {str(t): v for t, v in e0.items()}
    out["labels"] = {"W11": LAB_W11, "W10": LAB_W10, "e_hat": LAB_EHAT}
    log("e-hat(0, tau) baseline: %s; %s" % (out["e_hat_0"], LAB_W11))
    A.dump()


if __name__ == "__main__":
    sys.exit(main())
