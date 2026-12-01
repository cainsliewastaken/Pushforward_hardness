#!/usr/bin/env python
"""s5c_readout.py (staged for bench/s5c_readout.py) -- S5COMMON rev 1.2 (contract bs_optimizer/active/inbox/
2026-11-30_1840_active-admin_S5COMMON-readout-rev1.2.md, md5 5dc5493c44e83fa2b9ba741dd553c219, CONSOLIDATED ALL_FOUR_PASS).
Why question: at common CE states, batches and scoring set, which candidate step gives the most one-step loss decrease per flop?
One step at these states, not training per flop (BEST_STEP §8 L191).  CE only, 1 seed (5), single problem: preliminary.

Subcommands (outputs go to NEW folders; a non-empty folder is refused):
  replay OUT        contract Protocol "States": published SOAP (soap.py d90c23e2, unmodified update), CE, rate 0.025, seed 5,
                    linear decay over 600 calls, to k in {150, 300, 500, 550}, WITH D6's read-only ppool shadow along it
                    (contract L32).  This is bench/d6_onestep.py's `replay` (installed, code-audited D6 rev 4.6, cam + tm5),
                    called unchanged: it saves theta_k, SOAP's state after call k (exp_avg, exp_avg_sq, Q, step), d_{k-1}
                    (= theta_k - theta_{k-1}), the shadow's lam_sh (held before call k+1's reading) and the shadow gains g_a, g_b.
                    Pins: theta_150 (9fd7c960..), theta_500 (abecb63c..) "STATE MATCHES F20".  Markers (its own):
                    "REPLAY OK k=10,20", "STATE SAVED k=.. md5=..", "ALLDONE replay"; stop "REPLAY MISMATCH".
                    [NOTE for the code audit: the contract says "replayed by D4's path"; D4's and D6's replays run the same
                    loop (a1s1a.py L199-219 = bso.run_soap) and both pin theta_150/theta_500 to F20; only D6's saves the
                    shadow, d_{k-1} and lam_sh that D6-a/b need, and the RUN PLAN's markers are D6's.  Flagged, not hidden.]
  readout STATES OUT  contract Protocol "Candidates" and "Readout" at every saved state:
                    scored B = 8 batches (seeds 41000-41007, 32 sequences) crossed with F (1024 sequences, seed 31021);
                    set D (1024, seed 31001) for D4's x, G, Pi and c*; D4's Sigma^ on batches 41008-41063 (56 readings,
                    55 dof), c* from the batch-mean A2 step over those 56 unscored batches.  Candidates per scored batch:
                      S      published SOAP's own step on the batch (soap.py arithmetic), uncapped;
                      D3     SOAP's direction u = d_S at eta*_B = -m.u / u^T G_B u (D3 rev 3.6 L6; m = Q exp_avg' Q^T /
                             (1 - 0.9^t), t incl. the reading, D3 code soap_parts), capped at 0.999 rho^_32(u) (root test on
                             the step's own batch, unit direction, rescaled: BEST_STEP Thm 3.1; a labelled estimate);
                      D4-A1  D4's arm A1: g*_I (Theorem 5 per tensor) at c (SOAP's step size), oracle, not ranked;
                      D4-A3  D4's arm A3: g*_{G~,c*} (MEMORY_GAIN §10.3(b)-(c), coupled solve) at c*, oracle, not ranked;
                      D6-a   "D6's step rule on SOAP's memory" (a stand-in for D6's design): prior m^ = exp_avg/(1-b1^s),
                             w = 1 - g_a (ppool shadow), O4 scale, capped at 0.999 rho^_24(u) (batch, unit direction);
                      D6-b   as D6-a with prior m^ + G~ d_{k-1} (G~ = the shadow's lam_sh, read before batch k), w = 1 - g_b.
                    Readout per state, batch, sequence s of F: dL_F(d) = L_s(theta) - L_s(theta + d) (the real loss; the
                    decision reads it) and D1(d) = -(x_s.d + 1/2 d^T G_s d) (DERIV's order-1 prediction [truncation: order 1,
                    kernel at theta]) from one forward-mode product along d on F.  Pairs: U_ij(b,s) = C_j dL(d_i) - C_i dL(d_j),
                    averaged over the 4 states, E12 (b) two-term SE (batch dof 7); settled if |mean| > 2.64 SE (Bonferroni over
                    P1-P3, |t_7| > 2.64, FWER 0.10, E12 (e)'s normal-units convention), else "unresolved".  Deciding family:
                    P1 (D3, D6-a), P2 (D3, D6-b), P3 (D6-a, D6-b).  All other pairs (incl. S yardsticks): record only.
                    D4: D1/dL_F per arm and A3 - A1 only.  Pass "S5C DONE"; stop "INVESTIGATE" (non-finite, classified
                    per CHARTER L390) or "OVERLAP".
  smoke OUT         contract RUN PLAN 1 (login CPU): replay to k = 150, then the readout at k = 150 with 1 scored batch,
                    64 F sequences, all six candidates (set D 64 rows, 4 Sigma^ readings, MINRES 30 its, rho rows 64: cut
                    sizes, labelled SMOKE; no value check).  Pass "S5C SMOKE OK"; stop "INVESTIGATE" / "OVERLAP".
env: YDEV (required), YLOSS=ce (refused otherwise), YSEED=5, YLR=0.025, YK=600 (as d6_onestep.py; a full readout refuses others).
"""
import hashlib
import json
import math
import os
import sys
import time

HERE = os.path.dirname(os.path.realpath(__file__))
BENCH = HERE if os.path.exists(os.path.join(HERE, "d6_onestep.py")) else os.path.expanduser("~/Pushforward_hardness/bs_optimizer/bench")
sys.path.insert(0, BENCH)                             # installed: bench/; staged (held/): the installed bench modules
if "YDEV" not in os.environ:
    sys.exit("s5c_readout.py: YDEV must be set (SWARM_SETUP §2c)")
MODE_ARG = sys.argv[1] if len(sys.argv) > 1 else ""
WRAP_SMOKE = os.environ.get("S5C_WRAP_SMOKE") == "1"  # run_s5c.sh end-to-end CPU smoke (cut sizes); never on a gated run
if WRAP_SMOKE and (os.environ.get("GATE") or os.environ.get("YDEV") != "cpu"):
    sys.exit("s5c_readout.py: S5C_WRAP_SMOKE needs GATE unset and YDEV=cpu")
if MODE_ARG == "smoke" or WRAP_SMOKE:
    os.environ["SMOKE"] = "1"                 # d6_onestep's replay: CPU reproduction differences are reported, not a gate
import torch  # noqa: E402
from torch.func import jvp  # noqa: E402
import d6_onestep as d6  # noqa: E402  (imports oh1, bso, yardstick_seq, series, rootR, soap; checks YDEV and CE)
import d4_onestep as d4  # noqa: E402  (D4 rev 2.2 helpers: per_tensor_grams, minres, solve_gain, rho32_on, uGu_on, E12-INLINE)
import oh1  # noqa: E402
import bso  # noqa: E402
import stepgap as sg  # noqa: E402
import yardstick_seq as ys  # noqa: E402
from diag import soap_rot  # noqa: E402
from soap import SOAP  # noqa: E402

DEV, F64, E = ys.DEV, torch.float64, ys.E
if os.environ["YDEV"] != DEV:
    sys.exit("s5c_readout.py: YDEV=%s but the device picked is %s" % (os.environ["YDEV"], DEV))
if ys.LOSS != "ce":
    sys.exit("s5c_readout.py: CE only (MSE held, R-H7; contract L3)")
SMOKE = MODE_ARG == "smoke" or WRAP_SMOKE
LR, K = d6.LR, d6.K
B1, B2, EPS = 0.9, 0.95, 1e-8
RCAP = 0.999                                          # the owner's labelled guard on the estimate (CHARTER L391/L395): D6-a/b, D4 c*
RCAP_D3 = 1.0                                         # D3 rev 3.6 L28 / D3 code RCAP = 1.0: D3 is capped at rho^_32 itself (cam fix 1)
CAPF = {"D3": RCAP_D3, "D6a": RCAP, "D6b": RCAP, "D4A3": RCAP}   # one cap factor per candidate, printed (cam fix 1)
REL_F1C = 1e-6                                        # d6 replay's held-out tolerance (rel), used for every state (cam fix 2)

# ------------------------------------------------------------ contract constants (rev 1.2); a full readout refuses any change
CON = dict(states=[150, 300, 500, 550], nb=8, seed_b0=41000, nf=1024, seed_f=31021, nd=1024, seed_d=31001,
           nsig=56, seed_sig0=41008, lsit=250, nrho=256)
CFG = dict(CON)
if SMOKE:
    CFG.update(states=[150], nb=1, nf=64, nd=64, nsig=4, lsit=30, nrho=64)
if not SMOKE and (ys.SEED, LR, K, ys.T, ys.V, ys.D, ys.NB, ys.B) != (5, 0.025, 600, 32, 256, 48, 2, 32):
    sys.exit("s5c_readout.py: a full run needs seed 5, rate 0.025, K 600 and the contract's model")
STATES = CFG["states"]
C_F = {"S": 4.14, "D3": 113.4, "D6a": 82.1, "D6b": 84.6, "D4A1": 7.14, "D4A3": 12.1}   # contract L52-57 (F units, FL1)
C_TAG = {"D4A3": "provisional (A3 ~12.1 at oracle)"}
RANKED = ["S", "D3", "D6a", "D6b"]
CANDS = ["S", "D3", "D4A1", "D4A3", "D6a", "D6b"]
FAMILY = [("P1", "D3", "D6a"), ("P2", "D3", "D6b"), ("P3", "D6a", "D6b")]
TCRIT = 2.64                                          # |t_7| two-sided Bonferroni over 3 tests: family rate 0.10 (|t_7| > 2.64 gives 0.1003; L11)
D6LAB = "conditional on the ppool gain: open T6BIAS (estimator bias) and BESTGAIN (gain target)"   # contract L38
CAPLAB = {"D3": "cap-set (at rho^_32, batch, unit-direction estimate; may have left R)",
          "D6a": "cap-set (at 0.999·rho^_24, batch, unit-direction estimate; may have left R)",
          "D6b": "cap-set (at 0.999·rho^_24, batch, unit-direction estimate; may have left R)",
          "D4A3": "c* cap-set (at 0.999·rho^_32 on 256 rows of D; D4's own c*)"}
OHCE_SUMMARY = os.path.join(os.environ["SCRATCH"], "hn_logs/bso_OH1_v4_ce/summary_v4.txt")
LABEL = ("1 seed (5), CE only, single problem (synthetic bench), 4 states, preliminary.  One step, not training per flop (§8 L191).  "
         "D6 rows: %s; no D6-vs-D3 design conclusion until BESTGAIN reports.  P1/P2 enter DERIV S4 only once BESTGAIN reports "
         "(re-read under its gain target); P3 and the D1-vs-dL_F check feed S4 now (am4 W-A1).  At cap-set states a D3-D6 "
         "difference includes the two cap orders (k32 vs k24; 24->32 spread up to 12.5%% at edge points, ACCOUNTS (7)) (tm5 W8).  "
         "The dropped 256-pool rho^ check rests on F21's CE row (own caps within factor 2 at all 40 CE points); an MSE extension "
         "needs it back (F21 MSE GN direction, out 12/20) (km3 W1).  Family false-settle rate <= 0.10 is a property of the "
         "rule (E12 (e) convention), not a prediction (tm5 W10)." % D6LAB)
T0 = time.time()
CNT = {"fwd_rows": 0, "jvp_rows": 0, "grad_rows": 0, "taylor24_rows": 0, "taylor32_rows": 0}


def log(*a):
    print("[%7.1fs]" % (time.time() - T0), *a, flush=True)


def md5f(path):
    h = hashlib.md5()
    with open(path, "rb") as fh:
        for ch in iter(lambda: fh.read(1 << 20), b""):
            h.update(ch)
    return h.hexdigest()


def newdir(d):
    if os.path.exists(d) and os.listdir(d):
        sys.exit("s5c_readout.py: %s exists and is not empty; never overwritten" % d)
    os.makedirs(d, exist_ok=True)


def investigate(msg):
    print("INVESTIGATE: %s" % msg, flush=True)
    sys.exit(2)


def fin(v):
    return isinstance(v, float) and math.isfinite(v)


def e12(z):
    """d4.e12_crossed (E12-INLINE (b)); with a single batch (smoke: RUN PLAN 1's one batch) the batch variance is undefined,
    so the SE is NaN (printed) instead of a division by zero"""
    if z.shape[0] < 2:
        return {"mean": float(z.mean()), "se": float("nan"), "se_batch_part": float("nan"), "se_seq_part": float("nan"),
                "ms_e": float("nan"), "se_mse_corrected": None, "B": z.shape[0], "F": z.shape[1], "se_batch_only_record": None}
    return d4.e12_crossed(z)


def dotd(a, b):
    return sum(float((a[n].to(F64) * b[n].to(F64)).sum()) for n in a)


def normd(a):
    return math.sqrt(dotd(a, a))


# ================================================================ scoring on F: dL_F and D1 per sequence, float64
def score(th64, d64, XF, YF, L0):
    """per sequence s of F: dL_F = L_s(theta) - L_s(theta + d) (real loss, mean CE over T positions) and
    D1 = -(a_s + b_s / 2), a_s = mean_t (p - onehot).dz (= x_s.d), b_s = mean_t dz^T (diag p - p p^T) dz (= d^T G_s d),
    dz = Psi d from one forward-mode product (D3 code jvp_terms' form)"""
    th1 = {n: th64[n] + d64[n] for n in th64}
    L1, A_, B_ = [], [], []
    with torch.no_grad():
        for i in range(0, XF.shape[0], 128):
            xc, yc = XF[i:i + 128], YF[i:i + 128]
            z1 = ys.fwd(th1, xc)
            L1.append(torch.nn.functional.cross_entropy(z1.reshape(-1, ys.O), yc.reshape(-1), reduction="none")
                      .reshape(-1, ys.T).mean(1))
            z, dz = jvp(lambda q: ys.fwd(q, xc), (th64,), (d64,))
            pr = torch.softmax(z, -1)
            g = pr - torch.nn.functional.one_hot(yc, ys.O).to(pr.dtype)
            A_.append((g * dz).sum(-1).mean(-1))
            pdz = (pr * dz).sum(-1)
            B_.append(((pr * dz * dz).sum(-1) - pdz * pdz).mean(-1))
    CNT["fwd_rows"] += XF.shape[0]
    CNT["jvp_rows"] += XF.shape[0]
    dL = (L0 - torch.cat(L1)).to(F64).cpu()
    D1 = (-(torch.cat(A_) + 0.5 * torch.cat(B_))).to(F64).cpu()
    return dL, D1


def seq_loss(th64, XF, YF):
    out = []
    with torch.no_grad():
        for i in range(0, XF.shape[0], 128):
            z = ys.fwd(th64, XF[i:i + 128])
            out.append(torch.nn.functional.cross_entropy(z.reshape(-1, ys.O), YF[i:i + 128].reshape(-1), reduction="none")
                       .reshape(-1, ys.T).mean(1))
    CNT["fwd_rows"] += XF.shape[0]
    return torch.cat(out).to(F64)


# ================================================================ sets and the overlap print (contract L29-32; a5_line.py L92-100)
def hashes(x):
    return set(oh1.seq_hashes(x))


def draw_sets(replay_info):
    sets = {}
    with d4.tf32_off():                                # D4's convention: every draw with TF32 off (F = D4's set A, seed 31021)
        sets["F"] = ys.draw(CFG["nf"], torch.Generator(device=DEV).manual_seed(CFG["seed_f"]))
        sets["D"] = ys.draw(CFG["nd"], torch.Generator(device=DEV).manual_seed(CFG["seed_d"]))
        sets["B"] = [ys.draw(ys.B, torch.Generator(device=DEV).manual_seed(CFG["seed_b0"] + b)) for b in range(CFG["nb"])]
        sets["S"] = [ys.draw(ys.B, torch.Generator(device=DEV).manual_seed(CFG["seed_sig0"] + b)) for b in range(CFG["nsig"])]
    hF, hD = hashes(sets["F"][0]), hashes(sets["D"][0])
    hB = set().union(*[hashes(x) for x, _ in sets["B"]])
    hS = set().union(*[hashes(x) for x, _ in sets["S"]])
    need = (max(STATES) + 1) * ys.B
    pool = bso.make_pool(K)                            # the training pool (seed 555 + 1000 (SEED - 5))
    hP = hashes(pool[0][:need])
    hH = hashes(ys.XH)                                 # held-out set (seed 77 + SEED)
    # D6's ppool shadow along the replay: xsep sequences, one draw of B per shadow reading, generator 7070 + SEED (d6 replay)
    nread = sum(int(v["readings"]) for v in replay_info["states"].values())
    gsep = torch.Generator(device=DEV).manual_seed(7070 + ys.SEED)
    hX = set()
    for _ in range(nread):
        hX |= hashes(ys.draw(ys.B, gsep)[0])
    ov = {"F_D": len(hF & hD), "F_scored": len(hF & hB), "F_sigma": len(hF & hS), "F_train": len(hF & hP), "F_held": len(hF & hH),
          "F_shadow": len(hF & hX), "D_scored": len(hD & hB), "D_sigma": len(hD & hS), "D_train": len(hD & hP),
          "D_held": len(hD & hH), "D_shadow": len(hD & hX), "scored_sigma": len(hB & hS), "scored_train": len(hB & hP),
          "scored_held": len(hB & hH), "scored_shadow": len(hB & hX), "sigma_train": len(hS & hP), "sigma_shadow": len(hS & hX)}
    log("SETS: F %d (seed %d), D %d (seed %d), scored %d x %d (seeds %d-%d), Sigma^ %d x %d (seeds %d-%d); training pool rows %d; "
        "held-out %d; shadow xsep draws %d x %d; overlaps (input-token hashes) %s" % (
            CFG["nf"], CFG["seed_f"], CFG["nd"], CFG["seed_d"], CFG["nb"], ys.B, CFG["seed_b0"], CFG["seed_b0"] + CFG["nb"] - 1,
            CFG["nsig"], ys.B, CFG["seed_sig0"], CFG["seed_sig0"] + CFG["nsig"] - 1, need, ys.XH.shape[0], nread, ys.B, ov))
    if any(ov.values()):
        print("OVERLAP: %s" % {k_: v_ for k_, v_ in ov.items() if v_}, flush=True)
        sys.exit(3)
    return sets, ov


# ================================================================ D4 oracle quantities at a state (d4_onestep.one_state, L669-940)
def d4_setup(k, S, sets):
    names = S["names"]
    so = S["sopt"]
    th64 = {n: S["theta"][n].to(DEV).to(F64) for n in names}
    t = so[names[0]]["step"] + 1
    lr_call = LR * (1 - k / K)
    c = lr_call * math.sqrt(1 - 0.95 ** t) / (1 - 0.9 ** t)                      # D4 'c' (soap.py L178-182)
    Q64 = {n: [q.to(DEV).to(F64) if len(q) else [] for q in so[n]["Q"]] for n in names}
    den = {n: so[n]["exp_avg_sq"].to(DEV).to(F64).sqrt() + 1e-8 for n in names}  # G~+ predictable (v^ before the reading)

    def Aop(v):
        return {n: sg.soap_back(soap_rot(v[n], Q64[n]) / den[n], Q64[n]) for n in names}
    m = {n: sg.soap_back(so[n]["exp_avg"].to(DEV).to(F64), Q64[n]) for n in names}
    xD, yD = sets["D"]
    h = xD.shape[0] // 2
    x1, x2 = sg.big_grad(th64, xD[:h], yD[:h]), sg.big_grad(th64, xD[h:], yD[h:])
    CNT["grad_rows"] += xD.shape[0]
    x = {n: 0.5 * (x1[n] + x2[n]) for n in names}
    xt = {n: x[n] - m[n] for n in names}
    Axt, Am = Aop(xt), Aop(m)
    Gop = lambda v: d4.flat(sg.Gv(th64, xD, d4.unflat(v, th64, names)), names)  # noqa: E731
    fxt = d4.flat(xt, names)
    ut, hist, its = d4.minres(Gop, fxt, CFG["lsit"])
    rt = fxt - Gop(ut)
    Pxt = d4.unflat(fxt - rt, th64, names)
    ne = float(Gop(rt).norm() / Gop(fxt).norm())
    # Sigma^ on the 56 unscored readings (41008-41063); scored batches never enter it (no leave-one-out needed)
    Rs = [sg.grad_on(th64, *sets["S"][b]) for b in range(CFG["nsig"])]
    CNT["grad_rows"] += ys.B * CFG["nsig"]
    ARs = [Aop(r_) for r_ in Rs]
    NS = CFG["nsig"]
    xbar = {n: sum(r_[n] for r_ in Rs) / NS for n in names}
    trP = torch.tensor([float((xt[n] ** 2).sum()) for n in names], dtype=F64)
    sq = torch.tensor([[float((r_[n] ** 2).sum()) for n in names] for r_ in Rs], dtype=F64)
    xb2 = torch.tensor([float((xbar[n] ** 2).sum()) for n in names], dtype=F64)
    trS = (sq.sum(0) - NS * xb2) / (NS - 1)
    gI = trP / (trP + trS)                                                       # Theorem 5 per tensor
    _nb0 = d4.NB                                                                 # per_tensor_grams reads d4's module NB for its
    d4.NB = NS                                                                   # Gram shapes; set for this call only and restored
    try:                                                                         # (cam S1: no lasting change to d4's global)
        G0, C, Y, X, Cb = d4.per_tensor_grams(th64, names, xD, Am, Axt, ARs)
    finally:
        d4.NB = _nb0
    nT = len(names)
    QP = G0[nT:, nT:]
    QS = (C.sum(0) - NS * Cb) / (NS - 1)
    nvec = torch.tensor([float((Pxt[n] * Axt[n]).sum()) for n in names], dtype=F64, device=DEV)
    g1, cond, how = d4.solve_gain(QP + QS, nvec)                                 # coupled: c M g = n
    # c*: O4's eta* for the batch-mean A2 direction over the 56 unscored batches, on D, capped at 0.999 rho^_32 (D4 rev 2.2)
    u = {n: -sum(Am[n] + float(gI[i]) * (ARs[b][n] - Am[n]) for b in range(NS)) / NS for i, n in enumerate(names)}
    uGu = d4.uGu_on(th64, xD, u)
    eta = -dotd(x, u) / uGu if uGu > 0 else float("nan")
    rho, un, nkmax = d4.rho32_on(th64, u, xD[:CFG["nrho"]])
    CNT["taylor32_rows"] += min(CFG["nrho"], xD.shape[0])
    if not (fin(eta) and eta > 0) or not (uGu > 0):
        investigate("k=%d D4 c*: eta* %r, u^T G_D u %r (code check)" % (k, eta, uGu))
    if math.isnan(rho) or rho <= 0:
        investigate("k=%d D4 c*: rho^_32 = %r (c*'s cap undefined)" % (k, rho))
    cst = min(eta, RCAP * rho)
    g3 = g1 / cst
    info = {"c": c, "soap_t": t, "lr_call": lr_call, "minres_its": its, "normal_eq_resid": ne, "gI": gI.tolist(),
            "trP": trP.tolist(), "trSigma": trS.tolist(), "g3_coupled_cstar": g3.tolist(), "M_cond": cond, "M_solve": how,
            "eta_star_D": eta, "rho32_D": rho, "cstar": cst, "cstar_capset": bool(eta > RCAP * rho),
            "x_half_err_rel_xt": normd({n: x1[n] - x2[n] for n in names}) / 2 / normd(xt),
            "sigma_label": "across-batch estimate, %d dof" % (NS - 1)}
    log("k=%d D4 oracle: c %.6g (SOAP t %d); MINRES %d its, normal-eq resid %.3g; g*_I per tensor median %.4f; c* %.6g (eta* %.6g, "
        "0.999 rho^_32 %.6g%s); A3 coupled g median %.4g; Sigma^ from %d unscored readings (across-batch estimate, %d dof); "
        "x half-split err / |x~| %.4g (D4's quality check, printed; D4 rows not ranked)" % (
            k, c, t, its, ne, float(gI.median()), cst, eta, RCAP * rho, " [" + CAPLAB["D4A3"] + "]" if info["cstar_capset"] else "",
            float(g3.median()), NS, NS - 1, info["x_half_err_rel_xt"]))
    return {"Aop": Aop, "Am": Am, "gI": gI.to(DEV), "g3": g3.to(DEV), "c": c, "cstar": cst, "info": info}


# ================================================================ the candidates on one scored batch
def candidates(k, S, D4, xb, yb, soapm):
    names = S["names"]
    so = S["sopt"]
    th = {n: S["theta"][n].to(DEV) for n in names}
    th64 = {n: v.to(F64) for n, v in th.items()}
    p64 = th64
    sts = {n: dict(Q=so[n]["Q"]) for n in names}
    P_ = lambda n, X: soapm.project(X, sts[n])        # noqa: E731
    PB = lambda n, X: soapm.project_back(X, sts[n])   # noqa: E731
    s_ = so[names[0]]["step"]
    t = s_ + 1
    lr_k = LR * (1 - k / K)
    bc1, bc2 = 1 - B1 ** t, 1 - B2 ** t
    q = {n: v.detach().clone().requires_grad_(True) for n, v in th.items()}
    gl = dict(zip(names, torch.autograd.grad(ys.loss_fn(ys.fwd(q, xb), yb), [q[n] for n in names])))
    CNT["grad_rows"] += xb.shape[0]
    gp = {n: P_(n, gl[n]) for n in names}
    den = {n: (B2 * so[n]["exp_avg_sq"] + (1 - B2) * gp[n] ** 2).sqrt() + EPS for n in names}   # SOAP's P~ with this reading
    ea1 = {n: B1 * so[n]["exp_avg"] + (1 - B1) * gp[n] for n in names}
    out, meta = {}, {}
    # ---- S: SOAP's own step (soap.py arithmetic, d6 onestep arm (s)); uncapped
    ss = lr_k * bc2 ** .5 / bc1
    dS = {n: -ss * PB(n, ea1[n] / den[n]) for n in names}
    out["S"] = {n: v.to(F64) for n, v in dS.items()}
    meta["S"] = {"scale": ss, "capped": False}
    # ---- D3: u = d_S, eta*_B = -m.u / u^T G_B u, m = bias-corrected first moment incl. the reading (D3 code soap_parts, measure)
    u3 = out["S"]
    m3 = {n: PB(n, ea1[n]).to(F64) / bc1 for n in names}
    uGB = bso.uGu(th64, xb, u3)
    CNT["jvp_rows"] += xb.shape[0]
    e3s = -dotd(m3, u3) / uGB if uGB > 0 else float("nan")
    if not (fin(e3s) and e3s > 0):
        investigate("k=%d D3: eta*_B = %r (m.u %r, u^T G_B u %r): a non-finite or non-positive diagnostic" % (k, e3s, dotd(m3, u3), uGB))
    r3, un3, _ = d4.rho32_on(th64, u3, xb)
    CNT["taylor32_rows"] += xb.shape[0]
    if math.isnan(r3) or r3 <= 0:
        investigate("k=%d D3: rho^_32 = %r (unclassified, never \"inside R\")" % (k, r3))
    e3 = e3s if math.isinf(r3) else min(e3s, RCAP_D3 * r3)                         # cap = rho^_32 itself (D3 rev 3.6 L28)
    out["D3"] = {n: e3 * u3[n] for n in names}
    meta["D3"] = {"eta_star_B": e3s, "eta_star_B_label": "[estimate: batch of step k; biased ratio, E2]", "eta": e3,
                  "rho32": r3, "cap_factor": RCAP_D3, "capped": bool(e3 < e3s), "noedge": bool(math.isinf(r3))}
    # ---- D4 arms (oracle; not ranked): d = -s G~+ ((1 - g) m- + g x^_b), per tensor g (d4_onestep.one_state arms)
    Ar = D4["Aop"]({n: v.to(F64) for n, v in sg.grad_on(th64, xb, yb).items()})
    CNT["grad_rows"] += xb.shape[0]
    for lab, gv, s in (("D4A1", D4["gI"], D4["c"]), ("D4A3", D4["g3"], D4["cstar"])):
        out[lab] = {n: -s * ((1 - float(gv[i])) * D4["Am"][n] + float(gv[i]) * Ar[n]) for i, n in enumerate(names)}
        meta[lab] = {"scale": s, "capped": bool(lab == "D4A3" and D4["info"]["cstar_capset"])}
    # ---- D6-a, D6-b: "D6's step rule on SOAP's memory" (d6_onestep onestep arms awa, bwb), lam_sh from the replay's shadow
    mh = {n: so[n]["exp_avg"] / (1.0 - B1 ** s_) for n in names}                  # m^_{k-1}, exponent = state["step"]
    for lab, key, prior_b in (("D6a", "a", False), ("D6b", "b", True)):
        mix = {}
        for n in names:
            g_ = float(S["gains"][n][key]["g"])
            w_ = 1.0 - g_
            if prior_b:
                lam = so[n]["lam_sh"]
                if lam is None:
                    investigate("k=%d D6-b: the shadow's lam_sh is missing for %s (G~ before batch k undefined)" % (k, n))
                prior = mh[n] + d6.transport(lam, so[n]["d"], sts[n], soapm)
            else:
                prior = mh[n]
            mix[n] = w_ * prior + (1 - w_) * gp[n]
        u = {n: -PB(n, mix[n] / den[n]) for n in names}
        a1 = sum(float((PB(n, mix[n]).double() * u[n].double()).sum()) for n in names)
        uGu = bso.uGu({n: v.detach() for n, v in th.items()}, xb, u)
        CNT["jvp_rows"] += xb.shape[0]
        es = -a1 / uGu if uGu > 0 else float("nan")
        if not (fin(es) and es > 0):
            investigate("k=%d %s: eta* = %r (a_1 %r, u^T G u %r)" % (k, lab, es, a1, uGu))
        un = math.sqrt(sum(float((u[n].double() ** 2).sum()) for n in names))
        with torch.no_grad():
            rho, _ = oh1.root_R(p64, {n: u[n].double() / un for n in names}, xb, d6.KR)
        CNT["taylor24_rows"] += xb.shape[0]
        rho = rho / un
        if math.isnan(rho) or rho <= 0:
            investigate("k=%d %s: rho^_24 = %r (unclassified, never \"inside R\")" % (k, lab, rho))
        eta = es if math.isinf(rho) else min(es, RCAP * rho)
        out[lab] = {n: (eta * u[n]).to(F64) for n in names}
        meta[lab] = {"eta_star": es, "eta": eta, "rho24": rho, "capped": bool(eta < es), "noedge": bool(math.isinf(rho)),
                     "g_median": float(torch.tensor([float(S["gains"][n][key]["g"]) for n in names]).median())}
    return out, meta


# ================================================================ replay
def cmd_replay(out, ks):
    d6.replay(out, ks)                                # prints REPLAY OK k=10,20 / STATE SAVED / ALLDONE replay; exits on mismatch
    return 0


def load_states(sdir):
    rj = json.load(open(os.path.join(sdir, "replay.json")))
    mine = md5f(os.path.realpath(d6.__file__))
    if rj.get("provenance", {}).get("self") != mine:  # the states were written by the same d6_onestep.py (cam S3's rule in D6)
        print("STATE MD5 MISMATCH: replay.json written by d6_onestep.py %s, the installed one is %s" % (
            rj.get("provenance", {}).get("self"), mine), flush=True)
        sys.exit(1)
    saved = {int(k_): v_["md5"] for k_, v_ in rj["states"].items()}
    out = {}
    for k in STATES:
        fn = os.path.join(sdir, "state_k%d.pt" % k)
        md = md5f(fn)
        if saved.get(k) != md:
            print("STATE MD5 MISMATCH k=%d: file %s, STATE SAVED %s" % (k, md, saved.get(k)), flush=True)
            sys.exit(1)
        out[k] = torch.load(fn, map_location=DEV)
        log("STATE k=%d md5 %s match (STATE SAVED)" % (k, md))
    check_f1c(out)
    return out, rj


def check_f1c(states):
    """cam fix 2: before the readout uses a state, ys.held(theta_k) against F1c's logged held-out at EVERY state used (not only
    the replay's pinned k = 10, 20, 150, 500).  F1c = d4_onestep.F1C (json + md5 pin), the arm at rate LR; tolerance REL_F1C
    (d6 replay's).  GPU: a miss prints REPLAY MISMATCH and stops (exit 1).  CPU (smoke): printed and flagged, not stopped
    (CPU arithmetic is not F1c's; as d4_onestep's CPU rebuild flags)."""
    path, want = d4.F1C
    got = md5f(path)
    if got != want:
        print("REPLAY MISMATCH: F1c json %s md5 %s, pinned %s" % (path, got, want), flush=True)
        sys.exit(1)
    ref = None
    for arm in json.load(open(path))["res"]:
        if abs(float(arm["arm"]["lr0"]) - LR) < 1e-12:
            ref = {int(k_): float(h_) for k_, _, h_ in arm["hl"]}
    if ref is None:
        print("REPLAY MISMATCH: no F1c arm at rate %r in %s" % (LR, path), flush=True)
        sys.exit(1)
    for k, S in states.items():
        if k not in ref:
            print("REPLAY MISMATCH k=%d: F1c logs no held-out at this state" % k, flush=True)
            sys.exit(1)
        with torch.no_grad():
            h = ys.held({n: S["theta"][n].to(DEV).detach() for n in S["names"]})
        rel = abs(h - ref[k]) / abs(ref[k])
        if rel <= REL_F1C:
            print("STATE MATCHES F1c k=%d: held-out %.10g vs F1c %.10g (rel %.3g <= %.0e)" % (k, h, ref[k], rel, REL_F1C), flush=True)
        elif DEV == "cuda":
            print("REPLAY MISMATCH k=%d: held-out %.10g vs F1c %.10g (rel %.3g > %.0e)" % (k, h, ref[k], rel, REL_F1C), flush=True)
            sys.exit(1)
        else:
            print("CPU F1c CHECK k=%d: held-out %.10g vs F1c %.10g (rel %.3g > %.0e; the GPU run stops here with REPLAY MISMATCH)"
                  % (k, h, ref[k], rel, REL_F1C), flush=True)


def bias_lw_line():
    """contract L39: at k = 150 the LOGGED bias_lw (OH1 v4 CE summary, phase 100 < k <= 300, seed 5's THEORY CHECKS line)"""
    try:
        lines = open(OHCE_SUMMARY).read().splitlines()
        hits = [i for i, l_ in enumerate(lines) if "corrected-estimator bias" in l_]
        return "%s (md5 %s) L%d: %s" % (OHCE_SUMMARY, md5f(OHCE_SUMMARY), hits[1] + 1, lines[hits[1]].strip()) if len(hits) > 1 \
            else "bias_lw line not found in %s" % OHCE_SUMMARY
    except OSError as e_:
        return "bias_lw not read (%s)" % e_


def cmd_readout(sdir, out):
    newdir(out)
    torch.backends.cuda.matmul.allow_tf32 = False
    Ss, rj = load_states(sdir)
    sets, ov = draw_sets(rj)
    XF, YF = sets["F"]
    soapm = SOAP([torch.zeros(2, 2, device=DEV, requires_grad=True)])   # project / project_back only (state passed in)
    R = {"script": "s5c_readout.py", "self_md5": md5f(os.path.realpath(__file__)), "mode": "smoke" if SMOKE else "full",
         "cfg": CFG, "C_F": C_F, "C_tags": C_TAG, "labels": LABEL, "overlaps": ov, "states": {}, "states_dir": sdir,
         "replay_provenance": rj.get("provenance"), "torch": torch.__version__, "device": DEV}
    R["cap_factors"] = CAPF
    log("S5C readout: states %s; scored %d batches x F %d; candidates %s; C_i (F, fixed before the run) %s; cap factor per "
        "candidate (x its own rho^ estimate) %s; LABELS: %s" % (STATES, CFG["nb"], CFG["nf"], CANDS, C_F, CAPF, LABEL))
    tabs = {}
    for k in STATES:
        S = Ss[k]
        th64 = {n: S["theta"][n].to(DEV).to(F64) for n in S["names"]}
        L0 = seq_loss(th64, XF, YF)
        D4 = d4_setup(k, S, sets)
        dL = {c_: torch.empty(CFG["nb"], CFG["nf"], dtype=F64) for c_ in CANDS}
        D1 = {c_: torch.empty(CFG["nb"], CFG["nf"], dtype=F64) for c_ in CANDS}
        metas = []
        for b in range(CFG["nb"]):
            xb, yb = sets["B"][b]
            ds, meta = candidates(k, S, D4, xb, yb, soapm)
            for c_ in CANDS:
                dl_, d1_ = score(th64, ds[c_], XF, YF, L0)
                if not (torch.isfinite(dl_).all() and torch.isfinite(d1_).all()):
                    investigate("k=%d batch %d %s: non-finite dL_F or D1 (step %s; class per CHARTER L390: a step known only "
                                "by an estimate is 'left R or unclassified', never 'inside R')" % (k, b, c_, meta.get(c_)))
                dL[c_][b], D1[c_][b] = dl_, d1_
            metas.append(meta)
        tabs[k] = dL
        st = {"d4": D4["info"], "batches": metas, "cand": {}}
        capcnt = {c_: sum(int(m_[c_]["capped"]) for m_ in metas) for c_ in CANDS}
        log("k=%d per candidate (dL_F = real-loss decrease on F, mean over %d batches x %d seqs; D1 = order-1 prediction; E12 (b) "
            "crossed SE; E12 (d) resolvability; cap-set count):" % (k, CFG["nb"], CFG["nf"]))
        for c_ in CANDS:
            e_ = e12(dL[c_])
            e1 = e12(D1[c_])
            ed = e12(D1[c_] - dL[c_])
            res = d4.e12_resolve(e_)
            st["cand"][c_] = {"dL": e_, "D1": e1, "D1_minus_dL": ed, "resolvability": res, "capset": capcnt[c_],
                              "D1_over_dL": e1["mean"] / e_["mean"] if e_["mean"] != 0 else None}
            tag = "" if c_ not in CAPLAB else (" [%s %d/%d]" % (CAPLAB[c_], capcnt[c_], CFG["nb"]) if capcnt[c_] else "")
            print("  %-5s dL_F %.6g (SE %.3g) %-17s | D1 %.6g (SE %.3g) | D1 - dL_F %.4g (SE %.3g) | D1/dL_F %s%s%s%s" % (
                c_, e_["mean"], e_["se"], res, e1["mean"], e1["se"], ed["mean"], ed["se"],
                "%.4g" % st["cand"][c_]["D1_over_dL"] if st["cand"][c_]["D1_over_dL"] is not None else "n/a", tag,
                " (oracle; not ranked)" if c_.startswith("D4") else "", (" [" + D6LAB + "]") if c_.startswith("D6") else ""),
                flush=True)
        a31 = e12(dL["D4A3"] - dL["D4A1"])
        st["D4_A3_minus_A1"] = a31
        print("  D4 A3 - A1 (within-D4 contrast, oracle): %.6g (E12 crossed SE %.3g)" % (a31["mean"], a31["se"]), flush=True)
        if k == 150:
            st["bias_lw_logged"] = bias_lw_line()
            print("  k=150 logged bias_lw beside the D6 rows: %s" % st["bias_lw_logged"], flush=True)
        for c_ in ("D3", "D6a", "D6b"):
            st["cand"][c_]["eta_mean"] = sum(m_[c_]["eta"] for m_ in metas) / len(metas)
        R["states"][str(k)] = st
        pf = os.path.join(out, "perseq_k%d.pt" % k)
        torch.save({"L0": L0.cpu(), "dL": dL, "D1": D1, "order": "candidate -> (batch, F sequence)", "cands": CANDS}, pf)
        st["perseq"] = {"path": pf, "md5": md5f(pf)}
        log("PERSEQ k=%d %s md5 %s" % (k, pf, st["perseq"]["md5"]))
    # ---- pairs on the unit's cross-state mean contrast (contract L11): U_ij = C_j dL(d_i) - C_i dL(d_j), mean over states
    pairs = {}
    allp = [(a_, b_) for i_, a_ in enumerate(RANKED) for b_ in RANKED[i_ + 1:]]
    for a_, b_ in allp:
        U = sum(C_F[b_] * tabs[k][a_] - C_F[a_] * tabs[k][b_] for k in STATES) / len(STATES)
        e_ = e12(U)
        tval = e_["mean"] / e_["se"] if e_["se"] > 0 else float("nan")
        fam = next((p_ for p_, x_, y_ in FAMILY if {x_, y_} == {a_, b_}), None)
        out_ = ("settled: %s more decrease per flop" % (a_ if e_["mean"] > 0 else b_)) if abs(tval) > TCRIT else "unresolved"
        per_state = {}
        for k in STATES:
            ek = e12(C_F[b_] * tabs[k][a_] - C_F[a_] * tabs[k][b_])
            per_state[str(k)] = {"mean": ek["mean"], "se": ek["se"]}
        capc = {c_: [R["states"][str(k)]["cand"][c_]["capset"] for k in STATES] for c_ in (a_, b_)}
        pairs["%s_%s" % (a_, b_)] = {"family": fam, "U": e_, "t": tval, "outcome": out_ if fam else "record only: " + out_,
                                     "per_state_record": per_state, "capset_per_state": capc}
        lab = (" [" + D6LAB + "]") if any(c_.startswith("D6") for c_ in (a_, b_)) else ""
        lab += " [yardstick: S is a reference point, not a result about SOAP]" if "S" in (a_, b_) else ""
        print("PAIR %-4s %s vs %s: U mean %.6g (E12 (b) two-term SE %.3g = batch %.3g (+) sequence %.3g; MS_e-corrected %s), "
              "t %.3f vs %.2f -> %s ; cap-set counts per state %s ; per-state record %s%s" % (
                  fam or "rec", a_, b_, e_["mean"], e_["se"], e_["se_batch_part"], e_["se_seq_part"],
                  d4.sefmt(e_["se_mse_corrected"]), tval, TCRIT, pairs["%s_%s" % (a_, b_)]["outcome"], capc,
                  {k_: "%.4g±%.2g" % (v_["mean"], v_["se"]) for k_, v_ in per_state.items()}, lab), flush=True)
    a31 = e12(sum(tabs[k]["D4A3"] - tabs[k]["D4A1"] for k in STATES) / len(STATES))
    R["pairs"], R["D4_A3_minus_A1_cross_state"] = pairs, a31
    print("D4 A3 - A1 cross-state mean (oracle, record): %.6g (SE %.3g)" % (a31["mean"], a31["se"]), flush=True)
    R["counts"] = CNT
    R["timing_s"] = time.time() - T0
    with open(os.path.join(out, "results.json"), "w") as fh:
        json.dump(R, fh, indent=1, default=str)
    log("results %s md5 %s ; counts %s" % (os.path.join(out, "results.json"), md5f(os.path.join(out, "results.json")), CNT))
    return 0


def main():
    a = sys.argv[1:]
    log("s5c_readout.py md5 %s ; mode %s ; device %s ; cfg %s" % (md5f(os.path.realpath(__file__)), a[:1], DEV, CFG))
    for mod in (d6, d4, oh1, bso, sg, ys, sys.modules["soap"]):
        log("import md5 %s  %s" % (md5f(mod.__file__), os.path.realpath(mod.__file__)))
    if len(a) == 2 and a[0] == "replay":
        return cmd_replay(a[1], STATES)
    if len(a) == 3 and a[0] == "readout":
        rc = cmd_readout(a[1], a[2])
        if rc == 0:
            print("S5C DONE", flush=True)
        return rc
    if len(a) == 2 and a[0] == "smoke":
        sd, od = os.path.join(a[1], "states"), os.path.join(a[1], "readout")
        d6.replay(sd, STATES)
        rc = cmd_readout(sd, od)
        if rc == 0:
            print("S5C SMOKE OK", flush=True)
        return rc
    sys.exit(__doc__)


if __name__ == "__main__":
    sys.exit(main())
