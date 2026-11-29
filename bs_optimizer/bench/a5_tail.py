#!/usr/bin/env python
"""a5_tail.py -- A5 stage 2 (contract active/inbox/2026-11-29_1800_worker_A5-contract-v2.md, "Stage 2").  ORACLE DIAGNOSTIC, not a design.

Published SOAP (soap.py unmodified; betas (0.9, 0.95), weight decay 0, precondition frequency 10, rate YLR * (1 - (k-1)/K)) on the
training stream of bso.make_pool(K) (copied, as in bench/a5_line.py), identical to stage 1 / bso.run_soap for k < k_x.
From k = k_x on (k_x read from the stage-1 json of this seed, YSTAGE1): after each opt.step(), with p_old the weights before the step
and d the step taken, draw a NEW fresh set C of 1024 sequences (one stream, generator 43000+seed), choose
  s_C = argmin over the grid of L_C(p_old + s d)    (grid {64 * 10^(-3 (1 - i/44)), i = 0..44} plus s = 1; no cap; float64)
and set p <- p_old + s_C d.  This equals setting that step's rate to s_C * eta_k: SOAP's state (moments, basis) does not depend on
the rate.  The rate choice uses 32x the batch data, so the result is a CEILING mixing size and information, not a candidate's value.
Every s_C is "the real-loss line optimum along SOAP's step on C (membership in R not checked)".
Reported: end/floor = mean of the last 3 held-out evaluations (every YEVAL steps) / floor, as bso.py / F1c; F1c's tuned end/floor for
this seed and rate (YREF, the rate arm's 'end'); Delta = F1c - stage 2 (positive = the oracle tail ends lower).
Checks: held-out losses at k < k_x match YREF to relative 1e-6 (else REPRO MISMATCH, exit 5); the C sets share no sequence with the
training pool or the held-out set (else exit 4); grid-end hits of s_C are counted (a hit is a bound).
Env: YSEED, YLR (0.025), YLOSS (ce), YOUT (json, required), YREF (F1c json, required), YSTAGE1 (stage-1 json, required unless YKX),
YKX (override k_x: debug only), YKSTOP (stop after this step: debug only; the schedule still uses K).  Usage: a5_tail.py K
"""
import hashlib
import json
import math
import os
import sys
import time

import torch

BENCH = os.path.expanduser("~/Pushforward_hardness/bs_optimizer/bench")
sys.path.insert(0, BENCH)
for _v in ("YOUT", "YREF"):
    if _v not in os.environ:
        sys.exit("a5_tail.py: %s must be set" % _v)
import yardstick_seq as ys  # noqa: E402

E, DEV, B, T, O, D, NB = ys.E, ys.DEV, ys.B, ys.T, ys.O, ys.D, ys.NB
T0 = time.time()
F_TOK = NB * (24 * D * D + 4 * T * D) + 2 * D * O          # as bso.py line 49
F_FWD = F_TOK * B * T
NSET = 1024
GRID = [64.0 * 10 ** (-3.0 * (1 - i / 44)) for i in range(45)] + [1.0]


def log(*a):
    print("[%8.1fs] " % (time.time() - T0) + " ".join(str(x) for x in a), flush=True)


def md5(path):
    return hashlib.md5(open(path, "rb").read()).hexdigest()


def make_pool(K):                                           # = bso.make_pool (bso.py lines 59-62 at commit 25ae08a), as a5_line.py
    ys.gs.manual_seed(555 + 1000 * (ys.SEED - 5))
    ch = [ys.draw(min(1024, K * B - a), ys.gs) for a in range(0, K * B, 1024)]
    return torch.cat([c[0] for c in ch]), torch.cat([c[1] for c in ch])


def keys(x, y):
    if ys.LOSS == "ce":
        return {r.tobytes() for r in torch.cat([x, y[:, -1:]], 1).cpu().numpy()}
    return {a.tobytes() + b.tobytes() for a, b in zip(x.cpu().numpy(), y.float().cpu().numpy())}


def main():
    K = int(sys.argv[1])
    KSTOP = int(E("YKSTOP", str(K)))
    lr = float(E("YLR", "0.025"))
    for f in (os.path.realpath(__file__), ys.__file__):
        log("import md5", md5(f), " ", os.path.realpath(f))
    sys.path.insert(0, os.path.join(os.environ["SCRATCH"], "swin_long24/code/optimizer/bench/third_party/soap"))
    import soap as soapmod
    from soap import SOAP
    log("import md5", md5(soapmod.__file__), " ", os.path.realpath(soapmod.__file__))
    ref = json.load(open(E("YREF", "")))
    arms = [r for r in ref["res"] if r["arm"].get("opt") == "soap" and abs(r["arm"].get("lr0", -1) - lr) < 1e-12]
    if len(arms) != 1:
        sys.exit("a5_tail.py: YREF has %d soap arms at rate %g (need 1)" % (len(arms), lr))
    ref_h = {int(k): h for k, _, h in arms[0]["hl"]}
    ref_end = arms[0]["end"]
    if E("YKX", ""):
        kx, s1 = int(E("YKX", "")), "override YKX (debug)"
    else:
        st1 = json.load(open(E("YSTAGE1", "")))["summary"]
        if st1["seed"] != ys.SEED or abs(st1["lr"] - lr) > 1e-12 or st1["k_x"] is None:
            sys.exit("a5_tail.py: YSTAGE1 does not match seed/rate or has no k_x")
        kx, s1 = int(st1["k_x"]), "%s md5 %s" % (E("YSTAGE1", ""), md5(E("YSTAGE1", "")))
    log("SETTINGS loss=%s seed=%d lr=%g K=%d KSTOP=%d k_x=%d (%s) floor %.6f; F1c end/floor %.6f (%s md5 %s); grid %d points [%.3g, %.3g] + 1"
        % (ys.LOSS, ys.SEED, lr, K, KSTOP, kx, s1, ys.FLOOR, ref_end, E("YREF", ""), md5(E("YREF", "")), 45, GRID[0], GRID[44]))

    pool = make_pool(K)
    kP, kH = keys(*pool), keys(ys.XH, ys.YH)
    gC = torch.Generator(device=DEV).manual_seed(43000 + ys.SEED)
    p = {k: v.clone().requires_grad_(True) for k, v in ys.init(ys.SEED).items()}
    names = list(p.keys())
    opt = SOAP(list(p.values()), lr=lr, betas=(0.9, 0.95), weight_decay=0.0, precondition_frequency=10)
    rows, hl, mism, nshared, ndup, flops_line, flops_draw = [], [], [], 0, 0, 0.0, 0.0
    kC_all = set()
    for k in range(1, KSTOP + 1):
        x, y = pool[0][(k - 1) * B:k * B], pool[1][(k - 1) * B:k * B]
        eta = lr * (1 - (k - 1) / K)
        for g in opt.param_groups:
            g["lr"] = eta
        tail = k >= kx
        if tail:
            pold = {kk: v.detach().clone() for kk, v in p.items()}
        opt.zero_grad()
        ys.loss_fn(ys.fwd(p, x), y).backward()
        opt.step()
        if tail:
            tc = time.time()
            XC, YC = ys.draw(NSET, gC)
            flops_draw += T * (NSET // B) * F_FWD               # teacher forwards of the sampler (bench cost, reported apart)
            kc = keys(XC, YC)
            nshared += len(kc & kP) + len(kc & kH)
            ndup += len(kc & kC_all)
            kC_all |= kc
            with torch.no_grad():
                pd = {kk: v.double() for kk, v in pold.items()}
                dd = {kk: (p[kk].detach() - pold[kk]).double() for kk in names}
                LC = lambda s: float(ys.loss_fn(ys.fwd({kk: pd[kk] + s * dd[kk] for kk in names}, XC), YC))
                vC = [LC(s) for s in GRID]
                C0 = LC(0.0)
                iC = min(range(len(GRID)), key=lambda i: vC[i])
                sC = GRID[iC]
                for kk in names:
                    p[kk].copy_(pold[kk] + sC * (p[kk].detach() - pold[kk]))
            flops_line += (len(GRID) + 1) * (NSET // B) * F_FWD
            hit = "lo" if iC == 0 else ("hi" if iC == 44 else "")
            rows.append(dict(k=k, eta=eta, s_C=sC, eta_C=sC * eta, hit=hit, LC0=C0, LC1=vC[45], LC_sC=vC[iC], sec=time.time() - tc))
            log("k=%4d eta %.3e s_C %.3g%s eta_C/lr %.3f | C: L0-L(s_C) %+.3e  L0-L1 %+.3e | %.2fs"
                % (k, eta, sC, hit, sC * eta / lr, C0 - vC[iC], C0 - vC[45], rows[-1]["sec"]))
        if k % ys.EVAL == 0:
            with torch.no_grad():
                h = ys.held({kk: v.detach() for kk, v in p.items()})
            hl.append((k, h))
            if k < kx:
                if k not in ref_h or abs(h - ref_h[k]) / abs(ref_h[k]) > 1e-6:
                    mism.append((k, h, ref_h.get(k)))
            if not math.isfinite(h):
                break
    end = sum(h for _, h in hl[-3:]) / max(len(hl[-3:]), 1) / ys.FLOOR if hl else float("nan")
    ss = sorted(r["s_C"] for r in rows)
    med = ss[len(ss) // 2] if ss else None
    summ = dict(seed=ys.SEED, lr=lr, K=K, KSTOP=KSTOP, k_x=kx, floor=ys.FLOOR, end_over_floor=end, f1c_end_over_floor=ref_end,
                Delta=ref_end - end, n_tail=len(rows), s_C_median=med, s_C_min=ss[0] if ss else None, s_C_max=ss[-1] if ss else None,
                n_hits=sum(1 for r in rows if r["hit"]), sec_per_tail_step=(sum(r["sec"] for r in rows) / len(rows)) if rows else None,
                flops_train=KSTOP * 3 * F_FWD, flops_line=flops_line, flops_draw=flops_draw, shared_C_with_pool_or_held=nshared,
                dup_within_C=ndup, repro_mismatches=mism, wall=time.time() - T0)
    json.dump(dict(summary=summ, rows=rows, held=hl, grid=GRID), open(E("YOUT", ""), "w"))
    log("SUMMARY", json.dumps({kk: v for kk, v in summ.items() if kk != "repro_mismatches"}))
    if nshared:
        log("FRESH SETS OVERLAP", nshared)
        sys.exit(4)
    if mism:
        log("REPRO MISMATCH", mism[:5])
        sys.exit(5)
    log("REPRO OK: %d held-out values before k_x match YREF to <= 1e-6" % sum(1 for k_, _ in hl if k_ < kx))
    log("A5TAIL OK")


if __name__ == "__main__":
    main()
