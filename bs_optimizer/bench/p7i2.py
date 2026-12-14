#!/usr/bin/env python
"""p7i2.py -- P7i2 (contract active/inbox/2026-12-14_P7i2.md, md5 c05bfb437d1fe98536ce62d2a5d1f0bf).  MEASURE-ONLY, CE, seed 5.
From installed code_r17: the state, solves, caps, lags, detector and d are unchanged; new are the projection ladder, its
guard, the saved vectors and the reading rule.  k = 500 is NOT re-read (the contract fixes K = 400 for a full run).

At k = 400 (SOAP CE rate 0.025, seed 5, K 600: the F20 / P7 replay), with gbar = item 2's m-K at k = 400 (results.json
item2/400: K = 1, batches [400]), for L in the label's lags on theta_{k-L}:
  (i)   delta = tau * lambda_max(G_{k-L}) (30 power iterations); u_6(delta) = -(G_{k-L} + delta I)^{-1} gbar_6 by CG
        (p7i2_cg.cg_damped), gbar_6 = gbar projected for theta_{k-L} (E9, 6 rounds).  Stop: relative residual <= 1e-4;
        caps 5000 at tau = 1e-6 (label t6), 9000 at tau = 3e-7 (label t3); a cap-set leg is unresolved.
  (ii)  label t6: tau = 1e-6, L = 0, 10, 5, then the convergence detector (tol/10, cap 6500, |delta e-hat| <= 0.01) at
        L = 0 and 10, then L = 30.  It saves d (the L = 0 undamped solve to residual 0.05, cap 2000) and records its md5.
        label t3: tau = 3e-7, L = 0, 10, 5 (L = 5 last, W-K3); it reads t6's d by md5 (Y7T6 = t6's OUT dir) and t6's
        tau = 1e-6 legs (ladder values included) from t6's results.json, and writes the final reading.
  (iii) projection ladder, rounds r = 6, 20, 50, 200, with no second CG solve: z_r = gbar_6 - gbar_r lies in
        null(G_{k-L}), so u_r = u_6 + z_r / delta and its residual is r_6 + G_{k-L} z_r / delta [exact identity].
        Guard: b_r = ||G_{k-L} z_r|| / (delta ||gbar_r||) (one G_{k-L} product per r = 20, 50, 200); e-hat_r is valid
        only if b_r <= 1e-4 (the CG tolerance) or z_r is negligible (||z_r|| <= 1e-9 ||gbar_6||, disclosed).
  (iv)  e-hat_r by E11 in the G_k-norm (a1late.ehat_of: eta* and Phi_1 use gbar_6 at theta_k) against d.
  Saved per leg in out/tensors/: u_6, gbar_6, gbar_200.
Reading (contract "Pre-registered reading rule"):
  - read value: e-hat(L, tau) = e-hat_200; e-hat_6, _20, _50 printed beside it; |e-hat_200 - e-hat_6| printed per leg;
  - projection admitted at a leg: b_200 and b_50 valid and |e-hat_200 - e-hat_50| <= 0.01;
  - a tau leg is ADMITTED only if e-hat(0, tau) <= 0.05 (valid), its L = 0 solve is a tol stop, d converged, the 6 -> 50
    change of gbar at L = 0 is <= 1e-6 of ||gbar||, and at tau = 1e-6 the L = 0 detector passed;
  - e-hat(L) is RESOLVED only if the tau = 1e-6 leg is admitted, tol-stopped, projection-admitted and passes the detector
    where run (on the 6-round iterate: it checks CG); a leg cut by the 60-min lane limit is unresolved;
  - tau-spread (not an error bound) = max(0.05, spread to the other tau leg if that one is admitted and resolved);
  - raw q = f_delta(3e-7)/f_delta(1e-6) at 6 and 200 rounds, "class not interpretable at this tau pair" (W14);
  - 0.2 is printed as a label only; [0.184, 0.2) reads "below, within d's bias of 0.2" (W15).
  Printed, one line per value: READING P7I2_E5 / P7I2_E10 (e-hat_200 at this label's tau, a number only when that leg is
  admitted, tol-stopped, projection-admitted and detector-passed where run; else "none") and READING P7I2_DPROJ5 / 10
  (|e-hat_200 - e-hat_6|, a number when the leg is tol-stopped and e-hat_200 is valid; else "none").
Non-finite values are never rewritten: any non-finite result -> INVESTIGATE, exit 8.
Labels: 1 seed (5), CE, one state (k = 400), preliminary; u_L(delta) is a stand-in (CHARTER L393).
Env (required): YOUT YIN YRESMD5 YDEV YLOSS=ce YSEED=5 Y7I2JSON Y7LABEL (t6 | t3); t3 also Y7T6.
Env (smoke only, YN <= 64): Y7K Y7LAGS Y7TAUS Y7TOL Y7CAP Y7RECAP Y7REREAD Y7POWER Y7BUDGET Y7DREF_TOL Y7DREF_CAP
  Y7FORCE_NONFINITE (smoke hook: plants one NaN in the results to exercise the INVESTIGATE exit 8).
"""
import hashlib
import json
import math
import os
import sys
import time

HERE = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, HERE)                 # r16 (cam fix 1): installed, HERE is the bench; no YBENCH, no second path line
for _v in ("YOUT", "YIN", "YRESMD5", "YDEV", "Y7I2JSON", "Y7LABEL"):
    if _v not in os.environ:
        sys.exit("p7i2.py: %s must be set" % _v)
os.environ["YITEM"] = "1"            # a1late.py needs YITEM at import; only its functions are used here (its main() never runs)
os.environ["YCGTOL"], os.environ["YCGMAX"] = os.environ.get("Y7DREF_TOL", "0.05"), os.environ.get("Y7DREF_CAP", "2000")
os.makedirs(os.path.join(os.environ["YOUT"], "tensors"), exist_ok=True)
import torch  # noqa: E402
import a1late as P  # noqa: E402  (operator Av, replay, soap_call, make_project, cg_r5, ehat_of, corner, r_of, draw_sets)
import p7i2_cg as C  # noqa: E402
A, ys, log, RES, F64 = P.A, P.ys, P.log, P.RES, P.F64

CON = "P7i2 2026-12-14 c05bfb437d1fe98536ce62d2a5d1f0bf"
I2MD5 = "31fc66ff91b8599772bb9f80f53b77d4"
E = A.E
ints = lambda s: [int(v) for v in s.replace(",", " ").split()]  # noqa: E731
flts = lambda s: [float(v) for v in s.replace(",", " ").split()]  # noqa: E731
SMOKE = A.SMOKE
LABEL = os.environ["Y7LABEL"]
if LABEL not in ("t6", "t3"):
    sys.exit("p7i2.py: Y7LABEL must be t6 or t3")
_DEF = {"t6": {"LAGS": "0 10 5 30", "TAUS": "1e-6", "CAP": "5000", "REREAD": "0 10"},
        "t3": {"LAGS": "0 10 5", "TAUS": "3e-7", "CAP": "9000", "REREAD": ""}}[LABEL]
K = int(E("Y7K", "400"))
LAGS = ints(E("Y7LAGS", _DEF["LAGS"]))                 # run order (W-K3: t3 runs L = 5 last)
TAUS = flts(E("Y7TAUS", _DEF["TAUS"]))                 # one tau per label: t6 1e-6 (primary), t3 3e-7
TOL = float(E("Y7TOL", "1e-4"))
CAP = int(E("Y7CAP", _DEF["CAP"]))
RECAP = int(E("Y7RECAP", "6500"))
REREAD = ints(E("Y7REREAD", _DEF["REREAD"]))           # convergence detector at tau = 1e-6, L = 0 and 10 (t6 only; W11)
NPOW = int(E("Y7POWER", "30"))
BUDGET = float(E("Y7BUDGET", "3600"))                  # the 60-min lane limit, from the script's start
ROUNDS = (6, 20, 50, 200)                              # projection ladder (contract Method 2); 200 is the read depth
LADDER = ROUNDS[1:]                                    # read from the 6-round solve by the shift identity
GUARD_TOL = 1e-4                                       # e-hat_r valid only if b_r <= this (the CG tolerance; contract Method 3)
DET_TOL = 0.01                                         # convergence detector |delta e-hat| <= 0.01; also the CG tolerance DERIV receives
LABEL_02 = 0.2                                         # P7 rev 5.1's interim 0.2: a printed LABEL only, nothing reads it (F-K1)
LABEL_02_BIAS = 0.184                                  # [0.184, 0.2): "below, within d's bias of 0.2" (W15)
ADMIT_E0 = 0.05                                        # admission: a tau leg enters only if e-hat(0, tau) <= 0.05 (stated precision)
SPREAD_FLOOR = 0.05                                    # tau-spread floor = the stated precision (not an error bound)
D_BIAS = (0.01, 0.016)                                 # d's low bias of e-hat (contract Method 3), printed separately
TAU_PRIMARY, TAU_SECOND = 1e-6, 3e-7
REPLAY_TARGET = {400: 2.6399560149}                    # item 2's L_D at k = 400 (item2.log L318; contract Method 1, W-c)
NULL_TOL = 1e-6                                        # admission: 6 -> 50 change of gbar at L = 0, relative to |gbar|
Z_NEGL = 1e-9                                          # z negligible [disclosed numerical tolerance]
SEED_POW = 31091                                       # power-iteration start vector [disclosed choice]
WANT = {"t6": {"K": 400, "LAGS": [0, 10, 5, 30], "TAUS": [1e-6], "TOL": 1e-4, "CAP": 5000, "RECAP": 6500, "REREAD": [0, 10],
               "NPOW": 30, "BUDGET": 3600.0, "DREF": (0.05, 2000), "N": 1024, "NA": 1024, "NF": 2048},
        "t3": {"K": 400, "LAGS": [0, 10, 5], "TAUS": [3e-7], "TOL": 1e-4, "CAP": 9000, "RECAP": 6500, "REREAD": [],
               "NPOW": 30, "BUDGET": 3600.0, "DREF": (0.05, 2000), "N": 1024, "NA": 1024, "NF": 2048}}[LABEL]
HAVE = {"K": K, "LAGS": LAGS, "TAUS": TAUS, "TOL": TOL, "CAP": CAP, "RECAP": RECAP, "REREAD": REREAD, "NPOW": NPOW,
        "BUDGET": BUDGET, "DREF": (P.CG_TOL, P.CG_MAX), "N": A.N, "NA": P.NA, "NF": A.NF}
if not SMOKE and HAVE != WANT:
    sys.exit("p7i2.py: the full run needs the contract's constants: %s, got %s" % (WANT, HAVE))
if not SMOKE and "Y7FORCE_NONFINITE" in os.environ:
    sys.exit("p7i2.py: Y7FORCE_NONFINITE is a smoke-only hook")
if LAGS[0] != 0:
    sys.exit("p7i2.py: Y7LAGS must start with 0 (the control and the tau baseline)")
if len(TAUS) != 1:
    sys.exit("p7i2.py: one tau per label")
if LABEL == "t3" and "Y7T6" not in os.environ:
    sys.exit("p7i2.py: label t3 needs Y7T6 (t6's OUT dir)")
LAB = ("label %s; 1 seed (5), CE, one state (k = %d), preliminary; u_L(delta) = -(G_{k-L} + delta I)^{-1} gbar_L is a stand-in (CHARTER L393: "
       "never the theory's kernel); delta = tau lambda_max and tol are truncation parameters; conditional on the fixed gbar "
       "(m-K on set D) and on k = %d" % (LABEL, K, K))
LAB_EHAT = ("e-hat(L, tau) = E11 in the G_k-norm against d = the L = 0 undamped CG solve to relative residual 0.05 (cap 2000), so "
            "e-hat <= the true value (E11 item 4); a1late.ehat_of")
LAB_GUIDE = "tm5's guide bound |delta e-hat| <= eps/(1 - eps), eps = r ||gbar_L|| / (2 sqrt(delta) ||u||_{G_k}): a record, decides nothing"
LAB_DET = ("convergence detector (W8): the tol/10 re-read is ~0.9x the error at tol under geometric convergence in the "
           "(G_L + delta I)-norm, not a bound in the G_k-norm")
LAB_W11 = "W11: L = 5 has no detector re-read; its CG check is its tol stop alone (round 4: tol 1e-4 moved e-hat by <= 1e-4 in the toy)"
LAB_W10 = ("W10: cap 5000 at 1e-6 is above the k = 500 counts (2324-2693), cap 9000 at 3e-7; the worst-case CG bound is ~8.4e3, so "
           "a cap-set leg is possible and is read as unresolved")
LAB_READOUT = "numerical/readout, not a sampling interval; no seed or state spread; 1 seed, 1 state, preliminary"
LAB_DBIAS = ("d's bias (listed separately): e-hat is biased low by ~%.3g-%.3g because d is the L = 0 undamped solve to residual 0.05 "
             "(contract Method 3)" % D_BIAS)
LAB_W14 = "class not interpretable at this tau pair (kappa rho_tau = 3 x 0.3 = 0.9 > 0.8, W14)"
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


def ladder_u(u6, g6, gr, delta):
    """u_r = u_6 + z_r / delta, z_r = gbar_6 - gbar_r: the damped solve on gbar_r, exact when G_{k-L} z_r = 0"""
    return A.add(u6, A.add(g6, gr, -1.0), 1.0 / delta)


def guard(nGz, nz, ng_r, ng6, delta):
    """b_r = ||G_{k-L} z_r|| / (delta ||gbar_r||): what the identity adds to the relative residual of u_r"""
    negl = nz <= Z_NEGL * ng6
    b = nGz / (delta * ng_r)
    return {"b": b, "z_rel": nz / ng6, "negligible": negl, "valid": bool(negl or b <= GUARD_TOL)}


def proj_admit(lad):
    """projection admitted at a leg: b_200 and b_50 valid and |e-hat_200 - e-hat_50| <= 0.01.  Returns (ok, why_not)."""
    why = ["b_%s = %.3g > %g" % (r, lad[r]["b"], GUARD_TOL) for r in ("200", "50") if not lad[r]["valid"]]
    e2, e5 = lad["200"]["e_hat"], lad["50"]["e_hat"]
    if e2 is None or e5 is None:
        why.append("e-hat_200 or e-hat_50 not computed")
    elif not abs(e2 - e5) <= DET_TOL:
        why.append("|e-hat_200 - e-hat_50| = %.4g > %g" % (abs(e2 - e5), DET_TOL))
    return not why, why


def main():
    import signal
    signal.signal(signal.SIGTERM, A.on_term)
    A.KEYS = list(ys.init(ys.SEED).keys())
    RES.update({"script": "p7i2.py", "contract": CON, "labels": LAB, "item": "P7i2 step 2", "complete": False})
    for k_ in ("errata", "contract_rev3_still_signed"):
        RES.pop(k_, None)
    RES["settings"] = dict(HAVE, DREF=list(HAVE["DREF"]), smoke=SMOKE, device=P.DEV, torch=torch.__version__,
                           ROUNDS=list(ROUNDS), GUARD_TOL=GUARD_TOL, DET_TOL=DET_TOL, LABEL_02=LABEL_02, LABEL_02_BIAS=LABEL_02_BIAS, ADMIT_E0=ADMIT_E0,
                           SPREAD_FLOOR=SPREAD_FLOOR, D_BIAS=list(D_BIAS), label=LABEL, NULL_TOL=NULL_TOL, Z_NEGL=Z_NEGL, SEED_POW=SEED_POW, seeds={"D": P.SEED_D, "F": P.SEED_F, "A": P.SEED_A})
    RES["labels_p7i2"] = {"run": LAB, "e_hat": LAB_EHAT, "guide": LAB_GUIDE, "detector": LAB_DET, "W11": LAB_W11, "W10": LAB_W10,
                           "readout": LAB_READOUT, "d_bias": LAB_DBIAS, "W14": LAB_W14}
    RES["imports_start"] = A.imported_md5s()
    RES["staged_md5"] = {f: md5f(os.path.join(HERE, f)) for f in ("p7i2.py", "p7i2_cg.py")}
    for f_, h_ in sorted(list(RES["imports_start"].items()) + [(os.path.join(HERE, f), h) for f, h in RES["staged_md5"].items()]):
        log("import md5 %s  %s" % (h_, f_))
    log("p7i2 (%s): k=%d lags %s taus %s tol %g cap %d re-read %s cap %d at tau 1e-6; d tol %g cap %d; budget %.0fs; smoke=%s dev=%s"
        % (CON, K, LAGS, TAUS, TOL, CAP, REREAD, RECAP, P.CG_TOL, P.CG_MAX, BUDGET, SMOKE, P.DEV))
    try:
        run()
        if SMOKE and os.environ.get("Y7FORCE_NONFINITE") == "1":     # smoke hook: plant one non-finite value (never in a gated run)
            RES["p7i2"]["forced_nonfinite_smoke_hook"] = float("nan")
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
    if "IMPORTS CHANGED during the run" in RES["flags"]:
        return 7
    return 8 if RES.get("nonfinite_paths") else 0                  # non-finite -> INVESTIGATE, exit 8 (never rewritten)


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
        if K in REPLAY_TARGET:                                         # the contract's named replay target (W-c)
            relc = abs(L0["D"] / REPLAY_TARGET[K] - 1)
            out["replay_check"]["contract_target"] = {"L_D": REPLAY_TARGET[K], "rel": relc}
            if relc > P.REPLAY_TOL:
                A.dump()
                raise SystemExit("REPLAY MISMATCH k=%d: L_D %.10f contract target %.10f rel %.3g > %g" % (K, L0["D"], REPLAY_TARGET[K], relc, P.REPLAY_TOL))
            log("REPLAY OK k=%d: contract target L_D %.10f rel %.3g (item2.log L318)" % (K, REPLAY_TARGET[K], relc))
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
    # reference d: the L = 0 undamped solve to 0.05 (rev 5.1's arithmetic; E11 item 4).  t6 computes and saves it; t3 reads it by md5.
    proj_k = P.make_project(th)
    gb0 = proj_k(gbar)
    t6r = None
    if LABEL == "t6":
        t_d = time.time()
        sol_d, keep_d = P.cg_r5(th, xD, gb0, "k=%d d (L=0, undamped, tol %g)" % (K, P.CG_TOL))
        d = keep_d[sol_d["iterations"]]
        phi_d = sol_d["kept"][str(sol_d["iterations"])]["Phi1_own"]
        d_conv = bool(sol_d["converged"])
        out["d"] = {k_: v for k_, v in sol_d.items()}
        out["d"]["seconds"] = time.time() - t_d
        dpath = os.path.join(os.environ["YOUT"], "tensors", "d_k%d.pt" % K)
        torch.save({k_: v.detach().cpu() for k_, v in d.items()}, dpath)
        out["d_saved"] = {"file": dpath, "md5": md5f(dpath), "phi_d": phi_d, "converged": d_conv,
                          "iterations": sol_d["iterations"], "L0_D": L0["D"], "gbar_norm_P_IK": nPIK}
        log("d: %d iterations, stop %s, converged %s, true residual %.4g, Phi_1(d) %.6e, saved md5 %s [%.0fs]" % (
            sol_d["iterations"], sol_d["stop"], sol_d["converged"], sol_d["kept"][str(sol_d["iterations"])]["true_residual"], phi_d,
            out["d_saved"]["md5"], time.time() - t_d))
    else:
        t6dir = os.environ["Y7T6"]
        t6r = json.load(open(os.path.join(t6dir, "out", "results.json")))
        why6 = []
        if t6r.get("contract") != CON:
            why6.append("contract %s" % t6r.get("contract"))
        if t6r.get("settings", {}).get("label") != "t6":
            why6.append("label %s" % t6r.get("settings", {}).get("label"))
        if not t6r.get("complete"):
            why6.append("t6 not complete")
        if t6r.get("nonfinite_paths"):
            why6.append("t6 has non-finite values")
        ds = (t6r.get("p7i2") or {}).get("d_saved")
        if not ds:
            why6.append("t6 saved no d")
        elif t6r["p7i2"].get("k") != K:
            why6.append("t6 k %s != %d" % (t6r["p7i2"].get("k"), K))
        if why6:
            raise SystemExit("ABORT: t6 results in %s not usable: %s" % (t6dir, why6))
        if md5f(ds["file"]) != ds["md5"]:
            raise SystemExit("ABORT: t6's d %s md5 %s is not the recorded %s" % (ds["file"], md5f(ds["file"]), ds["md5"]))
        xchk = {}
        for nm_, mine, theirs in (("L_D", L0["D"], ds["L0_D"]), ("|P(IK)|", nPIK, ds["gbar_norm_P_IK"])):
            rr_ = abs(mine / theirs - 1)
            xchk[nm_] = {"t3": mine, "t6": theirs, "rel": rr_}
            if full and rr_ > P.REPLAY_TOL:                        # full runs only, as item 2's replay check (CPU replays vary)
                A.dump()
                raise SystemExit("REPLAY MISMATCH k=%d: t3 %s %.12g vs t6 %.12g rel %.3g" % (K, nm_, mine, theirs, rr_))
        out["t3_vs_t6_replay"] = dict(xchk, applied=full)
        if not full:
            log("t3-vs-t6 replay cross-check not applied (smoke, CPU): %s" % {k_: "%.3g" % v["rel"] for k_, v in xchk.items()})
        d = {k_: v.to(device=gb0[k_].device, dtype=F64) for k_, v in torch.load(ds["file"]).items()}
        phi_d, d_conv = ds["phi_d"], bool(ds["converged"])
        out["d_from_t6"] = {"dir": t6dir, "file": ds["file"], "md5": ds["md5"], "phi_d": phi_d, "converged": d_conv}
        log("d from t6 (%s): md5 %s OK, converged %s, Phi_1(d) %.6e; t3 replay vs t6 %s" % (
            t6dir, ds["md5"], d_conv, phi_d, "matches (L_D, |P(IK)|)" if full else "not checked (smoke)"))
    if not d_conv:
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
        # projection ladder: gbar_6 (= gp), gbar_20, gbar_50, gbar_200; one G_{k-L} product per z_r for the guard
        gr = {6: gp}
        gr.update({r_: prj(gbar, rounds=r_) for r_ in LADDER})
        g51 = prj(gr[50], rounds=1)
        rel_ = lambda a, b: gnorm(A.add(a, b, -1.0)) / gnorm(gbar)  # noqa: E731
        rec["projection_depth"] = {
            "sym_null_6_minus_50_rel": rel_(gr[6], gr[50]), "sym_null_20_minus_50_rel": rel_(gr[20], gr[50]),
            "sym_null_6_minus_200_rel": rel_(gr[6], gr[200]), "sym_null_50_minus_200_rel": rel_(gr[50], gr[200]),
            "one_more_round_at_50_rel": rel_(gr[50], g51),
            "label": "distance between the r-round projections of gbar (and what a 51st round still removes), relative to |gbar|; "
                     "200 rounds is not shown to be the limit [truncation: rounds]"}
        nz, nGz = {}, {}
        for r_ in LADDER:
            z = A.add(gr[6], gr[r_], -1.0)
            nz[r_] = gnorm(z)
            nGz[r_] = gnorm(GL(z))
        rec["null_check"] = {str(r_): {"norm_z": nz[r_], "norm_G_z": nGz[r_]} for r_ in LADDER}
        log("L=%d: lambda_max %.6e (power %d, last %s) E9 %.4g |gbar_L| %.6e; depth 6-50 %.3g 6-200 %.3g 50-200 %.3g 50-51 %.3g "
            "[%.0fs]" % (L, lam, NPOW, ["%.6e" % x for x in hist[-3:]], rec["E9_P_null_gbar_rel"], rec["norm_gbar_L"],
                         rec["projection_depth"]["sym_null_6_minus_50_rel"], rec["projection_depth"]["sym_null_6_minus_200_rel"],
                         rec["projection_depth"]["sym_null_50_minus_200_rel"], rec["projection_depth"]["one_more_round_at_50_rel"],
                         time.time() - t_))
        per[L] = {"thL": thL, "gp": gp, "gr": gr, "nz": nz, "nGz": nGz, "GL": GL, "lam": lam, "rec": rec, "legs": {}, "states": {},
                  "seqs": {}}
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
        if inf["stop"] != "timeout":                                  # the ladder (before the scoring on F)
            lad = {"6": {"e_hat": eh.get("e_hat"), "f_delta": rec["f_delta"], "valid": True}}
            for r_ in LADDER:
                ur = ladder_u(u, pdL["gp"], pdL["gr"][r_], delta)
                er = ehat(ur)
                lad[str(r_)] = dict(guard(pdL["nGz"][r_], pdL["nz"][r_], gnorm(pdL["gr"][r_]), gnorm(pdL["gp"]), delta),
                                    e_hat=er.get("e_hat"), ehat=er, f_delta=C.f_delta(ur, delta, pdL["gr"][r_]))
                log("LADDER %s r=%d: e-hat %s f_delta %.4g b %.3g |z|/|gbar_6| %.3g -> %s" % (
                    tag, r_, lad[str(r_)]["e_hat"], lad[str(r_)]["f_delta"], lad[str(r_)]["b"], lad[str(r_)]["z_rel"],
                    "valid" if lad[str(r_)]["valid"] else "not valid"))
            rec["ladder"] = lad
            rec["projection_admitted"], rec["projection_why_not"] = proj_admit(lad)
            tdir = os.path.join(os.environ["YOUT"], "tensors")
            rec["saved"] = {}
            for nm_, vec in (("u6", u), ("gbar6", pdL["gp"]), ("gbar200", pdL["gr"][200])):
                name = "p7i2_%s_L%d_tau%g" % (nm_, L, tau)
                A.save_t(name, vec)
                fp = os.path.join(tdir, name + ".pt")
                rec["saved"][nm_] = {"file": fp, "md5": md5f(fp) if os.path.isfile(fp) else None}
        else:
            rec["projection_admitted"], rec["projection_why_not"] = False, ["solve cut at the lane limit"]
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
        log("LEG %s: stop %s it %d r_rec %.3g r_true %.3g f_delta %.4g e-hat_6 %s (e %s) guide %s r(F,c32) %s resolved_solve %s [%.0fs]" % (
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
            "passed" if rec["detector_pass"] else "not passed", rec["seconds"]))
        return rec

    # the contract's order: t6 = L = 0, 10, 5 at 1e-6, the detector re-reads (L = 0, 10), L = 30 last; t3 = L = 0, 10, 5 (W-K3)
    tau = TAUS[0]
    plan = [("leg", L, tau) for L in LAGS if L != 30] + [("reread", L, tau) for L in REREAD if L in LAGS] + \
           [("leg", L, tau) for L in LAGS if L == 30]
    out["plan"] = ["%s L=%d tau=%g" % p_ for p_ in plan]
    log("plan (label %s): %s" % (LABEL, out["plan"]))
    cut = []
    for kind, L, t_ in plan:
        if time.time() > DEADLINE:
            cut.append("%s L=%d tau=%g" % (kind, L, t_))
            continue
        if kind == "leg":
            leg(L, t_)
        else:
            reread(L)
        out["lags"] = {str(L_): dict(v["rec"], legs={str(t): {kk: vv for kk, vv in r.items()} for t, r in v["legs"].items()})
                       for L_, v in per.items()}
        A.dump()
    out["cut_at_lane_limit"] = cut
    if cut:
        RES["flags"].append("lane limit (%.0fs) reached: %s recorded 'timeout, unresolved'" % (BUDGET, cut))
        log("TIMEOUT at the lane limit: %s (timeout, unresolved)" % cut)
    out["reading"] = reading_rule(per, d_conv, t6r)
    out["labels"] = {"W11": LAB_W11, "W10": LAB_W10, "e_hat": LAB_EHAT, "readout": LAB_READOUT, "d_bias": LAB_DBIAS, "W14": LAB_W14}
    A.dump()


def _leg_view(lag_rec, tau):
    """the per-(L, tau) facts the reading needs, from this run's per[] or from t6's results.json lags entry.
    e_hat is the read value e-hat_200, None unless its guard b_200 is valid."""
    if lag_rec is None:
        return None
    legs = lag_rec.get("legs", {})
    lg = legs.get(tau, legs.get(str(tau)) if isinstance(legs, dict) else None)
    if lg is None:
        return None
    rd = legs.get("reread")
    lad = lg.get("ladder") or {}
    at = lambda r: lad.get(r) or {}  # noqa: E731
    depth = (lag_rec.get("rec") or lag_rec).get("projection_depth") or {}
    return {"e_hat": at("200").get("e_hat") if at("200").get("valid") else None,
            "e_hat_6": at("6").get("e_hat"), "e_hat_20": at("20").get("e_hat"), "e_hat_50": at("50").get("e_hat"),
            "valid": {r: at(r).get("valid") for r in ("20", "50", "200")},
            "f_delta": lg.get("f_delta"), "f_delta_200": at("200").get("f_delta"),
            "proj_ok": bool(lg.get("projection_admitted")), "proj_why": lg.get("projection_why_not"),
            "dg_6_50": depth.get("sym_null_6_minus_50_rel"),
            "resolved_solve": bool(lg.get("resolved_solve")), "stop": (lg.get("solve") or {}).get("stop"),
            "reread": None if rd is None else {"detector_pass": bool(rd.get("detector_pass")), "stop": (rd.get("solve") or {}).get("stop")}}


def _label_02(v):
    if v >= LABEL_02:
        return "above P7 rev 5.1's interim 0.2 (label only; nothing reads it)"
    if v >= LABEL_02_BIAS:
        return "below, within d's bias of 0.2 (label only; nothing reads it)"
    return "below P7 rev 5.1's interim 0.2 (label only; nothing reads it)"


def reading_rule(per, d_conv, t6r):
    """the contract's pre-registered reading rule; e-hat = e-hat_200 (_leg_view)."""
    if LABEL == "t6":
        tau_p, tau_s = TAUS[0], None
        views = {tau_p: {L: _leg_view(v, tau_p) for L, v in per.items()}}
        rereads = {L: (v or {}).get("reread") for L, v in views[tau_p].items()}
        det_planned = set(REREAD)
    else:
        t6l = (t6r["p7i2"].get("lags") or {})
        tau_p = t6r["settings"]["TAUS"][0]
        tau_s = TAUS[0]
        views = {tau_p: {int(L): _leg_view(v, str(tau_p)) for L, v in t6l.items()},
                 tau_s: {L: _leg_view(v, tau_s) for L, v in per.items()}}
        rereads = {L: (v or {}).get("reread") for L, v in views[tau_p].items()}
        det_planned = set(t6r["settings"]["REREAD"])
    rd = {"tau_primary": tau_p, "tau_second": tau_s, "final": LABEL == "t3", "per_L": {}, "admitted": {}, "printed": {}}
    for t, vv in views.items():                                       # admission per tau leg (pre-registered)
        why = []
        b0 = vv.get(0)
        if not d_conv:
            why.append("d not converged")
        if b0 is None:
            why.append("L = 0 leg not run")
        else:
            if not b0["resolved_solve"]:
                why.append("L = 0 solve %s" % b0["stop"])
            if b0["e_hat"] is None:
                why.append("e-hat_200(0, tau) not valid or not computed")
            elif not b0["e_hat"] <= ADMIT_E0:
                why.append("e-hat(0, tau) = %.4g > %g" % (b0["e_hat"], ADMIT_E0))
            if b0["dg_6_50"] is None or not b0["dg_6_50"] <= NULL_TOL:
                why.append("6 -> 50 change of gbar at L = 0 = %s > %g of |gbar|" % (b0["dg_6_50"], NULL_TOL))
            if t == tau_p and 0 in det_planned and not (rereads.get(0) or {}).get("detector_pass"):
                why.append("L = 0 detector %s" % ("not run" if rereads.get(0) is None else "not passed"))
        rd["admitted"][str(t)] = {"admitted": not why, "e_hat_0": None if b0 is None else b0["e_hat"], "why_not": why}
        log("READING admission tau=%g: %s (e-hat(0, tau) %s)%s" % (t, "admitted" if not why else "not admitted",
                                                                   None if b0 is None else b0["e_hat"], "" if not why else " because %s" % why))

    def leg_why(t, L):
        """why leg (L, tau = t) is not resolved ([] = resolved)"""
        p_ = views[t].get(L)
        why = [] if rd["admitted"][str(t)]["admitted"] else ["tau = %g not admitted" % t]
        if p_ is None:
            return why + ["tau = %g leg not run (timeout, unresolved)" % t]
        if not p_["resolved_solve"]:
            why.append("tau = %g solve %s" % (t, p_["stop"]))
        if not p_["proj_ok"]:
            why.append("tau = %g projection not admitted: %s" % (t, p_["proj_why"]))
        if t == tau_p and L in det_planned and not (rereads.get(L) or {}).get("detector_pass"):
            why.append("detector %s at L = %d" % ("not run" if rereads.get(L) is None else "not passed", L))
        if p_["e_hat"] is None:
            why.append("e-hat_200 not valid or not computed")
        return why

    lagsL = sorted({L for vv in views.values() for L in vv if L > 0})
    res_count, why_count = {}, {}
    for L in lagsL:
        p_ = views[tau_p].get(L)
        why = leg_why(tau_p, L)
        val = None if why else p_["e_hat"]
        spread, others = SPREAD_FLOOR, {}
        if val is not None and tau_s is not None:
            s_ = views[tau_s].get(L)
            ok_s = not leg_why(tau_s, L)
            others[str(tau_s)] = {"used": bool(ok_s), "e_hat": None if s_ is None else s_["e_hat"]}
            if ok_s:
                spread = max(SPREAD_FLOOR, abs(s_["e_hat"] - val))
        q = {"6": None, "200": None}
        if tau_s is not None:
            a_, b_ = views[tau_s].get(L), views[tau_p].get(L)
            if a_ and b_ and a_["resolved_solve"] and b_["resolved_solve"]:
                for r_, key in (("6", "f_delta"), ("200", "f_delta_200")):
                    if a_[key] and b_[key]:
                        q[r_] = a_[key] / b_[key]                     # raw q = f_delta(3e-7) / f_delta(1e-6)
        rec = {"resolved": val is not None, "e_hat": val, "not_resolved_because": why,
               "e_hat_rounds": None if p_ is None else {"6": p_["e_hat_6"], "20": p_["e_hat_20"], "50": p_["e_hat_50"],
                                                        "200": p_["e_hat"], "valid": p_["valid"]},
               "tau_spread_not_an_error_bound": spread if val is not None else None, "other_tau_legs": others,
               "d_bias_separate": list(D_BIAS), "cg_tolerance": DET_TOL, "label_0.2": _label_02(val) if val is not None else None,
               "raw_q_6_rounds": q["6"], "raw_q_200_rounds": q["200"], "raw_q_label": LAB_W14, "readout_label": LAB_READOUT}
        rd["per_L"][str(L)] = rec
        res_count[L], why_count[L] = rec["resolved"], why
        if val is not None:
            log("READING THEORY RECEIVES L=%d: e-hat %.6g (rounds 6 %s, 20 %s, 50 %s); tau-spread (not an error bound) %.4g; %s; %s%s" % (
                L, val, p_["e_hat_6"], p_["e_hat_20"], p_["e_hat_50"], spread, _label_02(val), LAB_READOUT,
                "" if LABEL == "t3" else " [t6 only: tau = 3e-7 leg in t3]"))
        else:
            log("READING L=%d: unresolved because %s" % (L, why))
        for r_ in ("6", "200"):
            log("READING raw q L=%d at %s rounds: %s (%s)" % (L, r_, "n/a" if q[r_] is None else "%.6g" % q[r_], LAB_W14))
    # one line per value at this label's tau (the PREDICT keys: the number is the last thing on the line)
    cur = tau_p if LABEL == "t6" else tau_s
    fmt = lambda v: "none" if v is None else "%.6g" % v  # noqa: E731
    for L in (5, 10):
        p_ = views[cur].get(L)
        ev = None if leg_why(cur, L) else p_["e_hat"]
        dp = None
        if p_ and p_["resolved_solve"] and p_["e_hat"] is not None and p_["e_hat_6"] is not None:
            dp = abs(p_["e_hat"] - p_["e_hat_6"])
        rd["printed"][str(L)] = {"tau": cur, "E": ev, "DPROJ": dp}
        log("READING P7I2_E%d = %s" % (L, fmt(ev)))
        log("READING P7I2_DPROJ%d = %s" % (L, fmt(dp)))
    log("READING %s" % LAB_DBIAS)
    log("READING CG tolerance %g (|delta e-hat| detector); %s" % (DET_TOL, LAB_READOUT))
    if LABEL == "t3":
        r5, r10 = res_count.get(5, False), res_count.get(10, False)
        if r5 and r10:
            oc = "resolved at L = 5 and L = 10: the THEORY.md 5.14(e) row carries both values with their tau-spreads"
        elif r5 or r10:
            oc = "resolved at L = %d only: that L only; the other stays [open]" % (5 if r5 else 10)
        else:
            oc = ("unresolved at both, the row stays [open]; contract routing text (the theory admin scores, taking the cause from "
                  "the printed reasons L=5 %s, L=10 %s): MISS-ROUTED: p7i2_solve_k400_side | no task: a second state where the damped "
                  "solve at tau in {1e-6, 3e-7} with a converged projection does not resolve e-hat(L) within +-0.05 shows the cut "
                  "solve cannot place e-hat(L) on this bench at this cost" % (why_count.get(5), why_count.get(10)))
        rd["outcome"] = oc
        log("READING OUTCOME: %s" % oc)
    return rd


if __name__ == "__main__":
    sys.exit(main())
