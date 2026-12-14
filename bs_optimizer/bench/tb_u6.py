#!/usr/bin/env python
"""tb_u6.py -- Tb.u6 (contract theory/inbox/Tb.u6.md, md5 369c2e2e74316696e7f53b7ee01cf914): is DF70's one-step sign for the aux part
(at s = 1 the aux part raises the F loss when the Muon part is taken) the sign of the batch population at that state, or only of the one
batch read.  MEASURE-ONLY, one step at states k = 150 and 500 of CE.  Muon is a reference point, not a bar; no rankings.

  Delta(k) = E_b [ L_F(theta_k + d_mu^b + d_a^b) - L_F(theta_k + d_mu^b) ],   d^b = published Muon's s = 1 step on batch b from the
  saved weights and optimizer state of call k+1.

  replay  bso.run_muon's loop (same pool, muon_build, muon_set_lr; default TF32 = on, float32) up to call 501; before calls 151 and 501
          a copy of the weights and copy.deepcopy(opt.state_dict()).  theta_150, 151, 500, 501 equal Tb's saved replay tensors bit for bit.
  calls   per state: the pool's batch, 64 fresh batches of 32 (ys.draw, own generator seed 31111, re-seeded per state: the same 64 batches
          at both states), the pool's batch again.  Before EVERY call the saved weights are copied in and a fresh deepcopy of the saved
          optimizer state is loaded.  Both pool-batch calls give theta_{k+1} bit for bit.
  F       2048 sequences, seed 31002, float64, TF32 off (tb_split's set and tb_split.seq_losses).  z_bs = loss(theta + d^b) -
          loss(theta + d_mu^b) per sequence; Delta_hat its mean over 64 batches x F; SE^2 = var_b(batch means)/64 + var_s(sequence
          means)/|F| (THEORY §8(b)).
The keys auxs1_k<k>, auxs1_frac_k<k> are printed only after every code check of both states passed.  A failed check or a non-finite value:
INVESTIGATE line, exit 8, nothing read.
Env: YDEV YLOSS=ce YSEED=5 YOUT (new) YIN (replay dir) YRESMD5.  Smoke: YTBU6_SMOKE=1 with YDEV=cpu; YNBATCH (2), YNF (64): the CPU
pool and sets are other random streams, so the two comparisons with the GPU numbers (saved replay tensors, DF70) are printed, not
gated; keys are prefixed "smoke_"; nothing is usable.
Labels: 1 seed (5), 2 states, one step, preliminary; F is a stand-in for the full-data loss; nothing about training.
"""
import copy
import json
import math
import os
import signal
import sys
import time

HERE = os.path.dirname(os.path.realpath(__file__))
BENCH = os.environ.get("YBENCH", HERE)                      # staged copy: the bench modules
for _v in ("YOUT", "YDEV", "YIN", "YRESMD5"):
    if _v not in os.environ:
        sys.exit("tb_u6.py: %s must be set" % _v)
if len(sys.argv) != 1:
    sys.exit("tb_u6.py: takes no arguments")
SMOKE = os.environ.get("YTBU6_SMOKE", "") == "1"
if SMOKE:
    if os.environ["YDEV"] != "cpu":
        sys.exit("tb_u6.py: YTBU6_SMOKE=1 needs YDEV=cpu")
    os.environ.setdefault("YNF", "64")
else:
    for _v in ("YNF", "YN", "YNBATCH", "YNBOOT"):
        if _v in os.environ:
            sys.exit("tb_u6.py: %s is a smoke/size variable (YTBU6_SMOKE=1 only)" % _v)
if os.path.exists(os.environ["YOUT"]):                      # before tb_split's import, which creates YOUT/tensors
    sys.exit("tb_u6.py: %s exists (never overwritten)" % os.environ["YOUT"])
if os.environ.get("YLOSS") != "ce" or os.environ.get("YSEED", "5") != "5":
    sys.exit("tb_u6.py: the contract's run is YLOSS=ce, YSEED=5")
os.environ["YTB_STATE"] = "150"                             # tb_split reads it at import (its main() is not run here)
sys.path.insert(0, BENCH)
import torch  # noqa: E402

import tb_split as tb  # noqa: E402  (mask, seq_losses, check_finite; imports a1s1b_red, stepgap, rootR)

A, sg, ys, DEV, F64, log = tb.A, tb.sg, tb.ys, tb.DEV, tb.F64, tb.log
bso = sg.bso
RES = A.RES
if SMOKE:                                                   # multi-threaded CPU embedding backward does not repeat bit for bit; one
    torch.set_num_threads(1)                                # thread does (the GPU path is untouched: Tb's replays repeat bit for bit)

CONTRACT = "theory/inbox/Tb.u6.md 369c2e2e74316696e7f53b7ee01cf914"
LABEL = "1 seed (5), 2 states, one step, preliminary; F is a stand-in for the full-data loss; nothing about training; no rankings"
STATES = (150, 500)                                         # contract
K, LR_M, LR_AUX = 600, 0.04, 0.16                           # contract: the Tb CE replay (MF3's pair)
NBATCH = int(os.environ.get("YNBATCH", "2")) if SMOKE else 64
SEED_FRESH = 31111                                          # contract [disclosed choice]
NF_CONTRACT = 2048
DF70 = {150: 2.816835e-2, 500: 5.364861e-4}                 # contract: DF70's dec(d_mu) - dec(d), the pool batch
DF70_TOL = 1e-8                                             # contract (absolute)
SPLIT_TOL = 1e-6                                            # contract (relative)


class CheckFailed(Exception):
    pass


def bits_equal(a, b):
    """bit for bit, on the CPU, same dtype and names"""
    return set(a) == set(b) and all(a[n].dtype == b[n].dtype and torch.equal(a[n].detach().cpu(), b[n].detach().cpu()) for n in a)


def max_abs(a, b):
    return max(float((a[n].detach().cpu().double() - b[n].detach().cpu().double()).abs().max()) for n in a)


def check(name, ok, detail, gated=True):
    RES["checks"][name] = {"ok": bool(ok), "detail": detail, "gated": gated}
    log("CHECK %-44s %s (%s)%s" % (name, "pass" if ok else "FAIL", detail, "" if gated else " [smoke: not gated]"))
    if gated and not ok:
        raise CheckFailed(name)


def one_call(p, opt, arm, x, y, k):
    """one call of bso.run_muon's loop (bso.py:610-618): the decayed rates of call k, the batch gradient, one optimizer step"""
    bso.muon_set_lr(opt, arm, k, K)
    opt.zero_grad()
    L = ys.loss_fn(ys.fwd(p, x), y)
    L.backward()
    opt.step()
    return float(L.detach())


def weights(p):
    return {n: v.detach().clone() for n, v in p.items()}


def replay(rp, arm):
    mu = bso.import_muon()                                  # published muon.py, md5 pinned
    pool = bso.make_pool(K)
    RES["pool_md5"] = bso.pool_md5(pool)
    p = {n: v.clone().requires_grad_(True) for n, v in ys.init(ys.SEED).items()}
    opt, mk, ak = bso.muon_build(p, arm, mu)
    if [mk, ak] != [rp["names"]["muon_group"], rp["names"]["aux_group"]]:
        raise CheckFailed("the groups differ from the replay's optimizer groups")
    snap = {}
    for k in range(1, max(STATES) + 2):
        x, y = pool[0][(k - 1) * ys.B:k * ys.B], pool[1][(k - 1) * ys.B:k * ys.B]
        if k - 1 in STATES:
            snap[k - 1] = {"W": weights(p), "opt": copy.deepcopy(opt.state_dict()), "x": x, "y": y}
        one_call(p, opt, arm, x, y, k)
        if k - 1 in STATES:
            s = snap[k - 1]
            s["W1"] = weights(p)
            s["lr"] = [g["lr"] for g in opt.param_groups]
    log("REPLAY to call %d done ; pool md5 %s ; TF32 %s" % (max(STATES) + 1, RES["pool_md5"], bso.tf32_flags()))
    for k in STATES:
        cap = rp["captured"][str(k)]
        check("rates of call %d" % (k + 1), snap[k]["lr"] == [cap["lr_M_call"], cap["lr_aux_call"]],
              "%s vs replay %s, %s" % (snap[k]["lr"], cap["lr_M_call"], cap["lr_aux_call"]))
        for j, key in ((k, "W"), (k + 1, "W1")):
            rel = "tensors/theta_%d.pt" % j
            f = os.path.join(A.YIN, rel)
            if A.md5(f) != rp["manifest"][rel]:
                raise CheckFailed("%s md5 does not match the replay's manifest" % f)
            saved = torch.load(f, map_location="cpu")
            eq = bits_equal(snap[k][key], saved)
            check("theta_%d = saved replay tensor" % j, eq, "bit for bit %s, max abs %.3g" % (eq, max_abs(snap[k][key], saved)),
                  gated=not SMOKE)
    return p, opt, mk, ak, snap


def restored_call(p, opt, arm, s, x, y, k):
    """copy the saved weights in, load a FRESH deepcopy of the saved optimizer state (load_state_dict keeps the loaded momentum and
    Adam tensors, which the call updates in place), take call k+1; returns d^b in float64 and the weights after the call"""
    with torch.no_grad():
        for n in p:
            p[n].copy_(s["W"][n])
    opt.load_state_dict(copy.deepcopy(s["opt"]))
    one_call(p, opt, arm, x, y, k + 1)
    w1 = weights(p)
    return {n: w1[n].to(F64) - s["W"][n].to(F64) for n in w1}, w1


def calls(p, opt, arm, k, s):
    """all 66 calls of one state (TF32 on, float32, as the replay); the F evaluations come after"""
    g = torch.Generator(device=DEV).manual_seed(SEED_FRESH)
    fresh = [ys.draw(ys.B, g) for _ in range(NBATCH)]
    d_pool, w1 = restored_call(p, opt, arm, s, s["x"], s["y"], k)
    check("restored pool call k=%d = theta_%d (first)" % (k, k + 1), bits_equal(w1, s["W1"]), "max abs %.3g" % max_abs(w1, s["W1"]))
    ds = [restored_call(p, opt, arm, s, x, y, k)[0] for x, y in fresh]
    d_again, w1 = restored_call(p, opt, arm, s, s["x"], s["y"], k)
    check("restored pool call k=%d = theta_%d (after fresh)" % (k, k + 1), bits_equal(w1, s["W1"]),
          "max abs %.3g" % max_abs(w1, s["W1"]))
    check("pool step unchanged k=%d" % k, bits_equal(d_pool, d_again), "d of the first and the last pool-batch call")
    RES["states"].setdefault(str(k), {})["fresh_tokens_md5"] = bso.pool_md5((torch.cat([x for x, _ in fresh]),))
    return d_pool, ds


def evaluate(k, s, d_pool, ds, mk, ak, xF, yF):
    S = RES["states"][str(k)]
    th = {n: v.to(F64) for n, v in s["W"].items()}
    A.KEYS = list(th.keys())
    G_mu, G_a = set(mk), set(ak)
    LF = tb.seq_losses(th, xF, yF)

    def parts(d, tag):
        dmu, da = tb.mask(d, G_mu), tb.mask(d, G_a)
        rel = A.norm(A.add(A.add(dmu, da), d, -1.0)) / A.norm(d)
        if not rel <= SPLIT_TOL:
            check("d_mu + d_a = d k=%d %s" % (k, tag), False, "rel %.3g" % rel)
        ld = tb.seq_losses(A.add(th, d), xF, yF)
        lm = tb.seq_losses(A.add(th, dmu), xF, yF)
        return ld, lm, rel, {"d": A.norm(d), "mu": A.norm(dmu), "a": A.norm(da)}

    ld0, lm0, rel0, n0 = parts(d_pool, "pool")
    z0 = float((ld0 - lm0).mean())
    LD, LM, norms, rels = [], [], [], [rel0]
    for b, d in enumerate(ds):
        ld, lm, rel, nn = parts(d, "batch %d" % b)
        LD.append(ld)
        LM.append(lm)
        norms.append(nn)
        rels.append(rel)
    check("d_mu + d_a = d k=%d, all batches" % k, True, "max rel %.3g" % max(rels))
    LD, LM = torch.stack(LD), torch.stack(LM)                       # (batches, sequences), float64, CPU
    z = LD - LM
    torch.save({"theta": LF, "pool_d": ld0, "pool_dmu": lm0, "d": LD, "dmu": LM, "z": z},
               os.path.join(A.OUT, "tensors", "F_seq_losses_k%d.pt" % k))
    if not all(bool(torch.isfinite(t).all()) for t in (LF, ld0, lm0, LD, LM)):
        log("INVESTIGATE: non-finite F loss at k=%d: the step is 'left R or unclassified'; nothing is read" % k)
        raise CheckFailed("non-finite F loss at k=%d" % k)
    check("pool batch z = DF70 k=%d" % k, abs(z0 - DF70[k]) <= DF70_TOL, "%.10e vs %.7e, |diff| %.3g" % (z0, DF70[k], abs(z0 - DF70[k])),
          gated=not SMOKE)
    B, n = z.shape
    bm, sm = z.mean(1), z.mean(0)
    delta = float(z.mean())
    se = math.sqrt(float(bm.var()) / B + float(sm.var()) / n)
    frac = float((bm > 0).double().mean())
    if delta >= 2 * se:
        reading = "Up: item 1's sign holds for the batch population at this state" + (
            "; the sign of a typical batch (share %.3f > 0.5)" % frac if frac > 0.5 else
            "; NOT called the sign of a typical batch (share %.3f <= 0.5)" % frac)
    elif delta <= -2 * se:
        reading = "Down: item 1's sign belongs to the pool batch"
    else:
        reading = "Indeterminate: item 1 is stated for the pool batch only"
    S.update({"labels": LABEL, "batches": B, "F_sequences": n, "delta_hat": delta, "se_two_term": se, "se_batch_part":
              math.sqrt(float(bm.var()) / B), "se_sequence_part": math.sqrt(float(sm.var()) / n), "frac_batches_positive": frac,
              "pool_batch_z_mean": z0, "batch_means": [float(v) for v in bm], "mean_dec_d": float((LF[None] - LD).mean()),
              "mean_dec_dmu": float((LF[None] - LM).mean()), "pool_dec_d": float((LF - ld0).mean()),
              "pool_dec_dmu": float((LF - lm0).mean()), "norm_pool": n0, "norms_fresh": norms, "reading": reading,
              "L_F_theta": float(LF.mean())})


def main():
    signal.signal(signal.SIGTERM, A.on_term)
    T0 = time.time()
    if os.environ["YDEV"] != DEV:
        sys.exit("tb_u6.py: YDEV=%s but the device picked is %s" % (os.environ["YDEV"], DEV))
    for k_ in ("dirs", "rays", "s1", "fractions", "runs", "nonfinite_rule", "ray_label", "rho_label", "acc7"):
        RES.pop(k_, None)
    RES.update({"mode": "tb_u6", "contract": CONTRACT, "labels": LABEL, "smoke": SMOKE, "states": {}, "checks": {}, "flags": [],
                "md5": {"tb_u6": A.md5(os.path.realpath(__file__))}})
    RES["imports_start"] = A.imported_md5s()
    for f_, h_ in sorted(RES["imports_start"].items()):
        log("import md5 %s  %s" % (h_, f_))
    log("Tb.u6 states %s fresh batches %d (seed %d) F %d (seed %d) smoke=%s device %s torch %s"
        % (list(STATES), NBATCH, SEED_FRESH, A.NF, tb.SEED_F, SMOKE, DEV, torch.__version__))
    rc = 0
    try:
        rj = os.path.join(A.YIN, "results.json")
        if A.md5(rj) != os.environ["YRESMD5"]:
            sys.exit("ABORT: %s md5 is not YRESMD5" % rj)
        rp = json.load(open(rj))
        st = rp["settings"]
        if rp.get("mode") != "replay" or not rp.get("complete") or not rp.get("usable"):
            sys.exit("ABORT: %s is not a complete, usable tb_split.py replay" % rj)
        if (st["loss"], st["seed"], st["K"], st["lr_M"], st["lr_aux"]) != (ys.LOSS, ys.SEED, K, LR_M, LR_AUX):
            sys.exit("ABORT: the replay's settings %s are not the contract's" % st)
        if any(str(k) not in rp.get("captured", {}) for k in STATES):
            sys.exit("ABORT: states %s were not captured by the replay" % list(STATES))
        flags = bso.tf32_flags()
        RES["settings"] = {"states": list(STATES), "loss": ys.LOSS, "seed": ys.SEED, "K": K, "lr_M": LR_M, "lr_aux": LR_AUX,
                           "replay_dir": A.YIN, "replay_md5": os.environ["YRESMD5"], "batches": NBATCH, "YNF": A.NF,
                           "seeds": {"fresh": SEED_FRESH, "F": tb.SEED_F}, "tf32_at_replay_and_calls": flags, "device": DEV,
                           "torch": torch.__version__}
        if not SMOKE:
            if A.NF != NF_CONTRACT:
                sys.exit("ABORT: F has %d sequences, the contract %d" % (A.NF, NF_CONTRACT))
            if flags["cuda.matmul.allow_tf32"] != st.get("matmul_allow_tf32"):
                sys.exit("ABORT: matmul allow_tf32 %s differs from the replay's %s" % (flags["cuda.matmul.allow_tf32"],
                                                                                       st.get("matmul_allow_tf32")))
        arm = {"opt": "muon", "lr0": LR_M, "lr_aux": LR_AUX}
        p, opt, mk, ak, snap = replay(rp, arm)
        steps = {k: calls(p, opt, arm, k, snap[k]) for k in STATES}       # every optimizer call before TF32 goes off
        log("CALLS done: %d per state, TF32 %s" % (NBATCH + 2, bso.tf32_flags()["cuda.matmul.allow_tf32"]))
        A.dump()
        torch.backends.cuda.matmul.allow_tf32 = False                      # F: tb_split.py:524 (draw and analysis TF32 off)
        xF, yF = ys.draw(A.NF, torch.Generator(device=DEV).manual_seed(tb.SEED_F))
        for k in STATES:
            evaluate(k, snap[k], *steps[k], mk, ak, xF, yF)
            A.dump()
        RES["nonfinite_paths"] = tb.check_finite(RES["states"])
        if RES["nonfinite_paths"]:
            log("INVESTIGATE: non-finite value: %s" % ", ".join(RES["nonfinite_paths"][:8]))
            return 8
        log("CODECHECKS all gated checks pass at states %s%s" % (list(STATES), " [SMOKE]" if SMOKE else ""))
        pre = "smoke_" if SMOKE else ""
        for k in STATES:
            S = RES["states"][str(k)]
            log("STATE k=%d Delta_hat %.6e SE %.3e (batch part %.3e, sequence part %.3e) share positive %.4f pool batch %.6e"
                % (k, S["delta_hat"], S["se_two_term"], S["se_batch_part"], S["se_sequence_part"], S["frac_batches_positive"],
                   S["pool_batch_z_mean"]))
            log("STATE k=%d fresh-batch means: dec(d) %.6e dec(d_mu) %.6e ; pool batch dec(d) %.6e dec(d_mu) %.6e"
                % (k, S["mean_dec_d"], S["mean_dec_dmu"], S["pool_dec_d"], S["pool_dec_dmu"]))
            print("%sauxs1_k%d = %.6g" % (pre, k, S["delta_hat"]), flush=True)          # scored keys, one line each
            print("%sauxs1_frac_k%d = %.6g" % (pre, k, S["frac_batches_positive"]), flush=True)
        for k in STATES:
            log("OUTCOME k=%d%s: %s%s" % (k, " (decides)" if k == 150 else "", RES["states"][str(k)]["reading"],
                                          " [SMOKE: not usable]" if SMOKE else ""))
        row_F = bso.F_TOK * ys.T                                            # matrix-product flops per sequence, one forward
        ns = sum(bso.ns_flops(snap[STATES[0]]["W"][n].shape) for n in mk)
        fl = ((max(STATES) + 1) + len(STATES) * (NBATCH + 2)) * (3 * bso.F_FWD + ns) + tb.OPS["F_evals"] * row_F * A.NF
        RES["cost"] = {"flops_estimate": fl, "seconds": time.time() - T0,
                       "convention": "matrix products only: 3F per batch and Newton-Schulz per call (run_muon's), F per F sequence; "
                                     "the flops_total field written by a1s1b_red.dump is that module's counter (not used here)"}
        log("COST %.3g flops (estimate), %.0f s" % (fl, time.time() - T0))
        RES["complete"] = True
    except CheckFailed as e:
        RES["flags"].append("CHECK FAILED: %s" % e)
        log("INVESTIGATE: code check failed: %s ; a code fault or a non-finite value, nothing is read" % e)
        rc = 8
    finally:
        RES["imports_end"] = A.imported_md5s()
        if RES["imports_end"] != RES["imports_start"]:
            RES["flags"].append("IMPORTS CHANGED during the run")
            rc = 7
        A.dump()
        log("DONE %.0fs complete=%s flags=%s" % (time.time() - T0, RES["complete"], RES["flags"] or "none"))
    if rc == 0:
        log("TBU6 PY OK")
    return rc


if __name__ == "__main__":
    sys.exit(main())
