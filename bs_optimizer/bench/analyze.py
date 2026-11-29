#!/usr/bin/env python
"""Summarise the bso arm runs (bso_slurm/arm*.json). Per loss, one row per arm:
  end       held-out loss / floor, mean of the last 3 evaluations at step 600 (lower is better; 1 is the floor)
  @Fsoap    held-out loss / floor at the flop budget the published-SOAP-settings arm used for its 600 steps
            (linear interpolation in flops; '>' when the arm had not used that many flops... never, arms cost more per step)
  F->soap   flops (in units of SOAP's 600-step budget) to first reach the SOAP arm's end value (inf if never)
  flops     total flops / SOAP's
  state     optimizer state, weight-sized vectors
"""
import glob
import json
import math
import os
import sys

d = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.environ["SCRATCH"], "hn_logs/bso_slurm")
rows = {}
for f in sorted(glob.glob(os.path.join(d, "arm*.json")), key=lambda s: int(s.split("arm")[-1][:-5])):
    J = json.load(open(f))
    loss = "ce" if J["floor"] > 1.5 else "mse"
    for r in J["res"]:
        rows.setdefault(loss, []).append((r, J["floor"]))


def interp(hl, F):
    for (k0, f0, h0), (k1, f1, h1) in zip(hl, hl[1:]):
        if f0 <= F <= f1:
            return h0 + (h1 - h0) * (F - f0) / (f1 - f0)
    return float("nan")


for loss, rs in rows.items():
    ref = [r for r, _ in rs if "lr0" in r["arm"] and len(r["arm"]) == 1][0]
    fl = rs[0][1]
    Fs = ref["hl"][-1][1]
    target = ref["end"] * fl
    print("loss %s ; floor %.4f ; SOAP-settings arm: end %.4f, budget %.3g flops" % (loss, fl, ref["end"], Fs))
    print("%-82s %7s %7s %7s %6s %5s" % ("arm", "end", "@Fsoap", "F->soap", "flops", "state"))
    for r, _ in rs:
        hl = r["hl"]
        if not hl:
            continue
        at = interp(hl, Fs) / fl
        reach = next((f for _, f, h in hl if h <= target), float("inf"))
        lab = " ".join("%s=%s" % kv for kv in r["arm"].items())
        print("%-82s %7.4f %7.4f %7.2f %6.2f %4dP" % (lab[:82], r["end"], at, reach / Fs, hl[-1][1] / Fs, r["mem"]))
    print()
