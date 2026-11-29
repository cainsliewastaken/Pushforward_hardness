#!/usr/bin/env python
"""test_oh1.py -- debug checks for oh1.py (seconds, CPU).
  transport   FIX 2 unit check (DESIGN M2 on a model linear in the weights, quadratic loss, exact gradients, exact transport):
              with no reading noise and exact transport the prior mean IS the new gradient, so SOAP's corrected average must
              equal the gradient at every step, whatever the gain.  Prints the worst relative error with the fix and with bugT=1.
  same JSON   FIX 1 identity: the arms in JSON (first: opt=soap, second: oh1 defaults) must have identical held-out curves.
"""
import json
import sys

import torch

if sys.argv[1] == "summary":     # analyze.py's table, reference = the opt=soap arm of each file
    import math
    rs = []
    for f in sys.argv[2:]:        # one table over all files (one arm per file in the full run)
        J = json.load(open(f))
        fl, rs = J["floor"], rs + J["res"]
    ref = [r for r in rs if r["arm"].get("opt") == "soap"][0]
    Fs, target = ref["hl"][-1][1], ref["end"] * fl

    def interp(hl, F):            # held/floor at SOAP's total flops; nan when the arm used fewer flops than that
        for (k0, f0, h0), (k1, f1, h1) in zip(hl, hl[1:]):
            if f0 <= F <= f1:
                return h0 + (h1 - h0) * (F - f0) / (f1 - f0)
        return float("nan")
    print("floor %.4f ; SOAP arm end %.4f at %.3g flops" % (fl, ref["end"], Fs))
    print("%-72s %7s %7s %7s %6s %5s %8s %7s" % ("arm", "end", "@Fsoap", "F->soap", "flops", "state", "s/100st", "capped"))
    for r in rs:
        hl = r["hl"]
        if not hl:
            continue
        reach = next((fx for _, fx, h in hl if h <= target), float("inf"))
        lab = " ".join("%s=%s" % kv for kv in r["arm"].items())
        i = r.get("info", {})
        print("%-72s %7.4f %7.4f %7.2f %6.2f %4dP %8.1f %7s" % (lab[:72], r["end"], interp(hl, Fs) / fl, reach / Fs,
              hl[-1][1] / Fs, r["mem"], 100 * i.get("seconds", math.nan) / max(i.get("steps", 1), 1),
              "%d/%d" % (i.get("capped", 0), i.get("steps", 0))))
    sys.exit(0)

if sys.argv[1] == "same":
    r = json.load(open(sys.argv[2]))["res"]
    a, b = r[0]["hl"], r[1]["hl"]
    diff = max(abs(x[2] - y[2]) for x, y in zip(a, b))
    print("identity: %d vs %d evaluations, max |held diff| = %.3g, end %.6f vs %.6f -> %s" % (
        len(a), len(b), diff, r[0]["end"], r[1]["end"], "IDENTICAL" if diff == 0 and len(a) == len(b) else "DIFFERENT"))
    sys.exit(0 if diff == 0 else 1)

import oh1  # noqa: E402

torch.manual_seed(0)
dev = oh1.DEV
m, n = 12, 7
A = torch.randn(30, m, device=dev)
Bm = torch.randn(n, 9, device=dev)
C = torch.randn(30, 9, device=dev)
c1 = torch.randn(m, device=dev)


def grads(W, b):
    W = W.detach().requires_grad_(True)
    b = b.detach().requires_grad_(True)
    L = 0.5 * ((A @ W @ Bm - C) ** 2).mean() + 0.5 * ((b - c1) ** 2 * torch.arange(1, m + 1, device=dev)).sum()
    return list(torch.autograd.grad(L, [W, b]))


for bug in (0, 1):
    W, b = torch.randn(m, n, device=dev), torch.zeros(m, device=dev)
    a = dict(oh1.ARM0, trans="exact", lr0=0.02, bugT=bug, pf=5)
    opt = oh1.OH1([W, b], a)
    worst, gprev, b1 = [], None, a["b1"]
    for k in range(1, 41):
        g = grads(W, b)
        opt.direction(g, gold=gprev)
        errs = []
        for p, gg in zip([W, b], g):
            st = opt.state[p]
            if st["step"] >= 1:
                mh = opt.project_back(st["exp_avg"], st) / (1 - b1 ** st["step"])
                errs.append(float((mh - gg).norm() / gg.norm()))
        if errs:
            worst.append(max(errs))
        gprev = g
        opt.apply(a["lr0"] * (1 - (k - 1) / 40))
    print("transport bugT=%d: corrected mean vs true gradient, rel. error: step2 %.3g, max over 40 steps %.3g" % (
        bug, worst[1], max(worst)))
