#!/usr/bin/env python
"""a5_line.py -- A5 stage 1 (contract active/inbox/2026-11-29_1800_worker_A5-contract-v2.md).  MEASURE-ONLY.

Runs published SOAP (soap.py unmodified; betas (0.9, 0.95), weight decay 0, precondition frequency 10, rate YLR * (1 - (k-1)/K))
on the training stream of bso.make_pool(K) (copied below, bso.py is not imported), the trajectory of bso.run_soap.  Nothing
measured changes the run.  At every checkpoint k (k % 10 == 5, never a basis-refresh step), with p_old the weights before step k
and d the step taken:
  eta_k     the rate used, YLR * (1 - (k-1)/K)
  s_A       argmin over the grid of L_A(p_old + s d) on fresh set A (1024 sequences); eta_line = s_A * eta_k
  L_B(0), L_B(1), L_B(s_A)          the same line scored on the independent fresh set B (1024 sequences)
  s_B, L_A(s_B), L_A(0), L_A(1)     the mirror choice, for the size of the same-set bias
  hit_A / hit_B  'lo' / 'hi' when the argmin is at an end of the grid (then it is a bound, not a value)
  edge_lin  largest linearised source rate of d on the training batch (series.taylor, order 1): a CROSS-CHECK column only,
            never used in the grid (closed/SUMMARY: the linearised estimate of R is not a cap).
  Every line optimum here is "the real-loss line optimum along SOAP's step (membership in R not checked)"; a stand-in, never best.
Grid: s in {64 * 10^(-3 (1 - i/44)), i = 0..44} plus s = 1 (no cap).  Line losses in float64 on the cast of the float32 state.
Reproduction: held-out loss every YEVAL steps (as bso.run_soap); compared with the F1c json (YREF) for this seed and rate, relative
difference <= 1e-6, else REPRO MISMATCH (exit 5).  Sets A, B: generators 41000+seed, 42000+seed; asserted disjoint from each other,
from the training pool and from the held-out set.
Derived (summary): k_x = first checkpoint from which s_A > 1 at every later checkpoint; G_tail = sum_{k >= k_x} 10 (L_B(1) - L_B(s_A))
[truncation: one step at a time, additive, interpolated over the 10-step gaps]; G_tail_A the same on A (P4 bias); whole-run sums.
Env: YSEED, YLR (0.025), YLOSS (ce), YOUT (output json, required), YREF (F1c json, required), YKSTOP (stop after this step;
default K; smoke runs use a small value, the schedule still uses K).  Usage: a5_line.py K
"""
import hashlib
import json
import math
import os
import sys
import time

import torch

HERE = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, HERE)
for _v in ("YOUT", "YREF"):
    if _v not in os.environ:
        sys.exit("a5_line.py: %s must be set" % _v)
import yardstick_seq as ys  # noqa: E402
import series  # noqa: E402

E, DEV, B, T, O, D, NB = ys.E, ys.DEV, ys.B, ys.T, ys.O, ys.D, ys.NB
T0 = time.time()
F_TOK = NB * (24 * D * D + 4 * T * D) + 2 * D * O          # as bso.py line 49 (forward flops per token)
F_FWD = F_TOK * B * T                                       # one forward pass on a training batch
NSET = 1024
GRID = [64.0 * 10 ** (-3.0 * (1 - i / 44)) for i in range(45)] + [1.0]


def log(*a):
    print("[%8.1fs] " % (time.time() - T0) + " ".join(str(x) for x in a), flush=True)


def md5(path):
    return hashlib.md5(open(path, "rb").read()).hexdigest()


def make_pool(K):                                           # = bso.make_pool (bso.py lines 59-62 at commit 25ae08a)
    ys.gs.manual_seed(555 + 1000 * (ys.SEED - 5))
    ch = [ys.draw(min(1024, K * B - a), ys.gs) for a in range(0, K * B, 1024)]
    return torch.cat([c[0] for c in ch]), torch.cat([c[1] for c in ch])


def keys(x, y):
    """one key per sequence: inputs and targets (for CE the T+1 tokens; for MSE inputs and target bytes)."""
    if ys.LOSS == "ce":
        full = torch.cat([x, y[:, -1:]], 1).cpu().numpy()
        return {r.tobytes() for r in full}
    xs, yb = x.cpu().numpy(), y.float().cpu().numpy()
    return {a.tobytes() + b.tobytes() for a, b in zip(xs, yb)}


def main():
    K = int(sys.argv[1])
    KSTOP = int(E("YKSTOP", str(K)))
    lr = float(E("YLR", "0.025"))
    for f in (os.path.realpath(__file__), ys.__file__, series.__file__):
        log("import md5", md5(f), " ", os.path.realpath(f))
    sys.path.insert(0, os.path.join(os.environ["SCRATCH"], "swin_long24/code/optimizer/bench/third_party/soap"))
    import soap as soapmod
    from soap import SOAP
    log("import md5", md5(soapmod.__file__), " ", os.path.realpath(soapmod.__file__))
    ref = json.load(open(E("YREF", "")))
    arms = [r for r in ref["res"] if r["arm"].get("opt") == "soap" and abs(r["arm"].get("lr0", -1) - lr) < 1e-12]
    if len(arms) != 1:
        sys.exit("a5_line.py: YREF has %d soap arms at rate %g (need 1)" % (len(arms), lr))
    ref_h = {int(k): h for k, _, h in arms[0]["hl"]}
    log("SETTINGS loss=%s seed=%d lr=%g K=%d KSTOP=%d floor %.6f grid %d points [%.3g, %.3g] + 1; set size %d; ref %s md5 %s"
        % (ys.LOSS, ys.SEED, lr, K, KSTOP, ys.FLOOR, len(GRID) - 1, GRID[0], GRID[44], NSET, E("YREF", ""), md5(E("YREF", ""))))

    pool = make_pool(K)
    gA = torch.Generator(device=DEV).manual_seed(41000 + ys.SEED)
    gB = torch.Generator(device=DEV).manual_seed(42000 + ys.SEED)
    XA, YA = ys.draw(NSET, gA)
    XB, YB = ys.draw(NSET, gB)
    kA, kB, kP, kH = keys(XA, YA), keys(XB, YB), keys(*pool), keys(ys.XH, ys.YH)
    shared = dict(AB=len(kA & kB), AP=len(kA & kP), BP=len(kB & kP), AH=len(kA & kH), BH=len(kB & kH))
    log("shared sequences", shared, "| distinct A %d B %d" % (len(kA), len(kB)))
    if any(shared.values()):
        sys.exit("a5_line.py: fresh sets overlap: %s" % shared)

    p = {k: v.clone().requires_grad_(True) for k, v in ys.init(ys.SEED).items()}
    names = list(p.keys())
    opt = SOAP(list(p.values()), lr=lr, betas=(0.9, 0.95), weight_decay=0.0, precondition_frequency=10)
    rows, hl, mism, flops_meas = [], [], [], 0.0
    for k in range(1, KSTOP + 1):
        x, y = pool[0][(k - 1) * B:k * B], pool[1][(k - 1) * B:k * B]
        eta = lr * (1 - (k - 1) / K)
        for g in opt.param_groups:
            g["lr"] = eta
        chk = (k % 10 == 5)
        if chk:
            pold = {kk: v.detach().clone() for kk, v in p.items()}
        opt.zero_grad()
        ys.loss_fn(ys.fwd(p, x), y).backward()
        opt.step()
        if chk:
            tc = time.time()
            with torch.no_grad():
                pd = {kk: v.double() for kk, v in pold.items()}
                dd = {kk: (p[kk].detach() - pold[kk]).double() for kk in names}
                dn = math.sqrt(sum(float((v ** 2).sum()) for v in dd.values()))
                _, e_lin = series.taylor(pd, dd, x, 1)
                LA = lambda s: float(ys.loss_fn(ys.fwd({kk: pd[kk] + s * dd[kk] for kk in names}, XA), YA))
                LB = lambda s: float(ys.loss_fn(ys.fwd({kk: pd[kk] + s * dd[kk] for kk in names}, XB), YB))
                vA = [LA(s) for s in GRID]
                vB = [LB(s) for s in GRID]
                A0, B0 = LA(0.0), LB(0.0)
            iA = min(range(len(GRID)), key=lambda i: vA[i])
            iB = min(range(len(GRID)), key=lambda i: vB[i])
            hit = lambda i: "lo" if i == 0 else ("hi" if i == 44 else "")
            n_ev = 2 * (len(GRID) + 1)
            flops_meas += n_ev * (NSET // B) * F_FWD
            row = dict(k=k, eta=eta, dnorm=dn, edge_lin=e_lin, s_A=GRID[iA], eta_line=GRID[iA] * eta, hit_A=hit(iA),
                       LA0=A0, LA1=vA[45], LA_sA=vA[iA], LA_sB=vA[iB], s_B=GRID[iB], hit_B=hit(iB),
                       LB0=B0, LB1=vB[45], LB_sA=vB[iA], LB_sB=vB[iB], sec=time.time() - tc, n_eval=n_ev)
            rows.append(row)
            log("k=%4d eta %.3e |d| %.3g edge_lin %.4f (cross-check) | s_A %.3g%s eta_line/lr %.3f | B: L1-L(s_A) %+.3e  L0-L1 %+.3e"
                " | s_B %.3g%s | %.2fs" % (k, eta, dn, e_lin, row["s_A"], row["hit_A"], row["eta_line"] / lr,
                                         row["LB1"] - row["LB_sA"], row["LB0"] - row["LB1"], row["s_B"], row["hit_B"], row["sec"]))
        if k % ys.EVAL == 0:
            with torch.no_grad():
                h = ys.held({kk: v.detach() for kk, v in p.items()})
            hl.append((k, h))
            if k in ref_h:
                rel = abs(h - ref_h[k]) / abs(ref_h[k])
                if rel > 1e-6:
                    mism.append((k, h, ref_h[k], rel))
            else:
                mism.append((k, h, None, None))
    # derived
    kx = None
    for i, r in enumerate(rows):
        if all(q["s_A"] > 1 for q in rows[i:]):
            kx = r["k"]
            break
    tail = [r for r in rows if kx is not None and r["k"] >= kx]
    G_tail = sum(10 * (r["LB1"] - r["LB_sA"]) for r in tail)
    G_tail_A = sum(10 * (r["LA1"] - r["LA_sA"]) for r in tail)
    G_all = sum(10 * (r["LB1"] - r["LB_sA"]) for r in rows)
    flops_train = KSTOP * 3 * F_FWD
    summ = dict(seed=ys.SEED, lr=lr, K=K, KSTOP=KSTOP, floor=ys.FLOOR, k_x=kx, G_tail=G_tail, G_tail_over_floor=G_tail / ys.FLOOR,
                G_tail_A=G_tail_A, bias_A_minus_B=G_tail_A - G_tail, G_all_B=G_all, n_checkpoints=len(rows),
                sec_per_checkpoint=(sum(r["sec"] for r in rows) / len(rows)) if rows else None,
                flops_measure=flops_meas, flops_train_fwd_bwd=flops_train, repro_mismatches=mism, wall=time.time() - T0)
    json.dump(dict(summary=summ, rows=rows, held=hl, grid=GRID, shared=shared), open(E("YOUT", ""), "w"))
    log("SUMMARY", json.dumps({kk: v for kk, v in summ.items() if kk != "repro_mismatches"}))
    if mism:
        log("REPRO MISMATCH", mism[:5])
        sys.exit(5)
    log("REPRO OK: %d held-out values match YREF to <= 1e-6" % len(hl))
    log("A5LINE OK")


if __name__ == "__main__":
    main()
