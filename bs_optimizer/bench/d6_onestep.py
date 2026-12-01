#!/usr/bin/env python
"""bench_d6_onestep.py (staged for bench/d6_onestep.py) -- D6 rev 4.6 (active/inbox/2026-11-30_1744_active-admin_D6-GN-diag-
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
                            sys.exit(1)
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
                sys.exit(1)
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


def onestep(sdir, out):
    newdir(out)
    pv = provenance()
    soapm = SOAP([torch.zeros(2, 2, device=DEV, requires_grad=True)])        # project / project_back only (state passed in)
    files = sorted(f for f in os.listdir(sdir) if f.startswith("state_k") and f.endswith(".pt"))
    gF = torch.Generator(device=DEV).manual_seed(SEED_F)
    XF, YF = ys.draw(NF, gF)
    hF = set(oh1.seq_hashes(XF))
    res = dict(provenance=pv, states={}, smoke=SMOKE)
    print("SETTINGS d6 onestep ; states %s ; batches %d ; F %d (seed %d) ; G~ %d readings (seeds %d..) ; kR %d cap %g ; smoke %s"
          % (files, NB1, NF, SEED_F, NGT, SEED_GT, KR, RCAP, SMOKE), flush=True)
    saved = {}
    try:
        rj_ = json.load(open(os.path.join(sdir, "replay.json")))
        saved = {int(k_): v_["md5"] for k_, v_ in rj_["states"].items()}
        if rj_.get("provenance", {}).get("self") != pv["self"]:          # cam S3: the same code wrote the states
            print("STATE MD5 MISMATCH: replay.json was written by code md5 %s, this is %s" % (
                rj_.get("provenance", {}).get("self"), pv["self"]), flush=True)
            sys.exit(1)
    except Exception as e_:                          # noqa: BLE001
        print("STATE MD5 MISMATCH: replay.json not read (%s)" % e_, flush=True)
        sys.exit(1)
    want = {int(a_.split(":")[0]): a_.split(":")[1] for a_ in E("YSTATES_MD5", "").split(",") if ":" in a_}
    for fn in files:
        S = torch.load(os.path.join(sdir, fn), map_location=DEV)
        k, names = S["k"], S["names"]
        md_ = md5f(os.path.join(sdir, fn))
        ok_md5 = saved.get(k) == md_ and (k not in want or want[k] == md_)
        print("STATE k=%d md5 %s ; STATE SAVED md5 %s%s ; %s" % (k, md_, saved.get(k), (" ; YSTATES_MD5 %s" % want[k]) if k in want
              else "", "match" if ok_md5 else "MISMATCH"), flush=True)
        if not ok_md5:
            print("STATE MD5 MISMATCH k=%d" % k, flush=True)
            sys.exit(1)
        th = S["theta"]
        p64 = {k_: v.double() for k_, v in th.items()}
        so = S["sopt"]
        sts = {n_: dict(Q=so[n_]["Q"]) for n_ in names}
        P_ = lambda n_, X: soapm.project(X, sts[n_])
        PB = lambda n_, X: soapm.project_back(X, sts[n_])
        s_ = {n_: so[n_]["step"] for n_ in names}
        m = {n_: so[n_]["exp_avg"] / (1.0 - B1 ** s_[n_]) for n_ in names}             # pre-reading memory (contract m^_{k-1})
        wa = {n_: 1.0 - S["gains"][n_]["a"]["g"] for n_ in names}
        wb = {n_: 1.0 - S["gains"][n_]["b"]["g"] for n_ in names}
        # G~ at theta_k: 4 sampled-output readings on separate sets (contract L22)
        lam = {n_: 0.0 for n_ in names}
        hG = set()
        gsets = []
        for j in range(NGT):
            gen = torch.Generator(device=DEV).manual_seed(SEED_GT + j)
            xg, _ = ys.draw(B, gen)
            gsets.append(xg)
            hG |= set(oh1.seq_hashes(xg))
            q = {k_: v.detach().clone().requires_grad_(True) for k_, v in th.items()}
            z = ys.fwd(q, xg)
            sv = bso.sampled_vector(z.detach(), torch.Generator(device=DEV).manual_seed(SEED_GT + 100 + j))
            gg = torch.autograd.grad((z * sv).sum() / (B * T), [q[n_] for n_ in names])
            for n_, g_ in zip(names, gg):
                lam[n_] = lam[n_] + (B * T) * P_(n_, g_) ** 2 / NGT
        if hG & hF:                                    # cam S2: the G~ sets are separate from F (contract L22)
            print("OVERLAP k=%d: %d G~-set sequences shared with F" % (k, len(hG & hF)), flush=True)
            sys.exit(1)
        Tk = {n_: lam[n_] * P_(n_, so[n_]["d"]) for n_ in names}                       # G~ d, one-step transport
        lr_k = LR * (1 - k / K)
        bc1, bc2 = 1 - B1 ** (s_[names[0]] + 1), 1 - B2 ** (s_[names[0]] + 1)
        L0 = lossF_seq(th, XF, YF)
        arms = [("a09", "a", "09"), ("awa", "a", "wa"), ("b09", "b", "09"), ("bwb", "b", "wb")]
        rec = {a_[0]: dict(dec=[], eta=[], etas=[], bind=[], noedge=[]) for a_ in arms}
        rec["s"] = dict(dec=[])
        Snu = {n_: 0.0 for n_ in names}
        dsum = {n_: 0.0 for n_ in names}
        hB, nbad = set(), 0
        for j in range(NB1):
            x, y = ys.draw(B, torch.Generator(device=DEV).manual_seed(SEED_B1 + j))
            hb = set(oh1.seq_hashes(x))
            nbad += len(hb & (hF | hG | hB))
            hB |= hb
            q = {k_: v.detach().clone().requires_grad_(True) for k_, v in th.items()}
            gl = torch.autograd.grad(ys.loss_fn(ys.fwd(q, x), y), [q[n_] for n_ in names])
            gp = {n_: P_(n_, g_) for n_, g_ in zip(names, gl)}
            easp = {n_: B2 * so[n_]["exp_avg_sq"] + (1 - B2) * gp[n_] ** 2 for n_ in names}
            den = {n_: easp[n_].sqrt() + EPS for n_ in names}                          # SOAP's P~ (v' includes this reading)
            for n_ in names:
                dsum[n_] = dsum[n_] + den[n_] / NB1
                Snu[n_] = Snu[n_] + (gp[n_] - (m[n_] + Tk[n_])) ** 2 / NB1
            ea1 = {n_: B1 * so[n_]["exp_avg"] + (1 - B1) * gp[n_] for n_ in names}      # (s) SOAP's own step, its arithmetic
            ds = {n_: -lr_k * (bc2 ** .5) / bc1 * PB(n_, ea1[n_] / den[n_]) for n_ in names}
            rec["s"]["dec"].append(L0 - lossF_seq({n_: th[n_] + ds[n_] for n_ in names}, XF, YF))
            for lab, pri, wk in arms:
                mix = {}
                for n_ in names:
                    w_ = 0.9 if wk == "09" else (wa[n_] if wk == "wa" else wb[n_])
                    prior = m[n_] + Tk[n_] if pri == "b" else m[n_]
                    mix[n_] = w_ * prior + (1 - w_) * gp[n_]
                u = {n_: -PB(n_, mix[n_] / den[n_]) for n_ in names}
                a1 = sum(float((PB(n_, mix[n_]).double() * u[n_].double()).sum()) for n_ in names)
                uGu = bso.uGu({k_: v.detach() for k_, v in th.items()}, x, u)
                eta_s = -a1 / uGu if uGu > 0 else float("nan")
                un = math.sqrt(sum(float((u[n_].double() ** 2).sum()) for n_ in names))
                with torch.no_grad():                    # unit direction, rescaled: rho(u) = rho(u/|u|)/|u| (BEST_STEP Thm 3.1)
                    rho, _ = oh1.root_R(p64, {n_: u[n_].double() / un for n_ in names}, x, KR)
                rho = rho / un
                if SMOKE and E("D6_SMOKE_FORCE_RHO", "") == "nan":   # negative test hook, SMOKE=1 only (never on a gated run)
                    rho = float("nan")
                if math.isnan(rho) or rho <= 0:          # cam must-fix 2: never min() with NaN, never a silent uncap
                    print("INVESTIGATE k=%d batch %d arm %s: rho^_24 = %r (unclassified, never \"inside R\")" % (k, j, lab, rho),
                          flush=True)
                    sys.exit(1)
                noedge = math.isinf(rho)                 # +inf: no finite edge in the rho^_24 estimate; step left uncapped, labelled
                eta = eta_s if noedge else min(eta_s, RCAP * rho)
                if not (math.isfinite(eta_s) and eta_s > 0):
                    print("INVESTIGATE k=%d batch %d arm %s: eta* = %r (a_1 %r, u^T G u %r)" % (k, j, lab, eta_s, a1, uGu), flush=True)
                    sys.exit(1)
                dec = L0 - lossF_seq({n_: th[n_] + eta * u[n_] for n_ in names}, XF, YF)
                if not bool(torch.isfinite(dec).all()):
                    print("INVESTIGATE k=%d batch %d arm %s: non-finite loss on F at eta %.4g (rho^_24 %.4g; a step inside only "
                          "the estimate is 'left R or unclassified')" % (k, j, lab, eta, rho), flush=True)
                    sys.exit(1)
                r_ = rec[lab]
                r_["dec"].append(dec); r_["eta"].append(eta); r_["etas"].append(eta_s); r_["bind"].append(int(eta < eta_s)); r_["noedge"].append(int(noedge))
        if nbad:
            print("OVERLAP k=%d: %d scored-batch sequences shared with F, the G~ sets or earlier batches" % (k, nbad), flush=True)
            sys.exit(1)
        # ---- per-state summary: decreases, paired gains, rho_T, per-direction guard
        mean = lambda L_: float(torch.stack([d_.mean() for d_ in L_]).mean())
        def pair(lb, la):
            dd = torch.stack([b_.mean() - a_.mean() for b_, a_ in zip(rec[lb]["dec"], rec[la]["dec"])])
            return float(dd.mean()), float(dd.std(unbiased=True) / math.sqrt(len(dd))) if len(dd) > 1 else float("nan")
        g_w, se_w = pair("bwb", "awa")
        g_9, se_9 = pair("b09", "a09")
        da_w, da_9 = mean(rec["awa"]["dec"]), mean(rec["a09"]["dec"])
        # paired per-batch contrasts on the I x S table (batch x F sequence), crossed SE (S7, S8; W21)
        tab = {lab_: torch.stack(rec[lab_]["dec"]) for lab_ in rec}            # I x S, per-sequence decreases L0 - L
        tests = {}
        for key_, la_, lb_ in (("w", "awa", "bwb"), ("09", "a09", "b09")):
            Da, Db = tab[la_], tab[lb_]
            tests[key_] = dict(A=crossed((Db - Da) - 0.05 * Da), B=crossed((Db - Da) - 0.01 * Da), D=crossed(Da))
        pth = os.path.join(out, "perseq_k%d.pt" % k)
        torch.save(dict(k=k, L0=L0.float().cpu(), dec={lab_: v_.float().cpu() for lab_, v_ in tab.items()},
                        seeds_batches=[SEED_B1 + j for j in range(NB1)], seed_F=SEED_F), pth)
        print("PERSEQ k=%d saved %s md5 %s (I x S = %d x %d per arm)" % (k, pth, md5f(pth), NB1, NF), flush=True)
        st_ = dict(k=k, dec={kk_: mean(v_["dec"]) for kk_, v_ in rec.items()}, gain_w=g_w, se_w=se_w, rel_w=g_w / da_w,
                   gain_09=g_9, se_09=se_9, rel_09=g_9 / da_9, tests=tests,
                   eta={kk_: float(torch.tensor(v_["eta"]).mean()) for kk_, v_ in rec.items() if "eta" in v_},
                   eta_star={kk_: float(torch.tensor(v_["etas"]).mean()) for kk_, v_ in rec.items() if "etas" in v_},
                   bind={kk_: sum(v_["bind"]) for kk_, v_ in rec.items() if "bind" in v_},
                   noedge={kk_: sum(v_["noedge"]) for kk_, v_ in rec.items() if "noedge" in v_})
        st_["capset"] = {kk_: "cap-set (at 0.999*rho^_24, unit-direction estimate; may have left R) %d/%d" % (v_, NB1)
                         for kk_, v_ in st_["bind"].items()}
        st_["capset_in_test"] = {"w": bool(st_["bind"]["awa"] or st_["bind"]["bwb"]),
                                 "09": bool(st_["bind"]["a09"] or st_["bind"]["b09"])}
        Ptil = {n_: 1.0 / dsum[n_] for n_ in names}
        eta_soap = lr_k * (bc2 ** .5) / bc1
        xg = gsets[0]
        thd = {k_: v.detach() for k_, v in th.items()}

        def Mapply(eta_, w_, trans=True):
            def f(xx):
                mm, ee = dict(zip(names, xx[:len(names)])), dict(zip(names, xx[len(names):]))
                Ge = Gv(thd, xg, ee)
                Am = {n_: mm[n_] - (eta_ * PB(n_, lam[n_] * Ptil[n_] * P_(n_, mm[n_])) if trans else 0) for n_ in names}
                m1 = {n_: (w_[n_] if isinstance(w_, dict) else w_) * Am[n_] + (1 - (w_[n_] if isinstance(w_, dict) else w_)) * Ge[n_]
                      for n_ in names}
                e1 = {n_: ee[n_] - eta_ * PB(n_, Ptil[n_] * P_(n_, m1[n_])) for n_ in names}
                return [m1[n_] for n_ in names] + [e1[n_] for n_ in names]
            return f
        gx = torch.Generator(device=DEV).manual_seed(63000 + k)
        x0 = [torch.randn(th[n_].shape, generator=gx, device=DEV) for n_ in names] * 2
        rho_T = {"eta*_wb": rho_power(Mapply(st_["eta_star"]["bwb"], wb), x0, NIT),
                 "eta*_09": rho_power(Mapply(st_["eta_star"]["b09"], 0.9), x0, NIT),
                 "etaSOAP_09": rho_power(Mapply(eta_soap, 0.9), x0, NIT),
                 "etaSOAP_09_notrans": rho_power(Mapply(eta_soap, 0.9, False), x0, NIT)}
        Stot = sum(float(Snu[n_].sum()) for n_ in names)

        def gshare(eta_):
            """T0 item 2 guard at one eta: S-energy share of directions whose transport block radius < 1 (a_q = eta p~ lam~;
            a_q = 0 has radius exactly 1, outside); also the count of directions where 'radius < 1' and '0 < a_q < 2' differ"""
            sh_, ndis = 0.0, 0
            for n_ in names:
                a_q = eta_ * lam[n_] * Ptil[n_]
                inside = (block_radius(a_q, wb[n_], True) < 1) & (a_q > 0)       # W-T4: a_q == 0 outside, explicitly
                ndis += int((inside != ((a_q > 0) & (a_q < 2))).sum())
                sh_ += float(Snu[n_][inside].sum()) / Stot
            return sh_, ndis
        per_batch = [gshare(e_) for e_ in rec["bwb"]["etas"]]                  # S6: each scored batch at its own eta*_i
        shares = [v_[0] for v_ in per_batch]
        ndis_tot = sum(v_[1] for v_ in per_batch)
        guard_t = {t_: all(v_ >= t_ for v_ in shares) for t_ in (0.90, 0.95, 0.99)}
        shares09 = [gshare(e_)[0] for e_ in rec["b09"]["etas"]]                 # cam S1: readout only, never read by the branch
        guard_t09 = {t_: all(v_ >= t_ for v_ in shares09) for t_ in (0.90, 0.95, 0.99)}
        share_soap, _ = gshare(eta_soap)
        share_a1 = 0.0
        for n_ in names:
            share_a1 += float(Snu[n_][(st_["eta_star"]["bwb"] * lam[n_] * Ptil[n_]) > 1].sum()) / Stot
        S_null = sum(float(Snu[n_][lam[n_] * Ptil[n_] == 0].sum()) for n_ in names) / Stot       # W13: S-energy at a_q = 0
        wbar = lambda key_, lab_: sum((1.0 - S["gains"][n_][lab_][key_]) * float(Snu[n_].sum()) for n_ in names) / Stot
        wbar_b = sum(wb[n_] * float(Snu[n_].sum()) for n_ in names) / Stot
        srt = sorted(shares)
        st_.update(rho_T=rho_T, guard_shares=shares, guard_min=srt[0], guard_median=srt[len(srt) // 2], guard_t=guard_t,
                   guard_disagree=ndis_tot, guard_t09_readout=guard_t09, guard_share_etaSOAP=share_soap, share_eta_lam_p_gt1=share_a1, S_null_share=S_null,
                   wbar_b=wbar_b, wbar_b_half=wbar("g_half", "b"), wbar_b_two=wbar("g_two", "b"), eta_soap=eta_soap,
                   gains={n_: S["gains"][n_] for n_ in names})
        res["states"][k] = st_
        print("ONESTEP k=%d dec: s %.5g a09 %.5g awa %.5g b09 %.5g bwb %.5g ; eta* bwb %.4g ; %s ; no finite edge in the "
              "rho^_24 estimate (uncapped, labelled) %s" % (
                  k, st_["dec"]["s"], st_["dec"]["a09"], st_["dec"]["awa"], st_["dec"]["b09"], st_["dec"]["bwb"],
                  st_["eta_star"]["bwb"], json.dumps(st_["capset"]), json.dumps(st_["noedge"])), flush=True)
        for key_ in ("w", "09"):
            t3 = tests[key_]
            print("ZTEST k=%d at %s: dec_a mean %.4g SE %.2g (resolved: %s) ; Z^A mean %.4g SE %.2g (> 0 by 2 SE: %s) ; "
                  "Z^B mean %.4g SE %.2g (< 0 by 2 SE: %s) ; crossed SE^2 = Var_i/%d + Var_s/%d, conservative by sigma_e^2/(I S); "
                  "corrected SE (minus MS_e/(I S), readout) Z^A %.2g Z^B %.2g dec_a %.2g ; %s" % (
                      k, "(w_a, w_b)" if key_ == "w" else "w = 0.9", t3["D"]["mean"], t3["D"]["se"], t3["D"]["mean"] - 2 * t3["D"]["se"] > 0,
                      t3["A"]["mean"], t3["A"]["se"], t3["A"]["mean"] - 2 * t3["A"]["se"] > 0,
                      t3["B"]["mean"], t3["B"]["se"], t3["B"]["mean"] + 2 * t3["B"]["se"] < 0, NB1, NF,
                      t3["A"]["se_corr"], t3["B"]["se_corr"], t3["D"]["se_corr"],
                      ("decreases include cap-set steps (CHARTER L395): " + st_["capset"]["awa" if key_ == "w" else "a09"] + ", "
                       + st_["capset"]["bwb" if key_ == "w" else "b09"]) if st_["capset_in_test"][key_]
                      else "no cap-set step in this test"), flush=True)
        print("RATIO k=%d gain/dec_a (readout only): at (w_a, w_b) %.2f%% (SE %.2g%% [truncation: first order; not read]) ; at 0.9 "
              "%.2f%% (SE %.2g%% [truncation: first order; not read])" % (
                  k, 100 * st_["rel_w"], 100 * se_w / abs(da_w), 100 * st_["rel_09"], 100 * se_9 / abs(da_9)), flush=True)
        print("GUARD k=%d (T0 item 2 per scored batch at its eta*_i, arm b, w_b; the guard at arm (b)'s eta*_i (w_b) for both "
              "reads, not the stability of the b09 step): share min %.4f median %.4f over %d batches ; "
              "holds at 90/95/99%%: %s/%s/%s ; at eta_SOAP %.4f ; S-energy at a_q = 0 %.4f (outside the share) ; "
              "radius<1 vs 0<a_q<2 disagreements %d" % (
                  k, st_["guard_min"], st_["guard_median"], len(shares), guard_t[0.90], guard_t[0.95], guard_t[0.99], share_soap,
                  S_null, ndis_tot), flush=True)
        print("RHO_T k=%d (T0 item 1, full 2Px2P by power iteration, %d its; G = batch GN on G~ set 62000 (32 sequences) "
              "[stand-in for the full GN at theta_k]; readout only, never read; >= 1 whenever G is singular, "
              "T0 item 3): %s ; share eta lam~ p~ > 1 at mean eta*: %.4f ; wbar_b %.3f (T*/2 %.3f, 2T* %.3f)" % (
                  k, NIT, json.dumps({kk_: round(v_, 5) for kk_, v_ in rho_T.items()}), share_a1, wbar_b, st_["wbar_b_half"],
                  st_["wbar_b_two"]), flush=True)
        ga_ = sorted(S["gains"][n_]["a"]["g"] for n_ in names)
        gb_ = sorted(S["gains"][n_]["b"]["g"] for n_ in names)
        dg_ = sorted(abs(S["gains"][n_]["a"]["g"] - S["gains"][n_]["b"]["g"]) for n_ in names)
        Ta_ = sorted(S["gains"][n_]["a"]["T"] for n_ in names)
        print("PRED k=%d g_a median %.3f [%.3f, %.3f] (tm4 at theta_500: 0.05-0.2) ; g_b median %.3f ; |g_a - g_b| median %.3f "
              "max %.3f (tm4: < 0.05, 70%%) ; T*_a median %d (tm4: 30-150) ; guard >= 95%% on all batches: %s (tm4: both states "
              "45%%) ; S-energy share eta lam~ p~ > 1: %.4f (proposer: 2-15%% at theta_150, 5-25%% at theta_500)" % (
                  k, ga_[len(ga_) // 2], ga_[0], ga_[-1], gb_[len(gb_) // 2], dg_[len(dg_) // 2], dg_[-1], Ta_[len(Ta_) // 2],
                  guard_t[0.95], share_a1), flush=True)
    # ---- the branch (CE), printed by code
    sts = [res["states"][k_] for k_ in sorted(res["states"])]

    def branch(key_, t_):
        """the contract's rule: dec_a resolved at both states, else (C); (A) Z^A - 2 SE > 0 at both AND the guard holds at t_
        on every batch at both; (B) Z^B + 2 SE < 0 at both; (C) otherwise"""
        T_ = [s__["tests"][key_] for s__ in sts]
        if len(sts) < 2 or not all(t3["D"]["mean"] - 2 * t3["D"]["se"] > 0 for t3 in T_):
            return "C"
        if all(t3["A"]["mean"] - 2 * t3["A"]["se"] > 0 for t3 in T_) and all(s__["guard_t"][t_] for s__ in sts):
            return "A"
        if all(t3["B"]["mean"] + 2 * t3["B"]["se"] < 0 for t3 in T_):
            return "B"
        return "C"

    def final(key_):
        b3 = {t_: branch(key_, t_) for t_ in (0.90, 0.95, 0.99)}
        return ("C" if len(set(b3.values())) > 1 else b3[0.95]), b3
    br_w, b3_w = final("w")
    br_9, b3_9 = final("09")
    pred = [s__["gain_09"] * s__["wbar_b"] / 0.9 for s__ in sts]              # tm5 C-T1: order-1 rescale on GAINS (contract L21)
    resc_ok = all((abs(pp) > 0 and 0.5 <= (s__["gain_w"] / pp) <= 2.0) for pp, s__ in zip(pred, sts))
    cls = lambda r_: "A-side" if r_ >= 0.05 else ("B-side" if r_ <= 0.01 else "between")
    if resc_ok:                                                               # read from the rescale (no extra arms, rev 4.4)
        c_half = [cls(s__["rel_09"] * s__["wbar_b_half"] / 0.9) for s__ in sts]
        c_two = [cls(s__["rel_09"] * s__["wbar_b_two"] / 0.9) for s__ in sts]
        dep_T = "depends on T" if c_half != c_two else "same at T*/2 and 2T*"
        dep_T += (" (order-1 rescale readout: T*/2 %s, 2T* %s) [truncation: order-1 rescale; dec_a at 0.9 as denominator]"
                  % (c_half, c_two))
    else:
        dep_T = "'depends on T' not resolved (rescale check fails; no extra arms, rev 4.4)"
    capn = "decreases include cap-set steps (CHARTER L395)" if any(any(s__["capset_in_test"].values()) for s__ in sts) \
        else "no cap-set step"
    g09 = "; guard at b09's eta*_i (readout, never read) at 90/95/99%%: %s" % ["/".join(str(s__["guard_t09_readout"][t_])
          for t_ in (0.90, 0.95, 0.99)) for s__ in sts]
    if any(s__["guard_t09_readout"] != s__["guard_t"] for s__ in sts):
        g09 += " ; depends on the gain: guard-dependent (contract states the guard at (b, w_b) only)"
    print("BRANCH CE at (w_a, w_b): %s (90/95/99%%: %s) ; at w = 0.9: %s (90/95/99%%: %s) ; %s ; %s ; rescale check on gains "
          "(gain_09*wbar_b/0.9 vs gain_w, factor 2): %s ; %s %s ; prediction (tm4): (C) 65%%, (B) 27%%, (A) 8%%" % (
              br_w, "/".join(b3_w[t_] for t_ in (0.90, 0.95, 0.99)), br_9, "/".join(b3_9[t_] for t_ in (0.90, 0.95, 0.99)),
              "depends on the gain" if br_w != br_9 else "same branch", dep_T, "ok" if resc_ok else "FAILS", capn, g09), flush=True)
    res.update(branch_w=br_w, branch_09=br_9, branch_thresholds_w=b3_w, branch_thresholds_09=b3_9, rescale_ok=resc_ok,
               depends_on_T=dep_T)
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
    else:
        sys.exit(__doc__)
