#!/usr/bin/env python
"""a5_f3log.py -- A5 (contract v2, "What is explained already"): reads F3's existing log, computes nothing new on the GPU.
Input: the diag.py JSON (argv[1], e.g. $SCRATCH/hn_logs/bso_diag/ce-soap-0.02.json, md5 c65f843ce928f44068750ac05a96539d).
Prints per checkpoint: decay 1-(k-1)/K, s_line (diag's s_best), eta_line/eta0 = decay * s_line, L0-L1, L0-Lbest, L1-Lbest,
and G = sum over checkpoints k >= 505 of 20 (L1 - Lbest) (diag's checkpoints are 20 steps apart), in nats and / floor.
[truncation: one step at a time, additive, interpolated over the 20-step gaps]; L is scored on the same 1024 sequences that chose
s_line (biased upward).  Usage: python3 a5_f3log.py JSON [K=600] [KFROM=505]
"""
import hashlib
import json
import sys

path = sys.argv[1]
K = int(sys.argv[2]) if len(sys.argv) > 2 else 600
KFROM = int(sys.argv[3]) if len(sys.argv) > 3 else 505
print("input %s md5 %s K %d KFROM %d" % (path, hashlib.md5(open(path, "rb").read()).hexdigest(), K, KFROM))
r = json.load(open(path))
G = 0.0
print("k decay s_line eta_line/eta0 L0-L1 L0-Lbest L1-Lbest")
for row in r["rows"]:
    k = row["k"]
    dec = 1 - (k - 1) / K
    print("%d %.4f %.4g %.4f %.3e %.3e %.3e" % (k, dec, row["s_best"], dec * row["s_best"], row["L0"] - row["L1"],
                                                 row["L0"] - row["Lbest"], row["L1"] - row["Lbest"]))
    if k >= KFROM:
        G += 20 * (row["L1"] - row["Lbest"])
print("G(k>=%d) = %.6f nats = %.6f x floor (floor %.6f)" % (KFROM, G, G / r["floor"], r["floor"]))
