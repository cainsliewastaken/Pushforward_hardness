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

D4.m1.u1 (bs_optimizer/theory/inbox/D4.m1.u1.md, Method 2): when the dump also holds that task's arrays (Gmx, h_c, e_b, u_b, ...)
the run adds, after the identity check and before any reading, checks (i)-(iv), and after the D4.u2 output the split
g_u = gbar * F_tgt * F_len * F_w * F_cross * F_h * F_batch (T2), sums over tensors, E = batch mean, nu_b = x^_b - m-, A = G~+:
    s = |x~|^2; e = E|nu_b|^2; u = E nu_b.A nu_b; M_f = E (A nu_b)^T G (A nu_b), M_bd its diagonal blocks;
    n = sum_i (Pi x~)_i.(A x~)_i; h = sum_i h_i at scale c; N = sum_i (A nubar)_i.(x_i - c sum_j G_ij (A m-)_j)
    F_tgt = (s/e)/gbar; F_len = u/(c M_bd); F_w = (n/u)/(s/e); F_cross = M_bd/M_f; F_h = (n+h)/n; F_batch = N/(n+h)
with the delete-one-batch jackknife SE of each batch-dependent factor (D-side draw noise is not in it), the needed set S, the
outcome and the PREDICT keys dln_len, len_lead.  A dump without those arrays gives the D4.u2 output alone.
Exit: 0 done; 2 identity check (or a D4.m1.u1 check) failed; 3 refusal (input missing or not the run's file).
"""
import hashlib
import itertools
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
# ---- D4.m1.u1
FACTORS = ("F_tgt", "F_len", "F_w", "F_cross", "F_h", "F_batch")
GROUP = ("F_tgt", "F_len", "F_w")      # the factors outcome B allows in S
BAND = (0.5, 2.0)                      # the decision's factor of 2
DF67_GU = {150: 0.32948, 300: 0.348104, 500: 0.426054, 550: 0.501466}        # knowledge/facts/DF67.md (run d4u2_split)
K_FROM, K_TO = 150, 550
TOL_GU, TOL_PROD, TOL_NH, TOL_GBAR = 1e-4, 1e-9, 1e-6, 1e-10                  # contract checks (i)-(iv)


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


def split_keys(d):
    """D4.m1.u1's arrays: True all present, False none; a partial set is not the run's file"""
    NB, nT = d["xd_b"].shape
    shapes = {"Gmx": (nT, nT), "h_c": (nT,), "n_raw": (nT,), "n_corr": (nT,), "trP_raw": (nT,), "trP": (nT,),
              "trSigma_full": (nT,), "trSigma_loo": (NB, nT), "xAxt": (nT,), "e_b": (NB, nT), "u_b": (NB, nT)}
    have = [n for n in list(shapes) + ["range_resid_xt", "resid_x"] if n in d]
    if not have:
        return False
    if len(have) != len(shapes) + 2 or any(tuple(d[n].shape) != s or d[n].dtype != F64 for n, s in shapes.items()):
        refuse("k=%d: D4.m1.u1's arrays are incomplete or differ from the dump's form" % d["k"])
    return True


def factors(c, gbar, s, e, u, Mbd, Mf, n, h, N):
    return {"F_tgt": (s / e) / gbar, "F_len": u / (c * Mbd), "F_w": (n / u) / (s / e), "F_cross": Mbd / Mf,
            "F_h": (n + h) / n, "F_batch": N / (n + h)}


def split_state(d):
    """the sums of T2 at one state, the six factors, their delete-one-batch jackknife SE and g_u(c*)"""
    c, cs, NB = d["c"], d["cstar"], d["xd_b"].shape[0]
    S = d["C"] - d["Y"] - d["Y"].transpose(1, 2) + d["Gmm"]              # (NB, nT, nT): (A nu_b)_i G_ij (A nu_b)_j
    Xm, a = d["xd_m"].sum(), d["Gmm"].sum()
    Xb, yb = d["xd_b"].sum(1), d["Y"].sum((1, 2))
    per = {"e": d["e_b"].sum(1), "u": d["u_b"].sum(1), "Mbd": torch.diagonal(S, dim1=1, dim2=2).sum(1), "Mf": S.sum((1, 2)),
           "N": (Xb - Xm) - c * (yb - a)}
    m = {k_: v.mean() for k_, v in per.items()}
    loo = {k_: (v.sum() - v) / (NB - 1) for k_, v in per.items()}
    s, n, h = d["trP_raw"].sum(), d["n_raw"].sum(), d["h_c"].sum()
    P = d["trP"].sum()
    gbar, gbar_loo = P / (P + d["trSigma_full"].sum()), P / (P + d["trSigma_loo"].sum(1))
    if not (all(float(m[k_]) > 0 and bool((loo[k_] > 0).all()) for k_ in ("e", "u", "Mbd", "Mf"))
            and float(s) > 0 and float(n) != 0 and float(n + h) != 0 and float(gbar) != 0):
        print("CHECK FAIL (k=%d: e, u, M_bd, M_f or s is not positive, or n, n + h or gbar is zero): a code fault; nothing is "
              "read" % d["k"], flush=True)
        return None
    F = factors(c, gbar, s, m["e"], m["u"], m["Mbd"], m["Mf"], n, h, m["N"])
    Fl = factors(c, gbar_loo, s, loo["e"], loo["u"], loo["Mbd"], loo["Mf"], n, h, loo["N"])
    se = {}
    for k_, v in Fl.items():
        se[k_] = math.sqrt((NB - 1) / NB * float(((v - v.mean()) ** 2).sum())) if v.dim() else None    # F_h: D only
    Ncs = (Xb.mean() - Xm) - cs * (yb.mean() - a)
    return {"F": {k_: float(v) for k_, v in F.items()}, "se": se, "gbar": float(gbar), "n": float(n), "h": float(h),
            "s": float(s), "gu_cstar": float(Ncs / (cs * m["Mf"]))}


def split_checks(data, rj):
    """contract checks (i)-(iv), all states, before any reading; returns {k: split_state} or None on a failure"""
    out, bad = {}, []
    for k in STATES:
        d = data[k]
        p = split_state(d)
        if p is None:
            return None
        gu, p["gu_se"] = uniform_jack(d)
        p["gu"] = gu
        prod = p["gbar"]
        for f_ in FACTORS:
            prod *= p["F"][f_]
        rhs = float(d["xAxt"].sum()) - d["c"] * float(d["Gmx"].sum())
        r_gu = rel(gu, DF67_GU[k]) if k in DF67_GU else None
        r_pr = rel(prod, gu)
        r_nh = rel(float((d["n_raw"] + d["h_c"]).sum()), rhs)
        r_gb = max(rel(p["gbar"], d["gI_oneblock"]), rel(p["gbar"], rj["states"][str(k)]["targets"]["gI_oneblock"]))
        print("check k=%d: (i) g_u %.10g vs DF67 %s ; (ii) product of the factors %.10g (rel %.2g) ; (iii) sum(n_i + h_i) vs "
              "sum x.A x~ - c sum Gmx rel %.2g ; (iv) gbar %.10g vs the run's rel %.2g"
              % (k, gu, ("%.6g (rel %.2g)" % (DF67_GU[k], r_gu)) if r_gu is not None else "not applicable", prod, r_pr, r_nh,
                 p["gbar"], r_gb))
        if r_gu is not None and not r_gu <= TOL_GU:
            bad.append("k=%d (i)" % k)
        for tag, r, tol in (("(ii)", r_pr, TOL_PROD), ("(iii)", r_nh, TOL_NH), ("(iv)", r_gb, TOL_GBAR)):
            if not r <= tol:
                bad.append("k=%d %s" % (k, tag))
        out[k] = p
    if bad:
        print("CHECK FAIL (%s): a code fault; nothing is read" % ", ".join(bad), flush=True)
        return None
    print("CHECKS (i)-(iv) OK", flush=True)
    return out


def set_name(S):
    return "{%s}" % ", ".join(S)


def split_report(data, sp):
    print("\nD4.m1.u1 split: g_u = gbar * F_tgt * F_len * F_w * F_cross * F_h * F_batch (SE: delete-one-batch jackknife; D-side "
          "draw noise is not in it)")
    unread = {}
    for k in STATES:
        p, d = sp[k], data[k]
        nonpos = [f_ for f_ in FACTORS if not p["F"][f_] > 0]
        print("\nstate k=%d: g_u %.6g (SE %.3g) ; gbar %.6g ; g_u/gbar %.6g ; h/n %.6g ; x~ range residual %.3g ; |r_x|/|x| %.3g "
              "; g_u(c*) %.6g at c* %.6g (record)" % (k, p["gu"], p["gu_se"], p["gbar"], p["gu"] / p["gbar"], p["h"] / p["n"],
                                                     d["range_resid_xt"], d["resid_x"], p["gu_cstar"], d["cstar"]))
        for f_ in FACTORS:
            v, se = p["F"][f_], p["se"][f_]
            print("  %-7s %.6g (SE %s) ln %s" % (f_, v, "%.3g" % se if se is not None else "none, D only",
                                                  "%.6g" % math.log(v) if v > 0 else "not formed"))
        if nonpos:
            unread[k] = nonpos
            print("INVESTIGATE: k=%d factor(s) %s <= 0: the additive split of this state is not read" % (k, ", ".join(nonpos)))

    # changes from K_FROM
    ks = [k for k in STATES if k not in unread]
    k0 = K_FROM if K_FROM in STATES else STATES[0]
    k1 = K_TO if K_TO in STATES else STATES[-1]

    def dln(f_, k):
        return math.log(sp[k]["F"][f_] / sp[k0]["F"][f_])

    print("\nchange of ln from k=%d:" % k0)
    for k in STATES:
        if k == k0:
            continue
        if k not in ks or k0 not in ks:
            print("  k=%d: not read (a factor <= 0 at k=%d or k=%d)" % (k, k0, k))
            continue
        print("  k=%d: ln g_u %.6g = ln gbar %.6g ; %s" % (k, math.log(sp[k]["gu"] / sp[k0]["gu"]),
              math.log(sp[k]["gbar"] / sp[k0]["gbar"]), " ; ".join("%s %.6g" % (f_, dln(f_, k)) for f_ in FACTORS)))

    # needed set S: the factors not in S multiply to within BAND at every state
    passing = []
    for r in range(len(FACTORS) + 1):
        for S in itertools.combinations(FACTORS, r):
            prods = [math.prod(sp[k]["F"][f_] for f_ in FACTORS if f_ not in S) for k in STATES]
            if all(BAND[0] <= v <= BAND[1] for v in prods):
                passing.append(S)
    size = min(len(S) for S in passing)                       # S = all six always passes (empty product 1)
    smallest = [S for S in passing if len(S) == size]
    in_group = [S for S in passing if set(S) <= set(GROUP)]
    print("\nneeded set S (the product of the factors not in S lies within [%g, %g] at every state); smallest, size %d: %s"
          % (BAND[0], BAND[1], size, " ; ".join(set_name(S) for S in smallest)))
    print("passing sets within {F_tgt, F_len, F_w} (any size): %s" % (" ; ".join(set_name(S) for S in in_group) or "none"))
    if unread:
        print("note: a factor <= 0 at k = %s; the products above include it" % ", ".join(str(k) for k in unread))
    if size == 0:
        print("INVESTIGATE: S is empty, against the saved data (g_u/gbar outside the band at three states)")
    out = []
    if size and all("F_cross" in S or "F_h" in S for S in smallest):
        out.append("A (F_cross or F_h is in every smallest S%s)"
                   % ("; a passing set within {F_tgt, F_len, F_w} also exists" if in_group else
                      "; no passing set within {F_tgt, F_len, F_w}"))
    if size and any(set(S) <= set(GROUP) for S in smallest):
        out.append("B (a smallest S lies within {F_tgt, F_len, F_w})")
    if size and all("F_batch" in S for S in smallest):
        out.append("F_batch is in every smallest S")
    print("D4.m1.u1 outcome: %s" % (" ; ".join(out) if out else "neither A, B nor the F_batch case"))

    # the opposite trends
    if k0 in ks and k1 in ks:
        ch = {f_: dln(f_, k1) for f_ in FACTORS}
        top = max(FACTORS, key=lambda f_: abs(ch[f_]))
        print("\nlargest |change of ln| from k=%d to %d: %s ; signed changes: %s"
              % (k0, k1, top, ", ".join("%s %.6g" % (f_, ch[f_]) for f_ in FACTORS)))
        print("dln_len = %.10g" % ch["F_len"])
        print("len_lead = %.10g" % (abs(ch["F_len"]) - abs(ch["F_w"])))
    else:
        print("\nthe changes from k=%d to %d are not read (a factor <= 0): dln_len and len_lead are not printed" % (k0, k1))
    print("labels: 1 seed, CE, single-problem, preliminary; 4 states of one trajectory; Phi_1 (order 1) truncation, one step, "
          "oracle quantities, weight-basis stand-ins, SOAP's scale c; D-side draw noise is not in the SE")
    print("D4M1U1 SPLIT DONE (%.1f s)" % (time.time() - T0), flush=True)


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

    # ---- D4.m1.u1: its arrays and checks, before any reading
    has = {k: split_keys(data[k]) for k in STATES}
    if len(set(has.values())) != 1:
        refuse("D4.m1.u1's arrays are in some states' files only")
    sp = None
    if has[STATES[0]]:
        sp = split_checks(data, rj)
        if sp is None:
            return 2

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
    if sp is not None:
        split_report(data, sp)
    else:
        print("no D4.m1.u1 arrays in this dump: the D4.u2 output only")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
