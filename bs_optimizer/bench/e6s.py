#!/usr/bin/env python
"""e6s.py -- E6S rev 2 (contract active/inbox/2026-12-14_E6S.md, md5 ed29e98c258df0f1132a7683829880f4): the noise-to-signal ratio
r and the s' term (theory/THEORY.md Proposition 5.10, Theorem 5.7) in the step's own metric, at saved states.  No training step.

  e6s.py ce|mse STATES_ROOT OUT_DIR        (env: YDEV, YLOSS, YSEED=5; STATES_ROOT = $SCRATCH/hn_logs/bso_BESTGAIN)

Per state (loaded by md5), per tensor in SOAP's saved basis Q (Q_L, Q_R):
  P~ v = Q_L (lambda^+ o (Q_L^T v Q_R)) Q_R^T     lambda^ the state's (the one that formed u), pinv tolerance as bestgain_grid.py
  G    Gauss-Newton matrix of the loss on the G set (256 sequences), by jvp; v^T G v = mean over sequences and positions of
       (J v)^T H (J v)  (ce: H = diag p - p p^T ; mse: H = I, as bestgain_grid.py design)
  metrics W: M = P~ G P~ ; P = P~ ; I.  M128 = M on the first half of the G set (a printed record).
  m-   the state's prior memory rotated back to weights ; ghat_b the batch-mean gradient ; delta_bi = g_bi - ghat_b (per sequence)
  batches b: seeds 41000-41007 (32 sequences) ; pool halves A, B: seeds 31049, 31050 (512 each) ; G set: seed 31048 (256).
  Estimators (float64), per state:
    N_W  = mean_b (1/(32 31)) sum_i delta_bi^T W delta_bi                 noise of one 32-sequence reading
    S0_W = g_A^T W g_B ; r0_W = N_W / S0_W                                Proposition 5.10's r
    Sm_W = (g_A - m-)^T W (g_B - m-) ; rm_W = N_W / Sm_W                  noise-to-prior ratio (Theorem 5.7, prior mean m-)
    R_W  = N_W / mean_b (ghat_b - m-)^T W (ghat_b - m-)                   (rm/(1+rm) printed beside it)
    s'   = mean_b (1/(32 31)) sum_i (g_A^T P~ delta_bi)(g_B^T P~ delta_bi) / (g_A^T P~ g_B)^2
  SE: jackknife over the 8 batches and jackknife over 8 matched chunks of 64 pool sequences, added in quadrature (G-set error
  not included).  A signal below 2 SE is not read; the lower bound N/(S + 2 SE) is printed.
  Integrity per state: the training batch of step k (rows (k-1)32..k32 of bso.make_pool(600), TF32 on as the save run) gives
  nu^ = P(g) - m- ; max|nu^ - nu| / max|nu| <= 1e-5 per tensor, else 'NU CHECK FAIL' (skipped, and labelled, in the CPU smoke).
  TF32 is off for everything else.
Labels: 1 seed, one synthetic problem per loss, preliminary; order 1, one step; states on OH1 v4 design trajectories (not on a
published SOAP trajectory).  b* is a record only (one-mode).
Pass markers: 'E6S DONE', 'E6S OK' (smoke: 'E6S SMOKE OK').  Stop markers: 'STATE MD5 MISMATCH', 'NU CHECK FAIL', 'OVERLAP',
'INVESTIGATE' (exit 8), 'NONFINITE'.
E6S_SMOKE=1 (CPU wrapper smoke only, GATE unset): 1 state, 2 batches of 8, pools of 32, G set of 16; no nu check.
"""
import hashlib
import json
import math
import os
import sys
import time

import torch
from torch.func import grad, jvp, vmap

F64 = torch.float64
SEEDS_B = list(range(41000, 41008))
SEED_A, SEED_BB, SEED_G, KPOOL, NCH = 31049, 31050, 31048, 600, 8
C0 = (0.38, 0.49)                                    # c_0 of Theorem 5.7, THEORY 5.11b (records only)
NUTOL, KSE, SPMAX = 1e-5, 2.0, 0.1
WS = ("M", "P", "I", "M128")
WNAME = {"M": "M=P~GP~", "P": "P~", "I": "I", "M128": "M on half the G set"}
STATES = {
    "ce": [("a1k60", "states_ce/a1/state_k60.pt", 60, "68035a056ae92f34cad4a7cdae2b02a1"),
           ("a1k100", "states_ce/a1/state_k100.pt", 100, "d6130093471b1bd96ba3f732da5674d7"),
           ("a1k300", "states_ce/a1/state_k300.pt", 300, "a0c09d810c13beae23e1c70cf1abaaab"),
           ("a2k60", "states_ce/a2/state_k60.pt", 60, "c8c9f7ab9951922186bd94518a6b80ce"),
           ("a2k100", "states_ce/a2/state_k100.pt", 100, "23636c3f2788f5d5cef367d36bfaff24")],
    "mse": [("k100", "states_mse/state_k100.pt", 100, "95b5fd92066f2b96dbb299c59090e35a"),
            ("k300", "states_mse/state_k300.pt", 300, "95fad7bd5d810257b7ee28a0bfc5522e")],
}


def md5f(path):
    with open(path, "rb") as fh:
        return hashlib.md5(fh.read()).hexdigest()


def stop(msg, code=8):
    print(msg, flush=True)
    sys.exit(code)


def set_tf32(on):
    """TF32 on or off through the precision API (the legacy flags alone leave a mixed state torch refuses to report)"""
    torch.set_float32_matmul_precision("high" if on else "highest")
    torch.backends.cudnn.allow_tf32 = bool(on)


def check_finite(obj, what):
    """every stored term finite, else stop (never a hidden non-finite value)"""
    bad = 0
    def walk(o):
        nonlocal bad
        if torch.is_tensor(o):
            bad += int((~torch.isfinite(o)).sum())
        elif isinstance(o, dict):
            for v in o.values():
                walk(v)
        elif isinstance(o, (list, tuple)):
            for v in o:
                walk(v)
        elif isinstance(o, float):
            bad += int(not math.isfinite(o))
    walk(obj)
    if bad:
        stop("NONFINITE %d value(s) in %s\nINVESTIGATE: non-finite %s: STOP" % (bad, what, what))


# ---------------------------------------------------------------- operators
def proj(X, Q):
    """SOAP's project on X (..., *shape): Q_L^T X Q_R for a matrix with both factors; identity where SOAP keeps none (1-D)"""
    if len(Q) == 2 and len(Q[0]) > 0 and len(Q[1]) > 0:
        return torch.einsum("pa,...pd,db->...ab", Q[0], X, Q[1])
    if all(len(q) == 0 for q in Q):
        return X
    raise ValueError("unexpected SOAP basis (%d factors)" % len(Q))


def back(X, Q):
    """SOAP's project_back: Q_L X Q_R^T"""
    if len(Q) == 2 and len(Q[0]) > 0 and len(Q[1]) > 0:
        return torch.einsum("ap,...pq,bq->...ab", Q[0], X, Q[1])
    if all(len(q) == 0 for q in Q):
        return X
    raise ValueError("unexpected SOAP basis (%d factors)" % len(Q))


def pinv_of(lam, shape):
    """the step's pseudo-inverse (bestgain_grid.py): tolerance max(shape) eps max(lambda) in lambda's own dtype"""
    tol = max(shape) * torch.finfo(lam.dtype).eps * float(lam.max())
    return torch.where(lam > tol, 1 / lam.double().clamp_min(1e-300), torch.zeros_like(lam, dtype=F64))


class Op:
    """P~ of one state, float64.  Vector sets are dicts name -> (k, *shape)."""
    def __init__(self, names, Q, pinv):
        self.names = names
        self.Q = {n: [q.double() if torch.is_tensor(q) else q for q in Q[n]] for n in names}
        self.pinv = {n: pinv[n].double() for n in names}
        sizes = [self.pinv[n].numel() for n in names]
        off = [0]
        for s in sizes:
            off.append(off[-1] + s)
        self.slices = [slice(off[i], off[i + 1]) for i in range(len(names))]

    def flat(self, V):
        return torch.cat([V[n].reshape(V[n].shape[0], -1) for n in self.names], 1)

    def prep(self, V):
        """(k, P): sqrt(lambda^+) o (Q^T v), so that v^T P~ w is a plain dot"""
        return torch.cat([(self.pinv[n].sqrt() * proj(V[n], self.Q[n])).reshape(V[n].shape[0], -1) for n in self.names], 1)

    def apply(self, V):
        """P~ v as weight vectors"""
        return {n: back(self.pinv[n] * proj(V[n], self.Q[n]), self.Q[n]) for n in self.names}


def gn_rows(fwd, th, x, op, V, loss, p=None):
    """(k, n_seq, T*O): H^(1/2) J P~ v for every v of V, so that v^T M w = mean over sequences of sum(r_v r_w) / T"""
    PV = op.apply(V)
    k = next(iter(PV.values())).shape[0]
    rows = []
    for i in range(k):
        z, dz = jvp(lambda q: fwd(q, x), (th,), ({n: PV[n][i] for n in op.names},))
        if loss == "ce":
            if p is None:
                p = torch.softmax(z.detach(), -1)
            dz = p.sqrt() * (dz - (p * dz).sum(-1, keepdim=True))
        rows.append(dz.detach().reshape(dz.shape[0], -1))
    return torch.stack(rows)


# ---------------------------------------------------------------- the terms of one state
def collect(op, fwd, th, xG, loss, T, gA, gB, m, per_seq):
    """gA, gB: chunk-mean gradients (8, *shape) of the two pool halves; m: prior memory (1, *shape); per_seq: a callable b ->
    per-sequence gradients of batch b (B, *shape).  Returns every per-batch and per-chunk term (cpu float64)."""
    NB = per_seq.nb
    n2 = xG.shape[0] // 2
    n = xG.shape[0]

    def reps(V):
        out = {"P": op.prep(V), "I": op.flat(V)}
        out["M"] = gn_rows(fwd, th, xG, op, V, loss)
        return out

    def cross(a, b, W):
        """(ka, kb) form matrix of two rep sets"""
        if W in ("P", "I"):
            return a[W] @ b[W].T
        R1, R2 = a["M"], b["M"]
        if W == "M128":
            R1, R2 = R1[:, :n2], R2[:, :n2]
        return torch.einsum("asj,bsj->ab", R1, R2) / (R1.shape[1] * T)

    def diag(a, W):
        """(k,) quadratic form of each vector of a rep set"""
        if W in ("P", "I"):
            return (a[W] ** 2).sum(1)
        R = a["M"] if W == "M" else a["M"][:, :n2]
        return (R ** 2).sum((1, 2)) / (R.shape[1] * T)

    ra, rb, rm = reps(gA), reps(gB), reps(m)
    t = dict(cross={W: cross(ra, rb, W).cpu() for W in WS},
             am={W: cross(ra, rm, W)[:, 0].cpu() for W in WS},
             bm={W: cross(rb, rm, W)[:, 0].cpu() for W in WS},
             mm={W: float(cross(rm, rm, W)[0, 0]) for W in WS},
             noise={W: torch.zeros(NB, dtype=F64) for W in WS},
             innov={W: torch.zeros(NB, dtype=F64) for W in WS},
             sp=torch.zeros(len(ra["P"]), len(rb["P"]), NB, dtype=F64))
    nt = len(op.slices)
    t["t_cross"] = torch.stack([ra["P"][:, s] @ rb["P"][:, s].T for s in op.slices]).cpu()
    t["t_am"] = torch.stack([ra["P"][:, s] @ rm["P"][0, s] for s in op.slices]).cpu()
    t["t_bm"] = torch.stack([rb["P"][:, s] @ rm["P"][0, s] for s in op.slices]).cpu()
    t["t_mm"] = torch.stack([(rm["P"][0, s] ** 2).sum() for s in op.slices]).cpu()
    t["t_noise"] = torch.zeros(NB, nt, dtype=F64)
    for b in range(NB):
        G = per_seq(b)
        B = next(iter(G.values())).shape[0]
        gbar = {nm: G[nm].mean(0, keepdim=True) for nm in op.names}
        d = {nm: G[nm] - gbar[nm] for nm in op.names}
        rg = reps(gbar)
        rd = reps(d)
        c = 1.0 / (B * (B - 1))
        for W in WS:
            t["noise"][W][b] = float(diag(rd, W).sum()) * c
            diff = {kk: rg[kk] - rm[kk] for kk in rg}
            t["innov"][W][b] = float(diag(diff, W)[0])
        t["t_noise"][b] = torch.stack([(rd["P"][:, s] ** 2).sum() * c for s in op.slices]).cpu()
        a_ = ra["P"] @ rd["P"].T                                    # (chunks, B): g_A^T P~ delta_bi
        b_ = rb["P"] @ rd["P"].T
        t["sp"][:, :, b] = ((a_ @ b_.T) * c).cpu()
    return t


class PerSeq:
    def __init__(self, nb, fn):
        self.nb, self.fn = nb, fn

    def __call__(self, b):
        return self.fn(b)


# ---------------------------------------------------------------- statistics
def jk(f, nb, nc):
    """value on everything, and the SE: jackknife over batches (noise side) and over matched pool chunks (signal side)"""
    B, C = list(range(nb)), list(range(nc))
    full = f(B, C)
    var = 0.0
    for n, leave in ((nb, lambda i: ([x for x in B if x != i], C)), (nc, lambda i: (B, [x for x in C if x != i]))):
        v = torch.tensor([f(*leave(i)) for i in range(n)], dtype=F64)
        var += float((n - 1) / n * ((v - v.mean()) ** 2).sum())
    return full, math.sqrt(var)


def sig(cr, am, bm, mm, C):
    """(S0, Sm) on the pool chunks C"""
    s0 = float(cr[C][:, C].mean())
    return s0, s0 - float(am[C].mean()) - float(bm[C].mean()) + mm


def ratio_read(N_f, S_f, nb, nc):
    """signal S with SE; the ratio N/S if S >= 2 SE (and > 0), else the lower bound N/(S + 2 SE)"""
    S, se_S = jk(S_f, nb, nc)
    N, se_N = jk(N_f, nb, nc)
    out = dict(S=S, se_S=se_S, N=N, se_N=se_N, resolved=bool(S > 0 and S >= KSE * se_S))
    if out["resolved"]:
        out["r"], out["se_r"] = jk(lambda B, C: N_f(B, C) / S_f(B, C), nb, nc)
    else:
        out["lower"] = N / (S + KSE * se_S) if S + KSE * se_S > 0 else None
    return out


def stats(t):
    nb, nc = t["noise"]["M"].shape[0], t["cross"]["M"].shape[0]
    res = {}

    def fN(W):
        return lambda B, C: float(t["noise"][W][B].mean())

    def fS(W, i):
        return lambda B, C: sig(t["cross"][W], t["am"][W], t["bm"][W], t["mm"][W], C)[i]

    def fR(W):
        return lambda B, C: float(t["noise"][W][B].mean()) / float(t["innov"][W][B].mean())

    for W in WS:
        d = dict(r0=ratio_read(fN(W), fS(W, 0), nb, nc), rm=ratio_read(fN(W), fS(W, 1), nb, nc))
        d["R"], d["se_R"] = jk(fR(W), nb, nc)
        if d["rm"]["resolved"]:
            f_rm = lambda B, C, W=W: fN(W)(B, C) / fS(W, 1)(B, C)
            d["R_from_rm"] = d["rm"]["r"] / (1 + d["rm"]["r"])
            d["R_diff"], d["se_R_diff"] = jk(lambda B, C: fR(W)(B, C) - f_rm(B, C) / (1 + f_rm(B, C)), nb, nc)
        res[W] = d
    # ratios of rm against the step's metric (reading rules 1 and 2), jackknifed jointly
    for W in ("P", "I"):
        if res[W]["rm"]["resolved"] and res["M"]["rm"]["resolved"]:
            v, se = jk(lambda B, C, W=W: (fN(W)(B, C) / fS(W, 1)(B, C)) / (fN("M")(B, C) / fS("M", 1)(B, C)), nb, nc)
            res["rm_%s_over_M" % W] = dict(v=v, se=se)
    if res["P"]["r0"]["resolved"] and res["M"]["r0"]["resolved"]:
        v, se = jk(lambda B, C: fN("M")(B, C) / fS("M", 0)(B, C) - fN("P")(B, C) / fS("P", 0)(B, C), nb, nc)
        res["r0_M_minus_P"] = dict(v=v, se=se)
    # s'
    den = lambda B, C: sig(t["cross"]["P"], t["am"]["P"], t["bm"]["P"], t["mm"]["P"], C)[0]
    D, se_D = jk(den, nb, nc)
    sp = dict(den=D, se_den=se_D, resolved=bool(D > 0 and D >= KSE * se_D))
    if sp["resolved"]:
        sp["v"], sp["se"] = jk(lambda B, C: float(t["sp"][C][:, C][:, :, B].mean()) / den(B, C) ** 2, nb, nc)
        if res["M"]["r0"]["resolved"]:
            sp["over_r0"] = sp["v"] / res["M"]["r0"]["r"]
    res["sprime"] = sp
    # per tensor, W = P~
    pt = []
    for i in range(t["t_cross"].shape[0]):
        N_f = lambda B, C, i=i: float(t["t_noise"][B, i].mean())
        S0_f = lambda B, C, i=i: sig(t["t_cross"][i], t["t_am"][i], t["t_bm"][i], float(t["t_mm"][i]), C)[0]
        Sm_f = lambda B, C, i=i: sig(t["t_cross"][i], t["t_am"][i], t["t_bm"][i], float(t["t_mm"][i]), C)[1]
        pt.append(dict(r0=ratio_read(N_f, S0_f, nb, nc), rm=ratio_read(N_f, Sm_f, nb, nc)))
    res["per_tensor"] = pt
    # records: b* (one-mode) in 32-sequence batches
    if res["M"]["rm"]["resolved"]:
        r, A_S = res["M"]["rm"]["r"], t["mm"]["M"] / res["M"]["rm"]["S"]
        bst = {}
        for c0 in C0:
            bst["%.2f" % c0] = dict(A0=math.sqrt(r * c0),
                                    A=0.0 if A_S * r >= c0 else (-A_S * r + math.sqrt(r * ((1 + A_S) * c0 - A_S * r))) / (1 + A_S))
        res["bstar"] = dict(A_over_Sm=A_S, b=bst)
    return res


def rule_ratio(rows, agree_text, differ_text):
    """reading rules 1 and 2: rows = (state, ratio, se) over the states where both rm are resolved"""
    if len(rows) < 2:
        return "not read (%d resolved state(s), fewer than two)" % len(rows)
    if any(v - KSE * s > 2 or v + KSE * s < 0.5 for _, v, s in rows):
        return differ_text
    if all(0.5 <= v <= 2 for _, v, _ in rows):
        wide = [n for n, v, s in rows if v - KSE * s < 0.5 or v + KSE * s > 2]
        return agree_text + (" (point estimates; ratio +- 2 SE leaves [1/2, 2] at %s)" % ", ".join(wide) if wide else "")
    return "unresolved"


def rule_sprime(rows):
    """reading rule 3: rows = (state, s', se) over the states where s' is read"""
    if len(rows) < 2:
        return "not read (%d resolved state(s), fewer than two)" % len(rows)
    if any(v - KSE * s > SPMAX for _, v, s in rows):
        return "DERIV keeps the factor (1 + s'/K) [truncation: ratio of expectations]"
    if all(v + KSE * s < SPMAX for _, v, s in rows):
        return "cite C/(1+r/K) at the oracle scale [truncation: ratio of expectations]"
    return "unresolved"


def fmt_ratio(d):
    if d["resolved"]:
        return "%.4g (SE %.2g)" % (d["r"], d["se_r"])
    return "signal not resolved (S %.3g, SE %.2g; lower bound %s)" % (
        d["S"], d["se_S"], "none positive" if d["lower"] is None else "%.4g" % d["lower"])


def report(tag, res, ghat, names):
    print("STATE %s reading (N noise of one 32-sequence reading; r0 = N/signal; rm = N/signal about the prior)" % tag)
    for W in WS:
        d = res[W]
        print("  W %-20s : N %.5g ; r0 = %s ; rm = %s ; R_W %.4g (SE %.2g)%s" % (
            WNAME[W], d["r0"]["N"], fmt_ratio(d["r0"]), fmt_ratio(d["rm"]), d["R"], d["se_R"],
            " ; rm/(1+rm) %.4g, difference %.3g (SE %.2g)" % (d["R_from_rm"], d["R_diff"], d["se_R_diff"]) if "R_diff" in d else ""))
    for k_ in ("rm_P_over_M", "rm_I_over_M", "r0_M_minus_P"):
        if k_ in res:
            print("  %s : %.4g (SE %.2g)" % (k_.replace("_", " "), res[k_]["v"], res[k_]["se"]))
    sp = res["sprime"]
    if sp["resolved"]:
        print("  s' %.5g (SE %.2g) ; g_A^T P~ g_B %.4g (SE %.2g)%s" % (
            sp["v"], sp["se"], sp["den"], sp["se_den"], " ; s'/r0_M %.4g" % sp["over_r0"] if "over_r0" in sp else ""))
    else:
        print("  s' not read: signal g_A^T P~ g_B not resolved (%.4g, SE %.2g)" % (sp["den"], sp["se_den"]))
    if "bstar" in res:
        bs = res["bstar"]
        print("  record b* [one-mode; 32-sequence batches] : A_M/Sm_M %.4g ; %s" % (bs["A_over_Sm"], " ; ".join(
            "c0 %s: %.4g with A=0, %.4g with A" % (c, v["A0"], v["A"]) for c, v in bs["b"].items())))
    print("  per tensor (W = P~): name r0 rm ghat-gain")
    for nm, d in zip(names, res["per_tensor"]):
        a, b = d["r0"], d["rm"]
        print("    %-7s %-24s %-24s %.4f" % (nm, "%.4g (SE %.2g)" % (a["r"], a["se_r"]) if a["resolved"] else "not resolved",
                                             "%.4g (SE %.2g)" % (b["r"], b["se_r"]) if b["resolved"] else "not resolved", ghat[nm]))
    # the scored keys: the value directly follows its key, one line each
    print("E6SKEY RW_P %s = %.6g" % (tag, res["P"]["R"]))
    if res["P"]["rm"]["resolved"]:
        print("E6SKEY rm_P %s = %.6g" % (tag, res["P"]["rm"]["r"]))
    else:
        print("E6SKEY rm_P %s not read: signal not resolved" % tag)
    sys.stdout.flush()


# ---------------------------------------------------------------- main
def main():
    if len(sys.argv) != 4 or sys.argv[1] not in STATES:
        sys.exit(__doc__)
    mode, root, odir = sys.argv[1], sys.argv[2], sys.argv[3]
    smoke = os.environ.get("E6S_SMOKE", "") == "1"
    import oh1
    ys, bso = oh1.ys, oh1.bso
    DEV, LOSS, B = oh1.DEV, oh1.LOSS, oh1.B
    if smoke and (DEV != "cpu" or os.environ.get("GATE")):
        sys.exit("e6s.py: STOP: E6S_SMOKE=1 is for the CPU wrapper smoke only (YDEV=cpu, GATE unset)")
    if LOSS != mode or ys.SEED != 5 or B != 32:
        sys.exit("e6s.py: STOP: needs YLOSS=%s YSEED=5 YB=32 (got %s %d %d)" % (mode, LOSS, ys.SEED, B))
    out = os.path.join(odir, "e6s_%s.json" % mode)
    if os.path.exists(out):
        sys.exit("e6s.py: STOP: %s exists; never overwritten" % out)
    os.makedirs(odir, exist_ok=True)
    t0 = time.time()
    nb, bsz, npool, ng = (2, 8, 32, 16) if smoke else (8, 32, 512, 256)
    states = [s for s in STATES[mode] if not smoke or s[2] == 100][:1 if smoke else None]
    print("PROVENANCE e6s.py md5 %s ; oh1.py md5 %s ; bso.py md5 %s ; yardstick_seq.py md5 %s ; loss %s ; smoke %s" % (
        md5f(os.path.abspath(__file__)), md5f(oh1.__file__), md5f(bso.__file__), md5f(ys.__file__), mode, smoke), flush=True)
    for tag, rel, k, want in states:                      # every md5 before any work
        f = os.path.join(root, rel)
        got = md5f(f) if os.path.exists(f) else "missing"
        if got != want:
            stop("STATE MD5 MISMATCH: %s is %s, want %s\nINVESTIGATE: STOP" % (f, got, want))
        print("STATE %s %s md5 %s OK" % (tag, rel, got))
    # the training pool under the save run's TF32 flags; TF32 off for everything after
    set_tf32(True)
    with bso.tf32_set(True):
        print("TF32 at the training pool draw and the nu check: %s" % bso.tf32_flags())
        pool = bso.make_pool(KPOOL)
    print("POOL training pool K %d md5 %s (input tokens)" % (KPOOL, bso.pool_md5(pool)))
    set_tf32(False)
    print("TF32 after: %s" % bso.tf32_flags())
    # the sets
    draw = lambda n, seed: ys.draw(n, torch.Generator(device=DEV).manual_seed(seed))
    bats = [draw(bsz, s) for s in SEEDS_B[:nb]]
    xA, yA = draw(npool, SEED_A)
    xB, yB = draw(npool, SEED_BB)
    xG = draw(ng, SEED_G)[0]
    hashes = {"b%d" % SEEDS_B[j]: oh1.seq_hashes(bats[j][0]) for j in range(nb)}
    hashes.update(poolA=oh1.seq_hashes(xA), poolB=oh1.seq_hashes(xB), gset=oh1.seq_hashes(xG), train=oh1.seq_hashes(pool[0]))
    sets = {kk: set(v) for kk, v in hashes.items()}
    print("SETS %d batches x %d (seeds %d..%d) ; pool halves %d (seeds %d, %d) ; G set %d (seed %d) ; duplicates within a set: %s" % (
        nb, bsz, SEEDS_B[0], SEEDS_B[nb - 1], npool, SEED_A, SEED_BB, ng, SEED_G,
        {kk: len(hashes[kk]) - len(sets[kk]) for kk in hashes if len(hashes[kk]) != len(sets[kk])} or "none"), flush=True)

    sopt = oh1.SOAP([torch.zeros(1, device=DEV, requires_grad=True)])     # only for SOAP's own project (nu check)
    record = dict(mode=mode, smoke=smoke, seeds=dict(batches=SEEDS_B[:nb], A=SEED_A, B=SEED_BB, G=SEED_G), states={})
    allres = {}
    for tag, rel, k, want in states:
        ts = time.time()
        S = torch.load(os.path.join(root, rel), map_location="cpu", weights_only=False)
        names, TT = S["names"], S["tens"]
        arm = dict(oh1.ARM0, **S["arm"])
        if (S["loss"], S["seed"], S["k"]) != (mode, ys.SEED, k) or arm["prec"] != "gn" or names != list(ys.init(ys.SEED).keys()) \
                or set(TT) != set(names):
            stop("INVESTIGATE: state %s is not the expected object (loss %s seed %s k %s, prec %s): STOP" % (
                tag, S["loss"], S["seed"], S["k"], arm["prec"]))
        hx = set(S["xsep_hashes"])
        allsets = dict(sets, xsep=hx)
        keys = list(allsets)
        ov = {"%s&%s" % (keys[i], keys[j]): len(allsets[keys[i]] & allsets[keys[j]])
              for i in range(len(keys)) for j in range(i + 1, len(keys)) if allsets[keys[i]] & allsets[keys[j]]}
        if ov:
            stop("OVERLAP at state %s: %s\nINVESTIGATE: STOP" % (tag, ov))
        print("STATE %s : shared sequences among the sets, the state's xsep and the training pool: 0 (%d sets)" % (tag, len(keys)))
        th = {n: S["theta"][n].to(DEV) for n in names}
        Q = {n: [q.to(DEV) if torch.is_tensor(q) else q for q in TT[n]["Q"]] for n in names}
        mm = {n: TT[n]["m_minus"].to(DEV) for n in names}
        nu = {n: TT[n]["nu"].to(DEV) for n in names}
        lam = {n: TT[n]["lam"].to(DEV) for n in names}
        ghat = {n: float(TT[n]["g"]) for n in names}
        # integrity: nu from step k's training batch, computed as oh1.py does (two half means)
        set_tf32(True)
        with bso.tf32_set(True):
            x, y = pool[0][(k - 1) * B:k * B], pool[1][(k - 1) * B:k * B]
            q = [th[n].detach().requires_grad_(True) for n in names]
            qd = dict(zip(names, q))
            gh = [torch.autograd.grad(ys.loss_fn(ys.fwd(qd, xh), yh), q)
                  for xh, yh in ((x[:B // 2], y[:B // 2]), (x[B // 2:], y[B // 2:]))]
            worst, wname, urel = 0.0, "-", 0.0
            for i, n in enumerate(names):
                g = 0.5 * (gh[0][i] + gh[1][i])
                nuh = sopt.project(g, {"Q": Q[n]}) - mm[n]
                e = float((nuh - nu[n]).abs().max()) / max(float(nu[n].abs().max()), 1e-300)
                check_finite(e, "nu check %s %s" % (tag, n))
                if e >= worst:
                    worst, wname = e, n
                # record: the step's u formula on the saved nu against the taken u, in the step's arithmetic
                pinv32 = pinv_of(lam[n], th[n].shape).to(lam[n].dtype)
                u = sopt.project_back(-(pinv32 * (mm[n] + ghat[n] * nu[n])), {"Q": Q[n]})
                ut = TT[n]["u_taken"].to(DEV)
                urel = max(urel, float((u - ut).abs().max()) / max(float(ut.abs().max()), 1e-300))
        del gh, q, qd
        set_tf32(False)
        if smoke:
            print("NU CHECK NOT DONE (cpu smoke)")
        elif worst > NUTOL:
            stop("NU CHECK FAIL at state %s: max|nu^ - nu|/max|nu| = %.3g (%s) > %g\nINVESTIGATE: STOP" % (tag, worst, wname, NUTOL))
        else:
            print("NU CHECK OK state %s : worst max|nu^ - nu|/max|nu| %.3g (%s) <= %g" % (tag, worst, wname, NUTOL))
            print("  record: step's u from the saved m- + ghat nu against the taken u, max relative difference %.3g" % urel)
        # float64 from here on
        th64 = {n: th[n].double() for n in names}
        op = Op(names, Q, {n: pinv_of(lam[n], th[n].shape) for n in names})
        m = {n: back(mm[n].double(), op.Q[n])[None] for n in names}
        fq = lambda p_, xi, yi: ys.loss_fn(ys.fwd(p_, xi[None]), yi[None])

        def per_seq(b, bats=bats, th64=th64):
            xb, yb = bats[b]
            G = vmap(grad(fq), in_dims=(None, 0, 0))(th64, xb, yb)
            return {n: G[n].detach() for n in names}

        def chunks(x_, y_):
            sz = x_.shape[0] // NCH
            acc = []
            for c in range(NCH):
                p_ = {n: th64[n].detach().requires_grad_(True) for n in names}
                gr = torch.autograd.grad(ys.loss_fn(ys.fwd(p_, x_[c * sz:(c + 1) * sz]), y_[c * sz:(c + 1) * sz]),
                                         [p_[n] for n in names])
                acc.append(gr)
            return {n: torch.stack([a[i] for a in acc]) for i, n in enumerate(names)}

        terms = collect(op, ys.fwd, th64, xG, mode, oh1.T, chunks(xA, yA), chunks(xB, yB), m, PerSeq(nb, per_seq))
        check_finite(terms, "terms of state %s" % tag)
        res = stats(terms)
        check_finite(res, "statistics of state %s" % tag)
        report(tag, res, ghat, names)
        allres[tag] = res
        record["states"][tag] = dict(k=k, file=rel, md5=want, ghat=ghat, names=names, nu_check=None if smoke else worst,
                                     u_record=urel, stats=res,
                                     terms={kk: ({w: (x_.tolist() if torch.is_tensor(x_) else x_) for w, x_ in v.items()}
                                                 if isinstance(v, dict) else v.tolist()) for kk, v in terms.items()})
        print("STATE %s done in %.0fs" % (tag, time.time() - ts), flush=True)

    # reading rules, over this loss's states
    print("READING RULES loss %s (settled = outside 2 SE; 1 seed, preliminary)" % mode)
    rows = lambda key: [(t_, r[key]["v"], r[key]["se"]) for t_, r in allres.items() if key in r]
    rules = dict(
        rule1=rule_ratio(rows("rm_P_over_M"), "agree: DERIV may read r from the diagonal form", "r is read with G"),
        rule2=rule_ratio(rows("rm_I_over_M"), "agree: unweighted noise shares may stand in for r",
                         "the metric matters: unweighted noise shares do not stand in for r"),
        rule3=rule_sprime([(t_, r["sprime"]["v"], r["sprime"]["se"]) for t_, r in allres.items() if r["sprime"]["resolved"]]))
    for kk, v in rules.items():
        print("RULE %s (%s) : %s" % (kk[4:], {"rule1": "cheap form, rm_P~ / rm_M", "rule2": "metric, rm_I / rm_M",
                                               "rule3": "s' term"}[kk], v))
    record["rules"] = rules
    sp = [r["sprime"] for r in allres.values() if r["sprime"]["resolved"]]
    if sp:
        print("E6SKEY sprime_max = %.6g" % max(s["v"] for s in sp))
    else:
        print("E6SKEY sprime_max not read: no resolved state")
    over = [s["over_r0"] for s in sp if "over_r0" in s]
    if over:
        print("E6SKEY sprime_over_r0_max = %.6g" % max(over))
    else:
        print("E6SKEY sprime_over_r0_max not read: no resolved state")
    with open(out + ".tmp", "w") as fh:
        json.dump(record, fh, allow_nan=False)
    os.replace(out + ".tmp", out)
    n_b = nb * bsz
    fl = len(states) * (3 * nb * bsz / 32 + 3 * 2 * npool / 32 + (2 * NCH + 1 + nb + n_b) * 2 * ng / 32)
    print("FLOPS about %.4g F (F = one forward on 32 sequences; count of passes) ; wall %.0fs ; table %s md5 %s" % (
        fl, time.time() - t0, out, md5f(out)))
    print("E6S DONE %d state(s)" % len(states))
    print("E6S SMOKE OK" if smoke else "E6S OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
