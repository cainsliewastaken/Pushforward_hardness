#!/usr/bin/env python
"""s5c_readout.py (staged for bench/s5c_readout.py) -- S5COMMON rev 1.5 (contract bs_optimizer/active/inbox/
2026-12-14_0219_propose-next_active.md, md5 ac4fb739435108c3d5916181102ae291; base rev 1.4).  rev 1.5 changes only: one cap rule for
the ranked candidates (D3-gD capped at 0.999 rho^_24, D6's unit-direction batch root test; rho^_32 and whether the signed cap
|eta| <= rho^_32 would have bound are logged as a record), C_i of D3 = 79.14 + c_num, the D3 / D6 labels, run label
s5c_readout15_ce_s5.  Where the older text below differs, this paragraph holds.  Earlier history: rev 1.4 (code_r17: rev 1.4 L35, TF32 / pool md5 of the overlap
check, see POOL_PIN; otherwise rev 1.3 as below) (contract bs_optimizer/active/inbox/
2026-11-30_1945_active-admin_S5COMMON-readout-rev1.3.md, md5 d247152572e4988bb68a4a529859bc6a, CONSOLIDATED ALL_FOUR_PASS).
r15 (rev 1.3): no candidate's O4 scale takes its numerator from the memory that defines its own direction.  D3-gD, D6-a, D6-b
are scaled by eta = -gbar_Dh.u / u^T G u with gbar_Dh the mean training-loss gradient at theta_k on HALF h of set D
(D1 = rows 0..nd/2-1, D2 = rows nd/2..nd-1 of the seed-31001 draw; GPU generator, TF32 off, as rev 1.2's D), h in {1, 2};
directions and denominators unchanged (D3-gD: u = d_S, batch denominator u^T G_B u: a NEW stand-in, neither D3's eta*_B nor
eta*_D, tm5 W-E1; D6-a/b: D6's step rule, batch denominator).  Each family pair is tested once per half; it settles only
where both halves settle in the same direction (D6 rev 4.8's agreement rule), else "unresolved".  The readout REUSES the
saved replay states (no replay): a full readout refuses any state whose md5 is not the contract's (L22).  RUN label
s5c_readout13_ce_s5 (am4 W-I2).  Non-finite values stop the run: INVESTIGATE, exit 8; none is rewritten.  The rev 1.2
text below describes the unchanged parts (S, D4 arms, sets, scoring).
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
                             the step's own batch, unit direction, rescaled: BEST_STEP Thm 3.1; a labelled estimate) [rev 1.5: capped at 0.999 rho^_24;
                             rho^_32 is a record only];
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
RCAP_D3 = 1.0                                         # D3's signed cap |eta| <= 1.0 rho^_32: rev 1.5 record only, enters no step or score
CAPF = {"D3gD": RCAP, "D6a": RCAP, "D6b": RCAP, "D4A3": RCAP}      # one cap factor per candidate, printed (rev 1.5: one rule)
REL_F1C = 1e-6                                        # d6 replay's held-out tolerance (rel), used for every state (cam fix 2)

# ------------------------------------------------------------ contract constants (rev 1.2); a full readout refuses any change
CON = dict(states=[150, 300, 500, 550], nb=8, seed_b0=41000, nf=1024, seed_f=31021, nd=1024, seed_d=31001,
           nsig=56, seed_sig0=41008, lsit=250, nrho=256)
# rev 1.3 L22: the saved replay states, read by md5 (no replay); a full readout refuses any other file
STATE_PINS = {150: "5cdec3c8e22cdb2cd93a933d38d86dd5", 300: "ce8098602bb46a914919a7dd4d81d90f",
              500: "e5fc3049803e01c81a104c6176cd5674", 550: "2458422d398713503f5bdca2caeb74a1"}
FORCE_NONFINITE = os.environ.get("S5C_SMOKE_FORCE_NONFINITE") == "1"   # smoke-only: proves the exit-8 path; refused when GATE is set
CFG = dict(CON)
if SMOKE:
    CFG.update(states=[150], nb=1, nf=64, nd=64, nsig=4, lsit=30, nrho=64)
if not SMOKE and (ys.SEED, LR, K, ys.T, ys.V, ys.D, ys.NB, ys.B) != (5, 0.025, 600, 32, 256, 48, 2, 32):
    sys.exit("s5c_readout.py: a full run needs seed 5, rate 0.025, K 600 and the contract's model")
STATES = CFG["states"]
if FORCE_NONFINITE and (not SMOKE or os.environ.get("GATE")):
    sys.exit("s5c_readout.py: S5C_SMOKE_FORCE_NONFINITE is smoke-only (GATE unset, smoke sizes)")
# rev 1.4 L35 (code_r17, TF32POOL M2-M3): the training pool of the overlap check is drawn at the replay's flags (TF32 on) and its md5
# (pool[0] of bso.make_pool(600), as gpu_replay_test.py L33) must be POOL_PIN on GPU; on the CPU smoke it is not checkable
# ("POOL MD5 NOT CHECKED (cpu)"), unless S5C_SMOKE_POOL_MD5 (smoke only) gives a value to compare, to exercise the stop.
POOL_PIN = "718b0b1ba5c9ac500396aa6699f3d693"
POOL_WANT = POOL_PIN if DEV != "cpu" else os.environ.get("S5C_SMOKE_POOL_MD5")
if os.environ.get("S5C_SMOKE_POOL_MD5") is not None and (not SMOKE or os.environ.get("GATE") or DEV != "cpu"):
    sys.exit("s5c_readout.py: S5C_SMOKE_POOL_MD5 is smoke-only (GATE unset, YDEV=cpu)")
# rev 1.5 (F units, FL1): S 4.14; D3-gD 4.14 + 3.0 + 72.0 + c_num (cap at K = 24, as D6); D6-a 10.1 + 72.0 + c_num; D6-b 12.6 + 72.0 + c_num.
# c_num = the 512-sequence numerator gradient per step (a stand-in for a design's fresh-sequence numerator; km3 W4: it prices
# a design's per-step numerator, not this run's compute, which draws gbar_Dh once per state): 512 / ys.B = 16 batch-equivalent
# gradients x 3.0 F (forward + backward, FL1) = 48.0 F.  [audit point: the count is fixed here at code audit (cam, km3)]
C_NUM = 48.0
C_BASE = {"S": 4.14, "D3gD": 4.14 + 3.0 + 72.0, "D6a": 10.1 + 72.0, "D6b": 12.6 + 72.0, "D4A1": 7.14, "D4A3": 12.1}
NUMC = ("D3gD", "D6a", "D6b")                         # the independent-numerator candidates (scaled per half h)
HALVES = (1, 2)
C_TAG = {"D4A3": "provisional (A3 ~12.1 at oracle)"}
BASES = ["S", "D3gD", "D4A1", "D4A3", "D6a", "D6b"]
CANDS = ["S", "D3gD_1", "D3gD_2", "D4A1", "D4A3", "D6a_1", "D6a_2", "D6b_1", "D6b_2"]
RANKED = ["S", "D3gD", "D6a", "D6b"]
FAMILY = [("P1", "D3gD", "D6a"), ("P2", "D3gD", "D6b"), ("P3", "D6a", "D6b")]


def base_of(c_):
    return c_.split("_")[0]


def cost(c_, cnum):
    """C_i for candidate key c_ (half suffix ignored); cnum = c_num (decision) or 0.0 (tm5 W-E2 record)"""
    b_ = base_of(c_)
    return C_BASE[b_] + (cnum if b_ in NUMC else 0.0)


def key(b_, h):
    """the score-table key of base candidate b_ read with numerator half h (S has no half: one table for both)"""
    return "%s_%d" % (b_, h) if b_ in NUMC else b_
TCRIT = 2.64                                          # |t_7| two-sided Bonferroni over 3 tests: family rate 0.10 (|t_7| > 2.64 gives 0.1003; L11)
D6LAB = ("at the derived ppool gain; BESTGAIN read it on OH1 v4 states, not on these; its CE per-step best g is censored at 1, "
         "so a better gain is not excluded")           # rev 1.5 Decision
ROWTAG = "1 seed, CE only, single synthetic problem, 4 states, one step (not training per flop), preliminary"   # rev 1.5 Reading
CAPLAB = {"D3gD": "cap-set (at 0.999·rho^_24, batch, unit-direction estimate; may have left R)",
          "D6a": "cap-set (at 0.999·rho^_24, batch, unit-direction estimate; may have left R)",
          "D6b": "cap-set (at 0.999·rho^_24, batch, unit-direction estimate; may have left R)",
          "D4A3": "c* cap-set (at 0.999·rho^_32 on 256 rows of D; D4's own c*)"}
OHCE_SUMMARY = os.path.join(os.environ["SCRATCH"], "hn_logs/bso_OH1_v4_ce/summary_v4.txt")
LABEL = ("1 seed (5), CE only, single problem (synthetic bench), 4 states, preliminary.  One step, not training per flop (§8 L191).  "
         "rev 1.5: D3-gD, D6-a, D6-b are capped at 0.999 rho^_24 (one cap rule; D3's signed rho^_32 cap is a record only) and take the independent numerator gbar_Dh (set D 31001 halves, GPU generator, TF32 off; the D6 "
         "TEST used D seed 63000 on the CPU stream, this run 31001: tm5 W-E3, km3 W3); D3-gD is a new stand-in (D numerator, batch "
         "denominator), neither D3's eta*_B nor eta*_D (tm5 W-E1); a pair settles only where both halves agree.  Each half's "
         "E12 (b) crossed SE has batch dof %d (am4 W-I3).  c_num %.1f F is printed and each family pair's mean is recorded at "
         "c = c_num (decision) and c = 0 (tm5 W-E2).  "
         "D6 rows: %s.  P1, P2, P3 and D1 against dL_F feed DERIV S4 now (rev 1.5: BESTGAIN has reported).  "
         "The dropped 256-pool rho^ check rests on F21's CE row (own caps within factor 2 at all 40 CE points); an MSE extension "
         "needs it back (F21 MSE GN direction, out 12/20) (km3 W1).  Family false-settle rate <= 0.10 is a property of the "
         "rule (E12 (e) convention), not a prediction (tm5 W10)." % (CFG["nb"] - 1, C_NUM, D6LAB))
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
    sys.exit(8)                                       # rev 1.3 L33 / RUN PLAN 2: INVESTIGATE exits 8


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
    hD_ = CFG["nd"] // 2                               # rev 1.3 L24: D1 = first nd/2 rows, D2 = last nd/2 rows of the seed-31001 draw
    sets["Dh"] = {1: (sets["D"][0][:hD_], sets["D"][1][:hD_]), 2: (sets["D"][0][hD_:], sets["D"][1][hD_:])}
    hF, hD = hashes(sets["F"][0]), hashes(sets["D"][0])
    hD1, hD2 = hashes(sets["Dh"][1][0]), hashes(sets["Dh"][2][0])
    hB = set().union(*[hashes(x) for x, _ in sets["B"]])
    hS = set().union(*[hashes(x) for x, _ in sets["S"]])
    need = (max(STATES) + 1) * ys.B
    try:                                               # code_r17 musts 1-2: the training pool (seed 555 + 1000 (SEED - 5)) at the
        pool, _ = bso.make_pool_at(K, True, POOL_WANT)  # replay's flags (TF32 on), md5 checked; prints its flags and md5 (M1)
    except bso.PoolMD5Mismatch:                        # 'POOL MD5 MISMATCH: got .. want .. INVESTIGATE' printed: no overlap
        sys.exit(8)                                    # check, no reading (rev 1.4 L35, exit 8)
    hP = hashes(pool[0][:need])
    hH = hashes(ys.XH)                                 # held-out set (seed 77 + SEED)
    # D6's ppool shadow along the replay: xsep sequences, one draw of B per shadow reading, generator 7070 + SEED (d6 replay)
    nread = sum(int(v["readings"]) for v in replay_info["states"].values())
    gsep = torch.Generator(device=DEV).manual_seed(7070 + ys.SEED)
    hX = set()
    with bso.tf32_set(True):                           # code_r17 must 1: at the replay's flags (d6.replay drew them at the default)
        print("TF32 FLAGS shadow xsep draws %s" % bso.tf32_flags(), flush=True)
        for _ in range(nread):
            hX |= hashes(ys.draw(ys.B, gsep)[0])
    print("TF32 FLAGS after the overlap draws (readout) %s" % bso.tf32_flags(), flush=True)
    ov = {"D1_D2": len(hD1 & hD2), "F_D": len(hF & hD), "F_scored": len(hF & hB), "F_sigma": len(hF & hS), "F_train": len(hF & hP), "F_held": len(hF & hH),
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
def candidates(k, S, D4, xb, yb, soapm, gD):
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
    # ---- D3-gD (rev 1.3 L27): SOAP's direction u = d_S at eta = -gbar_Dh.u / u^T G_B u, h in {1, 2} (D numerator, the step's
    #      batch denominator: a new stand-in, tm5 W-E1), rev 1.5: capped at RCAP rho^_24(u), D6's root test and unit direction,
    #      two-sided; D3's signed cap (RCAP_D3 rho^_32) is logged as a record only
    u3 = out["S"]
    uGB = bso.uGu(th64, xb, u3)
    CNT["jvp_rows"] += xb.shape[0]
    if not (fin(uGB) and uGB > 0):
        investigate("k=%d D3-gD: u^T G_B u = %r (non-finite or non-positive denominator)" % (k, uGB))
    r32, _, _ = d4.rho32_on(th64, u3, xb)              # record only (rev 1.5)
    CNT["taylor32_rows"] += xb.shape[0]
    if math.isnan(r32) or r32 <= 0:
        investigate("k=%d D3-gD: rho^_32 = %r (non-finite or non-positive record)" % (k, r32))
    un3 = math.sqrt(sum(float((u3[n] ** 2).sum()) for n in names))
    with torch.no_grad():                              # the same call as D6's cap below
        r24, _ = oh1.root_R(p64, {n: u3[n] / un3 for n in names}, xb, d6.KR)
    CNT["taylor24_rows"] += xb.shape[0]
    r24 = r24 / un3
    if math.isnan(r24) or r24 <= 0:
        investigate("k=%d D3-gD: rho^_24 = %r (unclassified, never \"inside R\")" % (k, r24))
    for h in HALVES:
        num = dotd(gD[h], u3)
        if not fin(num):
            investigate("k=%d D3-gD half %d: gbar_D%d.u = %r (non-finite numerator)" % (k, h, h, num))
        es = -num / uGB
        e3 = es if math.isinf(r24) else math.copysign(min(abs(es), RCAP * r24), es)
        out[key("D3gD", h)] = {n: e3 * u3[n] for n in names}
        meta[key("D3gD", h)] = {"eta_star_D": es, "eta_star_D_label": "[gbar on D%d (512 seqs), batch denominator: a stand-in]" % h,
                                "eta": e3, "rho24": r24, "cap_factor": RCAP, "capped": bool(abs(e3) < abs(es)),
                                "negative": bool(es < 0), "noedge": bool(math.isinf(r24)),
                                "rho32_record": r32, "signed_cap32_would_bind_record": bool(abs(es) > RCAP_D3 * r32)}
    # ---- D4 arms (oracle; not ranked): d = -s G~+ ((1 - g) m- + g x^_b), per tensor g (d4_onestep.one_state arms)
    Ar = D4["Aop"]({n: v.to(F64) for n, v in sg.grad_on(th64, xb, yb).items()})
    CNT["grad_rows"] += xb.shape[0]
    for lab, gv, s in (("D4A1", D4["gI"], D4["c"]), ("D4A3", D4["g3"], D4["cstar"])):
        out[lab] = {n: -s * ((1 - float(gv[i])) * D4["Am"][n] + float(gv[i]) * Ar[n]) for i, n in enumerate(names)}
        meta[lab] = {"scale": s, "capped": bool(lab == "D4A3" and D4["info"]["cstar_capset"])}
    # ---- D6-a, D6-b: "D6's step rule on SOAP's memory" (d6_onestep onestep arms awa, bwb), lam_sh from the replay's shadow;
    #      rev 1.3 L29: O4 scale with numerator gbar_Dh.u in place of the self-projection <mix, u> (d6_onestep.py L489-492)
    mh = {n: so[n]["exp_avg"] / (1.0 - B1 ** s_) for n in names}                  # m^_{k-1}, exponent = state["step"]
    for lab, keyg, prior_b in (("D6a", "a", False), ("D6b", "b", True)):
        mix = {}
        for n in names:
            g_ = float(S["gains"][n][keyg]["g"])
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
        uGu = bso.uGu({n: v.detach() for n, v in th.items()}, xb, u)
        CNT["jvp_rows"] += xb.shape[0]
        if not (fin(uGu) and uGu > 0):
            investigate("k=%d %s: u^T G u = %r (non-finite or non-positive denominator)" % (k, lab, uGu))
        a1_self = sum(float((PB(n, mix[n]).double() * u[n].double()).sum()) for n in names)   # record only (the old numerator)
        un = math.sqrt(sum(float((u[n].double() ** 2).sum()) for n in names))
        with torch.no_grad():
            rho, _ = oh1.root_R(p64, {n: u[n].double() / un for n in names}, xb, d6.KR)
        CNT["taylor24_rows"] += xb.shape[0]
        rho = rho / un
        if math.isnan(rho) or rho <= 0:
            investigate("k=%d %s: rho^_24 = %r (unclassified, never \"inside R\")" % (k, lab, rho))
        for h in HALVES:
            num = dotd(gD[h], u)
            if not fin(num):
                investigate("k=%d %s half %d: gbar_D%d.u = %r (non-finite numerator)" % (k, lab, h, h, num))
            es = -num / uGu
            eta = es if math.isinf(rho) else math.copysign(min(abs(es), RCAP * rho), es)
            out[key(lab, h)] = {n: (eta * u[n]).to(F64) for n in names}
            meta[key(lab, h)] = {"eta_star_D": es, "eta": eta, "rho24": rho, "capped": bool(abs(eta) < abs(es)),
                                 "negative": bool(es < 0), "noedge": bool(math.isinf(rho)),
                                 "eta_self_record": -a1_self / uGu,
                                 "g_median": float(torch.tensor([float(S["gains"][n][keyg]["g"]) for n in names]).median())}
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
        if not SMOKE and STATE_PINS.get(k) != md:
            print("STATE MD5 MISMATCH k=%d: file %s, contract pin %s (rev 1.3 L22: the saved replay states, reused)" % (
                k, md, STATE_PINS.get(k)), flush=True)
            sys.exit(1)
        out[k] = torch.load(fn, map_location=DEV)
        log("STATE k=%d md5 %s match (STATE SAVED%s)" % (k, md, "" if SMOKE else "; contract pin, rev 1.3 L22"))
    check_f1c(out)
    return out, rj


def check_f1c(states):
    """code_r16 (tm5's ruling, S5COMMON_theory.md): F1c is a DIFFERENT trajectory from F20's replay, so its held-out is not a
    reference for these states.  The stop is the state md5 identity (load_states above: STATE SAVED + contract pins).  Here F1c's
    logged held-out at each state k >= 150 is printed only as a cross-run record, with no tolerance, and never stops.  A
    non-finite held-out of the state itself is an INVESTIGATE (exit 8)."""
    path, want = d4.F1C
    got = md5f(path)
    ref = {}
    for arm in json.load(open(path))["res"]:
        if abs(float(arm["arm"]["lr0"]) - LR) < 1e-12:
            ref = {int(k_): float(h_) for k_, _, h_ in arm["hl"]}
    for k, S in states.items():
        with torch.no_grad():
            h = ys.held({n: S["theta"][n].to(DEV).detach() for n in S["names"]})
        if not math.isfinite(h):
            print("INVESTIGATE k=%d: held-out of the reused state is nonfinite: STOP" % k, flush=True)
            sys.exit(8)
        if k < 150:
            continue
        r = ("F1c %.10g, rel %.3g" % (ref[k], abs(h - ref[k]) / abs(ref[k]))) if k in ref else "F1c logs no held-out at this k"
        print("CROSS-RUN RECORD k=%d (different trajectory; no tolerance): held-out %.10g; %s; F1c json %s md5 %s (pin %s)"
              % (k, h, r, path, got, want), flush=True)


def bias_lw_line():
    """contract L39: at k = 150 the LOGGED bias_lw (OH1 v4 CE summary, phase 100 < k <= 300, seed 5's THEORY CHECKS line)"""
    try:
        lines = open(OHCE_SUMMARY).read().splitlines()
        hits = [i for i, l_ in enumerate(lines) if "corrected-estimator bias" in l_]
        return "%s (md5 %s) L%d: %s" % (OHCE_SUMMARY, md5f(OHCE_SUMMARY), hits[1] + 1, lines[hits[1]].strip()) if len(hits) > 1 \
            else "bias_lw line not found in %s" % OHCE_SUMMARY
    except OSError as e_:
        return "bias_lw not read (%s)" % e_


def gbar_half(th64, xD, yD):
    """rev 1.3 L27/L29: the mean training-loss gradient at theta_k on one half of set D (512 sequences; float64, chunks of 128,
    equal-size chunks so the chunk mean is the half's mean)"""
    acc, nch = None, 0
    for i in range(0, xD.shape[0], 128):
        g = sg.grad_on(th64, xD[i:i + 128], yD[i:i + 128])
        acc = g if acc is None else {n: acc[n] + g[n] for n in g}
        nch += 1
    CNT["grad_rows"] += xD.shape[0]
    return {n: v / nch for n, v in acc.items()}


def pair_test(tabs, a_, b_, h, cnum):
    """U_ij(b,s) = C_j dL(d_i) - C_i dL(d_j), mean over states (contract L11), with numerator half h"""
    ka, kb = key(a_, h), key(b_, h)
    ca, cb = cost(ka, cnum), cost(kb, cnum)
    U = sum(cb * tabs[k][ka] - ca * tabs[k][kb] for k in STATES) / len(STATES)
    e_ = e12(U)
    if not SMOKE and not (fin(e_["mean"]) and fin(e_["se"]) and e_["se"] > 0):
        investigate("pair %s-%s half %d: U mean %r, SE %r (non-finite or zero SE in a full readout)" % (a_, b_, h, e_["mean"], e_["se"]))
    tval = e_["mean"] / e_["se"] if (fin(e_["se"]) and e_["se"] > 0) else float("nan")
    win = (a_ if e_["mean"] > 0 else b_) if (fin(tval) and abs(tval) > TCRIT) else None
    return e_, tval, win


def cmd_readout(sdir, out):
    newdir(out)
    torch.backends.cuda.matmul.allow_tf32 = False
    Ss, rj = load_states(sdir)
    sets, ov = draw_sets(rj)
    XF, YF = sets["F"]
    soapm = SOAP([torch.zeros(2, 2, device=DEV, requires_grad=True)])   # project / project_back only (state passed in)
    R = {"script": "s5c_readout.py", "self_md5": md5f(os.path.realpath(__file__)), "mode": "smoke" if SMOKE else "full",
         "cfg": CFG, "C_base": C_BASE, "c_num": C_NUM, "C_tags": C_TAG, "labels": LABEL, "overlaps": ov, "states": {},
         "states_dir": sdir, "replay_provenance": rj.get("provenance"), "torch": torch.__version__, "device": DEV,
         "state_pins": STATE_PINS, "run_label": "s5c_readout15_ce_s5"}
    R["cap_factors"] = CAPF
    log("S5C readout (rev 1.5): states %s; scored %d batches x F %d; candidates %s; C_i base (F, fixed before the run) %s + "
        "c_num %.1f F for %s; cap factor per candidate (x its own rho^ estimate) %s; LABELS: %s" % (
            STATES, CFG["nb"], CFG["nf"], CANDS, C_BASE, C_NUM, list(NUMC), CAPF, LABEL))
    print("C_NUM %.1f F (512-sequence numerator gradient per step; family pairs decided at c = c_num, recorded at c = 0)" % C_NUM,
          flush=True)
    tabs = {}
    for k in STATES:
        S = Ss[k]
        th64 = {n: S["theta"][n].to(DEV).to(F64) for n in S["names"]}
        L0 = seq_loss(th64, XF, YF)
        D4 = d4_setup(k, S, sets)
        gD = {}
        for h in HALVES:
            with d4.tf32_off():
                gD[h] = gbar_half(th64, *sets["Dh"][h])
            if FORCE_NONFINITE and h == 1:
                nm = S["names"][0]
                gD[h][nm] = gD[h][nm].clone()
                gD[h][nm].view(-1)[0] = float("nan")
                log("SMOKE: S5C_SMOKE_FORCE_NONFINITE injected a NaN into gbar_D1 (proves the exit-8 path)")
            gn = normd(gD[h])
            log("k=%d gbar_D%d: %d sequences, |gbar| %.6g" % (k, h, sets["Dh"][h][0].shape[0], gn))
        dL = {c_: torch.empty(CFG["nb"], CFG["nf"], dtype=F64) for c_ in CANDS}
        D1 = {c_: torch.empty(CFG["nb"], CFG["nf"], dtype=F64) for c_ in CANDS}
        metas = []
        for b in range(CFG["nb"]):
            xb, yb = sets["B"][b]
            ds, meta = candidates(k, S, D4, xb, yb, soapm, gD)
            for c_ in CANDS:
                dl_, d1_ = score(th64, ds[c_], XF, YF, L0)
                if not (torch.isfinite(dl_).all() and torch.isfinite(d1_).all()):
                    investigate("k=%d batch %d %s: non-finite dL_F or D1 (step %s; class per CHARTER L390: a step known only "
                                "by an estimate is 'left R or unclassified', never 'inside R')" % (k, b, c_, meta.get(c_)))
                dL[c_][b], D1[c_][b] = dl_, d1_
            metas.append(meta)
        tabs[k] = dL
        st = {"d4": D4["info"], "batches": metas, "cand": {}, "gbar_norm": {str(h): normd(gD[h]) for h in HALVES}}
        capcnt = {c_: sum(int(m_[c_]["capped"]) for m_ in metas) for c_ in CANDS}
        negcnt = {c_: sum(int(m_[c_].get("negative", False)) for m_ in metas) for c_ in CANDS}
        log("k=%d per candidate (dL_F = real-loss decrease on F, mean over %d batches x %d seqs; D1 = order-1 prediction; E12 (b) "
            "crossed SE, batch dof %d; E12 (d) resolvability; cap-set count; eta < 0 count):" % (k, CFG["nb"], CFG["nf"], CFG["nb"] - 1))
        for c_ in CANDS:
            e_ = e12(dL[c_])
            e1 = e12(D1[c_])
            ed = e12(D1[c_] - dL[c_])
            res = d4.e12_resolve(e_)
            st["cand"][c_] = {"dL": e_, "D1": e1, "D1_minus_dL": ed, "resolvability": res, "capset": capcnt[c_],
                              "eta_negative": negcnt[c_], "D1_over_dL": e1["mean"] / e_["mean"] if e_["mean"] != 0 else None}
            bc = base_of(c_)
            tag = "" if bc not in CAPLAB else (" [%s %d/%d]" % (CAPLAB[bc], capcnt[c_], CFG["nb"]) if capcnt[c_] else "")
            tag += " [eta < 0 on %d/%d batches]" % (negcnt[c_], CFG["nb"]) if negcnt[c_] else ""
            r_ = st["cand"][c_]["D1_over_dL"]
            print("  %-7s dL_F %.6g (SE %.3g) %-17s | D1 %.6g (SE %.3g) | D1 - dL_F %.4g (SE %.3g) | D1/dL_F %s%s%s%s [%s]" % (
                c_, e_["mean"], e_["se"], res, e1["mean"], e1["se"], ed["mean"], ed["se"],
                "%.4g" % r_ if r_ is not None else "undefined (dL_F mean 0)", tag,
                " (oracle; not ranked)" if c_.startswith("D4") else "", (" [" + D6LAB + "]") if c_.startswith("D6") else "",
                ROWTAG), flush=True)
        for h in HALVES:
            m_ = [mm[key("D3gD", h)] for mm in metas]
            print("D3 RECORD k=%d half D%d (enters no score): signed cap |eta| <= %.1f rho^_32 would have bound on %d/%d batches; "
                  "rho^_32 per batch %s; rho^_24 per batch %s" % (
                      k, h, RCAP_D3, sum(int(x_["signed_cap32_would_bind_record"]) for x_ in m_), len(m_),
                      ["%.6g" % x_["rho32_record"] for x_ in m_], ["%.6g" % x_["rho24"] for x_ in m_]), flush=True)
        a31 = e12(dL["D4A3"] - dL["D4A1"])
        st["D4_A3_minus_A1"] = a31
        print("  D4 A3 - A1 (within-D4 contrast, oracle): %.6g (E12 crossed SE %.3g)" % (a31["mean"], a31["se"]), flush=True)
        if k == 150:
            st["bias_lw_logged"] = bias_lw_line()
            print("  k=150 logged bias_lw beside the D6 rows: %s" % st["bias_lw_logged"], flush=True)
        for c_ in CANDS:
            if base_of(c_) in NUMC:
                st["cand"][c_]["eta_mean"] = sum(m_[c_]["eta"] for m_ in metas) / len(metas)
        R["states"][str(k)] = st
        pf = os.path.join(out, "perseq_k%d.pt" % k)
        torch.save({"L0": L0.cpu(), "dL": dL, "D1": D1, "order": "candidate -> (batch, F sequence)", "cands": CANDS}, pf)
        st["perseq"] = {"path": pf, "md5": md5f(pf)}
        log("PERSEQ k=%d %s md5 %s" % (k, pf, st["perseq"]["md5"]))
    # ---- pairs (contract L11-12): per numerator half h, U_ij = C_j dL(d_i) - C_i dL(d_j), mean over states; a family pair settles
    #      only where both halves settle in the same direction (agreement rule, rev 1.3 L12); others are a record
    pairs = {}
    allp = [(a_, b_) for i_, a_ in enumerate(RANKED) for b_ in RANKED[i_ + 1:]]
    for a_, b_ in allp:
        fam = next((p_ for p_, x_, y_ in FAMILY if (x_, y_) == (a_, b_)), None)
        per_h, wins = {}, []
        for h in HALVES:
            e_, tval, win = pair_test(tabs, a_, b_, h, C_NUM)
            e0, t0, w0 = pair_test(tabs, a_, b_, h, 0.0)
            per_state = {}
            for k in STATES:
                ka, kb = key(a_, h), key(b_, h)
                ek = e12(cost(kb, C_NUM) * tabs[k][ka] - cost(ka, C_NUM) * tabs[k][kb])
                per_state[str(k)] = {"mean": ek["mean"], "se": ek["se"]}
            per_h[str(h)] = {"U": e_, "t": tval, "settled_toward": win, "U_at_c0_record": e0, "t_at_c0_record": t0,
                             "settled_toward_at_c0_record": w0, "per_state_record": per_state}
            wins.append(win)
        if a_ in NUMC or b_ in NUMC:
            agree = wins[0] is not None and wins[0] == wins[1]
        else:
            agree = wins[0] is not None
        out_ = ("settled: %s more decrease per flop (both numerator halves agree)" % wins[0]) if agree else \
            "unresolved (halves: %s / %s)" % (wins[0] or "unresolved", wins[1] or "unresolved")
        capc = {key(c_, h): [R["states"][str(k)]["cand"][key(c_, h)]["capset"] for k in STATES]
                for c_ in (a_, b_) for h in HALVES}
        pairs["%s_%s" % (a_, b_)] = {"family": fam, "halves": per_h, "outcome": out_ if fam else "record only: " + out_,
                                     "capset_per_state": capc}
        lab = (" [" + D6LAB + "]") if any(c_.startswith("D6") for c_ in (a_, b_)) else ""
        lab += " [yardstick: S is a reference point, not a result about SOAP]" if "S" in (a_, b_) else ""
        for h in HALVES:
            ph = per_h[str(h)]
            print("PAIR %-4s %s vs %s half D%d: U mean %.6g (E12 (b) two-term SE %.3g = batch %.3g (+) sequence %.3g; batch dof %d), "
                  "t %.3f vs %.2f -> %s ; at c = 0 (record): U mean %.6g, t %.3f -> %s" % (
                      fam or "rec", a_, b_, h, ph["U"]["mean"], ph["U"]["se"], ph["U"]["se_batch_part"], ph["U"]["se_seq_part"],
                      CFG["nb"] - 1, ph["t"], TCRIT, ph["settled_toward"] or "unresolved", ph["U_at_c0_record"]["mean"],
                      ph["t_at_c0_record"], ph["settled_toward_at_c0_record"] or "unresolved"), flush=True)
        print("PAIR %-4s %s vs %s OUTCOME: %s ; cap-set counts per state %s%s [%s]" % (
            fam or "rec", a_, b_, pairs["%s_%s" % (a_, b_)]["outcome"], capc, lab, ROWTAG), flush=True)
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
