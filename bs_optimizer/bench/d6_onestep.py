#!/usr/bin/env python
"""bench_d6_onestep.py (staged for bench/d6_onestep.py) -- D6 rev 4.8 code_r48 (active/inbox/2026-11-30_1938_active-admin_D6-GN-
diag-transport-rev4.8.md, c82b7b98): onestep reads the rev 4.6 replay states (no replay) and scales every arm by O4 with an
INDEPENDENT numerator (g_D1, g_D2 from D = seed 31003 split in halves; T1) or SOAP's own step length (T2), chosen by the CPU TEST
(etad_test); branch by the four-way agreement rule; non-finite values stop with INVESTIGATE (exit 8), never rewritten.
rev 4.6 text follows, kept for the replay and refcheck modes: D6 rev 4.6 (active/inbox/2026-11-30_1744_active-admin_D6-GN-diag-
transport-rev4.6.md, md5 0f3c239537c687e4583c94e75363c623; CONSOLIDATED ALL_FOUR_PASS on 0f3c2395).  CE only (MSE held for MSEgap).

Subcommands (every output goes to a NEW folder; an existing non-empty folder is refused):
  unit                 U0 (RUN PLAN 1, CPU): the coded transport (lam * P(d), oh1.py L467-474's form) on a model linear in the
                       weights whose GN is diagonal in a SOAP-style basis equals the next gradient to <= 1e-10.  TRANSPORT UNIT OK
  t0check              RUN PLAN 2 (CPU): T0 items 2-3 (theory/inbox/2026-11-30_1712_worker-D6_T0-stability.md) on synthetic
                       diagonals at w = 0.3, 0.9 (thresholds 2 and 2(1+w)/(1-w)); the eigenvalue 1 of item 3 on a singular G;
                       the power iteration used for rho_T against eigvals of an explicit M.  T0 DIAG OK
  replay OUT [K,...]   RUN PLAN 4: published SOAP (soap.py d90c23e2, unmodified update) CE, YSEED, rate YLR (0.025), YK (600)
                       steps' linear decay, exactly bso.run_soap's loop; to each state k: shadow readings from call max(k-200, 2),
                       two read-only ppool shadows (OH1.ppool_gain / ppool_record, oh1.py L336-435, used unchanged) with
                       prior (a) mhat = exp_avg / (1 - b1^s), s = SOAP's state["step"] before the call (pre-reading), and
                       prior (b) mhat + lam_sh * P(d_prev), lam_sh the shadow's own diag-G state held BEFORE the call's lambda
                       reading (oh1.py L467-474), updated after Tr (oh1.py L478-488, lamavg pi1).  A non-finite nu or per-
                       sequence gradient before ppool_record stops the replay (INVESTIGATE).  Saves theta_k, SOAP's state,
                       d (the last call's displacement), lam_sh, g_a, g_b at T*, T*/2, 2T* per tensor.
                       REPLAY OK k=10,20 / STATE MATCHES F20 k=... / STATE SAVED k=... md5=... ; stop REPLAY MISMATCH
  onestep STATES OUT   RUN PLAN 5: M1 at the saved states (both in one call; the branch needs both).  Each state file's md5 is
                       compared with the STATE SAVED md5 in STATES/replay.json (and with YSTATES_MD5="k:md5,..." if set);
                       a mismatch stops (STATE MD5 MISMATCH).  64 fresh batches (seeds
                       61000-61063), arms (s) SOAP's realised step, (a) w m + (1-w) g^ at w in {0.9, w_a}, (b) w (m + G~ d) +
                       (1-w) g^ at w in {0.9, w_b}, each through SOAP's P~ (1 / (sqrt(v') + eps), v' with this reading, as SOAP),
                       scaled by O4's eta* = -a_1 / u^T G u (a_1 = the arm's own mixed gradient . u; u^T G u on the batch's
                       inputs), capped at 0.999 x rho^_24(u) (root test on the unit direction u/|u|, rescaled by 1/|u|, BEST_STEP
                       Thm 3.1; an ESTIMATE, never R); scored on F (2048 sequences, seed 31002), per sequence; the per-sequence
                       decreases are saved (perseq_k*.pt).  G~ for the one-step arms: 4 sampled-output readings at theta_k on sets
                       seeds 62000-62003 (separate from the 64 batches and F, hash-checked).  rho_T (T0 item 1) by power
                       iteration, a readout only.  Guard (T0 item 2): per scored batch i at its own eta*_i (arm b, w_b), the
                       S-energy share of directions with block radius < 1 (a_q = eta*_i p~_q lam~_q; a_q = 0 outside), read at
                       90/95/99 %; holds at t if the share is >= t on every batch.  Branches by the paired per-batch contrasts
                       Z^A = gain - 0.05 dec_a, Z^B = gain - 0.01 dec_a and dec_a itself, on the I x S table (batch x F sequence),
                       SE^2 = Var_i(row means)/I + Var_s(column means)/S (crossed; conservative by sigma_e^2/(I S)).
                       ONESTEP DONE ; stop INVESTIGATE (non-finite: a step outside the R estimate, or inside only the estimate,
                       is "left R or unclassified", never "inside R"; CHARTER L390)
env: YDEV (required, as oh1.py), YLOSS=ce (refused otherwise), YSEED (5), YLR (0.025), YK (600), SMOKE=1 (cut sizes, labelled).
Index convention (TRACE.md "Indices"): theta_k = the parameters after k calls of the loop (bso.run_soap / a1s1a.py), so the step
taken AT the state is call k+1; the contract's m^_{k-1} = exp_avg after call k / (1 - b1^s), s = SOAP's state["step"] after call k
(= k - 1); its d_{k-1} = theta_k - theta_{k-1}; Q = the basis held for call k+1.
"""
import hashlib
import json
import math
import os
import subprocess
import sys
import time

import torch
from torch.func import grad, jvp, vjp, vmap

import oh1                                   # YDEV check, OH1 (ppool), root_R, seq_hashes; imports bso, series, rootR, soap
import bso
import yardstick_seq as ys
from soap import SOAP                        # on sys.path via oh1 (third_party/soap, md5 d90c23e2)

E, DEV, LOSS = ys.E, ys.DEV, ys.LOSS
T, B, O = ys.T, ys.B, ys.O
Bh = B // 2
SEED = ys.SEED
SMOKE = E("SMOKE", "") == "1"
LR, K = float(E("YLR", "0.025")), int(E("YK", "600"))
B1, B2, EPS, PF = 0.9, 0.95, 1e-8, 10               # the project's SOAP settings (charter §4; F1c)
KR, RCAP = 24, 0.999                                 # root-test order; the owner's labelled guard on the estimate (CHARTER L391)
HORIZON, TCLIP = 200, 200                            # shadow readings from call max(k - 200, 2); T clipped to 200 stored readings
NB1 = 2 if SMOKE else 64                             # one-step batches per state (contract: 64)
NF = 64 if SMOKE else 2048                           # F (contract: 2048, seed 31002)
NIT = 8 if SMOKE else 60                             # power iterations for rho_T
NGT = 4                                              # G~ readings (seeds 62000-62003)
SEED_F, SEED_B1, SEED_GT = 31002, 61000, 62000
THETA = {150: "bso_A1s1a_pilot/tensors/theta_150.pt", 500: "bso_A1s3_r1/state500/tensors/theta_500.pt"}
THETA_MD5 = {150: "9fd7c960", 500: "abecb63c0f48c130eec4fb0405605ad8"}
F1C = "bso_A1_sweep0b/ce_s%d.json"
DEPS = ["oh1.py", "bso.py", "yardstick_seq.py", "series.py", "rootR.py"]
T0W = time.time()
if LOSS != "ce":
    sys.exit("bench_d6_onestep.py: CE only (D6 rev 4.6: the MSE leg is held for MSEgap); YLOSS=%r refused" % LOSS)


def md5f(path):
    with open(path, "rb") as fh:
        return hashlib.md5(fh.read()).hexdigest()


def newdir(d):
    if os.path.exists(d) and os.listdir(d):
        sys.exit("bench_d6_onestep.py: %s exists and is not empty; never overwritten" % d)
    os.makedirs(d, exist_ok=True)


def provenance():
    here = os.path.dirname(os.path.abspath(oh1.__file__))
    pv = {f: md5f(os.path.join(here, f)) for f in DEPS}
    pv["self"] = md5f(os.path.abspath(__file__))
    pv["soap.py"] = md5f(sys.modules["soap"].__file__)
    try:
        pv["commit"] = subprocess.check_output(["git", "-C", here, "rev-parse", "HEAD"], text=True).strip()
        pv["clean_bench"] = subprocess.check_output(["git", "-C", here, "status", "--porcelain", "--", "."], text=True).strip() == ""
    except Exception as e_:                          # noqa: BLE001
        pv["commit"] = "unknown (%s)" % e_
    pv.update(smoke=SMOKE, dev=DEV, seed=SEED, lr=LR, K=K, torch=torch.__version__)
    return pv


# --------------------------------------------------------------------------------------------- the published optimizer, one hook
class ShadowSOAP(SOAP):
    """Published SOAP; its update is not changed.  The only addition (as OH1, oh1.py L314-327): at a basis refresh the shadow's
    diagonal state 'lam_sh' gets the same re-ordering SOAP applies to exp_avg_sq [truncation: permuted, not rotated]."""
    def get_orthogonal_matrix_QR(self, state, max_precond_dim=10000, merge_dims=False):
        if state.get("lam_sh") is not None:
            for ind, (m, o) in enumerate(zip(state["GG"], state["Q"])):
                if len(m) == 0:
                    continue
                o_ = o.data.float()
                idx = torch.argsort(torch.diag(o_.T @ m.data.float() @ o_), descending=True)
                state["lam_sh"] = state["lam_sh"].index_select(ind, idx)
        return super().get_orthogonal_matrix_QR(state, max_precond_dim, merge_dims)


def transport(lam, d, st, opt):
    """G~ d in SOAP's current basis: lam * P(d) (oh1.py L470-474, the gnd form; DESIGN M2, order 1) [truncation: order 1 in tau;
    GN; diagonal in SOAP's basis]"""
    return lam * opt.project(d, st)


def lam_reading(sa_i, sb_i, st, opt, lam):
    """oh1.py L478-488 (lamavg pi1): the diag-G reading from the two halves' sampled-output gradients, then the pi1 update"""
    l1, l2 = (Bh * T) * opt.project(sa_i, st) ** 2, (Bh * T) * opt.project(sb_i, st) ** 2
    lr_, ln_ = 0.5 * (l1 + l2), (l1 - l2) ** 2 / 4
    if lam is None:
        return lr_.clone()
    new, _ = bso.pi1_update(lam, lr_, ln_ / lam.clamp_min(1e-30) ** 2)
    return new


def g_at_T(W, T_):
    """ppool's g (oh1.py L356-368: window mean, Theorem 3's b_T, clip) on the last T_ stored readings; T_ clipped to those stored"""
    n = len(W["nu"])
    if n == 0:
        return 1.0, 0
    T_ = int(max(1, min(T_, n)))
    X, Y = W["sig"][-T_:], W["nu"][-T_:]
    Xb, Yb = sum(X) / T_, sum(Y) / T_
    b = (oh1._var(Y) / Yb ** 2 - oh1._cov(X, Y) / (Xb * Yb)) / T_ if T_ >= 2 else 0.0
    return min(max(1.0 - Xb / (Yb * (1.0 + b)), 0.0), 1.0), T_


def new_gain():
    """a container for OH1's ppool estimator, used read-only: only ppool_gain / ppool_record are called (no step)"""
    return oh1.OH1([torch.zeros(1, device=DEV)], dict(oh1.ARM0, gain="ppool"))


def held_ref():
    try:
        for arm in json.load(open(os.path.join(os.environ["SCRATCH"], "hn_logs", F1C % SEED)))["res"]:
            if arm["arm"].get("opt") == "soap" and abs(float(arm["arm"]["lr0"]) - LR) < 1e-12:
                return {int(k_): h_ for k_, _, h_ in arm["hl"]}
    except Exception as e_:                          # noqa: BLE001
        print("F1C REFERENCE NOT READ (%s)" % e_, flush=True)
    return {}


# --------------------------------------------------------------------------------------------------------------------- replay
def replay(out, ks):
    newdir(out)
    ks = sorted(ks)
    kmax = ks[-1]
    pv = provenance()
    print("SETTINGS d6 replay ; loss %s seed %d lr %g K %d states %s ; shadow from call max(k-%d,2) ; smoke %s ; dev %s ; md5 %s"
          % (LOSS, SEED, LR, K, ks, HORIZON, SMOKE, DEV, json.dumps({k_: v_ for k_, v_ in pv.items() if k_ != "torch"})), flush=True)
    pool = bso.make_pool(K)
    p = {k_: v.clone().requires_grad_(True) for k_, v in ys.init(SEED).items()}
    names = list(p.keys())
    plist = [p[k_] for k_ in names]
    opt = ShadowSOAP(plist, lr=LR, betas=(B1, B2), weight_decay=0.0, precondition_frequency=PF)
    gen_sv = torch.Generator(device=DEV).manual_seed(4242 + SEED)       # as oh1.py (sampled outputs)
    gsep = torch.Generator(device=DEV).manual_seed(7070 + SEED)         # as oh1.py (xsep sequences)
    ref, okrep, info = held_ref(), True, dict(provenance=pv, states={})
    sh, dprev = None, [None] * len(plist)
    fq_ = lambda q_, xi, yi: ys.loss_fn(ys.fwd(q_, xi[None]), yi[None])
    for c in range(1, kmax + 1):
        kk = next((k_ for k_ in ks if max(k_ - HORIZON, 2) <= c <= k_), None)      # the state this call's shadow serves
        if kk is not None and (sh is None or sh["k"] != kk):
            sh = dict(k=kk, GA=new_gain(), GB=new_gain(), pa={}, pb={}, n=0, skip=0, trnone=0, c0=c, s_list=[])
            for v in plist:
                opt.state[v]["lam_sh"] = None
            print("SHADOW start k=%d at call %d" % (kk, c), flush=True)
        x, y = pool[0][(c - 1) * B:c * B], pool[1][(c - 1) * B:c * B]
        for g_ in opt.param_groups:
            g_["lr"] = LR * (1 - (c - 1) / K)
        opt.zero_grad()
        ys.loss_fn(ys.fwd(p, x), y).backward()                               # exactly bso.run_soap's gradient
        if kk is not None:
            st0 = opt.state[plist[0]]
            if "Q" not in st0 or st0["step"] < 1:      # prior mhat = exp_avg / (1 - b1^0) undefined before SOAP's first counted
                sh["skip"] += 1                        # update (call 2): no reading (logged)
            else:
                pd_ = {k_: v.detach() for k_, v in zip(names, plist)}
                q = [v.detach().requires_grad_(True) for v in plist]
                qd = dict(zip(names, q))
                gh, shh = [], []
                for xh, yh in ((x[:Bh], y[:Bh]), (x[Bh:], y[Bh:])):
                    z = ys.fwd(qd, xh)
                    gh.append(torch.autograd.grad(ys.loss_fn(z, yh), q, retain_graph=True))
                    sv = bso.sampled_vector(z.detach(), gen_sv)
                    shh.append(torch.autograd.grad((z * sv).sum() / (Bh * T), q))
                xe, ye = ys.draw(B, gsep)                                     # xsep: separate sequences, never trained on
                Gq = vmap(grad(fq_), in_dims=(None, 0, 0))(pd_, xe, ye)
                for G in (sh["GA"], sh["GB"]):
                    G.chi_now = c % oh1.ARM0["xchi"] == 0
                for i, v in enumerate(plist):
                    st = opt.state[v]
                    s = st["step"]
                    prior_a = st["exp_avg"] / (1.0 - B1 ** s)                 # pre-reading memory, in the basis held for call c
                    gp = opt.project(v.grad, st)                              # the reading g^_c
                    Tr = transport(st["lam_sh"], dprev[i], st, opt) if (st.get("lam_sh") is not None and dprev[i] is not None) \
                        else None
                    if Tr is None:
                        sh["trnone"] += 1
                    prior_b = prior_a + Tr if Tr is not None else prior_a
                    ra, rb = opt.project(gh[0][i], st), opt.project(gh[1][i], st)
                    for lab_, t_ in (("nu_a", gp - prior_a), ("nu_b", gp - prior_b), ("per-sequence gradients", Gq[names[i]]),
                                     ("half-batch readings", ra), ("half-batch readings", rb)):
                        if not bool(torch.isfinite(t_).all()):   # oh1.py L364's min(max(gw, 0), 1) would pass a NaN through
                            print("INVESTIGATE call %d tensor %s: non-finite %s before ppool_record" % (c, names[i], lab_),
                                  flush=True)
                            sys.exit(8)
                    for G, prior, px in ((sh["GA"], prior_a, sh["pa"]), (sh["GB"], prior_b, sh["pb"])):
                        g_t, f_t = G.ppool_gain(i)
                        pr = px.setdefault(i, {})
                        pr["Q"] = st["Q"]
                        G.ppool_record(i, pr, gp - prior, Gq[names[i]].detach(), ra, rb, g_t, f_t)
                    st["lam_sh"] = lam_reading(shh[0][i], shh[1][i], st, opt, st.get("lam_sh"))   # AFTER Tr (oh1.py L478-488)
                sh["n"] += 1
                sh["s_list"].append(int(st0["step"]))
        th_old = [v.detach().clone() for v in plist]
        opt.step()
        dprev = [v.detach() - o_ for v, o_ in zip(plist, th_old)]
        if c % ys.EVAL == 0:
            with torch.no_grad():
                h = ys.held({k_: v.detach() for k_, v in p.items()})
            if not math.isfinite(h):
                print("INVESTIGATE non-finite held-out loss at call %d" % c, flush=True)
                sys.exit(8)
            if c in (10, 20) and c in ref:
                rel = abs(h / ref[c] - 1)
                good = rel <= 1e-6
                okrep &= good
                print("REPLAY k=%d held %.9g F1c %.9g rel %.2e %s" % (c, h, ref[c], rel, "ok" if good else
                      ("differs (cpu smoke: not a gate)" if SMOKE else "MISMATCH")), flush=True)
        if c == 20:
            if okrep and ref:
                print("REPLAY OK k=10,20", flush=True)
            elif not SMOKE:
                print("REPLAY MISMATCH k=10,20", flush=True)
                sys.exit(1)
        if c in ks:
            save_state(out, c, names, plist, opt, dprev, sh, info)
    with open(os.path.join(out, "replay.json"), "w") as fh:
        json.dump(info, fh, indent=1)
    print("ALLDONE replay %.0fs" % (time.time() - T0W), flush=True)


def check_ref(k, pins=None):
    """cam must-fix 4: the reference theta file is the pinned one (THETA_MD5); a mismatch stops before any comparison"""
    pins = pins or THETA_MD5
    refp_ = os.path.join(os.environ["SCRATCH"], "hn_logs", THETA[k])
    got = md5f(refp_)
    if not got.startswith(pins[k]):
        print("REPLAY MISMATCH: reference file md5 k=%d (%s is %s, pinned %s)" % (k, THETA[k], got, pins[k]), flush=True)
        sys.exit(1)
    print("REFERENCE MD5 OK k=%d (%s %s)" % (k, THETA[k], got), flush=True)
    return refp_


def save_state(out, k, names, plist, opt, dprev, sh, info):
    th = {k_: v.detach().clone() for k_, v in zip(names, plist)}
    match = None
    if k in THETA and not SMOKE:                    # the replay must reproduce F20's saved states (float64 casts of float32)
        refp_ = check_ref(k)
        ref_ = torch.load(refp_, map_location=DEV)
        rel = max(float((th[k_].double() - ref_[k_].double()).abs().max() / ref_[k_].double().abs().max().clamp_min(1e-300))
                  for k_ in names)
        match = rel
        if rel > 1e-6:
            print("REPLAY MISMATCH state k=%d max rel %.2e (theta file %s)" % (k, rel, THETA[k]), flush=True)
            sys.exit(1)
        print("STATE MATCHES F20 k=%d max rel %.2e" % (k, rel), flush=True)
    gains, sopt = {}, {}
    for i, (nm, v) in enumerate(zip(names, plist)):
        st = opt.state[v]
        rec = {}
        for lab, G in (("a", sh["GA"]), ("b", sh["GB"])):
            g_, f_ = G.ppool_gain(i)                   # the gain for call k+1: readings through call k only
            W = G.win.get(i, dict(nu=[], sig=[]))
            Ts = f_.get("T", 0)
            Ts = int(Ts) if Ts == Ts else 0
            gh_, Th_ = g_at_T(W, max(1, Ts // 2))
            g2_, T2_ = g_at_T(W, min(2 * max(Ts, 1), TCLIP))
            rec[lab] = dict(g=g_, T=Ts, Tstar=f_.get("Tstar"), n=len(W["nu"]), g_half=gh_, T_half=Th_, g_two=g2_, T_two=T2_,
                            T2CLIP=int(2 * max(Ts, 1) > min(TCLIP, len(W["nu"]))),
                            early=sum(1 for s__ in sh["s_list"][-max(Ts, 1):] if s__ <= 25))
        gains[nm] = rec
        sopt[nm] = dict(exp_avg=st["exp_avg"].clone(), exp_avg_sq=st["exp_avg_sq"].clone(), Q=[q_.clone() if len(q_) else q_
                        for q_ in st["Q"]], step=int(st["step"]), d=dprev[i].clone(), lam_sh=None if st.get("lam_sh") is None
                        else st["lam_sh"].clone())
    path = os.path.join(out, "state_k%d.pt" % k)
    torch.save(dict(k=k, theta=th, sopt=sopt, gains=gains, names=names, seed=SEED, lr=LR, K=K, smoke=SMOKE), path)
    md = md5f(path)
    info["states"][k] = dict(path=path, md5=md5f(path), match_rel=match, gains=gains, readings=sh["n"], skipped=sh["skip"],
                             trnone=sh["trnone"], shadow_from_call=sh["c0"])
    ga = [gains[n_]["a"]["g"] for n_ in names]
    gb = [gains[n_]["b"]["g"] for n_ in names]
    print("STATE SAVED k=%d md5=%s ; shadow readings %d (from call %d; %d skipped: prior undefined) ; g_a median %.3f range "
          "[%.3f, %.3f] ; g_b median %.3f range [%.3f, %.3f] ; T2CLIP %d/%d" % (
              k, md, sh["n"], sh["c0"], sh["skip"], sorted(ga)[len(ga) // 2], min(ga), max(ga), sorted(gb)[len(gb) // 2], min(gb),
              max(gb), sum(gains[n_]["b"]["T2CLIP"] for n_ in names), len(names)), flush=True)


# --------------------------------------------------------------------------------------------------------------------- one-step
def lossF_seq(p, XF, YF):
    """per-sequence mean CE on F (chunks of 256)"""
    out = []
    with torch.no_grad():
        for a in range(0, XF.shape[0], 256):
            z = ys.fwd(p, XF[a:a + 256])
            out.append(torch.nn.functional.cross_entropy(z.reshape(-1, O), YF[a:a + 256].reshape(-1), reduction="none")
                       .reshape(-1, T).mean(1))
    return torch.cat(out).double()


def Gv(p, x, v):
    """G v (GN, CE): Psi^T H Psi v / N on inputs x (jvp then vjp); target-free"""
    f = lambda q: ys.fwd(q, x)
    z, dz = jvp(f, (p,), (v,))
    N = z.shape[0] * z.shape[1]
    pr = torch.softmax(z, -1)
    Hdz = (pr * dz - pr * (pr * dz).sum(-1, keepdim=True)) / N
    _, back = vjp(f, p)
    return back(Hdz.detach())[0]


def dot(a, b):
    return sum(float((a[k_].double() * b[k_].double()).sum()) for k_ in a)


def rho_power(apply, x0, nit):
    """spectral radius of the linear map 'apply' by power iteration: geometric-mean growth over the last half of nit iterations
    [estimate; a complex dominant pair oscillates within the window, its modulus is still the growth rate]"""
    x, logs = x0, []
    for _ in range(nit):
        x = apply(x)
        nrm = math.sqrt(sum(float((v.double() ** 2).sum()) for v in x))
        if not math.isfinite(nrm) or nrm == 0:
            return float("nan") if not math.isfinite(nrm) else 0.0
        logs.append(math.log(nrm))
        x = [v / nrm for v in x]
    h = max(1, nit // 2)
    return math.exp(sum(logs[-h:]) / h)


def block_radius(a, w, trans=True):
    """T0 item 2: the 2x2 block's spectral radius per direction (a = eta p lambda), w per tensor (tensor or float)"""
    a = a.double()
    w = torch.as_tensor(w, dtype=torch.float64, device=a.device)
    bb = -(1 + w - a) if trans else -(1 + w - (1 - w) * a)
    cc = w * (1 - a) if trans else w * torch.ones_like(a)
    disc = bb * bb - 4 * cc
    sq = torch.sqrt(disc.abs())
    real = torch.maximum((-bb + sq).abs(), (-bb - sq).abs()) / 2
    cplx = torch.sqrt(cc.abs())
    return torch.where(disc >= 0, real, cplx)


def crossed(Z):
    """mean and SE of the I x S table Z (batch i x F sequence s), crossed design: SE^2 = Var_i(row means)/I + Var_s(column
    means)/S (S8).  Under z_is = mu + a_i + b_s + e_is this is conservative by exactly sigma_e^2/(I S), with no law or additivity
    assumption needed (tm4, D6_theory.md L469-513); se_corr subtracts MS_e/(I S) (two-way residual mean square), a readout only."""
    Z = Z.double()
    I, S_ = Z.shape
    ri, cs, mu = Z.mean(1), Z.mean(0), float(Z.mean())
    vi = float(ri.var(unbiased=True)) if I > 1 else float("nan")
    vs = float(cs.var(unbiased=True)) if S_ > 1 else float("nan")
    se2 = vi / I + vs / S_
    if I > 1 and S_ > 1:
        res_ = Z - ri[:, None] - cs[None, :] + mu
        mse = float((res_ ** 2).sum()) / ((I - 1) * (S_ - 1))
    else:
        mse = float("nan")
    se2c = se2 - mse / (I * S_)
    return dict(mean=mu, se=math.sqrt(se2) if se2 == se2 else float("nan"), se_corr=math.sqrt(max(se2c, 0.0)) if se2c == se2c
                else float("nan"), var_i=vi, var_s=vs, ms_e=mse, I=I, S=S_)


# ------------------------------------------------------------------------------------- rev 4.8: independent O4 numerator (D)
REPLAY_OK = {"3798cd92db19f40ff355d1a233ea1d10"}    # the d6_onestep.py md5 that wrote the rev 4.6 replay states (read, not rerun)
SEED_D, ND = 31003, (64 if SMOKE else 1024)          # readout's D (contract L25): one draw, D1 = first ND/2, D2 = last ND/2 (W16)
SEED_DT, NDT, NBT = 63000, (64 if SMOKE else 1024), (2 if SMOKE else 4)   # TEST's D (CPU stream, contract L24) and subset
R_MAX = 0.1 ** 0.5                                   # r_eta admission bound, carried from D3 (tm5 W7: conservative)
ARMS = [("a09", "a", "09"), ("awa", "a", "wa"), ("b09", "b", "09"), ("bwb", "b", "wb")]
MISSROUTE = ("MISS-ROUTED: d6_onestep_ce_s5_branch | no task: transport's one-step gain not resolved at an independent scale "
             "on 1 seed, CE, 2 states; D4's transport term stays undecided (not closed) | revive: a second seed or state, the MSE "
             "leg after MSEgap, or BENCH2 problems (Problem set)")


def investigate(msg):
    """non-finite or impossible values stop the run (never rewritten): INVESTIGATE, exit 8"""
    print("INVESTIGATE " + msg, flush=True)
    sys.exit(8)


def mean_grad(th, names, X, Y):
    """weight-space mean CE gradient on the set (X, Y), chunks of 256 (equal chunks: the mean of chunk means)"""
    g, n = {n_: 0.0 for n_ in names}, 0
    for a in range(0, X.shape[0], 256):
        q = {k_: v.detach().clone().requires_grad_(True) for k_, v in th.items()}
        gl = torch.autograd.grad(ys.loss_fn(ys.fwd(q, X[a:a + 256]), Y[a:a + 256]), [q[n_] for n_ in names])
        for n_, g_ in zip(names, gl):
            g[n_] = g[n_] + g_.detach() * X[a:a + 256].shape[0]
        n += X[a:a + 256].shape[0]
    return {n_: v / n for n_, v in g.items()}


def perseq_dir(th, X, Y, u):
    """per-sequence directional derivative d_i = grad L_i . u (forward mode, chunks of 32); the mean is g_X . u"""
    out = []
    for a in range(0, X.shape[0], 32):
        f = lambda q: torch.nn.functional.cross_entropy(ys.fwd(q, X[a:a + 32]).reshape(-1, O), Y[a:a + 32].reshape(-1),
                                                         reduction="none").reshape(-1, T).mean(1)
        _, d = jvp(f, ({k_: v.detach() for k_, v in th.items()},), ({k_: v.detach() for k_, v in u.items()},))
        out.append(d.double())
    return torch.cat(out)


def state_setup(S, soapm):
    """shared by the TEST and the readout: SOAP basis, m, w_a/w_b, G~ (4 readings), one-step transport"""
    names, th, so = S["names"], S["theta"], S["sopt"]
    sts = {n_: dict(Q=so[n_]["Q"]) for n_ in names}
    P_ = lambda n_, X: soapm.project(X, sts[n_])
    PB = lambda n_, X: soapm.project_back(X, sts[n_])
    s_ = {n_: so[n_]["step"] for n_ in names}
    m = {n_: so[n_]["exp_avg"] / (1.0 - B1 ** s_[n_]) for n_ in names}
    wa = {n_: 1.0 - S["gains"][n_]["a"]["g"] for n_ in names}
    wb = {n_: 1.0 - S["gains"][n_]["b"]["g"] for n_ in names}
    lam, hG, gsets = {n_: 0.0 for n_ in names}, set(), []
    for j in range(NGT):
        xg, _ = ys.draw(B, torch.Generator(device=DEV).manual_seed(SEED_GT + j))
        gsets.append(xg)
        hG |= set(oh1.seq_hashes(xg))
        q = {k_: v.detach().clone().requires_grad_(True) for k_, v in th.items()}
        z = ys.fwd(q, xg)
        sv = bso.sampled_vector(z.detach(), torch.Generator(device=DEV).manual_seed(SEED_GT + 100 + j))
        gg = torch.autograd.grad((z * sv).sum() / (B * T), [q[n_] for n_ in names])
        for n_, g_ in zip(names, gg):
            lam[n_] = lam[n_] + (B * T) * P_(n_, g_) ** 2 / NGT
    Tk = {n_: lam[n_] * P_(n_, so[n_]["d"]) for n_ in names}
    return dict(names=names, th=th, so=so, P_=P_, PB=PB, s_=s_, m=m, wa=wa, wb=wb, lam=lam, hG=hG, gsets=gsets, Tk=Tk)


def batch_dirs(C, x, y):
    """the batch reading, SOAP's P~ (v' includes it), SOAP's own step (s) and the four arm directions u"""
    names, th, so, P_, PB = C["names"], C["th"], C["so"], C["P_"], C["PB"]
    q = {k_: v.detach().clone().requires_grad_(True) for k_, v in th.items()}
    gl = torch.autograd.grad(ys.loss_fn(ys.fwd(q, x), y), [q[n_] for n_ in names])
    gp = {n_: P_(n_, g_) for n_, g_ in zip(names, gl)}
    easp = {n_: B2 * so[n_]["exp_avg_sq"] + (1 - B2) * gp[n_] ** 2 for n_ in names}
    den = {n_: easp[n_].sqrt() + EPS for n_ in names}
    k = C["k"]
    lr_k = LR * (1 - k / K)
    bc1, bc2 = 1 - B1 ** (C["s_"][names[0]] + 1), 1 - B2 ** (C["s_"][names[0]] + 1)
    ea1 = {n_: B1 * so[n_]["exp_avg"] + (1 - B1) * gp[n_] for n_ in names}
    ds = {n_: -lr_k * (bc2 ** .5) / bc1 * PB(n_, ea1[n_] / den[n_]) for n_ in names}
    us, mixes = {}, {}
    for lab, pri, wk in ARMS:
        mix = {}
        for n_ in names:
            w_ = 0.9 if wk == "09" else (C["wa"][n_] if wk == "wa" else C["wb"][n_])
            prior = C["m"][n_] + C["Tk"][n_] if pri == "b" else C["m"][n_]
            mix[n_] = w_ * prior + (1 - w_) * gp[n_]
        us[lab] = {n_: -PB(n_, mix[n_] / den[n_]) for n_ in names}
        mixes[lab] = mix
    return gp, den, ds, us, mixes


def arm_scale(C, x, u, num, lab, j, tag):
    """O4 eta with an independent numerator: eta = -num.u / u^T G u (num = g_D1, g_D2), capped at 0.999 rho^_24(u)
    (estimate, labelled cap-set; +inf = no finite edge, uncapped, labelled).  Non-finite -> INVESTIGATE (exit 8).
    eta <= 0 (u not a descent direction for g_D): zero step, counted and printed (never silently dropped)."""
    names, th = C["names"], C["th"]
    p64 = {k_: v.double() for k_, v in th.items()}
    aN = sum(float((num[n_].double() * u[n_].double()).sum()) for n_ in names)
    uGu = bso.uGu({k_: v.detach() for k_, v in th.items()}, x, u)
    if not (math.isfinite(aN) and math.isfinite(uGu)) or uGu <= 0:
        investigate("k=%d batch %d arm %s %s: numerator.u %r, u^T G u %r" % (C["k"], j, lab, tag, aN, uGu))
    eta_s = -aN / uGu
    if SMOKE and _smoke_force_etad_neg(lab, j, tag):      # negative-test hook, SMOKE=1 only (refused on a gated run)
        eta_s = -abs(eta_s) if eta_s != 0 else -1.0
    un = math.sqrt(sum(float((u[n_].double() ** 2).sum()) for n_ in names))
    with torch.no_grad():
        rho, _ = oh1.root_R(p64, {n_: u[n_].double() / un for n_ in names}, x, KR)
    rho = rho / un
    if SMOKE and E("D6_SMOKE_FORCE_RHO", "") == "nan":
        rho = float("nan")
    if math.isnan(rho) or rho <= 0:
        investigate("k=%d batch %d arm %s %s: rho^_24 = %r (unclassified, never \"inside R\")" % (C["k"], j, lab, tag, rho))
    noedge = math.isinf(rho)
    # r50 (tm5 ruling on cam must 2): the contract's own object, the design's rule c = sign(eta)*min(|eta|, 0.999*rho^)
    # (oh1.py L1069, L1075-1078): a negative eta*_D is a signed step along -u, capped two-sided; NOTHING is excluded
    # (r49's exclusion selected on the outcome and biased dec_a's level up).  eta*_D <= 0 is counted, never dropped.
    eta = eta_s if noedge else math.copysign(min(abs(eta_s), RCAP * rho), eta_s)
    return dict(eta=eta, eta_star=eta_s, bind=int(abs(eta) < abs(eta_s)), noedge=int(noedge), nonneg=int(eta_s <= 0))


def _smoke_force_etad_neg(lab, j, tag):
    """SMOKE-only hook D6_SMOKE_FORCE_ETAD_NEG = 'lab:batch:half,...' or 'all': force eta*_D <= 0 on those cells."""
    v = E("D6_SMOKE_FORCE_ETAD_NEG", "")
    if not v:
        return False
    if v == "all":
        return True
    return any(c == "%s:%d:%s" % (lab, j, tag) for c in v.split(","))


# r50: no ETAD_NONPOS threshold -- nothing is excluded, so no exclusion INVESTIGATE (tm5 ruling, theory5/d6_r49_ruling.md)


def soap_scale(C, x, u, ds, lab, j):
    """T2: SOAP's own step length along u as the common readout scale (both arms), capped and labelled as arm_scale"""
    names, th = C["names"], C["th"]
    p64 = {k_: v.double() for k_, v in th.items()}
    un = math.sqrt(sum(float((u[n_].double() ** 2).sum()) for n_ in names))
    dn = math.sqrt(sum(float((ds[n_].double() ** 2).sum()) for n_ in names))
    if not (math.isfinite(un) and math.isfinite(dn)) or un <= 0:
        investigate("k=%d batch %d arm %s T2: |u| %r |d_SOAP| %r" % (C["k"], j, lab, un, dn))
    eta_s = dn / un
    with torch.no_grad():
        rho, _ = oh1.root_R(p64, {n_: u[n_].double() / un for n_ in names}, x, KR)
    rho = rho / un
    if SMOKE and E("D6_SMOKE_FORCE_RHO", "") == "nan":   # negative test hook, SMOKE=1 only (refused on a gated run)
        rho = float("nan")
    if math.isnan(rho) or rho <= 0:
        investigate("k=%d batch %d arm %s T2: rho^_24 = %r" % (C["k"], j, lab, rho))
    noedge = math.isinf(rho)
    eta = eta_s if noedge else min(eta_s, RCAP * rho)
    return dict(eta=eta, eta_star=eta_s, bind=int(eta < eta_s), noedge=int(noedge), nonneg=0)


def scored_dec(C, L0, u, eta, XF, YF, lab, j, tag):
    names, th = C["names"], C["th"]
    dec = L0 - lossF_seq({n_: th[n_] + eta * u[n_] for n_ in names}, XF, YF)
    if not bool(torch.isfinite(dec).all()):
        investigate("k=%d batch %d arm %s %s: non-finite loss on F at eta %.4g (a step inside only the estimate is 'left R "
                    "or unclassified')" % (C["k"], j, lab, tag, eta))
    return dec


def load_states(sdir, pv):
    """the rev 4.6 replay states, read by md5 (no replay): replay.json written by an accepted d6_onestep.py; YSTATES_MD5 pins"""
    files = sorted(f for f in os.listdir(sdir) if f.startswith("state_k") and f.endswith(".pt"))
    try:
        rj_ = json.load(open(os.path.join(sdir, "replay.json")))
        saved = {int(k_): v_["md5"] for k_, v_ in rj_["states"].items()}
        wrote = rj_.get("provenance", {}).get("self")
    except Exception as e_:                          # noqa: BLE001
        print("STATE MD5 MISMATCH: replay.json not read (%s)" % e_, flush=True)
        sys.exit(1)
    if wrote not in REPLAY_OK | {pv["self"]}:
        print("STATE MD5 MISMATCH: replay.json written by d6_onestep.py %s, not an accepted replay (%s)" % (wrote, sorted(REPLAY_OK)),
              flush=True)
        sys.exit(1)
    want = {int(a_.split(":")[0]): a_.split(":")[1] for a_ in E("YSTATES_MD5", "").split(",") if ":" in a_}
    out = []
    for fn in files:
        md_ = md5f(os.path.join(sdir, fn))
        S = torch.load(os.path.join(sdir, fn), map_location=DEV)
        k = S["k"]
        ok_md5 = saved.get(k) == md_ and (k not in want or want[k] == md_)
        print("STATE k=%d md5 %s ; STATE SAVED md5 %s%s ; replay code %s ; %s" % (
            k, md_, saved.get(k), (" ; YSTATES_MD5 %s" % want[k]) if k in want else "", wrote, "match" if ok_md5 else "MISMATCH"),
            flush=True)
        if not ok_md5:
            print("STATE MD5 MISMATCH k=%d" % k, flush=True)
            sys.exit(1)
        out.append(S)
    return out


# ------------------------------------------------------------------------------- RUN PLAN 1: the TEST completion (CPU, r_eta)
def etad_test(sdir, out):
    """contract L20-24: on NBT batches per state, eta*_D from D (seed 63000, CPU stream), its per-sequence SE (E12 (c)):
    SE_eta = sd_i(g_i . u)/sqrt(|D|) / u^T G u, r_eta = SE_eta/|eta*_D|; admitted where r_eta <= sqrt(0.1) and below the cap.
    Outcome: T1 if every arm is admitted on >= 3 of NBT batches at both states (W-G3: a disclosed convention that only selects
    the numerator); else T3 if arm a's decrease is < 0 at every scale tried (SOAP's step scale, and eta*_D where eta*_D > 0;
    contract L23); else T2."""
    newdir(out)
    pv = provenance()
    soapm = SOAP([torch.zeros(2, 2, device=DEV, requires_grad=True)])
    XF, YF = ys.draw(NF, torch.Generator(device=DEV).manual_seed(SEED_F))
    XD, YD = ys.draw(NDT, torch.Generator(device=DEV).manual_seed(SEED_DT))
    hF, hD = set(oh1.seq_hashes(XF)), set(oh1.seq_hashes(XD))
    print("SETTINGS d6 etad_test ; batches %d (seeds %d..) ; D %d (seed %d, %s stream) ; F %d ; r_max %.4f ; smoke %s" % (
        NBT, SEED_B1, NDT, SEED_DT, DEV, NF, R_MAX, SMOKE), flush=True)
    if hF & hD:
        print("OVERLAP D/F %d" % len(hF & hD), flush=True)
        sys.exit(1)
    res = dict(provenance=pv, states={}, smoke=SMOKE, label="TEST completion, %d batches, CPU stream, preliminary" % NBT)
    adm_all, a_nonneg = True, False     # a_nonneg: some arm-a decrease >= 0 at a scale tried (T2 scale, or eta*_D when > 0)
    for S in load_states(sdir, pv):
        k = S["k"]
        C = state_setup(S, soapm)
        C["k"] = k
        if C["hG"] & (hF | hD):
            print("OVERLAP k=%d G~ sets vs F/D" % k, flush=True)
            sys.exit(1)
        L0 = lossF_seq(C["th"], XF, YF)
        hB, rows = set(), []
        for j in range(NBT):
            x, y = ys.draw(B, torch.Generator(device=DEV).manual_seed(SEED_B1 + j))
            hb = set(oh1.seq_hashes(x))
            if hb & (hF | hD | C["hG"] | hB):
                print("OVERLAP k=%d batch %d" % (k, j), flush=True)
                sys.exit(1)
            hB |= hb
            gp, den, ds, us, _ = batch_dirs(C, x, y)
            for lab, _, _ in ARMS:
                u = us[lab]
                dseq = perseq_dir(C["th"], XD, YD, u)
                uGu = bso.uGu({k_: v.detach() for k_, v in C["th"].items()}, x, u)
                if not bool(torch.isfinite(dseq).all()) or not math.isfinite(uGu) or uGu <= 0:
                    investigate("k=%d batch %d arm %s TEST: per-sequence g.u finite %s, u^T G u %r" % (
                        k, j, lab, bool(torch.isfinite(dseq).all()), uGu))
                eta_D = -float(dseq.mean()) / uGu
                se_eta = float(dseq.std(unbiased=True)) / math.sqrt(dseq.numel()) / uGu
                r_eta = se_eta / abs(eta_D) if eta_D != 0 else float("inf")
                sc = soap_scale(C, x, u, ds, lab, j)
                un = math.sqrt(sum(float((u[n_].double() ** 2).sum()) for n_ in C["names"]))
                with torch.no_grad():
                    rho, _ = oh1.root_R({k_: v.double() for k_, v in C["th"].items()},
                                        {n_: u[n_].double() / un for n_ in C["names"]}, x, KR)
                rho = rho / un
                capv = RCAP * rho if math.isfinite(rho) else float("inf")
                below = eta_D > 0 and eta_D < capv
                admitted = below and r_eta <= R_MAX
                eta_Dc = eta_D if not math.isfinite(capv) else math.copysign(min(abs(eta_D), capv), eta_D)   # r50: signed, two-sided cap
                dec_D = float(scored_dec(C, L0, u, eta_Dc, XF, YF, lab, j, "TEST").mean())
                dec_S = float(scored_dec(C, L0, u, sc["eta"], XF, YF, lab, j, "TEST T2").mean())
                rows.append(dict(k=k, batch=j, arm=lab, eta_D=eta_D, se_eta=se_eta, r_eta=r_eta, cap=capv, below_cap=below,
                                 admitted=admitted, eta_T2=sc["eta"], T2_capset=sc["bind"], dec_D=dec_D, dec_T2=dec_S))
                if SMOKE and E("D6_SMOKE_FORCE_DEC_NEG", "") == "1":   # negative-test hook, SMOKE=1 only
                    dec_S, dec_D = -abs(dec_S) - 1e-6, -abs(dec_D) - 1e-6
                    rows[-1].update(dec_D=dec_D, dec_T2=dec_S)
                if lab.startswith("a") and (dec_S >= 0 or (eta_D > 0 and dec_D >= 0)):
                    a_nonneg = True
                print("ETAD k=%d batch %d arm %s: eta*_D %.4g SE %.2g r_eta %.3f (r_max %.3f) cap %.4g below %s admitted %s ; "
                      "dec_D %.5f ; T2 scale %.4g%s dec %.5f" % (
                          k, j, lab, eta_D, se_eta, r_eta, R_MAX, capv, below, admitted, dec_D, sc["eta"],
                          " (cap-set)" if sc["bind"] else "", dec_S), flush=True)
        for lab, _, _ in ARMS:
            n_ad = sum(int(r["admitted"]) for r in rows if r["arm"] == lab)
            need = max(1, (3 * NBT + 3) // 4)
            ok = n_ad >= need
            adm_all &= ok
            print("ETAD ADMIT k=%d arm %s: %d/%d batches admitted (need %d; W-G3 convention) -> %s" % (
                k, lab, n_ad, NBT, need, "ok" if ok else "not admitted"), flush=True)
        res["states"][k] = rows
    # r49 (cam must 1; contract L23): T3 only if dec_a < 0 at EVERY scale tried (the T2 scale and eta*_D where eta*_D > 0)
    outcome = "T1" if adm_all else ("T3" if not a_nonneg else "T2")
    if SMOKE and E("D6_SMOKE_FORCE_T1", "") == "1":     # negative/path-test hook, SMOKE=1 only: exercise the T1 readout path
        outcome = "T1"
    res["outcome"] = outcome
    with open(os.path.join(out, "etad_test.json"), "w") as fh:
        json.dump(res, fh, indent=1, default=float)
    print("ETAD TEST DONE outcome=%s%s" % (outcome, (" ; " + MISSROUTE) if outcome == "T3" else ""), flush=True)
    print("ALLDONE", flush=True)


# ----------------------------------------------------------------------------- RUN PLAN 2: the readout (GPU, after T1 or T2)
def onestep(sdir, out):
    num_mode = E("YD6NUM", "")
    if num_mode not in ("T1", "T2"):
        sys.exit("bench_d6_onestep.py onestep: YD6NUM must be T1 (g_D numerator) or T2 (SOAP's step scale); got %r" % num_mode)
    newdir(out)
    pv = provenance()
    soapm = SOAP([torch.zeros(2, 2, device=DEV, requires_grad=True)])
    XF, YF = ys.draw(NF, torch.Generator(device=DEV).manual_seed(SEED_F))
    XD, YD = ys.draw(ND, torch.Generator(device=DEV).manual_seed(SEED_D))
    hF, hD = set(oh1.seq_hashes(XF)), set(oh1.seq_hashes(XD))
    h2 = ND // 2
    res = dict(provenance=pv, states={}, smoke=SMOKE, numerator=num_mode)
    print("SETTINGS d6 onestep r4.8 ; numerator %s ; batches %d ; F %d (seed %d) ; D %d (seed %d; D1 = draws 0..%d, D2 = %d..%d) ; "
          "G~ %d readings (seeds %d..) ; kR %d cap %g ; smoke %s" % (
              num_mode, NB1, NF, SEED_F, ND, SEED_D, h2 - 1, h2, ND - 1, NGT, SEED_GT, KR, RCAP, SMOKE), flush=True)
    if hF & hD:
        print("OVERLAP D/F %d" % len(hF & hD), flush=True)
        sys.exit(1)
    for S in load_states(sdir, pv):
        k = S["k"]
        C = state_setup(S, soapm)
        C["k"] = k
        names, th = C["names"], C["th"]
        if C["hG"] & (hF | hD):
            print("OVERLAP k=%d: G~ sets vs F/D" % k, flush=True)
            sys.exit(1)
        gD = {1: mean_grad(th, names, XD[:h2], YD[:h2]), 2: mean_grad(th, names, XD[h2:], YD[h2:])}
        for hh in (1, 2):
            if not all(bool(torch.isfinite(v).all()) for v in gD[hh].values()):
                investigate("k=%d: non-finite g_D%d" % (k, hh))
        L0 = lossF_seq(th, XF, YF)
        rec = {a_[0]: {h: dict(dec=[], eta=[], etas=[], bind=[], noedge=[], nonneg=[]) for h in (1, 2)} for a_ in ARMS}
        rec_self = {a_[0]: [] for a_ in ARMS}
        rec_s = []
        Snu = {n_: 0.0 for n_ in names}
        dsum = {n_: 0.0 for n_ in names}
        hB, nbad = set(), 0
        for j in range(NB1):
            x, y = ys.draw(B, torch.Generator(device=DEV).manual_seed(SEED_B1 + j))
            hb = set(oh1.seq_hashes(x))
            nbad += len(hb & (hF | hD | C["hG"] | hB))
            hB |= hb
            gp, den, ds, us, mixes = batch_dirs(C, x, y)
            for n_ in names:
                dsum[n_] = dsum[n_] + den[n_] / NB1
                Snu[n_] = Snu[n_] + (gp[n_] - (C["m"][n_] + C["Tk"][n_])) ** 2 / NB1
            rec_s.append(scored_dec(C, L0, {n_: ds[n_] for n_ in names}, 1.0, XF, YF, "s", j, "SOAP"))
            for lab, _, _ in ARMS:
                u = us[lab]
                uGu_ = bso.uGu({k_: v.detach() for k_, v in th.items()}, x, u)
                a1 = sum(float((C["PB"](n_, mixes[lab][n_]).double() * u[n_].double()).sum()) for n_ in names)
                rec_self[lab].append(-a1 / uGu_ if uGu_ > 0 else float("nan"))     # readout only: rev 4.6's self-projection eta*
                if num_mode == "T2":
                    sc = soap_scale(C, x, u, ds, lab, j)
                    dec = scored_dec(C, L0, u, sc["eta"], XF, YF, lab, j, "T2")
                    for hh in (1, 2):                    # T2: one common scale; the D1/D2 axis of the agreement rule collapses
                        r_ = rec[lab][hh]
                        r_["dec"].append(dec); r_["eta"].append(sc["eta"]); r_["etas"].append(sc["eta_star"])
                        r_["bind"].append(sc["bind"]); r_["noedge"].append(sc["noedge"]); r_["nonneg"].append(0)
                else:
                    for hh in (1, 2):
                        sc = arm_scale(C, x, u, gD[hh], lab, j, "D%d" % hh)
                        dec = scored_dec(C, L0, u, sc["eta"], XF, YF, lab, j, "D%d" % hh)
                        r_ = rec[lab][hh]
                        r_["dec"].append(dec); r_["eta"].append(sc["eta"]); r_["etas"].append(sc["eta_star"])
                        r_["bind"].append(sc["bind"]); r_["noedge"].append(sc["noedge"]); r_["nonneg"].append(sc["nonneg"])
        if nbad:
            print("OVERLAP k=%d: %d scored-batch sequences shared with F, D, the G~ sets or earlier batches" % (k, nbad), flush=True)
            sys.exit(1)
        pth = os.path.join(out, "perseq_k%d.pt" % k)
        torch.save(dict(k=k, L0=L0.float().cpu(), numerator=num_mode, s=torch.stack(rec_s).float().cpu(),
                        dec={lab: {hh: torch.stack(rec[lab][hh]["dec"]).float().cpu() for hh in (1, 2)} for lab in rec},
                        seeds_batches=[SEED_B1 + j for j in range(NB1)], seed_F=SEED_F, seed_D=SEED_D), pth)
        print("PERSEQ k=%d saved %s md5 %s (I x S = %d x %d per arm and numerator half)" % (k, pth, md5f(pth), NB1, NF), flush=True)
        # ---- r50 (tm5 ruling): cells with eta*_D <= 0 are stepped (signed step along -u, capped two-sided) and counted
        for lab in rec:
            for hh in (1, 2):
                n_np = sum(rec[lab][hh]["nonneg"])
                if n_np:
                    print("ETAD_NONPOS k=%d arm %s D%d n=%d of %d batches (signed step along -u, capped two-sided; kept in Z, "
                          "the dec_a test and the guard)" % (k, lab, hh, n_np, NB1), flush=True)
        # ---- the four readings per test: numerator half hh in {1, 2} x {all batches, batches not cap-set in either arm}
        readings = {}
        for key_, la_, lb_ in (("w", "awa", "bwb"), ("09", "a09", "b09")):
            for hh in (1, 2):
                Da, Db = torch.stack(rec[la_][hh]["dec"]), torch.stack(rec[lb_][hh]["dec"])
                keep = list(range(NB1))      # r50: nothing excluded
                nocap = [i for i in keep if not rec[la_][hh]["bind"][i] and not rec[lb_][hh]["bind"][i]]
                for sub, idx in (("all", keep), ("nocap", nocap)):
                    if len(idx) < 2:
                        readings[(key_, hh, sub)] = None
                        print("ZTEST k=%d at %s D%d %s: %d batch(es), reading withheld" % (k, key_, hh, sub, len(idx)), flush=True)
                        continue
                    ia = torch.tensor(idx)
                    da, db = Da[ia], Db[ia]
                    t3 = dict(A=crossed((db - da) - 0.05 * da), B=crossed((db - da) - 0.01 * da), D=crossed(da), n=len(idx))
                    readings[(key_, hh, sub)] = t3
                    print("ZTEST k=%d at %s D%d %s (%d batches): dec_a mean %.4g SE %.2g (resolved %s) ; Z^A mean %.4g SE %.2g "
                          "(> 0 by 2 SE %s) ; Z^B mean %.4g SE %.2g (< 0 by 2 SE %s)" % (
                              k, "(w_a, w_b)" if key_ == "w" else "w = 0.9", hh, sub, len(idx), t3["D"]["mean"], t3["D"]["se"],
                              t3["D"]["mean"] - 2 * t3["D"]["se"] > 0, t3["A"]["mean"], t3["A"]["se"],
                              t3["A"]["mean"] - 2 * t3["A"]["se"] > 0, t3["B"]["mean"], t3["B"]["se"],
                              t3["B"]["mean"] + 2 * t3["B"]["se"] < 0), flush=True)
        capcnt = {lab: {hh: sum(rec[lab][hh]["bind"]) for hh in (1, 2)} for lab in rec}
        nonneg = {lab: {hh: sum(rec[lab][hh]["nonneg"]) for hh in (1, 2)} for lab in rec}
        noedge = {lab: {hh: sum(rec[lab][hh]["noedge"]) for hh in (1, 2)} for lab in rec}
        # ---- guard (T0 item 2) per scored batch at the step's own eta, arm b, w_b, per numerator half
        Ptil = {n_: 1.0 / dsum[n_] for n_ in names}
        Stot = sum(float(Snu[n_].sum()) for n_ in names)

        def gshare(eta_):
            sh_ = 0.0
            for n_ in names:
                a_q = eta_ * C["lam"][n_] * Ptil[n_]
                inside = (block_radius(a_q, C["wb"][n_], True) < 1) & (a_q > 0)
                sh_ += float(Snu[n_][inside].sum()) / Stot
            return sh_
        guard_t = {}
        for hh in (1, 2):
            shares = [gshare(e_) for e_ in rec["bwb"][hh]["eta"]]   # r50: every cell, at its signed step (a_q <= 0 -> share 0)
            guard_t[hh] = {t_: all(v_ >= t_ for v_ in shares) for t_ in (0.90, 0.95, 0.99)}
            print("GUARD k=%d D%d (T0 item 2 at each batch's own eta, arm b, w_b): share min %.4f median %.4f ; holds at "
                  "90/95/99%%: %s/%s/%s" % (k, hh, min(shares), sorted(shares)[len(shares) // 2], guard_t[hh][0.90],
                                             guard_t[hh][0.95], guard_t[hh][0.99]), flush=True)
        st_ = dict(k=k, readings={"%s|D%d|%s" % kk: v for kk, v in readings.items()}, guard_t={str(h): g for h, g in guard_t.items()},
                   dec_s=float(torch.stack(rec_s).mean()),
                   dec={lab: {hh: float(torch.stack(rec[lab][hh]["dec"]).mean()) for hh in (1, 2)} for lab in rec},
                   eta={lab: {hh: float(torch.tensor(rec[lab][hh]["eta"]).mean()) for hh in (1, 2)} for lab in rec},
                   eta_self_readout={lab: float(torch.tensor(v).mean()) for lab, v in rec_self.items()},
                   capset=capcnt, nonneg=nonneg, noedge=noedge)
        res["states"][k] = st_
        res.setdefault("_readings", {})[k] = readings
        res.setdefault("_guard", {})[k] = guard_t
        print("ONESTEP k=%d dec (numerator %s, D1/D2): s %.5g ; %s ; cap-set (at 0.999*rho^_24, unit-direction estimate; may have "
              "left R) %s of %d ; eta*_D <= 0 (signed step along -u, counted) %s ; no finite edge (uncapped, labelled) %s ; self-projection "
              "eta* (rev 4.6, readout only) %s" % (
                  k, num_mode, st_["dec_s"], json.dumps({lab: [round(v, 6) for v in d.values()] for lab, d in st_["dec"].items()}),
                  json.dumps(capcnt), NB1, json.dumps(nonneg), json.dumps(noedge),
                  json.dumps({lab: round(v, 5) for lab, v in st_["eta_self_readout"].items()})), flush=True)
    # ---- the branch (CE) under the agreement rule (contract L9): each reading decides (A)/(B)/(C) over both states as rev 4.6;
    # the branch is (A) or (B) only where all four readings agree, else (C).  Guard thresholds 90/95/99%: (C) unless all agree.
    ks = sorted(k_ for k_ in res["states"])
    R, G = res.pop("_readings"), res.pop("_guard")

    def branch_one(key_, hh, sub, t_):
        T_ = [R[k_][(key_, hh, sub)] for k_ in ks]
        if len(ks) < 2 or any(t3 is None for t3 in T_):
            return None
        if not all(t3["D"]["mean"] - 2 * t3["D"]["se"] > 0 for t3 in T_):
            return "C"
        if all(t3["A"]["mean"] - 2 * t3["A"]["se"] > 0 for t3 in T_) and all(G[k_][hh][t_] for k_ in ks):
            return "A"
        if all(t3["B"]["mean"] + 2 * t3["B"]["se"] < 0 for t3 in T_):
            return "B"
        return "C"

    def final(key_):
        per = {}
        for t_ in (0.90, 0.95, 0.99):
            rd = [branch_one(key_, hh, sub, t_) for hh in (1, 2) for sub in ("all", "nocap")]
            per[t_] = (rd[0] if (None not in rd and len(set(rd)) == 1) else "C", rd)
        fin = per[0.95][0] if len(set(v[0] for v in per.values())) == 1 else "C"
        return fin, per
    br_w, per_w = final("w")
    br_9, per_9 = final("09")
    for key_, br_, per_ in (("w", br_w, per_w), ("09", br_9, per_9)):
        print("BRANCH READINGS at %s: %s (readings D1-all, D1-nocap, D2-all, D2-nocap per guard threshold; None = withheld)" % (
            "(w_a, w_b)" if key_ == "w" else "w = 0.9", json.dumps({str(t_): v[1] for t_, v in per_.items()})), flush=True)
    print("BRANCH CE at (w_a, w_b): %s ; at w = 0.9: %s ; %s ; numerator %s ; agreement rule: all four readings must agree "
          "(D1/D2 x all/no-cap-set batches), else (C) ; label: 1 seed, 2 states, CE, preliminary; conditional on the 4-reading G~, "
          "w_a, w_b, the selected numerator and the ppool gain (open BESTGAIN)" % (
              br_w, br_9, "depends on the gain" if br_w != br_9 else "same branch", num_mode), flush=True)
    if br_w == "C" and br_9 == "C":
        print(MISSROUTE, flush=True)
    res.update(branch_w=br_w, branch_09=br_9,
               readings_w={str(t_): v[1] for t_, v in per_w.items()}, readings_09={str(t_): v[1] for t_, v in per_9.items()})
    with open(os.path.join(out, "onestep.json"), "w") as fh:
        json.dump(res, fh, indent=1, default=float)
    print("ONESTEP DONE %.0fs" % (time.time() - T0W), flush=True)
    print("ALLDONE", flush=True)


# --------------------------------------------------------------------------------------------------------------- CPU checks
def unit():
    """U0: model linear in the weights, quadratic loss, GN diagonal in a SOAP-style basis (Q_L, Q_R): the coded transport
    lam * P(d) added to the gradient at theta equals the gradient at theta + d to <= 1e-10 (double)."""
    torch.manual_seed(0)
    m_, n_ = 6, 5
    QL, _ = torch.linalg.qr(torch.randn(m_, m_, dtype=torch.float64))
    QR, _ = torch.linalg.qr(torch.randn(n_, n_, dtype=torch.float64))
    Lam = torch.rand(m_, n_, dtype=torch.float64) + 0.1
    Y = torch.randn(m_, n_, dtype=torch.float64)
    soapm = SOAP([torch.zeros(2, 2, requires_grad=True)])
    st = dict(Q=[QL, QR])
    def gradL(W):
        W = W.clone().requires_grad_(True)
        z = Lam.sqrt() * (QL.T @ W @ QR)                  # outputs linear in W; GN = Q_L (Lam o (Q_L^T . Q_R)) Q_R^T
        L = 0.5 * ((z - Y) ** 2).sum()
        return torch.autograd.grad(L, W)[0]
    W0, d = torch.randn(m_, n_, dtype=torch.float64), torch.randn(m_, n_, dtype=torch.float64)
    prior = soapm.project(gradL(W0), st) + transport(Lam, d, st, soapm)
    nxt = soapm.project(gradL(W0 + d), st)
    err = float((prior - nxt).abs().max() / nxt.abs().max())
    print("U0 transported prior vs next gradient: max rel %.2e" % err, flush=True)
    print("TRANSPORT UNIT OK" if err <= 1e-10 else "TRANSPORT UNIT FAIL", flush=True)
    return err <= 1e-10


def t0check():
    ok = True
    for w in (0.3, 0.9):
        for trans, target in ((True, 2.0), (False, 2 * (1 + w) / (1 - w))):
            lo, hi = 1e-6, 1e3                                   # bisection on a for block radius crossing 1
            for _ in range(200):
                mid = 0.5 * (lo + hi)
                r = float(block_radius(torch.tensor([mid], dtype=torch.float64), w, trans)[0])
                lo, hi = (mid, hi) if r < 1 else (lo, mid)
            # the same crossing from an explicit 2x2 matrix (eigvals), as T0 item 2's M_q
            a = lo * (1 - 1e-9)
            lamq, pq, eta = 1.0, 1.0, a
            A_ = 1 - eta * lamq * pq if trans else 1.0
            Mq = torch.tensor([[w * A_, (1 - w) * lamq], [-eta * pq * w * A_, 1 - eta * (1 - w) * pq * lamq]], dtype=torch.float64)
            rex = float(torch.linalg.eigvals(Mq).abs().max())
            good = abs(lo / target - 1) <= 1e-6 and rex < 1
            ok &= good
            print("T0 diag w=%.1f %s: crossing a = %.8f (theory %.8f) ; explicit M_q radius just below %.10f ; %s" % (
                w, "with transport" if trans else "without", lo, target, rex, "ok" if good else "DIFFERS"), flush=True)
    # item 3: singular G -> eigenvalue 1;  and the power iteration against eigvals of an explicit M
    torch.manual_seed(1)
    n = 6
    Qb, _ = torch.linalg.qr(torch.randn(n, n, dtype=torch.float64))
    ev = torch.tensor([0.0, 0.3, 0.7, 1.1, 1.6, 2.2], dtype=torch.float64)
    G = Qb @ torch.diag(ev) @ Qb.T
    Gt, Pt, eta, w = torch.diag(torch.diag(G)), torch.diag(torch.rand(n, dtype=torch.float64) + 0.5), 0.4, 0.9
    A = torch.eye(n, dtype=torch.float64) - eta * Gt @ Pt
    M = torch.cat([torch.cat([w * A, (1 - w) * G], 1), torch.cat([-eta * Pt @ (w * A), torch.eye(n, dtype=torch.float64)
                   - eta * (1 - w) * Pt @ G], 1)], 0)
    mu = torch.linalg.eigvals(M)
    d1 = float((mu - 1).abs().min())
    rex = float(mu.abs().max())
    rpi = rho_power(lambda xx: [M @ xx[0]], [torch.randn(2 * n, dtype=torch.float64)], 400)
    g3 = d1 < 1e-10 and abs(rpi / rex - 1) < 1e-3
    ok &= g3
    print("T0 item 3: singular G, min |mu - 1| = %.2e (eigenvalue 1) ; rho exact %.6f, power iteration %.6f ; %s" % (
        d1, rex, rpi, "ok" if g3 else "DIFFERS"), flush=True)
    print("T0 DIAG OK" if ok else "T0 DIAG FAIL", flush=True)
    return ok


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "refcheck":                            # the pinned reference files (cam must-fix 4); SMOKE=1 may override a pin to test
        pins_ = dict(THETA_MD5)
        if SMOKE:
            for a_ in E("D6_SMOKE_THETA_MD5", "").split(","):
                if ":" in a_:
                    pins_[int(a_.split(":")[0])] = a_.split(":")[1]
        for k_ in sorted(THETA):
            check_ref(k_, pins_)
        print("ALLDONE refcheck", flush=True)
        sys.exit(0)
    if cmd == "unit":
        sys.exit(0 if unit() else 1)
    if cmd == "t0check":
        sys.exit(0 if t0check() else 1)
    if cmd == "replay":
        ks_ = [int(v_) for v_ in (sys.argv[3].split(",") if len(sys.argv) > 3 else ["150", "500"])]
        replay(sys.argv[2], ks_)
    elif cmd == "onestep":
        onestep(sys.argv[2], sys.argv[3])
    elif cmd == "etad_test":
        etad_test(sys.argv[2], sys.argv[3])
    else:
        sys.exit(__doc__)
