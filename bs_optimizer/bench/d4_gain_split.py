#!/usr/bin/env python
"""d4_gain_split.py -- D4.u2 Method 2 (bs_optimizer/theory/inbox/D4.u2.md): split Phi_1's A1 - A0 contrast at SOAP's scale c.

    python -u d4_gain_split.py DUMP_DIR [REF_LOG]

DUMP_DIR holds gain_k{150,300,500,550}.pt, results.json and provenance.txt of a `d4_onestep.py onestep` run with YD4DUMP=1.
REF_LOG (default $SCRATCH/hn_logs/node/d4_onestep_ce_r26.log) is the log whose printed Phi_1 batch means the identity check reads.
CPU, float64, no model, no draws: every number comes from the saved arrays.

Phi_1 per batch b and per-tensor gain vector g (theory/THEORY.md Theorem 4.13(1); exact for Phi_1 per realisation; the line of
d4_onestep.py's arm loop):
    Phi_b(g) = -c [(1-g).xd_m + g.xd_b] + 1/2 c^2 [(1-g)^T Gmm (1-g) + 2 g^T Y_b (1-g) + g^T C_b g]
D = minus the batch mean of Phi (a decrease).  A0: g = 0.1.  A1: g = the leave-one-batch-out g*_I of batch b.
(i)   identity: the mean over b of Phi_b at A0 and A1 = the run's saved batch means (1e-6 relative) = REF_LOG's printed values
      (1e-4 relative); a failure is a code fault: nothing else is read, exit 2.
(ii)  k_i = -mean_b[(g_b,i - 0.1) dPhi_b/dg_i at (g_b + 0.1)/2]; sum_i k_i = D(A1) - D(A0) exactly (Phi_b quadratic in g).
(iii) g_u, one gain on all tensors minimising the batch-mean Phi_b: [(X_b - X_m)/c + a - y] / (a - 2y + q), X_m = sum xd_m,
      X_b = batch mean of sum xd_b, a = 1^T Gmm 1, y = 1^T Ybar 1, q = 1^T Cbar 1; delete-one-batch jackknife SE.
(iv)  the contrast with the one-block g*_I (gbar) on every tensor in place of the per-tensor gains.
(v)   the maximiser of the batch-mean D over per-tensor gains (printed only).
Order 1 only; no R; weight-basis stand-ins, oracle quantities, one step.
Exit: 0 done; 2 identity check failed; 3 refusal (input missing or not the run's file).
"""
import hashlib
import json
import math
import os
import re
import sys
import time

if os.environ.get("YDEV", "cpu") != "cpu":
    sys.exit("d4_gain_split.py: CPU only (YDEV=%s)" % os.environ["YDEV"])
import torch  # noqa: E402

STATES = (150, 300, 500, 550)
RULE = (500, 550)                      # the reading rule's states (contract Reading rule)
NSE = 2.0                              # "beyond 2 jackknife SE"
TOL_SAVED, TOL_LOG = 1e-6, 1e-4
F64 = torch.float64
T0 = time.time()


def refuse(msg):
    print("ABORT: d4_gain_split.py: %s" % msg, flush=True)
    sys.exit(3)


def md5f(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def git_head():
    """the commit of the repository holding this file, read from .git (the image has no git binary)"""
    top = os.path.dirname(os.path.realpath(__file__))
    while not os.path.isdir(os.path.join(top, ".git")):
        if os.path.dirname(top) == top:
            return "unavailable"
        top = os.path.dirname(top)
    g = os.path.join(top, ".git")
    try:
        ref = open(os.path.join(g, "HEAD")).read().strip()
        if not ref.startswith("ref: "):
            return ref
        ref = ref[5:]
        if os.path.isfile(os.path.join(g, ref)):
            return open(os.path.join(g, ref)).read().strip()
        for line in open(os.path.join(g, "packed-refs")):
            if line.rstrip().endswith(" " + ref):
                return line.split()[0]
    except OSError:
        pass
    return "unavailable"


def phi_b(d, g):
    """Phi_b(g_b) for every batch b; g is (NB, nT)"""
    c, w = d["c"], 1.0 - g
    lin = w @ d["xd_m"] + (g * d["xd_b"]).sum(1)
    quad = (torch.einsum("bi,ij,bj->b", w, d["Gmm"], w) + 2.0 * torch.einsum("bi,bij,bj->b", g, d["Y"], w)
            + torch.einsum("bi,bij,bj->b", g, d["C"], g))
    return -c * lin + 0.5 * c * c * quad


def grad_b(d, g):
    """dPhi_b/dg at g_b, (NB, nT): -c (xd_b - xd_m) + c^2 [-S_G (1-g) + Y_b (1-g) - Y_b^T g + S_C g], S the symmetric part"""
    c, w = d["c"], 1.0 - g
    SG = 0.5 * (d["Gmm"] + d["Gmm"].T)
    SC = 0.5 * (d["C"] + d["C"].transpose(1, 2))
    q = (-w @ SG + torch.einsum("bij,bj->bi", d["Y"], w) - torch.einsum("bij,bi->bj", d["Y"], g)
         + torch.einsum("bij,bj->bi", SC, g))
    return -c * (d["xd_b"] - d["xd_m"][None, :]) + c * c * q


def g_uniform(c, Xm, Xb, a, yb, qb):
    """(iii) from the batch-mean sums; returns (g_u, the curvature a - 2y + q)"""
    den = a - 2.0 * yb + qb
    return ((Xb - Xm) / c + a - yb) / den, den


def uniform_jack(d):
    c, NB = d["c"], d["xd_b"].shape[0]
    Xm = float(d["xd_m"].sum())
    a = float(d["Gmm"].sum())
    Xb, y, q = d["xd_b"].sum(1), d["Y"].sum((1, 2)), d["C"].sum((1, 2))
    g, den = g_uniform(c, Xm, float(Xb.mean()), a, float(y.mean()), float(q.mean()))
    lX, ly, lq = ((v.sum() - v) / (NB - 1) for v in (Xb, y, q))
    gl, denl = g_uniform(c, Xm, lX, a, ly, lq)
    if not (den > 0 and bool((denl > 0).all())):
        refuse("k=%d: the curvature of Phi_1 along the uniform gain is not positive (%.4g)" % (d["k"], den))
    se = math.sqrt((NB - 1) / NB * float(((gl - gl.mean()) ** 2).sum()))
    return g, se


def log_means(path):
    """{(k, arm): Phi_1 batch mean as printed} for A0 and A1 from a d4_onestep.py log"""
    out, k = {}, None
    head = re.compile(r"\bk=(\d+): real-loss one-step decrease on A\b")
    arm = re.compile(r"^\s+(A0|A1) .*\| Phi_1 change, batch mean (\S+) \|")
    with open(path) as f:
        for line in f:
            m = head.search(line)
            if m:
                k = int(m.group(1))
                continue
            m = arm.match(line)
            if m and k is not None:
                if (k, m.group(1)) in out:
                    refuse("%s prints k=%d %s twice" % (path, k, m.group(1)))
                out[(k, m.group(1))] = float(m.group(2))
    return out


def rel(a, b):
    return abs(a - b) / max(abs(b), 1e-300)


def load(ddir, k, rj):
    path = os.path.join(ddir, "gain_k%d.pt" % k)
    if not os.path.isfile(path):
        refuse("%s is missing" % path)
    want = (rj["states"].get(str(k), {}).get("gain_dump") or {}).get("md5")
    got = md5f(path)
    if want != got:
        refuse("%s md5 %s is not the run's %s" % (path, got, want))
    d = torch.load(path, map_location="cpu", weights_only=True)
    NB, nT = d["xd_b"].shape
    shapes = {"xd_m": (nT,), "Gmm": (nT, nT), "Y": (NB, nT, nT), "C": (NB, nT, nT), "gI_loo": (NB, nT)}
    if d["k"] != k or len(d["names"]) != nT or any(tuple(d[n].shape) != s or d[n].dtype != F64 for n, s in shapes.items()):
        refuse("%s: state, shapes or dtype differ from the dump's form" % path)
    print("input %s md5 %s (k=%d, %d batches, %d tensors, c %.6g, c* %.6g)" % (path, got, k, NB, nT, d["c"], d["cstar"]))
    return d


def main(argv):
    if len(argv) not in (1, 2):
        sys.exit(__doc__)
    ddir = argv[0]
    ref = argv[1] if len(argv) == 2 else os.path.join(os.environ["SCRATCH"], "hn_logs/node/d4_onestep_ce_r26.log")
    torch.set_num_threads(4)
    head = git_head()
    print("d4_gain_split.py md5 %s ; git %s ; torch %s ; dump %s ; reference log %s md5 %s"
          % (md5f(os.path.realpath(__file__)), head, torch.__version__, ddir, ref, md5f(ref) if os.path.isfile(ref) else "-"))
    for f_ in (ref, os.path.join(ddir, "results.json"), os.path.join(ddir, "provenance.txt")):
        if not os.path.isfile(f_):
            refuse("%s is missing" % f_)
    with open(os.path.join(ddir, "provenance.txt")) as f:
        if "D4 OK" not in f.read().split("\n"):
            refuse("the dump run at %s did not end with 'D4 OK'" % ddir)
    rj = json.load(open(os.path.join(ddir, "results.json")))
    data = {k: load(ddir, k, rj) for k in STATES}
    printed = log_means(ref)

    # ---- (i) identity check, all states, before anything is read
    bad = []
    for k in STATES:
        d = data[k]
        g0 = torch.full_like(d["gI_loo"], d["g_A0"])
        for a_, g in (("A0", g0), ("A1", d["gI_loo"])):
            pb = phi_b(d, g)
            mine, saved = float(pb.mean()), d["phi1_mean"][a_]
            r_s, r_b = rel(mine, saved), float((pb - d["phi1_b"][a_]).abs().max()) / max(abs(saved), 1e-300)
            r_l = rel(mine, printed[(k, a_)]) if (k, a_) in printed else None
            print("identity k=%d %s: recomputed %.10g, saved %.10g (rel %.2g; worst batch %.2g), log %s (rel %s)"
                  % (k, a_, mine, saved, r_s, r_b, "%.6g" % printed[(k, a_)] if r_l is not None else "absent",
                     "%.2g" % r_l if r_l is not None else "-"))
            if not (r_s <= TOL_SAVED and r_b <= TOL_SAVED):
                bad.append("k=%d %s saved" % (k, a_))
            if r_l is None or not r_l <= TOL_LOG:
                bad.append("k=%d %s log" % (k, a_))
    if bad:
        print("IDENTITY FAIL (%s): a code fault; nothing is read" % ", ".join(bad), flush=True)
        return 2
    print("IDENTITY OK (saved batch means to %g relative, the log's printed values to %g)" % (TOL_SAVED, TOL_LOG))

    # ---- (ii)-(v)
    res = {}
    for k in STATES:
        d = data[k]
        names, g1 = d["names"], d["gI_loo"]
        g0 = torch.full_like(g1, d["g_A0"])
        D0 = -float(phi_b(d, g0).mean())
        con = -float(phi_b(d, g1).mean()) - D0
        ki = -((g1 - g0) * grad_b(d, 0.5 * (g1 + g0))).mean(0)
        sk = float(ki.sum())
        if not abs(sk - con) <= 1e-9 * max(float(ki.abs().sum()), 1e-300):
            print("IDENTITY FAIL (k=%d: sum k_i %.10g, D(A1) - D(A0) %.10g): a code fault; nothing is read" % (k, sk, con))
            return 2
        gu, se = uniform_jack(d)
        gbar = d["gI_oneblock"]
        conb = -float(phi_b(d, torch.full_like(g1, gbar)).mean()) - D0
        diff = gu - max(d["g_A0"], gbar)
        res[k] = {"diff": diff, "se": se, "same": (con > 0) == (conb > 0), "top": names[int(ki.abs().argmax())]}
        print("\nstate k=%d" % k)
        print("  gu_k%d = %.6g (jackknife SE %.3g over batches)" % (k, gu, se))
        print("  one-block g*_I (gbar) %.6g ; g_u - max(0.1, gbar) %.4g = %.3g SE" % (gbar, diff, diff / se if se > 0 else 0.0))
        print("  D(A1) - D(A0) %.8g (per-tensor gains) ; with gbar on every tensor %.8g ; same sign: %s"
              % (con, conb, "yes" if res[k]["same"] else "no"))
        print("  k_i (sum %.8g; share = k_i / sum): tensor, mean LOO g*_I, k_i, share" % sk)
        gm = g1.mean(0)
        for i in sorted(range(len(names)), key=lambda i: -float(ki[i].abs())):
            print("    %-6s g %.4f  k %.6g  share %s" % (names[i], float(gm[i]), float(ki[i]),
                                                        "%.3f" % (float(ki[i]) / sk) if sk != 0 else "-"))
        print("  largest |k_i|: %s" % res[k]["top"])
        # (v) batch-mean Phi is quadratic: gradient at g plus H (g' - g)
        SG = 0.5 * (d["Gmm"] + d["Gmm"].T)
        Ym, Cm = d["Y"].mean(0), d["C"].mean(0)
        H = d["c"] ** 2 * (SG - Ym - Ym.T + 0.5 * (Cm + Cm.T))
        ev = torch.linalg.eigvalsh(H)
        if float(ev[0]) > 1e-12 * float(ev[-1]):
            zero = torch.zeros_like(g1)
            gstar = torch.linalg.solve(H, -grad_b(d, zero).mean(0))
            gain = -float(phi_b(d, gstar.expand_as(g1)).mean()) - D0
            print("  (v) maximiser of the batch-mean D over per-tensor gains (record; Hessian eigenvalues %.3g .. %.3g): "
                  "D - D(A0) %.8g ; %s" % (float(ev[0]), float(ev[-1]), gain,
                                           ", ".join("%s %.4g" % (n, float(v)) for n, v in zip(names, gstar))))
        else:
            print("  (v) the batch-mean Phi_1 is not positive definite in the gains (eigenvalues %.3g .. %.3g): no maximiser "
                  "printed" % (float(ev[0]), float(ev[-1])))

    # ---- reading rule (contract)
    a_all = all(res[k]["diff"] > NSE * res[k]["se"] for k in RULE)
    b_any = [k for k in RULE if res[k]["diff"] < 0]
    print("\np2 (gbar in place of per-tensor gains keeps the sign at all four states): %s"
          % ("yes" if all(r["same"] for r in res.values()) else "no"))
    print("p3 (head has the largest |k_i| at all four states): %s"
          % ("yes" if all(r["top"] == "head" for r in res.values()) else "no"))
    if a_all:
        print("outcome: A (g_u above max(0.1, gbar) beyond 2 jackknife SE at k = 500 and 550)")
    elif b_any:
        print("outcome: B (g_u below max(0.1, gbar) at k = %s)" % ", ".join(str(k) for k in b_any))
    else:
        print("outcome: neither A nor B (g_u not below max(0.1, gbar) at k = 500, 550, and not above it beyond 2 SE at both)")
    print("labels: 1 seed, CE only, 4 states of one trajectory, preliminary; Phi_1 (order 1) truncation, one step, oracle "
          "quantities, weight-basis stand-ins")
    print("D4U2 SPLIT DONE (%.1f s)" % (time.time() - T0), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
