#!/usr/bin/env python
"""a1late_state.py -- a late SOAP-CE state for the stage-2 ladder (held/late_state/CONTRACT_DELTA.md).  MEASURE-ONLY.

State: published SOAP at the tuned rate after YSTATE bench steps; d_SOAP = theta_{YSTATE+1} - theta_YSTATE (bench call YSTATE+1).
The loop is a1s1a.py's state block verbatim (same pool, schedule lr = YLR (1 - (k-1)/YK), betas (0.9, 0.95), wd 0, pf 10),
cut after the state; a1s1a.py's ceiling / pcg2 / L-BFGS starts are NOT run (the ladder at YNOREF=1 uses only theta and d_SOAP).
Saved (float64, as a1s1a.py): tensors/theta_<YSTATE>.pt, tensors/d_soap.pt, and the d_lo STAND-IN tensors/dlo_standin.pt =
s * d_SOAP with s = 0.999 / m(d_SOAP), m = 1/rho_hat_32 on D (root test as a1s1b_red.rho_of, D = 1024 rows, seed 31001);
re-checked once after the scaling (rho_hat is only approximately homogeneous) and logged.  The stand-in is SOAP's own step
rescaled to the edge of S; it feeds only the ladder's series gate point "d_lo" (which rescales to m = 0.5 anyway, so the gate on it
equals the gate on d_SOAP's direction) and the orientation ratios; it is never a reference.
results.json: state record, F1c cross-check of the held loss at k = YSTATE, and a manifest {tensors/<f>: md5} (a1s1b_red.load_checked).
Env: YLR YK YOUT YSTATE (required); YLOSS YSEED YN.  Every number: 1 seed, 1 state, preliminary.
"""
import copy  # noqa: F401  (kept parallel to a1s1a.py)
import hashlib
import json
import os
import sys
import time

import torch

HERE = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, HERE)
for _v in ("YLR", "YK", "YOUT", "YSTATE"):
    if _v not in os.environ:
        sys.exit("a1late_state.py: %s must be set" % _v)
import yardstick_seq as ys  # noqa: E402
import series  # noqa: E402
import stepgap as sg  # noqa: E402
import rootR  # noqa: E402

SOAP_DIR = os.path.realpath(os.path.join(os.environ["SCRATCH"], "swin_long24/code/optimizer/bench/third_party/soap"))
sys.path.insert(0, SOAP_DIR)
from soap import SOAP  # noqa: E402

E, DEV, B = ys.E, ys.DEV, ys.B
F64 = torch.float64
LR, K, STATE = float(os.environ["YLR"]), int(os.environ["YK"]), int(os.environ["YSTATE"])
N, K32, K24 = int(E("YN", "1024")), 32, 24
OUT = os.environ["YOUT"]
T0 = time.time()
RES = {"labels": "1 seed (%s), 1 state, preliminary" % ys.SEED, "script": "a1late_state.py", "flags": []}


def log(*a):
    print("[%7.1fs]" % (time.time() - T0), *a, flush=True)


def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def d64(p):
    return {k: v.detach().to(F64) for k, v in p.items()}


def save_t(name, t):
    torch.save({k: v.detach().cpu() for k, v in t.items()}, os.path.join(OUT, "tensors", name + ".pt"))


def ssq_safe(z):
    """2-norm of z in float64 without overflowing the square: max|z| * sqrt(sum((z / max|z|)^2)) (LAPACK dnrm2's scaling).
    Equals sqrt(sum z^2) to rounding wherever that is finite; finite wherever every entry of z is finite.  (rho_fix variant B,
    a1s1b_red.ssq_safe, verbatim.)"""
    z = z.to(F64)
    a = z.abs().max()
    if not bool(torch.isfinite(a)) or float(a) == 0.0:
        return z.pow(2).sum().sqrt()                   # zero coefficient (exactly 0) or a non-finite entry (propagates)
    return a * (z / a).pow(2).sum().sqrt()


def rho32(th, d, x):
    """rho_hat_32, rho_hat_24 along d on x (chunks of 256); per-order norms accumulated overflow-safely (rho_fix variant B: the
    installed estimator along d itself, no normalisation; n_k^2 is never formed)"""
    chunks = []
    with torch.no_grad():
        for i in range(0, x.shape[0], 256):
            zs, _ = series.taylor(th, d, x[i:i + 256], K32)
            chunks.append(torch.stack([ssq_safe(z) for z in zs]))
    nk = torch.stack([ssq_safe(c) for c in torch.stack(chunks).T])      # per order: the chunk norms combined, overflow-safe
    return rootR.radius_from_norms(nk), rootR.radius_from_norms(nk[:K24 + 1])


def main():
    # no tf32 override here: a1s1a.py's state loop runs with torch defaults (F1c cross-check, bit-exact at k=150)
    if os.path.exists(os.path.join(OUT, "results.json")):
        sys.exit("ABORT: %s already holds a results.json; use a new YOUT" % OUT)
    os.makedirs(os.path.join(OUT, "tensors"), exist_ok=True)
    RES["settings"] = {"YLR": LR, "YK": K, "YSTATE": STATE, "YN": N, "loss": ys.LOSS, "seed": ys.SEED, "torch": torch.__version__}
    log("a1late_state loss=%s seed=%d lr=%g K=%d state=%d N=%d" % (ys.LOSS, ys.SEED, LR, K, STATE, N))
    # ---- the state: a1s1a.py lines 199-219, verbatim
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
            st_before = opt.state[p[names[0]]]["step"]
            lr_call = opt.param_groups[0]["lr"]
        opt.zero_grad()
        ys.loss_fn(ys.fwd(p, x), y).backward()
        opt.step()
    st_after = opt.state[p[names[0]]]["step"]
    dS = {kk: p[kk].detach() - th[kk] for kk in names}
    held = ys.held(th)
    RES["state"] = {"soap_step_before": int(st_before), "soap_step_after": int(st_after), "lr_of_call": lr_call,
                    "held_loss_theta": held, "held_over_floor": held / ys.FLOOR}
    log("state theta_%d: SOAP step %s -> %s, lr of call %d = %.4g; held %.6f (%.4f x floor)" % (
        STATE, st_before, st_after, STATE + 1, lr_call, held, held / ys.FLOOR))
    f1c = os.path.join(os.environ["SCRATCH"], "hn_logs/bso_A1_sweep0b/%s_s%d.json" % (ys.LOSS, ys.SEED))
    try:
        for arm in json.load(open(f1c))["res"]:
            if abs(float(arm["arm"]["lr0"]) - LR) < 1e-12:
                ref = [h_ for k_, _, h_ in arm["hl"] if k_ == STATE]
                if ref:
                    RES["state"]["F1c_held_at_state"] = ref[0]
                    log("F1c cross-check: held at k=%d = %.9g; here %.9g; rel diff %.2e" % (STATE, ref[0], held, abs(held / ref[0] - 1)))
                    if held != ref[0]:
                        RES["flags"].append("state differs from F1c at k=%d: %.9g vs %.9g" % (STATE, held, ref[0]))
    except Exception as e_:
        RES["state"]["F1c_cross_check"] = "not done: %s" % e_
        log("F1c cross-check not done (%s)" % e_)
    th64, dS64 = d64(th), d64(dS)
    save_t("theta_%d" % STATE, th64)
    save_t("d_soap", dS64)
    # ---- the d_lo stand-in: d_SOAP rescaled to m = 0.999 (labelled; orientation and series-gate point only)
    gD = torch.Generator(device=DEV).manual_seed(31001)
    xD, yD = ys.draw(N, gD)
    r32, r24 = rho32(th64, dS64, xD)
    s = 0.999 * r32
    dlo = {k: s * v for k, v in dS64.items()}
    q32, q24 = rho32(th64, dlo, xD)
    LD0 = sg.loss_on(th64, xD, yD)
    dec_soap = LD0 - sg.loss_on({k: th64[k] + dS64[k] for k in names}, xD, yD)
    dec_lo = LD0 - sg.loss_on({k: th64[k] + dlo[k] for k in names}, xD, yD)
    RES["d_soap"] = {"rho32_D": r32, "rho24_D": r24, "m": 1 / r32, "dec_D": dec_soap, "L_D_theta": LD0}
    RES["dlo_standin"] = {"what": "s * d_SOAP, s = 0.999 rho_hat_32(d_SOAP) on D (SOAP's own step rescaled to the edge of S); "
                                  "STAND-IN for d_lo (no 1b run at this state); series-gate point and orientation only",
                          "s": s, "rho32_D_after": q32, "rho24_D_after": q24, "m_after": 1 / q32, "dec_D": dec_lo}
    log("d_SOAP: rho32 %.5g rho24 %.5g (m %.4g) dec_D %.4e; stand-in s %.4g: rho32 %.5g (m %.4g) dec_D %.4e" % (
        r32, r24, 1 / r32, dec_soap, s, q32, 1 / q32, dec_lo))
    save_t("dlo_standin", dlo)
    RES["manifest"] = {os.path.join("tensors", f_): md5(os.path.join(OUT, "tensors", f_))
                       for f_ in sorted(os.listdir(os.path.join(OUT, "tensors")))}
    RES["timing_s"] = time.time() - T0
    with open(os.path.join(OUT, "results.json"), "w") as f:
        json.dump(RES, f, indent=1, default=str)
    log("DONE %.0fs flags=%s; manifest %s" % (time.time() - T0, RES["flags"] or "none", RES["manifest"]))


if __name__ == "__main__":
    main()
