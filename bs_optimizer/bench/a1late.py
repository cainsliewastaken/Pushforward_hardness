#!/usr/bin/env python
"""a1late.py -- P7 (rev 3, contract active/inbox/2026-11-30_P7-late-phase-rev3.md, md5 ecec34f6...; errata
active/inbox/2026-11-30_P7-ERRATA.md): the late-phase step.  MEASURE-ONLY.  Built from a1s3_split.py and a1late_state.py
(neither is modified; both are pinned by md5) plus the I_K code of item 3 (P4, merged), written here.

YITEM=1  item 1: the drift of the kernel (read through Psi^T Psi / n) and of the CE GN stand-in G along SOAP's CE trajectory
         (rate 0.025, seed 5, F1c's, replayed as F20): (a) action drift on fixed probes, (b) subspace drift, (c) SOAP's operator,
         (d) outputs-only root test along the displacement, (e) g_t, v_pool, g-dot and T* along SOAP (predictable estimator).
YITEM=3  item 3: the memory horizon K (I_K corners through SOAP's P0, dec_F / cost(K)), with its errors and side readings.
YITEM=2  item 2: one-step decreases at late states: (r0) (r1) (m-T) (m-K) (o: u_L = -G_{k-L}^+ gbar, L in the lag grid) (ref),
         each scaled on A inside the root-test estimate at both caps and scored on F; e(L) (DESIGN O3) and L; ratios to (ref).
         Needs item 3's results (YK3JSON) for (m-K); without it the fallback K is used and labelled.
YITEM=2 runs P7 rev 5.1 (contract active/inbox/2026-11-30_P7-late-phase-rev5.1.md, md5 eb711c53...; Y2REV=5.1, the
         default): L read from the shortfall r(L) = 1 - Delta_F(u_L) / Delta_F(u_0) of the step the design takes, with u_L, u_0 solved
         by CG to relative residual 0.05 (cap 2000, iterates kept at 64 / 250 / 1000 and final), (H1) check, golden-section scale
         on A, paired bootstrap on F, the L rule (largest grid lag with q95(r) < 0.2 among resolved lags; L = 10 where it cannot be
         read; k = 400 reported, not used), e-hat (ESTIMATORS E11) and e(L) beside.  item2r5() below.  Y2REV=3 keeps rev 3's item 2
         (spent; kept unchanged for regeneration; the wrapper never selects it).
Labels: every number 1 seed (5), CE only, preliminary and interim (charter §5.4).  No "best"; every computed object is a stand-in
and is named as one.  Root-test region: ACCOUNTS (7) label (ACC7 below).  Decreases at the 0.999 guard are "cap-set".
Env (required): YITEM YOUT YIN YRESMD5 (YIN/YRESMD5 are a1s1b_red.py's import checks: the 1a dir holding theta_150).
Env (optional): YLR YK YN YNA YNF YNBOOT YCGIT Y1STATES Y1DELTAS Y1PROBES Y1LANCZOS Y1OPS Y1TF32 Y2STATES Y2LAGS Y3STATES Y3KS
  Y3FRESH Y3WIN YK3JSON Y2KFALLBACK YMTGAIN (own|soap) YPIN150 YPIN500 YCHKPROJ.
  Rev 5.1 (YITEM=2): Y2REV YI2JSON (item 2's rev-3 results.json, the replay check); smoke-only overrides YCGTOL YCGMAX YCGCK YCGLOG YNGS.
"""
import copy
import hashlib
import json
import math
import os
import sys
import time

HERE = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(1, os.environ.get("YBENCH", HERE))     # staged copy: the bench modules (in the repo HERE is bench)
for _v in ("YITEM", "YOUT", "YIN", "YRESMD5", "YDEV"):
    if _v not in os.environ:
        sys.exit("a1late.py: %s must be set" % _v)
import torch  # noqa: E402
from torch.func import grad as fgrad, vmap, jvp, vjp  # noqa: E402
import a1s1b_red as A  # noqa: E402  (root test rho_of, losses, CNT, dump, imported_md5s; checks YOUT YIN YRESMD5)
import rootR  # noqa: E402,F401  (via A.rho_of; imported so its md5 is listed)
ys, sg, DEV, F64, log = A.ys, A.sg, A.DEV, A.F64, A.log
sys.path.insert(0, os.path.realpath(os.path.join(os.environ["SCRATCH"], "swin_long24/code/optimizer/bench/third_party/soap")))
from soap import SOAP  # noqa: E402
from diag import soap_rot  # noqa: E402

if os.environ["YDEV"] != DEV:            # code audit P7 (N16 relaxes a check on CPU): the device must be the one asked for
    sys.exit("a1late.py: YDEV=%s but the device picked is %s" % (os.environ["YDEV"], DEV))
if ys.LOSS != "ce":
    sys.exit("a1late.py: P7 is CE only (YLOSS=ce)")
E = A.E
ints = lambda s: [int(v) for v in s.replace(",", " ").split()]  # noqa: E731
ITEM = int(os.environ["YITEM"])
LR, KSCH = float(E("YLR", "0.025")), int(E("YK", "600"))
SMOKE = A.SMOKE
NA = int(E("YNA", str(A.N)))
NBOOT = int(E("YNBOOT", "200" if SMOKE else "1000"))
CGIT = int(E("YCGIT", "5" if SMOKE else "250"))
S1 = ints(E("Y1STATES", "50 150 300 500"))
D1 = ints(E("Y1DELTAS", "1 5 10 30 100"))
NPROBE = int(E("Y1PROBES", "16"))
NLZ = int(E("Y1LANCZOS", "30"))
NTOP = 8                                                     # top-8 eigenspace (contract item 1(a), (b))
OPS = E("Y1OPS", "K,G").replace(" ", "").split(",")
Y1TF32 = E("Y1TF32", "1") == "1"                              # TF32 at the float32 item-1 products (the floor is read at Delta=1)
REV2 = E("Y2REV", "5.1")                                     # item 2: rev 5.1 (default) or rev 3 (spent; regeneration only)
if ITEM == 2 and REV2 not in ("5.1", "3"):
    sys.exit("a1late.py: Y2REV must be 5.1 or 3")
R5 = (ITEM == 2 and REV2 == "5.1")
S2 = ints(E("Y2STATES", "500 550 400" if R5 else "150 400 500 550"))   # rev 5.1: no theta_150; decision states first
LAGS = sorted(ints(E("Y2LAGS", "0 5 10 30 100")))
if LAGS[0] != 0:
    sys.exit("a1late.py: Y2LAGS must contain 0 (e(L) is read against L = 0)")
S3 = ints(E("Y3STATES", "150 500"))
KS = ints(E("Y3KS", "1 2 4 8 16 32"))
NFRESH = int(E("Y3FRESH", "2" if SMOKE else "16"))           # contract: 16-32 fresh 32-sequence batches
NWIN = int(E("Y3WIN", "2" if SMOKE else "4"))                # disjoint K-windows by age (window 0 holds the unseen batch)
MTGAIN = E("YMTGAIN", "own")                                 # (m-T)'s gain from its own innovations ("own") or SOAP's ("soap")
E_TOL = 0.2                                                  # L rule: largest lag with e(L) < 0.2 (contract, the decision's +-20%)
EDGE_M = A.TOL["interior_m"]                                 # 0.97: "edge-bound" = hi or m >= 0.97 (a1s3_split.py corner())
SEED_D, SEED_F, SEED_A = A.SEED_D, A.SEED_F, 31021           # as a1s3_split.py / F20
SEED_D2 = 31003        # item 1's one D redraw at k = 500 [disclosed choice; not fixed by the contract]
SEED_4096 = 31041      # item 3's 4096 set (fresh batches and the 4096 corner) [disclosed choice; P4's seed is not in rev 3]
SEED_PROBE, SEED_LZ, SEED_LAM, SEED_BOOT = 31051, 31061, 31071, 31081   # [disclosed choices]
PIN150 = E("YPIN150", os.path.join(os.environ["SCRATCH"], "hn_logs/bso_A1s1a_pilot"))
PIN500 = E("YPIN500", os.path.join(os.environ["SCRATCH"], "hn_logs/bso_A1s3_r1/state500"))
PINS = {150: (PIN150, "9fd7c9601cce8b81fea396943c7a8da1", "6c6fbf1ac84672432e815d5111702b1c", "theta_150.pt"),
        500: (PIN500, "abecb63c0f48c130eec4fb0405605ad8", "76869d38a2a48430850006cc36e6c4e8", "theta_500.pt")}
F20 = {150: {"a": 0.0018832488678390824, "b": 0.0689556922104404}, 500: {"a": 0.0009839502487740681, "b": 0.01708543583932709}}
F20_FULL = (A.N == 1024 and NA == 1024 and A.NF == 2048)
ACC7 = ("region = {rho_hat_32 > 1}, the root-test estimate of R at order 32 [truncation: finite K]; the 24->32 change is a "
        "self-consistency spread, not an error bound against R; no error bound against R exists at edge or solver points "
        "(ACCOUNTS (7))")
A.TOL["root_test_error"] = ACC7                              # replaces a1s1b_red.py:50's "2-9%" string in what is written (contract)
LABEL = "1 seed (5), CE only, preliminary and interim (charter §5.4); stand-ins named; no rankings"
LAB_D = ("outputs-only root test along the displacement; on CE not the transport radius: the loss softmax's zeros are one more "
         "source (DESIGN M2 scope correction); a spread, no bound")
LAB_O = "[stand-in: kernel lag L] u_L = -G_{k-L}^+ P_range gbar; never the theory's kernel (CHARTER line 393)"
LAB_REF = ("(ref) -G_k^+ g_D at its line optimum: a stand-in for the full-data best step's order-1 decrease (Theorem 10.4's "
           "case), not the batch best step and not d*")
NONFINITE = "any non-finite value is checked as a bug; label: (i) left R or unclassified (E10; root test only)"
FT = sg.bso.F_TOK * ys.T                                     # forward matrix-product flops per sequence (bso.F_TOK)
ATT = ys.NB * 4 * ys.T * ys.D / sg.bso.F_TOK                 # attention share (oh1.py:57)
C0 = 4.14                                                    # SOAP's cost per step in F (AF4's matrix-product count)
CNTX = {"gprod_rows": 0, "line_rows": 0, "perseq_rows": 0, "replay_calls": 0}
RES = A.RES
RES.update({"labels": LABEL, "script": "a1late.py", "item": ITEM, "contract": "P7 rev 3 ecec34f603af61446a84ef417b4a3f8d",
            "errata": "P7-ERRATA.md (T1 T2 T3, pins)", "acc7": ACC7, "nonfinite_rule": NONFINITE, "flags": [], "complete": False})

# ---- rev 5.1 constants (contract eb711c53...: Decision, Precision, Stop condition, Method).  The contract's values are required
# for every non-smoke run; YCGTOL / YCGMAX / YCGCK / YCGLOG / YNGS may differ only in a smoke (YN <= 64).
CON51 = "P7 rev 5.1 eb711c5321869b3ab7f76327a2af0af6"
CG_TOL = float(E("YCGTOL", "0.05"))          # relative residual ||G u + b||_2 / ||b||_2 < 0.05 (b = gbar projected for this G)
CG_MAX = int(E("YCGMAX", "2000"))            # hard cap
CG_CK = tuple(sorted(ints(E("YCGCK", "64 250 1000"))))      # kept iterates (plus the final one)
CG_LOG = int(E("YCGLOG", "100"))             # residual printed every 100 iterations (contract pre-run smoke)
R_TOL, HW_TOL, STAB_TOL, L_FALLBACK = 0.2, 0.10, 0.04, 10   # rule bound on q95(r); half-width; iterate stability; fallback L
L_DECIDE = (500, 550)                        # k = 400 is reported, not used for L (cap-set at L = 0, 5, 10 in item 2)
NGS = int(E("YNGS", "10"))                   # golden-section evaluations after the 25-point grid (theory R-H1b item 5)
H1_RATE = 0.5                                # (H1) flag: at the cap, Phi_1's fall and |u|'s growth per iteration over the last
                                             # stretch >= 0.5 x those over the stretch before ("a steady rate") [disclosed constant]
REPLAY_TOL = 1e-6                            # L_D against item 2's logged value (contract Method)
LAB_SCALE = ("[stand-in for the design's scale rule] u rescaled to its real-loss line optimum on A (1024 sequences, seed 31021) "
             "within [0, 0.999 rho_hat_cap(u)): stepgap.line's 25-point grid, then golden-section refinement in log s on the grid "
             "neighbours (an interior optimum only; 'hi' = cap-set, read at the guard)")
LAB_COND = ("F-sampling only, given the steps fixed on A: conditional on A (seed 31021), gbar, one state per k and one seed "
            "(preliminary)")
LAB_CAPEST = "conditional on the cap estimate"
LAB_SOLVE = ("CG on the normal-equations operator G_{k-L} (= CGLS in exact arithmetic), from u = 0, on D; each product A^T(A v) by "
             "JVP / VJP (stepgap.Gv); stop at recursive relative residual < %g or %d iterations; 'converged' = stopped by the "
             "tolerance and true residual < %g at the final iterate" % (CG_TOL, CG_MAX, CG_TOL))
LAB_EHAT = ("e-hat(L) = [Phi_1(eta*_L u_L) - Phi_1(u_0)] / (-Phi_1(u_0)), eta*_L = -gb0.u_L / (u_L^T G_k u_L), Phi_1(0) = 0, gb0 = gbar "
            "projected for G_k in eta* and Phi_1 [O3 + O4; Phi_1, R dropped; at eta*_L ~ 0.1-1, outside rho_hat_32 ~ 0.007]; "
            "= 1 - cos^2_G only for an exact u_0; an inexact u_0 biases it low (ESTIMATORS E11 item 4); e-hat <= e by O4, exact "
            "for an exact u_0, with the converged u_0 up to the delta_0 estimate; diagnostic only, does not set L")
if R5:
    RES["contract"] = CON51
    RES["contract_rev3_still_signed"] = "P7 rev 3 ecec34f603af61446a84ef417b4a3f8d (items 1-3 as run; rules for T_avg, K, gbar)"
    if 150 in S2:
        sys.exit("a1late.py: rev 5.1 has no theta_150 (CHARTER L394)")
    want = {"states": [400, 500, 550], "lags": [0, 5, 10, 30, 100], "CG_TOL": 0.05, "CG_MAX": 2000, "CG_CK": (64, 250, 1000),
            "CG_LOG": 100, "NBOOT": 1000, "NGS": 10}
    have = {"states": sorted(S2), "lags": LAGS, "CG_TOL": CG_TOL, "CG_MAX": CG_MAX, "CG_CK": CG_CK, "CG_LOG": CG_LOG,
            "NBOOT": NBOOT, "NGS": NGS}
    if not SMOKE and have != want:
        sys.exit("a1late.py: a rev 5.1 full run needs the contract's grid and constants: %s, got %s" % (want, have))


# ------------------------------------------------------------------------------------------------ helpers
def md5b(t):
    return hashlib.md5(t.detach().cpu().contiguous().numpy().tobytes()).hexdigest()


def flat(d):
    return torch.cat([d[k].reshape(-1) for k in A.KEYS])


def unflat(v, like):
    out, i = {}, 0
    for k in A.KEYS:
        n = like[k].numel()
        out[k] = v[i:i + n].reshape(like[k].shape)
        i += n
    return out


def to64(d):
    return {k: v.detach().to(F64) for k, v in d.items()}


def dotd(a, b):
    return float(sum((a[k] * b[k]).sum() for k in a))


def series_flops_row(k):
    """series_flops (FLOP_RULING 2026-11-30; oh1.py:103-105) per sequence for one Taylor pass at order k"""
    return ((1 + 2 * k) * FT * (1 - ATT) + (k + 1) * (k + 2) / 2 * FT * ATT)


def flops_series():
    c = A.CNT
    return {"series_flops_total": 3 * FT * c["fb_rows"] + FT * (c["f_rows"] + CNTX["line_rows"]) + 3 * FT * CNTX["gprod_rows"]
            + series_flops_row(A.K32) * c["taylor_rows"] + 3 * FT * CNTX["perseq_rows"]
            + C0 * sg.bso.F_FWD * CNTX["replay_calls"],
            "counts": dict(c, **CNTX), "convention": "matrix products only (AF4, FLOP_RULING); G / Psi^T Psi product = 3F on its rows; "
            "root test = series_flops(32) per row; replay = c0 4.14F per call; per-sequence gradients = 3F per row",
            "a1s1b_red_counter_upper_bound_not_used": A.flops()}


def loss_on(p, x, y):
    return A.loss_on(p, x, y)


def seq_losses(p, x, y):
    """per-sequence CE (mean over the T positions), float64, chunks of 128"""
    out = []
    with torch.no_grad():
        for i in range(0, x.shape[0], 128):
            z = ys.fwd(p, x[i:i + 128])
            out.append(torch.nn.functional.cross_entropy(z.reshape(-1, ys.O), y[i:i + 128].reshape(-1), reduction="none")
                       .reshape(-1, ys.T).mean(1).to(F64))
    return torch.cat(out).cpu()


BOOTIDX = {}


def boot_idx(n):
    if n not in BOOTIDX:
        g = torch.Generator().manual_seed(SEED_BOOT + n)
        BOOTIDX[n] = torch.randint(0, n, (NBOOT, n), generator=g)
    return BOOTIDX[n]


def boot_sd(v):
    """per-sequence bootstrap sd of a mean (KG1: the F bootstrap)"""
    return float(v[boot_idx(v.numel())].mean(1).std())


def boot_ratio(num, den):
    """paired per-sequence bootstrap of mean(num)/mean(den) on the same F rows"""
    ix = boot_idx(num.numel())
    r = num[ix].mean(1) / den[ix].mean(1)
    return {"ratio": float(num.mean() / den.mean()), "boot_sd": float(r.std()),
            "boot_q05_q95": [float(r.quantile(0.05)), float(r.quantile(0.95))]}


def check_finite(obj, path=""):
    bad = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            bad += check_finite(v, "%s/%s" % (path, k))
    elif isinstance(obj, (list, tuple)):
        for i, v in enumerate(obj):
            bad += check_finite(v, "%s[%d]" % (path, i))
    elif isinstance(obj, float) and not math.isfinite(obj):
        bad.append(path)
    return bad


class tf32_ctx:
    def __init__(self, on):
        self.on = on

    def __enter__(self):
        self.old = torch.backends.cuda.matmul.allow_tf32
        torch.backends.cuda.matmul.allow_tf32 = self.on

    def __exit__(self, *a):
        torch.backends.cuda.matmul.allow_tf32 = self.old


# ------------------------------------------------------------------------------------------------ products (item 1, (o), O3)
def Av(p, x, v, op):
    """op "G": the CE GN stand-in G = Psi^T H_l Psi / n (sg.Gv, verbatim path); op "K": Psi^T Psi / n (the kernel's weight-space
    form, same non-zero spectrum as K = Psi Psi^T / n, BEST_STEP L32): the same JVP / VJP with H_l replaced by I.  n = rows x T."""
    CNTX["gprod_rows"] += x.shape[0]
    if op == "G":
        return sg.Gv(p, x, v)
    out, N = None, x.shape[0] * ys.T
    for i in range(0, x.shape[0], 128):
        xc = x[i:i + 128]
        f = lambda q: ys.fwd(q, xc)  # noqa: E731
        _, dz = jvp(f, (p,), (v,))
        _, pull = vjp(f, p)
        g = pull(dz)[0]
        out = g if out is None else {k: out[k] + g[k] for k in g}
    return {k: w / N for k, w in out.items()}


def lanczos(p, x, op, nit, seed):
    """Lanczos with full reorthogonalisation, nit iterations [truncation: iteration count].  Returns the top NTOP+1 Ritz values,
    the top NTOP Ritz vectors (flat, orthonormal) and their residual estimates |beta_m s_{m,i}|."""
    like = p
    gen = torch.Generator().manual_seed(seed)
    v = torch.randn(sum(w.numel() for w in p.values()), generator=gen, dtype=F64).to(DEV).to(next(iter(p.values())).dtype)
    v = v / v.norm()
    V, al, be = [v], [], []
    for j in range(nit):
        w = flat(Av(p, x, unflat(V[j], like), op))
        a = float(w @ V[j])
        al.append(a)
        Vm = torch.stack(V)
        for _ in range(2):
            w = w - Vm.T @ (Vm @ w)
        b = float(w.norm())
        be.append(b)
        if b < 1e-12 * max(abs(a), 1e-300) or j == nit - 1:
            break
        V.append(w / b)
    m = len(al)
    Tm = torch.diag(torch.tensor(al, dtype=F64))
    for i in range(m - 1):
        Tm[i, i + 1] = Tm[i + 1, i] = be[i]
    th, S = torch.linalg.eigh(Tm)
    order = torch.argsort(th, descending=True)
    th, S = th[order], S[:, order]
    Vm = torch.stack(V[:m]).to(F64)
    ritz = (Vm.T @ S[:, :NTOP].to(Vm.device)).T                 # (NTOP, P)
    res = [abs(be[-1] * float(S[m - 1, i])) for i in range(min(NTOP, m))]
    return {"values": [float(t) for t in th[:NTOP + 1]], "vectors": ritz, "residual_est": res, "iterations": m}


def drift_from(a0, a1):
    """delta = ||A_1 v - A_0 v|| / ||A_0 v|| per probe and over the set (Frobenius), plus a probe bootstrap of the set value"""
    num = torch.tensor([float((b - a).norm() ** 2) for a, b in zip(a0, a1)], dtype=F64)
    den = torch.tensor([float(a.norm() ** 2) for a in a0], dtype=F64)
    per = (num / den).sqrt()
    g = torch.Generator().manual_seed(SEED_BOOT)
    ix = torch.randint(0, len(a0), (NBOOT, len(a0)), generator=g)
    agg_b = (num[ix].sum(1) / den[ix].sum(1)).sqrt()
    return {"per_probe": [float(v) for v in per], "set": float((num.sum() / den.sum()).sqrt()), "probe_boot_sd": float(agg_b.std())}


def probes(n, P, dtype):
    g = torch.Generator().manual_seed(SEED_PROBE)
    V = torch.randn(n, P, generator=g, dtype=F64)
    return [(v / v.norm()).to(DEV).to(dtype) for v in V]


# ------------------------------------------------------------------------------------------------ E9 range projection
# The `project` of held/P2/cgchk.py (named in F20 and ESTIMATORS E9: "remove the known exact null directions"): lin_proj verbatim;
# nl_null solves the same least-norm Sylvester systems B M + M A = C, by the eigendecompositions of the symmetric A and B (with
# torch.linalg.pinv(hermitian=True)'s cutoff eps * n^2 * max|lambda|) instead of pinv of the n^2 x n^2 Kronecker matrix; equal in
# exact arithmetic (checked against the Kronecker form when YCHKPROJ=1); and on the device of theta.
def lin_proj(a):
    a = {k: v.clone() for k, v in a.items()}
    for k in a:
        s = k.split(".")[-1]
        if k in ("emb", "pos") or s in ("q", "k", "v", "w1"):
            a[k] -= a[k].mean(1, keepdim=True)
        if s in ("o", "w2"):
            a[k] -= a[k].mean(0, keepdim=True)
        if s == "c2" or k == "hb":
            a[k] -= a[k].mean()
        if k == "head":
            a[k] -= a[k].mean(0, keepdim=True)
            a[k] -= a[k].mean(1, keepdim=True)
    return a


def _sylv(Am, Bm):
    a, Ua = torch.linalg.eigh(Am)
    b, Ub = torch.linalg.eigh(Bm)
    S = b[:, None] + a[None, :]
    tol = torch.finfo(F64).eps * (Am.shape[0] ** 2) * float(S.abs().max())
    inv = torch.where(S.abs() > tol, 1.0 / S, torch.zeros_like(S))
    return lambda C: Ub @ ((Ub.T @ C @ Ua) * inv) @ Ua.T


def _sylv_kron(Am, Bm):
    n = Am.shape[0]
    I = torch.eye(n, dtype=F64, device=Am.device)
    Kk = (torch.kron(I, Bm) + torch.kron(Am.T.contiguous(), I)).contiguous()
    Pk = torch.linalg.pinv(Kk, hermitian=True)
    return lambda C: (Pk @ C.T.contiguous().reshape(-1, 1)).reshape(n, n).T.contiguous()


def make_project(th, kron=False):
    th = to64(th)
    mk = _sylv_kron if kron else _sylv
    S = [k for k in th if k in ("emb", "pos") or k.split(".")[-1] in ("o", "w2", "c2")]
    s_den = sum(float((th[k] ** 2).sum()) for k in S)
    sol = {}
    for b in range(ys.NB):
        q, k_, v, o = (th["b%d.%s" % (b, s)] for s in "qkvo")
        sol[b] = (mk(q @ q.T, k_ @ k_.T), mk(v @ v.T, o.T @ o))

    def nl_null(a):
        z = {k: torch.zeros_like(w) for k, w in a.items()}
        c = sum(float((a[k] * th[k]).sum()) for k in S) / s_den
        for k in S:
            z[k] += c * th[k]
        for b in range(ys.NB):
            q, k_, v, o = (th["b%d.%s" % (b, s)] for s in "qkvo")
            rq, rk, rv, ro = (a["b%d.%s" % (b, s)] for s in "qkvo")
            M = sol[b][0](rq @ q.T - k_ @ rk.T)
            z["b%d.q" % b] += M @ q
            z["b%d.k" % b] += -M.T @ k_
            M2 = sol[b][1](rv @ v.T - o.T @ ro)
            z["b%d.v" % b] += M2 @ v
            z["b%d.o" % b] += -o @ M2
        return z

    def project(a, rounds=6):
        r = lin_proj(to64(a))
        for _ in range(rounds):
            r = {k: r[k] - w for k, w in nl_null(r).items()}
            r = lin_proj(r)
        return r
    return project


# ------------------------------------------------------------------------------------------------ the replay (SOAP's trajectory)
def _seq_loss(p, x1, y1):
    return ys.loss_fn(ys.fwd(p, x1[None]), y1[None])


def replay(snap_idx, pre_idx, soap_idx, readings):
    """a1late_state.py's loop (= a1s1a.py lines 199-219, = a1s3_split.py state()), calls 1..ncalls, TF32 at the torch default.
    theta_j = the weights before call j + 1.  snap_idx: theta_j kept (float32 clones); pre_idx: SOAP's state and batch gradient
    before call j + 1 (as a1s3_split.py state()); soap_idx: SOAP's v (exp_avg_sq) and Q after call j.  readings: per call t, the
    batch gradient g_t (flat, float32, CPU), the per-tensor sum of the per-sequence sample variance x 1/32 (31 dof), and the
    per-tensor sum of nu^2 against SOAP's bias-corrected first moment before the call, mapped back to weights [no transport]."""
    need = max([j for j in snap_idx] + [j + 1 for j in pre_idx] + [j for j in soap_idx] + [1])
    if need > KSCH:
        raise SystemExit("ABORT: state %d needs more than YK = %d calls" % (need, KSCH))
    pool = sg.bso.make_pool(KSCH)
    p = {k: v.clone().requires_grad_(True) for k, v in ys.init(ys.SEED).items()}
    names = list(p.keys())
    opt = SOAP(list(p.values()), lr=LR, betas=(0.9, 0.95), weight_decay=0.0, precondition_frequency=10)
    snaps, pre, soapst = {}, {}, {}
    rd = {"g": [], "Y": [], "X_soap": [], "chi_cur_soap": [], "energy": []}
    for k in range(1, need + 1):
        x, y = pool[0][(k - 1) * ys.B:k * ys.B], pool[1][(k - 1) * ys.B:k * ys.B]
        for g in opt.param_groups:
            g["lr"] = LR * (1 - (k - 1) / KSCH)
        if (k - 1) in snap_idx:
            snaps[k - 1] = {kk: v.detach().clone() for kk, v in p.items()}
        if (k - 1) in pre_idx:
            th_ = {kk: v.detach().clone() for kk, v in p.items()}
            lr_call = opt.param_groups[0]["lr"]
        opt.zero_grad()
        ys.loss_fn(ys.fwd(p, x), y).backward()
        if (k - 1) in pre_idx:
            pre[k - 1] = {"theta": th_, "pre": {kk: copy.deepcopy(opt.state[p[kk]]) for kk in names},
                          "gB": {kk: p[kk].grad.detach().clone() for kk in names}, "lr_call": lr_call,
                          "batch": {"pool_rows": [(k - 1) * ys.B, k * ys.B], "x_md5": md5b(x), "y_md5": md5b(y)}}
        if readings:
            with torch.no_grad():
                gB = {kk: p[kk].grad.detach() for kk in names}
            pd = {kk: v.detach() for kk, v in p.items()}
            per = vmap(fgrad(_seq_loss), in_dims=(None, 0, 0))(pd, x, y)
            CNTX["perseq_rows"] += x.shape[0]
            Yt, Xt, en, cc = [], [], [], []
            for kk in names:
                Yt.append(float(per[kk].var(0, correction=1).sum()) / ys.B)
                st = opt.state.get(p[kk], {})
                s_ = int(st.get("step", 0)) if "exp_avg" in st else 0
                if s_ > 0:
                    mw = sg.soap_back(st["exp_avg"] / (1 - 0.9 ** s_), st["Q"])   # bias-corrected, as soap.py's own correction
                    Xt.append(float(((gB[kk] - mw) ** 2).sum()))
                else:
                    Xt.append(float("nan"))
                en.append(float((gB[kk] ** 2).sum()))
            rd["g"].append(torch.cat([gB[kk].reshape(-1) for kk in names]).float().cpu())
            rd["Y"].append(Yt)
            rd["X_soap"].append(Xt)
            rd["energy"].append(en)
        opt.step()
        CNTX["replay_calls"] += 1
        if k in soap_idx:
            soapst[k] = {kk: {"v": opt.state[p[kk]]["exp_avg_sq"].detach().clone(),
                              "Q": [q.clone() if len(q) else q for q in opt.state[p[kk]]["Q"]],
                              "step": int(opt.state[p[kk]]["step"])} for kk in names}
    snaps[need] = {kk: v.detach().clone() for kk, v in p.items()}
    if readings:
        rd = {"g": torch.stack(rd["g"]), "Y": torch.tensor(rd["Y"], dtype=F64), "X_soap": torch.tensor(rd["X_soap"], dtype=F64),
              "energy": torch.tensor(rd["energy"], dtype=F64), "names": names}
    return snaps, pre, soapst, rd, pool


def pin_check(k, th, dS):
    """theta_k and d_SOAP_k against the pinned tensors (F20 / P4 pins).  GPU: must be bit-exact or the run stops.  CPU: the
    pins were made on GPU with TF32 on, so the difference is logged, not required to be zero."""
    if k not in PINS:
        return None
    d, mt, md, fn = PINS[k]
    out = {"dir": d}
    for nm, want, mine in (("theta", mt, th), ("d_soap", md, dS)):
        f = os.path.join(d, "tensors", fn if nm == "theta" else "d_soap.pt")
        got = A.md5(f)
        if got != want:
            raise SystemExit("ABORT: pinned %s md5 %s is not %s" % (f, got, want))
        ref = {kk: v.to(DEV).to(F64) for kk, v in torch.load(f).items()}
        diff = max(float((mine[kk].to(F64) - ref[kk]).abs().max()) for kk in ref)
        out[nm] = {"file": f, "md5": got, "max_abs_diff": diff, "bit_exact": diff == 0.0}
        if DEV == "cuda" and diff != 0.0:
            raise SystemExit("ABORT: rebuilt %s_%d differs from the pin %s (max |diff| %.3g)" % (nm, k, f, diff))
    if DEV != "cuda":
        out["note"] = "CPU: pins were made on GPU (TF32 on); bit-exactness not expected here"
    log("pin check k=%d: theta %s d_soap %s" % (k, out["theta"]["max_abs_diff"], out["d_soap"]["max_abs_diff"]))
    return out


def soap_parts(pre, gB, lr_call, tf32):
    """a1s3_split.py soap_parts(), verbatim: call k+1's m (float64, mapped back), its operator P(g) = -step_size Q ((Q^T g Q) ./
    (sqrt v + eps)) Q^T in float64, and its step rebuilt in soap.py's arithmetic."""
    def soap_arith(f):
        old = torch.backends.cuda.matmul.allow_tf32
        torch.backends.cuda.matmul.allow_tf32 = tf32
        try:
            return f()
        finally:
            torch.backends.cuda.matmul.allow_tf32 = old
    ea, Q, den, t = {}, {}, {}, None
    for kk, st in pre.items():
        gp = soap_arith(lambda: soap_rot(gB[kk], st["Q"]))
        ea[kk] = st["exp_avg"].clone().mul_(0.9).add_(gp, alpha=0.1)
        den[kk] = st["exp_avg_sq"].clone().mul_(0.95).add_(gp.square(), alpha=0.05).sqrt().add_(1e-8)
        Q[kk] = st["Q"]
        t = st["step"] + 1
    ss = lr_call * (1 - 0.95 ** t) ** 0.5 / (1 - 0.9 ** t)
    step = soap_arith(lambda: {kk: (-ss * sg.soap_back(ea[kk] / den[kk], Q[kk])).to(F64) for kk in ea})
    Q64 = {kk: [q if len(q) == 0 else q.to(F64) for q in Q[kk]] for kk in ea}
    m = {kk: sg.soap_back(ea[kk].to(F64), Q64[kk]) for kk in ea}
    P = lambda g: {kk: -ss * sg.soap_back(soap_rot(g[kk], Q64[kk]) / den[kk].to(F64), Q64[kk]) for kk in g}  # noqa: E731
    return m, P, step, {"soap_step_t": int(t), "step_size": ss, "lr_of_call": lr_call, "matmul_allow_tf32_in_state_loop": tf32}


def soap_call(k, pre, snaps, tf32):
    """SOAP's call k+1 at theta_k: P0, m, d_SOAP; checks as a1s3_split.py main() (step rel 1e-4, P(m) rel 1e-3)"""
    pr = pre[k]
    th = to64(pr["theta"])
    dS = {kk: (snaps[k + 1][kk] - pr["theta"][kk]).to(F64) for kk in th}   # float32 difference, then cast (a1late_state.py)
    pin = pin_check(k, th, dS)
    m, P, step, info = soap_parts(pr["pre"], pr["gB"], pr["lr_call"], tf32)
    rel = A.norm(A.add(step, dS, -1.0)) / A.norm(dS)
    rt = A.norm(A.add(P(m), dS, -1.0)) / A.norm(dS)
    info.update({"step_rebuilt_vs_d_SOAP_rel": rel, "P(m)_vs_d_SOAP_rel": rt, "pin": pin, "batch": pr["batch"]})
    if rel > 1e-4 or (rt > 1e-3 and DEV == "cuda"):
        raise SystemExit("ABORT: SOAP's call %d is not reproduced (step rel %.3g, P(m) rel %.3g)" % (k + 1, rel, rt))
    if rt > 1e-3:      # CPU only: P(m) carries Q's float32 orthogonality error through 1/(sqrt v + eps) (~1e5 spread); CPU eigh/QR
        RES["flags"].append("CPU: P(m) vs d_SOAP rel %.3g > 1e-3 at call %d (GPU aborts here, as a1s3_split.py)" % (rt, k + 1))
    return th, dS, m, P, info


def draw_sets(names):
    """D, A, F (and others) drawn with TF32 OFF (a1s3_split.py lines 234, 246-248; errata T2); generator seeds logged"""
    out, info = {}, {}
    with tf32_ctx(False):
        for nm, sd, n in names:
            out[nm] = ys.draw(n, torch.Generator(device=DEV).manual_seed(sd))
            info[nm] = {"seed": sd, "rows": n, "tf32": False, "x_md5": md5b(out[nm][0]), "y_md5": md5b(out[nm][1])}
    return out, info


# ------------------------------------------------------------------------------------------------ corners (both caps)
def into_region(th, d, xD, r, order):
    """a1s1b_red.into_S generalised to the order-24 region: rescale until rho_hat_order > 1, re-checking after each rescale"""
    key = "rho%d" % order
    mm = lambda rr: A.m_of(rr[key])        # noqa: E731  (rho_fix: NaN = unclassified, never 0.0; inf radius -> 0.0)
    n = 0
    while (not math.isnan(mm(r))) and mm(r) >= 1 and n < A.TOL["max_rescales"]:
        s = 1.0 / (mm(r) * (1 + A.TOL["rescale_margin"]))
        d = A.scale(d, s)
        n += 1
        r2 = A.rho_of(th, d, xD, "rescale %d (order %d)" % (n, order))
        r2["homogeneity_check"] = {"predicted_m": mm(r) * s, "measured_m": mm(r2)}
        r = r2
    return d, r, n


def corner(tag, th, u, S, L0, Fseq0, caps=(32, 24), extra=None, refine=False):
    """a1s3_split.py corner() at each cap: smax = 0.999 rho_hat_cap(u) on D; line on A (stepgap.line, 25 points); rescale into
    {rho_hat_cap > 1}; scored on F (and A, D).  cap-set = the line optimum at the guard (flag "hi"); edge-bound = hi or m >= 0.97.
    refine=True (rev 5.1 only): golden-section refinement of the grid optimum on A (line_refined); items 1, 3 and rev 3's item 2
    call it with refine=False, which is the earlier code path unchanged."""
    (xD, yD), (xA, yA), (xF, yF) = S["D"], S["A"], S["F"]
    rec = {"tag": tag, "norm_u": A.norm(u), "caps": {}}
    if extra:
        rec.update(extra)
    if rec["norm_u"] == 0 or not math.isfinite(rec["norm_u"]):
        rec["flag"] = "zero or non-finite direction: %s" % NONFINITE
        RES["flags"].append("%s: zero or non-finite direction" % tag)
        return rec, {}
    r = A.rho_of(th, u, xD, tag)
    rec["rho_u"] = r
    seqs = {}
    for c in caps:
        rc = r["rho%d" % c]
        if not (math.isfinite(rc) and rc > 0):
            rec["caps"][str(c)] = {"skipped": "rho_hat_%d not finite and positive (%s)" % (c, rc)}
            continue
        smax = 0.999 * rc
        sA, LA, flag = sg.line(th, u, xA, yA, smax)
        CNTX["line_rows"] += 25 * xA.shape[0]
        if refine:
            sA, LA, ginfo = line_refined(th, u, xA, yA, smax, sA, LA, flag)
        du = A.scale(u, sA)
        r2 = A.rho_of(th, du, xD, "%s cap%d at s_A" % (tag, c))
        du, r2, nres = into_region(th, du, xD, r2, c)
        p = A.add(th, du)
        Fs = seq_losses(p, xF, yF)
        CNTX["line_rows"] += xF.shape[0]
        dseq = Fseq0 - Fs
        m32 = r2["m"]
        m24 = A.m_of(r2["rho24"])                         # rho_fix: NaN = unclassified (was 0.0, read as inside)
        mc = m32 if c == 32 else m24
        if math.isnan(mc):                                # the cap's own root test is non-finite at the final point: unclassified
            rec["caps"][str(c)] = {"skipped": "rho_hat_%d non-finite at s_A u after %d rescales: %s; not scored" % (c, nres, A.UNCLASSIFIED),
                                   "class": A.UNCLASSIFIED, "smax": smax, "s_A": sA, "grid_end": flag or None, "rescales": nres,
                                   "m32": m32, "m24": m24, "rho_final": r2, "in_S32": None, "edge_bound": None}
            RES["flags"].append("%s cap%d: %s at the final point (in_S32, edge_bound not set; not scored)" % (tag, c, A.UNCLASSIFIED))
            log("  %s cap%d: s_A %.4g (smax %.4g) rescales %d: %s" % (tag, c, sA, smax, nres, A.UNCLASSIFIED))
            continue
        cr = {"smax": smax, "s_A": sA, "grid_end": flag or None, "cap_set": flag == "hi",
              "edge_bound": bool(flag == "hi" or mc >= EDGE_M), "rescales": nres, "m32": m32, "m24": m24, "rho_final": r2,
              "in_S32": None if math.isnan(m32) else bool(m32 < 1),
              "dec_A": L0["A"] - loss_on(p, xA, yA), "dec_D": L0["D"] - loss_on(p, xD, yD),
              "dec_F": L0["F"] - loss_on(p, xF, yF), "dec_F_perseq_mean": float(dseq.mean()), "dec_F_boot_sd": boot_sd(dseq),
              "s_final": A.norm(du) / rec["norm_u"]}
        if refine:
            cr["line_refine"] = ginfo
            cr["scale_label"] = LAB_SCALE
            log("  %s cap%d line refine: grid s %.6g -> s %.6g (%d evaluations, bracket log-width %s, A loss %.8g -> %.8g)%s" % (
                tag, c, ginfo["grid_s"], sA, ginfo["evaluations"], ginfo.get("bracket_log_width"), ginfo["grid_value"], LA,
                "" if ginfo["refined"] else " [" + ginfo["note"] + "]"))
        if c == 32 and cr["cap_set"]:
            cr["label"] = "cap-set (at 0.999 rho_hat_32)"
        if c == 24:
            cr["label"] = ("cap-set (at 0.999 rho_hat_24)" if cr["cap_set"] else "line optimum inside the order-24 cap")
            if math.isnan(m32):
                cr["label"] += "; order 32: %s" % A.UNCLASSIFIED
            elif m32 >= 1:
                cr["label"] += "; outside {rho_hat_32 > 1} (rho_hat_24 > rho_hat_32 here; P4 a4 1)"
        if cr["edge_bound"]:
            cr["E8"] = "edge-bound: compares how far the ray goes inside the region estimate, not the operator (ESTIMATORS E8)"
        rec["caps"][str(c)] = cr
        seqs[c] = dseq
        log("  %s cap%d: s_A %.4g (smax %.4g%s) m32 %.4g m24 %.4g dec_A %.4e dec_F %.4e (boot sd %.2e)" % (
            tag, c, sA, smax, " " + flag if flag else "", m32, m24, cr["dec_A"], cr["dec_F"], cr["dec_F_boot_sd"]))
    return rec, seqs


# ------------------------------------------------------------------------------------------------ (e): gain readings along SOAP
def tslices(rd):
    names, out, i = rd["names"], [], 0
    shapes = [v.numel() for v in ys.init(ys.SEED).values()]
    for nm, n in zip(names, shapes):
        out.append((nm, i, i + n))
        i += n
    return out


def gain_at(X, Y, t, T):
    """g_t = clip(1 - sum Y / sum X) over the boxcar of calls t-T .. t-1 (current reading excluded; MEMORY_GAIN §7)
    [truncation: (1 + b) omitted (errata T3); b is logged].  X, Y: (calls,) for one tensor, call c at index c - 1."""
    lo, hi = t - T, t - 1
    if lo < 1:
        return float("nan")
    xs, ysum = X[lo - 1:hi], Y[lo - 1:hi]
    if bool(torch.isnan(xs).any()) or float(xs.sum()) <= 0:
        return float("nan")
    return float(min(max(1 - float(ysum.sum()) / float(xs.sum()), 0.0), 1.0))


def e_reading(X, Y, k, T, nboot=200):
    """at state k (next call k+1): g_{k+1}; v_pool = Var(X - Y) / (mean X)^2 and g-dot (least-squares slope of g_t) from the
    trailing 2T calls [truncation: plug-in]; T* = (2 (1 - g)^2 v_pool / g-dot^2)^(1/3); b = ((k_nu - 1) - c) / T (logged);
    moving-block bootstrap with block length ceil((T + 1) / 2) (the boxcar's lag) [disclosed choice]."""
    g = gain_at(X, Y, k + 1, T)
    calls = list(range(k + 2 - 2 * T, k + 2))                    # g_t for t in (k + 1 - 2T, k + 1]
    gs = torch.tensor([gain_at(X, Y, t, T) for t in calls], dtype=F64)
    wx, wy = X[k - 2 * T:k], Y[k - 2 * T:k]                      # calls k + 1 - 2T .. k
    if bool(torch.isnan(gs).any()) or bool(torch.isnan(wx).any()) or len(wx) < 2 * T:
        return None
    tt = torch.tensor(calls, dtype=F64)

    def stats(ix):
        gg, xx, yy, ti = gs[ix], wx[ix], wy[ix], tt[ix]
        tc = ti - ti.mean()
        gd = float((tc * (gg - gg.mean())).sum() / (tc * tc).sum()) if float((tc * tc).sum()) > 0 else float("nan")
        v = float((xx - yy).var(correction=1) / xx.mean() ** 2)
        return gd, v
    full = torch.arange(2 * T)
    gd, v = stats(full)
    ts = (2 * (1 - g) ** 2 * v / gd ** 2) ** (1 / 3) if gd != 0 and math.isfinite(gd) else float("inf")
    bl = int(math.ceil((T + 1) / 2))
    nb = int(math.ceil(2 * T / bl))
    out = {"T": T, "g_next": g, "gdot": gd, "v_pool": v, "T_star": ts, "block_len": None}
    if nboot == 0:
        return out
    gen = torch.Generator().manual_seed(SEED_BOOT + 7 * k + T)
    bs = []
    for _ in range(nboot):
        st = torch.randint(0, 2 * T - bl + 1, (nb,), generator=gen)
        ix = torch.cat([torch.arange(s, s + bl) for s in st.tolist()])[:2 * T]
        bs.append(stats(ix))
    bgd = torch.tensor([b[0] for b in bs], dtype=F64)
    bv = torch.tensor([b[1] for b in bs], dtype=F64)
    bts = (2 * (1 - g) ** 2 * bv / bgd ** 2) ** (1 / 3)
    xw, yw = X[k - T:k], Y[k - T:k]
    kn = float((xw ** 2).mean() / xw.mean() ** 2)
    cc = float(((xw - xw.mean()) * (yw - yw.mean())).mean() / (xw.mean() * yw.mean()))
    fin = bts[torch.isfinite(bts)]
    out.update({"gdot_boot_sd": float(bgd.std()), "v_pool_boot_sd": float(bv.std()),
                "T_star_boot_q05_q95": [float(fin.quantile(0.05)), float(fin.quantile(0.95))] if fin.numel() else None,
                "T_star_boot_nonfinite": int((~torch.isfinite(bts)).sum()),
                "b_plugin": ((kn - 1) - cc) / T, "k_nu": kn, "c": cc, "block_len": bl})
    return out


def t_avg(X, Y, k):
    """T_avg = T* [plug-in fixed point]: the fixed point of T -> T*(T) (each T* read with window T), scanned over T = 2 .. floor((k - 2) / 3) (the
    trailing 2T g_t need T earlier readings; calls 1-2 have no SOAP prior) [disclosed: the contract does not say how the circularity
    is resolved].  The smallest T with T*(T) <= T is taken; if none, "not resolved (T* beyond the replay's history)"."""
    tmax = (k - 2) // 3
    scan, chosen = [], None
    for T in range(2, tmax + 1):
        r = e_reading(X, Y, k, T, nboot=0)
        if r is None:
            continue
        scan.append([T, r["T_star"], r["g_next"]])
        if chosen is None and r["T_star"] <= T:
            chosen = T
    out = {"scan_T_Tstar_g": scan, "T_max": tmax}
    if chosen is None:
        out["resolved"] = False
        out["note"] = "not resolved (T* > T for every T up to T_max); T_max used, labelled"
        chosen = tmax if tmax >= 2 else None
    else:
        out["resolved"] = True
    out["T_avg"] = chosen
    out["label"] = "T_avg = T* [plug-in fixed point], from SOAP's sums"
    if chosen is not None:
        out["at_T_avg"] = e_reading(X, Y, k, chosen, nboot=200)
    return out


def e_item(rd, k):
    """(e) at state k, per tensor; plus the energy-weighted summaries and the F5-type current-reading pool (for comparison only)"""
    sl = tslices(rd)
    X, Y, En = rd["X_soap"], rd["Y"], rd["energy"]
    per, Tav, gn, w = {}, {}, {}, {}
    for j, (nm, _, _) in enumerate(sl):
        r = t_avg(X[:, j], Y[:, j], k)
        per[nm] = r
        if r.get("T_avg") is not None:
            Tav[nm] = r["T_avg"]
            if r.get("at_T_avg"):
                gn[nm] = r["at_T_avg"]["g_next"]
                w[nm] = float(X[k - 1, j]) if math.isfinite(float(X[k - 1, j])) else 0.0
    wsum = sum(w.values()) or 1.0
    c = k + 1                                                   # the current call (its reading is the F5-type one)
    xc, yc = X[c - 1], Y[c - 1]
    ok = ~torch.isnan(xc)
    chi_cur = torch.clamp(1 - yc[ok] / xc[ok], 0, 1)
    ew = En[c - 1][ok]
    return {"per_tensor": per, "T_avg_per_tensor": Tav,
            "g_next_trS_weighted": sum(gn[n] * w[n] for n in gn) / wsum if gn else None,
            "T_avg_trS_weighted": sum(Tav[n] * w[n] for n in gn) / wsum if gn else None,
            "F5_type_current_reading_pool": float((chi_cur * ew).sum() / ew.sum()) if bool(ok.any()) else None,
            "F5_range_CE_rate_0.02": [0.046, 0.224],
            "labels": "nu_t = g_t - m_{t-1} (SOAP's bias-corrected first moment) [truncation: no transport]; sigma^2 hat: per-sequence "
                      "sample variance over the 32 sequences x 1/32 (31 dof); g_t boxcar, current reading excluded; [truncation: "
                      "(1 + b) omitted, size logged as b_plugin]; [truncation: plug-in v_pool, g-dot]; F5-type value includes the "
                      "current reading and is for comparison only (F5: E4 stand-in, preliminary)"}


def mT_filter(rd, Tvec, upto):
    """(m-T): m_t = m_{t-1} + g_t nu_t per tensor in weight space (= in SOAP's basis, the sums being basis-invariant), m_0 = 0,
    g_t from the boxcar of the filter's own readings (YMTGAIN=own) or SOAP's (soap) at that tensor's T_avg (T from SOAP's sums,
    (e)) [plug-in fixed point]; g = 1 while the window
    is empty [disclosed initial condition].  [truncations: no transport (DESIGN M2 dropped); m = 1; one gain per tensor; first
    order in T^{-1/2} and the drift; plug-ins (MEMORY_GAIN §7 item 5); (1 + b) omitted]."""
    sl = tslices(rd)
    G = rd["g"].to(F64)
    m = torch.zeros(G.shape[1], dtype=F64)
    Xown = torch.full((upto, len(sl)), float("nan"), dtype=F64)
    gl = []
    for t in range(1, upto + 1):
        nu = G[t - 1] - m
        gt = []
        for j, (nm, a, b) in enumerate(sl):
            Xown[t - 1, j] = float((nu[a:b] ** 2).sum())
            T = Tvec.get(nm)
            Xs = Xown[:, j] if MTGAIN == "own" else rd["X_soap"][:upto, j]
            gg = gain_at(Xs, rd["Y"][:upto, j], t, T) if T else float("nan")
            gg = 1.0 if not math.isfinite(gg) else gg
            m[a:b] += gg * nu[a:b]
            gt.append(gg)
        gl.append(gt)
    return m, {"gain_at_last_call": dict(zip([s[0] for s in sl], gl[-1])), "gain_source": MTGAIN, "calls": upto,
               "T_source": "T from SOAP's sums ((e) at this state) [plug-in fixed point]"}


# ------------------------------------------------------------------------------------------------ item 1
def item1():
    states = S1
    need_snap = set()
    for k in states:
        need_snap |= {k} | {k + d for d in D1}
    rd_need = max(states) + 1
    snaps, _, soapst, rd, _ = replay(need_snap | {rd_need}, set(), need_snap, readings=True)
    torch.backends.cuda.matmul.allow_tf32 = False
    sets, info = draw_sets([("D", SEED_D, A.N)] + ([("D2", SEED_D2, A.N)] if 500 in states or SMOKE else []))
    RES["sets"] = info
    xD = sets["D"][0]
    P = sum(v.numel() for v in snaps[states[0]].values())
    out = {}
    for k in states:
        t0 = time.time()
        rec = {"k": k, "deltas": {}}
        p0 = {kk: v.float() for kk, v in snaps[k].items()}
        p0_64 = to64(snaps[k])
        Vr = probes(NPROBE, P, torch.float32)
        lz0, Vl = {}, {}
        with tf32_ctx(Y1TF32):
            for op in OPS:
                lz0[op] = lanczos(p0, xD, op, NLZ, SEED_LZ)
                Vl[op] = [v.to(torch.float32) for v in lz0[op]["vectors"]]
            base = {op: {"rand": [flat(Av(p0, xD, unflat(v, p0), op)).to(F64) for v in Vr],
                         "lanczos": [flat(Av(p0, xD, unflat(v, p0), op)).to(F64) for v in Vl[op]]} for op in OPS}
        rec["lanczos_k"] = {op: {kk: v for kk, v in lz0[op].items() if kk != "vectors"} for op in OPS}
        rec["eigengap_8_9_k"] = {op: lz0[op]["values"][NTOP - 1] - lz0[op]["values"][NTOP] if len(lz0[op]["values"]) > NTOP
                                 else None for op in OPS}
        for d in D1:
            k1 = k + d
            p1 = {kk: v.float() for kk, v in snaps[k1].items()}
            dr = {"k1": k1}
            with tf32_ctx(Y1TF32):
                for op in OPS:
                    a1r = [flat(Av(p1, xD, unflat(v, p1), op)).to(F64) for v in Vr]
                    a1l = [flat(Av(p1, xD, unflat(v, p1), op)).to(F64) for v in Vl[op]]
                    lz1 = lanczos(p1, xD, op, NLZ, SEED_LZ)
                    U, W = lz0[op]["vectors"].to(F64), lz1["vectors"].to(F64)
                    cs = torch.linalg.svdvals(U @ W.T).clamp(-1, 1)
                    dr[op] = {"delta_rand": drift_from(base[op]["rand"], a1r), "delta_lanczos": drift_from(base[op]["lanczos"], a1l),
                              "principal_angles_rad": [float(a) for a in torch.arccos(cs)],
                              "lanczos_k1": {kk: v for kk, v in lz1.items() if kk != "vectors"},
                              "eigengap_8_9_k1": (lz1["values"][NTOP - 1] - lz1["values"][NTOP]) if len(lz1["values"]) > NTOP else None}
            if d == min(D1):                                     # float64 repeat at the smallest Delta: the TF32 / float32 floor
                p1_64 = to64(snaps[k1])
                Vr64 = [v.to(F64) for v in Vr]
                for op in OPS:
                    a0 = [flat(Av(p0_64, xD, unflat(v, p0_64), op)) for v in Vr64]
                    a1 = [flat(Av(p1_64, xD, unflat(v, p1_64), op)) for v in Vr64]
                    d64 = drift_from(a0, a1)
                    dr[op]["delta_rand_float64"] = d64
                    dr[op]["floor_abs_set"] = abs(d64["set"] - dr[op]["delta_rand"]["set"])
            # (c) SOAP's operator: v (exp_avg_sq) in its basis, Q, and the sampled-output diag-G stand-in in that basis (F9)
            if k in soapst and k1 in soapst:
                s0, s1 = soapst[k], soapst[k1]
                num = sum(float((s1[kk]["v"] - s0[kk]["v"]).double().pow(2).sum()) for kk in s0)
                den = sum(float(s0[kk]["v"].double().pow(2).sum()) for kk in s0)
                dq = {kk: max([float((a - b).abs().max()) for a, b in zip(s0[kk]["Q"], s1[kk]["Q"]) if len(a)] or [0.0]) for kk in s0}
                st0 = s0[A.KEYS[0]]["step"]
                st1 = s1[A.KEYS[0]]["step"]
                n_ref = sum(1 for s in range(st0 + 1, st1 + 1) if s % 10 == 0)
                dr["soap_operator"] = {"v_rel_drift": math.sqrt(num / den), "Q_max_abs_change": max(dq.values()),
                                       "Q_max_abs_change_per_tensor": dq, "soap_steps": [st0, st1],
                                       "refreshes_between (code-determined, step % 10 == 0)": n_ref,
                                       "rotation_zero_between_refreshes_check": bool(n_ref > 0 or max(dq.values()) == 0.0)}
                lam = []
                for pk, sk in ((p0_64, s0), (to64(snaps[k1]), s1)):
                    gen = torch.Generator(device=DEV).manual_seed(SEED_LAM)
                    xs = xD[:min(32, xD.shape[0])]
                    Nr = xs.shape[0] * ys.T
                    acc = None
                    for _ in range(4):                            # 4 sampled-output readings (F9)
                        q = {kk: v.detach().requires_grad_(True) for kk, v in pk.items()}
                        z = ys.fwd(q, xs)
                        sv = sg.bso.sampled_vector(z.detach(), gen)
                        gr = torch.autograd.grad((z * sv).sum() / Nr, list(q.values()))
                        CNTX["perseq_rows"] += xs.shape[0]
                        r_ = {kk: Nr * soap_rot(g_, [qq.to(F64) if len(qq) else qq for qq in sk[kk]["Q"]]) ** 2
                              for kk, g_ in zip(q.keys(), gr)}
                        acc = r_ if acc is None else {kk: acc[kk] + r_[kk] for kk in acc}
                    lam.append({kk: v / 4 for kk, v in acc.items()})
                num = sum(float((lam[1][kk] - lam[0][kk]).pow(2).sum()) for kk in lam[0])
                den = sum(float(lam[0][kk].pow(2).sum()) for kk in lam[0])
                dr["soap_operator"]["diagG_standin_rel_drift"] = math.sqrt(num / den)
                dr["soap_operator"]["diagG_label"] = ("sampled-output diag-G stand-in in SOAP's basis, 4 readings on D's first 32 "
                                                      "rows (F9's estimator); each state in its own basis")
            # (d) outputs-only root test along theta_{k+Delta} - theta_k
            disp = {kk: snaps[k1][kk].to(F64) - p0_64[kk] for kk in p0_64}
            rr = A.rho_of(p0_64, disp, xD, "item1 (d) k=%d Delta=%d" % (k, d))
            dr["root_test_displacement"] = {"m32": rr["m"], "m24": A.m_of(rr["rho24"]), "rho": rr, "label": LAB_D,
                                            "class": A.UNCLASSIFIED if rr["nonfinite"] else None}
            rec["deltas"][str(d)] = dr
            log("item1 k=%d Delta=%d: %s; m32 %.4g" % (k, d, " ".join("%s rand %.4g lz %.4g angle_max %.3g" % (
                op, dr[op]["delta_rand"]["set"], dr[op]["delta_lanczos"]["set"], max(dr[op]["principal_angles_rad"]))
                for op in OPS), rr["m"]))
            A.dump()
        # one D redraw (at k = 500; in the smoke at the last state): random probes, every Delta
        if (k == 500 or (SMOKE and k == states[-1])) and "D2" in sets:
            xD2 = sets["D2"][0]
            rdr = {}
            with tf32_ctx(Y1TF32):
                for op in OPS:
                    b2 = [flat(Av(p0, xD2, unflat(v, p0), op)).to(F64) for v in Vr]
                    for d in D1:
                        p1 = {kk: v.float() for kk, v in snaps[k + d].items()}
                        a1 = [flat(Av(p1, xD2, unflat(v, p1), op)).to(F64) for v in Vr]
                        rdr.setdefault(str(d), {})[op] = drift_from(b2, a1)
            rec["D_redraw"] = {"seed": SEED_D2, "delta_rand": rdr}
        rec["e"] = e_item(rd, k)
        rec["seconds"] = time.time() - t0
        e = rec["e"]
        log("item1 k=%d (e): g_next (trS-weighted) %s  T_avg (weighted) %s  F5-type current-reading pool %s  F5 range CE 0.02: "
            "0.046-0.224" % (k, e["g_next_trS_weighted"], e["T_avg_trS_weighted"], e["F5_type_current_reading_pool"]))
        out[str(k)] = rec
        RES["item1"] = out
        A.dump()
    RES["item1_labels"] = {"kernel": "read through Psi^T Psi / n (same nonzero spectrum as K = Psi Psi^T / n, BEST_STEP L32)",
                           "G": "the CE GN stand-in G = Psi^T H_l Psi / n [truncation: loss order 2, DESIGN §3]",
                           "lanczos": "[truncation: %d Lanczos iterations]; residual estimates logged" % NLZ,
                           "float32_products": "TF32 %s at the float32 products; float64 repeat at Delta=%d gives the floor"
                           % ("on" if Y1TF32 else "off", min(D1)), "label": LABEL}


# ------------------------------------------------------------------------------------------------ item 3
def item3():
    states = S3
    snap = set()
    for k in states:
        snap |= {k, k + 1} | {k - K for K in KS if k - K >= 0}
    snaps, pre, _, _, pool = replay(snap, set(states), set(), readings=False)
    tf32 = torch.backends.cuda.matmul.allow_tf32
    torch.backends.cuda.matmul.allow_tf32 = False
    S, info = draw_sets([("D", SEED_D, A.N), ("F", SEED_F, A.NF), ("A", SEED_A, NA), ("S4096", SEED_4096, 4096 if not SMOKE else 64)])
    RES["sets"] = info
    out = {}
    for k in states:
        t0 = time.time()
        th, dS, m, P, sinfo = soap_call(k, pre, snaps, tf32)
        L0 = {nm: loss_on(th, *S[nm]) for nm in ("D", "A", "F")}
        F0 = seq_losses(th, *S["F"])
        rec = {"k": k, "soap_call": sinfo, "L0": L0, "K": {}, "batch_pins": {}}
        # batch gradients at theta_k: pool batch j is call j + 1's batch; K = 1 is batch k (unseen by theta_k), then k-1, k-2, ...
        nb = max(KS) * NWIN
        gb = {}
        for j in range(k, max(k - nb, -1), -1):
            x, y = pool[0][j * ys.B:(j + 1) * ys.B], pool[1][j * ys.B:(j + 1) * ys.B]
            gb[j] = A.grad_on(th, x, y)
            rec["batch_pins"][str(j)] = {"pool_rows": [j * ys.B, (j + 1) * ys.B], "x_md5": md5b(x), "y_md5": md5b(y),
                                         "seen_by_theta_k": j < k}
        seqs = {}
        for K in KS:
            wins = []
            for w in range(NWIN):
                idx = list(range(k - w * K, k - (w + 1) * K, -1))
                if min(idx) < 0:
                    break
                IK = {kk: sum(gb[j][kk] for j in idx) / K for kk in th}
                u = P(IK)
                c, sq = corner("I_%d_w%d" % (K, w), th, u, S, L0, F0, caps=(32, 24) if w == 0 else (32,),
                               extra={"batches": idx, "window": w})
                if w == 0:
                    rec["K"][str(K)] = c
                    seqs[K] = sq
                    # O4 readout on disjoint halves of F [truncation: start kernel; R dropped where eta* >= rho_hat_32]
                    xF, yF = S["F"]
                    h = xF.shape[0] // 2
                    o4 = {}
                    for nm, (a_, b_) in (("g:F1,G:F2", ((xF[:h], yF[:h]), (xF[h:],))), ("g:F2,G:F1", ((xF[h:], yF[h:]), (xF[:h],)))):
                        gF = A.grad_on(th, *a_)
                        a1 = dotd(gF, u)
                        bb = dotd(u, Av(th, b_[0], u, "G"))
                        eta = -a1 / bb if bb > 0 else float("nan")
                        o4[nm] = {"a1": a1, "uGu": bb, "eta_star": eta, "order1_decrease": a1 * a1 / (2 * bb) if bb > 0 else None,
                                  "R_dropped": (None if math.isnan(c["rho_u"]["rho32"])      # rho_fix: unclassified, not "kept"
                                                else bool(math.isfinite(eta) and eta >= c["rho_u"]["rho32"]))}
                    c["O4_halves_of_F"] = o4
                    c["O4_label"] = "[truncation: order 1, start kernel; R dropped where eta* >= rho_hat_32] (DESIGN O4)"
                else:
                    wins.append(c["caps"].get("32", {}).get("dec_F"))     # rho_fix: a skipped/unclassified cap has no dec_F
            w0 = rec["K"][str(K)]["caps"].get("32", {}).get("dec_F")
            vals = [v for v in [w0] + wins if v is not None]
            rec["K"][str(K)]["window_spread"] = {"dec_F_by_window_age": [w0] + wins, "spread": (max(vals) - min(vals)) if len(vals) > 1
                                                 else None, "label": "upper envelope; not attributed to E5 (size open)"}
            cost = C0 + (K - 1) * 3                               # cost(K) = c0 + (K - 1) 3F per step, in F
            rec["K"][str(K)]["cost_F"] = cost
            for cap in ("32", "24"):
                cr = rec["K"][str(K)]["caps"].get(cap)
                if cr and "dec_F" in cr:
                    cr["dec_F_per_cost"] = cr["dec_F"] / cost
                    cr["dec_F_per_cost_boot_sd"] = cr["dec_F_boot_sd"] / cost
            A.dump()
        # the K rule: the largest measured dec_F(I_K) / cost(K) (cap 32 primary; cap 24 reported)
        for cap in (32, 24):
            vals = {K: rec["K"][str(K)]["caps"][str(cap)]["dec_F_per_cost"] for K in KS
                    if str(cap) in rec["K"][str(K)]["caps"] and "dec_F_per_cost" in rec["K"][str(K)]["caps"][str(cap)]}
            if not vals:
                continue
            order = sorted(vals, key=lambda K_: -vals[K_])
            Kc = order[0]
            ch = {"K": Kc, "dec_F_per_cost": vals}
            cr = rec["K"][str(Kc)]["caps"][str(cap)]
            if cr["cap_set"]:
                ch["label"] = "conditional on the cap estimate (the chosen K rests on a cap-set corner)"
            if len(order) > 1 and cap in seqs.get(order[0], {}) and cap in seqs.get(order[1], {}):
                K2 = order[1]
                ix = boot_idx(seqs[Kc][cap].numel())
                dd = seqs[Kc][cap][ix].mean(1) / rec["K"][str(Kc)]["cost_F"] - seqs[K2][cap][ix].mean(1) / rec["K"][str(K2)]["cost_F"]
                ch["top_two_diff_boot_sd"] = float(dd.std())
                ch["resolved"] = bool(vals[Kc] - vals[K2] > float(dd.std()))
                if not ch["resolved"]:
                    ch["label"] = (ch.get("label", "") + "; " if ch.get("label") else "") + \
                        "not resolved: the top two dec/cost values are within their paired bootstrap sd (K=%d, %d)" % (Kc, K2)
            rec["K_choice_cap%d" % cap] = ch
        # E6 fit dec(K) = C / (1 + r / K) (cap 32), read in R-H2b order (E5 first)
        ks = [K for K in KS if "32" in rec["K"][str(K)]["caps"] and "dec_F" in rec["K"][str(K)]["caps"]["32"]]
        if len(ks) >= 2:
            dv = torch.tensor([rec["K"][str(K)]["caps"]["32"]["dec_F"] for K in ks], dtype=F64)
            best = None
            for r_ in torch.logspace(-3, 4, 701, dtype=F64).tolist():
                f = torch.tensor([1 / (1 + r_ / K) for K in ks], dtype=F64)
                C = float((f * dv).sum() / (f * f).sum())
                res = float(((dv - C * f) ** 2).sum())
                if best is None or res < best[2]:
                    best = (C, r_, res)
            rec["E6_fit"] = {"C": best[0], "r": best[1], "residual_ss": best[2], "Ks": ks, "r_grid": "log 1e-3..1e4, 701 points",
                             "label": "E6 [truncation: order 1, O4 scale, fixed weights, isotropic noise]; seen batches are not "
                                      "independent fresh readings (E5), so read in R-H2b order, E5 first; descriptive"}
        # Delta(1)'s draw error: fresh 32-sequence batches from the 4096 set (TF32 off), P0, cap 32
        xs4, ys4 = S["S4096"]
        fr = []
        for i in range(min(NFRESH, xs4.shape[0] // ys.B)):
            g_ = A.grad_on(th, xs4[i * ys.B:(i + 1) * ys.B], ys4[i * ys.B:(i + 1) * ys.B])
            c, _ = corner("fresh_%d" % i, th, P(g_), S, L0, F0, caps=(32,))
            fr.append(c["caps"].get("32", {}).get("dec_F"))
        frv = torch.tensor([v for v in fr if v is not None], dtype=F64)
        rec["fresh"] = {"dec_F": fr, "mean": float(frv.mean()) if len(frv) else None,
                        "sd": float(frv.std()) if len(frv) > 1 else None,
                        "rel_sd": float(frv.std() / frv.mean().abs()) if len(frv) > 1 and float(frv.mean()) != 0 else None,
                        "label": "Delta(1)'s draw error (fresh batches, TF32 off; the replay batch is TF32 on: KG2 is a named "
                                 "component of the seen-against-fresh difference)"}
        c4, _ = corner("S4096", th, P(A.grad_on(th, xs4, ys4)), S, L0, F0)
        rec["corner_4096"] = c4
        gD = A.grad_on(th, *S["D"])
        cb, _ = corner("b (P0 g_D)", th, P(gD), S, L0, F0)
        rec["corner_b_fresh"] = cb
        rec["seen_I32_vs_fresh_b"] = {"I_%d" % max(KS): rec["K"][str(max(KS))]["caps"].get("32", {}).get("dec_F"),
                                      "corner_b": cb["caps"].get("32", {}).get("dec_F"), "label": "E5's bias plus scatter"}
        if k in F20:
            got = cb["caps"].get("32", {}).get("dec_F")
            rel = abs(got / F20[k]["b"] - 1) if got is not None else None
            rec["F20_check_b"] = {"F20": F20[k]["b"], "here": got, "rel": rel, "full_N": F20_FULL}
            log("F20 check corner b k=%d: here %s F20 %.6g rel %s (full N: %s)" % (k, got, F20[k]["b"], rel, F20_FULL))
            if F20_FULL and (rel is None or rel > 1e-6):
                RES["flags"].append("F20 CHECK FAILED (corner b, k=%d, rel %s): stop" % (k, rel))
        # transport: root tests along theta_k - theta_{k-K}, based at theta_{k-K} (outputs-only)
        tr = {}
        for K in KS:
            if k - K >= 0:
                b0 = to64(snaps[k - K])
                rr = A.rho_of(b0, {kk: th[kk] - b0[kk] for kk in th}, S["D"][0], "transport K=%d" % K)
                tr[str(K)] = {"m32": rr["m"], "rho": rr}
        rec["transport_root_tests"] = {"by_K": tr, "label": LAB_D.replace("the displacement", "theta_k - theta_{k-K}")}
        rec["labels"] = ("I_K: equal-weight mean of K batch gradients at theta_k [stand-in: not the conditional mean of DESIGN M1-M2; "
                         "equal weights a design choice; E5: seen batches not unbiased]; I_K is the target that order-k transport of the "
                         "same readings approximates only inside DESIGN M2's radius; cost(K) = 4.14F + (K-1) 3F; " + LABEL)
        rec["seconds"] = time.time() - t0
        out[str(k)] = rec
        RES["item3"] = out
        log("item3 k=%d: K choice cap32 %s" % (k, rec.get("K_choice_cap32", {}).get("K")))
        A.dump()


# ------------------------------------------------------------------------------------------------ item 2
def k_from_item3():
    p = E("YK3JSON", "")
    if p and os.path.exists(p):
        r = json.load(open(p))
        RES["item3_input"] = {"file": p, "md5": A.md5(p)}
        return {int(k): v["K_choice_cap32"]["K"] for k, v in r.get("item3", {}).items() if "K_choice_cap32" in v}, False
    fb = int(E("Y2KFALLBACK", "1"))
    RES["flags"].append("item 3 results not given (YK3JSON): (m-K) uses the fallback K=%d, labelled" % fb)
    return {}, fb


def item2():
    states = S2
    k3, fb = k_from_item3()
    snap, pre_ = set(), set(states)
    for k in states:
        snap |= {k, k + 1} | {k - L for L in LAGS if k - L >= 0}
    snaps, pre, _, rd, pool = replay(snap, pre_, set(), readings=True)
    tf32 = torch.backends.cuda.matmul.allow_tf32
    torch.backends.cuda.matmul.allow_tf32 = False
    S, info = draw_sets([("D", SEED_D, A.N), ("F", SEED_F, A.NF), ("A", SEED_A, NA)])
    RES["sets"] = info
    out = {}
    for k in states:
        t0 = time.time()
        th, dS, m, P, sinfo = soap_call(k, pre, snaps, tf32)
        L0 = {nm: loss_on(th, *S[nm]) for nm in ("D", "A", "F")}
        F0 = seq_losses(th, *S["F"])
        rec = {"k": k, "soap_call": sinfo, "L0": L0, "dirs": {}}
        seqs = {}
        # (r0) SOAP's step at s = 1
        Fs = seq_losses(A.add(th, dS), *S["F"])
        r0r = A.rho_of(th, dS, S["D"][0], "r0")
        rec["dirs"]["r0"] = {"name": "SOAP's step at s = 1", "dec_F": L0["F"] - loss_on(A.add(th, dS), *S["F"]),
                             "dec_A": L0["A"] - loss_on(A.add(th, dS), *S["A"]), "dec_F_boot_sd": boot_sd(F0 - Fs),
                             "m32": r0r["m"], "rho": r0r}
        seqs["r0"] = {32: F0 - Fs, 24: F0 - Fs}
        # (r1) SOAP's direction at s_A (F20's corner a)
        c, sq = corner("r1", th, dS, S, L0, F0)
        rec["dirs"]["r1"], seqs["r1"] = c, sq
        if k in F20:
            got = c["caps"].get("32", {}).get("dec_F")
            rel = abs(got / F20[k]["a"] - 1) if got is not None else None
            rec["F20_check_a"] = {"F20": F20[k]["a"], "here": got, "rel": rel, "full_N": F20_FULL}
            log("F20 check corner a k=%d: here %s F20 %.6g rel %s (full N: %s)" % (k, got, F20[k]["a"], rel, F20_FULL))
            if F20_FULL and (rel is None or rel > 1e-6):
                RES["flags"].append("F20 CHECK FAILED (corner a, k=%d, rel %s): stop" % (k, rel))
        # (m-T): T_avg = T* from (e) at this state; the filter's m after reading call k + 1, through SOAP's P
        e = e_item(rd, k)
        Tvec = e["T_avg_per_tensor"]
        mT, mTinfo = mT_filter(rd, Tvec, k + 1)
        mTd = unflat(mT.to(DEV), th)
        c, sq = corner("m-T", th, P(mTd), S, L0, F0, extra={"T_avg_per_tensor": Tvec, "filter": mTinfo,
                                                           "e_summary": {kk: e[kk] for kk in e if kk != "per_tensor"}})
        rec["dirs"]["m-T"], seqs["m-T"] = c, sq
        rec["e"] = e
        # (m-K): I_K at item 3's K (nearest item-3 state) [disclosed mapping], through SOAP's P
        if k3:
            ks3 = sorted(k3)
            kn = min(ks3, key=lambda s: abs(s - k))
            K = k3[kn]
            ksrc = "item 3 at theta_%d" % kn
        else:
            K, ksrc = fb, "fallback (no item-3 results; labelled)"
        idx = list(range(k, k - K, -1))
        IK = {kk: sum(A.grad_on(th, pool[0][j * ys.B:(j + 1) * ys.B], pool[1][j * ys.B:(j + 1) * ys.B])[kk] for j in idx) / K for kk in th}
        c, sq = corner("m-K", th, P(IK), S, L0, F0, extra={"K": K, "K_source": ksrc, "batches": idx})
        rec["dirs"]["m-K"], seqs["m-K"] = c, sq
        # gbar: the memory gradient whose direction has the larger decrease on A (cap 32), chosen on A, never on F
        dA = {nm: rec["dirs"][nm]["caps"].get("32", {}).get("dec_A", -float("inf")) for nm in ("m-T", "m-K")}
        gname = max(dA, key=dA.get)
        gbar = to64({kk: v for kk, v in (mTd if gname == "m-T" else IK).items()})
        rec["gbar"] = {"chosen": gname, "dec_A_cap32": dA, "rule": "larger decrease on A (c4 R-H1)"}
        # (ref): -G_k^+ g_D (CG on D), ray at its line optimum
        gD = A.grad_on(th, *S["D"])
        proj_k = make_project(th)
        if E("YCHKPROJ", "0") == "1":
            pk2 = make_project(th, kron=True)
            a_, b_ = proj_k(gbar), pk2(gbar)
            rec["project_check_vs_kron"] = A.norm(A.add(a_, b_, -1.0)) / max(A.norm(b_), 1e-300)
            log("projection check (eigh vs pinv(kron)): rel diff %.3g" % rec["project_check_vs_kron"])
        gDp = proj_k(gD)
        snapsD = sg.cg(th, S["D"][0], gDp, iters=CGIT, snaps=tuple(sorted({min(64, CGIT), CGIT})))
        CNTX["gprod_rows"] += CGIT * S["D"][0].shape[0]
        uref = snapsD[max(snapsD)][0]
        c, sq = corner("ref", th, uref, S, L0, F0, extra={"label": LAB_REF, "cg_residuals": {str(i): r_ for i, (_, r_) in snapsD.items()},
                                                          "E9_removed_rel": A.norm(A.add(gD, gDp, -1.0)) / A.norm(gD)})
        rec["dirs"]["ref"], seqs["ref"] = c, sq
        # (o): u_L = -G_{k-L}^+ P_range(G_{k-L}) gbar by CG on the projected normal equations G_{k-L} u = -P gbar (D; each G product
        # as A^T(A v), JVP / VJP), residuals and E9 logged
        Gk = lambda v: Av(th, S["D"][0], v, "G")  # noqa: E731
        u0, gb0 = None, None
        Vr = probes(min(NPROBE, 16), sum(v.numel() for v in th.values()), F64)
        aK = [flat(Av(th, S["D"][0], unflat(v, th), "G")) for v in Vr]
        lagrec = {}
        for L in LAGS:
            if k - L < 0:
                continue
            thL = to64(snaps[k - L])
            prj = proj_k if L == 0 else make_project(thL)
            gp = prj(gbar)
            e9 = A.norm(A.add(gbar, gp, -1.0)) / A.norm(gbar)
            sn = sg.cg(thL, S["D"][0], gp, iters=CGIT, snaps=tuple(sorted({min(64, CGIT), CGIT})))
            CNTX["gprod_rows"] += CGIT * S["D"][0].shape[0]
            uL = sn[max(sn)][0]
            if L == 0:
                u0, gb0 = uL, gp
            c, sq = corner("o L=%d" % L, th, uL, S, L0, F0, extra={"label": LAB_O, "L": L, "theta": "k-L = %d" % (k - L),
                                                                   "cg_residuals": {str(i): r_ for i, (_, r_) in sn.items()},
                                                                   "cg_iterations": max(sn), "E9_P_null_gbar_rel": e9,
                                                                   "solver": "CG on the projected normal equations, %d iterations" % CGIT})
            rec["dirs"]["o L=%d" % L], seqs["o L=%d" % L] = c, sq
            # delta_G(k, L): G_{k-L} against G_k on 16 fixed random probes (a different measure from e(L); errata T1)
            aL = [flat(Av(thL, S["D"][0], unflat(v, thL), "G")) for v in Vr]
            lagrec[str(L)] = {"delta_G_backward": drift_from(aK, aL), "E9_P_null_gbar_rel": e9,
                              "cg_residual_last": sn[max(sn)][1]}
            # e(L) = 1/2 (u_L - u_0)^T G_k (u_L - u_0) / (order-1 decrease of u_0) [theory: O3; Phi_1, R dropped]
            if u0 is not None:
                dlt = A.add(uL, u0, -1.0)
                exc = 0.5 * dotd(dlt, Gk(dlt))
                dec0 = -(dotd(gb0, u0) + 0.5 * dotd(u0, Gk(u0)))
                lagrec[str(L)].update({"O3_excess": exc, "order1_decrease_L0": dec0, "e": exc / dec0 if dec0 > 0 else None})
            A.dump()
        # L rule: the largest lag with e(L) < 0.2; per-flop figure: dec averaged over lags 0..L-1 (linear interpolation from the
        # measured lags), operator cost (CGIT G products at batch size, 3F each) amortised over L [disclosed cost model]
        ok = [int(L) for L, v in lagrec.items() if v.get("e") is not None and v["e"] < E_TOL]
        Lc = max(ok) if ok else None
        meas = sorted((int(L), rec["dirs"]["o L=%s" % L]["caps"].get("32", {}).get("dec_F")) for L in lagrec)
        meas = [(L, v) for L, v in meas if v is not None]

        def dec_at(l):
            for (a, va), (b, vb) in zip(meas, meas[1:]):
                if a <= l <= b:
                    return va + (vb - va) * (l - a) / (b - a)
            return meas[-1][1] if meas else None
        cbase = C0 if gname == "m-T" else C0 + (K - 1) * 3
        pf = {}
        for L in [int(x) for x in lagrec]:
            Lam = max(L, 1)
            avg = sum(dec_at(l) for l in range(Lam)) / Lam if meas else None
            cost = cbase + CGIT * 3 / Lam
            pf[str(L)] = {"dec_F_avg_0..L-1": avg, "cost_F_per_step": cost, "per_flop": (avg / (cost * sg.bso.F_FWD)) if avg is not None else None}
        rec["L"] = {"per_lag": lagrec, "L_chosen": Lc, "rule": "largest lag with e(L) < 0.2 (the decision's +-20%, disclosed)",
                    "not_resolved": Lc is None, "per_flop": pf,
                    "cost_model": "cost(L) = c_base + CGIT x 3F / max(L,1); c_base = 4.14F (m-T) or 4.14F + (K-1) 3F (m-K) "
                                  "[disclosed; the operator's cost at design scale is not fixed by the contract]",
                    "label": LAB_O + "; e(L) [theory: O3; Phi_1, R dropped]; delta_G is a different measure, reported beside e(L) "
                             "(errata T1)"}
        # ratios to (ref), cap 32 primary, cap 24 beside; paired per-sequence bootstrap
        rat = {}
        for cap in (32, 24):
            if cap not in seqs["ref"]:
                continue
            den = seqs["ref"][cap]
            for nm, sq in seqs.items():
                if cap in sq:
                    rat.setdefault(str(cap), {})[nm] = boot_ratio(sq[cap], den)
        rec["ratios_to_ref"] = {"by_cap": rat, "label": "ratio to (ref); ratios above 1 occur and no theorem bounds them by 1; "
                                "two-cap agreement is a self-consistency spread, not a bound"}
        rec["seconds"] = time.time() - t0
        out[str(k)] = rec
        RES["item2"] = out
        log("item2 k=%d: gbar %s; L %s; ratios cap32 %s" % (k, gname, Lc, {n: round(v["ratio"], 4) for n, v in rat.get("32", {}).items()}))
        A.dump()


# ------------------------------------------------------------------------------------------------ item 2, rev 5.1
# Contract active/inbox/2026-11-30_P7-late-phase-rev5.1.md (md5 eb711c53...), R-H1b list in active/gates/notes/P7_theory.md.
def line_refined(th, u, x, y, smax, s0, v0, flag):
    """Golden-section refinement in log s of stepgap.line's grid optimum s0 (theory R-H1b item 5): bracket = the two grid
    neighbours of s0 (grid ratio 10^(1/6)); NGS evaluations of the loss on A (stepgap.loss_on, the grid's own arithmetic); the
    lowest of the grid value and every evaluated point is kept.  Not applied at a grid end: 'hi' is the guard (cap-set, read at
    that scale), 'lo' is labelled as before.  Returns (s, value, info); info has the final bracket and its log-width."""
    info = {"grid_s": s0, "grid_value": v0, "grid_end": flag or None, "evaluations": 0}
    if flag in ("hi", "lo") or NGS <= 0:
        info["refined"] = False
        info["note"] = "grid end '%s': not refined" % flag if flag else "NGS = 0"
        return s0, v0, info
    rr = 10 ** (1.0 / 6)                                         # stepgap.line: 25 points over 4 decades
    a, b = math.log(s0 / rr), math.log(min(s0 * rr, smax))
    f = lambda ls: sg.loss_on({k: th[k] + math.exp(ls) * u[k] for k in th}, x, y)  # noqa: E731
    gr = (math.sqrt(5) - 1) / 2
    c, d = b - gr * (b - a), a + gr * (b - a)
    fc, fd = f(c), f(d)
    n, best = 2, [(v0, s0)]
    best += [(fc, math.exp(c)), (fd, math.exp(d))]
    while n < NGS:
        if fc < fd:
            b, d, fd = d, c, fc
            c = b - gr * (b - a)
            fc = f(c)
            best.append((fc, math.exp(c)))
        else:
            a, c, fc = c, d, fd
            d = a + gr * (b - a)
            fd = f(d)
            best.append((fd, math.exp(d)))
        n += 1
    CNTX["line_rows"] += n * x.shape[0]
    v, s = min(best)
    info.update({"refined": True, "evaluations": n, "s": s, "value": v, "bracket_s": [math.exp(a), math.exp(b)],
                 "bracket_log_width": b - a, "s_over_grid_s": s / s0,
                 "error_note": "s within the final bracket of the evaluated function's minimum (log-width above) if A's loss "
                               "is unimodal on the grid bracket; grid alone: up to a factor 10^(1/12) = 1.21"})
    return s, v, info


def cg_r5(thL, x, b, tag):
    """CG on G u = -b from u = 0 (G = the CE GN stand-in of thL on x; stepgap.cg's arithmetic without preconditioner: sg.dot,
    sg.axpy, the product through Av(.., "G") = stepgap.Gv, counted in CNTX).  Stops when the recursive relative residual
    sqrt(r.r / b.b) < CG_TOL, or at CG_MAX iterations.  Keeps the iterates at CG_CK and the final one; at each kept iterate one
    more product gives the true residual ||G u + b|| / ||b||, Phi_1(u) = b.u + 1/2 u^T G u under this solve's own G and b ((H1)
    check) and |u|.  Prints the residual every CG_LOG iterations."""
    rows0 = CNTX["gprod_rows"]
    d = {k: torch.zeros_like(v) for k, v in b.items()}
    r = {k: -v for k, v in b.items()}
    q = {k: v.clone() for k, v in r.items()}
    rz = r0 = sg.dot(r, r)
    keep, hist, done, rel, stop = {}, [], 0, 1.0, "cap"
    for it in range(1, CG_MAX + 1):
        Gq = Av(thL, x, q, "G")
        qGq = sg.dot(q, Gq)
        if qGq <= 0:
            stop = "q^T G q <= 0 at iteration %d (iterate %d kept)" % (it, done)
            break
        al = rz / qGq
        d = sg.axpy(al, q, d)
        r = sg.axpy(-al, Gq, r)
        rn = sg.dot(r, r)
        done, rel = it, math.sqrt(rn / r0)
        if it in CG_CK:
            keep[it] = {k: v.clone() for k, v in d.items()}
        if CG_LOG > 0 and it % CG_LOG == 0:
            hist.append([it, rel])
            log("    %s CG it %d residual %.4g" % (tag, it, rel))
        if rel < CG_TOL:
            stop = "tol"
            break
        q = sg.axpy(rn / rz, q, r)
        rz = rn
    keep[done] = {k: v.clone() for k, v in d.items()}
    pts = {}
    for it in sorted(keep):
        u = keep[it]
        Gu = Av(thL, x, u, "G")
        tr = A.norm(A.add(Gu, b)) / A.norm(b)
        phi = dotd(b, u) + 0.5 * dotd(u, Gu)
        pts[it] = {"true_residual": tr, "Phi1_own": phi, "norm_u": A.norm(u)}
        log("    %s CG kept iterate %d: true residual %.4g Phi1(own G, own b) %.6e |u| %.6e%s" % (
            tag, it, tr, phi, pts[it]["norm_u"], " (final)" if it == done else ""))
    before = [it for it in keep if it < done]
    conv = stop == "tol" and pts[done]["true_residual"] < CG_TOL
    return {"iterations": done, "stop": stop, "converged": conv, "residual_recursive_final": rel,
            "kept": {str(i): v for i, v in pts.items()}, "residual_every_%d" % CG_LOG: hist,
            "last_kept_before_final": max(before) if before else None,
            "G_products": (CNTX["gprod_rows"] - rows0) // max(x.shape[0], 1),
            "flops_3F_per_row": 3 * FT * (CNTX["gprod_rows"] - rows0)}, keep


def h1_check(sol):
    """(H1) check (contract Method): a solve that ends at the cap with Phi_1 still falling at a steady rate and |u| growing is
    flagged "(H1) not shown".  'Steady' = the per-iteration fall of Phi_1 (and growth of |u|) over the last stretch (last kept
    iterate before the final -> final) is >= H1_RATE x that over the stretch before (the kept iterate before it -> the last kept);
    under (H1) CG converges and the later rate shrinks, without it Phi_1 falls without bound.  Ratios are logged for every solve."""
    its = sorted(int(i) for i in sol["kept"])
    out = {"at_cap": sol["stop"] == "cap", "phi_rate_ratio": None, "norm_rate_ratio": None, "flag": False, "rule":
           "flag iff at the cap and both ratios >= %g [disclosed constant]" % H1_RATE}
    if len(its) >= 3:
        a, b_, c = its[-3], its[-2], its[-1]
        P = {i: sol["kept"][str(i)] for i in (a, b_, c)}
        f1 = (P[a]["Phi1_own"] - P[b_]["Phi1_own"]) / (b_ - a)
        f2 = (P[b_]["Phi1_own"] - P[c]["Phi1_own"]) / (c - b_)
        g1 = (P[b_]["norm_u"] - P[a]["norm_u"]) / (b_ - a)
        g2 = (P[c]["norm_u"] - P[b_]["norm_u"]) / (c - b_)
        out.update({"stretches": [[a, b_], [b_, c]], "phi_fall_per_it": [f1, f2], "norm_growth_per_it": [g1, g2],
                    "phi_rate_ratio": f2 / f1 if f1 > 0 else None, "norm_rate_ratio": g2 / g1 if g1 > 0 else None})
        out["flag"] = bool(out["at_cap"] and f2 > 0 and g2 > 0 and (out["phi_rate_ratio"] is None or out["phi_rate_ratio"] >= H1_RATE)
                           and (out["norm_rate_ratio"] is None or out["norm_rate_ratio"] >= H1_RATE))
    elif out["at_cap"]:
        out["note"] = "fewer than three kept iterates: the rate test cannot be read; flagged at the cap"
        out["flag"] = True
    return out


def r_of(num, den):
    """r = 1 - mean(num)/mean(den), paired per-sequence bootstrap (boot_ratio: the same F resamples for every L at a k);
    q95(r) = 1 - q05(ratio), q05(r) = 1 - q95(ratio); half-width of the two-sided 90% interval = (q95 - q05) / 2."""
    b = boot_ratio(num, den)
    q05, q95 = b["boot_q05_q95"]
    return {"r": 1 - b["ratio"], "r_q05": 1 - q95, "r_q95": 1 - q05, "half_width": (q95 - q05) / 2, "boot_sd": b["boot_sd"],
            "ratio": b["ratio"], "ratio_q05_q95": [q05, q95]}


def ehat_of(Gk, gb0, uL, u0, phi0):
    """E11 at one pair of iterates: eta*_L, Phi_1(eta*_L u_L) with gb0 and G_k, e-hat; e(L) = 1/2 ||u_L - u_0||^2_{G_k} / (-Phi_1(u_0))
    (rev 3's e) beside.  (H3) u^T G_k u > 0 is checked."""
    Gu = Gk(uL)
    uGu, gu = dotd(uL, Gu), dotd(gb0, uL)
    dec0 = -phi0
    out = {"uGku": uGu, "gb0_u": gu, "Phi1_u0": phi0, "H3": uGu > 0}
    if uGu > 0:
        eta = -gu / uGu
        pe = eta * gu + 0.5 * eta * eta * uGu
        out.update({"eta_star": eta, "Phi1_eta_u": pe, "e_hat": (pe - phi0) / dec0 if dec0 > 0 else None})
    dl = A.add(uL, u0, -1.0)
    exc = 0.5 * dotd(dl, Gk(dl))
    out.update({"O3_excess": exc, "e": exc / dec0 if dec0 > 0 else None})
    return out


def item2_rev3_ref():
    """item 2's rev-3 results (YI2JSON) for the replay check; required for a full run"""
    p = E("YI2JSON", "")
    if p and os.path.exists(p):
        RES["item2_rev3_input"] = {"file": p, "md5": A.md5(p)}
        return json.load(open(p)).get("item2", {})
    if not SMOKE:
        sys.exit("a1late.py: YI2JSON (item 2's rev-3 results.json) is required for the rev 5.1 run (replay check)")
    RES["flags"].append("smoke: YI2JSON not given; replay check against item 2 not applied")
    return {}


def l_rule(k, lag):
    """The rule (contract Decision): L = the largest grid lag whose r(L) has q95 < 0.2, among resolved lags (L = 0 has r = 0).
    A lag is resolved iff its half-width <= 0.10, |r_final - r_kept| <= 0.04 (n/a when a solve kept no iterate before its
    final one), its solve and u_0's converged, and neither is flagged "(H1) not shown".  The rule can be read iff u_0's solve
    is resolved and at least one L > 0 is resolved; otherwise L = 10 stands.  Read from cap 32, final iterates."""
    res = {L: v for L, v in lag.items() if v.get("resolved")}
    readable = (0 in res) and any(L > 0 for L in res)
    out = {"k": k, "used_for_L": k in L_DECIDE, "resolved_lags": sorted(res), "readable": readable}
    if readable:
        cands = [L for L, v in res.items() if L == 0 or (v.get("r_final_c32") or {}).get("r_q95", 1e9) < R_TOL]
        Lr = max(cands)
        out["L"] = Lr
        out["candidates_q95_below_0.2"] = sorted(cands)
        above = [L for L, v in res.items() if L > 0 and L < Lr and (v.get("r_final_c32") or {}).get("r_q95", -1e9) >= R_TOL]
        if above:
            out["non_monotone"] = "resolved lags %s below L = %d have q95(r) >= 0.2" % (above, Lr)
        cs = [L_ for L_ in {0, Lr} if lag[L_].get("cap_set_c32_final")]
        if cs:
            out["label"] = "%s (cap-set cap-32 reading at L = %s)" % (LAB_CAPEST, sorted(cs))
    else:
        out["L"] = L_FALLBACK
        out["label"] = "rule not readable at this k: L = 10 stands (rev 3's result, preliminary, conservative)"
    if k not in L_DECIDE:
        out["note"] = "k = %d is reported, not used for L (contract Method)" % k
    return out


def item2r5():
    states = S2
    k3, fb = k_from_item3()
    ref2 = item2_rev3_ref()
    snap, pre_ = set(), set(states)
    for k in states:
        snap |= {k, k + 1} | {k - L for L in LAGS if k - L >= 0}
    snaps, pre, _, rd, pool = replay(snap, pre_, set(), readings=True)
    tf32 = torch.backends.cuda.matmul.allow_tf32
    torch.backends.cuda.matmul.allow_tf32 = False
    S, info = draw_sets([("D", SEED_D, A.N), ("F", SEED_F, A.NF), ("A", SEED_A, NA)])
    RES["sets"] = info
    RES["labels_rev5"] = {"scale": LAB_SCALE, "precision": LAB_COND, "cap": LAB_CAPEST, "solver": LAB_SOLVE, "e_hat": LAB_EHAT,
                          "o": LAB_O}
    out, design = {}, {}
    for k in states:
        t0 = time.time()
        th, dS, m, P, sinfo = soap_call(k, pre, snaps, tf32)
        L0 = {nm: loss_on(th, *S[nm]) for nm in ("D", "A", "F")}
        F0 = seq_losses(th, *S["F"])
        rec = {"k": k, "soap_call": sinfo, "L0": L0, "dirs": {}}
        # replay check against item 2's logged L_D (contract Method), at item 2's set sizes
        r2 = ref2.get(str(k))
        if r2 is not None and F20_FULL:
            rel = {nm: abs(L0[nm] / r2["L0"][nm] - 1) for nm in ("D", "A", "F")}
            rec["replay_check"] = {"item2_L0": r2["L0"], "rel": rel, "tol_L_D": REPLAY_TOL, "pass": rel["D"] <= REPLAY_TOL}
            log("replay check k=%d: L_D %.10f item 2 %.10f rel %.3g (tol %g); rel A %.3g F %.3g" % (
                k, L0["D"], r2["L0"]["D"], rel["D"], REPLAY_TOL, rel["A"], rel["F"]))
            if rel["D"] > REPLAY_TOL:
                RES["item2"] = dict(out, **{str(k): rec})
                A.dump()
                raise SystemExit("ABORT: replay check failed at k=%d (L_D rel %.3g > %g)" % (k, rel["D"], REPLAY_TOL))
        else:
            rec["replay_check"] = "not applied (%s)" % ("sizes differ from item 2's" if r2 is not None else "k not in item 2's results")
            log("replay check k=%d: %s" % (k, rec["replay_check"]))
        # gbar by rev 3's rule (stays signed): (m-T) and (m-K), larger decrease on A at cap 32, chosen on A, never on F
        e = e_item(rd, k)
        Tvec = e["T_avg_per_tensor"]
        mT, mTinfo = mT_filter(rd, Tvec, k + 1)
        mTd = unflat(mT.to(DEV), th)
        c, _ = corner("m-T", th, P(mTd), S, L0, F0, caps=(32,), extra={"T_avg_per_tensor": Tvec, "filter": mTinfo})
        rec["dirs"]["m-T"] = c
        if k3:
            kn = min(sorted(k3), key=lambda s: abs(s - k))
            K, ksrc = k3[kn], "item 3 at theta_%d" % kn
        else:
            K, ksrc = fb, "fallback (no item-3 results; labelled)"
        idx = list(range(k, k - K, -1))
        IK = {kk: sum(A.grad_on(th, pool[0][j * ys.B:(j + 1) * ys.B], pool[1][j * ys.B:(j + 1) * ys.B])[kk] for j in idx) / K for kk in th}
        c, _ = corner("m-K", th, P(IK), S, L0, F0, caps=(32,), extra={"K": K, "K_source": ksrc, "batches": idx})
        rec["dirs"]["m-K"] = c
        dA = {nm: rec["dirs"][nm]["caps"].get("32", {}).get("dec_A", -float("inf")) for nm in ("m-T", "m-K")}
        gname = max(dA, key=dA.get)
        gbar = to64({kk: v for kk, v in (mTd if gname == "m-T" else IK).items()})
        rec["gbar"] = {"chosen": gname, "dec_A_cap32": dA, "rule": "larger decrease on A (rev 3, c4 R-H1)"}
        if r2 is not None and F20_FULL:
            g2 = r2["gbar"]
            rec["gbar"]["item2_check"] = {"item2_chosen": g2["chosen"], "same_choice": g2["chosen"] == gname,
                                          "dec_A_rel": {nm: abs(dA[nm] / g2["dec_A_cap32"][nm] - 1) for nm in dA}}
            if g2["chosen"] != gname:
                RES["flags"].append("k=%d: gbar choice %s differs from item 2's %s" % (k, gname, g2["chosen"]))
        log("k=%d gbar %s (dec_A cap32 m-T %.4e m-K %.4e)" % (k, gname, dA["m-T"], dA["m-K"]))
        Gk = lambda v: Av(th, S["D"][0], v, "G")  # noqa: E731
        proj_k = make_project(th)
        u0k, gb0, sol0 = None, None, None
        lag, dseq_save = {}, {}
        for L in LAGS:
            if k - L < 0:
                continue
            tl = time.time()
            thL = to64(snaps[k - L])
            prj = proj_k if L == 0 else make_project(thL)
            gp = prj(gbar)
            e9 = A.norm(A.add(gbar, gp, -1.0)) / A.norm(gbar)
            sol, keep = cg_r5(thL, S["D"][0], gp, "k=%d L=%d" % (k, L))
            sol["h1"] = h1_check(sol)
            if sol["h1"]["flag"]:
                RES["flags"].append("k=%d L=%d: (H1) not shown" % (k, L))
            fin, ck = sol["iterations"], sol["last_kept_before_final"]
            log("  k=%d L=%d solve: %d iterations, stop %s, converged %s, true residual %.4g, (H1) ratios phi %s |u| %s flag %s" % (
                k, L, fin, sol["stop"], sol["converged"], sol["kept"][str(fin)]["true_residual"], sol["h1"]["phi_rate_ratio"],
                sol["h1"]["norm_rate_ratio"], sol["h1"]["flag"]))
            if L == 0:
                u0k, gb0, sol0 = keep, gp, sol
            it_sc = [("final", fin)] + ([("kept", ck)] if ck is not None else [])
            lr = {"L": L, "theta": "k-L = %d" % (k - L), "E9_P_null_gbar_rel": e9, "solve": sol, "scored": {}}
            if str(k) in ref2 and "o L=%d" % L in ref2[str(k)]["dirs"]:
                cr2 = ref2[str(k)]["dirs"]["o L=%d" % L].get("cg_residuals", {})
                lr["item2_cg_residuals"] = cr2   # rev 3's CG-250 residuals: same arithmetic for the first 250 iterations
            seqs_it = {}
            for nm_it, it in it_sc:
                c, sq = corner("o L=%d it%d" % (L, it), th, keep[it], S, L0, F0, refine=True,
                               extra={"label": LAB_O, "L": L, "iterate": it, "which": nm_it})
                lr["scored"][nm_it] = c
                seqs_it[nm_it] = sq
                for cap, v in sq.items():
                    dseq_save["L%d_%s_it%d_c%d" % (L, nm_it, it, cap)] = v
            lr["_seqs"] = seqs_it
            lag[L] = lr
            # r(L) at the final iterates and at the last kept iterates (each solve's own), cap 32 primary, cap 24 beside
            s0 = lag[0]["_seqs"] if 0 in lag else None
            for cap in (32, 24):
                for nm_it in ("final", "kept"):
                    if s0 and nm_it in seqs_it and nm_it in s0 and cap in seqs_it[nm_it] and cap in s0[nm_it]:
                        lr["r_%s_c%d" % (nm_it, cap)] = r_of(seqs_it[nm_it][cap], s0[nm_it][cap])
            cf = lr["scored"]["final"]["caps"]
            lr["cap_set_c32_final"] = bool(cf.get("32", {}).get("cap_set"))
            lr["cap_set_c24_final"] = bool(cf.get("24", {}).get("cap_set"))
            if "kept" in lr["scored"]:
                ckc = lr["scored"]["kept"]["caps"]
                lr["cap_set_c32_kept"] = bool(ckc.get("32", {}).get("cap_set"))
                lr["cap_set_c24_kept"] = bool(ckc.get("24", {}).get("cap_set"))
            # e-hat and e(L) at both iterates (u_0's own iterates); spread and delta_0
            if u0k is not None:
                eh = {}
                pairs = [("final", fin, sol0["iterations"])]
                if ck is not None and sol0["last_kept_before_final"] is not None:
                    pairs.append(("kept", ck, sol0["last_kept_before_final"]))
                for nm_it, iL, i0 in pairs:
                    eh[nm_it] = ehat_of(Gk, gb0, keep[iL], u0k[i0], sol0["kept"][str(i0)]["Phi1_own"])
                    eh[nm_it].update({"iterate_L": iL, "iterate_0": i0})
                if "kept" in eh and eh["final"].get("e_hat") is not None and eh["kept"].get("e_hat") is not None:
                    eh["e_hat_spread_kept_to_final"] = eh["final"]["e_hat"] - eh["kept"]["e_hat"]
                i0k = sol0["last_kept_before_final"]
                if i0k is not None:
                    eh["delta0_est"] = sol0["kept"][str(i0k)]["Phi1_own"] - sol0["kept"][str(sol0["iterations"])]["Phi1_own"]
                eh["label"] = LAB_EHAT
                lr["e_hat"] = eh
            # resolved?
            why = []
            rf, rk = lr.get("r_final_c32"), lr.get("r_kept_c32")
            if L > 0:
                if rf is None:
                    why.append("no r at cap 32")
                elif rf["half_width"] > HW_TOL:
                    why.append("half-width %.3g > %g" % (rf["half_width"], HW_TOL))
                if rf is not None and rk is not None:
                    lr["r_move_kept_to_final"] = rf["r"] - rk["r"]
                    if abs(lr["r_move_kept_to_final"]) > STAB_TOL:
                        why.append("r moves %.3g > %g between iterates" % (lr["r_move_kept_to_final"], STAB_TOL))
                else:
                    lr["r_move_kept_to_final"] = None
                    lr["stability_note"] = "not applicable: a solve kept no iterate before its final one"
            for nm_s, s_ in (("u_L", sol), ("u_0", sol0)):
                if s_ is None or (L == 0 and nm_s == "u_0"):
                    continue
                if not s_["converged"]:
                    why.append("%s solve not converged (%s, true residual %.3g)" % (nm_s, s_["stop"],
                                                                                    s_["kept"][str(s_["iterations"])]["true_residual"]))
                if s_["h1"]["flag"]:
                    why.append("%s: (H1) not shown" % nm_s)
            why = sorted(set(why), key=why.index)
            lr["resolved"], lr["not_resolved_because"] = not why, why
            eh = lr.get("e_hat", {})
            log("  k=%d L=%d r(final, cap32) %s q05 %s q95 %s hw %s | r(kept) %s move %s | resolved %s %s | e-hat %s (kept %s, "
                "delta0 %s) e %s | cap-set c32 %s c24 %s [%.0fs]" % (
                    k, L, *(("%.4g" % rf[x_]) if rf else None for x_ in ("r", "r_q05", "r_q95", "half_width")),
                    ("%.4g" % rk["r"]) if rk else None, lr.get("r_move_kept_to_final"), lr["resolved"], why,
                    eh.get("final", {}).get("e_hat"), eh.get("kept", {}).get("e_hat"), eh.get("delta0_est"),
                    eh.get("final", {}).get("e"), lr["cap_set_c32_final"], lr["cap_set_c24_final"], time.time() - tl))
            rec["lags"] = {str(a_): {kk: vv for kk, vv in b_.items() if kk != "_seqs"} for a_, b_ in lag.items()}
            out[str(k)] = rec
            RES["item2"] = out
            A.dump()
        A.save_t("r5_k%d_dseq_F" % k, dseq_save)
        rec["dseq_F_file"] = "tensors/r5_k%d_dseq_F.pt (per-sequence decreases on F, per L, iterate and cap)" % k
        rec["rule"] = l_rule(k, lag)
        rec["rule"]["precision_label"] = LAB_COND
        if k in L_DECIDE:
            design[str(k)] = {"L": rec["rule"]["L"], "label": rec["rule"].get("label")}
        rec["lags"] = {str(a_): {kk: vv for kk, vv in b_.items() if kk != "_seqs"} for a_, b_ in lag.items()}
        rec["seconds"] = time.time() - t0
        out[str(k)] = rec
        RES["item2"] = out
        RES["L_design"] = {"per_k": design, "rule": "largest grid lag with q95(r) < 0.2 among resolved lags; L = 10 where "
                           "the rule cannot be read; k = 400 reported, not used", "precision_label": LAB_COND}
        log("L rule k=%d: L = %s readable %s resolved %s%s%s" % (
            k, rec["rule"]["L"], rec["rule"]["readable"], rec["rule"]["resolved_lags"],
            " | " + rec["rule"]["label"] if rec["rule"].get("label") else "",
            " | " + rec["rule"]["note"] if rec["rule"].get("note") else ""))
        A.dump()
    nsolve = [(k_, L_, v["solve"]["iterations"], v["solve"]["converged"]) for k_, r_ in out.items() for L_, v in r_["lags"].items()]
    RES["solves_summary"] = {"solves": nsolve, "converged": sum(1 for x_ in nsolve if x_[3]), "total": len(nsolve),
                             "iterations_total": sum(x_[2] for x_ in nsolve)}
    log("solves: %d of %d converged; iterations %s" % (RES["solves_summary"]["converged"], len(nsolve), [x_[2] for x_ in nsolve]))


# ------------------------------------------------------------------------------------------------ main
def main():
    import signal
    signal.signal(signal.SIGTERM, A.on_term)
    A.KEYS = list(ys.init(ys.SEED).keys())
    RES["settings"] = {"YITEM": ITEM, "YLR": LR, "YK": KSCH, "YN": A.N, "YNA": NA, "YNF": A.NF, "YNBOOT": NBOOT, "YCGIT": CGIT,
                       "S1": S1, "D1": D1, "NPROBE": NPROBE, "NLZ": NLZ, "OPS": OPS, "Y1TF32": Y1TF32, "S2": S2, "LAGS": LAGS,
                       "S3": S3, "KS": KS, "NFRESH": NFRESH, "NWIN": NWIN, "YMTGAIN": MTGAIN, "E_TOL": E_TOL, "EDGE_M": EDGE_M,
                       "seeds": {"D": SEED_D, "F": SEED_F, "A": SEED_A, "D2": SEED_D2, "S4096": SEED_4096, "probe": SEED_PROBE,
                                 "lanczos": SEED_LZ, "diagG": SEED_LAM, "boot": SEED_BOOT},
                       "tf32_default_at_start": torch.backends.cuda.matmul.allow_tf32, "device": DEV, "smoke": SMOKE,
                       "torch": torch.__version__, "tolerances": A.TOL}
    log("a1late item %d: N=%d NA=%d NF=%d CG %d smoke=%s dev=%s" % (ITEM, A.N, NA, A.NF, CGIT, SMOKE, DEV))
    if R5:
        RES["settings"].update({"Y2REV": REV2, "CG_TOL": CG_TOL, "CG_MAX": CG_MAX, "CG_CK": list(CG_CK), "CG_LOG": CG_LOG,
                                "R_TOL": R_TOL, "HW_TOL": HW_TOL, "STAB_TOL": STAB_TOL, "L_FALLBACK": L_FALLBACK,
                                "L_DECIDE": list(L_DECIDE), "NGS": NGS, "H1_RATE": H1_RATE, "REPLAY_TOL": REPLAY_TOL})
        log("rev 5.1 (%s): states %s lags %s; CG tol %g cap %d kept %s; NBOOT %d; golden-section %d; rule q95(r) < %g, "
            "half-width <= %g, stability %g, fallback L = %d, decision states %s" % (
                CON51, S2, LAGS, CG_TOL, CG_MAX, list(CG_CK), NBOOT, NGS, R_TOL, HW_TOL, STAB_TOL, L_FALLBACK, list(L_DECIDE)))
    RES["imports_start"] = A.imported_md5s()
    for f_, h_ in sorted(RES["imports_start"].items()):
        log("import md5 %s  %s" % (h_, f_))
    try:
        {1: item1, 2: item2r5 if R5 else item2, 3: item3}[ITEM]()
        bad = check_finite({k: RES[k] for k in ("item1", "item2", "item3") if k in RES})
        RES["nonfinite_paths"] = bad
        if bad:
            RES["flags"].append("NON-FINITE values at %d paths (%s)" % (len(bad), NONFINITE))
        RES["complete"] = True
    finally:
        RES["imports_end"] = A.imported_md5s()
        if RES["imports_end"] != RES["imports_start"]:
            RES["flags"].append("IMPORTS CHANGED during the run")
        RES["flops"] = flops_series()
        RES["wall_s"] = time.time() - A.T0
        A.dump()
        log("DONE %.0fs complete=%s flags=%s series_flops %.3g" % (time.time() - A.T0, RES["complete"], RES["flags"] or "none",
                                                                   RES["flops"]["series_flops_total"]))
    if any(f.startswith("F20 CHECK FAILED") for f in RES["flags"]):
        return 8
    return 7 if "IMPORTS CHANGED during the run" in RES["flags"] else 0


if __name__ == "__main__":
    sys.exit(main())
