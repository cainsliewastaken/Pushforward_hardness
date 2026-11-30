#!/usr/bin/env python
"""muon_replay.py RUN_JSON STATE_DIR K_DIV [OUT_JSON] -- P6 deterministic replay of a diverged published-Muon run (contract
active/inbox/2026-11-30_P6-muon-rev6.1.md, "Divergence rule"; entry point replay(run_json, state_dir, k_div)).  MEASURE-ONLY.

What it does (contract text in quotes):
  * Window: from the saved state "at least 20 steps before the divergence (or before the start of the rise; states are saved every
    10 steps) up to the divergence": k0 = the largest saved step <= min(k_div - 20, k_min), k_min = the evaluation step of the
    held-out minimum before k_div (the start of the rise; recorded by bso.run_muon).  Steps k0+1 .. k_div are replayed with the
    optimizer built exactly as bso.run_muon builds it (bso.muon_build, bso.muon_set_lr), from the saved parameters, Muon momentum
    buffers, auxiliary Adam moments and step counts, on the same pool (bso.make_pool(K), batch k = pool[(k-1)B : kB]).
  * Reproduction check: at every evaluation step in the window the replayed held-out loss is compared with the run's logged value,
    and at every saved step the replayed parameters with the saved ones.  A mismatch is reported as "REPLAY DOES NOT REPRODUCE":
    a fault in our code (harness, run_muon, data path) is a software bug in any class, fixed before results are used.
  * Per replayed step k (theta_{k-1} -> theta_k, the step d = theta_k - theta_{k-1}, float64 difference of the float32 states):
      - "the step's scale along its own direction u": s = |d|, u = d / s;
      - "the root test along u by rootR.radius ... at orders 24 and 32, on two named point sets: the step's batch (batch-only) and
        F1c's 512 held-out sequences" (ys.XH): series.taylor(theta_{k-1}, u, X, 32) gives the read-out coefficients of orders
        0..32 along u (real float64 arithmetic; held-out in chunks, per-order squared norms summed over the chunks);
        rho_hat_u,K = rootR.radius_from_norms(n_0..n_K) for K = 24 and 32 from the SAME order-32 series (rootR.radius is
        radius_from_norms(norms(c)); the chunked sum gives the same norms).  The step is past the estimate when its scale
        s >= rho_hat_u ("reached or exceeded", E10 item 5); rho_hat_u / s (the estimate in units of the step) is logged too.  [truncation: finite K; the 24->32 change is a self-consistency spread, not an error bound against R;
        no error bound against R exists at these points (ACCOUNTS (7))];
      - "the arithmetic check": the first non-finite value among the parameters, the gradient, the momentum buffers, the
        Newton-Schulz output and the update tensor, in that order, named (tensor and parameter).  The gradient is read before
        opt.step(); the Newton-Schulz output and the update are computed by the published functions (muon.muon_update,
        muon.zeropower_via_newtonschulz5, muon.adam_update) on COPIES, since muon_update overwrites the
        gradient and the momentum in place (muon.py:35-36); the run's own trajectory is never touched by the check.  If every
        listed tensor is finite and the loss is not, that is said, with whether the read-out values are finite (overflow in the
        loss) or not (overflow in the forward pass).
  * Classes (ESTIMATORS E10 item 5, as the contract restricts them for this run's tools, root test only):
      - "(i) left R or may have (by the estimate)": a step past both rho_hat_24 and rho_hat_32 on either point set;
      - "(i) undetermined at K = 24/32": where the two orders disagree (and no step is past both on a point set);
      - "(i) unclassified": every step inside both estimates on both point sets, recorded as "inside the root-test estimate at
        K = 24/32 on <point set>; no error bound against R"; a rise of this kind is "(i) unclassified; recorded, not evidence
        about the theory".
      - (ii) and (iii) need steps KNOWN inside R; with this run's tools (root test only) none is, so they are never assigned here
        (Theorem 3.2's source-rate check is not run: cost).  The held-out set is read as a sample of the data distribution that
        defines "all the data" (BEST_STEP L23), so a step past rho_hat there is read as having left (or may have left) R.
    The fact line is "recorded, classified as above; not evidence about the theory".
  * Flops of the replay, by the project's one convention (FLOP_RULING_2026-11-30; bso.py "line" / oh1.series_flops): per Taylor
    pass of order k, (1+2k) F_FWD (1-ATT) + (k+1)(k+2)/2 F_FWD ATT, scaled by the number of sequences / B; plus one Muon step
    (bso.run_muon's count) per replayed step.  Evaluations not counted.
  * Root tests (code audit P6, recommended): every step of the last 20 before k_div and every 10th step before that; YRT_ALL=1
    tests every step.  The replay itself (the trajectory and the reproduction check) covers every step.  The window length, the
    number of root-tested steps and their series_flops cost are printed before the replay starts (line WINDOW).
Env: YDEV (required: cpu or cuda, must equal the device in use), YCHUNK (held-out chunk, default 256), YKRT_LIST (default
"24,32"; the series is taken to the largest), YRT_ALL.
Outputs: OUT_JSON (default STATE_DIR/../replay_<k_div>.json; sweepM.sh passes $SCRATCH/hn_logs/bso_P6_muon/replay/<run>.json) and
lines on stdout (sweepM.sh writes them to <run>.log).  Never overwrites an existing OUT_JSON.
"""
import hashlib
import json
import math
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
SPARSE_LABEL = "(i) unclassified: not root-tested (sparse: every 10th step before the last 20)"
F64 = None


def md5(f):
    return hashlib.md5(open(f, "rb").read()).hexdigest()


def _setup(loss, seed):
    """yardstick_seq fixes the loss, the teacher and the held-out set from YLOSS/YSEED at import: set them, then import."""
    if "yardstick_seq" in sys.modules:
        ys = sys.modules["yardstick_seq"]
        assert ys.LOSS == loss and ys.SEED == seed, "yardstick_seq already imported with loss=%s seed=%d" % (ys.LOSS, ys.SEED)
    os.environ["YLOSS"], os.environ["YSEED"] = loss, str(seed)
    sys.path.insert(0, HERE)
    import torch  # noqa: F401
    import yardstick_seq as ys
    import bso
    import series
    import rootR
    return ys, bso, series, rootR


def series_flops(bso, ys, k, nseq):
    att = ys.NB * 4 * ys.T * ys.D / bso.F_TOK
    return ((1 + 2 * k) * bso.F_FWD * (1 - att) + (k + 1) * (k + 2) / 2 * bso.F_FWD * att) * nseq / ys.B


def replay(run_json, state_dir, k_div, out=None):
    import torch
    T0 = time.time()
    run = json.load(open(run_json))
    state_dir = os.path.abspath(state_dir)
    arms = [a for a in run["res"] if a.get("state_dir") == state_dir]
    assert len(arms) == 1, "%d arms of %s have state_dir %s" % (len(arms), run_json, state_dir)
    a = arms[0]
    arm, K, loss, seed = a["arm"], a["K"], a["loss"], a["seed"]
    k_div = int(k_div)
    ys, bso, series, rootR = _setup(loss, seed)
    if os.environ.get("YDEV", "") != ys.DEV:                  # device pinning (code audit): required, exit on a mismatch
        sys.exit("ABORT: muon_replay needs YDEV (cpu or cuda) equal to the device in use (%s); got '%s'" % (ys.DEV, os.environ.get("YDEV", "")))
    mu = bso.import_muon()
    F64, DEV, B = torch.float64, ys.DEV, ys.B
    CH = int(os.environ.get("YCHUNK", "256"))
    KL = sorted(int(v) for v in os.environ.get("YKRT_LIST", "24,32").split(","))
    KMAX = KL[-1]
    div = a.get("diverged")
    k_min = (div or {}).get("k_min")
    target = min(k_div - 20, k_min if k_min is not None else k_div)
    saved = {int(k): (f, h) for k, f, h in a["states"]}
    cand = [k for k in saved if k <= max(target, 0)]
    assert cand, "no saved state at or before step %d" % target
    k0 = max(cand)
    out = out or os.path.join(os.path.dirname(state_dir), "replay_%s_k%d.json" % (os.path.basename(state_dir), k_div))
    assert not os.path.exists(out), "replay output exists (never overwritten): %s" % out
    log = lambda s: print(s, flush=True)
    RT_ALL = os.environ.get("YRT_ALL", "") == "1"
    near = lambda k: RT_ALL or k > k_div - 20 or k % 10 == 0      # root tests: every step of the last 20, every 10th before
    log("REPLAY %s | %s | loss=%s seed=%d K=%d arm=%s | k_div=%d (%s) k_min=%s -> window %d..%d"
        % (run_json, state_dir, loss, seed, K, json.dumps(arm), k_div, (div or {}).get("reason", "NO DIVERGENCE RECORDED (diagnostic replay)"),
           k_min, k0 + 1, k_div))
    prov = dict(run_json=run_json, run_json_md5=md5(run_json), state_dir=state_dir,
                md5=dict(muon_replay=md5(os.path.abspath(__file__)), rootR=md5(rootR.__file__), series=md5(series.__file__),
                         bso=md5(bso.__file__), yardstick_seq=md5(ys.__file__), muon=md5(mu.__file__)),
                torch=torch.__version__, device=str(DEV))
    nsteps = k_div - k0
    nrt = sum(1 for k in range(k0 + 1, k_div + 1) if near(k))
    est = nsteps * (3 * bso.F_FWD + sum(bso.ns_flops(s) for s in [tuple(v) for n, v in a["shapes"].items() if n in a["split"]["muon"]])) \
        + nrt * (series_flops(bso, ys, KMAX, ys.B) + series_flops(bso, ys, KMAX, ys.XH.shape[0]))
    log("WINDOW %d steps (%d..%d); root tests on %d of them (%s); estimated flops %.4g (series_flops convention)"
        % (nsteps, k0 + 1, k_div, nrt, "every step (YRT_ALL=1)" if RT_ALL else "every step of the last 20, every 10th before", est))
    # ---- start state, md5-checked
    f0, h0 = saved[k0]
    assert md5(os.path.join(state_dir, f0)) == h0, "state %s md5 differs from the run json" % f0
    st = torch.load(os.path.join(state_dir, f0), map_location="cpu")
    assert st["k"] == k0
    p = {n: v.to(DEV).clone().requires_grad_(True) for n, v in st["params"].items()}
    opt, mk, ak = bso.muon_build(p, arm, mu)
    for n in mk:
        if n in st["momentum_buffer"]:
            opt.state[p[n]]["momentum_buffer"] = st["momentum_buffer"][n].to(DEV).clone()
    for n in ak:
        if n in st["exp_avg"]:
            opt.state[p[n]].update(exp_avg=st["exp_avg"][n].to(DEV).clone(), exp_avg_sq=st["exp_avg_sq"][n].to(DEV).clone(),
                                   step=int(st["adam_step"][n]))
    pool = bso.make_pool(K)
    hl = {int(k): h for k, _, h in a["hl"]}
    beta = bso.MUON_MOMENTUM
    fin = lambda t: bool(torch.isfinite(t).all())

    def rho_both(th, d, X):
        sq = torch.zeros(KMAX + 1, dtype=F64, device=DEV)
        for i in range(0, X.shape[0], CH):
            zs, _ = series.taylor(th, d, X[i:i + CH], KMAX)
            sq += torch.stack([z.to(F64).pow(2).sum() for z in zs])
        nk = sq.sqrt()
        if not bool(torch.isfinite(nk).all()):
            return {str(K_): None for K_ in KL}, "non-finite coefficient norm"
        return {str(K_): rootR.radius_from_norms(nk[:K_ + 1]) for K_ in KL}, None

    def verdict(r):
        if any(v is None for v in r.values()):
            return "not computed"
        past = [v <= 1.0 for v in r.values()]
        return "past both" if all(past) else ("orders disagree" if any(past) else "inside both")

    steps, mism, flops = [], [], 0.0
    for k in range(k0 + 1, k_div + 1):
        x, y = pool[0][(k - 1) * B:k * B], pool[1][(k - 1) * B:k * B]
        rec = dict(k=k)
        bso.muon_set_lr(opt, arm, k, K)
        rec["lr"] = [g["lr"] for g in opt.param_groups]
        bad = [("parameters", n) for n in p if not fin(p[n].detach())]
        opt.zero_grad()
        z = ys.fwd(p, x)
        L = ys.loss_fn(z, y)
        L.backward()
        rec["batch_loss"] = float(L.detach())
        rec["readout_finite"] = fin(z.detach())
        g = {n: p[n].grad.detach().clone() for n in p}                       # read BEFORE opt.step() (muon.py:36 overwrites it)
        mom, nso, upd = {}, {}, {}
        for n in mk:                                                         # published functions on copies
            m0 = opt.state[p[n]]["momentum_buffer"].clone() if opt.state[p[n]] else torch.zeros_like(p[n])
            gc, mc = g[n].clone(), m0.clone()
            upd[n] = mu.muon_update(gc, mc, beta=beta)                       # gc is now the Nesterov blend, mc the new momentum
            mom[n], nso[n] = mc, mu.zeropower_via_newtonschulz5(gc, steps=5)
        for n in ak:
            s = opt.state[p[n]]
            e1 = s["exp_avg"].clone() if s else torch.zeros_like(p[n])
            e2 = s["exp_avg_sq"].clone() if s else torch.zeros_like(p[n])
            upd[n] = mu.adam_update(g[n].clone(), e1, e2, (s["step"] if s else 0) + 1, bso.AUX_BETAS, bso.AUX_EPS)
            mom[n] = torch.stack([e1, e2])
        bad += [("gradient", n) for n in p if not fin(g[n])]
        bad += [("momentum buffers", n) for n in p if not fin(mom[n])]
        bad += [("Newton-Schulz output", n) for n in mk if not fin(nso[n])]
        bad += [("update tensor", n) for n in p if not fin(upd[n])]
        rec["first_nonfinite"] = ("%s (%s)" % bad[0]) if bad else None
        if not bad and not math.isfinite(rec["batch_loss"]):
            rec["first_nonfinite"] = "none of the listed tensors; the loss is non-finite (read-out values %s)" % (
                "finite: overflow in the loss" if rec["readout_finite"] else "non-finite: overflow in the forward pass")
        th = {n: p[n].detach().clone() for n in p}
        opt.step()
        flops += bso.F_FWD * 3 + sum(bso.ns_flops(p[n].shape) for n in mk)
        d = {n: p[n].detach().to(F64) - th[n].to(F64) for n in p}
        s = math.sqrt(sum(float((v * v).sum()) for v in d.values()))
        rec["scale"] = s
        # consistency of the copies with the step taken (Muon matrices: d = -lr * update)
        lrM = opt.param_groups[0]["lr"]
        num = sum(float(((d[n] + lrM * upd[n].to(F64).reshape(d[n].shape)) ** 2).sum()) for n in mk)
        den = sum(float((d[n] ** 2).sum()) for n in mk)
        rec["copy_vs_step_rel"] = math.sqrt(num / den) if den > 0 else None
        if not near(k):
            rec["verdict_batch"] = rec["verdict_heldout"] = SPARSE_LABEL
        elif math.isfinite(s) and s > 0 and math.isfinite(rec["batch_loss"]):
            th64 = {n: v.to(F64) for n, v in th.items()}
            u = {n: v / s for n, v in d.items()}                              # the step's own direction, |u| = 1
            with torch.no_grad():
                ru_b, nb = rho_both(th64, u, x)
                ru_h, nh = rho_both(th64, u, ys.XH)
            flops += series_flops(bso, ys, KMAX, x.shape[0]) + series_flops(bso, ys, KMAX, ys.XH.shape[0])
            rec["rho_hat_u_batch"], rec["rho_hat_u_heldout"] = ru_b, ru_h  # along u (weight-space length); past iff scale >= rho_hat_u
            rb = {K_: (v / s if v is not None else None) for K_, v in ru_b.items()}
            rh = {K_: (v / s if v is not None else None) for K_, v in ru_h.items()}
            rec["rho_hat_batch"], rec["rho_hat_heldout"] = rb, rh           # the same in units of the step (scale / rho_hat_u inverted)
            rec["verdict_batch"], rec["verdict_heldout"] = verdict(rb), verdict(rh)
            if nb or nh:
                rec["note"] = "; ".join(v for v in (nb and "batch: " + nb, nh and "held-out: " + nh) if v)
        else:
            rec["verdict_batch"] = rec["verdict_heldout"] = "not root-tested (step or loss non-finite, or zero step)"
        if k % ys.EVAL == 0:
            with torch.no_grad():
                h = ys.held({n: v.detach() for n, v in p.items()})
            rec["held"] = h
            if k in hl:
                ref = hl[k]
                same = (h == ref) or (math.isnan(h) and math.isnan(ref)) or \
                       (math.isfinite(h) and math.isfinite(ref) and abs(h - ref) <= 1e-5 * max(abs(ref), 1e-30))
                rec["held_logged"] = ref
                if not same:
                    mism.append("held-out at step %d: replay %.9g, run %.9g" % (k, h, ref))
        if k in saved:
            fk, hk = saved[k]
            if md5(os.path.join(state_dir, fk)) != hk:
                mism.append("state %s md5 differs from the run json" % fk)
            else:
                sv = torch.load(os.path.join(state_dir, fk), map_location="cpu")["params"]
                dmax = max(float((p[n].detach().cpu() - sv[n]).abs().max()) for n in p)
                rec["params_vs_saved_maxabs"] = dmax
                if not (dmax == 0.0 or (math.isfinite(dmax) and dmax <= 1e-6)):
                    mism.append("parameters at step %d differ from the saved state by %.3g" % (k, dmax))
        steps.append(rec)
        rb_, rh_ = rec.get("rho_hat_batch", {}), rec.get("rho_hat_heldout", {})
        fmt = lambda r: "/".join("%.4g" % v if v is not None else "nan" for v in r.values()) if r else "-"
        log("STEP %d loss %.6g scale %.4g rho_hat(24/32, step units) batch %s [%s] held-out %s [%s] first non-finite: %s"
            % (k, rec["batch_loss"], s, fmt(rb_), rec["verdict_batch"], fmt(rh_), rec["verdict_heldout"], rec["first_nonfinite"]))
        if not math.isfinite(rec["batch_loss"]):
            break                                                            # nothing after a non-finite loss is informative
    # ---- classification (E10 item 5, restricted to this run's tools)
    tested = [r for r in steps if r["verdict_batch"] in ("past both", "orders disagree", "inside both")]
    past = [(r["k"], ps) for r in tested for ps, v in (("batch", r["verdict_batch"]), ("held-out", r["verdict_heldout"])) if v == "past both"]
    undet = [(r["k"], ps) for r in tested for ps, v in (("batch", r["verdict_batch"]), ("held-out", r["verdict_heldout"])) if v == "orders disagree"]
    untested = [r["k"] for r in steps if r not in tested and r["verdict_batch"] != SPARSE_LABEL]
    sparse = [r["k"] for r in steps if r["verdict_batch"] == SPARSE_LABEL]
    if past:
        cls = "(i) left R or may have (by the root-test estimate at K = 24/32): step past both rho_hat_24 and rho_hat_32 at %s" \
              % ", ".join("k=%d on %s" % kp for kp in past)
    elif undet:
        cls = "(i) undetermined at K = 24/32 (the orders disagree at %s)" % ", ".join("k=%d on %s" % kp for kp in undet)
    elif tested:
        cls = ("(i) unclassified: inside the root-test estimate at K = 24/32 on batch and held-out at every root-tested step; "
               "no error bound against R; recorded, not evidence about the theory")
    else:
        cls = "(i) unclassified: no step could be root-tested"
    if sparse:
        cls += "; (i) unclassified: not root-tested (sparse: every 10th step before the last 20) at steps %s" % sparse
    if untested:
        cls += "; not root-tested (step or loss non-finite, or zero step) at steps %s" % untested
    first_bad = next(((r["k"], r["first_nonfinite"]) for r in steps if r["first_nonfinite"]), None)
    res = dict(prov=prov, arm=arm, K=K, loss=loss, seed=seed, k_div=k_div, diverged=div, k0=k0, window=[k0 + 1, k_div],
               KRT=KL, point_sets=dict(batch="the step's own batch (%d sequences)" % B,
                                       heldout="F1c's held-out sequences ys.XH (%d)" % ys.XH.shape[0]),
               steps=steps, untested_steps=untested, sparse_skipped_steps=sparse, rt_all=RT_ALL, cls=cls,
               arithmetic_check=("first non-finite: %s at step %d" % (first_bad[1], first_bad[0])) if first_bad else "all finite in the window",
               reproduces=not mism, mismatches=mism,
               software_fault=("REPLAY DOES NOT REPRODUCE: a fault in our code (harness, run_muon, data path) is a software bug in "
                               "any class, fixed before results are used") if mism else None,
               fact_line="recorded, classified as above; not evidence about the theory",
               labels=["rho_hat: root-test estimate [truncation: finite K = 24/32]",
                       "the 24->32 change is a self-consistency spread, not an error bound against R",
                       "no error bound against R exists at these points (ACCOUNTS (7))",
                       "(ii) and (iii) need steps known inside R; not assignable with this run's tools (root test only)"],
               flops=flops, seconds=time.time() - T0)
    with open(out + ".tmp", "w") as fh:
        json.dump(res, fh, indent=1)
    os.replace(out + ".tmp", out)
    log("CLASS %s" % cls)
    log("ARITHMETIC %s" % res["arithmetic_check"])
    log("REPRODUCES %s%s" % (res["reproduces"], "" if not mism else " -- " + "; ".join(mism[:5])))
    log("REPLAY DONE flops %.4g [%.0fs] -> %s" % (flops, res["seconds"], out))
    return res


if __name__ == "__main__":
    if len(sys.argv) not in (4, 5):
        print(__doc__)
        sys.exit(2)
    replay(sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4] if len(sys.argv) == 5 else None)
