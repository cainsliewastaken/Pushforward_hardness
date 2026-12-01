#!/usr/bin/env python
"""d3_scale.py -- D3 rev 3.6: O4's order-1 scale along published SOAP's own step at saved/replayed CE states.  MEASURE-ONLY.
Contract: bs_optimizer/active/inbox/2026-11-30_1810_active-admin_D3-o4-scale-on-soap-rev3.6.md (md5 93809a460ebdbe7c29380364ca64a0b9,
CONSOLIDATED ALL_FOUR_PASS, D3_active.md L175-176).  One step only; no end loss is predicted (BEST_STEP §8 L191; F17).  1 seed (5),
6 states, CE only, single-problem (synthetic teacher-sequence bench), preliminary; per state, 2 SE; no family-wise error claim.
Every count, resolvability, band, five-point "below" and branch-(a) guard rule is taken from the shared module measerr.py
(theory/ESTIMATORS.md E12 with tm5's C1-C4), not re-implemented here (code note rev 3.6); r_max = sqrt(0.1) is passed in.
Staged as held/D3/code_r33/bench_d3_scale.py (from code_r31's rev 3.1 file, ead875e6; diff in code_r33/d3_scale.py.r31_to_r36.diff).

Objects at a state theta_k (u = d_SOAP = theta_{k+1} - theta_k, SOAP's own step of call k+1, its own scale c = 1; m = the
bias-corrected first moment of that call, m = Q exp_avg Q^T / (1 - 0.9^t), t = soap.py's own step count, which INCLUDES step k's
batch gradient; G = Psi^T H_l Psi / N with H_l = diag(p) - p p^T the softmax Hessian [truncation: CE loss to order 2 in the output
change, DESIGN L78]; N = sequences x positions, as stepgap.Gv):
  eta*_B = -m.u / (u^T G_B u)    [estimate: batch of step k; m and G_B share that batch, so the ratio is biased (DESIGN O4, E2)]
  eta*_m = -m.u / (u^T G_D u)    [mixed: the design's numerator, set-D operator]
  eta*_D = -g_D.u / (u^T G_D u)  [set-D Phi_1 reference (1024 sequences, seed 31001; KG1 open), a stand-in, never d*, never full-data]
  (DESIGN O4: exact minimiser of Phi_1 along u [truncation: order 1, R dropped, kernel at theta].)
  u^T G u and g.u come from ONE forward-mode product (JVP) of the outputs along u, per sequence:  a_i = mean_t g_it . dz_it,
  b_i = mean_t dz_it^T H_it dz_it  (CE: H = diag p - p p^T, so dz^T H dz = sum p dz^2 - (sum p dz)^2).  g_D.u = mean a_i,
  u^T G_D u = mean b_i; both are cross-checked against big_grad(D).u and u.Gv(D, u) (stepgap.py) at every state (INVESTIGATE if
  the relative difference exceeds 1e-6: a code defect).
  SE (delta method, set D's per-sequence terms): eta*_D = -abar/bbar: Var = [s_a^2/b^2 - 2 a s_ab/b^3 + a^2 s_b^2/b^4] / n;
  eta*_m = -c/bbar: Var = c^2 s_b^2 / (n b^4).  eta*_B: the design's own value, no sampling SE.
  rho32(u): the root test (rootR.radius_from_norms, order 32; order 24 = prefix, reported) on the step's training batch B_k ("batch
  k32", F21/P1's choice) along u/|u| (u normalised to unit norm BEFORE the root test, then rho(u) = rho(u/|u|) / |u|: the P7 overflow
  fix, theory W1).  A labelled estimate of the edge of R (F21: estimate-relative; CE k32 within a factor 2 of the order-32 pool
  reference at 40/40 points; 1 seed, preliminary).  Never R; nothing is ever called "inside R".  r_lin = 1/(linearised source rate
  of u on B_k) is REPORTED ONLY, never a cap (closed/SUMMARY L24-L26; F21 "(excluded)").
  cap = rho32(u) itself (contract rev 3.6 L9-L10, "cap-set (at rho32)"; tm4 round 3: "the cap is rho32 itself").  Every eta is capped
  two-sided (|eta| <= cap; a capped eta is flagged "cap-set (at rho32)").
  s_A: argmin of L_A(theta + s u) on set A (1024 sequences, seed 31021) over the capped grid {cap * 10^(-3 (1 - i/44)), i = 0..44}
  plus s = 1 when 1 < cap (46 points, the contract's cost line; A5's grid shape, but capped: A5's grid is uncapped, a5_line.py:16).
  s_A at the top grid point = cap-set; at the bottom = a bound ("lo").  Label: real-loss line optimum along u, capped at the k32
  estimate (membership in R by estimate only).
  Scores on F (2048 sequences, seed 31002), per sequence: Delta L_F(s) = L_F(theta) - L_F(theta + s u) at s = 1, eta*_B, eta*_m,
  eta*_D (capped values) and s_A.
Per arm and state (contract rev 3.6 L6-L10): N_i = L_i(theta + u) - L_i(theta + eta u), Dn_i = L_i(theta + u) - L_i(theta + s_A u)
  on F's sequences (paired); N = mean N_i = dL_F(eta) - dL_F(1), Dn = mean Dn_i = dL_F(s_A) - dL_F(1).
  RESOLVABILITY FIRST (E12 (d), measerr.resolve): resolvable if Dn > 0, Dn >= 2 SE(Dn) and Dn >= 1e-4 nat (KG1); "resolved negative"
  (Dn < 0 by >= 2 SE: s = 1 beats s_A on F) is reported as the state's own outcome and does not count; else unresolved.
  THE COUNT (E12 (a)1, paired contrast, no ratio): Z_i(s) = N_i(s) - 0.5 Dn_i, SE = sd over F's 2048 sequences / sqrt(2048) (E12 (a)4).
  eta*_B (the design's own value, no sampling SE): single point, measerr.point: above if mean(Z) >= 2 SE(Z), below if <= -2 SE(Z),
  else indeterminate.  eta*_m, eta*_D: the band rule, measerr.band (E12 (c)): r_eta = SE_eta/|eta| > r_max = sqrt(0.1) ->
  indeterminate; band a, b, c = eta -/+ 2 SE_eta clipped to [0, rho32] and flagged (a point at rho32 is cap-set, left R or
  unclassified; a band centre at the cap is indeterminate, E12 (c)4); above if Z(a), Z(b), Z(c) each >= 2 SE; below if Z(a), Z(b),
  Z(c), T_R, T_L each <= -2 SE (clipped-spacing weights, each its own per-sequence contrast and SE, C2; spacing -> 0 indeterminate,
  C3); else indeterminate, with the reason printed.  Printed readouts, not decision terms: r_eta; t1 = |N'| SE_eta [truncation: first
  order], N' = d dL_F/d eta from one JVP on F at eta; t2 = 1/8 (dL_F(c) + dL_F(a) - 2 dL_F(b)) with SE(t2) (E12 (c)5), "n/a (clipped)"
  on a clipped band; the hypothesis record (interior extrema of the A grid inside the band; tm4 W10).
  READOUT ONLY (labelled, not used for the count): R = N / Dn and SE_R by the paired delta method [truncation: first order in
  SE_Dn/Dn]: SE_R^2 = (SE_N^2 + R^2 SE_Dn^2 - 2 R Cov(N, Dn)) / Dn^2.
  Cap-set, per arm (L10): an arm's R at a state is cap-set when that arm's eta and s_A are both cap-set (R = 1 by construction; the
  side is ">0.5" with a cap-set note).  It counts for (a), labelled; (b-mem), (b-op), (c) count a state only if every R in their
  condition is not cap-set; the branch line prints the cap-set counts.
Decision rule (contract rev 3.6 L11-L17), applied in code in this order, the first that holds is printed with its step (late
  states 500 545 585; ">= 2" counts resolvable late states that count on the stated side):
  1 (u) fewer than 2 late states resolvable;  2 (a) R(eta*_B) counts above 0.5 at >= 2 AND N(eta*_B) is not resolved negative
  (mean(N) > -2 SE(N), measerr.not_resolved_negative) at >= 5 of all 6 states (N, SE_N printed per state; the screen tolerates
  per-state harm below ~2 SE(N), so (a) opens a training-stage contract that tests harm itself, it does not conclude the scale is
  safe);  3 (b-mem) at >= 2 states where both hold, R(eta*_D) above and R(eta*_m) below;  4 (b-op) at >= 2 states where both hold,
  R(eta*_m) above and R(eta*_B) below;  5 (c) R(eta*_D) below at >= 2;  6 otherwise (u), "no rule met, incl. indeterminate states".
Stops: a "diagnostic" is a quantity computed at theta (rho32, u^T G_B u, u^T G_D u, m.u, g_D.u, the eta's and their SEs; tm4 W2);
  anything evaluated at theta + s u is a loss at a scored step.  A non-finite LOSS at a scored step (F scores, A grid) -> class (i)
  "left R or unclassified" (E10 item 5), STOP (exit 9); if that step's |s| <= rho32/2 also INVESTIGATE (a check of the code, not a
  reading of R; CHARTER L390).  A non-finite or non-positive diagnostic, or a failed cross-check -> INVESTIGATE (code defect), exit
  8.  Never "inside R".
TF32: the replay runs with torch defaults (F1c is bit-exact on that path, a1late_state.py); every set (D, A, F) is drawn and every
  measurement made with TF32 off (cuda.matmul and cudnn), flags logged (KG2).  Measurements in float64.

Modes (usage: d3_scale.py repro | states | onestep):
  repro    theta_150 (pinned, bso_A1s1a_pilot): rebuild bit-exact, then F20 corner a by F20's own path (a1s3_split.py:113-131:
           unnormalised d_SOAP, root test on D, line on A over (0, 0.999 rho32], into_S, scores) against F20's results.json
           (bso_A1s3_r1/s150, md5 pinned) to 1e-6 relative, TF32 off.  Pass: "D3 REPRO OK".
  states   one replay of published SOAP (F1c settings) to call max+1; held-out loss at every k % YEVAL == 0 equal to F1c's json
           EXACTLY (F1c holds values only at multiples of 10, so k = 105/305/545/585 are reached 5 steps past the last check of a
           deterministic loop); theta_150, theta_500 bit-exact against their pins; saves theta_k, d_SOAP for the new states in
           a1late_state.py's layout with a manifest.  Pass: "STATE <k> OK" per new state.
  onestep  one replay to call max+1 capturing every state (a1s3_split.state() for several states, as p1_rough.replay), each
           bit-exact against its pin; SOAP's call rebuilt (a1s3_split.soap_parts, verbatim); the table per state; the branch.
           Pass: "D3 ONESTEP OK".
Env: YDEV (required, cpu|cuda, = the device in use), YOUT (required; a new or empty folder), YSEED 5, YLOSS ce (only), YLR 0.025,
  YK 600; onestep: YSTATEDIR (states' output folder).  Smoke (YSMOKE=1; tiny model via yardstick_seq's YB YT YD YV YHO ...): YK,
  YSTATES, YLATE, YREPRO (state), YND YNA YNF, YREF20 (an earlier smoke repro results.json to compare against); no pins, no F1c.
"""
import copy
import hashlib
import json
import math
import os
import sys
import time

HERE = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, HERE)
MODE = sys.argv[1] if len(sys.argv) > 1 else ""
if MODE not in ("repro", "states", "onestep"):
    sys.exit("usage: d3_scale.py repro | states | onestep")
for _v in ("YDEV", "YOUT"):
    if _v not in os.environ:
        sys.exit("d3_scale.py: %s must be set" % _v)
import torch  # noqa: E402
import yardstick_seq as ys  # noqa: E402
if os.environ["YDEV"] != ys.DEV:      # device pinning (SWARM_SETUP §2c): checked before any tensor of this script is made
    sys.exit("d3_scale.py: YDEV=%r but yardstick_seq picked %r (CPU smokes: env CUDA_VISIBLE_DEVICES= YDEV=cpu ...)"
             % (os.environ["YDEV"], ys.DEV))
if ys.LOSS != "ce":
    sys.exit("d3_scale.py: CE only (contract); YLOSS=%s" % ys.LOSS)
from torch.func import jvp  # noqa: E402
import series  # noqa: E402
import stepgap as sg  # noqa: E402
import rootR  # noqa: E402
import measerr  # noqa: E402   E12 rules, shared module (bench/measerr.py; staged as code_r33/bench_measerr.py)
from diag import soap_rot  # noqa: E402

SOAP_DIR = os.path.realpath(os.path.join(os.environ["SCRATCH"], "swin_long24/code/optimizer/bench/third_party/soap"))
sys.path.insert(0, SOAP_DIR)
from soap import SOAP  # noqa: E402

E, DEV, B, T, O = ys.E, ys.DEV, ys.B, ys.T, ys.O
F64 = torch.float64
SC = os.environ["SCRATCH"]
SMOKE = E("YSMOKE", "0") == "1"
OUT = os.environ["YOUT"]
LR, K = float(E("YLR", "0.025")), int(E("YK", "600"))
SEED_D, SEED_A, SEED_F = 31001, 31021, 31002          # as F20 (a1s1b_red.py SEED_D/SEED_F, a1s3_split.py SEED_A); km2 N2
ND, NA, NF = (int(E("YND", "16")), int(E("YNA", "16")), int(E("YNF", "32"))) if SMOKE else (1024, 1024, 2048)
K32, K24 = 32, 24
RCAP = 1.0                                            # cap = rho32 itself (rev 3.6 L9; tm4 round 3); the repro keeps F20's 0.999
PM_TOL = 1e-2                                         # contract L40: P(m) round-trip rel > 1e-2 -> INVESTIGATE (cam r33 fix 1)
if SMOKE:                                             # smoke-only hook (tiny model): YRCAP scales the cap so the band path runs
    RCAP = float(E("YRCAP", "1.0"))                    # unset or ignored outside YSMOKE=1; never in a gated run
    PM_TOL = float(E("YPMTOL", "1e-2"))                # smoke-only: forces the contract-L40 INVESTIGATE path (wrapper smoke)
GRID_N = 45                                           # + s = 1 when 1 < cap: 46 points (contract cost line)
FLOOR_NATS = 1e-4                                     # KG1 reading floor = E12 (d)'s floor (contract L8), passed to measerr.resolve
P_ETA = 0.1                                           # D3's relative precision on eta (contract L9, L18)
R_MAX = math.sqrt(P_ETA)                              # E12 (c)1(i): r_max = sqrt(p) = 0.316, passed in to measerr.band (code note)
XTOL = 1e-6                                           # cross-check tolerance (JVP terms vs big_grad / Gv); code check only
RTOL20 = 1e-6                                         # F20 reproduction tolerance (contract L35)
LATE = [int(v) for v in E("YLATE", "500 545 585").split()] if SMOKE else [500, 545, 585]
STATES = [int(v) for v in E("YSTATES", "105 150 305 500 545 585").split()] if SMOKE else [105, 150, 305, 500, 545, 585]
NEW = list(STATES) if SMOKE else [105, 305, 545, 585]  # states written by `states` (the others are pinned)
REPRO_STATE = int(E("YREPRO", "150")) if SMOKE else 150
# pins (contract L22; md5s checked here and at load): {state: (folder, results.json md5)}
PINS = {} if SMOKE else {150: (os.path.join(SC, "hn_logs/bso_A1s1a_pilot"), "b4d0304246309797baa13dc571fe59bc"),
                         500: (os.path.join(SC, "hn_logs/bso_A1s3_r1/state500"), "670007d835713db7895c88fbb8c8e6e5")}
PIN_TENSORS = {150: ("9fd7c9601cce8b81fea396943c7a8da1", "6c6fbf1ac84672432e815d5111702b1c"),     # contract L22 prefixes
               500: ("abecb63c0f48c130eec4fb0405605ad8", "76869d38a2a48430850006cc36e6c4e8")}
F1C = (os.path.join(SC, "hn_logs/bso_A1_sweep0b/ce_s5.json"), "a9cde7cfa7983fead9a44a5b06d18384")
F20 = (os.path.join(SC, "hn_logs/bso_A1s3_r1/s150/results.json"), "4a822ed361e9e5e8812e030a79068b52")
LABEL = ("1 seed (%d), %d states, CE, single-problem (synthetic teacher-sequence bench), preliminary; per state, 2 SE; no family-wise "
         "error claim; rho32 and the cap are labelled estimates (F21, estimate-relative), never R" % (ys.SEED, len(STATES)))
T0 = time.time()
RES = {"script": "d3_scale.py", "mode": MODE, "labels": LABEL, "smoke": SMOKE, "complete": False, "flags": [],
       "investigate": [], "class_i": [], "settings": {}}
CNT = {"f_rows": 0.0, "fb_rows": 0.0, "jvp_rows": 0.0, "gv_rows": 0.0, "taylor_F": 0.0, "replay_steps": 0}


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
    for m_ in list(sys.modules.values()):
        f = getattr(m_, "__file__", None)
        if f and os.path.isabs(f) and os.path.isfile(f):
            rf = os.path.realpath(f)
            if any(rf.startswith(r_ + os.sep) for r_ in (HERE, os.path.dirname(os.path.realpath(ys.__file__)), SOAP_DIR)):
                out[rf] = md5(rf)
    return out


def dump():
    tmp = os.path.join(OUT, "results.json.tmp")
    with open(tmp, "w") as f:
        json.dump(RES, f, indent=1, default=str)
    os.replace(tmp, os.path.join(OUT, "results.json"))


def investigate(where, what):
    RES["investigate"].append({"where": where, "what": what})
    log("INVESTIGATE %s: %s (code check; not a reading of R)" % (where, what))


# ---------------------------------------------------------------- flops (analytic, matrix products; bso.F_TOK, p1_rough.series_flops)
F_FWD = sg.bso.F_FWD                                              # one forward pass on B sequences (bso.py:50)
ATT = ys.NB * 4 * T * ys.D / sg.bso.F_TOK                         # attention share of a forward pass (oh1.py:56, p1_rough.py:237)


def series_F(k, nseq):
    """p1_rough.series_flops in F units: one order-k Taylor-mode pass on nseq sequences"""
    return ((1 + 2 * k) * (1 - ATT) + (k + 1) * (k + 2) / 2 * ATT) * nseq / B


def flops_F():
    """F = one forward pass on B sequences; forward 1, forward+backward 3, JVP 3, Gauss-Newton product (JVP + VJP) 6 per row-batch
    (the last two conservative), Taylor passes by series_F, replay 3 per step (+ SOAP's rotations, not counted, as bso.py)"""
    return ((CNT["f_rows"] + 3 * CNT["fb_rows"] + 3 * CNT["jvp_rows"] + 6 * CNT["gv_rows"]) / B + CNT["taylor_F"]
            + 3 * CNT["replay_steps"])


# ---------------------------------------------------------------- small tensor helpers (a1s1b_red.py:97-118)
KEYS = None


def add(a, b, s=1.0):
    return {k: a[k] + s * b[k] for k in a}


def scale(a, s):
    return {k: s * v for k, v in a.items()}


def flat(d):
    return torch.cat([d[k].reshape(-1) for k in KEYS])


def norm(a):
    return float(flat(a).norm())


def dot(a, b):
    return float(flat(a).dot(flat(b)))


def tf32_flags():
    return {"cuda.matmul.allow_tf32": bool(torch.backends.cuda.matmul.allow_tf32),
            "cudnn.allow_tf32": bool(torch.backends.cudnn.allow_tf32),
            "float32_matmul_precision": torch.get_float32_matmul_precision()}


def tf32_off():
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.backends.cudnn.allow_tf32 = False


def load_checked(folder, rel, manifest):
    """a1s1b_red.load_checked (a1s1b_red.py:84-88) with the folder as an argument"""
    p = os.path.join(folder, rel)
    if manifest.get(rel) != md5(p):
        raise SystemExit("ABORT: %s md5 %s does not match its manifest %s" % (p, md5(p), manifest.get(rel)))
    return {k: v.to(DEV).to(F64) for k, v in torch.load(p).items()}


# ---------------------------------------------------------------- the replay (a1s3_split.py:84-103 for several states, p1_rough.replay)
def f1c_ref():
    if SMOKE:
        return None
    if md5(F1C[0]) != F1C[1]:
        raise SystemExit("ABORT: F1c json %s md5 is not %s" % F1C)
    arms = [a for a in json.load(open(F1C[0]))["res"] if a["arm"].get("opt") == "soap" and abs(float(a["arm"]["lr0"]) - LR) < 1e-12]
    if len(arms) != 1:
        raise SystemExit("ABORT: F1c json has %d soap arms at rate %g (need 1)" % (len(arms), LR))
    return {int(k): h for k, _, h in arms[0]["hl"]}


def replay(need):
    """published SOAP at (LR, K) (betas 0.9/0.95, wd 0, pf 10, lr = LR (1 - (k-1)/K)), torch defaults (TF32 as the image sets it).
    For every j in need: theta_j (before call j+1), d_SOAP_j, SOAP's state and the batch gradient before call j+1 (a1s3_split.state,
    verbatim per state), and that call's batch.  Held-out loss at every k % EVAL == 0 compared with F1c's json (exact)."""
    pool = sg.bso.make_pool(K)
    p = {k: v.clone().requires_grad_(True) for k, v in ys.init(ys.SEED).items()}
    names = list(p.keys())
    opt = SOAP(list(p.values()), lr=LR, betas=(0.9, 0.95), weight_decay=0.0, precondition_frequency=10)
    ref = f1c_ref()
    keep, held_chk = {}, {"n": 0, "exact": 0, "max_rel": 0.0, "mismatch": []}
    last = max(need) + 1
    if last > K:
        raise SystemExit("ABORT: state %d needs call %d > K %d" % (max(need), last, K))
    for k in range(1, last + 1):
        x, y = pool[0][(k - 1) * B:k * B], pool[1][(k - 1) * B:k * B]
        for g in opt.param_groups:
            g["lr"] = LR * (1 - (k - 1) / K)
        j = k - 1
        if j in need:
            th = {kk: v.detach().clone() for kk, v in p.items()}
            lr_call = opt.param_groups[0]["lr"]
        opt.zero_grad()
        ys.loss_fn(ys.fwd(p, x), y).backward()
        if j in need:
            pre = {kk: copy.deepcopy(opt.state[p[kk]]) for kk in names}
            gB = {kk: p[kk].grad.detach().clone() for kk in names}
        opt.step()
        CNT["replay_steps"] += 1
        if j in need:
            keep[j] = {"th": th, "dS": {kk: p[kk].detach() - th[kk] for kk in names}, "pre": pre, "gB": gB, "lr_call": lr_call,
                       "x": x, "y": y}
        if ref is not None and k % ys.EVAL == 0:
            with torch.no_grad():
                h = ys.held({kk: v.detach() for kk, v in p.items()})
            held_chk["n"] += 1
            if k not in ref:
                held_chk["mismatch"].append([k, h, None])
                continue
            rel = abs(h - ref[k]) / abs(ref[k])
            held_chk["max_rel"] = max(held_chk["max_rel"], rel)
            if h == ref[k]:
                held_chk["exact"] += 1
            else:
                held_chk["mismatch"].append([k, h, ref[k]])
    if ref is None:
        held_chk = {"n": 0, "note": "smoke: no F1c reference for the tiny model"}
    return pool, keep, held_chk


def check_held(held_chk):
    RES["F1c_check"] = held_chk
    if SMOKE:
        log("F1c check: not applicable (smoke)")
        return True
    log("F1c check: %d held-out points (k %% %d == 0, k <= last call), exactly equal %d, max rel %.3g, mismatches %d (%s md5 %s)"
        % (held_chk["n"], ys.EVAL, held_chk["exact"], held_chk["max_rel"], len(held_chk["mismatch"]), F1C[0], F1C[1]))
    if held_chk["mismatch"] or held_chk["n"] == 0:
        log("REPLAY MISMATCH against F1c: %s" % held_chk["mismatch"][:5])
        return False
    return True


def soap_parts(pre, gB, lr_call, tf32):
    """a1s3_split.py:106-131, verbatim except the return: m in float64 (exp_avg after the call's update, projected back), the
    operator P, the rebuilt step, and the call's step count t (soap.py's own: bias corrections use state['step'] after its
    increment; km2: published soap.py's count, not diag.py's)"""
    def soap_arith(f):
        old = torch.backends.cuda.matmul.allow_tf32
        torch.backends.cuda.matmul.allow_tf32 = tf32
        try:
            return f()
        finally:
            torch.backends.cuda.matmul.allow_tf32 = old
    ea, Q, den, t = {}, {}, {}, None
    for kk, st in pre.items():
        gp = soap_arith(lambda: soap_rot(gB[kk], st["Q"]))
        ea[kk] = st["exp_avg"].clone().mul_(0.9).add_(gp, alpha=0.1)
        den[kk] = st["exp_avg_sq"].clone().mul_(0.95).add_(gp.square(), alpha=0.05).sqrt().add_(1e-8)
        Q[kk] = st["Q"]
        t = st["step"] + 1
    ss = lr_call * (1 - 0.95 ** t) ** 0.5 / (1 - 0.9 ** t)
    step = soap_arith(lambda: {kk: (-ss * sg.soap_back(ea[kk] / den[kk], Q[kk])).to(F64) for kk in ea})
    Q64 = {kk: [q if len(q) == 0 else q.to(F64) for q in Q[kk]] for kk in ea}
    m = {kk: sg.soap_back(ea[kk].to(F64), Q64[kk]) for kk in ea}
    P = lambda g: {kk: -ss * sg.soap_back(soap_rot(g[kk], Q64[kk]) / den[kk].to(F64), Q64[kk]) for kk in g}  # noqa: E731
    return m, P, step, {"soap_step_t": t, "step_size": ss, "lr_of_call": lr_call, "matmul_allow_tf32_in_state_loop": tf32}


def pinned(j, statedir):
    """(theta_j, d_SOAP_j) float64 from the state's pin: fixed pins (150, 500) or the `states` output (results.json manifest)"""
    if j in PINS:
        folder, rmd5 = PINS[j]
    else:
        folder, rmd5 = os.path.join(statedir, "state%d" % j), None
    rj = os.path.join(folder, "results.json")
    h = md5(rj)
    if rmd5 is not None and h != rmd5:
        raise SystemExit("ABORT: %s md5 %s is not the pinned %s" % (rj, h, rmd5))
    man = json.load(open(rj))["manifest"]
    if j in PIN_TENSORS and (man.get("tensors/theta_%d.pt" % j), man.get("tensors/d_soap.pt")) != PIN_TENSORS[j]:
        raise SystemExit("ABORT: %s manifest does not hold the contract's tensor md5s %s" % (rj, PIN_TENSORS[j]))
    th, dS = load_checked(folder, "tensors/theta_%d.pt" % j, man), load_checked(folder, "tensors/d_soap.pt", man)
    return th, dS, {"folder": folder, "results_md5": h, "manifest": man}


def bit_exact(j, rec, th, dS):
    for nm_, a_, b_ in (("theta", rec["th"], th), ("d_SOAP", rec["dS"], dS)):
        if not all(torch.equal(a_[k].to(F64), b_[k]) for k in KEYS):
            raise SystemExit("ABORT: rebuilt %s_%d differs from its pin" % (nm_, j))


# ---------------------------------------------------------------- measurement primitives (float64, TF32 off)
def seq_losses(p, x, y, chunk=128):
    """per-sequence CE (mean over positions); mean over sequences = ys.loss_fn = sg.loss_on"""
    out = []
    with torch.no_grad():
        for i in range(0, x.shape[0], chunk):
            xc, yc = x[i:i + chunk], y[i:i + chunk]
            z = ys.fwd(p, xc)
            out.append(torch.nn.functional.cross_entropy(z.reshape(-1, O), yc.reshape(-1), reduction="none")
                       .reshape(xc.shape[0], -1).mean(1).to(F64))
    CNT["f_rows"] += x.shape[0]
    return torch.cat(out)


def jvp_terms(p, u, x, y, chunk=128):
    """one JVP of the outputs along u, per sequence: a_i = mean_t g_it . dz_it (g = softmax - onehot: d/ds of the sequence's CE),
    b_i = mean_t dz_it^T (diag p - p p^T) dz_it.  mean a = g.u, mean b = u^T G u (G normalised by N = n T, as stepgap.Gv)."""
    A_, B_ = [], []
    for i in range(0, x.shape[0], chunk):
        xc, yc = x[i:i + chunk], y[i:i + chunk]
        z, dz = jvp(lambda q: ys.fwd(q, xc), (p,), (u,))
        pr = torch.softmax(z, -1)
        g = pr - torch.nn.functional.one_hot(yc, O).to(pr.dtype)
        A_.append((g * dz).sum(-1).mean(-1))
        pdz = (pr * dz).sum(-1)
        B_.append(((pr * dz * dz).sum(-1) - pdz * pdz).mean(-1))
    CNT["jvp_rows"] += x.shape[0]
    return torch.cat(A_).to(F64), torch.cat(B_).to(F64)


def root_test(th, d, x, chunk=256):
    """per-order output-coefficient norms along d on x (orders 0..32, float64) and the root test at 32 and 24 (prefix).
    Overflow-safe (rho_fix variant B, cam D3_code.md r33 S3): each chunk's per-order norm by rootR.ssq_safe (no squared entry),
    chunks combined by ssq_safe over the chunk norms (the norm of the chunk norms is the norm over all rows); then
    rootR.radius_from_norms, as installed a1s1b_red / rootR after RHOFIX."""
    parts = []
    with torch.no_grad():
        for i in range(0, x.shape[0], chunk):
            zs, _ = series.taylor(th, d, x[i:i + chunk], K32)
            parts.append(torch.stack([rootR.ssq_safe(z) for z in zs]))
    CNT["taylor_F"] += series_F(K32, x.shape[0])
    P_ = torch.stack(parts, 1)                                            # (K32+1, n_chunks)
    nk = torch.stack([rootR.ssq_safe(P_[k]) for k in range(P_.shape[0])])
    return rootR.radius_from_norms(nk), rootR.radius_from_norms(nk[:K24 + 1])


def fin(v):
    return v is not None and isinstance(v, float) and math.isfinite(v)


def draw_sets():
    tf32_off()
    RES["tf32_at_draws"] = tf32_flags()
    log("TF32 at the draws and measurements (KG2): %s" % RES["tf32_at_draws"])
    sets = {}
    for nm_, sd_, n_ in (("D", SEED_D, ND), ("A", SEED_A, NA), ("F", SEED_F, NF)):
        sets[nm_] = ys.draw(n_, torch.Generator(device=DEV).manual_seed(sd_))
    RES["sets"] = {"D": [SEED_D, ND], "A": [SEED_A, NA], "F": [SEED_F, NF]}
    log("sets drawn: D %d (seed %d), A %d (seed %d), F %d (seed %d)" % (ND, SEED_D, NA, SEED_A, NF, SEED_F))
    return sets


# ---------------------------------------------------------------- mode repro: F20 corner a at theta_150 by F20's own path
def mode_repro():
    global KEYS
    j = REPRO_STATE
    _, keep, held_chk = replay([j])
    RES["F1c_check"] = held_chk
    rec = keep[j]
    KEYS = list(rec["th"].keys())
    if SMOKE:
        th, dS = {k: v.to(F64) for k, v in rec["th"].items()}, {k: v.to(F64) for k, v in rec["dS"].items()}
        RES["pin"] = "smoke: replayed state, no pin"
    else:
        th, dS, RES["pin"] = pinned(j, None)
        bit_exact(j, rec, th, dS)
        log("theta_%d and d_SOAP rebuilt bit-exact against %s" % (j, RES["pin"]["folder"]))
    sets = draw_sets()
    (xD, yD), (xA, yA), (xF, yF) = sets["D"], sets["A"], sets["F"]
    L0 = {"D": sg.loss_on(th, xD, yD), "F": sg.loss_on(th, xF, yF), "A": sg.loss_on(th, xA, yA)}
    CNT["f_rows"] += ND + NF + NA
    # a1s3_split.corner('a'): rho on D along the UNNORMALISED d_SOAP (F20's path; |d_SOAP| ~ 1.26, no overflow), line, into_S
    r32, r24 = root_test(th, dS, xD)
    smax = 0.999 * r32
    sA, LA, flag = sg.line(th, dS, xA, yA, smax)
    CNT["f_rows"] += 25 * NA
    du = scale(dS, sA)
    q32, q24 = root_test(th, du, xD)
    nres = 0
    while fin(q32) and q32 > 0 and 1.0 / q32 >= 1 and nres < 3:          # a1s1b_red.into_S (TOL rescale_margin 1e-3, 3 rescales)
        du = scale(du, 1.0 / ((1.0 / q32) * (1 + 1e-3)))
        nres += 1
        q32, q24 = root_test(th, du, xD)
    p = add(th, du)
    got = {"rho32": r32, "rho24": r24, "smax": smax, "s_A": sA, "rescales": nres,
           "dec_A": L0["A"] - sg.loss_on(p, xA, yA), "dec_D": L0["D"] - sg.loss_on(p, xD, yD), "dec_F": L0["F"] - sg.loss_on(p, xF, yF),
           "L_D": L0["D"], "L_F": L0["F"], "L_A": L0["A"]}
    pS = add(th, dS)
    got["soap_s1_dec_F"], got["soap_s1_dec_D"] = L0["F"] - sg.loss_on(pS, xF, yF), L0["D"] - sg.loss_on(pS, xD, yD)
    CNT["f_rows"] += 2 * (NA + ND + NF)
    # informational: D3's own cap at this state (batch k32 on u/|u|), for the side-by-side with F20's D-based cap
    nu = norm(dS)
    b32, b24 = root_test(th, scale(dS, 1.0 / nu), rec["x"])
    got["d3_rho32_batch_normalised"] = b32 / nu if fin(b32) else b32
    RES["repro"] = {"got": got, "label": "F20 corner a (a1s3_split.py corner 'a'), theta_%d; TF32 off" % j}
    log("REPRO values: %s" % json.dumps(got))
    ref_path, ref_md5 = (E("YREF20", ""), None) if SMOKE else F20
    if SMOKE and not ref_path:
        RES["complete"] = True
        log("D3 REPRO REF WRITTEN (smoke: no reference; this results.json is one)")
        return 0
    if ref_md5 is not None and md5(ref_path) != ref_md5:
        raise SystemExit("ABORT: F20 reference %s md5 is not %s" % (ref_path, ref_md5))
    r = json.load(open(ref_path))
    if SMOKE:
        want = {k: v for k, v in r["repro"]["got"].items() if k != "d3_rho32_batch_normalised"}
    else:
        c = r["corners"]["a"]
        want = {"rho32": c["rho_u"]["rho32"], "rho24": c["rho_u"]["rho24"], "smax": c["smax"], "s_A": c["s_A"],
                "rescales": c["rescales"], "dec_A": c["dec_A"], "dec_D": c["dec_D"], "dec_F": c["dec_F"],
                "L_D": r["theta"]["L"]["D"], "L_F": r["theta"]["L"]["F"], "L_A": r["theta"]["L"]["A"],
                "soap_s1_dec_F": r["soap_s1"]["dec_F"], "soap_s1_dec_D": r["soap_s1"]["dec_D"]}
    bad, rows = [], []
    for k_, w in want.items():
        g_ = got[k_]
        rel = abs(g_ - w) / abs(w) if w != 0 else abs(g_ - w)
        rows.append([k_, g_, w, rel])
        if not (math.isfinite(g_) and rel <= RTOL20):
            bad.append(k_)
    RES["repro"].update({"reference": ref_path, "reference_md5": md5(ref_path), "rows": rows, "tolerance_rel": RTOL20, "bad": bad})
    for k_, g_, w, rel in rows:
        log("  %-14s here %.12g  F20 %.12g  rel %.2e%s" % (k_, g_, w, rel, "" if rel <= RTOL20 else "  > 1e-6"))
    log("  side by side: D3's cap estimate at this state (batch k32, u normalised) %.6g vs F20's D-based rho32 %.6g (informational)"
        % (got["d3_rho32_batch_normalised"], got["rho32"]))
    if bad or not check_held(held_chk):
        log("D3 REPRO FAILED: %s" % (bad or "F1c replay check"))
        return 5
    RES["complete"] = True
    log("D3 REPRO OK (F20 corner a at theta_%d reproduced to <= %g relative, TF32 off)" % (j, RTOL20))
    return 0


# ---------------------------------------------------------------- mode states: one replay, F1c check, pins, saves
def mode_states():
    global KEYS
    need = sorted(set(NEW) | set(PINS))
    _, keep, held_chk = replay(need)
    KEYS = list(keep[need[0]]["th"].keys())
    ok_f1c = check_held(held_chk)
    for j in sorted(PINS):
        th, dS, info = pinned(j, None)
        bit_exact(j, keep[j], th, dS)
        log("PIN %d OK: replayed theta_%d and d_SOAP bit-exact against %s (results.json %s)" % (j, j, info["folder"], info["results_md5"]))
    RES["states"] = {}
    for j in NEW:
        d = os.path.join(OUT, "state%d" % j)
        os.makedirs(os.path.join(d, "tensors"), exist_ok=True)
        th64 = {k: v.detach().to(F64) for k, v in keep[j]["th"].items()}
        dS64 = {k: v.detach().to(F64) for k, v in keep[j]["dS"].items()}
        torch.save({k: v.cpu() for k, v in th64.items()}, os.path.join(d, "tensors", "theta_%d.pt" % j))
        torch.save({k: v.cpu() for k, v in dS64.items()}, os.path.join(d, "tensors", "d_soap.pt"))
        man = {os.path.join("tensors", f_): md5(os.path.join(d, "tensors", f_)) for f_ in sorted(os.listdir(os.path.join(d, "tensors")))}
        held = ys.held({k: v.detach() for k, v in keep[j]["th"].items()})
        st = {"state": j, "lr_of_call": keep[j]["lr_call"], "soap_step_before": int(keep[j]["pre"][KEYS[0]]["step"]),
              "held_loss_theta": held, "held_over_floor": held / ys.FLOOR, "d_soap_norm": norm(dS64)}
        with open(os.path.join(d, "results.json"), "w") as f:
            json.dump({"script": "d3_scale.py states", "labels": LABEL, "state": st, "F1c_check": held_chk, "manifest": man,
                       "flags": [] if ok_f1c else ["F1c mismatch"]}, f, indent=1, default=str)
        RES["states"][j] = {"folder": d, "manifest": man, "results_md5": md5(os.path.join(d, "results.json")), **st}
        if ok_f1c:
            log("STATE %d OK: theta_%d saved (%s), SOAP step %d before call %d, lr %.4g, held %.6f, |d_SOAP| %.4g; replay on F1c's "
                "trajectory to call %d" % (j, j, man, st["soap_step_before"], j + 1, st["lr_of_call"], held, st["d_soap_norm"], max(need) + 1))
    RES["complete"] = bool(ok_f1c)
    if ok_f1c:
        log("D3 STATES OK (%s)" % " ".join("STATE %d OK" % j for j in NEW))
    return 0 if ok_f1c else 5


# ---------------------------------------------------------------- mode onestep: the table and the branch
def se_ratio(a, b):
    """delta-method SE of -mean(a)/mean(b) from per-sequence (a_i, b_i)"""
    n = a.numel()
    am, bm = float(a.mean()), float(b.mean())
    va, vb = float(a.var(unbiased=True)), float(b.var(unbiased=True))
    cab = float(((a - am) * (b - bm)).sum()) / (n - 1)
    v = (va / bm ** 2 - 2 * am * cab / bm ** 3 + am ** 2 * vb / bm ** 4) / n
    return math.sqrt(v) if v >= 0 else float("nan")


def measure(j, rec, th, u, sets):
    (xD, yD), (xA, yA), (xF, yF) = sets["D"], sets["A"], sets["F"]
    xB, yB = rec["x"], rec["y"]
    m, P, step, call = soap_parts(rec["pre"], rec["gB"], rec["lr_call"], rec["tf32"])
    rel_step = norm(add(step, u, -1.0)) / norm(u)
    rel_pm = norm(add(P(m), u, -1.0)) / norm(u)
    # a1s3_split.py:224 aborts on step rel > 1e-4 or P(m) rel > 1e-3.  D3 uses m, never P: the step check (ea and den of the call,
    # in soap.py's arithmetic) is kept as the abort; P(m) is reported only (its gap is the float64 back-and-forth rotation with
    # float32 bases, which is not the identity: 3.0e-4 at theta_150 in F20, ~3e-3 on the CPU smoke's tiny model).
    if not rel_step <= 1e-4:
        raise SystemExit("ABORT: state %d: SOAP's call is not reproduced (rebuilt step vs d_SOAP rel %.3g > 1e-4, a1s3_split.py:224 "
                         "threshold; P(m) rel %.3g reported only)" % (j, rel_step, rel_pm))
    t = call["soap_step_t"]
    mh = scale(m, 1.0 / (1 - 0.9 ** t))                                   # bias-corrected EMA (includes step k's batch)
    S = {"state": j, "soap_call": call, "step_rebuilt_rel": rel_step, "P(m)_rel": rel_pm, "late": j in LATE}
    W = "state %d" % j
    if not rel_pm <= PM_TOL:                                              # contract L40 (rev 3.2 W1; cam D3_code.md r33 fix 1)
        investigate(W, "P(m) round-trip rel %.3g > %g (contract L40 code condition; the rebuilt-step abort at 1e-4 is kept)"
                    % (rel_pm, PM_TOL))
    # --- the cap: batch k32 root test on u/|u| (contract L23; theory W1), rescaled
    nu = norm(u)
    r32n, r24n = root_test(th, scale(u, 1.0 / nu), xB)
    rho32, rho24 = (r32n / nu, r24n / nu) if (fin(r32n) and r32n > 0) else (r32n, r24n)
    with torch.no_grad():
        _, e_lin = series.taylor(th, u, xB, 1)
    CNT["taylor_F"] += series_F(1, xB.shape[0])
    S.update({"u_norm": nu, "rho32": rho32, "rho24": rho24, "rho32_label": "labelled estimate of the edge of R (batch k32, u "
              "normalised; F21 estimate-relative); never R", "r_lin": (1.0 / e_lin if e_lin > 0 else None),
              "r_lin_label": "reported only, never a cap (closed/SUMMARY L24-L26; F21 '(excluded)')"})
    if not (fin(rho32) and rho32 > 0):
        investigate(W, "rho32 not finite and positive (%r): a non-finite diagnostic is a code defect (theory W1)" % rho32)
        return S
    cap = RCAP * rho32
    S["cap"] = cap
    # --- O4 terms from one JVP per set
    aD, bD = jvp_terms(th, u, xD, yD)
    _, bB = jvp_terms(th, u, xB, yB)
    mu, gDu, uGDu, uGBu = dot(mh, u), float(aD.mean()), float(bD.mean()), float(bB.mean())
    for nm_, v in (("m.u", mu), ("g_D.u", gDu), ("u^T G_D u", uGDu), ("u^T G_B u", uGBu)):
        if not fin(v) or (nm_.startswith("u^T") and v <= 0):
            investigate(W, "%s = %r (non-finite or non-positive diagnostic)" % (nm_, v))
    # cross-checks of the JVP terms (code checks): big_grad on D, Gauss-Newton products on D and on B
    gD = sg.big_grad(th, xD, yD)
    CNT["fb_rows"] += ND
    xg = dot(gD, u)
    xGD = dot(u, sg.Gv(th, xD, u))
    xGB = dot(u, sg.Gv(th, xB, u))
    CNT["gv_rows"] += ND + xB.shape[0]
    xc = {"g_D.u": [gDu, xg], "u^T G_D u": [uGDu, xGD], "u^T G_B u": [uGBu, xGB]}
    for nm_, (a_, b_) in xc.items():
        r_ = abs(a_ - b_) / max(abs(b_), 1e-300)
        xc[nm_].append(r_)
        if not (math.isfinite(r_) and r_ <= XTOL):
            investigate(W, "cross-check %s: JVP %.12g vs reference %.12g (rel %.3g > %g)" % (nm_, a_, b_, r_, XTOL))
    S["cross_checks"] = xc
    S["cos_m_gD"] = dot(mh, gD) / (norm(mh) * norm(gD))
    S.update({"m.u": mu, "g_D.u": gDu, "uGDu": uGDu, "uGBu": uGBu, "m_bias_correction": 1 - 0.9 ** t})
    if RES["investigate"]:
        return S
    eta = {"B": -mu / uGBu, "m": -mu / uGDu, "D": -gDu / uGDu}
    se = {"B": None, "m": abs(mu) * float(bD.std(unbiased=True)) / math.sqrt(ND) / uGDu ** 2, "D": se_ratio(aD, bD)}
    for a_ in ("m", "D"):
        if not (fin(se[a_]) and se[a_] >= 0):
            investigate(W, "SE of eta*_%s = %r (non-finite diagnostic)" % (a_, se[a_]))
    if RES["investigate"]:
        return S
    arms = {}
    for a_ in ("B", "m", "D"):
        raw = eta[a_]
        capped = abs(raw) >= cap
        val = math.copysign(cap, raw) if capped else raw
        arms[a_] = {"eta_raw": raw, "SE_eta": se[a_], "eta": val, "cap_set": capped, "negative": raw < 0,
                    "label": {"B": "estimate: batch of step k (shares the batch with m; biased ratio, E2/O4)",
                              "m": "mixed: m over the set-D operator", "D": "set-D Phi_1 reference, a stand-in, never d*"}[a_]}
    # --- s_A on A over the capped grid
    grid = [cap * 10 ** (-3.0 * (1 - i / (GRID_N - 1))) for i in range(GRID_N)] + ([1.0] if 1.0 < cap else [])
    vA = []
    for s in grid:
        L_ = float(seq_losses(add(th, u, s), xA, yA).mean())
        vA.append(L_)
        if not math.isfinite(L_):
            RES["class_i"].append({"where": W, "set": "A", "s": s})
            if abs(s) <= rho32 / 2:
                investigate(W, "non-finite L_A at s = %.4g <= rho32/2 = %.4g" % (s, rho32 / 2))
    iA = min((i for i in range(len(grid)) if math.isfinite(vA[i])), key=lambda i: vA[i], default=None)
    if iA is None:
        investigate(W, "no finite point on the A grid")
        return S
    sA = grid[iA]
    S["s_A"] = {"s_A": sA, "cap_set": iA == GRID_N - 1, "hit": ("lo" if iA == 0 else ("cap" if iA == GRID_N - 1 else "")),
                "grid": [grid[0], grid[GRID_N - 1], len(grid)], "label": "real-loss line optimum along u on A, capped at rho32 "
                "(membership in R by estimate only)"}
    S["s1_beyond_cap"] = not (1.0 < cap)
    # --- scores on F, per sequence (cached by step size; every scored step is checked for a non-finite loss)
    Ls = {}

    def LF(s):
        key = float(s)
        if key not in Ls:
            v = seq_losses(add(th, u, key), xF, yF) if key != 0.0 else seq_losses(th, xF, yF)
            Ls[key] = v
            if not bool(torch.isfinite(v).all()):
                RES["class_i"].append({"where": W, "set": "F", "s": key,
                                       "label": "(i) left R or unclassified (E10 item 5); never 'inside R'"})
                if abs(key) <= rho32 / 2:
                    investigate(W, "non-finite L_F at s = %.4g <= rho32/2 = %.4g" % (key, rho32 / 2))
        return Ls[key]

    for s in (0.0, 1.0, arms["B"]["eta"], arms["m"]["eta"], arms["D"]["eta"], sA):
        LF(s)
    ref0 = sg.loss_on(th, xF, yF)                                          # code check: per-sequence CE mean = the bench loss
    CNT["f_rows"] += NF
    S["L_F_theta"] = ref0
    if not abs(float(LF(0.0).mean()) - ref0) <= 1e-12 * abs(ref0):
        investigate(W, "per-sequence CE mean %.15g differs from sg.loss_on %.15g" % (float(LF(0.0).mean()), ref0))
    if RES["class_i"] or RES["investigate"]:
        S["arms"] = arms
        return S
    dLF = lambda s: float((LF(0.0) - LF(s)).mean())                        # noqa: E731  Delta L_F(s) = L_F(theta) - L_F(theta + s u)
    S["dL_F"] = {"0": 0.0, "1": dLF(1.0), "B": dLF(arms["B"]["eta"]), "m": dLF(arms["m"]["eta"]), "D": dLF(arms["D"]["eta"]),
                 "A": dLF(sA)}
    dn_i = LF(1.0) - LF(sA)                                                # Dn_i = L_i(theta + u) - L_i(theta + s_A u)
    rs = measerr.resolve(dn_i, floor=FLOOR_NATS, k=measerr.K_SE)          # E12 (d), resolvability first
    S.update({"Dn": rs["mean"], "SE_Dn": rs["se"], "status": rs["status"], "resolvable": rs["status"] == "resolvable",
              "status_label": "E12 (d): resolvable = Dn > 0, >= 2 SE(Dn), >= %g nat (KG1); 'resolved negative' (s = 1 beats s_A on F) "
                              "is the state's own outcome and does not count" % FLOOR_NATS})
    Zf = lambda s: (LF(1.0) - LF(s)) - 0.5 * dn_i                         # noqa: E731  Z_i(s) = N_i(s) - 0.5 Dn_i (E12 (a)1)
    in_A = [(grid[i], vA[i]) for i in range(len(grid)) if math.isfinite(vA[i])]
    in_A.sort()
    for a_ in ("B", "m", "D"):
        A_ = arms[a_]
        n_i = LF(1.0) - LF(A_["eta"])                                      # N_i = L_i(theta + u) - L_i(theta + eta u)
        N, SE_N = float(n_i.mean()), measerr.se(n_i)
        A_.update({"dL_F": S["dL_F"][a_], "N": N, "SE_N": SE_N})
        both = A_["cap_set"] and S["s_A"]["cap_set"] and A_["eta"] == sA
        A_["both_cap_set"] = both
        # the readout (labelled, not used for the count): R and the paired delta-method SE_R [truncation: first order in SE_Dn/Dn]
        Dn, SE_Dn = S["Dn"], S["SE_Dn"]
        R = N / Dn if Dn != 0 else None
        cov = float(((n_i - n_i.mean()) * (dn_i - dn_i.mean())).sum()) / (n_i.numel() - 1) / n_i.numel()
        SE_R = math.sqrt(max((SE_N ** 2 + R ** 2 * SE_Dn ** 2 - 2 * R * cov) / Dn ** 2, 0.0)) if R is not None else None
        if both:
            R, SE_R = 1.0, 0.0                                             # by construction (N_i = Dn_i)
        A_.update({"R": R, "SE_R": SE_R, "cov_N_Dn": cov, "R_label": "readout only [truncation: first order in SE_Dn/Dn]"})
        if a_ == "B":                                                      # branch (a)'s guard, all states (contract L13)
            A_["guard"] = measerr.not_resolved_negative(n_i, k=measerr.K_SE)
        # t1 = |N'| SE_eta [truncation: first order], N' = d dL_F / d eta at eta (one JVP on F); printed readout (contract L9)
        A_["t1"] = None
        if A_["SE_eta"] is not None and A_["eta"] > 0 and not A_["cap_set"]:
            aF, _ = jvp_terms(add(th, u, A_["eta"]), u, xF, yF)            # d L_i(theta + s u)/ds at s = eta, per sequence
            A_["N_prime"] = -float(aF.mean())
            A_["t1"] = abs(A_["N_prime"]) * A_["SE_eta"]
        if not rs["status"] == "resolvable":                              # resolvability is checked before any side is read
            A_["side"] = "none (state %s)" % rs["status"]
            continue
        if both:
            A_["side"] = ">0.5"
            A_["side_note"] = ("cap-set (at rho32): eta and s_A both at the cap, R = 1 by construction; counts for (a) only; "
                               "left R or unclassified")
            continue
        if a_ == "B":                                                      # the design's own value, no sampling SE: single point
            pt = measerr.point(n_i - 0.5 * dn_i, k=measerr.K_SE)
            A_.update({"side": pt["side"], "Z": pt["Z"][0], "SE_Z": pt["Z"][1], "rule": "E12 (a)1 single point (contract L9)"})
            continue
        bd = measerr.band(Zf, A_["eta_raw"], A_["SE_eta"], cap, R_MAX, k=measerr.K_SE)   # E12 (c), r_max passed in (contract L9)
        A_["band"] = bd
        A_["side"] = bd["side"]
        A_["rule"] = "E12 (c) band rule (measerr.band), r_max = sqrt(%g)" % P_ETA
        if "five" in bd:
            A_["Z"], A_["SE_Z"] = bd["five"]["Z(b)"]
            a0, _, c0 = bd["band"]
            ext = [s for s, (lo, mid, hi) in ((in_A[i][0], (in_A[i - 1][1], in_A[i][1], in_A[i + 1][1]))
                                              for i in range(1, len(in_A) - 1))
                   if (mid < lo and mid < hi) or (mid > lo and mid > hi)]
            A_["hypothesis_record"] = {"A_grid_interior_extrema_in_band": [s for s in ext if a0 <= s <= c0],
                                       "s_A_interior_in_band": bool(S["s_A"]["hit"] == "" and a0 <= sA <= c0),
                                       "label": "printed, not a gate (contract L9, tm4 W10): interior extrema of the A grid "
                                                "inside the band [a, c]; shape hypothesis: concave or monotone for 'above', "
                                                "concave, convex or monotone for 'below'"}
        for s_ in bd.get("band", []):                                       # band points are scored steps on F
            if not bool(torch.isfinite(LF(s_)).all()):
                break
        if RES["class_i"]:
            break
    S["arms"] = arms
    nf = [a_ for a_ in ("B", "m", "D") if "Z" in arms[a_] and not (math.isfinite(arms[a_]["Z"]) and math.isfinite(arms[a_]["SE_Z"]))]
    if nf:
        investigate(W, "mean(Z) or SE(Z) not finite for %s" % nf)
    return S


def branch(rows):
    """contract rev 3.6 L11-L17, in this order (sides from E12 via measerr, rows' "side"); returns (branch, counts incl. "rule")"""
    late = [r for r in rows if r["late"]]
    res = [r for r in late if r.get("resolvable")]
    excl = lambda r, arms_: any(r["arms"][a_]["both_cap_set"] for a_ in arms_)   # noqa: E731  (L10: every R in the condition)
    side = lambda r, a_: r["arms"][a_]["side"]                                      # noqa: E731
    hold = {"bmem": lambda r: side(r, "D") == ">0.5" and side(r, "m") == "<0.5",   # same-state clauses (L14, L15)
            "bop": lambda r: side(r, "m") == ">0.5" and side(r, "B") == "<0.5", "c": lambda r: side(r, "D") == "<0.5"}
    armsof = {"bmem": "Dm", "bop": "mB", "c": "D"}
    c = {"late_resolvable": len(res), "late_resolved_negative": sum(1 for r in late if r.get("status") == "resolved negative"),
         "a_R_B_above": sum(1 for r in res if side(r, "B") == ">0.5"),
         "a_R_B_above_capset": sum(1 for r in res if side(r, "B") == ">0.5" and r["arms"]["B"]["both_cap_set"]),
         "a_N_B_not_resolved_negative_all": sum(1 for r in rows if r["arms"]["B"]["guard"]["pass"]), "n_states": len(rows)}
    for b_, f_ in hold.items():
        c[b_] = sum(1 for r in res if not excl(r, armsof[b_]) and f_(r))
        c[b_ + "_capset_excluded"] = sum(1 for r in res if excl(r, armsof[b_]))   # per-arm exclusion count (L10)
    if c["late_resolvable"] < 2:
        c["rule"] = "step 1: (u), fewer than 2 resolvable late states (resolved negative: %d)" % c["late_resolved_negative"]
        return "(u) undecided (step 1: fewer than 2 late states resolvable); nothing is routed", c
    if c["a_R_B_above"] >= 2 and c["a_N_B_not_resolved_negative_all"] >= 5:
        c["rule"] = ("step 2: (a), R(eta*_B) above 0.5 at %d late states (%d cap-set), N(eta*_B) not resolved negative (mean > -2 SE) "
                     "at %d of %d" % (c["a_R_B_above"], c["a_R_B_above_capset"], c["a_N_B_not_resolved_negative_all"], c["n_states"]))
        return ("(a) training-stage contract (carried condition: it states how it avoids F17's result; the guard tolerates per-state "
                "harm below ~2 SE(N), so (a) does not conclude O4's scale is safe: that contract tests harm itself) [of which cap-set "
                "(at rho32): %d]" % c["a_R_B_above_capset"]), c
    if c["bmem"] >= 2:
        c["rule"] = "step 3: (b-mem) at %d states (cap-set states excluded: %d)" % (c["bmem"], c["bmem_capset_excluded"])
        return "(b-mem) route to D4, D6 (the gradient estimate loses it) [cap-set states counted: 0]", c
    if c["bop"] >= 2:
        c["rule"] = "step 4: (b-op) at %d states (cap-set states excluded: %d)" % (c["bop"], c["bop_capset_excluded"])
        return "(b-op) route to an operator item (the batch operator loses it) [cap-set states counted: 0]", c
    if c["c"] >= 2:
        c["rule"] = "step 5: (c) at %d states (cap-set states excluded: %d)" % (c["c"], c["c_capset_excluded"])
        return "(c) keep the fixed rate (1 seed, preliminary; not a closure of the O4-scale line) [cap-set states counted: 0]", c
    c["rule"] = "step 6: (u), no rule met (incl. indeterminate states)"
    return "(u) undecided (step 6: no rule met, incl. indeterminate states); nothing is routed", c


def fmt(v, f="%.4g"):
    return "-" if v is None else (f % v if isinstance(v, float) else str(v))


def mode_onestep():
    global KEYS
    statedir = E("YSTATEDIR", "")
    if not statedir:
        raise SystemExit("ABORT: onestep needs YSTATEDIR (the `states` output folder)")
    tf32_default = bool(torch.backends.cuda.matmul.allow_tf32)
    _, keep, held_chk = replay(STATES)
    KEYS = list(keep[STATES[0]]["th"].keys())
    if not check_held(held_chk):
        return 5
    pins = {}
    for j in STATES:
        th, dS, info = pinned(j, statedir)
        bit_exact(j, keep[j], th, dS)
        keep[j]["tf32"] = tf32_default
        pins[j] = (th, dS)
        RES.setdefault("pins", {})[j] = {"folder": info["folder"], "results_md5": info["results_md5"]}
        log("state %d: rebuilt bit-exact against %s (results.json %s)" % (j, info["folder"], info["results_md5"]))
    sets = draw_sets()
    rows = []
    for j in STATES:
        tj = time.time()
        S = measure(j, keep[j], pins[j][0], pins[j][1], sets)
        S["seconds"] = time.time() - tj
        rows.append(S)
        RES["rows"] = rows
        dump()
        if RES["investigate"] or RES["class_i"]:
            break
        log("STATE %d%s: |u| %.4g rho32 %.4g rho24 %.4g (batch k32, estimate) cap %.4g r_lin %s (reported only) | s_A %.4g%s | "
            "Dn %.3e SE(Dn) %.2e -> %s | P(m)_rel %.2e | cos(m,g_D) %.3f | %.1fs" % (
                j, " (late)" if S["late"] else "", S["u_norm"], S["rho32"], S["rho24"], S["cap"], fmt(S["r_lin"]), S["s_A"]["s_A"],
                " cap-set" if S["s_A"]["cap_set"] else (" (lo bound)" if S["s_A"]["hit"] == "lo" else ""),
                S["Dn"], S["SE_Dn"], S["status"], S["P(m)_rel"], S["cos_m_gD"], S["seconds"]))
        for a_ in ("B", "m", "D"):
            A_ = S["arms"][a_]
            bd = A_.get("band", {})
            five = bd.get("five")
            t2 = bd.get("t2")
            log("  eta*_%s %s raw %.4g SE %s -> eta %.4g%s%s | dL_F %.4e  N %+.3e SE_N %.2e%s | Z %s SE(Z) %s -> %s%s | "
                "readout R %s SE_R %s [first order in SE_Dn/Dn]%s" % (
                    a_, "[%s]" % A_["label"], A_["eta_raw"], fmt(A_["SE_eta"]), A_["eta"],
                    " cap-set (at rho32)" if A_["cap_set"] else "", " NEGATIVE" if A_["negative"] else "",
                    A_["dL_F"], A_["N"], A_["SE_N"],
                    (" guard(not resolved negative) %s" % A_["guard"]["pass"]) if a_ == "B" else "",
                    fmt(A_.get("Z"), "%+.3e"), fmt(A_.get("SE_Z"), "%.2e"), A_["side"],
                    (" (%s)" % A_["side_note"]) if "side_note" in A_ else "",
                    fmt(A_["R"]), fmt(A_["SE_R"]), " ; R cap-set (eta and s_A both at the cap)" if A_["both_cap_set"] else ""))
            if a_ != "B" and bd:
                log("    band [E12 (c)] r_eta %.3g (r_max %.3f) band %s clip low %s at cap %s | five %s | t1 %s [first order] | t2 %s | %s%s" % (
                    bd["r_eta"], bd["r_max"], ["%.4g" % v for v in bd.get("band", [])] or "-", bd.get("clipped_low", "-"),
                    bd.get("clipped_at_cap", "-"),
                    {n: "%+.2e+-%.1e" % tuple(v) for n, v in five.items()} if five else "-", fmt(A_.get("t1"), "%.2e"),
                    (t2 if isinstance(t2, str) else ("%+.2e+-%.1e" % tuple(t2[:2]))) if t2 is not None else "-",
                    bd.get("reason", ""),
                    (" | hypothesis record %s" % A_["hypothesis_record"]) if "hypothesis_record" in A_ else ""))
        log("  dL_F(1) %.4e  dL_F(s_A) %.4e%s ; cross-checks rel: %s" % (
            S["dL_F"]["1"], S["dL_F"]["A"], " ; s = 1 beyond the cap (may have left R, estimate)" if S["s1_beyond_cap"] else "",
            {k_: "%.1e" % v_[2] for k_, v_ in S["cross_checks"].items()}))
    if RES["investigate"] or RES["class_i"]:
        for c_ in RES["class_i"]:
            log("CLASS (i) %s: left R or unclassified (E10 item 5); never 'inside R'" % c_)
        log("BRANCH: withheld (%s)" % ("INVESTIGATE" if RES["investigate"] else "STOP class (i)"))
        return 8 if RES["investigate"] else 9
    log("TABLE (labels: %s)" % LABEL)
    log("  %-5s %-4s %-8s %-8s %-9s %-9s %-17s | %-40s | %-40s | %-40s" % (
        "k", "late", "rho32", "s_A", "Dn", "SE_Dn", "status", "eta*_B: eta Z SE(Z) side [R]", "eta*_m: eta(SE) Z(b) SE side [R]",
        "eta*_D: eta(SE) Z(b) SE side [R]"))
    for S in rows:
        cells = []
        for a_ in ("B", "m", "D"):
            A_ = S["arms"][a_]
            cells.append("%.3g%s%s %s %s %s [%s]" % (A_["eta"], "(%.2g)" % A_["SE_eta"] if A_["SE_eta"] is not None else "",
                                                  "c" if A_["cap_set"] else "", fmt(A_.get("Z"), "%+.2e"), fmt(A_.get("SE_Z"), "%.1e"),
                                                  A_["side"][:24], fmt(A_["R"], "%.3g")))
        log("  %-5d %-4s %-8.4g %-8.4g %-9.3e %-9.2e %-17s | %-40s | %-40s | %-40s" % (
            S["state"], "yes" if S["late"] else "", S["rho32"], S["s_A"]["s_A"], S["Dn"], S["SE_Dn"], S["status"], *cells))
    log("  (c after eta = cap-set at rho32; sides by E12 via measerr: eta*_B single point (a)1, eta*_m and eta*_D the band rule (c) "
        "with r_max = sqrt(%g); per state, 2 SE; no family-wise error claim; [R] is a readout only [first order in SE_Dn/Dn]; R = 1 by "
        "construction where an eta and s_A are both cap-set)" % P_ETA)
    log("  (a) guard, all states: N(eta*_B) not resolved negative = mean(N) > -2 SE(N) (E12 (a),(d); tolerates per-state harm below "
        "~2 SE(N)): " + "; ".join("k %d N_B %+.3e SE_N %.2e %s" % (S["state"], S["arms"]["B"]["N"], S["arms"]["B"]["SE_N"],
                                                                   "pass" if S["arms"]["B"]["guard"]["pass"] else "not passed") for S in rows))
    br, counts = branch(rows)
    RES["branch"], RES["counts"] = br, counts
    log("COUNTS %s" % json.dumps(counts))
    log("BRANCH: %s" % br)
    log("BRANCH TAKEN: %s" % counts["rule"])
    RES["complete"] = True
    log("D3 ONESTEP OK")
    return 0


def main():
    if os.path.exists(OUT) and os.listdir(OUT):
        sys.exit("ABORT: %s exists and is not empty (each run writes to a new folder)" % OUT)
    os.makedirs(OUT, exist_ok=True)
    RES["settings"] = {"mode": MODE, "YDEV": os.environ["YDEV"], "dev": DEV, "seed": ys.SEED, "loss": ys.LOSS, "LR": LR, "K": K,
                       "states": STATES, "late": LATE, "new_states": NEW, "sets": {"D": [SEED_D, ND], "A": [SEED_A, NA], "F": [SEED_F, NF]},
                       "RCAP": RCAP, "grid": "%d log points over 3 decades below the cap, + s = 1 if 1 < cap" % GRID_N,
                       "floor_nats": FLOOR_NATS, "xtol": XTOL, "rtol20": RTOL20, "model": {"T": T, "V": ys.V, "D": ys.D, "NB": ys.NB, "B": B},
                       "torch": torch.__version__, "tf32_at_start": tf32_flags(), "host": os.uname().nodename}
    RES["imports_start"] = imported_md5s()
    log("d3_scale.py %s: %s" % (MODE, json.dumps(RES["settings"])))
    for f_, h_ in sorted(RES["imports_start"].items()):
        log("import md5 %s  %s" % (h_, f_))
    rc = 1
    try:
        rc = {"repro": mode_repro, "states": mode_states, "onestep": mode_onestep}[MODE]()
    finally:
        RES["imports_end"] = imported_md5s()
        if RES["imports_end"] != RES["imports_start"]:
            RES["flags"].append("IMPORTS CHANGED during the run")
            rc = 7
        RES["flops_F"] = flops_F()
        RES["flops"] = RES["flops_F"] * F_FWD
        RES["wall_s"] = time.time() - T0
        dump()
        log("FLOPS %.4g F (%.3g flops; F = %.4g, one forward on %d sequences) wall %.0fs rc %d complete %s flags %s" % (
            RES["flops_F"], RES["flops"], F_FWD, B, RES["wall_s"], rc, RES["complete"], RES["flags"] or "none"))
    return rc


if __name__ == "__main__":
    sys.exit(main())
