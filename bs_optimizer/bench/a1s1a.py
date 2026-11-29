#!/usr/bin/env python
"""a1s1a.py -- A1 stage 1a (contract active/inbox/2026-11-28_2200_worker_A1-stage1a-contract-v5.md; consolidated audit
active/audits/v5_consolidated.md with its 10-item code checklist, cited below as [C1]..[C10]).  MEASURE-ONLY.

State: published SOAP at the tuned rate after YSTATE bench steps (theta_150); d_SOAP = theta_151 - theta_150 (bench call 151).
Data: D = YN fresh sequences (generator 31001), F = YNF fresh sequences (generator 31002); F only for reporting.
Measured (float64 series and solves):
  1. rho_hat of d_SOAP on D and on F at K_rt = YKRT (24) and YKRT2 (32)  [truncation: finite-K_rt root test, K_rt a parameter]
  2. the 4 starts 0, d_SOAP, lbmin (stepgap.ceiling on D, torch seed 31003), pcg2 (2-iteration preconditioned Gauss-Newton on D,
     line search on D capped at 0.999 / linearised rate on D): L_D, L_F, decrease on F, rho_hat_D at both orders
  3. L-BFGS on L_D from each start, blocks of min(25, YITERS) iterations, at most YITERS in total; check after each block
     (rho_hat_D at 24, gradient ratio); exit rule, step-back and names as in contract v5 Scope 3-4.
No point is labelled d* (edge not searched).  Every number: 1 seed (5), 1 state, preliminary.
Smoke mode (YN <= 128): forces the stop/step-back path at the first check [C8], times the envelope gradient once (timing only),
and times one 256-sequence chunk for the projection [C9].  Smoke outputs go to no inbox.
Env (required): YLR YK YOUT; also YLOSS YSEED YSTATE YN YNF YKRT YKRT2 YITERS YCEIL.
"""
import copy
import hashlib
import json
import math
import os
import sys
import time

import numpy as np
import torch

HERE = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, HERE)
for _v in ("YLR", "YK", "YOUT"):
    if _v not in os.environ:
        sys.exit("a1s1a.py: %s must be set (fail-safe: no fallback to stepgap.py's default rate)" % _v)
import yardstick_seq as ys  # noqa: E402
import series  # noqa: E402
import stepgap as sg  # noqa: E402
import rootR  # noqa: E402
from diag import soap_rot  # noqa: E402

SOAP_DIR = os.path.realpath(os.path.join(os.environ["SCRATCH"], "swin_long24/code/optimizer/bench/third_party/soap"))
sys.path.insert(0, SOAP_DIR)
from soap import SOAP  # noqa: E402

E, DEV, B, T = ys.E, ys.DEV, ys.B, ys.T
F64 = torch.float64
LR, K = float(os.environ["YLR"]), int(os.environ["YK"])
STATE = int(E("YSTATE", "150"))
N, NF = int(E("YN", "1024")), int(E("YNF", "2048"))
K24, K32 = int(E("YKRT", "24")), int(E("YKRT2", "32"))
ITERS, CEIL = int(E("YITERS", "300")), int(E("YCEIL", "1500"))
OUT = os.environ["YOUT"]
SMOKE = N <= 128
BLK = 1 if SMOKE else min(25, ITERS)       # smoke: blocks of 1 iteration, so the step-back reload branch runs (m3, [C8])
NBLK = max(1, math.ceil(ITERS / BLK))
MAX_EVAL = 25 * BLK                       # 625 at BLK = 25 (contract); a block cut by it is logged as "evaluation cap hit" (m6)
FORCE_EXIT = 2 if SMOKE else None         # smoke test hook: exit forced at check 2 (logged; off in the pilot)
MEANING = ("YITERS = total L-BFGS iteration cap per run; block = %d iterations (min(25, YITERS); 1 in smoke); "
           "YCEIL = ceiling iterations per Adam rate; smoke (YN <= 128) forces exit at check %s" % (BLK, FORCE_EXIT))
TOL_GRAD, TOL_STAB, TOL_NK = 1e-4, 0.05, 1e-12   # owner-approved 1e-4 and 5%; [C2] full-array vs saved norms
SEED_D, SEED_F, SEED_CEIL, SEED_SV, SEED_PERM, SEED_TIME = 31001, 31002, 31003, 31337, 31004, 31009
T0 = time.time()
os.makedirs(os.path.join(OUT, "tensors"), exist_ok=True)
os.makedirs(os.path.join(OUT, "coeffs"), exist_ok=True)
RES = {"labels": "1 seed (5), 1 state, preliminary", "smoke": SMOKE, "settings": {}, "records": [], "starts": {}, "runs": {},
       "timing": {}, "flags": []}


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
    for m in list(sys.modules.values()):
        f = getattr(m, "__file__", None)
        if not f or not os.path.isabs(f) or not os.path.isfile(f):   # skip relative or missing __file__ (e.g. torch "_ops.py")
            continue
        rp = os.path.realpath(f)                                      # real paths: /global/homes is a symlink to /global/u2
        if rp.startswith(HERE + os.sep) or rp.startswith(SOAP_DIR + os.sep):
            out[rp] = md5(rp)
    return out


def d64(p):
    return {k: v.detach().to(F64) for k, v in p.items()}


def add(a, b, s=1.0):
    return {k: a[k] + s * b[k] for k in a}


def norm(a):
    return math.sqrt(sum(float((v.double() ** 2).sum()) for v in a.values()))


def save_t(name, t):
    path = os.path.join(OUT, "tensors", name + ".pt")
    torch.save({k: v.detach().cpu() for k, v in t.items()}, path)
    return path


# ---------------------------------------------------------------- the root test along u (eta = 1 is the step)
TAGS = ["%s%d" % (n_, b_) for b_ in range(ys.NB) for n_ in ("LNa", "smx", "LNm", "tanh")] + ["LNf"]


def series_norms(th, u, x, k, keep_full=False):
    """per-order 2-norms (orders 0..k) of the output coefficients over the set x, chunks of 256; float64"""
    sq = torch.zeros(k + 1, dtype=F64, device=DEV)
    per, full = None, [] if keep_full else None
    with torch.no_grad():
        for i in range(0, x.shape[0], 256):
            zs, _ = series.taylor(th, u, x[i:i + 256], k)
            sq += torch.stack([z.to(F64).pow(2).sum() for z in zs])
            rr = series.LAST["rates"]
            per = rr if per is None else [max(a_, b_) for a_, b_ in zip(per, rr)]
            if keep_full:
                full.append(torch.stack([z.to(F64) for z in zs]).cpu())
    return sq.sqrt(), per, (torch.cat(full, 1) if keep_full else None)


def root_test(name, th, u, x, k, setname, keep_full=False):
    """rho_hat at order k and, from the prefix, at K24 [C1]; saves the norm vector (length k+1) and the rho_hat values"""
    t = time.time()
    nk, per, full = series_norms(th, u, x, k, keep_full)
    dt = time.time() - t
    r = {"rho%d" % k: rootR.radius_from_norms(nk)}
    if k != K24:
        r["rho%d" % K24] = rootR.radius_from_norms(nk[:K24 + 1])
    f = os.path.join(OUT, "coeffs", "%s_%s_K%d_norms.npy" % (name, setname, k))
    np.save(f, nk.cpu().numpy())
    top = sorted(zip(per, TAGS), reverse=True)[:3] if per else []
    rec = {"point": name, "set": setname, "order": k, "len": k + 1, "norms_file": os.path.basename(f), "rho": dict(r),
           "linearised_top_sources (estimate)": [[t_, v_] for v_, t_ in top], "seconds": dt}
    if keep_full:
        ff = os.path.join(OUT, "coeffs", "%s_%s_K%d_full.npy" % (name, setname, k))
        np.save(ff, full.numpy())
        rec["full_file"] = os.path.basename(ff)
        del full
    RES["records"].append(rec)
    log("root test %-14s on %s order %d: %s  sources(est.) %s  [%.1fs]" % (
        name, setname, k, " ".join("%s=%.6g" % kv for kv in r.items()), rec["linearised_top_sources (estimate)"], dt))
    return r


def add32(r, r32):
    """add the order-K32 value to a check's rho dict without overwriting the order-K24 value the decision used (m15)"""
    r.update({k_: v_ for k_, v_ in r32.items() if k_ not in r})
    r["rho%d_prefix_of_%d" % (K24, K32)] = r32["rho%d" % K24]
    return r


def stable(r):
    a, b = r.get("rho%d" % K24), r.get("rho%d" % K32)
    if a is None or b is None or (math.isinf(a) and math.isinf(b)):
        return True
    return abs(b / a - 1) <= TOL_STAB


def feasible(r):
    return r.get("rho%d" % K24, 0) > 1 and r.get("rho%d" % K32, 0) > 1


# ---------------------------------------------------------------- losses on a set (float64)
def loss_on(p, x, y):
    return sg.loss_on(p, x, y)


def grad_norm(p, x, y):
    return norm(sg.big_grad(p, x, y))


def main():
    RES["settings"] = {"YLR": LR, "YK": K, "YSTATE": STATE, "YN": N, "YNF": NF, "YKRT": K24, "YKRT2": K32, "YITERS": ITERS,
                       "YCEIL": CEIL, "block": BLK, "blocks": NBLK, "max_eval": MAX_EVAL, "loss": ys.LOSS, "seed": ys.SEED,
                       "seeds": {"D": SEED_D, "F": SEED_F, "ceiling_torch_manual_seed": SEED_CEIL,
                                 "pcg2_sampled_vector": SEED_SV, "pcg2_randperm": SEED_PERM, "smoke_timing_chunk": SEED_TIME},
                       "ceiling": {"adam_rates": [1e-3, 3e-3, 1e-2], "iters_per_rate": CEIL, "minibatch": 256,
                                   "edge_check": "linearised rate on D[:256] every 10 iterations, projected to 0.999",
                                   "final": "rescale to 0.999 of the linearised edge on all of D; rate chosen by lowest L_D on all of D"},
                       "tolerances": {"grad": TOL_GRAD, "stability": TOL_STAB, "norms_full_vs_saved": TOL_NK},
                       "default_dtype": str(torch.get_default_dtype()), "torch": torch.__version__,
                       "meaning": MEANING, "smoke_mode": SMOKE}
    log("A1s1a  loss=%s seed=%d lr=%g K=%d state=%d N=%d NF=%d K_rt=%d/%d iters=%d (block %d x %d, max_eval %d) ceil=%d smoke=%s dtype=%s"
        % (ys.LOSS, ys.SEED, LR, K, STATE, N, NF, K24, K32, ITERS, BLK, NBLK, MAX_EVAL, CEIL, SMOKE, torch.get_default_dtype()))
    log("meaning: " + MEANING)
    RES["imports_start"] = imported_md5s()
    for f_, h_ in sorted(RES["imports_start"].items()):
        log("import md5 %s  %s" % (h_, f_))

    # ------------------------------------------------ the state: published SOAP, tuned rate, same loop as bso.run_soap
    pool = sg.bso.make_pool(K)
    p = {k: v.clone().requires_grad_(True) for k, v in ys.init(ys.SEED).items()}
    names = list(p.keys())
    opt = SOAP(list(p.values()), lr=LR, betas=(0.9, 0.95), weight_decay=0.0, precondition_frequency=10)
    for k in range(1, STATE + 2):
        x, y = pool[0][(k - 1) * B:k * B], pool[1][(k - 1) * B:k * B]
        for g in opt.param_groups:
            g["lr"] = LR * (1 - (k - 1) / K)
        if k == STATE + 1:
            th = {kk: v.detach().clone() for kk, v in p.items()}
            Qs = {kk: copy.deepcopy(opt.state[v]["Q"]) for kk, v in p.items()}   # the basis call STATE+1 uses
            st_before = opt.state[p[names[0]]]["step"]
        opt.zero_grad()
        ys.loss_fn(ys.fwd(p, x), y).backward()
        opt.step()
    st_after = opt.state[p[names[0]]]["step"]
    dS = {kk: p[kk].detach() - th[kk] for kk in names}
    held = ys.held(th)
    log("state theta_%d: SOAP internal step before call %d = %s, after = %s; held-out loss %.6f (%.4f x floor)"
        % (STATE, STATE + 1, st_before, st_after, held, held / ys.FLOOR))
    RES["state"] = {"soap_step_before": int(st_before), "soap_step_after": int(st_after), "held_loss_theta": held,
                    "held_over_floor": held / ys.FLOOR, "param_dtype": str(th[names[0]].dtype)}
    f1c = os.path.join(os.environ["SCRATCH"], "hn_logs/bso_A1_sweep0b/%s_s%d.json" % (ys.LOSS, ys.SEED))
    try:   # cross-check: F1c's log of the same run (held loss after call STATE, rate LR)
        for arm in json.load(open(f1c))["res"]:          # res[i] = {"arm": {"opt", "lr0"}, "hl": [[k, flops, held], ...]}
            if abs(float(arm["arm"]["lr0"]) - LR) < 1e-12:
                ref = [h_ for k_, _, h_ in arm["hl"] if k_ == STATE]
                if ref:
                    RES["state"]["F1c_held_at_state"] = ref[0]
                    log("F1c cross-check: held at k=%d in %s = %.6f; here %.6f; rel diff %.2e" % (STATE, f1c, ref[0], held, abs(held / ref[0] - 1)))
                    if held != ref[0]:   # m12
                        RES["flags"].append("state differs from F1c at k=%d: %.9g vs %.9g" % (STATE, held, ref[0]))
    except Exception as e_:
        log("F1c cross-check not done (%s: %s)" % (type(e_).__name__, e_))
        RES["state"]["F1c_cross_check"] = "not done: %s" % e_
    save_t("theta_%d" % STATE, d64(th))     # float64 (exact cast of the float32 state; m11)
    save_t("d_soap", d64(dS))

    # ------------------------------------------------ data
    gD, gF = torch.Generator(device=DEV).manual_seed(SEED_D), torch.Generator(device=DEV).manual_seed(SEED_F)
    xD, yD = ys.draw(N, gD)
    xF, yF = ys.draw(NF, gF)
    seq = lambda x_, y_: set(map(tuple, torch.cat([x_, y_[:, -1:]], 1).cpu().tolist()))
    overlap = len(seq(xD, yD) & seq(xF, yF))
    RES["overlap_D_F"] = overlap
    log("D: %d sequences (seed %d); F: %d (seed %d); sequences shared by D and F: %d" % (N, SEED_D, NF, SEED_F, overlap))
    th64, dS64 = d64(th), d64(dS)
    zero = {k: torch.zeros_like(v) for k, v in th64.items()}
    LD0, LF0 = loss_on(th64, xD, yD), loss_on(th64, xF, yF)
    g0 = grad_norm(th64, xD, yD)
    RES["theta"] = {"L_D": LD0, "L_F": LF0, "grad_norm_D": g0}
    log("theta: L_D %.6f  L_F %.6f  |grad L_D| %.4e" % (LD0, LF0, g0))

    # ------------------------------------------------ 1. SOAP's own step against R (full array kept on D at order 32: validates line 1)
    r_soap_D = root_test("d_soap", th64, dS64, xD, K32, "D", keep_full=True)
    r_soap_F = root_test("d_soap", th64, dS64, xF, K32, "F")
    RES["soap_step"] = {"D": r_soap_D, "F": r_soap_F,
                        "inv_rho_D": {k_: (1 / v_ if v_ else float("inf")) for k_, v_ in r_soap_D.items()},
                        "inv_rho_F": {k_: (1 / v_ if v_ else float("inf")) for k_, v_ in r_soap_F.items()}}
    for setn, r_ in (("D", r_soap_D), ("F", r_soap_F)):
        if not stable(r_):
            RES["flags"].append("(e) d_soap on %s: 24/32 gap over 5%%: %s" % (setn, r_))
    if r_soap_D["rho%d" % K24] < 1 or r_soap_D["rho%d" % K32] < 1:
        RES["flags"].append("(c) d_soap outside R on D by the root-test estimate at K_rt=%d/%d" % (K24, K32))

    # ------------------------------------------------ 2. the 4 starts
    starts = {"zero": zero, "d_soap": dS64}
    t = time.time()
    torch.manual_seed(SEED_CEIL)   # [K2] ceiling draws its minibatches from the global RNG
    lb = sg.ceiling(th, xD, yD, iters=CEIL)
    RES["timing"]["ceiling_s"] = time.time() - t
    starts["lbmin"] = d64(lb)
    log("lbmin (ceiling, %d iterations x 3 rates) done [%.1fs]" % (CEIL, RES["timing"]["ceiling_s"]))
    t = time.time()
    gDv = sg.big_grad(th, xD, yD)
    gsv, gperm = torch.Generator(device=DEV).manual_seed(SEED_SV), torch.Generator(device=DEV).manual_seed(SEED_PERM)
    samples = []
    for _ in range(8):
        q = {kk: v.detach().requires_grad_(True) for kk, v in th.items()}
        idx = torch.randperm(xD.shape[0], generator=gperm, device=DEV)[:256]
        z = ys.fwd(q, xD[idx])
        sv = sg.bso.sampled_vector(z.detach(), gsv)
        samples.append((dict(zip(names, torch.autograd.grad((z * sv).sum() / (idx.numel() * T), list(q.values())))), idx.numel() * T))
    Minv_parts = {}
    for kk in names:
        Q = Qs[kk]
        R = lambda X: soap_rot(X, Q)
        lam = sum(N_ * R(s_[kk]) ** 2 for s_, N_ in samples) / len(samples)
        tol = max(th[kk].shape) * torch.finfo(lam.dtype).eps * float(lam.max())
        Minv_parts[kk] = (Q, torch.where(lam > tol, 1 / lam.clamp_min(1e-30), torch.zeros_like(lam)))
    Minv = lambda r_: {kk: sg.soap_back(Minv_parts[kk][1] * soap_rot(r_[kk], Minv_parts[kk][0]), Minv_parts[kk][0]) for kk in r_}
    cgo = sg.cg(th, xD, gDv, iters=2, Minv=Minv, snaps=(2,))
    u2, res2 = cgo[max(cgo)]                      # iteration 2 unless CG stopped early (logged)
    RES["pcg2_cg_iterations"] = max(cgo)
    rl = sg.rate(th, u2, xD)
    smax = 0.999 / rl if rl > 0 else 1e3
    s2, v2, h2 = sg.line(th, u2, xD, yD, smax)
    starts["pcg2"] = d64({kk: s2 * u2[kk] for kk in names})
    RES["timing"]["pcg2_s"] = time.time() - t
    RES["pcg2_line"] = {"basis": "SOAP Q used by call %d (before its refresh)" % (STATE + 1), "cg_rel_residual": res2, "linearised_rate_D": rl, "smax": smax, "s": s2, "L_D_at_s (float32)": v2, "grid_end_hit": h2}
    log("pcg2: residual %.3g, linearised rate on D %.4g, line search on D: s=%.4g (smax %.4g) %s [%.1fs]" % (res2, rl, s2, smax, h2, RES["timing"]["pcg2_s"]))

    base_F = None
    for name, d in starts.items():
        save_t("start_" + name, d)
        LD, LF = loss_on(add(th64, d), xD, yD), loss_on(add(th64, d), xF, yF)
        if name == "d_soap":
            r = r_soap_D
        else:
            r = root_test("start_" + name, th64, d, xD, K32, "D")
        if name == "d_soap":
            base_F = LF0 - LF
        RES["starts"][name] = {"L_D": LD, "L_F": LF, "decrease_F": LF0 - LF, "rho_D": r, "feasible": feasible(r), "stable": stable(r)}
        if not stable(r):
            RES["flags"].append("(e) start %s: 24/32 gap over 5%%: %s" % (name, r))
    for name in starts:
        RES["starts"][name]["decrease_F_over_soap"] = RES["starts"][name]["decrease_F"] / base_F if base_F else float("nan")
        log("start %-7s L_D %.6f  L_F %.6f  decrease on F %.4e (x%.3g SOAP)  rho_D %s  feasible %s" % (
            name, RES["starts"][name]["L_D"], RES["starts"][name]["L_F"], RES["starts"][name]["decrease_F"],
            RES["starts"][name]["decrease_F_over_soap"], RES["starts"][name]["rho_D"], RES["starts"][name]["feasible"]))
    RES["lbmin_fact"] = {
        "name": "the decrease on F at ceiling's step on D, capped at 0.999 of the linearised edge on D (no line optimum, no line "
                "search on F) ÷ SOAP's own decrease on F; rate %g; ceiling seed %d" % (LR, SEED_CEIL),
        "label": "not the F8 quantity (F8: line optimum on fresh data, stepgap's own draws, rate 0.02); a stand-in, not an "
                 "R-bounded optimum; A6 may reuse it only if A6 adopts this definition; 1 seed (5), 1 state, preliminary",
        "value": RES["starts"]["lbmin"]["decrease_F_over_soap"], "decrease_F_nats": RES["starts"]["lbmin"]["decrease_F"]}   # [C10]

    # ------------------------------------------------ smoke-only timings for the projection [C9]
    if SMOKE:
        gT = torch.Generator(device=DEV).manual_seed(SEED_TIME)
        xT, yT = ys.draw(256, gT)
        for k_ in (K24, K32):
            t = time.time(); series_norms(th64, dS64, xT, k_); RES["timing"]["chunk256_order%d_s" % k_] = time.time() - t
        t = time.time(); sg.big_grad(th64, xT, yT); RES["timing"]["chunk256_grad_s"] = time.time() - t
        t = time.time(); sg.rate(th, dS, xT); RES["timing"]["chunk256_linrate_s"] = time.time() - t     # m4: ceiling's edge checks
        t = time.time(); sg.loss_on(th, xT, yT); RES["timing"]["chunk256_loss32_s"] = time.time() - t
        # envelope gradient, timing only (no 1a number depends on it): d rho_hat / d u on the smoke D, at both orders (m5)
        if DEV == "cuda":
            RES["peak_gpu_GB_before_envelope"] = torch.cuda.max_memory_allocated() / 1e9   # m4
        for k_ in (K24, K32):
            if DEV == "cuda":
                torch.cuda.reset_peak_memory_stats()
            t = time.time()
            u = {kk: v.clone().requires_grad_(True) for kk, v in dS64.items()}
            zs, _ = series.taylor(th64, u, xD, k_)
            nk = torch.stack([z.to(F64).pow(2).sum() for z in zs]).sqrt()
            ks = torch.arange(k_ // 2, k_ + 1, dtype=F64, device=DEV)
            env = torch.stack([nk[max(0, k - 7):k + 1].max() for k in range(k_ // 2, k_ + 1)])
            yv = torch.log(env + 1e-300); kc = ks - ks.mean()
            rho_g = torch.exp(-(kc * (yv - yv.mean())).sum() / (kc * kc).sum())
            rho_g.backward()
            RES["timing"]["envelope_grad_order%d_N%d_s" % (k_, N)] = time.time() - t
            if DEV == "cuda":
                RES["timing"]["envelope_grad_order%d_peak_GB" % k_] = torch.cuda.max_memory_allocated() / 1e9
            del u, zs, nk, env, rho_g
        log("smoke timings: %s" % {k_: round(v_, 3) for k_, v_ in RES["timing"].items()})

    # ------------------------------------------------ 3. interior solves
    for name, d in starts.items():
        RES["runs"][name] = run_lbfgs(name, th64, d, xD, yD, xF, yF, g0, RES["starts"][name])

    # ------------------------------------------------ names (contract v5 Scope 4)
    pts = []   # all certified feasible points: (L_D, where, passed the interior check)
    for name in starts:
        s_ = RES["starts"][name]
        if s_["feasible"]:
            pts.append((s_["L_D"], "start " + name, False))
        run = RES["runs"][name]
        if run.get("inner") is not None:
            pts.append((run["inner"]["L_D"], "run %s check %d" % (name, run["inner"]["check"]), bool(run.get("candidate"))))
    pts.sort(key=lambda t_: t_[0])
    names_out = {}
    if pts:
        low = pts[0]
        names_out["lowest"] = {"L_D": low[0], "where": low[1],
                               "name": "lowest interior stationary point found (candidate for d*; edge not searched)" if low[2]
                               else "lowest found (stand-in)"}
        for L_, where_, cand_ in pts[1:]:
            if cand_:
                names_out["stationary " + where_] = {"L_D": L_, "name": "a stationary point (not the lowest found)"}
    else:
        names_out["lowest"] = "no certified feasible point found"
    RES["names"] = names_out
    RES["flags"].append("(a) interior candidate is the lowest found (edge not searched)" if pts and pts[0][2]
                        else "(b) no interior candidate is the lowest found")                              # m14
    spread = [RES["runs"][n]["inner"]["L_D"] for n in starts if RES["runs"][n].get("inner")]
    RES["spread_lowest_feasible_L_D"] = (max(spread) - min(spread)) if spread else None   # (d): reported without a threshold
    RES["runoff_head_hb"] = {}   # (d) run-off diagnostic (B2): size of the change in head / hb at each run's inner and final point
    for n_ in starts:
        run = RES["runs"][n_]
        for tag, pt in (("inner", run.get("inner")), ("final", run["checks"][-1])):
            if pt:
                dd = torch.load(os.path.join(OUT, "tensors", pt["file"] + ".pt"))
                RES["runoff_head_hb"]["%s %s (check %d)" % (n_, tag, pt["check"])] = {
                    "head": float(dd["head"].norm()), "hb": float(dd["hb"].norm()), "all": norm(dd)}
    log("run-off (|change| in head, hb, all): %s" % RES["runoff_head_hb"])
    RES["no_d_star"] = "no point is labelled d* in stage 1a: the edge of R is not searched"
    log("names: %s" % names_out)

    # ------------------------------------------------ projection for the pilot (smoke) [C9]
    if SMOKE:
        tm = RES["timing"]
        cD, cF = math.ceil(1024 / 256), math.ceil(2048 / 256)
        t24, t32, tg = tm["chunk256_order%d_s" % K24], tm["chunk256_order%d_s" % K32], tm["chunk256_grad_s"]
        e24, e32, eg = cD * t24, cD * t32, cD * tg                    # per evaluation on the pilot's D (4 chunks)
        # ceiling: Adam steps on 256-sequence minibatches cost the same in smoke and pilot; its edge checks (on D[:256]) and its
        # final rate and loss (on all of D) are added at the pilot's size on top (conservative; m4)
        tceil = (tm["ceiling_s"] / max(CEIL, 1) * 1500 + 3 * (1500 / 10) * tm["chunk256_linrate_s"]
                 + 3 * cD * (tm["chunk256_linrate_s"] + tm["chunk256_loss32_s"]))
        fixed = 4 * e32 + cF * t32 + tceil + tm["pcg2_s"] * 1024 / max(N, 1) + 20 * cD * t24 / 24   # starts, F, lbmin, pcg2, losses
        worst = fixed + 4 * (12 * (e24 + eg) + 12 * e32 + e32 + 300 * 1.5 * eg)
        expct = fixed + 2 * (3 * (e24 + eg) + 2 * e32 + 75 * 1.5 * eg) + 2 * (1 * (e24 + eg) + 2 * e32 + 25 * 1.5 * eg)
        RES["projection_h"] = {"worst": worst / 3600, "expected": expct / 3600,
                               "basis": "256-sequence chunk timings x chunks; worst: 12 checks, 12 step-backs, 300 iterations per run; "
                                        "expected: blocks 1-3 for zero and d_soap, block 1 for lbmin and pcg2 (theory P3)"}
        log("PROJECTION pilot: worst %.2f h, expected %.2f h -> GATE (worst <= 3 h): %s" % (
            worst / 3600, expct / 3600, "OK" if worst <= 3 * 3600 else "EXCEEDS: pilot must not start; to the owner"))

    if DEV == "cuda":
        RES["peak_gpu_GB"] = torch.cuda.max_memory_allocated() / 1e9
    RES["imports_end"] = imported_md5s()
    for f_, h_ in sorted(RES["imports_end"].items()):
        log("import md5 %s  %s" % (h_, f_))        # m8: the wrapper's subset check sees the end list too
    changed = RES["imports_end"] != RES["imports_start"]
    if changed:
        RES["flags"].append("IMPORTS CHANGED during the run")
    RES["manifest"] = {os.path.join(sub, f_): md5(os.path.join(OUT, sub, f_))
                       for sub in ("tensors", "coeffs") for f_ in sorted(os.listdir(os.path.join(OUT, sub)))}
    RES["seconds"] = time.time() - T0
    json.dump(RES, open(os.path.join(OUT, "results.json"), "w"), indent=1, default=str)
    log("flags: %s" % (RES["flags"] or "none"))
    log("DONE %.0fs (results.json written; radii accepted only after validate_rootR.py passes)" % RES["seconds"])
    if changed:
        sys.exit(7)


def run_lbfgs(name, th64, d0, xD, yD, xF, yF, g0, start):
    """L-BFGS on L_D from theta + d0; exit rule and step-back of contract v5 Scope 3 with checklist [C4]-[C8]"""
    q = {k: (th64[k] + d0[k]).clone().requires_grad_(True) for k in th64}
    keys = list(q.keys())
    opt = torch.optim.LBFGS([q[k] for k in keys], lr=1, max_iter=BLK, max_eval=MAX_EVAL, history_size=20,
                            line_search_fn="strong_wolfe", tolerance_grad=0, tolerance_change=0)

    def closure():
        opt.zero_grad()
        tot = 0.0
        for i in range(0, xD.shape[0], 128):
            l_ = ys.loss_fn(ys.fwd(q, xD[i:i + 128]), yD[i:i + 128]) * (min(128, xD.shape[0] - i) / xD.shape[0])
            l_.backward()
            tot += float(l_)
        return torch.tensor(tot, dtype=F64)

    checks = [{"check": 0, "iters": 0, "L_D": start["L_D"], "rho": dict(start["rho_D"]), "file": "start_" + name}]
    out = {"block": BLK, "checks": checks, "end": None}
    if not start["rho_D"].get("rho%d" % K24, 0) > 1:     # [C6] a start outside R by order 24: no block is run
        out["end"] = "start not feasible at order %d" % K24
    prev_n, prev_ev, prev_L = 0, 0, start["L_D"]
    for j in range(1, NBLK + 1):
        if out["end"]:
            break
        t = time.time()
        opt.step(closure)
        st = opt.state[opt._params[0]]
        n_tot, ev = int(st.get("n_iter", 0)), int(st.get("func_evals", 0))
        n_blk, ev_blk = n_tot - prev_n, ev - prev_ev
        prev_n, prev_ev = n_tot, ev
        d = {k: q[k].detach() - th64[k] for k in keys}
        LD = loss_on(add(th64, d), xD, yD)
        gr = grad_norm(add(th64, d), xD, yD) / g0
        f_ = save_t("run_%s_chk%d" % (name, j), d)
        r = root_test("run_%s_chk%d" % (name, j), th64, d, xD, K24, "D")
        c = {"check": j, "iters": n_blk, "iters_total": n_tot, "evals": ev_blk, "evals_total": ev, "L_D": LD, "grad_ratio": gr,
             "rho": r, "file": os.path.basename(f_)[:-3], "seconds": time.time() - t}
        checks.append(c)
        log("run %-7s block %2d: %d iterations (%d total), %d evaluations (%d total), L_D %.6f, |grad|/|grad0| %.3e, rho24 %.5g" % (
            name, j, n_blk, n_tot, ev_blk, ev, LD, gr, r["rho%d" % K24]))
        forced = FORCE_EXIT is not None and j == FORCE_EXIT and r["rho%d" % K24] > 1
        if r["rho%d" % K24] <= 1 or forced:                  # exit (or forced in smoke [C8], logged)
            if forced:
                c["forced_exit_smoke"] = True
                log("run %s: SMOKE test hook: exit forced at check %d to exercise the stop/step-back path" % (name, j))
            add32(r, root_test("run_%s_chk%d" % (name, j), th64, d, xD, K32, "D"))
            out["end"] = ("forced exit at check %d (smoke hook)" % j) if forced else "left R at check %d (order %d)" % (j, K24)
            out["outer"] = dict(c, L_F=loss_on(add(th64, d), xF, yF))
            if not stable(r):
                RES["flags"].append("(e) run %s outer check %d: 24/32 gap over 5%%: %s" % (name, j, r))
            break
        if gr <= TOL_GRAD:                                   # [C7] order 32 before the interior label
            add32(r, root_test("run_%s_chk%d" % (name, j), th64, d, xD, K32, "D"))
            if not stable(r):
                RES["flags"].append("(e) run %s check %d: 24/32 gap over 5%%: %s" % (name, j, r))
            if r["rho%d" % K32] > 1:
                out["end"] = "interior check passed at check %d" % j
                out["candidate"] = dict(c, L_F=loss_on(add(th64, d), xF, yF))
                break
            out["end"] = "gradient test met but order %d <= 1 at check %d: treated as exit" % (K32, j)
            out["outer"] = dict(c, L_F=loss_on(add(th64, d), xF, yF))                       # B4
            break
        if n_blk < BLK and LD >= prev_L:                     # [C4] stalled block (or cut by the evaluation cap, m6)
            out["end"] = ("evaluation cap %d hit at check %d (%d iterations)" % (MAX_EVAL, j, n_blk) if ev_blk >= MAX_EVAL
                          else "stalled at check %d (%d iterations, no decrease)" % (j, n_blk))
            break
        prev_L = LD
    if out["end"] is None:
        out["end"] = "iteration cap %d reached" % ITERS
    # step-back [C5][C6]: last check feasible by order 24, certified at order 32; walk back to the start
    inner = None
    for c in reversed(checks):
        if "outer" in out and c["check"] == out["outer"]["check"]:
            continue
        if out.get("candidate") and c["check"] == out["candidate"]["check"]:
            inner = c
            break
        if not c["rho"].get("rho%d" % K24, 0) > 1:
            continue
        if "rho%d" % K32 not in c["rho"]:                   # reload from the saved step
            d = {k: v.to(DEV) for k, v in torch.load(os.path.join(OUT, "tensors", c["file"] + ".pt")).items()}
            add32(c["rho"], root_test(c["file"], th64, d, xD, K32, "D"))
            log("run %s: step-back: order %d evaluated at check %d from %s.pt" % (name, K32, c["check"], c["file"]))
        if not stable(c["rho"]):
            RES["flags"].append("(e) run %s check %d (step-back): 24/32 gap over 5%%: %s" % (name, c["check"], c["rho"]))
        if c["rho"]["rho%d" % K32] > 1:
            inner = c
            break
    if inner is not None:
        dd = {k: v.to(DEV) for k, v in torch.load(os.path.join(OUT, "tensors", inner["file"] + ".pt")).items()}
        out["inner"] = dict(inner, L_F=loss_on(add(th64, dd), xF, yF))
    else:
        out["inner"] = None
        out["no_feasible_point"] = "no feasible point in this run (start values at both orders: %s)" % checks[0]["rho"]
    log("run %-7s end: %s; bracket inner %s, outer %s" % (
        name, out["end"], None if inner is None else (inner["check"], inner["L_D"]),
        None if "outer" not in out else (out["outer"]["check"], out["outer"]["L_D"])))
    return out


if __name__ == "__main__":
    main()
